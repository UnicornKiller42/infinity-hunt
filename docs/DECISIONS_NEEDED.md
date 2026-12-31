# Decisions I need to make (26 Dec 2026)

This lists what waits on my decision. Items 1 to 8 are the list of 20 December with their status brought up to date, and I keep their numbers because other documents point to them. Items 9 to 15 are new. Open today: 2, 3, 5, 6, 8 and 9 to 15. Done: 1, 4 and 7. A cost marked UNVERIFIED is not given in any document. My rules say heavy work needs my yes for each run (rules.md, section 2), and no heavy work runs from 23:00 to 08:00 (section 3). Facts come from docs/RESULTS.md, docs/STATUS.md, the open GitHub issues, docs/GAIA_PAIR_TEST_PLAN.md, docs/INJECTION_PLAN.md, docs/PAIR_DENSITY_CHECK.md, docs/FAINT_END.md, docs/LITERATURE_ROUND_70.md and docs/WRITEUP_OUTLINE.md.

The open numbers behind all of this are two. The first is the completeness C in the limit 3.0 / (A x C), where A is about 120 deg2 (the Q1 part, about 15 deg2 in my own count, could not be reproduced, see decision 3 below). At C of 0.3, 0.5 and 0.8 the limit is 0.083, 0.050 and 0.031 per deg2. The second is the source density: I measured about 1.0e4 per deg2 above 3 uJy, and the Q1 count implies 2.75e4. In one cone the total-flux column gives 3.0e4 (decision 1, done), so most of the gap is the flux definition.

The offline part of item 2 is in scripts/gaia_pair_test.py and has only run on made-up test rows. The script for item 3 is not in the repository yet, and nothing for either has touched the network or the data. The script for item 7 is in the repository (scripts/inject_galsim.py).

## 1. One-cone density re-query (total flux, spurious_flag = 0) (decided and run 21 Dec: done)

- **Result.** In one cone, flux_vis_psf gives 9.7e3 per deg2 and flux_detection_total gives 3.0e4 per deg2, with 21% of the rows NaN in flux_vis_psf. So most of the gap is the flux definition. See docs/DENSITY_REQUERY.md. The text below is the question as I asked it.

- **Question.** May I re-query one cone of the wide catalogue with flux_detection_total instead of flux_vis_psf, keep spurious_flag = 0, and recount sources above 3 uJy per deg2?
- **Cost.** One small IRSA query, almost no CPU, negligible disk, a few minutes of work. Row count UNVERIFIED.
- **What it settles.** The factor of 2.7 to 4 between my 1.0e4 per deg2 and the 2.75e4 implied by the Q1 count (30 per arcmin2 is a count to I_E = 24.5, not above 3 uJy; my 3 uJy cut is I_E = 22.7). It decides whether my 57 pairs per deg2 are an excess (random about 47 at 1e4; the shuffle test in docs/PAIR_SHUFFLE.md already shows about half of the pairs at 1 to 2 arcsec are chance, so even an excess is not mostly figure-eight candidates) or a deficit (random about 358 at 2.75e4). The column I used is a PSF flux, and the DR1 paper says to use PSF photometry with caution.
- **Recommendation.** Yes, first thing. It is the cheapest run and every other number depends on it.
- **After the answer.** If the count rises to about 2.75e4, I stop quoting "twice the random expectation" and treat the deficit as a possible sign of lost close companions, to be tested by items 2 and 7. If it stays near 1.0e4, the excess stays small and I drop the snippet figure. Either way I rewrite docs/PAIR_DENSITY_CHECK.md and item 2 of "numbers still missing" in docs/WRITEUP_OUTLINE.md.

## 2. Gaia pair check at G < 20 (one 0.5 deg box first, then about 10 deg2)

- **Question.** May I match real Gaia DR3 pairs at 0.5 to 2 arcsec (both members at G 17 to 21, with 17 to 20 reported as well) to the MER catalogue, and count recovered, merged, lost and shredded pairs per 0.25 arcsec bin, with a 30 arcsec offset control (docs/GAIA_PAIR_TEST_PLAN.md)?
- **Cost.** One Gaia query (a few thousand rows) and one IRSA box query per 0.5 deg box, about a million MER rows per 10 deg2 (UNVERIFIED). A script of a few minutes of CPU, small disk.
- **What it settles.** The first measured MER completeness for point-source pairs. Gaia's own completeness for G 17 to 20 is about 0.5 to 0.7 at 0.6 arcsec, 0.85 to 0.9 at 1.0, 0.95 at 1.5 and near 1 at 2.0, so up to G 20 Gaia is not the limit above 1 arcsec. For a primary at G 20 to 21 it is clearly worse (about 0.6 at 1.0 arcsec). The test is biased high below 1 arcsec and for galaxies, and proper motion over about 9 years can be as large as my matching radius.
- **Recommendation.** Yes, after item 1. I try one box, then run 10 deg2 if the counts look sane, and go to 40 deg2 only if the 0.5 to 1.0 arcsec bin has fewer than 100 pairs.
- **After the answer.** Recovered share at 0.8 or more in the 1.0 to 2.0 arcsec bins: 0.8 is an upper bound for point sources, and I keep 0.5 as the main line. Between 0.5 and 0.8: keep 0.5. Between 0.3 and 0.5 above 1 arcsec: move the main line to 0.3 and quote about 0.083 per deg2. Below 0.3: the limit rises above 0.083 per deg2 and I say an image-based search is needed. Under about 30 pairs below 1 arcsec: no change to the bracket for that range.

## 3. HEALPix coverage count inside the Q1 circles

- **Question.** May I count Q1 HEALPix coverage-mask pixels (Nside 16384) inside my cone circles and divide by the pixel area, to replace both the 15 and the 26.1 deg2?
- **Cost.** One download of the Q1 coverage mask (size UNVERIFIED, I expect it small) and seconds of CPU.
- **What it settles.** The Q1 area. The published footprint is 63.1 deg2 (57.8 after masking in all four bands). My circles give 26.1 deg2 as geometry, and I cannot reproduce where the 15 came from, because the per-circle logs are gone (round 56 guessed a weighting by judged pairs, which I could not confirm). The masked geometric area is the defensible denominator, and any weighting belongs in the completeness.
- **Recommendation.** Yes. It is cheap and removes a disagreement of nearly a factor of 2 in the Q1 part of the area (15 of about 120 deg2 in total).

## 4. Choice of licence (decided 20 Dec: done)

I chose MIT for the code and CC BY 4.0 for the text. LICENSE, the Licence section of the README and CITATION.cff are in the repository. Euclid data keep their own terms (DR1 is CC BY-NC 3.0 IGO) and no Euclid pixels are included.

## 5. Helpdesk email to Euclid about derived tables (open, I have no record that it went out)

- **Question.** May I send the helpdesk one written question: may I publish a candidate table (coordinates and fluxes, no pixels) under CC BY 4.0, and does an outside student need any Consortium approval to publish with public Q1 and DR1 data (rounds 53 and 61)?
- **Cost.** About 10 minutes to send, then a wait of days to weeks. No CPU, no download.
- **What it settles.** Whether a table of candidates can go in the repo and the note. The answer has to be in writing and kept in docs/.
- **Recommendation.** Yes, send it before the note is written, since the wait is the slow part. I draft it and I send it myself.

## 6. COSMOS2025 form download (COSMOS truth-set test)

- **Question.** May I fill the short sign-in form at cosmos2025.iap.fr and download the catalogue (position list with blend flag, group id and SE++ model positions), then match it to MER to find pairs that JWST resolves at 0.3 to 2 arcsec and MER lists as one source?
- **Cost.** My time for the form. Download size UNVERIFIED (round 70 found no file size). Then a catalogue match of minutes of CPU. No licence text was found, so I would use the catalogue only for matching and publish no catalogue rows or pixels (docs/FAINT_END.md, round 24 note).
- **What it settles.** The only test on real galaxy pairs, down to about 0.3 arcsec, where Gaia says nothing. It is a truth set only if COSMOS2025's own deblending beats MER's, and no paper gives that share, so I would have to measure it. The Infinity galaxy sits in COSMOS and works as a spot check. The result applies to deep mode only.
- **COSMOS area.** The COSMOS-Web NIRCam footprint is about 0.54 deg2 (arXiv:2211.07865, docs/LITERATURE_ROUND_70.md). My earlier figure of about 2 deg2 for the COSMOS part of DR1 is untraced and I no longer use it. If the overlap with MER is 0.54 deg2, a COSMOS-alone limit would be near 11 per deg2 at C = 0.5 (3 / (0.54 x 0.5)), not the 3 per deg2 I wrote before. That is a weak limit, so COSMOS is a test of completeness and not a source of a limit.
- **Recommendation.** Yes, but later, after items 1 to 3. The form and the size check are the cost, not the CPU.
- **After the answer.** A miss rate under about 20% at 0.6 to 2 arcsec supports the 0.6 to 0.95 working range and I keep 0.5. A miss rate near or above 50% moves the main line to 0.3 and raises the priority of an image-based search. I read it next to the Gaia and injection numbers, not alone.

## 7. GalSim run on the 745 cutouts (issue #183; decided and run 31 Dec: done)

The numbers are in docs/RESULTS.md. The split share of a peak finder is 0.9 or more from 0.3 to 2 arcsec and 0.2 to 0.5 below 0.5 arcsec. It is an upper bound for MER, so the 0.5 main line stays until a real-pair anchor exists.

- **Question.** May I install scipy in the GalSim venv (~/.cache/ih-galsim-venv), and run scripts/inject_galsim.py with `--npz ~/ih-runs/dr1_total/npz --n 745` (Sersic cores with n of 1, 2, 4, half-light radius 0.1 to 0.5 arcsec, separations 0.2 to 4.0 arcsec, flux ratios 1 to 3, PSF 0.16 and 0.19 arcsec set with `--psf-fwhm`, 3725 planted pairs per run with 5 trials), also with `--rings` and a second, lower `--peak-snr`?
- **Cost.** A small scipy install and CPU. No cutout download is needed. These are the first 745 cutouts in tile name order, so they are not the same random set as in the earlier Gaussian run. A full set is a rough 10 to 60 CPU minutes, not timed (only a 0.4 s smoke test before the run). It runs outside 23:00 to 08:00, and I need to say yes under the heavy-work rule. Both script fixes are done: the PSF no longer counts the pixel twice, and `--npz` reads a folder of tile files. The recovery order and the 0.3 to 2 arcsec summary are already fixed.
- **What it settles.** The share of planted figure eights that a peak finder splits, by separation and flux ratio, for real-shaped cores and rings. It is an upper bound for MER, since a peak finder is the easiest detector, and it has no PARENT_ID, so the "with fragments" column over-counts. The depth is a single peak S/N (default 20) with no magnitude axis.
- **Recommendation.** Yes, during the day when I am at the Mac. The result that counts most is the two-match recovery at 1 to 1.5 arcsec with rings and Sersic cores, because that is where the Infinity galaxy sits.
- **After the answer.** Split share of 0.5 or more across 0.3 to 2 arcsec: the 0.5 stands and the limit stays at about 0.05 per deg2. 0.8 or more together with a matching real-pair anchor: I may move to 0.031 per deg2 but still quote 0.5 as the main line. Around 0.2 to 0.3: the limit goes to 0.1 to 0.15 per deg2 and I say the search is weak below about 0.6 arcsec. Below 0.3: the limit goes to 0.1 per deg2 or more and a second route on the image is needed.

## 8. arXiv endorser

- **Question.** Who can endorse me for astro-ph.GA, and shall I ask them now or wait for RNAAS acceptance?
- **Cost.** One email to a person with astro-ph papers. No CPU, no download.
- **What it settles.** Whether I can post on arXiv at all. Endorsement is per category, and a first-time student submitter should not count on automatic endorsement (round 61).
- **Recommendation.** Find a name this week and ask only once the note is nearly ready. It blocks nothing today, so it ranks last.

## 9. Rescore the DR1 pilot after the fold leak (issue #181)

- **Question.** Shall I rescore the DR1 pilot with the fixed code, and in which form? The old code could let one copy of a repeated pair train the net that scored the other copy, so the DR1 result of no candidate is weaker than it looked.
- **Cost.** A full rescore of the PSF-flux sample, since the pilot tile files are gone. The download is roughly 1 GB (guessed) and the time for the collect step is not measured. For scale, the total-flux collect of the same 462 tiles took about 9 hours on 21 Dec (from the file times, median 61 s per tile). The PSF collect has far fewer pairs per tile, so I expect it to be shorter, but I do not know by how much. Training takes 54 to 71 minutes per seed under quiet.py. That is what the five single-seed runs of the leak pretest took (6163 to 7140 pairs, the pilot has about 6011). With the four seeds below I expect about 3.5 to 5 hours of training. The cheap step on the total-flux pairs is done (docs/RESULTS.md, 28 and 30 Dec), and it does not replace this.
- **What it settles.** Whether the leak hid a figure eight. The cheap step shows only how big the effect is, on a different sample, and does not close the issue.
- **How.** The folder ~/ih-runs/dr1_rescore does not exist yet, so both `--dir` and `--out` are new and empty. The tile list of the total-flux run holds the 462 pilot tiles and is only read. I run both commands through `python3 ~/.weekly-repo/quiet.py`, with `PYTHONPATH=src` and the Python in ~/.cache/ih-venv.
  - `scripts/scan_dr1.py collect --tiles ~/ih-runs/dr1_total/tiles.csv --dir ~/ih-runs/dr1_rescore/npz`
  - `scripts/scan_dr1.py train --dir ~/ih-runs/dr1_rescore/npz --out ~/ih-runs/dr1_rescore/flagged.csv --seeds 4 --recall-sep 0.3 2 2>&1 | tee ~/ih-runs/dr1_rescore/train.log` (the recall numbers are only printed, so the log keeps them)
- **Recommendation.** Yes to the full rescore, in daytime, before I write the note.

## 10. Net recall for the closest pairs (issue #185)

- **Question.** May I measure the recall of the DR1 nets again with core separations drawn over 0.3 to 2 arcsec? The planted systems so far cover about 0.64 to 2.6 arcsec.
- **Cost.** A model run, time UNVERIFIED.
- **What it settles.** The recall between 0.3 and 0.64 arcsec, which is not measured. I expect a small shift, and the limit table does not change.
- **How.** `scripts/scan_dr1.py train --recall-sep 0.3 2` prints this next to the usual recall. I compare the two lines of the same run, because the published nets are not saved. For the close pairs I rely on the line below 0.64 arcsec (about 30 planted systems per net and seed, so it is noisy). The 0.3 to 2 arcsec set also holds detached rings, because the separation is drawn independently of the ring radius.
- **Recommendation.** Yes, together with item 9, since both need the nets.

## 11. Headline limit: 0.050 or 0.055 per deg2

- **Question.** Do I quote 0.050 (fixed C = 0.5) or 0.055 (flat prior on C from 0.3 to 0.8)?
- **Cost.** None. A README edit follows the answer.
- **Recommendation.** Keep 0.050 as the main line and give 0.055 to 0.059 next to it, as docs/RESULTS.md does now.

## 12. Total-flux pairs: mask and scoring

- **Question.** Do I freeze mask 1421 (it keeps 32,355 of 35,302 pairs), and may I then score the total-flux pairs?
- **Cost.** The mask costs nothing. The scoring is a long run, time UNVERIFIED.
- **What it settles.** Whether there is a result on the larger pair set. I have not checked whether the pairs the mask drops are real.
- **Recommendation.** Decide the mask before any scoring, and score only after items 9 and 13.

## 13. Two checks on the total-flux pairs

- **Question.** May I run the blind cutout check of the flag (40 pairs with value 512 against 40 controls) and the spurious check?
- **Cost.** Blind check: about 4 MB of download and 10 to 30 minutes. Spurious check: about 462 queries.
- **What it settles.** The blind check can only show a large difference in the share of split galaxies (about 22 points). The spurious check tests the spurious flag cut on the collected pairs.
- **Recommendation.** Yes to the blind check. The spurious check can wait.

## 14. Venue for the note

- **Question.** Shall I send it to RNAAS first?
- **Cost.** None to decide. RNAAS takes 1,500 words or fewer and one figure or table, and is not peer reviewed.
- **Recommendation.** RNAAS in January, after I check that submissions have reopened (docs/WRITEUP_OUTLINE.md).

## 15. ESA memo download

- **Question.** May I download the ESA memo on the content of DR1 (EUCL-EST-ME-8-020)?
- **Cost.** One small PDF.
- **What it settles.** What the DR1 release contains. I have not confirmed whether it covers the MER catalogue.
- **Recommendation.** Yes.

## 16. Cross-match with the Peyton Survey ring list

- **Question.** May I download ring_galaxies.csv and ring_partners.csv from github.com/ogienet/peyton-survey (data_release_2, 575 rows and 13 pairs) and match them against my candidate and flagged lists? The list is unrefereed and AI-assisted (docs/LITERATURE_ROUND_74.md).
- **Cost.** Two small CSV files and a short match on my machine.
- **What it settles.** Whether their 11 double-ring pairs overlap with my candidates, which I need to know before I say anything about novelty.
- **Recommendation.** Yes, before the note.

## Held back, not on the list

These runs are still valid but are not decisions for today, because each waits on the items above. I said not yet to the full DR1 run and the faint-end scan.

- **Repeat-row check.** The pilot has 6929 rows but about 6011 unique pairs, so 918 rows are repeats. The 462 collected tiles sum to 131.4 deg2 and their union is 107.3 deg2, an overlap of 18.4% (docs/STATUS.md, 17 Dec), so I expect the tiles to explain most of the 918. The check is local, no network, seconds to minutes (UNVERIFIED), and it only fixes how I report 6929 rows and 57 unique pairs per deg2. It must start from the 6929 scored rows (7255 saved, 32 tiles had fewer than 5 backgrounds). The Q1 per-circle logs are gone, so the Q1 half may not be possible. I have no record that it has run. The rescore in item 9 would show the repeats again.
- **Full wide DR1 run (about 1,900 deg2).** About 106,000 pairs at 3 uJy and 2.5 s per pair is about 74 hours on one core (my multiplication, UNVERIFIED), 96 hours for the 2 uJy floor. It multiplies the area, not the completeness, so a null result would give about 0.003 per deg2 at C = 0.5. I start it only after the completeness is measured, and it must pause from 23:00 to 08:00.
- **Faint-end / deep-field scan (docs/FAINT_END.md, steps 3 to 6).** The Infinity galaxy is three deep-mode sources of 0.26, 0.50 and 0.16 uJy (flux_vis_psf only; 7.3, 5.5 and 1.8 uJy on total detection flux), 6 to 19 times below my 3 uJy floor, and I expect the existing net to be blind on it. Steps 3 and 4 are light (minutes). The retrain is an hour or more, and the deep scan is about 7 to 21 hours (my arithmetic). I decide on the retrain and the scan after I see where the Infinity cutout lands.
- **SourceXtractor++ trial.** A stand-in for MER's deblender, 2 to 3 hours of my time at most, with a download of several hundred MB (UNVERIFIED). The Apple-silicon conda build has an open segfault issue, the mamba on this Mac is broken, and I must read the setup scripts and licence first (rule 7). I do it only if items 2, 6 and 7 leave the completeness uncertain.

## Suggested order

1. Item 9, the rescore.
2. Items 5, 11 and 14, since they cost almost nothing and the helpdesk reply takes long.
3. Item 2 on one 0.5 deg box, then about 10 deg2, and item 3 at any point.
4. Item 10. Item 7 is done.
5. Items 12, 13 and 15.
6. Item 6 once items 2, 3 and 7 are done.
7. Item 8 near the end, when the note is nearly ready.

After items 2, 3, 7 and 9 I write the note with what is measured and describe the rest as pending, as in docs/WRITEUP_OUTLINE.md, section 6.
