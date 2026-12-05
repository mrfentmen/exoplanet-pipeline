"""Exoplanet radius pipeline - derive stage.

Takes a measure-stage results.json and works out what kind of world
the candidate is, from the measured radius and the star's catalog
numbers. Everything here is arithmetic on published relations, and
the output keeps measurements and estimates in separate boxes:

  Measured inputs:  Rp (ours), period (data-derived), duration.
  Catalog inputs:   R_star, Teff, distance (TOI table); stellar mass
                    and J magnitude (TIC via MAST, with a flagged
                    fallback if the TIC query fails).
  Derived (exact given the inputs):
    - semi-major axis a            (Kepler's third law)
    - stellar luminosity           (Stefan-Boltzmann)
    - insolation S                 (Earth = 1)
    - equilibrium temperature      (albedo 0 and 0.3)
    - habitable-zone boundaries    (Kopparapu et al. 2013) and where
      the planet sits relative to them
  Estimated (published statistical relation, named in the output):
    - mass from the Chen & Kipping (2017) Forecaster mean relation
      (Terran segment R = M^0.279 anchored at Earth; Neptunian
      segment R ~ M^0.589 anchored at the 2.0 M_earth transition)
    - bulk density, surface gravity, escape velocity from that mass
    - composition class from radius + density, stated as a class of
      estimate, never as a detection
    - tidal-locking assessment from a and the stellar type
    - Transmission Spectroscopy Metric (Kempton et al. 2018), the
      standard score for how feasible an atmosphere study would be

Usage:
  derive.py --run runs/toi-7049.01
Writes derived.json into the run folder and prints a summary.
"""
import argparse
import json
from pathlib import Path

import numpy as np

RSUN_AU = 0.00465047
TEFF_SUN = 5778.0
RHO_EARTH = 5.51  # g/cc
G_EARTH_MS2 = 9.81
VESC_EARTH = 11.19  # km/s


def tic_lookup(tic: int) -> dict:
    """Stellar mass and J magnitude from the TIC via MAST."""
    from astroquery.mast import Catalogs

    tab = Catalogs.query_object(f"TIC {tic}", catalog="TIC")
    if len(tab) == 0:
        return {}
    row = tab[0]
    out = {}
    if row["mass"] is not None and not np.ma.is_masked(row["mass"]):
        out["mass_rsun"] = float(row["mass"])
    if row["Jmag"] is not None and not np.ma.is_masked(row["Jmag"]):
        out["j_mag"] = float(row["Jmag"])
    return out


def forecaster_mass(rp: float) -> tuple[float, str]:
    """Chen & Kipping (2017) Forecaster mean relation, two segments.
    Terran: R = M^0.279 through (1,1). Neptunian: R ~ M^0.589,
    continuous at the transition M = 2.0 M_earth (R = 1.213 R_earth)."""
    r_break = 2.0**0.279
    if rp <= r_break:
        return rp ** (1 / 0.279), "Terran segment"
    return 2.0 * (rp / r_break) ** (1 / 0.589), "Neptunian segment"


def kopparapu_seff(teff: float, coeffs: tuple) -> float:
    t = teff - 5780.0
    s0, a, b, c, dd = coeffs
    return s0 + a * t + b * t**2 + c * t**3 + dd * t**4


HZ_COEFFS = {
    "recent_venus": (1.776, 2.136e-4, 2.533e-8, -1.332e-11, -3.097e-15),
    "runaway_greenhouse": (1.107, 1.332e-4, 1.580e-8, -8.308e-12, -1.931e-15),
    "maximum_greenhouse": (0.356, 6.171e-5, 1.698e-9, -3.198e-12, -5.575e-16),
    "early_mars": (0.320, 5.547e-5, 1.526e-9, -2.874e-12, -5.011e-16),
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    args = ap.parse_args()

    run = Path(args.run)
    d = json.loads((run / "results.json").read_text())

    rp = d["result"]["rp_rearth"]
    period_d = d["bls"]["period_days"]
    r_star = d["star"]["radius_rsun"]
    teff = d["star"]["teff_k"]

    tic_info = {}
    try:
        tic_info = tic_lookup(d["tic"])
    except Exception as e:
        print(f"TIC lookup failed ({e}); falling back where needed")

    if "mass_rsun" in tic_info:
        m_star, m_src = tic_info["mass_rsun"], "TIC catalog"
    else:
        # Low-mass main sequence: M/Msun ~ R/Rsun to ~15%. Flagged.
        m_star, m_src = r_star, "ESTIMATE: M ~ R for low-mass dwarfs (TIC mass unavailable)"

    p_yr = period_d / 365.25
    a_au = (m_star * p_yr**2) ** (1 / 3)
    lum = r_star**2 * (teff / TEFF_SUN) ** 4
    insol = lum / a_au**2
    teq_a0 = teff * np.sqrt((r_star * RSUN_AU) / (2 * a_au))
    teq_a03 = teq_a0 * (1 - 0.3) ** 0.25

    hz = {}
    for name, cf in HZ_COEFFS.items():
        seff = kopparapu_seff(teff, cf)
        hz[name] = {"seff": seff, "distance_au": float(np.sqrt(lum / seff))}
    if a_au < hz["runaway_greenhouse"]["distance_au"]:
        hz_pos = "inside the inner edge of the habitable zone (too hot: closer to the star than the runaway-greenhouse boundary)"
    elif a_au <= hz["maximum_greenhouse"]["distance_au"]:
        hz_pos = "inside the conservative habitable zone"
    elif a_au <= hz["early_mars"]["distance_au"]:
        hz_pos = "in the optimistic extension of the habitable zone (beyond the conservative outer edge, inside the early-Mars edge)"
    else:
        hz_pos = "outside the habitable zone (beyond the early-Mars edge)"

    m_est, seg = forecaster_mass(rp)
    rho = m_est / rp**3 * RHO_EARTH
    g = m_est / rp**2
    vesc = np.sqrt(m_est / rp)
    if rp < 1.5 and rho > 4.0:
        comp = "consistent with a rocky (Terran) world: size and estimated density both sit on the rocky side of the divide"
    elif rp < 1.6:
        comp = "near the rocky divide: small enough to be rocky, but the estimated density leaves a volatile layer possible"
    elif rho > 2.5:
        comp = "a volatile-rich world: too large and too light for bare rock, consistent with a water-rich interior or a modest hydrogen envelope (a sub-Neptune)"
    else:
        comp = "a low-density sub-Neptune: a substantial gas envelope is required by the size and estimated density"

    # Tidal locking: heuristic used in the literature for M-dwarf
    # systems; stated as an assessment, not a measurement.
    if a_au < 0.05:
        lock = "almost certainly tidally locked (orbit well inside 0.05 AU around a low-mass star)"
    elif a_au < 0.1:
        lock = "likely tidally locked over the system's age"
    elif a_au < 0.2:
        lock = "possibly locked; at this distance the answer depends on the system's age and the planet's early spin"
    else:
        lock = "unlikely to be tidally locked"

    tsm = None
    if "j_mag" in tic_info:
        if rp < 1.5:
            scale = 0.19
        elif rp < 2.75:
            scale = 1.26
        elif rp < 4.0:
            scale = 1.28
        else:
            scale = 1.15
        tsm = float(scale * (rp**3 * teq_a0) / (m_est * r_star**2) * 10 ** (-tic_info["j_mag"] / 5))

    derived = {
        "inputs": {
            "rp_rearth_measured": rp,
            "period_days_data": period_d,
            "r_star_rsun": r_star,
            "teff_k": teff,
            "stellar_mass_rsun": m_star,
            "stellar_mass_source": m_src,
            "j_mag": tic_info.get("j_mag"),
        },
        "derived_exact": {
            "semi_major_axis_au": float(a_au),
            "stellar_luminosity_lsun": float(lum),
            "insolation_earth_units": float(insol),
            "teq_k_albedo0": float(teq_a0),
            "teq_k_albedo03": float(teq_a03),
            "hz_boundaries_au": hz,
            "hz_position": hz_pos,
        },
        "estimated_from_forecaster_mean_relation": {
            "mass_earth": float(m_est),
            "segment": seg,
            "density_g_cc": float(rho),
            "surface_gravity_earth": float(g),
            "surface_gravity_ms2": float(g * G_EARTH_MS2),
            "escape_velocity_earth": float(vesc),
            "escape_velocity_km_s": float(vesc * VESC_EARTH),
            "composition_class": comp,
        },
        "assessments": {
            "tidal_locking": lock,
            "tsm_kempton2018": tsm,
        },
    }
    (run / "derived.json").write_text(json.dumps(derived, indent=2))
    print(json.dumps(derived, indent=2))


if __name__ == "__main__":
    main()
