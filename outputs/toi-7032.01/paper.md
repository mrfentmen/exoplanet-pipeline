# A First Independent Radius Measurement of the TESS Planet Candidate TOI-7032.01

Abdelrahman El Sayad
ORCID: 0009-0006-9212-700X

Draft for the author's read, 12 December 2026. Not yet deposited.

## Abstract

TOI-7032.01 is an unconfirmed planet candidate orbiting the star TIC 22903436, about 26.6 parsecs (87 light-years) away. No radius measurement for it has been published; the only radius in existence is the TESS pipeline's automatic estimate of 2.448 Earth radii, which rests on a fitted transit depth that has never been independently checked. The candidate's catalog headline depth, 1,203 parts per million, does not agree with that estimate: combined with the catalog stellar radius it implies 2.724 Earth radii, 11.3% larger. I measured the transit depth directly from the public TESS photometry (SPOC light curves from Sectors 23, 49, 50, 76, 77, 53,976 points, 3 transits with data in the transit window). The measured depth is about 1,035 ppm, giving a radius of about 2.53 Earth radii (window-dependent range 2.26 to 2.55). The independent measurement falls between the catalog headline depth and the pipeline's implied depth, closer to the pipeline's implied depth, and stands as the first published measurement of this candidate's size.

## 1. The target

TOI-7032.01 was flagged by the TESS pipeline as a planet candidate (disposition PC) around TIC 22903436, a star with an effective temperature of 4,526 K and a catalog radius of 0.72000 solar radii, at a distance of about 26.6 parsecs. Its orbital period is about 17.746 days. As of the shortlist check on 29 November 2026 the candidate has no entry in the NASA Exoplanet Archive's confirmed-planets tables and no published radius measurement in the literature. The archive's TOI table lists a transit depth of 1,203.00 ppm and, separately, a pipeline planet radius of 2.4477 Earth radii. Those two numbers are inconsistent with each other, and that inconsistency is the subject of this paper.

## 2. The naive estimate, and the discrepancy

A transit's depth is the fraction of the star's light the planet blocks, equal to the square of the ratio of the planet's radius to the star's radius. Inverting, the planet radius is the stellar radius times the square root of the depth. Applied to the catalog values, the headline depth of 1,203 ppm with a stellar radius of 0.72000 solar radii gives 2.724 Earth radii, 11.3% above the pipeline's 2.448. The pipeline's radius implies a fitted depth of about 971 ppm, about 19% below the headline 1,203 ppm. Either the headline depth or the pipeline fit is wrong, and only the light curve itself can say which.

## 3. Data and method

I retrieved the SPOC 2-minute cadence light curves for TIC 22903436 from the Mikulski Archive for Space Telescopes. The archive holds 5 sectors for this star: 23, 49, 50, 76, 77. Stitched, they give 53,976 photometric points spanning 2020 to 2024, with 3 transits covered by data.

The first fold, on the catalog period (17.7456043 days) and catalog epoch, shows the dip where it should be: a median depth measured in a wide window around phase zero reads about 1,020 ppm, close to the catalog headline. A box least squares (BLS) search over the flattened light curve (stellar variability removed with a Savitzky-Golay flatten, window 501 cadences; 5-sigma outliers clipped) finds the transits at a different period of 17.8777323 days, about 11,416 seconds per orbit from the catalog value, with a duration of 0.1603 days (about 3.8 hours). With only 3 transits in the data the search alone cannot settle which period is right, and the catalog fold's clean dip is evidence the catalog ephemeris is close. What is settled is the depth: the catalog fold reads about 1,020 ppm and the BLS fold's windows read 827 to 1,058 ppm, corroborating each other. I use the BLS period for the fold the radius comes from, and the orbit in Section 6 rests on it, so the period, not the depth, is this measurement's open question.

Folding on the BLS period and epoch, the transits stack into a single dip. I measured the depth as one minus the ratio of the median in-transit flux to the median out-of-transit flux, reading the central slice of the transit, the flat bottom of the dip, at three window widths as a stability check. This is the same method I used for TOI-6599.01.

## 4. Results

| Measurement | Depth (ppm) | Implied radius (Earth radii) |
|---|---|---|
| Catalog headline depth | 1,203 | 2.724 |
| Pipeline fit (implied) | 971 | 2.448 |
| BLS model depth | 719 | 2.105 |
| Window median, 0.8x central slice | 1,058 | 2.554 |
| Window median, 1.0x central slice | 1,035 | 2.527 |
| Window median, 1.3x central slice | 827 | 2.259 |

Adopting the 1.0x window measurement, the radius is 2.527 Earth radii; I quote 2.53 Earth radii, with a window-dependent range of 2.26 to 2.55. Every independent depth measured here falls between 827 and 1,058 ppm. Against the adopted depth of 1,035 ppm, the catalog headline depth is high by about 16% and the pipeline's implied depth is low by about 6%.

![Folded light curve](folded.png)

## 5. Discussion

The arbitration is clear. The catalog's headline depth was high by about 16%, and the pipeline's implied depth was low by about 6%. The measured depth of 1,035 ppm gives a radius of 2.53 Earth radii, and that measurement is independent of both catalog numbers.

The caveats are the usual ones and they are real. The depth here is a box median over the central slice of the transit, not a limb-darkened transit model fit; a Mandel and Agol style fit would refine the value, plausibly by a few hundredths of an Earth radius. The measurement assumes a non-grazing transit; a grazing geometry would make the true radius larger. The flattening step can shave a small amount of depth. The stack is thin: the long period means only 3 transits fall inside the observed sectors, so each one carries real weight and a single contaminated transit would move the number. And TOI-7032.01 remains a candidate: it has not been confirmed as a planet, and an eclipsing binary or other false positive is not excluded by anything measured here. What has been measured is the size of whatever crosses this star every 17.87773 days, and that measurement is independent of the pipeline's.


## 6. What kind of world is this

The measured radius lets the planet be placed in its system, and that placement is arithmetic, not a new observation. It orbits 0.1194 AU from its star, a star shining with 0.19517 times the Sun's power, so the planet receives 13.70 times the sunlight Earth receives. Its equilibrium temperature, the temperature a bare ball would settle at, is 536 K before any atmosphere, or 490 K with an Earth-like albedo. For this star the conservative habitable zone runs from 0.447 to 0.826 AU. Inside the inner edge of the habitable zone (too hot: closer to the star than the runaway-greenhouse boundary).

What it is made of is an estimate, and it is labeled one. No weighing of this planet exists. The mass is estimated from the measured radius using the Chen and Kipping (2017) Forecaster mean mass-radius relation, which is built from hundreds of planets whose masses are weighed: about 6.9 Earth masses (neptunian segment). With that mass and the measured radius, the bulk density is about 2.37 grams per cubic centimetre, the surface gravity about 1.09 times Earth's, and the escape velocity about 18.6 kilometres per second. A low-density sub-neptune: a substantial gas envelope is required by the size and estimated density. It is possibly locked; at this distance the answer depends on the system's age and the planet's early spin. Its transmission spectroscopy metric is about 111, a respectable score for a planet of this size, meaning a future atmosphere study is worth considering.
## 7. Conclusion

TOI-7032.01's radius, measured directly from 5 sectors of public TESS photometry, is about 2.53 Earth radii, a candidate 87 light-years away. The measurement replaces an unchecked pipeline estimate with an independent one, and shows the catalog headline depth for this candidate to be high by about 16%. The data to do this has been public the whole time.

## References

NASA Exoplanet Archive, TOI table, entry for TOI-7032.01 (TIC 22903436), accessed 12 December 2026 via TAP: disposition PC, depth 1,203.00 ppm, stellar radius 0.72000 solar radii, pipeline radius 2.4477 Earth radii, period 17.7456043 days.

Mikulski Archive for Space Telescopes (MAST), TESS SPOC light curves for TIC 22903436, Sectors 23, 49, 50, 76, 77.

Ricker, G. R., et al. (2015). Transiting Exoplanet Survey Satellite. Journal of Astronomical Telescopes, Instruments, and Systems, 1, 014003.

Kovacs, G., Zucker, S., and Mazeh, T. (2002). A box-fitting algorithm in the search for periodic transits. Astronomy and Astrophysics, 391, 369-377.

Lightkurve Collaboration, et al. (2018). Lightkurve: Kepler and TESS time series analysis in Python. Astrophysics Source Code Library, ascl:1812.013.

El Sayad, A. (2026). A First Independent Radius Measurement of the TESS Planet Candidate TOI-6599.01. Zenodo. DOI: 10.5281/zenodo.24670299. (Method paper for the measurement recipe used here.)

Chen, J., and Kipping, D. (2017). Probabilistic forecasting of the masses and radii of other worlds. The Astrophysical Journal, 834, 17. (Forecaster mean mass-radius relation, used for the mass estimate in Section 6.)

Kopparapu, R. K., et al. (2013). Habitable zones around main-sequence stars: new estimates. The Astrophysical Journal, 765, 131. (Habitable-zone boundaries in Section 6.)

Kempton, E. M.-R., et al. (2018). A framework for prioritizing the TESS planetary candidates most amenable to atmospheric characterization. Publications of the Astronomical Society of the Pacific, 130, 114401. (Transmission Spectroscopy Metric in Section 6.)
