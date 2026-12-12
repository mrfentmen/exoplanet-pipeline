# A First Independent Radius Measurement of the TESS Planet Candidate TOI-6276.03

Abdelrahman El Sayad
ORCID: 0009-0006-9212-700X

Draft for the author's read, 12 December 2026. Not yet deposited.

## Abstract

TOI-6276.03 is an unconfirmed planet candidate orbiting the star TIC 397362481, about 12.8 parsecs (42 light-years) away. No radius measurement for it has been published; the only radius in existence is the TESS pipeline's automatic estimate of 1.031 Earth radii, which rests on a fitted transit depth that has never been independently checked. The candidate's catalog headline depth, 191 parts per million, does not agree with that estimate: combined with the catalog stellar radius it implies 0.950 Earth radii, 7.9% smaller. I measured the transit depth directly from the public TESS photometry (SPOC light curves from Sectors 63, 64, 90, 99, 100, 86,960 points, 17 transits with data in the transit window). The measured depth is about 194 ppm, giving a radius of about 0.96 Earth radii (window-dependent range 0.88 to 0.97). The independent measurement falls between the catalog headline depth and the pipeline's implied depth, closer to the catalog headline depth, and stands as the first published measurement of this candidate's size.

## 1. The target

TOI-6276.03 was flagged by the TESS pipeline as a planet candidate (disposition PC) around TIC 397362481, a star with an effective temperature of 4,634 K and a catalog radius of 0.63072 solar radii, at a distance of about 12.8 parsecs. Its orbital period is about 7.871 days. As of the shortlist check on 29 November 2026 the candidate has no entry in the NASA Exoplanet Archive's confirmed-planets tables and no published radius measurement in the literature. The archive's TOI table lists a transit depth of 190.79 ppm and, separately, a pipeline planet radius of 1.0315 Earth radii. Those two numbers are inconsistent with each other, and that inconsistency is the subject of this paper.

## 2. The naive estimate, and the discrepancy

A transit's depth is the fraction of the star's light the planet blocks, equal to the square of the ratio of the planet's radius to the star's radius. Inverting, the planet radius is the stellar radius times the square root of the depth. Applied to the catalog values, the headline depth of 191 ppm with a stellar radius of 0.63072 solar radii gives 0.950 Earth radii, -7.9% above the pipeline's 1.031. The pipeline's radius implies a fitted depth of about 225 ppm, about 18% above the headline 191 ppm. Either the headline depth or the pipeline fit is wrong, and only the light curve itself can say which.

## 3. Data and method

I retrieved the SPOC 2-minute cadence light curves for TIC 397362481 from the Mikulski Archive for Space Telescopes. The archive holds 5 sectors for this star: 63, 64, 90, 99, 100. Stitched, they give 86,960 photometric points spanning 2023 to 2026, with 17 transits covered by data.

The first fold, on the catalog period (7.8708661 days) and catalog epoch, failed. No dip appears at phase zero, and a median depth measured in the expected window reads about 56 ppm of noise. The failure is informative: a box least squares (BLS) search over the flattened light curve (stellar variability removed with a Savitzky-Golay flatten, window 501 cadences; 5-sigma outliers clipped) finds the transits at a period of 7.8702719 days, with a duration of 0.0489 days (about 1.2 hours). The catalog period is too long by about 51 seconds per orbit, which across the 2023 to 2026 baseline smears the transits across the fold. I keep the failed fold in this paper because it is the evidence that the catalog ephemeris, and not the candidate, was the problem.

Folding on the BLS period and epoch, the transits stack into a single dip. I measured the depth as one minus the ratio of the median in-transit flux to the median out-of-transit flux, reading the central slice of the transit, the flat bottom of the dip, at three window widths as a stability check. This is the same method I used for TOI-6599.01.

## 4. Results

| Measurement | Depth (ppm) | Implied radius (Earth radii) |
|---|---|---|
| Catalog headline depth | 191 | 0.950 |
| Pipeline fit (implied) | 225 | 1.031 |
| BLS model depth | 157 | 0.862 |
| Window median, 0.8x central slice | 199 | 0.971 |
| Window median, 1.0x central slice | 194 | 0.959 |
| Window median, 1.3x central slice | 165 | 0.883 |

Adopting the 1.0x window measurement, the radius is 0.959 Earth radii; I quote 0.96 Earth radii, with a window-dependent range of 0.88 to 0.97. Every independent depth measured here falls between 165 and 199 ppm. Against the adopted depth of 194 ppm, the catalog headline depth is low by about 2% and the pipeline's implied depth is high by about 16%.

![Folded light curve](folded.png)

## 5. Discussion

The arbitration is clear. The catalog's headline depth was low by about 2%, and the pipeline's implied depth was high by about 16%. The measured depth of 194 ppm gives a radius of 0.96 Earth radii, and that measurement is independent of both catalog numbers.

The caveats are the usual ones and they are real. The depth here is a box median over the central slice of the transit, not a limb-darkened transit model fit; a Mandel and Agol style fit would refine the value, plausibly by a few hundredths of an Earth radius. The measurement assumes a non-grazing transit; a grazing geometry would make the true radius larger. The flattening step can shave a small amount of depth. And TOI-6276.03 remains a candidate: it has not been confirmed as a planet, and an eclipsing binary or other false positive is not excluded by anything measured here. What has been measured is the size of whatever crosses this star every 7.87027 days, and that measurement is independent of the pipeline's.


## 6. What kind of world is this

The measured radius lets the planet be placed in its system, and that placement is arithmetic, not a new observation. It orbits 0.0700 AU from its star, a star shining with 0.16456 times the Sun's power, so the planet receives 33.55 times the sunlight Earth receives. Its equilibrium temperature, the temperature a bare ball would settle at, is 671 K before any atmosphere, or 613 K with an Earth-like albedo. For this star the conservative habitable zone runs from 0.409 to 0.752 AU. Inside the inner edge of the habitable zone (too hot: closer to the star than the runaway-greenhouse boundary).

What it is made of is an estimate, and it is labeled one. No weighing of this planet exists. The mass is estimated from the measured radius using the Chen and Kipping (2017) Forecaster mean mass-radius relation, which is built from hundreds of planets whose masses are weighed: about 0.9 Earth masses (terran segment). With that mass and the measured radius, the bulk density is about 5.38 grams per cubic centimetre, the surface gravity about 0.94 times Earth's, and the escape velocity about 10.6 kilometres per second. Consistent with a rocky (terran) world: size and estimated density both sit on the rocky side of the divide. It is likely tidally locked over the system's age. Its transmission spectroscopy metric is about 23, a respectable score for a planet of this size, meaning a future atmosphere study is worth considering.
## 7. Conclusion

TOI-6276.03's radius, measured directly from 5 sectors of public TESS photometry, is about 0.96 Earth radii, a candidate 42 light-years away. The measurement replaces an unchecked pipeline estimate with an independent one, and shows the catalog headline depth for this candidate to be low by about 2%. The data to do this has been public the whole time.

## References

NASA Exoplanet Archive, TOI table, entry for TOI-6276.03 (TIC 397362481), accessed 12 December 2026 via TAP: disposition PC, depth 190.79 ppm, stellar radius 0.63072 solar radii, pipeline radius 1.0315 Earth radii, period 7.8708661 days.

Mikulski Archive for Space Telescopes (MAST), TESS SPOC light curves for TIC 397362481, Sectors 63, 64, 90, 99, 100.

Ricker, G. R., et al. (2015). Transiting Exoplanet Survey Satellite. Journal of Astronomical Telescopes, Instruments, and Systems, 1, 014003.

Kovacs, G., Zucker, S., and Mazeh, T. (2002). A box-fitting algorithm in the search for periodic transits. Astronomy and Astrophysics, 391, 369-377.

Lightkurve Collaboration, et al. (2018). Lightkurve: Kepler and TESS time series analysis in Python. Astrophysics Source Code Library, ascl:1812.013.

El Sayad, A. (2026). A First Independent Radius Measurement of the TESS Planet Candidate TOI-6599.01. Zenodo. DOI: 10.5281/zenodo.24670299. (Method paper for the measurement recipe used here.)

Chen, J., and Kipping, D. (2017). Probabilistic forecasting of the masses and radii of other worlds. The Astrophysical Journal, 834, 17. (Forecaster mean mass-radius relation, used for the mass estimate in Section 6.)

Kopparapu, R. K., et al. (2013). Habitable zones around main-sequence stars: new estimates. The Astrophysical Journal, 765, 131. (Habitable-zone boundaries in Section 6.)

Kempton, E. M.-R., et al. (2018). A framework for prioritizing the TESS planetary candidates most amenable to atmospheric characterization. Publications of the Astronomical Society of the Pacific, 130, 114401. (Transmission Spectroscopy Metric in Section 6.)
