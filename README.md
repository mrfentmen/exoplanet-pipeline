# exoplanet-pipeline

Del's exoplanet radius pipeline. Given a TESS Object of Interest (TOI) number,
it measures the candidate's radius from the public SPOC light curves, works out
what kind of world it is, and drafts a paper in the format of del's published
TOI-6599.01 measurement. It runs on GitHub Actions (this repo is public, so the
minutes are free) — no local machine required.

## The method (del's recipe, exactly)

The measure stage generalizes del's hand method from the TOI-6599.01 work:

1. Pull the candidate's catalog card from the NASA Exoplanet Archive TOI table
   (period, epoch, headline depth, stellar radius). If the archive is down, fall
   back to the seeded `catalog-cache.json` and say so.
2. Download the public SPOC 2-minute TESS light curves from MAST, stitch and
   normalize.
3. Try the catalog-ephemeris fold first.
4. Flatten stellar variability and run a Box Least Squares search around the
   catalog period; re-fold on the data-derived ephemeris.
5. Measure the depth by window medians at 0.8x / 1.0x / 1.3x the half-duration
   window (del's stability test) and turn depth into a radius:
   Rp = R_star x sqrt(depth).

The derive stage then computes the orbit (Kepler), luminosity, insolation,
equilibrium temperature, Kopparapu habitable-zone position, a Chen & Kipping
Forecaster mass estimate with density/gravity/escape velocity, composition
class, tidal-locking assessment, and the Kempton Transmission Spectroscopy
Metric — measurements and estimates kept in separate boxes.

The paper stage reads the run's JSON files and writes a full draft
(`paper.md` and a typeset `paper-DRAFT.pdf`). **Nothing is deposited anywhere
by this pipeline.** Drafts stop at del's desk, under his read-first rule.

## How to run it

Actions tab → **Measure a planet** → Run workflow → type the TOI
(e.g. `6599.01`), optionally a TIC override → Run.

The run folder lands in `outputs/toi-<TOI>/` in this repo and as a downloadable
artifact on the run page. If a stage fails (a one-transit target with no
derivable period is the known case), whatever the run produced is still
committed, with the failure named in `WORKFLOW-STATUS.md` — an honest failure
is a result here and is filed like one.

## Files

- `measure.py` — the measure stage (`--toi`, optional `--tic`)
- `derive.py` — the derive stage (`--run runs/toi-<TOI>`)
- `paper.py` — the paper stage (`--run runs/toi-<TOI>`)
- `catalog-cache.json` — seeded catalog cards / archive-outage fallback
- `requirements.txt` — pinned to the locally verified versions, on purpose
