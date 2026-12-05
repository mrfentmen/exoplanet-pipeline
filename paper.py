"""Exoplanet radius pipeline - paper stage.

Reads a measure-stage results.json and writes a draft paper in del's
published format (mirroring 'A First Independent Radius Measurement of
the TESS Planet Candidate TOI-6599.01', Zenodo DOI
10.5281/zenodo.24670299): title page line, abstract, six numbered
sections, references. Every number in the text is computed from the
results file; the narrative branches on what the data actually did
(failed catalog fold vs confirmed ephemeris, period correction vs
agreement, thin vs thick transit stack).

Output: paper.md and paper-DRAFT.pdf (typeset, Noto Serif book style)
in the run folder. NOTHING is deposited anywhere by this script. The
draft stops at del's desk, under his read-first rule.

Usage (pdf venv, for WeasyPrint):
  paper.py --run runs/toi-7049.01
"""
import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path

RSUN_TO_REARTH = 109.08
PC_TO_LY = 3.26156


def jd_to_date(jd: float) -> datetime:
    return datetime(2000, 1, 1, 12) + timedelta(days=jd - 2451545.0)


def btjd_to_date(btjd: float) -> datetime:
    return jd_to_date(btjd + 2457000.0)


def fmt(x: float, nd: int = 3) -> str:
    return f"{x:,.{nd}f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--today", default=None, help="e.g. '3 December 2026'")
    args = ap.parse_args()

    run = Path(args.run)
    d = json.loads((run / "results.json").read_text())
    derived = None
    if (run / "derived.json").exists():
        derived = json.loads((run / "derived.json").read_text())
    today = args.today or datetime.now().strftime("%-d %B %Y")

    toi = d["toi"]
    toi_short = toi.replace("TOI-", "")
    tic = d["tic"]
    star = d["star"]
    cat = d["catalog"]
    bls = d["bls"]
    win = d["windows"]
    res = d["result"]

    r_star = star["radius_rsun"]
    dist_pc = star["distance_pc"]
    dist_ly = dist_pc * PC_TO_LY
    naive = cat["rp_naive_rearth"]
    pipe = cat["pipeline_rp_rearth"]
    implied_pipe_depth = ((pipe / (r_star * RSUN_TO_REARTH)) ** 2) * 1e6
    naive_over_pipe_pct = (naive / pipe - 1) * 100
    rp = res["rp_rearth"]
    # Window range must span every window measurement, including the
    # adopted 1.0x value (results.json stores only the outer two).
    rp_lo, rp_hi = min(res["rp_window_range"] + [rp]), max(res["rp_window_range"] + [rp])

    # Data-driven comparison language. Earlier drafts assumed every target
    # looked like TOI-6599/7049 (measured depth below both catalog numbers,
    # headline and pipeline in disagreement). TOI-2540.02 broke both
    # assumptions: its measured depth sits ABOVE both catalog numbers, and
    # its headline and pipeline numbers nearly agree. Every sentence below
    # that compares the measurement to the catalog is computed, not fixed.
    meas = res["depth_ppm"]
    head = cat["depth_ppm"]
    impl = implied_pipe_depth
    closer_name = (
        "the pipeline's implied depth"
        if abs(impl - meas) < abs(head - meas)
        else "the catalog headline depth"
    )
    if meas < min(head, impl):
        verdict = (
            f"The independent measurement comes in below both the catalog headline depth "
            f"and the pipeline's implied depth, closer to {closer_name}, and stands as the "
            f"first published measurement of this candidate's size."
        )
    elif meas > max(head, impl):
        verdict = (
            f"The independent measurement comes in above both the catalog headline depth "
            f"and the pipeline's implied depth, closer to {closer_name}, and stands as the "
            f"first published measurement of this candidate's size."
        )
    else:
        verdict = (
            f"The independent measurement falls between the catalog headline depth and the "
            f"pipeline's implied depth, closer to {closer_name}, and stands as the first "
            f"published measurement of this candidate's size."
        )
    head_vs_meas_pct = (head / meas - 1) * 100
    impl_vs_meas_pct = (impl / meas - 1) * 100
    head_word = (
        f"high by about {head_vs_meas_pct:.0f}%"
        if head_vs_meas_pct >= 0
        else f"low by about {abs(head_vs_meas_pct):.0f}%"
    )
    impl_word = (
        f"high by about {impl_vs_meas_pct:.0f}%"
        if impl_vs_meas_pct >= 0
        else f"low by about {abs(impl_vs_meas_pct):.0f}%"
    )
    # Signed percent of the implied depth relative to the headline depth.
    impl_vs_head_pct = (impl / head - 1) * 100
    if abs(impl_vs_head_pct) < 5:
        impl_relation = "about the same as"
    elif impl_vs_head_pct > 0:
        impl_relation = f"about {abs(impl_vs_head_pct):.0f}% above"
    else:
        impl_relation = f"about {abs(impl_vs_head_pct):.0f}% below"
    catalog_agree = abs(naive_over_pipe_pct) < 2
    wmin = min(win[k]["depth_ppm"] for k in win)
    wmax = max(win[k]["depth_ppm"] for k in win)
    if catalog_agree:
        headline_sentence = (
            f"The candidate's catalog headline depth, {head:,.0f} parts per million, agrees with that estimate: "
            f"combined with the catalog stellar radius it implies {naive:.3f} Earth radii, "
            f"{abs(naive_over_pipe_pct):.1f}% {'larger' if naive_over_pipe_pct >= 0 else 'smaller'}."
        )
        subject_sentence = (
            "Those two numbers agree with each other, and the question this paper asks is "
            "whether either of them is right."
        )
        either_sentence = "Both could still be wrong together, and only the light curve itself can say."
    else:
        headline_sentence = (
            f"The candidate's catalog headline depth, {head:,.0f} parts per million, does not agree with that "
            f"estimate: combined with the catalog stellar radius it implies {naive:.3f} Earth radii, "
            f"{abs(naive_over_pipe_pct):.1f}% {'larger' if naive_over_pipe_pct >= 0 else 'smaller'}."
        )
        subject_sentence = (
            "Those two numbers are inconsistent with each other, and that inconsistency is the subject of this paper."
        )
        either_sentence = "Either the headline depth or the pipeline fit is wrong, and only the light curve itself can say which."
    dur_h = bls["duration_days"] * 24
    offset_s = bls["period_offset_sec_per_orbit"]
    fold_failed = cat["fold_depth_ppm"] < 0.35 * cat["depth_ppm"]
    period_off = abs(offset_s) > 60.0
    n_tr = d["transits_covered"]
    thin = n_tr <= 5
    yr0 = btjd_to_date(d["obs_span_btjd"][0]).year
    yr1 = btjd_to_date(d["obs_span_btjd"][1]).year
    sectors_str = ", ".join(str(s) for s in d["sectors"])
    bls_rp = r_star * (bls["depth_ppm"] / 1e6) ** 0.5 * RSUN_TO_REARTH

    def depth_row(label: str, depth_ppm: float) -> str:
        r = r_star * (depth_ppm / 1e6) ** 0.5 * RSUN_TO_REARTH
        return f"| {label} | {depth_ppm:,.0f} | {r:.3f} |"

    rows = [
        depth_row("Catalog headline depth", cat["depth_ppm"]),
        depth_row("Pipeline fit (implied)", implied_pipe_depth),
        depth_row("BLS model depth", bls["depth_ppm"]),
        depth_row("Window median, 0.8x central slice", win["0.8x"]["depth_ppm"]),
        depth_row("Window median, 1.0x central slice", win["1.0x"]["depth_ppm"]),
        depth_row("Window median, 1.3x central slice", win["1.3x"]["depth_ppm"]),
    ]
    table = (
        "| Measurement | Depth (ppm) | Implied radius (Earth radii) |\n"
        "|---|---|---|\n" + "\n".join(rows)
    )

    if fold_failed:
        fold_story = (
            f"The first fold, on the catalog period ({cat['period_days']:.7f} days) and catalog epoch, failed. "
            f"No dip appears at phase zero, and a median depth measured in the expected window reads about "
            f"{cat['fold_depth_ppm']:,.0f} ppm of noise. The failure is informative: a box least squares (BLS) search "
            f"over the flattened light curve (stellar variability removed with a Savitzky-Golay flatten, window 501 "
            f"cadences; 5-sigma outliers clipped) finds the transits at a period of {bls['period_days']:.7f} days, "
            f"with a duration of {bls['duration_days']:.4f} days (about {dur_h:.1f} hours). The catalog period is too "
            f"long by about {abs(offset_s):,.0f} seconds per orbit, which across the {yr0} to {yr1} baseline smears the "
            f"transits across the fold. I keep the failed fold in this paper because it is the evidence that the "
            f"catalog ephemeris, and not the candidate, was the problem."
        )
    elif period_off:
        # Catalog fold works, but BLS disagrees on the period by more than a
        # minute per orbit. With few transits the BLS period is weakly
        # constrained, so the period is NOT declared settled here: the depth
        # is corroborated two ways, and the orbit in Section 6 rests on the
        # BLS period.
        fold_story = (
            f"The first fold, on the catalog period ({cat['period_days']:.7f} days) and catalog epoch, shows the dip "
            f"where it should be: a median depth measured in a wide window around phase zero reads about "
            f"{cat['fold_depth_ppm']:,.0f} ppm, close to the catalog headline. A box least squares (BLS) search over "
            f"the flattened light curve (stellar variability removed with a Savitzky-Golay flatten, window 501 "
            f"cadences; 5-sigma outliers clipped) finds the transits at a different period of "
            f"{bls['period_days']:.7f} days, about {abs(offset_s):,.0f} seconds per orbit from the catalog value, "
            f"with a duration of {bls['duration_days']:.4f} days (about {dur_h:.1f} hours). With only {n_tr} transits "
            f"in the data the search alone cannot settle which period is right, and the catalog fold's clean dip is "
            f"evidence the catalog ephemeris is close. What is settled is the depth: the catalog fold reads about "
            f"{cat['fold_depth_ppm']:,.0f} ppm and the BLS fold's windows read {wmin:,.0f} to {wmax:,.0f} ppm, "
            f"corroborating each other. I use the BLS period for the fold the radius comes from, and the orbit in "
            f"Section 6 rests on it, so the period, not the depth, is this measurement's open question."
        )
    else:
        fold_story = (
            f"The first fold, on the catalog period ({cat['period_days']:.7f} days) and catalog epoch, shows the dip "
            f"where it should be: a median depth measured in a wide window around phase zero reads about "
            f"{cat['fold_depth_ppm']:,.0f} ppm, close to the catalog headline. A box least squares (BLS) search over "
            f"the flattened light curve (stellar variability removed with a Savitzky-Golay flatten, window 501 "
            f"cadences; 5-sigma outliers clipped) confirms the ephemeris independently: it finds the transits at a "
            f"period of {bls['period_days']:.7f} days, within about {abs(offset_s):,.0f} seconds per orbit of the "
            f"catalog value, with a duration of {bls['duration_days']:.4f} days (about {dur_h:.1f} hours). Where the "
            f"catalog period for TOI-6599.01 proved too long by about 18 seconds per orbit and smeared its fold, "
            f"this candidate's catalog ephemeris is sound, and the question is only the depth."
        )

    thin_note = (
        f" The stack is thin: the long period means only {n_tr} transits fall inside the observed sectors, "
        f"so each one carries real weight and a single contaminated transit would move the number."
        if thin
        else ""
    )

    derive_refs = ""
    world_section = ""
    if derived is not None:
        derive_refs = """
Chen, J., and Kipping, D. (2017). Probabilistic forecasting of the masses and radii of other worlds. The Astrophysical Journal, 834, 17. (Forecaster mean mass-radius relation, used for the mass estimate in Section 6.)

Kopparapu, R. K., et al. (2013). Habitable zones around main-sequence stars: new estimates. The Astrophysical Journal, 765, 131. (Habitable-zone boundaries in Section 6.)

Kempton, E. M.-R., et al. (2018). A framework for prioritizing the TESS planetary candidates most amenable to atmospheric characterization. Publications of the Astronomical Society of the Pacific, 130, 114401. (Transmission Spectroscopy Metric in Section 6.)
"""
        x = derived["derived_exact"]
        e = derived["estimated_from_forecaster_mean_relation"]
        a = derived["assessments"]
        hz_in, hz_out = x["hz_boundaries_au"]["runaway_greenhouse"]["distance_au"], x["hz_boundaries_au"]["maximum_greenhouse"]["distance_au"]
        tsm_line = (
            f" Its transmission spectroscopy metric is about {a['tsm_kempton2018']:.0f}, a respectable score for a planet of this size, meaning a future atmosphere study is worth considering."
            if a["tsm_kempton2018"] is not None
            else ""
        )
        world_section = f"""
## 6. What kind of world is this

The measured radius lets the planet be placed in its system, and that placement is arithmetic, not a new observation. It orbits {x['semi_major_axis_au']:.4f} AU from its star, a star shining with {x['stellar_luminosity_lsun']:.5f} times the Sun's power, so the planet receives {x['insolation_earth_units']:.2f} times the sunlight Earth receives. Its equilibrium temperature, the temperature a bare ball would settle at, is {x['teq_k_albedo0']:.0f} K before any atmosphere, or {x['teq_k_albedo03']:.0f} K with an Earth-like albedo. For this star the conservative habitable zone runs from {hz_in:.3f} to {hz_out:.3f} AU. {x['hz_position'].capitalize()}.

What it is made of is an estimate, and it is labeled one. No weighing of this planet exists. The mass is estimated from the measured radius using the Chen and Kipping (2017) Forecaster mean mass-radius relation, which is built from hundreds of planets whose masses are weighed: about {e['mass_earth']:.1f} Earth masses ({e['segment'].lower()}). With that mass and the measured radius, the bulk density is about {e['density_g_cc']:.2f} grams per cubic centimetre, the surface gravity about {e['surface_gravity_earth']:.2f} times Earth's, and the escape velocity about {e['escape_velocity_km_s']:.1f} kilometres per second. {e['composition_class'].capitalize()}. It is {a['tidal_locking'].lower()}.{tsm_line}
"""

    md = f"""# A First Independent Radius Measurement of the TESS Planet Candidate {toi}

Abdelrahman El Sayad
ORCID: 0009-0006-9212-700X

Draft for the author's read, {today}. Not yet deposited.

## Abstract

{toi} is an unconfirmed planet candidate orbiting the star TIC {tic}, about {dist_pc:.1f} parsecs ({dist_ly:.0f} light-years) away. No radius measurement for it has been published; the only radius in existence is the TESS pipeline's automatic estimate of {pipe:.3f} Earth radii, which rests on a fitted transit depth that has never been independently checked. {headline_sentence} I measured the transit depth directly from the public TESS photometry (SPOC light curves from Sectors {sectors_str}, {d['n_points']:,} points, {n_tr} transits with data in the transit window). The measured depth is about {res['depth_ppm']:,.0f} ppm, giving a radius of about {rp:.2f} Earth radii (window-dependent range {rp_lo:.2f} to {rp_hi:.2f}). {verdict}

## 1. The target

{toi} was flagged by the TESS pipeline as a planet candidate (disposition {d['disposition']}) around TIC {tic}, a star with an effective temperature of {star['teff_k']:,.0f} K and a catalog radius of {r_star:.5f} solar radii, at a distance of about {dist_pc:.1f} parsecs. Its orbital period is about {cat['period_days']:.3f} days. As of the shortlist check on 29 November 2026 the candidate has no entry in the NASA Exoplanet Archive's confirmed-planets tables and no published radius measurement in the literature. The archive's TOI table lists a transit depth of {cat['depth_ppm']:,.2f} ppm and, separately, a pipeline planet radius of {pipe:.4f} Earth radii. {subject_sentence}

## 2. The naive estimate, and the discrepancy

A transit's depth is the fraction of the star's light the planet blocks, equal to the square of the ratio of the planet's radius to the star's radius. Inverting, the planet radius is the stellar radius times the square root of the depth. Applied to the catalog values, the headline depth of {cat['depth_ppm']:,.0f} ppm with a stellar radius of {r_star:.5f} solar radii gives {naive:.3f} Earth radii, {naive_over_pipe_pct:.1f}% above the pipeline's {pipe:.3f}. The pipeline's radius implies a fitted depth of about {impl:,.0f} ppm, {impl_relation} the headline {head:,.0f} ppm. {either_sentence}

## 3. Data and method

I retrieved the SPOC 2-minute cadence light curves for TIC {tic} from the Mikulski Archive for Space Telescopes. The archive holds {len(d['sectors'])} sectors for this star: {sectors_str}. Stitched, they give {d['n_points']:,} photometric points spanning {yr0} to {yr1}, with {n_tr} transits covered by data.

{fold_story}

Folding on the BLS period and epoch, the transits stack into a single dip. I measured the depth as one minus the ratio of the median in-transit flux to the median out-of-transit flux, reading the central slice of the transit, the flat bottom of the dip, at three window widths as a stability check. This is the same method I used for TOI-6599.01.

## 4. Results

{table}

Adopting the 1.0x window measurement, the radius is {rp:.3f} Earth radii; I quote {rp:.2f} Earth radii, with a window-dependent range of {rp_lo:.2f} to {rp_hi:.2f}. Every independent depth measured here falls between {wmin:,.0f} and {wmax:,.0f} ppm. Against the adopted depth of {meas:,.0f} ppm, the catalog headline depth is {head_word} and the pipeline's implied depth is {impl_word}.

![Folded light curve](folded.png)

## 5. Discussion

The arbitration is clear. The catalog's headline depth was {head_word}, and the pipeline's implied depth was {impl_word}. The measured depth of {meas:,.0f} ppm gives a radius of {rp:.2f} Earth radii, and that measurement is independent of both catalog numbers.

The caveats are the usual ones and they are real. The depth here is a box median over the central slice of the transit, not a limb-darkened transit model fit; a Mandel and Agol style fit would refine the value, plausibly by a few hundredths of an Earth radius. The measurement assumes a non-grazing transit; a grazing geometry would make the true radius larger. The flattening step can shave a small amount of depth.{thin_note} And {toi} remains a candidate: it has not been confirmed as a planet, and an eclipsing binary or other false positive is not excluded by anything measured here. What has been measured is the size of whatever crosses this star every {bls['period_days']:.5f} days, and that measurement is independent of the pipeline's.

{world_section}## {7 if derived is not None else 6}. Conclusion

{toi}'s radius, measured directly from {len(d['sectors'])} sectors of public TESS photometry, is about {rp:.2f} Earth radii, a candidate {dist_ly:.0f} light-years away. The measurement replaces an unchecked pipeline estimate with an independent one, and shows the catalog headline depth for this candidate to be {head_word}. The data to do this has been public the whole time.

## References

NASA Exoplanet Archive, TOI table, entry for {toi} (TIC {tic}), accessed {today} via TAP: disposition {d['disposition']}, depth {cat['depth_ppm']:,.2f} ppm, stellar radius {r_star:.5f} solar radii, pipeline radius {pipe:.4f} Earth radii, period {cat['period_days']:.7f} days.

Mikulski Archive for Space Telescopes (MAST), TESS SPOC light curves for TIC {tic}, Sectors {sectors_str}.

Ricker, G. R., et al. (2015). Transiting Exoplanet Survey Satellite. Journal of Astronomical Telescopes, Instruments, and Systems, 1, 014003.

Kovacs, G., Zucker, S., and Mazeh, T. (2002). A box-fitting algorithm in the search for periodic transits. Astronomy and Astrophysics, 391, 369-377.

Lightkurve Collaboration, et al. (2018). Lightkurve: Kepler and TESS time series analysis in Python. Astrophysics Source Code Library, ascl:1812.013.

El Sayad, A. (2026). A First Independent Radius Measurement of the TESS Planet Candidate TOI-6599.01. Zenodo. DOI: 10.5281/zenodo.24670299. (Method paper for the measurement recipe used here.)
{derive_refs}"""

    (run / "paper.md").write_text(md)

    # Typeset: markdown -> styled HTML -> PDF (WeasyPrint, pdf venv).
    import markdown as md_lib
    from weasyprint import HTML

    body = md_lib.markdown(md, extensions=["tables"])
    body = body.replace("<h1>", '<h1 class="title">', 1)
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 2.4cm 2.2cm; @bottom-center {{ content: counter(page); font-family: 'Noto Serif', serif; font-size: 9pt; color: #555; }} }}
body {{ font-family: 'Noto Serif', Georgia, serif; font-size: 11pt; line-height: 1.55; text-align: justify; color: #111; }}
h1.title {{ font-size: 17pt; text-align: center; line-height: 1.3; margin-bottom: 0.4em; }}
h1 {{ font-size: 13pt; margin-top: 1.2em; }}
h2 {{ font-size: 12pt; margin-top: 1.3em; }}
p {{ margin: 0.55em 0; }}
img {{ max-width: 100%; }}
table {{ border-collapse: collapse; margin: 1em auto; font-size: 10pt; }}
th, td {{ border-bottom: 0.6pt solid #999; padding: 0.3em 0.9em; text-align: right; }}
th:first-child, td:first-child {{ text-align: left; }}
</style></head><body>{body}</body></html>"""
    HTML(string=html, base_url=str(run)).write_pdf(run / "paper-DRAFT.pdf")
    print(f"Wrote {run}/paper.md and {run}/paper-DRAFT.pdf")


if __name__ == "__main__":
    main()
