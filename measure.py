"""Exoplanet radius pipeline - measure stage.

Generalizes del's hand method from the TOI-6599.01 measurement
(scripts toi6599_lc.py / toi6599_bls.py, 2026-11-29):

  1. Pull the candidate's catalog card from the NASA Exoplanet Archive
     TOI table (period, epoch, headline depth, stellar radius).
  2. Download the public SPOC 2-minute TESS light curves from MAST,
     stitch and normalize.
  3. Try the catalog-ephemeris fold first (del's step 2, first pass).
  4. Flatten stellar variability and run a Box Least Squares search
     around the catalog period; re-fold on the data-derived ephemeris.
  5. Measure the depth by window medians at 0.8x / 1.0x / 1.3x the
     half-duration window (del's stability test), and turn the depth
     into a radius:  Rp = R_star * sqrt(depth).
  6. Write results.json, a folded light-curve plot, and a lab note.

Usage:
  measure.py --toi 6599.01 [--tic 166145361]

The catalog card is fetched live; --tic overrides the archive's TIC id.
Nothing here publishes anything. The paper stage reads results.json.
"""
import argparse
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np

RSUN_TO_REARTH = 109.08
TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"


def tap_query(query: str) -> list[dict]:
    url = TAP + "?" + urllib.parse.urlencode({"query": query, "format": "json"})
    last = None
    for attempt, wait in enumerate((0, 10, 30)):
        if wait:
            time.sleep(wait)
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                return json.load(r)
        except Exception as e:
            last = e
            print(f"TAP attempt {attempt + 1} failed ({e}); retrying")
    raise last


CACHE = Path(__file__).parent / "catalog-cache.json"


def catalog_card(toi: str) -> dict:
    """Fetch the TOI row live; on an archive outage, fall back to the
    cached card from the last successful fetch of the same target and
    say so. Every successful fetch refreshes the cache."""
    try:
        rows = tap_query(
            "select toi,tid,pl_pnum,tfopwg_disp,toi_created,"
            "st_tmag,st_dist,st_rad,st_teff,pl_orbper,pl_tranmid,pl_trandep,pl_rade "
            f"from toi where toi = {toi}"
        )
        if not rows:
            raise SystemExit(f"No TOI row found for TOI-{toi}")
        card = rows[0]
        cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
        cache[toi] = card
        CACHE.write_text(json.dumps(cache, indent=2))
        return card
    except SystemExit:
        raise
    except Exception as e:  # archive outage (e.g. HTTP 503)
        if CACHE.exists():
            cache = json.loads(CACHE.read_text())
            if toi in cache:
                print(f"WARNING: archive unreachable ({e}); using cached catalog card for TOI-{toi}")
                return cache[toi]
        raise


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--toi", required=True, help="e.g. 6599.01")
    ap.add_argument("--tic", type=int, default=None)
    ap.add_argument("--outdir", default=None)
    args = ap.parse_args()

    card = catalog_card(args.toi)
    tic = args.tic or int(card["tid"])
    r_star = float(card["st_rad"])
    period_cat = float(card["pl_orbper"])
    depth_cat = float(card["pl_trandep"])
    t0_cat = float(card["pl_tranmid"]) - 2457000.0  # JD -> BTJD

    outdir = Path(args.outdir or f"runs/toi-{args.toi}")
    outdir.mkdir(parents=True, exist_ok=True)

    import lightkurve as lk

    sr = lk.search_lightcurve(f"TIC {tic}", mission="TESS", author="SPOC", exptime=120)
    sectors = sorted({int(s) for s in sr.table["sequence_number"]}) if len(sr) else []
    coll = sr.download_all()
    lc = coll.stitch().remove_nans().normalize()
    n_points = len(lc.time)

    # Pass 1: fold on the catalog ephemeris (del's first fold).
    folded_cat = lc.fold(period=period_cat, epoch_time=t0_cat)
    ph, fl = folded_cat.phase.value, folded_cat.flux.value
    out_w = (np.abs(ph) > 0.03) & (np.abs(ph) < 0.25)
    m = np.abs(ph) < 0.01
    depth_catalog_fold = float(1.0 - np.median(fl[m]) / np.median(fl[out_w]))

    # Pass 2: flatten + BLS around the catalog period (del's fix).
    # The period grid is del's own from toi6599_bls.py (2.0-2.42 d for
    # P = 2.2059 d), expressed as fractions of the catalog period.
    # The duration grid is also del's (0.02-0.08 d at P = 2.2059 d) but
    # scaled by the cube root of the period ratio, because transit
    # duration grows like P^(1/3), not like P. A linear scaling let the
    # first TOI-7049 run try 0.37-1.47 d boxes for a 40 d planet and
    # fit a 14-hour monster; the cube-root scaling gives 0.05-0.21 d.
    flat = lc.flatten(window_length=501).remove_outliers(sigma=5)
    dur_scale = (period_cat / 2.2059167) ** (1.0 / 3.0)
    pg = flat.to_periodogram(
        method="bls",
        period=np.linspace(period_cat * 0.9067, period_cat * 1.0971, 20000),
        duration=np.linspace(0.02 * dur_scale, 0.08 * dur_scale, 15),
    )
    period = float(pg.period_at_max_power.value)
    t0 = float(pg.transit_time_at_max_power.value)
    dur = float(pg.duration_at_max_power.value)
    depth_bls = float(pg.depth_at_max_power.value)

    # Window measurement, del's method stated exactly. lightkurve's
    # fold() reports the folded offset in DAYS, and del's original
    # script compared it against (dur/period)/2, so the window his
    # published TOI-6599 measurement actually used was the central
    # slice of the transit: a half-width of dur/(2 * 2.2059167) days,
    # i.e. 0.2266 * dur, about the middle 45% of the transit. That
    # slice is the method (it reads the flat bottom of the dip and
    # skips the sloped edges). It is kept here as a fixed fraction of
    # the duration so it scales to any period; applied verbatim, the
    # original formula shrinks to +-1.5 minutes on a 40-day target
    # and starves. Phase is computed by hand to keep the units plain.
    t_all = flat.time.value
    f_all = flat.flux.value
    ph_days = ((t_all - t0 + 0.5 * period) % period) - 0.5 * period
    phase = ph_days / period  # cycles, for the plot
    flux = f_all
    # Baseline exactly as del's script drew it, in the same day units:
    # folded offset beyond 3 window half-widths and within 0.25 days.
    out_tr = (np.abs(ph_days) > 3 * 0.2266 * dur) & (np.abs(ph_days) < 0.25)
    base = np.median(flux[out_tr])

    windows = {}
    for label, hw in (("0.8x", 0.2266 * dur * 0.8), ("1.0x", 0.2266 * dur), ("1.3x", 0.2266 * dur * 1.3)):
        mm = np.abs(ph_days) < hw
        if mm.sum() == 0:
            windows[label] = {
                "half_width_days": float(hw),
                "in_transit_points": 0,
                "depth_ppm": None,
                "rp_rearth": None,
            }
            continue
        d = float(1.0 - np.median(flux[mm]) / base)
        windows[label] = {
            "half_width_days": float(hw),
            "in_transit_points": int(mm.sum()),
            "depth_ppm": d * 1e6,
            "rp_rearth": r_star * float(np.sqrt(max(d, 0.0))) * RSUN_TO_REARTH,
        }
    if windows["1.0x"]["depth_ppm"] is not None:
        depth_main = windows["1.0x"]["depth_ppm"] / 1e6
        rp_main = r_star * float(np.sqrt(depth_main)) * RSUN_TO_REARTH
        result_block = {
            "depth_ppm": windows["1.0x"]["depth_ppm"],
            "rp_rearth": rp_main,
            "rp_window_range": [windows["0.8x"]["rp_rearth"], windows["1.3x"]["rp_rearth"]],
        }
    else:
        result_block = {"depth_ppm": None, "rp_rearth": None, "rp_window_range": [None, None]}

    # Sanity flags, in the open.
    flags = []
    if windows["1.0x"]["in_transit_points"] == 0:
        flags.append(
            "MEASUREMENT FAILED: the folded window at the BLS ephemeris contains no data points. "
            "No radius is reported for this run."
        )
    drift_sec = (period_cat - period) * 86400.0
    if abs(drift_sec) > 2.0:
        flags.append(
            f"Catalog period differs from the data-derived period by {drift_sec:+.1f} s per orbit; "
            "the catalog-ephemeris fold is not trusted."
        )
    if depth_bls * 1e6 < 500:
        flags.append("BLS depth under 500 ppm: weak dip, treat with suspicion.")
    if (
        windows["1.3x"]["depth_ppm"] is not None
        and windows["0.8x"]["depth_ppm"] is not None
        and windows["1.3x"]["depth_ppm"] > 1.3 * windows["0.8x"]["depth_ppm"]
    ):
        flags.append("Depth grows strongly with window width: possible grazing transit or smearing.")

    # Observation span and the number of transits actually covered by
    # data (a transit counts when points fall within half a duration
    # of its center), for the paper stage.
    t_min, t_max = float(flat.time.min().value), float(flat.time.max().value)
    k_lo = int(np.floor((t_min - t0) / period))
    k_hi = int(np.ceil((t_max - t0) / period))
    transits_covered = 0
    for k in range(k_lo, k_hi + 1):
        if (np.abs(t_all - (t0 + k * period)) < dur / 2).sum() > 0:
            transits_covered += 1

    results = {
        "toi": f"TOI-{args.toi}",
        "tic": tic,
        "disposition": card.get("tfopwg_disp"),
        "sectors": sectors,
        "n_points": int(n_points),
        "obs_span_btjd": [t_min, t_max],
        "transits_covered": transits_covered,
        "star": {
            "radius_rsun": r_star,
            "teff_k": card.get("st_teff"),
            "tmag": card.get("st_tmag"),
            "distance_pc": card.get("st_dist"),
        },
        "catalog": {
            "period_days": period_cat,
            "depth_ppm": depth_cat,
            "rp_naive_rearth": r_star * float(np.sqrt(depth_cat / 1e6)) * RSUN_TO_REARTH,
            "pipeline_rp_rearth": card.get("pl_rade"),
            "fold_depth_ppm": depth_catalog_fold * 1e6,
        },
        "bls": {
            "period_days": period,
            "epoch_btjd": t0,
            "duration_days": dur,
            "depth_ppm": depth_bls * 1e6,
            "period_offset_sec_per_orbit": drift_sec,
        },
        "windows": windows,
        "result": result_block,
        "flags": flags,
    }
    (outdir / "results.json").write_text(json.dumps(results, indent=2))

    # Folded plot (binned medians, zoomed), del's style.
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    sel = np.abs(phase) < 0.2
    bins = np.linspace(-0.2, 0.2, 161)
    idx = np.digitize(phase[sel], bins)
    fx = flux[sel]
    bx = np.array([phase[sel][idx == i].mean() if (idx == i).any() else np.nan for i in range(1, len(bins))])
    by = np.array([np.median(fx[idx == i]) if (idx == i).any() else np.nan for i in range(1, len(bins))])
    plt.figure(figsize=(10, 4))
    plt.plot(bx, by, ".", ms=3)
    hw_cyc = (0.2266 * dur) / period
    plt.axvspan(-hw_cyc, hw_cyc, color="red", alpha=0.15)
    plt.xlabel("phase")
    plt.ylabel("normalized flux")
    plt.title(f"TOI-{args.toi} folded on the data-derived ephemeris (binned medians)")
    plt.tight_layout()
    plt.savefig(outdir / "folded.png", dpi=130)

    print(json.dumps(results, indent=2))
    print(f"\nWrote {outdir}/results.json and folded.png")


if __name__ == "__main__":
    main()
