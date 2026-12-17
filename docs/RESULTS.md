# Results so far

Written 2026-12-16 and updated 2026-12-17 from docs/STATUS.md, README.md, docs/INJECTION_PLAN.md and docs/FAINT_END.md. Every number below is taken from those files or computed from them, and anything I could not find there is marked as unknown. The short version is that nothing has been found, that the limit we can state is an upper bound that rests on a completeness we have not measured, and that it holds only for cores brighter than about 3 uJy with a flux ratio of 3 or less. The one real figure eight we know, the Infinity galaxy, is fainter than that and would not have passed the pilot cuts.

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

The second part is a pilot of Euclid DR1 (released 12 November 2026, about 1900 deg2 of the wide survey in total). I collected 462 wide-survey tiles with 6929 close pairs (0.3 to 2 arcsec, flux at least 3 uJy, flux ratio at most 3) and 5134 plain backgrounds. The 430 tiles that were scored cover 105 deg2 as a union of their footprints. With the 15 deg2 of Q1 the effective area is about 120 deg2. The full 1900 deg2 run is not done and needs a new OK from Erik.

## 2. The chain and what was measured at each step

**Catalogue pairs.** A figure eight is two cores about an arcsec apart, so I start from the catalogue and not from every pixel. In 8 arcmin around EDF-N there are 25743 sources and 25 close pairs of 0.3 to 2 arcsec. In 20 arcmin there are 164315 sources and 137 pairs, 88 of them inside the tile. In EDF-F the same size gives 129638 sources and 99 pairs, 67 inside the tile. That is roughly 100 to 150 pairs in 20 arcmin around a field centre.

The pair density per deg2 has since been measured for the wide survey (valid pairs, separation 0.3 to 2 arcsec, flux ratio at most 3). In seven normal cones it is about 56, 73 and 156 per deg2 at flux floors of 3, 2 and 1 uJy, with ranges of 20 to 173, 38 to 194 and 122 to 270. Each cone holds only 4 to 34 pairs, so the scatter is large. Going from 3 to 1 uJy costs about three times as many pairs. The pilot figure fits this, 6929 pairs over the 105 deg2 of scored tiles is about 66 per deg2.

Three things in the data matter for these counts.

- One field (RA 49.0, Dec -45.4) is an outlier with about 1000 pairs per deg2 at 3 uJy. Its catalogue is mostly spurious detections: 52% of its valid sources have spurious_flag 1 and 150 of its 201 pairs have both members flagged. Without them 11 pairs are left, 56 per deg2. The DR1 pilot included this field, so some of its flagged pairs may be spurious detections. Of the 13 pairs above a logit of 2.2 only one has both members flagged spurious, so the top candidates are not catalogue junk.
- Many wide-survey rows have a flux_vis_psf of NaN even when the query asks for a flux of at least 3, so the flux cut must be applied again on the client (scan_dr1 does this through close_pairs). One field (RA 40.3, Dec -45.5) has 78% NaN fluxes, so a low density there means missing data and not an empty sky.
- In the deep-mode table (COSMOS and EDF-F, EDF-N has no rows) the valid pairs per deg2 are 56 to 127 at 3 uJy and 334 to 605 at 1 uJy in COSMOS, and 16 and 72 in EDF-F (from very few pairs). At 0.5 and 0.25 uJy COSMOS gives 1840 to 2320 and about 9000. In deep mode 9 to 10% of the rows have NaN fluxes and spurious flags are 0.0 to 0.1%.

The catalogue also splits a real figure eight into more than two sources or into one, so the pair route may miss exactly the object we want. For the Infinity galaxy it does (see below).

**Net recall on planted systems.** The net is trained on planted figure eights in real backgrounds, with half of the real pairs as negatives (mining). Recall is measured on held-out backgrounds at a logit of 2.2.

- Overall: 0.93 (first measurement), 0.95 with the ring share range 0.1 to 0.6, 0.97 in the later run with the curves below. For DR1 the two nets reach 0.86 and 0.95.
- By separation, EDF-N circle: 0.89 for 3 to 8 px, 0.99 for 8 to 14, 1.00 for 14 to 20, 0.98 for 20 to 30.
- By flux per core: 0.78 for 100 to 200, 0.99 for 200 to 400, 1.00 for 400 to 1000. Below 100 is not measured because the net is trained from 100 up.
- Plain backgrounds flagged: 3% to 10% depending on the run, 3% and 6% for the two DR1 nets.

**Flagged counts.** Without mining 77% of the EDF-N pairs were flagged (68 of 88), with mining it falls to 23% on the first field, 9% in EDF-F and 6 to 8% in the later EDF-N runs. In the final Q1 passes 137 plus 115 were flagged in the first pass and 248 in the second pass. In DR1, 13 of 6929 pairs are above a logit of 2.2.

**Eyeball review.** I looked at every flagged pair on picture sheets: all 137 in EDF-N, all 115 in EDF-F and EDF-S, all 248 of the second pass, and the 13 flagged DR1 pairs plus the next 27. They are close galaxy pairs, mergers, spirals with a bright knot, star-galaxy overlaps, a few edge-on discs, one cosmic-ray artefact and one edge-on disc with masked pixels. A few show a faint round halo or arc (EDF-F and EDF-S #55 and #77, second pass rows 87, 91, 217 and 233), and none shows two rings touching. The short list of five in EDF-N was checked in the wider VIS view and in NISP J and all five look ordinary. Result: no candidate in Q1 and none in the DR1 pilot.

**Injection test (catalogue part).** inject_completeness.py plants two cores in 745 real DR1 cutouts from 60 tiles and asks a simple peak finder to split them (3 trials each, peak height 20 sigma, matching radius 1.5 px = 0.15 arcsec). Each planted pair is sorted into one of four outcome classes: split (two peaks, one at each core), merged (one peak where the two cores are), shredded (more peaks than cores) and lost (no peak at the position). The script also has a no-injection control and a --rings option. The share of lost is not stated in STATUS.md, so it is unknown to me here.

- Below 0.6 arcsec the pairs split 100%, 89% and 69% for flux ratios 1 to 1.5, 1.5 to 2 and 2 to 3, and the rest merge, up to 30%.
- Between 0.6 and 2 arcsec 82 to 96% split, and up to 18% count as shredded, partly because of real neighbours near the pair.
- Earlier version: 0.97 to 1.00 split at 0.6 arcsec and wider. The result barely changes between 10, 20 and 50 sigma, and faint rings change it by a few points.
- Control with nothing planted: 0.9% of trials have a peak inside the matching radius, and none looks like a pair. So chance matches are small next to the split shares above.
- An earlier separate estimate with scripts/catalogue_resolution.py gave 0.82 to 0.87, where the pair window alone costs 12%. Together with the net recall that gave about 0.8 for the whole chain on planted systems.

What this implies. The pair route works for well separated, bright, similar cores, and it loses systems below about 0.6 arcsec and at flux ratios near 3, where the fainter core merges into the brighter one. Because the planted cores are idealised Gaussians and the peak finder is not the MER deblender, this is a stand-in and an upper bound, so the real value can only be lower. The literature says real completeness can be far lower than simulated. It also says nothing about systems that MER splits into three sources, which this test does not plant.

**Infinity-galaxy detection test.** The Infinity galaxy (COSMOS-Web tile A2) scores 1.0 when binned by 3, but 2 of 24 random JWST cutouts do too. Shown to the trained net as Euclid would see it (blurred to the VIS PSF, resampled to 0.1 arcsec, noise added), the logit is -2.7 at a total flux of 200 (0 of 10 noise draws above 2.2), 5.1 at 500, 8.4 at 1000 and 8.2 at 3000, with 100% of the draws above 2.2 for 500 and up. A 21 mag galaxy in VIS is roughly 700 in these units, so the net finds the one real example at a brightness Euclid could detect. The caveats are that it is one object, seen in F150W and not in the VIS band, and the net was not trained on it.

**Infinity galaxy in the MER catalogue.** The catalogue query has now been done. The galaxy (RA 150.0591, Dec +2.2199) is not in the wide-mode table, which is why the first query came back empty. It is in euclid_dr1_mer_catalogue_deep_mode, where MER lists three sources within 1.1 arcsec: 0.26 uJy at 0.17 arcsec from the centre, 0.50 uJy at 0.40 arcsec (DET_QUALITY_FLAG 2, DEBLENDED_FLAG 1) and 0.16 uJy at 1.05 arcsec (flags 2 and 1). All three have spurious_flag 0. The outer two are 1.4 arcsec apart with a flux ratio of 3.2, and the three together are about 0.9 uJy, roughly 26 AB. This fails the pilot cuts twice: the 3 uJy floor by a factor of about 6 per source, and the ratio cut of 3 narrowly. The Infinity galaxy would therefore not have passed the catalogue step of the DR1 pilot, and MER splits it into three, not two. The net test above says the net finds it at a brightness of 200 and more in the training units, but on the scale of about 44 units per uJy (my estimate from the 21 mag galaxy, valid only for wide-survey noise) the real object is about 40 units in total, which is below where the net has been tested. Not done: scoring the net on the Euclid deep-mode tile at its real noise, and the number of figure eights that would be as bright as 3 uJy per core at all (unknown).

## 3. The limit

With no confirmed figure eight, the 95% upper limit on the number per square degree is

limit = 3.0 / (A_eff x completeness)

where 3.0 is the Poisson 95% upper limit for zero events, A_eff is the effective area in deg2, and the completeness is the net recall on planted systems times the share of real figure eights that the catalogue lists as a close pair.

| Completeness | A_eff = 15 deg2 (Q1 only) | A_eff = 120 deg2 (15 Q1 + 105 DR1 pilot) |
| --- | --- | --- |
| 0.3 | 0.67 | 0.083 |
| 0.5 | 0.40 | 0.050 |
| 0.8 | 0.25 | 0.031 |

Values are figure eights per deg2. They match the numbers in STATUS.md (0.4 and 0.25 for 15 deg2, 0.083, 0.050 and 0.031 for 120 deg2). The Q1-only row for 0.3 is not quoted in STATUS.md and is computed here. The number I quote is 0.05 per deg2 at a completeness of 0.5.

**How 0.3, 0.5 and 0.8 relate to what the literature says (Round 11).** The three completeness values in the table are not measured numbers for MER. No paper gives MER pair completeness against separation at 0.3 to 2 arcsec. The nearest evidence is DeepDISC-Euclid (arXiv:2604.03182), which recovers 93.1% of MER sources within 0.5 arcsec and finds about 30% more sources than MER, so MER does lose close companions. Gasparetto et al. (arXiv:2611.16825, Sects. 5.3 and 6.4) give DEBLENDED_FLAG fractions of about 40% for spec-z galaxies in the deep catalogue and about 20% for photo-z, but no pair completeness. My own working bracket for the MER step is therefore roughly 0.6 to 0.95 for equal-flux pairs at 0.6 to 2 arcsec. This bracket is mine and not from a paper, and it stays until injections replace it. Multiplied by the net recall of 0.86 to 0.97, it puts the total completeness roughly between 0.5 and 0.9, so the rows at 0.5 and 0.8 are the plausible ones and 0.3 is a pessimistic case for the faint, close or ringed systems. No measured number and no formula changes: the limit stays 3.0 / (A_eff x completeness) with A_eff about 120 deg2. What the injection test still has to measure is the MER split share itself, with Sersic cores and rings, at 0.3 to 2 arcsec, and with the pair-match tolerance stated, since DeepDISC matches at 0.5 arcsec and I plan 0.15 arcsec.

The table and these numbers hold only for systems with each core brighter than about 3 uJy and a flux ratio of 3 or less, because those are the cuts of the pilot pair prefilter. They are not a limit on figure eights in general. The Infinity galaxy, the one real example, has cores of 0.16 to 0.5 uJy and sits outside this range, so if most figure eights are that faint the limit says little about the population. The fraction of the population above 3 uJy is unknown. Below about 1 uJy per core there is no limit at all, and between 1 and 3 uJy none has been measured yet. The plan for the faint end is in docs/FAINT_END.md and the plan for measuring the real MER pair completeness is in docs/INJECTION_PLAN.md. Using a lifetime of 45 Myr (observed 38 to 50, range 20 to 100), rate_conversion.py turns the DR1 pilot limit into a density limit of 1.0e-8 per Mpc3 and a formation-rate limit of 2.3e-7 per Mpc3 per Gyr (Planck18, redshift 0.9 to 1.4), about ten times tighter than the Q1-only number. Those depend on the lifetime and on the completeness of 0.5.

## 4. What is not measured yet

- The share of real figure eights that MER lists as a close pair is not measured. No paper gives the MER completeness against separation at 0.3 to 2 arcsec, so the number has to be ours. The 0.5 is therefore an assumption, supported only by the injection test, which is an upper bound.

- The expected number of twin-ring systems is a range, not one prediction. No paper gives a ring or twin-ring number density at z about 1. The (1+z)^5 growth (Smirnov and Reshetnikov, arXiv:2209.06875) is a re-analysis of the same deep-field counts as Lavery 2004, so it is one result and not two. Yuan et al. 2020 (arXiv:2005.11880) argue that massive collisional rings at z = 2.2 were as rare as today. The two priors differ by more than an order of magnitude.
- The planted systems are easier than real ones. The cores are idealised Gaussians, while the Infinity galaxy has bright nuclei in a bulge (the Sersic family is planned and not run). The ring share was widened to 0.1 to 0.6 and the recall did not change, which only partly addresses this.
- The peak finder is not the MER deblender, and real shapes are worse than planted ones.
- Faint systems below a flux of 100 per core and pairs closer than 0.6 arcsec are weak or unmeasured spots.
- The Infinity galaxy is in the deep-mode catalogue as three faint sources and fails the pilot cuts, so the search is blind to objects like it. The net test used one object in a different band, and the net has not been scored on the Euclid deep-mode cutout. The net cannot say anything at about 40 noise units, and a faint-end net would need retraining on deep-field noise, which is heavy and needs Erik's OK.
- The brightness distribution of figure eights is unknown, so how much of the population the limit covers is unknown.
- The pair route may miss figure eights that the catalogue splits into three or more sources or lists as one, and a source-free route on the image is not built.
- The X-ray and radio gap match was never run on a real candidate, because there is none. Per-field areas for EDF-F and EDF-S are unknown, and the area count has overlapping circles counted twice.

The limit is an upper bound on what we know in the sense that every unmeasured factor can only lower the real completeness, which raises the true limit above the number we quote. A real rate above 0.05 per deg2 is therefore not excluded if the catalogue step is worse than 0.5. The 0.5 is also a statement for the pair route only.

## 5. What would change it

From INJECTION_PLAN.md, none of which has been run:

- If a SourceXtractor++ run with a guessed MER configuration and Sersic cores with rings splits at 0.5 or more across 0.3 to 2 arcsec, 0.5 is supported and the limit stays near 0.05 per deg2. If it is 0.8 or more and agrees with real pairs, it could move to 0.03, but I would still quote 0.5.
- If it gives 0.2 to 0.3, the limit moves to 0.1 to 0.15 per deg2 and we should say the search is weak below about 0.6 arcsec.
- MER lists the Infinity galaxy as three sources, so the limit holds only for the pair route and, within it, only for bright systems. A faint-end search (1 to 3 uJy with a ratio of 5, deep fields) and a second route on the image would be needed to say anything about objects like it. Both are in docs/FAINT_END.md and are heavy.
- The full 1900 deg2 DR1 run would lower the limit by roughly the area ratio, if it also finds nothing. At 1900 deg2 and 0.5 that would be 3.0 / (1900 x 0.5), about 0.003 per deg2 (my computation, not a measured result). It needs a new OK from Erik.
- A real figure eight found by eye in the flagged lists would turn the limit into a rate, and the X-ray and radio match would then be the next step.

## Summary

- About 15 deg2 of Q1 and about 105 deg2 of DR1 pilot were scanned, every flagged pair was looked at by eye, and no figure eight was found.
- The 95% limit is 3.0 / (A_eff x completeness), 0.4 per deg2 for Q1 alone and about 0.05 per deg2 for 120 deg2 at a completeness of 0.5 (0.03 at 0.8), but only for cores above about 3 uJy with a flux ratio of 3 or less, because MER lists the Infinity galaxy as three sources of 0.16 to 0.5 uJy that fail those cuts.
- The catalogue completeness is still the open number and the injection test is an upper bound, so the real limit may be higher until the plans in docs/INJECTION_PLAN.md and docs/FAINT_END.md are run.
