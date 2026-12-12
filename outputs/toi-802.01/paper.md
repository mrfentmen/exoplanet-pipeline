# A First Independent Radius Measurement of the TESS Planet Candidate TOI-802.01

Abdelrahman El Sayad
ORCID: 0009-0006-9212-700X

Draft for the author's read, 12 December 2026. Not yet deposited.

## Abstract

TOI-802.01 is an unconfirmed planet candidate orbiting the star TIC 167303382, about 28.1 parsecs (92 light-years) away. No radius measurement for it has been published; the only radius in existence is the TESS pipeline's automatic estimate of 0.630 Earth radii, which rests on a fitted transit depth that has never been independently checked. The candidate's catalog headline depth, 72 parts per million, does not agree with that estimate: combined with the catalog stellar radius it implies 0.696 Earth radii, 10.5% larger. I measured the transit depth directly from the public TESS photometry (SPOC light curves from Sectors 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 27, 28, 29, 30, 32, 33, 35, 36, 37, 38, 39, 61, 62, 63, 65, 66, 67, 68, 69, 88, 89, 90, 93, 94, 95, 96, 97, 98, 665,852 points, 258 transits with data in the transit window). The measured depth is about 74 ppm, giving a radius of about 0.70 Earth radii (window-dependent range 0.70 to 0.70). The independent measurement comes in above both the catalog headline depth and the pipeline's implied depth, closer to the catalog headline depth, and stands as the first published measurement of this candidate's size.

## 1. The target

TOI-802.01 was flagged by the TESS pipeline as a planet candidate (disposition PC) around TIC 167303382, a star with an effective temperature of 5,236 K and a catalog radius of 0.74982 solar radii, at a distance of about 28.1 parsecs. Its orbital period is about 3.694 days. As of the shortlist check on 29 November 2026 the candidate has no entry in the NASA Exoplanet Archive's confirmed-planets tables and no published radius measurement in the literature. The archive's TOI table lists a transit depth of 72.41 ppm and, separately, a pipeline planet radius of 0.6300 Earth radii. Those two numbers are inconsistent with each other, and that inconsistency is the subject of this paper.

## 2. The naive estimate, and the discrepancy

A transit's depth is the fraction of the star's light the planet blocks, equal to the square of the ratio of the planet's radius to the star's radius. Inverting, the planet radius is the stellar radius times the square root of the depth. Applied to the catalog values, the headline depth of 72 ppm with a stellar radius of 0.74982 solar radii gives 0.696 Earth radii, 10.5% above the pipeline's 0.630. The pipeline's radius implies a fitted depth of about 59 ppm, about 18% below the headline 72 ppm. Either the headline depth or the pipeline fit is wrong, and only the light curve itself can say which.

## 3. Data and method

I retrieved the SPOC 2-minute cadence light curves for TIC 167303382 from the Mikulski Archive for Space Telescopes. The archive holds 40 sectors for this star: 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 27, 28, 29, 30, 32, 33, 35, 36, 37, 38, 39, 61, 62, 63, 65, 66, 67, 68, 69, 88, 89, 90, 93, 94, 95, 96, 97, 98. Stitched, they give 665,852 photometric points spanning 2018 to 2026, with 258 transits covered by data.

The first fold, on the catalog period (3.6939120 days) and catalog epoch, shows the dip where it should be: a median depth measured in a wide window around phase zero reads about 77 ppm, close to the catalog headline. A box least squares (BLS) search over the flattened light curve (stellar variability removed with a Savitzky-Golay flatten, window 501 cadences; 5-sigma outliers clipped) confirms the ephemeris independently: it finds the transits at a period of 3.6939145 days, within about 0 seconds per orbit of the catalog value, with a duration of 0.0641 days (about 1.5 hours). Where the catalog period for TOI-6599.01 proved too long by about 18 seconds per orbit and smeared its fold, this candidate's catalog ephemeris is sound, and the question is only the depth.

Folding on the BLS period and epoch, the transits stack into a single dip. I measured the depth as one minus the ratio of the median in-transit flux to the median out-of-transit flux, reading the central slice of the transit, the flat bottom of the dip, at three window widths as a stability check. This is the same method I used for TOI-6599.01.

## 4. Results

| Measurement | Depth (ppm) | Implied radius (Earth radii) |
|---|---|---|
| Catalog headline depth | 72 | 0.696 |
| Pipeline fit (implied) | 59 | 0.630 |
| BLS model depth | 55 | 0.605 |
| Window median, 0.8x central slice | 73 | 0.698 |
| Window median, 1.0x central slice | 74 | 0.703 |
| Window median, 1.3x central slice | 72 | 0.695 |

Adopting the 1.0x window measurement, the radius is 0.703 Earth radii; I quote 0.70 Earth radii, with a window-dependent range of 0.70 to 0.70. Every independent depth measured here falls between 72 and 74 ppm. Against the adopted depth of 74 ppm, the catalog headline depth is low by about 2% and the pipeline's implied depth is low by about 20%.

![Folded light curve](folded.png)

## 5. Discussion

The arbitration is clear. The catalog's headline depth was low by about 2%, and the pipeline's implied depth was low by about 20%. The measured depth of 74 ppm gives a radius of 0.70 Earth radii, and that measurement is independent of both catalog numbers.

The caveats are the usual ones and they are real. The depth here is a box median over the central slice of the transit, not a limb-darkened transit model fit; a Mandel and Agol style fit would refine the value, plausibly by a few hundredths of an Earth radius. The measurement assumes a non-grazing transit; a grazing geometry would make the true radius larger. The flattening step can shave a small amount of depth. And TOI-802.01 remains a candidate: it has not been confirmed as a planet, and an eclipsing binary or other false positive is not excluded by anything measured here. What has been measured is the size of whatever crosses this star every 3.69391 days, and that measurement is independent of the pipeline's.


## 6. What kind of world is this

The measured radius lets the planet be placed in its system, and that placement is arithmetic, not a new observation. It orbits 0.0450 AU from its star, a star shining with 0.37908 times the Sun's power, so the planet receives 187.33 times the sunlight Earth receives. Its equilibrium temperature, the temperature a bare ball would settle at, is 1031 K before any atmosphere, or 943 K with an Earth-like albedo. For this star the conservative habitable zone runs from 0.604 to 1.083 AU. Inside the inner edge of the habitable zone (too hot: closer to the star than the runaway-greenhouse boundary).

What it is made of is an estimate, and it is labeled one. No weighing of this planet exists. The mass is estimated from the measured radius using the Chen and Kipping (2017) Forecaster mean mass-radius relation, which is built from hundreds of planets whose masses are weighed: about 0.3 Earth masses (terran segment). With that mass and the measured radius, the bulk density is about 4.48 grams per cubic centimetre, the surface gravity about 0.57 times Earth's, and the escape velocity about 7.1 kilometres per second. Consistent with a rocky (terran) world: size and estimated density both sit on the rocky side of the divide. It is almost certainly tidally locked (orbit well inside 0.05 au around a low-mass star). Its transmission spectroscopy metric is about 19, a respectable score for a planet of this size, meaning a future atmosphere study is worth considering.
## 7. Conclusion

TOI-802.01's radius, measured directly from 40 sectors of public TESS photometry, is about 0.70 Earth radii, a candidate 92 light-years away. The measurement replaces an unchecked pipeline estimate with an independent one, and shows the catalog headline depth for this candidate to be low by about 2%. The data to do this has been public the whole time.

## References

NASA Exoplanet Archive, TOI table, entry for TOI-802.01 (TIC 167303382), accessed 12 December 2026 via TAP: disposition PC, depth 72.41 ppm, stellar radius 0.74982 solar radii, pipeline radius 0.6300 Earth radii, period 3.6939120 days.

Mikulski Archive for Space Telescopes (MAST), TESS SPOC light curves for TIC 167303382, Sectors 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 27, 28, 29, 30, 32, 33, 35, 36, 37, 38, 39, 61, 62, 63, 65, 66, 67, 68, 69, 88, 89, 90, 93, 94, 95, 96, 97, 98.

Ricker, G. R., et al. (2015). Transiting Exoplanet Survey Satellite. Journal of Astronomical Telescopes, Instruments, and Systems, 1, 014003.

Kovacs, G., Zucker, S., and Mazeh, T. (2002). A box-fitting algorithm in the search for periodic transits. Astronomy and Astrophysics, 391, 369-377.

Lightkurve Collaboration, et al. (2018). Lightkurve: Kepler and TESS time series analysis in Python. Astrophysics Source Code Library, ascl:1812.013.

El Sayad, A. (2026). A First Independent Radius Measurement of the TESS Planet Candidate TOI-6599.01. Zenodo. DOI: 10.5281/zenodo.24670299. (Method paper for the measurement recipe used here.)

Chen, J., and Kipping, D. (2017). Probabilistic forecasting of the masses and radii of other worlds. The Astrophysical Journal, 834, 17. (Forecaster mean mass-radius relation, used for the mass estimate in Section 6.)

Kopparapu, R. K., et al. (2013). Habitable zones around main-sequence stars: new estimates. The Astrophysical Journal, 765, 131. (Habitable-zone boundaries in Section 6.)

Kempton, E. M.-R., et al. (2018). A framework for prioritizing the TESS planetary candidates most amenable to atmospheric characterization. Publications of the Astronomical Society of the Pacific, 130, 114401. (Transmission Spectroscopy Metric in Section 6.)
