# Results so far

Written 2026-12-16 from docs/STATUS.md, README.md and docs/INJECTION_PLAN.md. Every number below is taken from those files or computed from them, and anything I could not find there is marked as unknown. The short version is that nothing has been found, and that the limit we can state is an upper bound that rests on a completeness we have not measured.

## 1. What was scanned

The first part is Euclid Q1 in the three Euclid Deep Fields (EDF-N, EDF-F and EDF-S). The scan ran over circles of 18 arcmin that had tile coverage, 51 of them in EDF-N. The number of circles in EDF-F and EDF-S is unknown, because STATUS.md only gives the pairs scored there. Each close pair was judged twice in the sense that the pairs split into two halves. In the first pass half of the pairs inside the tile were judged and the other half served as mining negatives, in the second pass the halves swapped roles.

| Pass | Pairs scored | Flagged | Effective area |
| --- | --- | --- | --- |
| First pass, EDF-N (51 circles) | 1753 | 137 (8%) | part of the 7.7 deg2 |
| First pass, EDF-F and EDF-S (after the second try for circles with read timeouts) | 938 | 115 | part of the 7.7 deg2 |
| First pass, total | not stated as one sum | not stated as one sum | 7.7 deg2 |
| Second pass (the former mining negatives, after merging duplicates) | 2513 | 248 | 7.3 deg2 |
| Q1 total | | | about 15 deg2 |

Overlapping circles count twice in the area, so the 15 deg2 is not corrected for that. The area per field is unknown.

The second part is a pilot of Euclid DR1 (released 12 November 2026, about 1900 deg2 of the wide survey in total). I collected 462 wide-survey tiles, about 100 deg2, with 6929 close pairs (0.3 to 2 arcsec, flux at least 3 uJy, flux ratio at most 3) and 5134 plain backgrounds. With the Q1 part the effective area is about 115 deg2. The full 1900 deg2 run is not done and needs a new OK from Erik.

## 2. The chain and what was measured at each step

**Catalogue pairs.** A figure eight is two cores about an arcsec apart, so I start from the catalogue and not from every pixel. In 8 arcmin around EDF-N there are 25743 sources and 25 close pairs of 0.3 to 2 arcsec. In 20 arcmin there are 164315 sources and 137 pairs, 88 of them inside the tile. In EDF-F the same size gives 129638 sources and 99 pairs, 67 inside the tile. That is roughly 100 to 150 pairs in 20 arcmin around a field centre. A per deg2 figure for the pairs is not stated anywhere in the files. The only count I can compute is for the DR1 pilot, 6929 pairs over about 100 deg2, which is about 69 per deg2, and I mark that as my own division and not a measured rate. The catalogue also splits a real figure eight into more than two sources or into one, so the pair route may miss exactly the object we want.

**Net recall on planted systems.** The net is trained on planted figure eights in real backgrounds, with half of the real pairs as negatives (mining). Recall is measured on held-out backgrounds at a logit of 2.2.

- Overall: 0.93 (first measurement), 0.95 with the ring share range 0.1 to 0.6, 0.97 in the later run with the curves below. For DR1 the two nets reach 0.86 and 0.95.
- By separation, EDF-N circle: 0.89 for 3 to 8 px, 0.99 for 8 to 14, 1.00 for 14 to 20, 0.98 for 20 to 30.
- By flux per core: 0.78 for 100 to 200, 0.99 for 200 to 400, 1.00 for 400 to 1000. Below 100 is not measured because the net is trained from 100 up.
- Plain backgrounds flagged: 3% to 10% depending on the run, 3% and 6% for the two DR1 nets.

**Flagged counts.** Without mining 77% of the EDF-N pairs were flagged (68 of 88), with mining it falls to 23% on the first field, 9% in EDF-F and 6 to 8% in the later EDF-N runs. In the final Q1 passes 137 plus 115 were flagged in the first pass and 248 in the second pass. In DR1, 13 of 6929 pairs are above a logit of 2.2.

**Eyeball review.** I looked at every flagged pair on picture sheets: all 137 in EDF-N, all 115 in EDF-F and EDF-S, all 248 of the second pass, and the 13 flagged DR1 pairs plus the next 27. They are close galaxy pairs, mergers, spirals with a bright knot, star-galaxy overlaps, a few edge-on discs, one cosmic-ray artefact and one edge-on disc with masked pixels. A few show a faint round halo or arc (EDF-F and EDF-S #55 and #77, second pass rows 87, 91, 217 and 233), and none shows two rings touching. The short list of five in EDF-N was checked in the wider VIS view and in NISP J and all five look ordinary. Result: no candidate in Q1 and none in the DR1 pilot.

**Injection test (catalogue part).** inject_completeness.py plants two cores in 745 real DR1 cutouts from 60 tiles and asks a simple peak finder to split them (3 trials each, peak height 20 sigma, matching radius 1.5 px = 0.15 arcsec).

- Below 0.6 arcsec the pairs split 100%, 89% and 69% for flux ratios 1 to 1.5, 1.5 to 2 and 2 to 3, and up to 30% merge.
- Between 0.6 and 2 arcsec 82 to 96% split, and up to 18% count as shredded, partly because of real neighbours.
- Earlier version: 0.97 to 1.00 split at 0.6 arcsec and wider. The result barely changes between 10, 20 and 50 sigma, and faint rings change it by a few points.
- Control with nothing planted: 0.9% of trials have a peak inside the matching radius, none looks like a pair.
- An earlier separate estimate with scripts/catalogue_resolution.py gave 0.82 to 0.87, where the pair window alone costs 12%. Together with the net recall that gave about 0.8 for the whole chain on planted systems.

This is a stand-in for the MER deblender with idealised Gaussian cores, so the real value can only be lower.

**Infinity-galaxy detection test.** The Infinity galaxy (COSMOS-Web tile A2) scores 1.0 when binned by 3, but 2 of 24 random JWST cutouts do too. Shown to the trained net as Euclid would see it (blurred to the VIS PSF, resampled to 0.1 arcsec, noise added), the logit is -2.7 at a total flux of 200 (0 of 10 noise draws above 2.2), 5.1 at 500, 8.4 at 1000 and 8.2 at 3000, with 100% of the draws above 2.2 for 500 and up. A 21 mag galaxy in VIS is roughly 700 in these units, so the net finds the one real example at a brightness Euclid could detect. The caveats are that it is one object, seen in F150W and not in the VIS band, and the net was not trained on it. Whether MER lists it as one source, two or more is unknown, the catalogue query at its position has not been done (and I do not know if it lies in the released area).

## 3. The limit

With no confirmed figure eight, the 95% upper limit on the number per square degree is

limit = 3.0 / (A_eff x completeness)

where 3.0 is the Poisson 95% upper limit for zero events, A_eff is the effective area in deg2, and the completeness is the net recall on planted systems times the share of real figure eights that the catalogue lists as a close pair.

| Completeness | A_eff = 15 deg2 (Q1 only) | A_eff = 115 deg2 (Q1 plus DR1 pilot) |
| --- | --- | --- |
| 0.3 | 0.67 | 0.087 |
| 0.5 | 0.40 | 0.052 |
| 0.8 | 0.25 | 0.033 |

Values are figure eights per deg2. They match the numbers in STATUS.md (0.4 and 0.25 for 15 deg2, about 0.05 and 0.03 for 115 deg2). The row for 0.3 is not quoted in STATUS.md and is computed here. The number I quote is 0.05 per deg2 at a completeness of 0.5. Using a lifetime of 45 Myr (observed 38 to 50, range 20 to 100), rate_conversion.py turns the DR1 pilot limit into a density limit of 1.0e-8 per Mpc3 and a formation-rate limit of 2.3e-7 per Mpc3 per Gyr (Planck18, redshift 0.9 to 1.4), about ten times tighter than the Q1-only number. Those depend on the lifetime and on the completeness of 0.5.

## 4. What is not measured yet

- The share of real figure eights that MER lists as a close pair is not measured. No paper gives the MER completeness against separation at 0.3 to 2 arcsec, so the number has to be ours. The 0.5 is therefore an assumption, supported only by the injection test, which is an upper bound.
- The planted systems are easier than real ones. The cores are idealised Gaussians, while the Infinity galaxy has bright nuclei in a bulge (the Sersic family is planned and not run). The ring share was widened to 0.1 to 0.6 and the recall did not change, which only partly addresses this.
- The peak finder is not the MER deblender, and real shapes are worse than planted ones.
- Faint systems below a flux of 100 per core and pairs closer than 0.6 arcsec are weak or unmeasured spots.
- The Infinity galaxy has not been checked in the released catalogues. The net test used one object in a different band.
- The pair route may miss figure eights that the catalogue splits into three or more sources or lists as one, and a source-free route on the image is not built.
- The X-ray and radio gap match was never run on a real candidate, because there is none. Per-field areas for EDF-F and EDF-S are unknown, and the area count has overlapping circles counted twice.

The limit is an upper bound on what we know in the sense that every unmeasured factor can only lower the real completeness, which raises the true limit above the number we quote. A real rate above 0.05 per deg2 is therefore not excluded if the catalogue step is worse than 0.5. The 0.5 is also a statement for the pair route only.

## 5. What would change it

From INJECTION_PLAN.md, none of which has been run:

- If a SourceXtractor++ run with a guessed MER configuration and Sersic cores with rings splits at 0.5 or more across 0.3 to 2 arcsec, 0.5 is supported and the limit stays near 0.05 per deg2. If it is 0.8 or more and agrees with real pairs, it could move to 0.03, but I would still quote 0.5.
- If it gives 0.2 to 0.3, the limit moves to 0.1 to 0.15 per deg2 and we should say the search is weak below about 0.6 arcsec.
- If MER lists the Infinity galaxy as one source or as three or more, the limit holds only for the pair route and a second route on the image would be needed.
- The full 1900 deg2 DR1 run would lower the limit by roughly the area ratio, if it also finds nothing. At 1900 deg2 and 0.5 that would be 3.0 / (1900 x 0.5), about 0.003 per deg2 (my computation, not a measured result). It needs a new OK from Erik.
- A real figure eight found by eye in the flagged lists would turn the limit into a rate, and the X-ray and radio match would then be the next step.

## Summary

- About 15 deg2 of Q1 and about 100 deg2 of DR1 pilot were scanned, every flagged pair was looked at by eye, and no figure eight was found.
- The 95% limit is 3.0 / (A_eff x completeness), which is 0.4 per deg2 for Q1 alone and about 0.05 per deg2 for 115 deg2 at a completeness of 0.5 (0.03 at 0.8).
- The completeness of the catalogue step is the open number and the stand-in tests are an upper bound, so the real limit may be higher until the plan in docs/INJECTION_PLAN.md is run.
