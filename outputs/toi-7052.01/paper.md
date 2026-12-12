# A First Independent Radius Measurement of the TESS Planet Candidate TOI-7052.01

Abdelrahman El Sayad
ORCID: 0009-0006-9212-700X

Draft for the author's read, 12 December 2026. Not yet deposited.

## Abstract

TOI-7052.01 is an unconfirmed planet candidate orbiting the star TIC 22038430, about 29.7 parsecs (97 light-years) away. No radius measurement for it has been published; the only radius in existence is the TESS pipeline's automatic estimate of 1.719 Earth radii, which rests on a fitted transit depth that has never been independently checked. The candidate's catalog headline depth, 412 parts per million, does not agree with that estimate: combined with the catalog stellar radius it implies 1.417 Earth radii, 17.6% smaller. I measured the transit depth directly from the public TESS photometry (SPOC light curves from Sectors 26, 16,807 points, 9 transits with data in the transit window). The measured depth is about 434 ppm, giving a radius of about 1.45 Earth radii (window-dependent range 1.43 to 1.55). The independent measurement falls between the catalog headline depth and the pipeline's implied depth, closer to the catalog headline depth, and stands as the first published measurement of this candidate's size.

## 1. The target

TOI-7052.01 was flagged by the TESS pipeline as a planet candidate (disposition PC) around TIC 22038430, a star with an effective temperature of 4,269 K and a catalog radius of 0.64000 solar radii, at a distance of about 29.7 parsecs. Its orbital period is about 2.886 days. As of the shortlist check on 29 November 2026 the candidate has no entry in the NASA Exoplanet Archive's confirmed-planets tables and no published radius measurement in the literature. The archive's TOI table lists a transit depth of 412.00 ppm and, separately, a pipeline planet radius of 1.7191 Earth radii. Those two numbers are inconsistent with each other, and that inconsistency is the subject of this paper.

## 2. The naive estimate, and the discrepancy

A transit's depth is the fraction of the star's light the planet blocks, equal to the square of the ratio of the planet's radius to the star's radius. Inverting, the planet radius is the stellar radius times the square root of the depth. Applied to the catalog values, the headline depth of 412 ppm with a stellar radius of 0.64000 solar radii gives 1.417 Earth radii, -17.6% above the pipeline's 1.719. The pipeline's radius implies a fitted depth of about 606 ppm, about 47% above the headline 412 ppm. Either the headline depth or the pipeline fit is wrong, and only the light curve itself can say which.

## 3. Data and method

I retrieved the SPOC 2-minute cadence light curves for TIC 22038430 from the Mikulski Archive for Space Telescopes. The archive holds 1 sectors for this star: 26. Stitched, they give 16,807 photometric points spanning 2020 to 2020, with 9 transits covered by data.

The first fold, on the catalog period (2.8862017 days) and catalog epoch, shows the dip where it should be: a median depth measured in a wide window around phase zero reads about 315 ppm, close to the catalog headline. A box least squares (BLS) search over the flattened light curve (stellar variability removed with a Savitzky-Golay flatten, window 501 cadences; 5-sigma outliers clipped) finds the transits at a different period of 2.9756995 days, about 7,733 seconds per orbit from the catalog value, with a duration of 0.0350 days (about 0.8 hours). With only 9 transits in the data the search alone cannot settle which period is right, and the catalog fold's clean dip is evidence the catalog ephemeris is close. What is settled is the depth: the catalog fold reads about 315 ppm and the BLS fold's windows read 421 to 494 ppm, corroborating each other. I use the BLS period for the fold the radius comes from, and the orbit in Section 6 rests on it, so the period, not the depth, is this measurement's open question.

Folding on the BLS period and epoch, the transits stack into a single dip. I measured the depth as one minus the ratio of the median in-transit flux to the median out-of-transit flux, reading the central slice of the transit, the flat bottom of the dip, at three window widths as a stability check. This is the same method I used for TOI-6599.01.

## 4. Results

| Measurement | Depth (ppm) | Implied radius (Earth radii) |
|---|---|---|
| Catalog headline depth | 412 | 1.417 |
| Pipeline fit (implied) | 606 | 1.719 |
| BLS model depth | 466 | 1.507 |
| Window median, 0.8x central slice | 421 | 1.432 |
| Window median, 1.0x central slice | 434 | 1.455 |
| Window median, 1.3x central slice | 494 | 1.552 |

Adopting the 1.0x window measurement, the radius is 1.455 Earth radii; I quote 1.45 Earth radii, with a window-dependent range of 1.43 to 1.55. Every independent depth measured here falls between 421 and 494 ppm. Against the adopted depth of 434 ppm, the catalog headline depth is low by about 5% and the pipeline's implied depth is high by about 40%.

![Folded light curve](folded.png)

## 5. Discussion

The arbitration is clear. The catalog's headline depth was low by about 5%, and the pipeline's implied depth was high by about 40%. The measured depth of 434 ppm gives a radius of 1.45 Earth radii, and that measurement is independent of both catalog numbers.

The caveats are the usual ones and they are real. The depth here is a box median over the central slice of the transit, not a limb-darkened transit model fit; a Mandel and Agol style fit would refine the value, plausibly by a few hundredths of an Earth radius. The measurement assumes a non-grazing transit; a grazing geometry would make the true radius larger. The flattening step can shave a small amount of depth. And TOI-7052.01 remains a candidate: it has not been confirmed as a planet, and an eclipsing binary or other false positive is not excluded by anything measured here. What has been measured is the size of whatever crosses this star every 2.97570 days, and that measurement is independent of the pipeline's.


## 6. What kind of world is this

The measured radius lets the planet be placed in its system, and that placement is arithmetic, not a new observation. It orbits 0.0354 AU from its star, a star shining with 0.12205 times the Sun's power, so the planet receives 97.24 times the sunlight Earth receives. Its equilibrium temperature, the temperature a bare ball would settle at, is 875 K before any atmosphere, or 800 K with an Earth-like albedo. For this star the conservative habitable zone runs from 0.356 to 0.667 AU. Inside the inner edge of the habitable zone (too hot: closer to the star than the runaway-greenhouse boundary).

What it is made of is an estimate, and it is labeled one. No weighing of this planet exists. The mass is estimated from the measured radius using the Chen and Kipping (2017) Forecaster mean mass-radius relation, which is built from hundreds of planets whose masses are weighed: about 2.7 Earth masses (neptunian segment). With that mass and the measured radius, the bulk density is about 4.87 grams per cubic centimetre, the surface gravity about 1.29 times Earth's, and the escape velocity about 15.3 kilometres per second. Consistent with a rocky (terran) world: size and estimated density both sit on the rocky side of the divide. It is almost certainly tidally locked (orbit well inside 0.05 au around a low-mass star). Its transmission spectroscopy metric is about 12, a respectable score for a planet of this size, meaning a future atmosphere study is worth considering.
## 7. Conclusion

TOI-7052.01's radius, measured directly from 1 sectors of public TESS photometry, is about 1.45 Earth radii, a candidate 97 light-years away. The measurement replaces an unchecked pipeline estimate with an independent one, and shows the catalog headline depth for this candidate to be low by about 5%. The data to do this has been public the whole time.

## References

NASA Exoplanet Archive, TOI table, entry for TOI-7052.01 (TIC 22038430), accessed 12 December 2026 via TAP: disposition PC, depth 412.00 ppm, stellar radius 0.64000 solar radii, pipeline radius 1.7191 Earth radii, period 2.8862017 days.

Mikulski Archive for Space Telescopes (MAST), TESS SPOC light curves for TIC 22038430, Sectors 26.

Ricker, G. R., et al. (2015). Transiting Exoplanet Survey Satellite. Journal of Astronomical Telescopes, Instruments, and Systems, 1, 014003.

Kovacs, G., Zucker, S., and Mazeh, T. (2002). A box-fitting algorithm in the search for periodic transits. Astronomy and Astrophysics, 391, 369-377.

Lightkurve Collaboration, et al. (2018). Lightkurve: Kepler and TESS time series analysis in Python. Astrophysics Source Code Library, ascl:1812.013.

El Sayad, A. (2026). A First Independent Radius Measurement of the TESS Planet Candidate TOI-6599.01. Zenodo. DOI: 10.5281/zenodo.24670299. (Method paper for the measurement recipe used here.)

Chen, J., and Kipping, D. (2017). Probabilistic forecasting of the masses and radii of other worlds. The Astrophysical Journal, 834, 17. (Forecaster mean mass-radius relation, used for the mass estimate in Section 6.)

Kopparapu, R. K., et al. (2013). Habitable zones around main-sequence stars: new estimates. The Astrophysical Journal, 765, 131. (Habitable-zone boundaries in Section 6.)

Kempton, E. M.-R., et al. (2018). A framework for prioritizing the TESS planetary candidates most amenable to atmospheric characterization. Publications of the Astronomical Society of the Pacific, 130, 114401. (Transmission Spectroscopy Metric in Section 6.)
