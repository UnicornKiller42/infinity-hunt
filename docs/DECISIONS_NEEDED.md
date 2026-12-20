# Runs I have held back and need to decide on (19 Dec 2026)

This lists every run I have not started because it needs my go-ahead, or because I have not yet decided whether it is worth doing. Each block says what the run is, which open number it settles, what it costs, what could go wrong, and what I would do with each outcome. Facts come from docs/RESULTS.md, docs/STATUS.md, docs/GAIA_PAIR_TEST_PLAN.md, docs/INJECTION_PLAN.md, docs/PAIR_DENSITY_CHECK.md, docs/FAINT_END.md, docs/WRITEUP_OUTLINE.md and rules.md. Any cost figure that no document gives is marked UNVERIFIED. My rules say heavy work needs my yes for each run (rules.md, section 2), and no heavy work runs from 23:00 to 08:00 (section 3).

The open numbers behind all of this are two. The first is the completeness C in the limit 3.0 / (A x C), where A is about 120 deg2. At C of 0.3, 0.5 and 0.8 the limit is 0.083, 0.050 and 0.031 per deg2. The second is the source density, where I measured about 1.0e4 per deg2 above 3 uJy and a search snippet implies 2.75e4.

## 1. One-cone density re-query (total flux, spurious_flag = 0)

**What it is.** I re-query one cone of the wide-survey catalogue with a total-flux column instead of flux_vis_psf, keep only spurious_flag = 0, and count sources above 3 uJy per deg2 again. I would also check where the 2.75e4 figure comes from (docs/PAIR_DENSITY_CHECK.md, follow-up on the density gap).

**What it settles.** The factor of 2.7 between my 1.0e4 per deg2 and the 2.75e4 implied by the snippet (30 per arcmin2 at I_E 24.5, arXiv:2503.15303, seen only in a search summary). My earlier count used flux_vis_psf, with no spurious or point-like cut and no area correction for the 21 to 25% NaN rows. The causes I suspect (PSF flux under-measuring extended galaxies, a wrong snippet) are untested.

**Cost.** One small network query to IRSA, and almost no CPU. Disk: negligible. The doc calls it small and says it waits for tomorrow; I have no row-count estimate (UNVERIFIED).

**Risk.** Very low. The one trap is that the catalogue has many NaN fluxes, so the cut has to be applied again on my side, as scan_dr1.py already does.

**What I would do with each outcome.**
- If total flux brings the count close to 2.75e4, the pair excess of about 2 over random flips to a deficit of about 4. I would stop quoting the "twice the random expectation" comparison and treat the deficit as a possible sign of lost close companions, to be tested by the Gaia and injection runs.
- If the count stays near 1.0e4, my 57 unique pairs per deg2 stay about twice the random expectation of 24 to 32, and I would drop the snippet figure from the notes.
- Either way I would rewrite docs/PAIR_DENSITY_CHECK.md and the "numbers still missing" item 2 in docs/WRITEUP_OUTLINE.md.

## 2. Check whether the 918 repeat rows come from overlapping coverage

**What it is.** The pilot has 6929 rows but about 6011 unique pairs, so 918 rows are repeats. I would match the rows by position (and by object ids where I have them) and count how many repeats fall in the overlap of neighbouring tiles. The docs say the repeats come from overlapping tiles: the 462 collected tiles sum to 131.4 deg2 and their union is 107.3 deg2, an overlap of 18.4% (docs/STATUS.md, 17 Dec). You asked about my own overlapping cones. For the pilot, the docs describe tiles, not cones. The Q1 cones overlap little (union 12.67, 6.38 and 7.05 deg2 against sums of 12.72, 6.79 and 7.07, docs/STATUS.md, 18 Dec), so I would check both, but I expect the tiles to explain most of the 918.

**What it settles.** Whether the unique count of 6011 (57 per deg2) and the 6929 (66 per deg2) are reported correctly, and whether any repeat inflates the flagged list (13 flagged rows are 10 unique pairs). It does not change the limit, which uses area and not the pair count.

**Cost.** Local files only. No network, little CPU. Disk: none beyond the existing saved pair files. I have not timed it (UNVERIFIED), but it is a table match and I would expect seconds to minutes (UNVERIFIED).

**Risk.** Low. I note that 7255 pairs were saved and 6929 were scored, because 32 tiles had fewer than 5 saved backgrounds (docs/STATUS.md, 17 Dec). A repeat check has to start from the 6929 scored rows, or the numbers will not line up. The per-circle scan logs for Q1 are no longer on disk (docs/STATUS.md, 18 Dec), so the Q1 half of this check may not be possible.

**What I would do with each outcome.**
- If the repeats sit in tile overlaps, I note it in docs/RESULTS.md and keep quoting 57 per deg2 (unique) and the 6929 rows as rows.
- If a share of the 918 does not sit in any overlap, I would look for another cause (the same pair found by two cones or two passes) before quoting a pair count in the note.

## 3. Gaia pair cross-check

**What it is.** I take real Gaia DR3 pairs 0.5 to 2 arcsec apart (G 17 to 21) in about 10 deg2 of Wide-mode tiles I already scanned, match them to the Euclid DR1 MER catalogue, and sort each pair as recovered, merged, lost (one or both) or shredded, in 0.25 arcsec bins, with a 30 arcsec offset control (docs/GAIA_PAIR_TEST_PLAN.md). I would start with one 0.5 deg box and go to 40 deg2 only if the 0.5 to 1.0 arcsec bin has fewer than 100 pairs.

**What it settles.** The MER recovery fraction for resolved point-source pairs per separation bin. That bears on the completeness bracket of 0.3 to 0.8, and on my own working range of 0.6 to 0.95 for the MER pair step, which is not from a paper.

**Cost.** Network: a Gaia archive query (a few thousand rows) and one box query to IRSA per 0.5 deg box, about a million MER rows per 10 deg2 without a flux cut (UNVERIFIED, from the density in RESULTS.md). CPU: a script of a few minutes at most (plan, "Order of work and cost"). Disk: small. The plan says I will not start until I give my go-ahead.

**Risk.** The result is for stars, so it is biased high for galaxies and for the figure-eight case, and biased high below 1 arcsec, because Gaia resolves only the easy pairs there. The plan expects only 10 to 40 pairs below 1 arcsec in 10 deg2, and all of its pair-count and Gaia-completeness figures are UNVERIFIED. Epoch handling (proper motion over about 9 years can be as large as my matching radius) needs care. Several column names in the MER query are not rechecked against the schema. Wide-mode results do not carry to the Deep tiles.

**What I would do with each outcome** (from the plan).
- Recovered share at 0.8 or more in all bins: 0.8 is supported as an upper bound for point sources. I would still keep 0.5 as the main line.
- Between 0.5 and 0.8: keep 0.5 and tighten the statement of its uncertainty.
- Between 0.3 and 0.5 in the 1.0 to 2.0 arcsec bins: move the main line to 0.3 and quote about 0.083 per deg2.
- Below 0.3 above 1 arcsec: the bracket goes down, the limit rises above 0.083 per deg2, and I say the catalogue pair route is weak and an image-based search is needed.
- A sharp drop with separation: quote the limit as a function of separation, not one number.
- Under about 30 pairs below 1 arcsec: no change to the bracket from this test for that range.

## 4. COSMOS2025 / COSMOS-Web truth-set test

**What it is.** I compare MER positions with the COSMOS2025 catalogue (built from COSMOS-Web JWST data) in COSMOS, and look for pairs that JWST resolves at 0.3 to 2 arcsec and MER lists as one source. That would give a direct MER miss rate for galaxies, which is the thing the Gaia test cannot give. Gasparetto et al. (arXiv:2611.16825) already compare MER with COSMOS2025 positions (docs/INJECTION_PLAN.md).

**What it settles.** The same completeness number as the Gaia test, but for real galaxy pairs and down to about 0.3 arcsec, where Gaia says nothing.

**Cost.** Not estimated in any document (UNVERIFIED). The plan says it "needs more reading first". It would use the COSMOS2025 catalogue, which is public, and MER rows in COSMOS (about 2 deg2 in DR1). I would not need the JWST mosaics themselves for a catalogue match. If I used the pixels, I found no licence text, so the licence has to be checked before any pixels go into this repository (docs/FAINT_END.md, round 24 note). Download size: UNVERIFIED.

**Risk.** COSMOS2025 itself may merge or split close pairs, so it is a truth set only to the extent that its own deblending is better than MER's. COSMOS2025 gives completeness only against PRIMER-COSMOS sources by magnitude, and I found no close-pair completeness or injection test in it. The Infinity galaxy sits in COSMOS, so I can use it as a spot check. The deep-mode deblending configuration differs from Wide mode, so the result applies to deep mode only.

**What I would do with each outcome.**
- A miss rate under about 20% at 0.6 to 2 arcsec: supports the 0.6 to 0.95 bracket, and I keep 0.5 as the main line.
- A miss rate near or above 50% in the pair window: I would move to 0.3 and say that the pair route is weak, and I would raise the priority of an image-based search.
- Either way I would read the result next to the Gaia and injection numbers, not alone.

## 5. GalSim injection run on the 745 cutouts

**What it is.** I run scripts/inject_galsim.py in the separate GalSim venv on the 745 real DR1 background cutouts, with Sersic cores (n of 1, 2, 4; half-light radius 0.1 to 0.5 arcsec), separations of 0.2 to 4.0 arcsec in 0.2 steps and flux ratios of 1 to 3, with `--psf-fwhm 0.19` for the mosaic. With 5 trials that is 3725 planted pairs per run. I would also run it with `--rings` and with a second, lower `--peak-snr` (docs/INJECTION_PLAN.md). That venv needs scipy first, since the peak finder uses it.

**What it settles.** The share of planted figure eights that a peak finder splits into two, by separation and ratio, with real-shaped cores and rings. It replaces my own 0.6 to 0.95 bracket for the MER pair step with a measured number, though still as an upper bound, because a peak finder is the easiest detector.

**Cost.** CPU only, no network, small disk. A few thousand small renderings, "on the order of minutes to tens of minutes on one core, I have not timed it". A full run with rings, several depths and three trials is a rough 10 to 60 CPU minutes (docs/INJECTION_PLAN.md). Only a 0.4 s smoke test has been run so far. Under rule 2 this is a run longer than a few minutes, so I need to say yes, and I would run it outside 23:00 to 08:00.

**Risk.** The result is an upper bound for MER. The peak finder has no PARENT_ID, so the "with fragments" column over-counts. The depth is a single peak S/N (default 20), and there is no magnitude axis, because I have not calibrated the VIS zero point against the cutouts. Whether a PSF model ships with the tiles is not yet checked. I have not decided which depths to plant (open question 3 in the plan).

**What I would do with each outcome** (from the plan).
- Split share across 0.3 to 2 arcsec at 0.5 or more: the 0.5 stands and the limit stays at about 0.05 per deg2.
- 0.8 or more for the peak finder, and the real-pair anchor agrees: I may move to 0.031 per deg2, but I would still quote 0.5 for the main line.
- Around 0.2 to 0.3: the limit goes to 0.1 to 0.15 per deg2, and I say the search is weak below about 0.6 arcsec.
- Below 0.3: the limit goes to 0.1 per deg2 or more, and a second route on the image becomes necessary.
- The result that counts most is the two-match recovery at 1 to 1.5 arcsec with rings and Sersic cores, because that is where the Infinity galaxy sits.

## 6. Full wide DR1 run (about 1,900 deg2)

**What it is.** I run the same pair scan, cutout reading and scoring over the full wide survey, which is about 1,900 deg2 (1975 in the overview paper) against 105 deg2 now, about 18 times the area (docs/RESULTS.md, section 5; docs/WRITEUP_OUTLINE.md).

**What it settles.** It multiplies the area and not the completeness. If it also finds nothing, the limit drops to about 0.003 per deg2 at a completeness of 0.5 (my own computation in docs/RESULTS.md, section 5). If it finds something, I would have a real candidate list for the first time. It does not settle the completeness number, so the limit would only be as good as that number.

**Cost.** CPU: the pair count would be about 106,000 at 3 uJy (docs/FAINT_END.md), and the cutout read costs about 2.5 s per pair, so about 74 hours on one core. That hour figure is my own multiplication of two numbers from the docs and not a measured run (UNVERIFIED). The same doc gives 96 hours for the 2 uJy floor. Network: not estimated in any document (UNVERIFIED), at about 16 kB per cutout with fastcut.py, so on the order of 1.7 GB for 106,000 cutouts (my arithmetic, UNVERIFIED). Disk: not estimated (UNVERIFIED). Also needs the net scored over all pairs and every flagged pair looked at by eye. The docs say the compute cost is the reason it is not run, and that it is not planned yet.

**Risk.** Long CPU load on the Mac, and my night rule means it must pause from 23:00 to 08:00. DR1 is CC BY-NC 3.0 IGO, so no DR1 pixels may go in the public repo. A large flagged list would need a lot of eyeballing, and the flagged rate on plain backgrounds is 3% to 10% (3% and 6% for the DR1 nets). The completeness stays a guess until runs 3 to 5 are done.

**What I would do with each outcome.**
- If it finds nothing: quote the new limit, with the completeness stated as measured by then.
- If it finds candidates: look at every flagged pair by eye, then run the X-ray and radio gap match for the first time on a real candidate (it has never been run on one).
- I would only start it after the completeness is known (see the order below).

## 7. Faint-end / deep-field scan

**What it is.** A search below 3 uJy per core and up to a flux ratio of 5, mainly in the deep fields. It is steps 3 to 6 of the ordered steps in docs/FAINT_END.md. Step 3 (read the noise of a few tiles and score the Infinity galaxy cutout from the deep-mode tile with the existing net) is light. Step 4 (inject_completeness.py on deep-mode cutouts with fluxes down to 0.3 uJy per core and ratios to 5) takes minutes. Step 5 is retraining a faint net on deep noise. Step 6 is the scan of the deep-mode catalogue pairs at 1 uJy and ratio 5.

**What it settles.** Whether my search can say anything about objects like the Infinity galaxy itself. That object is three deep-mode sources of 0.26, 0.50 and 0.16 uJy (about 0.9 uJy together, I_E about 24.0). It fails the 3 uJy floor by a factor of 6 to 19 per source, and its outer pair has a flux ratio of 3.2. If most figure eights are that faint, the bright-bin limit says almost nothing about the population. The scan would also give the limit's second bin (1 to 3 uJy per core).

**Cost.**
- Steps 3 and 4: light to medium, local, minutes of CPU, plus a few cutout downloads (UNVERIFIED size, at about 16 kB per cutout).
- Step 5, retrain: CPU time not estimated. Earlier training took tens of minutes for 4000 planted images over 30 epochs, so I would plan on an hour or more (docs/FAINT_END.md).
- Step 6, deep scan: about 10,000 to 30,000 pairs at 1 uJy over 30 to 50 deg2, at 2.5 s per pair, so about 7 to 21 hours (my arithmetic in the doc, extrapolated from COSMOS, where the density is highest).
- The wide survey at 2 uJy (step 7) is the same decision as run 6.
- Zoobot comparison would add dependencies (PyTorch, timm); not planned yet.

**Risk.** The net has nothing to find at about 40 noise units, which is where the Infinity sources sit on the wide noise scale (my estimate), so I expect the existing net to be blind on that cutout. No published recall near I_E 24 exists, so any faint recall has to be mine. Recall will probably fall off below about 30 units even on deep noise. The catalogue is less reliable near its limit, the deep deblending configuration is called suboptimal in the literature, and the faint pair completeness is unknown. A deep-field limit does not carry over to the wide survey, and COSMOS alone (about 2 deg2) would give a limit of order 3 per deg2 at C of 0.5 (3 / (2 x 0.5), my arithmetic). In Q1 the deep fields are only single-visit Wide depth, so I must read the noise from the tiles and not assume it.

**What I would do with each outcome.**
- If the net flags the Infinity cutout at its real noise: the faint end is workable, and I would go to steps 4 to 6.
- If the net is blind (the expected answer): I log how far below the threshold it is, and I decide whether the faint net is worth an hour or more of training.
- If the faint recall edge is above about 30 units per core: I would quote it as the edge, say bin B has no limit, and write the sentence that the search says nothing below 1 uJy.
- If everything on the faint side is blind: the image-based route that RESULTS.md calls the honest next step.

## 8. SourceXtractor++ trial

**What it is.** I run SourceXtractor++ on the injected cutouts as a stand-in for MER's detection with a standard multi-threshold deblender. MER uses it only for detection, and its real deblender, ASTErIsM, has unpublished parameters and no runnable public version, so this is a stand-in and not MER (docs/INJECTION_PLAN.md; docs/SEXTRACTORPP_VET.md). I would install the prebuilt conda package pinned to 1.1.0 or 1.0.3 in a separate Python 3.11 environment, and stop after 2 to 3 hours.

**What it settles.** How much the split share moves when I use a real segmentation and a real deblender instead of a peak finder. If the answer moves a lot when I vary its deblending settings (partition-min-contrast, threshold count), that spread is the uncertainty to quote.

**Cost.** My own time: probably a few hours, and "some tens of minutes of CPU" once it works (docs/INJECTION_PLAN.md, not measured). Download: probably several hundred MB with dependencies, not checked (UNVERIFIED). Disk: the same order.

**Risk.** Two known prerequisites: the Apple-silicon conda build has an open segfault issue (their issue 623), and the mamba on this Mac is broken and has to be repaired first. Nothing is installed yet. The licence is LGPL-3.0, so I call it as a separate program. Before install I read the setup scripts and licence, as rule 7 requires, and Round 4 never opened them. The result would still be a stand-in. If the conda route fails, the fallback is the peak finder plus the real-pair anchor, or a small DENCLUE-like stand-in of my own, labelled as mine.

**What I would do with each outcome.**
- If it splits at 0.5 or more across the pair window: that supports 0.5 and a limit of about 0.05 per deg2.
- If it gives 0.2 to 0.3: the limit moves to 0.1 to 0.15 per deg2 and I say the search is weak below about 0.6 arcsec.
- If it will not run within the 2 to 3 hours: I drop it, and rely on runs 3, 4 and 5.

## Suggested order

1. **Density re-query (run 1).** It is one small query, it decides whether I may say anything about completeness from the pair counts, and it is the first item in my own order in docs/WRITEUP_OUTLINE.md.
2. **Repeat-row check (run 2).** It is local and free, and it can be done at the same time. It only fixes how I report the 6929 and 6011.
3. **Gaia pair cross-check (run 3),** first on one 0.5 deg box, then 10 deg2. Small, public services, and it gives the first measured completeness for point sources.
4. **GalSim injection (run 5),** outside the night hours. CPU only. It gives the measured split share for real-shaped cores and rings.
5. **COSMOS2025 truth set (run 4).** It needs reading and a licence check first, so I start the reading while the runs above go. It is the only test on real galaxy pairs.
6. **SourceXtractor++ trial (run 8),** only if runs 3 to 5 leave the completeness uncertain, because it costs the most of my own time for a stand-in result.
7. **Faint-end steps 3 and 4 (run 7),** the light ones, then decide on the retrain and the deep scan once I see where the Infinity cutout lands.
8. **Full wide DR1 run (run 6),** last, and only after the completeness is measured, because it multiplies the area and not the completeness.

After 1 to 5 I write the note with what is measured and describe the rest as pending, as in docs/WRITEUP_OUTLINE.md, section 6.
