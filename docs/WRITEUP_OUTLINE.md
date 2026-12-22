# Outline for a short null-result note (written 2026-12-19)

This is an outline for a note of about 1,000 to 1,500 words on the Infinity Hunt, in the style of a Research Note of the AAS (RNAAS). Nothing here is a draft of the text itself. Every number carries the file it comes from. Anything that no document in the repo backs is marked UNVERIFIED. The sources are docs/RESULTS.md, docs/STATUS.md, docs/LITERATURE_ROUND_45.md, docs/GAIA_PAIR_TEST_PLAN.md and README.md.

Venue constraints, from docs/LITERATURE_ROUND_45.md item 8a: RNAAS lists null results among accepted items, takes 1,500 words or fewer and one figure or table, and is not peer reviewed. A snippet said 1,000 words, so the limit needs a second check, and the page carried a notice that new submissions pause until January (year unclear, UNVERIFIED). With one table allowed, the completeness-by-area table in section 5 below is the one to keep.

## Planned sections

### 1. Title and abstract (about 100 words)
Say plainly that I searched about 120 deg2 of Euclid for figure-eight collisions like the Infinity galaxy and found none. State the 95% limit as 3.0 / (A x C) with the bracket, about 0.05 per deg2 at a completeness of 0.5 (0.083 to 0.031 for 0.3 to 0.8), and that it holds only for cores above about 3 uJy with a flux ratio of 3 or less. Say that an empty list is the result. Add that the Q1 part of the area, about 15 deg2 in my own count, could not be reproduced (decision 3). I add one line beside the headline: averaging over a flat prior on C from 0.3 to 0.8 gives 0.055 per deg2 (round 110, my own numerical integration). The headline stays 0.050 per deg2.

### 2. Motivation (about 120 words)
The Infinity galaxy (arXiv:2506.15618) is the one known example and was found by eye. The same object was read as twin collisional rings in the Cosmic Owl paper (arXiv:2506.10058). Nobody has published a search or a rate, which is a quick check from December 2026 that I should repeat before submitting (README.md, last paragraph of Related work).

### 3. Search method (about 250 words)
I start from the MER catalogue, because scanning every pixel does not work from a home connection. I keep pairs 0.3 to 2 arcsec apart with flux of at least 3 uJy and a ratio of at most 3, read a cutout at each, and score it with a CNN trained on planted figure eights in real backgrounds, using half of the real pairs as negatives. The flag level is a logit of 2.2, and I looked at every flagged pair by eye (docs/RESULTS.md, sections 1 and 2). Pre-selection cuts need their own sentence, since round 45 asks for a test of what each cut removes (docs/LITERATURE_ROUND_45.md, ref 5 and the checklist).

### 4. Data and area (about 150 words)
Q1 in the three deep fields plus a pilot of DR1 wide-survey tiles. DR1 is released under CC BY-NC 3.0 IGO, so no DR1 pixels go in a public repo (docs/STATUS.md, 17 Dec, round 13). Candidate table and injection catalogue go to Zenodo with a DOI (checklist, docs/LITERATURE_ROUND_45.md).

- DR1 area: the overview paper gives 1975.4 deg2 for the wide survey in the NISP bands (2092.2 deg2 in IE) plus 77.0 deg2 of deep fields, and 1900 deg2 is the validated wide area (arXiv:2611.16510, Table 3; round 105). My pilot uses 105 deg2 of that. Whether the strip at RA 40 to 60, Dec -45 to -55 is fully inside the valid area is unverified (round 105).
- Release dates: DR1-Foundation came out on 12 November 2026 and the full DR1 follows on 16 June 2027, so I should check which release holds my tiles (round 113).
- Licence and credit: DR1 is CC BY-NC 3.0 IGO. Papers carry "This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026" and the DOI 10.57780/esa-d079c51. Other uses carry "Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026" (round 113).
- Archive limits for my scripts: ESA ADQL queries time out after 7200 s and anonymous asynchronous results are deleted after 72 hours (round 113).

### 5. Result and limit (about 250 words)
No candidate in any flagged list. Give the limit table for A_eff of 120 deg2 (say that the Q1 part, about 15 deg2 in my own count, could not be reproduced, decision 3) and completeness 0.3, 0.5 and 0.8. Add one sentence on the rate: 1.0e-8 per Mpc3 and 2.3e-7 per Mpc3 per Gyr for a 45 Myr lifetime, with the point that 45 Myr is the age of the Infinity galaxy and not a measured visibility window, and a pointer to the other lifetimes. State that this is a weak test against the global merger rate (about 0.2% of the Duncan et al. 2019 rate, docs/RESULTS.md, section 3).

- Marginalised limit: with a flat prior on C from 0.3 to 0.8 the 95% limit is 0.055 per deg2 at 120 deg2, about the same as a fixed C of 0.45 (round 110, my own computation). I state it as an additional line next to the three fixed values and the 0.050 headline, with the prior named. The Cousins-Highland paper itself was not found, so its content is unverified (round 110).
- Ring prior: from published counts I expect tens to a few hundred collisional rings in 120 deg2, so seeing none is not surprising and the limit is a weak test. This is my own rough arithmetic and unverified (round 98). It rests on Lavery et al. 2004 (arXiv:astro-ph/0405128: 25 candidates in about 0.24 deg2, about 104 per deg2) and on EAGLE (arXiv:1807.08251), because the Q1 scaling in round 98 does not hold (round 118).
- Q1 ring count: the 202 in arXiv:2609.36096 is all visually classified ring galaxies. The collisional rings were 12 at first and 7 after the second look, and the 52 counts jellyfish-like galaxies, not rings (round 118). The 10,000 images were inspected by hand in an active search over a subset of 283,354 objects, so they are not a random draw of Q1, and the paper gives no area for them (round 118). I therefore do not turn the 7 into a density.

### 6. Completeness and what it rests on (about 200 words)
The completeness is the open number. The planted-system recall of the CNN is measured, the share of real figure eights that MER lists as a close pair is not. The 0.6 to 0.95 bracket for MER is my own estimate for equal-flux pairs 0.6 to 2 arcsec apart, not a published number and not for closer or unequal pairs (docs/RESULTS.md, section 3; round 11 and rounds 31 and 32 in docs/STATUS.md). The idealised injection with a peak finder is an upper bound. If the Gaia pair test and the GalSim run are done by submission time, this section reports them, otherwise it says they are pending.

Validation option with the deep field: DR1 holds MER catalogues for both the wide and the deep tiles of the Euclid Deep Field South (arXiv:2611.17832, Sect. 2.1; round 121), and wide tile 102020534 lies inside it, with 84% of its objects matched to a deep object within 0.3 arcsec (Sect. 6.1; round 121). So I can compare wide pairs with the deep image without simulating wide depth. The deep catalogue is under-deblended and a weak truth set, so I would check the wide pairs by eye against the deep image or run my own detection on it (round 121). The matching rule I planned to take from round 122 is not in docs/LITERATURE.md, so I treat it as unverified until that round is written up. Public close-quasar tables give almost nothing for my box: arXiv:2611.38152 lists one main-tier system inside it, a lens candidate at 1.30 arcsec (round 119, the box cut was read through a page-fetch tool, so unverified), and arXiv:2611.39459 has none (round 120).

### 7. What the search cannot see (about 150 words)
The Infinity galaxy itself fails the pilot cuts: MER lists it as three sources of 0.16 to 0.5 uJy (about 0.9 uJy in total, I_E about 24.0), which sit 6 to 19 times below the 3 uJy floor, and the outer two have a flux ratio of 3.2. So the limit says little about objects as faint as the known one. A faint-end search and a second route on the image are not built (docs/RESULTS.md, sections 2 and 4; docs/FAINT_END.md is referenced there, I did not open it).

### 8. What a detection would have needed (about 80 words)
A figure eight above 3 uJy per core, split by MER into two entries, passing the net, then an X-ray and radio gap match. The gap match has never been run on a real candidate (docs/RESULTS.md, section 4). Following the round 45 checklist, the note names this explicitly as part of the null-result framing.

The gap match is weak by design. EMU and RACS cover the strip at 8 to 15 arcsec (arXiv:2311.12369 for RACS-mid; round 104), and eRASS1 reaches 5e-14 erg/s/cm2 with a mean position error of 4.6 arcsec (arXiv:2401.17274; round 104). None of them splits a 1.2 arcsec pair, so a radio hit can only say that one of the two is the source (round 104). The EMU beam figure comes partly from a search summary and is unverified (round 104). Slitless spectra do not help either: the extraction aperture is 1.5 arcsec, and I found no statement about pairs below 2 arcsec (round 117). My reading that the fainter member would get no redshift is unverified (round 117).

### 9. Release and caveats (about 100 words)
Code version, run configuration, tile ids, the candidate table including rejected near-misses. Say how many people judged the pairs and whether the judging was blind to the detector score. At the moment it is me alone, and I did not record whether I saw the score (UNVERIFIED, no doc says either way).

Release checklist (I tick these before I submit anything):
- Acknowledgements: the ESA DR1 sentence, the credit line "ESA Euclid/Euclid Consortium/NASA/DR1-2026" and the DR1 DOI, rechecked on the credits page on the day.
- I ask the Euclid helpdesk in writing whether a candidate table with coordinates and fluxes counts as a derived product I may publish, and I keep the answer in docs/.
- Euclid data stay CC BY-NC 3.0 IGO. I put no pixels in the public repo, and the cutouts appear only in figures, so I cannot give the table a plain CC BY licence until the helpdesk answers.
- Zenodo: I enable it before I tag, then add the version DOI. The candidate table is its own dataset deposit, and I cite both the note and the version DOI.
- CITATION.cff and .zenodo.json carry the same authors and title; the README repeats the citation in plain text.
- requirements.txt pins exact versions, with the Python, PyTorch and GalSim versions (GalSim lives in its own environment); one script rebuilds the figures and the limit.
- README Credits: the ESA sentence, the DOIs, and a note that the pixel step needs Euclid data downloaded under the ESA terms.
- Venue: RNAAS in January, under 1,500 words with one figure, after I check that submissions have reopened. I find an arXiv endorser before I try arXiv.
- Grading follows the round 64 rubric: A two clean cores in VIS and NIR, B one open question, C one galaxy can explain it, reject for arm, ring, bar, smooth isophote or artefact.
- I grade all 13 pairs blind to score and flags, with at least four known over-deblended galaxies mixed in, and one reason per object.
- I say that one person graded, and whether I saw the score.
- Limit statement: 3.0 / (A x C) with A of about 120 deg2 gives 0.050 per deg2 at C = 0.5 (the Q1 part of A, about 15 deg2 in my own count, could not be reproduced, decision 3).
- The worst case is C = 0.3, which gives 0.083 per deg2, and I name it next to the main number.

## Limitations

The limit of about 0.05 per deg2 is an upper bound on what I know, not a measured rate. Four things hold it up, and none of them is closed.

**No published MER completeness for close pairs.** I read the Q1 MER paper (arXiv:2503.15305) and the DR1 COSMOS photometry paper (arXiv:2611.16825). Neither gives a separation limit or a completeness for pairs closer than about 1.5 arcsec. The deblending was tuned on a simulation, and the DR1 deep fields are known to leave some neighbours merged. So the rate at which MER splits a figure eight at the separation of the Infinity galaxy template, 1.2 arcsec, is not in the literature. I have to measure it with my own injection test. What I have so far is an idealised test with Gaussian cores and a simple peak finder. That finder is easier than the MER deblender, so its split rate is an upper bound. The GalSim run with Sersic cores and rings is installed but not yet run. Published lens searches also find that simulated recovery is higher than real recovery (92% against 50% in one Q1 case).

**What MER states and what it leaves out.** I read the settings in both MER papers (arXiv:2503.15305 and arXiv:2611.17832, Table 1; round 101). VIS detection uses a threshold of S/N 0.9 per pixel, a minimum area of 10 pixels and a core threshold of 1.3. NIR uses 0.4, 10 pixels and 0.55. The deblender (ASTErIsM) has two tuned parameters, a source scale and a convergence criterion, and neither paper gives their values, a deblending contrast criterion or a minimum separation (round 101). So I measure the splitting limit myself. DR1 says the wide catalogue is over-deblended and the deep one under-deblended with the same parameters (round 101, Sect. 6.1), and about 40% of matched deep spec-z galaxies carry the deblended flag in the COSMOS validation (arXiv:2611.16825; round 97, read only in part). I found no paper that gives a split rate at 0.3 to 2 arcsec (round 97). I also found no published MER pair completeness from simulations. The Flagship mock is a public catalogue without images, and I could not confirm that the True Universe images are public (round 95, unverified).

**Chance pairs and what cannot remove them.** I give the chance share of each separation bin as 1/E, with E the observed to shuffled ratio (round 100, corrected on 22 December; the recipe is my reading of Kartaltepe, arXiv:0705.2266, and Duan, arXiv:2407.09472). With E of 1.83 and 1.92 from docs/PAIR_SHUFFLE.md the chance pairs are 52% to 55% of the 1 to 2 arcsec candidates, just over half. The excess, 1 - 1/E, is 45% to 48%. Part of that excess is galaxy clustering, which is physical, so the chance share is the shuffle estimate with no clustering. The "about half" in arXiv:1109.2895 is unverified (round 100). Photo-z cannot separate them. My 3 to 10 uJy pairs are at I_E about 21.4 to 22.7. For fainter samples the DR1 photo-z scatter is 0.072 with 20.2% outliers for I_E below 24.5 (arXiv:2611.15987, Sect. 4.3; round 111), and I did not find a bin for my brighter range, so I take 0.04 or more as a guess. Even 0.04 is about 0.08 in redshift at z = 1, while a physical pair needs a difference under about 1000 km/s. The fluxes use a 2 FWHM aperture, about as large as a 1 to 2 arcsec separation, so the colours of the two members mix. My inference that the two photo-z then come out too similar is unverified (round 111). A galaxy cut in two also keeps matched colours, so only visual or morphology checks can rule it out (round 100).

**Astrometry is not the risk.** Euclid positions are good to 5 to 8 mas against Gaia in VIS (arXiv:2503.15303, 5.7 and 6.0 mas; round 103), and about 10 mas in NISP with 30 mas for 97% of the area (arXiv:2611.16486; round 103). That is under 1% of a 1 arcsec separation for VIS and at most 3% for NISP, so the risk is deblending. MER matches VIS and NISP through the segmentation map with no matching radius, and two VIS components may share one NISP counterpart. That last point is my own reasoning and unverified (round 103).

**The pair-density gap.** I measured about 1e4 sources per deg2 above 3 µJy. Counts quoted for the wide survey imply 2e4 to 3.8e4. A rough estimate of my own, with an assumed slope, gives about 3e4. The random pair count grows with the square of the density, so this gap changes the expected number of chance pairs by a factor of several. Until it is closed I draw no conclusion about completeness from my 57 pairs per deg2. One cone re-queried on 21 December gives 9.7e3 per deg2 with flux_vis_psf and 3.0e4 with flux_detection_total, with 21% of the rows NaN in flux_vis_psf, so most of the gap is the flux definition and my pair list is tied to the PSF-flux cut. The re-query is one cone only, and I have not repeated it in other cones.

**The Q1 area is not reproduced.** I quote 15 deg2 for Q1. My circles give 26.1 deg2 as plain geometry, and the published footprint is 63.1 deg2 (57.8 after masking). The per-circle logs are gone, so I cannot show where the 15 came from. A coverage count inside the circles is planned. This matters for about 15 of the roughly 120 deg2.

**The completeness bracket is an assumption.** The values C = 0.3, 0.5 and 0.8 are not measured for MER. My working range of 0.6 to 0.95 for the catalogue step is my own estimate, for equal-flux pairs at 0.6 to 2 arcsec only. I quote C = 0.5 as the main line and 0.083 per deg2 at C = 0.3 as the worst case of that bracket. A real value below 0.3 would raise the limit further.

**Total-flux pairs and split galaxies (open, 21 December).** On one tile a cut on flux_detection_total gives 89 close pairs against 18 with flux_vis_psf, about five times as many (177 against 36 per deg2), and across 131 collected tile files 97.7% of the total-flux pairs have a blended flag on a member (docs/TOTAL_FLUX_ONE_TILE.md, docs/TOTAL_FLUX_FLAGS.md). A quick look at 120 random thumbnails suggested that about 45%, 30% and 18% of the pairs at 0.3-1, 1-1.5 and 1.5-2 arcsec are one galaxy cut in two, which is a rough count and not a measurement. The parent_id column does not separate them: both members share a parent in 127 of 128 pairs on that tile (docs/TOTAL_FLUX_PARENT_ID.md). I found no published split rate (docs/LITERATURE.md, round 83). None of this moves the limit, and the full-scan result with the total-flux cut is not in yet.

Two smaller points. The limit holds only for cores above about 3 µJy with a flux ratio of 3 or less, and MER lists the Infinity galaxy itself as three sources of 0.16 to 0.5 µJy, so it would not have passed my cuts. And I graded the pairs alone. No document records whether I saw the detector score while grading, so I cannot rule out that it influenced me.

## Numbers I can already quote

| Quantity | Value | File of origin |
| --- | --- | --- |
| Q1 area | about 15 deg2 (7.7 first pass plus 7.3 second pass; my own count, could not be reproduced, decision 3) | docs/RESULTS.md, section 1 |
| Q1 circle unions | 12.67, 6.38, 7.05 deg2 (EDF-N, EDF-F, EDF-S); per-circle weights unchecked | docs/STATUS.md, 18 Dec |
| DR1 pilot area | 105 deg2 as union of 430 scored tiles (462 collected) | docs/STATUS.md, 17 Dec; docs/RESULTS.md, section 1 |
| Effective area | about 120 deg2 (Q1 part could not be reproduced, decision 3) | docs/RESULTS.md, section 3 |
| Pairs scored, Q1 | 1753 + 938 first pass, 2513 second pass | docs/RESULTS.md, section 1 |
| Pairs flagged, Q1 | 137 + 115 first pass, 248 second pass | docs/RESULTS.md, section 1 |
| Pairs, DR1 pilot | 6929 scored rows, about 6011 unique after merging repeats from overlapping tiles (57 per deg2 unique, 66 per deg2 as rows; I use the unique figure whenever I compare with random expectations); 10 unique flagged (13 rows); 5134 plain backgrounds | docs/RESULTS.md, section 1 |
| Pair cuts | 0.3 to 2 arcsec, flux at least 3 uJy, ratio at most 3 | docs/RESULTS.md, section 1 |
| Pair density in the wide survey | about 56, 73, 156 per deg2 at floors of 3, 2, 1 uJy (7 cones, 4 to 34 pairs each) | docs/RESULTS.md, section 2 |
| Net recall on planted systems | 0.93, 0.95, 0.97 (Q1 runs); 0.86 and 0.95 (the two DR1 nets) | docs/RESULTS.md, section 2 |
| Plain backgrounds flagged | 3% to 10%; 3% and 6% for the DR1 nets | docs/RESULTS.md, section 2 |
| Eyeball review | all flagged pairs in Q1, plus the 13 flagged DR1 pairs and the next 27; no candidate | docs/RESULTS.md, section 2 |
| Limit formula | 3.0 / (A_eff x C), 3.0 is 2.9957 (one-sided 95% Poisson, zero events) | docs/RESULTS.md, section 3 |
| Limit values at 120 deg2 | 0.083, 0.050, 0.031 per deg2 for C of 0.3, 0.5, 0.8 (Q1 part of the area could not be reproduced, decision 3) | docs/RESULTS.md, section 3 |
| Averaged over the completeness | Cousins-Highland average over a flat prior on C from 0.3 to 0.8 gives about 0.055 to 0.059 per deg2, so I quote 0.050 at C = 0.5 as the main line and 0.083 (C = 0.3) is the worst case of the assumed bracket | docs/LITERATURE_ROUND_40.md; docs/RESULTS.md, section 3 |
| Limit values at 15 deg2 | 0.67, 0.40, 0.25 per deg2 (the 15 is my own count and could not be reproduced, decision 3) | docs/RESULTS.md, section 3 |
| Marginalised limit (additional line, not the headline) | 0.055 per deg2 for a flat prior on C from 0.3 to 0.8, x_up = 6.62 at 120 deg2, about a fixed C of 0.45; my own numerical integration | docs/LITERATURE.md, round 110 |
| Chance share of pairs at 1 to 2 arcsec | 1/E with E = 1.83 and 1.92, so 55% and 52% (excess 1 - 1/E is 45% and 48%, partly physical clustering); the recipe is my reading, the "about half" of arXiv:1109.2895 is unverified | docs/LITERATURE.md, round 100; docs/PAIR_SHUFFLE.md |
| DR1 wide area | 1975.4 deg2 (NISP bands), 2092.2 deg2 (IE), 1900 deg2 validated, plus 77.0 deg2 deep | docs/LITERATURE.md, round 105 (arXiv:2611.16510) |
| Q1 ring count | 202 ring galaxies in all; 7 collisional rings after the second look (12 at first); 52 is jellyfish-like galaxies | docs/LITERATURE.md, round 118 (arXiv:2609.36096) |
| Feldman and Cousins alternative | 3.09 at 95%, 3% above Poisson | docs/RESULTS.md, section 3; docs/STATUS.md, 18 Dec |
| Rate limits (45 Myr) | 1.0e-8 per Mpc3; 2.3e-7 per Mpc3 per Gyr | docs/RESULTS.md, section 3 |
| Rate limits by lifetime | 5.2e-7, 2.3e-7, 1.0e-7, 5.2e-8 for 20, 45, 100, 200 Myr | docs/RESULTS.md, section 3 |
| Against the global merger rate | about 0.2% of 1e-4 per Mpc3 per Gyr | docs/RESULTS.md, section 3 |
| Infinity galaxy in MER | three sources, 0.26, 0.50, 0.16 uJy; about 0.9 uJy total, I_E about 24.0 | docs/RESULTS.md, section 2 |
| Injection test (idealised) | split 100%, 89%, 69% below 0.6 arcsec for ratios 1 to 1.5, 1.5 to 2, 2 to 3; 82 to 96% from 0.6 to 2 arcsec; control 0.9% | docs/RESULTS.md, section 2 |
| Literature reference for form | Euclid DR1 lens completeness 0.73 (+0.08, -0.15) for grade A | docs/LITERATURE_ROUND_45.md, ref 2 |

## Numbers still missing

1. Injection completeness. The Sersic and GalSim run on the 745 background cutouts is installed but pending (docs/STATUS.md, 17 Dec). Until it runs, the MER split share at 0.3 to 2 arcsec with real-shaped cores and rings is unmeasured, and the idealised result is an upper bound (docs/RESULTS.md, section 4).
2. The density gap. I measured about 1.0e4 sources per deg2 above 3 uJy in seven normal cones, while a search snippet gives 2.75e4 (UNVERIFIED). On 21 Dec one cone gave 9.7e3 with flux_vis_psf and 3.0e4 with flux_detection_total (docs/DENSITY_REQUERY.md), so the gap is mostly the flux definition; the text below was written before that. With 1.0e4 my 57 unique pairs per deg2 are about twice the random expectation of 24 to 32, with 2.75e4 about four times below it. The random pair count grows with the square of the source density, so a factor 2.7 in density is a factor of about 7 in the expectation. I draw no conclusion on completeness from it (docs/STATUS.md, 19 Dec). The note should not quote this comparison until the gap is closed.
3. The Gaia pair test. Plan only, nothing run: recovery fraction of Gaia DR3 pairs at 0.5 to 2 arcsec in MER, expected 50 to 200 pairs in 10 deg2 and perhaps only 10 to 40 below 1 arcsec, all UNVERIFIED estimates in the plan (docs/GAIA_PAIR_TEST_PLAN.md). Point-source result only, biased high below 1 arcsec.
4. The full DR1 run. About 1900 deg2 against 105 now. My own computation gives about 0.003 per deg2 at completeness 0.5 if it also finds nothing (docs/RESULTS.md, section 5). Not run, compute cost is the stated reason.
5. Smaller gaps, not on your list but needed before submitting. Two papers I would cite are only partly read. The Infinity galaxy's deep-mode net score at real noise is not measured (docs/RESULTS.md, section 4). The number of people who graded the pairs is not documented (see section 9). RNAAS word limit and submission window need rechecking (docs/LITERATURE_ROUND_45.md, item 8a).

## What each missing piece needs

| Missing piece | Cost | Needs my go-ahead? |
| --- | --- | --- |
| Injection completeness (GalSim run on 745 cutouts) | Local CPU only, no network. Run time is not documented (UNVERIFIED). I would run it outside the night hours because of the fan rule in my own work rules. | Yes. It is CPU only but it can run for hours, so by my rules (rules.md, sections 2 and 3) it needs my yes for each run and it stays out of 23:00 to 08:00, as docs/DECISIONS_NEEDED.md says. |
| Density gap (1.0e4 vs 2.75e4 per deg2) | A few small catalogue queries to IRSA plus a check of where the 2.75e4 figure comes from. Light, but the exact size is not documented (UNVERIFIED). One cone was done on 21 Dec (docs/DENSITY_REQUERY.md); more cones would be a new run. | Network queries to IRSA are the kind of job the Gaia plan holds back for my go-ahead, so yes in practice. UNVERIFIED for this particular one |
| Gaia pair test | Public services, a few thousand Gaia rows and about a million MER rows per 10 deg2, a script that needs no more than a few minutes of CPU (docs/GAIA_PAIR_TEST_PLAN.md, "Order of work and cost"). | Yes, stated in the plan |
| Full DR1 run (about 1900 deg2) | About 18 times the pilot area. Time, disk and network load are not estimated in any document (UNVERIFIED). Heavy. | Yes. Heavy work needs my go-ahead, and the docs say it is not planned yet (docs/RESULTS.md, sections 1 and 5) |
| Rechecking the RNAAS limits and the literature gap | A few page reads, no compute | No |

## Order I would use

1. Close the rest of the density gap (one cone is done, docs/DENSITY_REQUERY.md), because it decides whether I may say anything about completeness from pair counts.
2. Run the Gaia pair test on one 0.5 deg box, then on 10 deg2.
3. Run the GalSim injection.
4. Write the note with whatever is measured by then, and describe the rest as pending in section 6.
5. Decide on the full DR1 run only after the completeness is known, since it multiplies the area but not the completeness, and the limit would then be quoted with a measured number.
