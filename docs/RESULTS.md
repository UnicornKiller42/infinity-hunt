# Results so far

Written 2026-12-16 and last updated 2026-12-19 from docs/STATUS.md, README.md, docs/INJECTION_PLAN.md, docs/FAINT_END.md and the check and literature notes. Every number below is taken from those files or computed from them, and anything I could not find there is marked as unknown. The short version is that nothing has been found, that the limit I can state is an upper bound that rests on a completeness I have not measured, and that it holds only for cores brighter than about 3 uJy with a flux ratio of 3 or less. The one real figure eight I know, the Infinity galaxy, is fainter than that and would not have passed the pilot cuts.

## 1. What was scanned

The first part is Euclid Q1 in the three Euclid Deep Fields (EDF-N, EDF-F and EDF-S). The scan ran over circles of 18 arcmin radius, and only circles that had tile coverage were kept (51 of them in EDF-N). The 20 arcmin circles in section 2 are the earlier single-field tests, not the grid. The number of circles in EDF-F and EDF-S is unknown: STATUS.md only gives the pairs scored there, and the per-circle scan logs with the counts are no longer on disk (STATUS.md, 18 Dec), so I cannot recover it. What I did measure are the unions of the circles, 6.38 deg2 for EDF-F and 7.05 deg2 for EDF-S. Pairs were split into two halves; each half was scored by a net trained with the other half as negatives. In the first pass, half of the pairs inside the tile were scored and the other half served as mining negatives, in the second pass the halves swapped roles.

| Pass | Pairs scored | Flagged | Effective area |
| --- | --- | --- | --- |
| First pass, EDF-N (51 circles) | 1753 | 137 (8%) | part of the 7.7 deg2 |
| First pass, EDF-F and EDF-S (after the second try for circles with read timeouts) | 938 | 115 | part of the 7.7 deg2 |
| First pass, total | not stated as one sum | not stated as one sum | 7.7 deg2 |
| Second pass (the former mining negatives, after merging duplicates) | 2513 | 248 | 7.3 deg2 |
| Q1 total | | | about 15 deg2 |

Overlapping circles could count twice in the area, but the unions measured on 18 Dec are 12.67, 6.38 and 7.05 deg2 for EDF-N, EDF-F and EDF-S against sums of 12.72, 6.79 and 7.07, so the overlap is small and the 15 deg2 is consistent (STATUS.md). I have not checked per-circle weights.

The second part is a pilot of Euclid DR1 (released 12 November 2026, about 1900 deg2 of the wide survey in total). I collected 462 wide-survey tiles. The 430 tiles that were scored gave 6929 close pair rows, about 6011 unique pairs after merging repeats from overlapping tiles (0.3 to 2 arcsec, flux at least 3 uJy, flux ratio at most 3), and 5134 plain backgrounds. The 430 tiles that were scored cover 105 deg2 as a union of their footprints, so the merging of repeats leaves the area and the limits unchanged. With the 15 deg2 of Q1 the effective area is about 120 deg2. The full 1900 deg2 run is not run yet; the compute cost is the reason.

## 2. The chain and what was measured at each step

**Catalogue pairs.** A figure eight is two cores about an arcsec apart, so I start from the catalogue and not from every pixel. In 8 arcmin around EDF-N there are 25743 sources and 25 close pairs of 0.3 to 2 arcsec. In 20 arcmin there are 164315 sources and 137 pairs, 88 of them inside the tile. In EDF-F the same size gives 129638 sources and 99 pairs, 67 inside the tile. That is roughly 100 to 150 pairs in 20 arcmin around a field centre.

The pair density per deg2 has since been measured for the wide survey (valid pairs, separation 0.3 to 2 arcsec, flux ratio at most 3). In seven normal cones it is about 56, 73 and 156 per deg2 at flux floors of 3, 2 and 1 uJy, with ranges of 20 to 173, 38 to 194 and 122 to 270. Each cone holds only 4 to 34 pairs, so the scatter is large. Going from 3 to 1 uJy costs about three times as many pairs. The pilot figure is the same size as this: about 6011 unique pairs (6929 rows before merging repeats from overlapping tiles) over the 105 deg2 of scored tiles is about 57 per deg2 unique, or 66 per deg2 as rows. That is a rough agreement and not a validation, because the cones hold only 4 to 34 pairs each. I use the unique figure of 57 whenever I compare with random expectations.

Three things in the data matter for these counts.

- One field (RA 49.0, Dec -45.4) is an outlier with about 1000 pairs per deg2 at 3 uJy. Its catalogue is mostly spurious detections: 52% of its valid sources have spurious_flag 1 and 150 of its 201 pairs have both members flagged. Without them 11 pairs are left, 56 per deg2. The DR1 pilot included this field, so some of its flagged pairs may be spurious detections. Of the 13 pairs above a logit of 2.2 only one has both members flagged spurious, so the top candidates are not catalogue junk.
- Many wide-survey rows have a flux_vis_psf of NaN even when the query asks for a flux of at least 3, so the flux cut must be applied again on the client (scan_dr1 does this through close_pairs). One field (RA 40.3, Dec -45.5) has 78% NaN fluxes, so a low density there means missing data and not an empty sky.
- In the deep-mode table (COSMOS and EDF-F, EDF-N has no rows) the valid pairs per deg2 are 56 to 127 at 3 uJy and 334 to 605 at 1 uJy in COSMOS, and 16 and 72 in EDF-F (from very few pairs). At 0.5 and 0.25 uJy COSMOS gives 1840 to 2320 and about 9000. In deep mode 9 to 10% of the rows have NaN fluxes and spurious flags are 0.0 to 0.1%.

The catalogue also splits a real figure eight into more than two sources or into one, so the pair route may miss exactly the object I want. The deep-mode table below shows MER listing the Infinity galaxy as three sources, so the pair route would see at most two of them.

**Net recall on planted systems.** The net is trained on planted figure eights in real backgrounds, with half of the real pairs as negatives (mining). Recall is measured on held-out backgrounds at a logit of 2.2.

- Overall: 0.93 (first measurement), 0.95 with the ring share range 0.1 to 0.6, 0.97 in the later run with the curves below. For DR1 the two nets reach 0.86 and 0.95.
- By separation, EDF-N circle: 0.89 for 3 to 8 px, 0.99 for 8 to 14, 1.00 for 14 to 20, 0.98 for 20 to 30.
- By flux per core: 0.78 for 100 to 200, 0.99 for 200 to 400, 1.00 for 400 to 1000. Below 100 is not measured because the net is trained from 100 up.
- Plain backgrounds flagged: 3% to 10% depending on the run, 3% and 6% for the two DR1 nets.

**Flagged counts.** Without mining 77% of the EDF-N pairs were flagged (68 of 88), with mining it falls to 23% on the first field, 9% in EDF-F and 6 to 8% in the later EDF-N runs. In the final Q1 passes 137 plus 115 were flagged in the first pass and 248 in the second pass. In DR1, 10 unique pairs (13 rows before merging repeats) of about 6011 are above a logit of 2.2.

**Eyeball review.** I looked at every flagged pair on picture sheets: all 137 in EDF-N, all 115 in EDF-F and EDF-S, all 248 of the second pass, and the 13 flagged DR1 pairs plus the next 27. They are close galaxy pairs, mergers, spirals with a bright knot, star-galaxy overlaps, a few edge-on discs, one cosmic-ray artefact and one edge-on disc with masked pixels. A few show a faint round halo or arc (EDF-F and EDF-S #55 and #77, second pass rows 87, 91, 217 and 233), and none shows two rings touching. The short list of five in EDF-N was checked in the wider VIS view and in NISP J and all five look ordinary. Result: no candidate in Q1 and none in the DR1 pilot.

**Injection test (catalogue part).** inject_completeness.py plants two cores in 745 real DR1 cutouts from 60 tiles and asks a simple peak finder to split them (3 trials each, peak height 20 sigma, matching radius 1.5 px = 0.15 arcsec). Each planted pair is sorted into one of four outcome classes: split (two peaks, one at each core), merged (one peak where the two cores are), shredded (more peaks than cores) and lost (no peak at the position). The script also has a no-injection control and a --rings option. The share of lost is not stated in STATUS.md, so it is unknown to me here.

- Below 0.6 arcsec the pairs split 100%, 89% and 69% for flux ratios 1 to 1.5, 1.5 to 2 and 2 to 3, and the rest merge, up to 30%.
- Between 0.6 and 2 arcsec 82 to 96% split, and up to 18% count as shredded, partly because of real neighbours near the pair.
- Earlier version: 0.97 to 1.00 split at 0.6 arcsec and wider. The result barely changes between 10, 20 and 50 sigma, and faint rings change it by a few points.
- Control with nothing planted: 0.9% of trials have a peak inside the matching radius, and none looks like a pair. So chance matches are small next to the split shares above.
- An earlier separate estimate with scripts/catalogue_resolution.py gave 0.82 to 0.87, where the pair window alone costs 12%. Together with the net recall that gave about 0.8 for the whole chain on planted systems.

What this implies. The pair route works for well separated, bright, similar cores, and it loses systems below about 0.6 arcsec and at flux ratios near 3, where the fainter core merges into the brighter one. Because the planted cores are idealised Gaussians and the peak finder is not the MER deblender, this is a stand-in and an upper bound, so the real value can only be lower. The literature says real completeness can be far lower than simulated. It also says nothing about systems that MER splits into three sources, which this test does not plant.

**Infinity-galaxy detection test.** The Infinity galaxy (COSMOS-Web tile A2) scores 1.0 when binned by 3, but 2 of 24 random JWST cutouts do too. Shown to the trained net as Euclid would see it (blurred to the VIS PSF, resampled to 0.1 arcsec, noise added), the logit is -2.7 at a total flux of 200 (0 of 10 noise draws above 2.2), 5.1 at 500, 8.4 at 1000 and 8.2 at 3000, with 100% of the draws above 2.2 for 500 and up. A 21 mag galaxy in VIS is roughly 700 in these units, so the net finds the one real example at a brightness Euclid could detect. The caveats are that it is one object, seen in F150W and not in the VIS band, and the net was not trained on it.

**Infinity galaxy in the MER catalogue.** The catalogue query has now been done. The galaxy (RA 150.0591, Dec +2.2199) is not in the wide-mode table, which is why the first query came back empty. It is in euclid_dr1_mer_catalogue_deep_mode, where MER lists three sources within 1.1 arcsec: 0.26 uJy at 0.17 arcsec from the centre, 0.50 uJy at 0.40 arcsec (DET_QUALITY_FLAG 2, DEBLENDED_FLAG 1) and 0.16 uJy at 1.05 arcsec (flags 2 and 1). All three have spurious_flag 0. The outer two are 1.4 arcsec apart with a flux ratio of 3.2 (0.50 / 0.16 from the unrounded fluxes; the rounded values give 3.1), and the three together are about 0.9 uJy, which is I_E about 24.0 (AB = 23.9 - 2.5 log10 of the flux in uJy; the single sources are about 25.4, 24.7 and 25.9). This assumes flux_vis_psf is a VIS-band PSF flux, and its aperture may not match the one behind the survey depth figures. This fails the pilot cuts twice: the brightest source is a factor of 6 below the 3 uJy floor and the three sources are 6 to 19 below it (3 / 0.5, 3 / 0.26, 3 / 0.16), and the ratio is just above the cut of 3. The Infinity galaxy would therefore not have passed the catalogue step of the DR1 pilot, and MER splits it into three, not two. The net test above says the net finds it at a brightness of 200 and more in the training units, but on the scale of about 44 units per uJy (my estimate from the 21 mag galaxy, valid only for wide-survey noise) the real object is about 40 units in total, which is below where the net has been tested. Not done: scoring the net on the Euclid deep-mode tile at its real noise, and the number of figure eights that would be as bright as 3 uJy per core at all (unknown).

## 3. The limit

With no confirmed figure eight, the 95% upper limit on the number per square degree is

limit = 3.0 / (A_eff x completeness)

where 3.0 is the exact one-sided 95% Poisson upper limit for zero events (2.9957, which is minus the natural log of 0.05; a two-sided 95% interval would give 3.69, and a one-sided 90% limit 2.30). I use the plain Poisson convention because there is no background: a candidate is either confirmed by eye or it is not. Feldman and Cousins would give 3.09 instead of 2.9957 at 95% (about 3% higher), and 2.44 instead of 2.30 at 90% (about 6% higher). I computed these from the ordering rule and checked them against the paper (Feldman and Cousins 1998: Table IV gives 2.44 at 90% and Table VI gives 3.09 at 95%, read off the page images to two decimals). I found no comparable search that states which convention it used. A_eff is the effective area in deg2, and the completeness is the net recall on planted systems times the share of real figure eights that the catalogue lists as a close pair. The code refuses a zero or non-finite area, a completeness outside 0 to 1, and a count that is not a whole number, so a bad log cannot produce a silent limit.

| Completeness | A_eff = 15 deg2 (Q1 only) | A_eff = 120 deg2 (15 Q1 + 105 DR1 pilot) |
| --- | --- | --- |
| 0.3 | 0.67 | 0.083 |
| 0.5 | 0.40 | 0.050 |
| 0.8 | 0.25 | 0.031 |

Values are figure eights per deg2. They match the numbers in STATUS.md (0.4 and 0.25 for 15 deg2, 0.083, 0.050 and 0.031 for 120 deg2). The Q1-only row for 0.3 is not quoted in STATUS.md and is computed here. The number I quote is 0.050 per deg2 at a completeness of C = 0.5, which is my central value. The bracket of 0.3 to 0.8 is an assumption.

If I average over a flat prior on the completeness from 0.3 to 0.8 in the Cousins-Highland way, I get about 0.055 to 0.059 per deg2 (0.0552 for a flat prior, 0.0594 for a prior flat in the logarithm; my arithmetic, docs/LITERATURE_ROUND_40.md). The averaged value is 0.055 to 0.059, about 10 to 19% above 0.050, so I quote 0.050 at C = 0.5 as the main line, round to about 0.05 and give the bracket. 0.083 (C = 0.3) is the worst case of that bracket.

**How 0.3, 0.5 and 0.8 relate to what the literature says (Round 11).** The three completeness values in the table are not measured numbers for MER. No paper gives MER pair completeness against separation at 0.3 to 2 arcsec. The nearest evidence is DeepDISC-Euclid (arXiv:2604.03182), which recovers 93.1% of MER sources within 0.5 arcsec and finds about 30% more sources than MER (both figures from the abstract and the first part of the paper, Round 11), so MER does lose close companions. Gasparetto et al. (arXiv:2611.16825, Sects. 5.3 and 6.4) give DEBLENDED_FLAG fractions of about 40% for spec-z galaxies in the deep catalogue and about 20% for photo-z, but no pair completeness. My own working bracket for the MER step is therefore roughly 0.6 to 0.95, and that holds for equal-flux pairs at 0.6 to 2 arcsec only. The table above covers the whole range of 0.3 to 2 arcsec and a flux ratio up to 3, where the idealised injection gives only 69% below 0.6 arcsec for ratios of 2 to 3, so the bracket does not carry over to closer or unequal pairs. This bracket is mine and not from a paper, and it stays until injections replace it. Multiplied by the net recall of 0.86 to 0.97, it puts the total completeness roughly between 0.5 and 0.9, so the rows at 0.5 and 0.8 are the plausible ones and 0.3 (limit 0.083 per deg2) is the worst case of my assumed bracket, for the faint, close or ringed systems. No measured number and no formula changes: the limit stays 3.0 / (A_eff x completeness) with A_eff about 120 deg2. What the injection test still has to measure is the MER split share itself, with Sersic cores and rings, at 0.3 to 2 arcsec, and with the pair-match tolerance stated, since DeepDISC matches at 0.5 arcsec and I plan 0.15 arcsec.

Ulivi et al. (arXiv:2508.19494, see LITERATURE round 21) say MER is not effective for pairs under 0.8 arcsec with a flux ratio above 2, and only about one third of their accepted sub-arcsec quasar pairs have two MER entries. That is a quasar sample with point-source companions, so it is not a completeness for galaxy cores. My pair route works on pixels with a CNN and does not depend on MER listing both sources for the pair itself, but its training and the three-source catalogue entry of the Infinity galaxy do depend on what MER splits. The table values (0.3 to 0.8) and my own estimate of 0.6 to 0.95 therefore stay assumptions, and the GalSim injection run is still what decides it.

The table and these numbers hold only for systems with each core brighter than about 3 uJy and a flux ratio of 3 or less, because those are the cuts of the pilot pair prefilter. They are not a limit on figure eights in general. The Infinity galaxy, the one real example, has cores of 0.16 to 0.5 uJy and sits outside this range, so if most figure eights are that faint the limit says little about the population. The fraction of the population above 3 uJy is unknown. Below about 1 uJy per core there is no limit at all, and between 1 and 3 uJy none has been measured yet. The plan for the faint end is in docs/FAINT_END.md and the plan for measuring the real MER pair completeness is in docs/INJECTION_PLAN.md. Using a lifetime of 45 Myr (the age of the Infinity galaxy, 38 to 50 Myr in the literature, not a measured visibility window), rate_conversion.py turns the DR1 pilot limit into a density limit of 1.0e-8 per Mpc3 and a formation-rate limit of 2.3e-7 per Mpc3 per Gyr (Planck18, redshift 0.9 to 1.4), about ten times tighter than the Q1-only number. Those depend on the lifetime and on the completeness of 0.5.

**What the 45 Myr is, and how the rate limit depends on it.** The 45 Myr stays the headline, but it is the age of the Infinity galaxy (50 Myr in paper I, 38 Myr for the Cosmic Owl), not a measured visibility window. Single-ring simulations give about 200 to 500 Myr, and nobody has simulated how long two rings around two nuclei are visible together, so the real window is unknown. The lifetimes in the table below (20 to 200 Myr) are my assumption, not a published constraint. A longer lifetime lowers the rate limit, so 45 Myr is the conservative choice. With the density limit fixed at 1.0e-8 per Mpc3, the rate limit scales as 1 over the lifetime (computed with rate_conversion.py, Planck18, redshift 0.9 to 1.4, 0.05 per deg2):

| Lifetime | Density limit (Mpc^-3) | Formation-rate limit (Mpc^-3 Gyr^-1) |
| --- | --- | --- |
| 20 Myr | 1.0e-8 | 5.2e-7 |
| 45 Myr (headline) | 1.0e-8 | 2.3e-7 |
| 100 Myr | 1.0e-8 | 1.0e-7 |
| 200 Myr | 1.0e-8 | 5.2e-8 |

The longer lifetimes are motivated by single-ring results, which need not carry over to two rings, and I opened the PDFs of these papers and read the passages on timing, but not the papers in full (LITERATURE round 27). Renaud et al. 2017 (arXiv:1709.02826) find that the ring in a Cartwheel-like simulation expands and dissolves 200 Myr after the collision, for a small intruder on a large disc. Chow-Martinez et al. 2026 (arXiv:2603.12429) find collisions 100 to 300 Myr before the density waves reach the observed ring radii in two real rings. Elagali et al. 2018 (arXiv:1807.08251) give 700 to 800 Myr for any ring in EAGLE. So a single ring lasts clearly longer than 45 Myr, and 45 Myr is the conservative choice, because it gives the weakest rate limit. Chen et al. 2018 (arXiv:1807.06598) say rings are weaker for large bulge-to-disc ratios, which points to a shorter window for a bulge-dominated object like the Infinity galaxy, but that is only a qualitative statement from the abstract.

**Comparison with the global merger rate.** Duncan et al. 2019 (arXiv:1903.12188, results sections read in the PDF, LITERATURE round 26) find a comoving major-merger rate density of 1.8e-4 per Mpc3 per Gyr at 0.5 <= z < 1 and 1.24e-4 at 1 <= z < 1.5, for galaxies above 10^10.3 solar masses only (Table 6, read in LITERATURE round 26). The lower mass bin of 10^9.7 to 10^10.3 is 3 to 5 times higher. I keep the round number 1e-4 for the comparison, and it refers to the mass range above 10^10.3. My 2.3e-7 is about 0.2% of that (2.3e-7 / 1e-4 = 0.0023); against the lower bin it would be a smaller share. So if every major merger made a figure eight, I would have found about 400 times more than the limit allows. That is not the case, because the ring route needs a nearly face-on hit between two discs with massive bulges, so this is only a weak test. A figure eight could be a few tenths of a percent of all major mergers and I would still have seen none.

For massive galaxies only, Mundy et al. 2017 (arXiv:1705.07986) support a per-galaxy major-merger rate of about 0.05 to 0.1 per Gyr near redshift 1. Multiplied by a density of 1e-4 per Mpc3 that gives 5e-6 to 1e-5 per Mpc3 per Gyr, and my limit is then about 2 to 5% of it. This number is my own arithmetic: the 1e-4 is the paper's selection density and not a density I measured for galaxies like the Infinity galaxy. Mantha et al. 2018 (arXiv:1712.06611) say published merger rates disagree by a factor of 2 to 3 from the choice of merger timescale alone, so both percentages are order-of-magnitude statements.

**Expected count for low evolution exponents.** expected_count in rate_conversion.py scales the rate as (1+z)^m. The m of 5 comes from the ring counts (Smirnov and Reshetnikov: m = 5.2 +/- 0.2 for 56 collisional rings, m = 7.0 for 3 polar rings). That is a fit of a number density with Poisson-only errors and no completeness correction, so the real uncertainty on m is much larger than the quoted 0.2. The merger rate itself seems to grow more slowly: m = 0.8 is Duncan et al.'s value for the pair fraction above 10^10.3 solar masses, not for a rate, and 2.4 to 2.8 is the exponent of the major-merger rate per galaxy in Illustris (Rodriguez-Gomez et al. 2015, arXiv:1502.01339, checked in the paper; it is not a rate density per volume). D'Onghia et al. 2008 (arXiv:0803.0545) argue the ring formation rate follows the merger rate and does not scale as (1+z)^m. So the count should be shown for low m as well. The table gives the expected number of detections in 120 deg2 at redshift 0.9 to 1.4, lifetime 45 Myr and completeness 0.5, if the rate at redshift 0 equals the m = 0 limit of 2.3e-7. The last column is the matching 95% limit on the rate at redshift 0, which is the m = 0 limit divided by the count over 3.

| m | Expected count | Limit on the rate at z = 0 (Mpc^-3 Gyr^-1) |
| --- | --- | --- |
| 0 | 3.0 | 2.3e-7 |
| 0.8 | 5.6 | 1.2e-7 |
| 1.5 | 9.6 | 7.2e-8 |
| 2.4 | 19 | 3.6e-8 |
| 2.8 | 26 | 2.6e-8 |
| 5 | 148 | 4.6e-9 |

The m = 0 row is the 3.0 of the limit by construction. The steeper the evolution, the more the same z = 0 rate would have shown up at redshift 1, so the limit on the z = 0 rate gets tighter, by a factor of about 2 at m of 0.8 and about 50 at m of 5. The two priors still differ by more than an order of magnitude, which is why I show the whole range.

## 4. What is not measured yet

- The share of real figure eights that MER lists as a close pair is not measured. No paper gives the MER completeness against separation at 0.3 to 2 arcsec, so the number has to be my own. The 0.5 is therefore an assumption, supported only by the injection test, which is an upper bound.

- The expected number of twin-ring systems is a range, not one prediction. No paper gives a ring or twin-ring number density at z about 1. The (1+z)^5 growth (Smirnov and Reshetnikov, arXiv:2209.06875; formal error and no completeness correction) is a re-analysis of the same deep-field counts as Lavery 2004, so it is one result and not two. Yuan et al. 2020 (arXiv:2005.11880) argue that massive collisional rings at z = 2.2 were as rare as today. The two priors differ by more than an order of magnitude.
- The planted systems are easier than real ones. The cores are idealised Gaussians, while the Infinity galaxy has bright nuclei in a bulge (the Sersic family is planned and not run). The ring share was widened to 0.1 to 0.6 and the recall did not change, which only partly addresses this.
- The peak finder is not the MER deblender, and real shapes are worse than planted ones.
- Faint systems below a flux of 100 per core and pairs closer than 0.6 arcsec are weak or unmeasured spots.
- The Infinity galaxy is in the deep-mode catalogue as three faint sources and fails the pilot cuts, so the search is blind to objects like it. The net test used one object in a different band, and the net has not been scored on the Euclid deep-mode cutout. The net cannot say anything at about 40 noise units, and a faint-end net would need retraining on deep-field noise, which is heavy and not planned yet.
- The brightness distribution of figure eights is unknown, so how much of the population the limit covers is unknown.
- The pair route may miss figure eights that the catalogue splits into three or more sources or lists as one, and a source-free route on the image is not built.
- The X-ray and radio gap match was never run on a real candidate, because there is none. Per-field areas are now measured (STATUS.md, 18 Dec) and the overlap of circles is small; per-circle weights are unchecked.

The limit is an upper bound on what I know in the sense that every unmeasured factor can only lower the real completeness, which raises the true limit above the number I quote. A real rate above 0.05 per deg2 is therefore not excluded if the catalogue step is worse than 0.5. The 0.083 per deg2 is only the value at C = 0.3, the worst case of my assumed bracket. The 0.5 is also a statement for the pair route only.

## 5. What would change it

From INJECTION_PLAN.md, none of which has been run (the Infinity galaxy three-source finding in section 2 is already done and is not part of this list):

- If a SourceXtractor++ run with a guessed MER configuration and Sersic cores with rings splits at 0.5 or more across 0.3 to 2 arcsec, 0.5 is supported and the limit stays near 0.05 per deg2. If it is 0.8 or more and agrees with real pairs, it could move to 0.031, but I would still quote 0.5.
- If it gives 0.2 to 0.3, the limit moves to 0.1 to 0.15 per deg2 and I should say the search is weak below about 0.6 arcsec.
- Gaia pair test (docs/GAIA_PAIR_TEST_PLAN.md, not run): the recovery of Gaia pairs 0.5 to 2 arcsec apart in MER, with the headline taken from 1 to 2 arcsec because Gaia is itself incomplete below that. If the recovered share in the 1.0 to 2.0 arcsec bins is 0.8 or more I keep 0.5 as the main line, between 0.5 and 0.8 I keep 0.5 and tighten its uncertainty, between 0.3 and 0.5 I move the main line to 0.3 and quote about 0.083 per deg2, and below 0.3 the pair route is weak (docs/GAIA_PAIR_TEST_PLAN.md, last section). The sample is stars, so it is biased toward easy pairs.
- Density re-query (docs/PAIR_DENSITY_CHECK.md, not run): my 1.0e4 sources per deg2 above 3 uJy against the 2.75e4 from a search snippet, an unresolved factor of 2.7. The random pair count grows with the square of the source density, so a factor 2.7 in density is a factor of about 7 in the expectation. This does not move the limit itself, which uses area and completeness, but it decides whether I may say anything about completeness from the pair counts.
- The full 1900 deg2 DR1 run would lower the limit by roughly the area ratio, if it also finds nothing. At 1900 deg2 and 0.5 that would be 3.0 / (1900 x 0.5), about 0.003 per deg2 (my computation, not a measured result). It is heavy and not planned yet.
- A real figure eight found by eye in the flagged lists would turn the limit into a rate, and the X-ray and radio match would then be the next step.

Already done, and the reason the limit is scoped as it is: MER lists the Infinity galaxy as three sources, so the limit holds only for the pair route and, within it, only for bright systems. A faint-end search (1 to 3 uJy with a ratio of 5, deep fields) and a second route on the image would be needed to say anything about objects like it. Both are in docs/FAINT_END.md and are heavy and not planned yet.

## Summary

- About 15 deg2 of Q1 and about 105 deg2 of DR1 pilot were scanned, every flagged pair was looked at by eye, and no figure eight was found.
- The 95% limit is 3.0 / (A_eff x completeness), where 3.0 is N_up = 2.9957 rounded. It is 0.4 per deg2 for Q1 alone and about 0.05 per deg2 for 120 deg2 at a completeness of 0.5 (0.083 to 0.031 per deg2 for completeness 0.3 to 0.8), but only for cores above about 3 uJy with a flux ratio of 3 or less, because MER lists the Infinity galaxy as three sources of 0.16 to 0.5 uJy that fail those cuts.
- The catalogue completeness is still the open number and the injection test is an upper bound, so the real limit may be higher until the plans in docs/INJECTION_PLAN.md and docs/FAINT_END.md are run.
