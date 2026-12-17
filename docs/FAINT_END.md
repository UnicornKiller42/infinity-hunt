# Plan: the faint end (below 3 uJy)

Written 2026-12-16 from docs/STATUS.md, docs/RESULTS.md, docs/INJECTION_PLAN.md, docs/LITERATURE.md and scripts/scan_dr1.py. Numbers marked (my estimate) are my own arithmetic and not measured.

## The problem

The one real figure eight I can look up is the Infinity galaxy. MER deep mode (euclid_dr1_mer_catalogue_deep_mode) lists it as three sources with flux_vis_psf of 0.26, 0.50 and 0.16 uJy, about 0.9 uJy together. The DR1 pilot in scan_dr1.py only keeps sources of at least 3 uJy and pairs with a flux ratio of at most 3. The outer pair here is 1.4 arcsec apart with a ratio of 3.2. So the Infinity galaxy fails both cuts, and fails the flux floor by a factor of about 6 per source. The limit of 0.05 per deg2 is therefore a limit for systems at least 3 uJy per core and a ratio of 3 or less, and the one real example is outside that range.

Two caveats come first. The catalogue list is a deep-mode list, which is deeper than the wide survey, so in the wide survey this object would probably be one faint source or none. And three sources, with the middle one the brightest, is not a pair. The pair route would see the outer two at best.

## Which cuts to relax and what each costs

The pilot found 6929 pairs in 105 deg2 of scored tiles, which is about 66 per deg2 at 3 uJy (the figure to use). This is what each relaxation costs.

**Flux floor, 3 uJy down to 1 uJy (and later 0.3).** My first guess was that close pairs are mostly chance neighbours, so they would grow with the source density squared, and with three times the sources at 1 uJy that gave about 600 pairs per deg2. That guess was too high and is replaced by a measurement. In seven normal cones of 0.2 deg2 in the DR1 wide-survey catalogue, the valid pairs (separation 0.3 to 2 arcsec, flux ratio 3 or less) per deg2 are about 56 at a floor of 3 uJy, about 73 at 2 uJy and about 156 at 1 uJy. The ranges are 20 to 173, 38 to 194 and 122 to 270. Each cone holds only 4 to 34 pairs, so the scatter is large and these are rough numbers. Going from 3 to 1 uJy costs about three times as many pairs, not nine or ten. The pilot figure of 66 per deg2 at 3 uJy is normal.

Two things in the data need to be said. First, one field (RA 49.0, Dec -45.4) is an outlier with about 1000 pairs per deg2 at 3 uJy. Its catalogue is mostly spurious detections: 52% of its valid sources have spurious_flag 1 and 150 of its 201 pairs have both members flagged. Without them 11 pairs are left, 56 per deg2, which matches the others. Second, many catalogue rows have a flux_vis_psf of NaN, even when the query asks for flux of 3 or more, so the flux cut has to be applied again on the client (scan_dr1 does this through close_pairs). One field (RA 40.3, Dec -45.5) is 78% NaN, so a low count there means missing data and not an empty sky. The NaN rows, duplicate object ids and tile overlap do not explain the outlier (valid pairs closer than 0.3 arcsec number 0 or 1 per cone, none cross tiles).

For the 1900 deg2 of the full DR1 this means about 106000 pairs at 3 uJy, about 139000 at 2 uJy and about 300000 at 1 uJy (my arithmetic from the means above). Deep mode is a different case. In euclid_dr1_mer_catalogue_deep_mode (three COSMOS cones of 0.2 degree radius, one EDF-F cone) the valid pairs per deg2 are 56 to 127 at 3 uJy, 334 to 605 at 1 uJy, 1840 to 2320 at 0.5 uJy and about 9000 at 0.25 uJy. The earlier estimate of 156 per deg2 at 1 uJy was therefore 2 to 4 times too low for deep mode, and below 1 uJy the count grows about 4 to 5 times per halving of the floor. The EDF-F cone is lower by a factor of 4 to 8 (16 per deg2 at 3 uJy, from only 2 pairs), and EDF-N has no rows in the table. Spurious flags are 0.0 to 0.1% in deep mode, so they drop nothing there, and 9 to 10% of the rows have NaN fluxes. The pair completeness at 1 uJy is still an unknown, because the catalogue gets less reliable near its limit and the deblender splits and merges faint sources differently.

**Spurious flag as a cut.** scripts/scan_dr1.py now stores spurious_flag, det_quality_flag and deblended_flag with every pair and has the options --drop-spurious, --drop-dq-mask (default `default`, a preset of det_quality_flag bits; off unless given), --flux-min and --flux-max. The three Infinity galaxy rows in the deep-mode catalogue all have spurious_flag 0 (det_quality 0, 2, 2 and deblended 0, 1, 1), so a spurious_flag == 0 cut keeps them. Of the 13 pair entries above a logit of 2.2 in the DR1 pilot only one pair (RA 53.500, Dec -47.036, logit 2.89) has both members flagged, and the top 40 hold two such pairs. So the top candidates are not catalogue junk. The deblended_flag is 1 on both members of almost every close pair, so it is no use as a cut. A caveat from the literature: the DR1 team found the flag threshold of 0.5 too aggressive, and the flag was tuned for the Wide survey, so on deep tiles it may remove real faint sources. Use it as a flag to look at first, and check what it drops before using it as a hard cut on faint pairs.

**Flux ratio, 3 up to 5.** Allowing a ratio up to 5 adds pairs where one core is much fainter. In deep mode the share is +20 to 40% at 3 uJy and +12 to 25% at lower floors. The cost in net work is the same as for the flux floor, and a faint companion at a ratio of 5 near a bright core is also where the deblender fails most often (see the 0.6 arcsec result in the injection test), so the completeness drops again here. I would move the ratio to 5 together with the floor and not separately, because the Infinity outer pair sits at 3.2 and a cut of 5 gives margin for a moderate increase in pairs (the deep-mode shares above).

**Net work.** The cutout read costs about 2.5 s per pair (STATUS 2026-12-11) and 16 kB per cutout with fastcut.py. At about 300000 pairs (1 uJy over the full DR1) that is about 210 hours of reading on one core (my arithmetic), so a floor of 1 uJy over the full DR1 is still not practical as it stands, though it is much less bad than the old guess. At 2 uJy it is about 96 hours. It is practical on the deep fields, where the area is small. For the wide survey the sensible step is to go to 2 uJy first, since it adds only about 30% more pairs than 3 uJy, then count and decide.

## Can the net say anything at 0.9 uJy

No. The net was trained on planted cores of 100 to 1000 noise-sigma units per core, and the recall is 0.78 at 100 to 200. The 21 mag galaxy is about 700 units, and 21 mag is about 16 uJy, so one uJy is roughly 44 units (my estimate from those two numbers, valid only for the wide-survey noise). On that scale the three Infinity sources are about 11, 22 and 7 units, and the total is about 40. The earlier test of the real cutout gave a logit of -2.7 at a total of 200 (about 4.5 uJy), so at 40 the net has nothing to find. This is not a failure of the net, the signal is at the noise level in a wide-survey tile.

What a retrain needs:

1. A noise level where 0.5 uJy cores are not buried. That is the deep fields, where the VIS noise is lower. How much lower I do not know yet. It is a number to read from the tile backgrounds (the same 1.4826 times the median absolute deviation that train already uses) and it decides the whole faint test.
2. Planted systems from 10 to 100 units per core on the deep-field noise scale, with the ring share of 0.1 to 0.6 and Sersic cores as in INJECTION_PLAN.md. The flux range in make_training_set would change from (100, 1000) to something like (10, 1000), probably as a log-uniform draw so the faint end is not starved.
3. Real deep-field pairs as negatives, with the same mining as before (half train, half scored, then swap).
4. A recall curve by flux per core down to the new floor, as the 2026-12-13 curve did, because the number I need to quote is where the recall falls under 0.5.
5. The recall will probably fall off below about 30 units even at the lower noise, because the rings are fainter than the cores by up to a factor of 10. I want to find that edge and quote it, not train through it.

A separate net for the faint end is cleaner than one net for both, because the noise statistics differ and the 3% flagged-background rate must be re-measured.

## Deep fields as the test set

COSMOS deep mode and the EDF tiles are the places where the faint end can be tested, because the VIS noise is lower. The Infinity galaxy is in COSMOS deep mode, so it is also the one real positive I can put in the test, which no wide tile offers.

- Where the real object sits: three catalogue sources, one in the pair and one more. Show the net its cutout from the Euclid deep-mode tile (not the JWST F150W one used before), at the real noise. This is the anchor test that was missing. If the net flags it, the faint end is workable. If not, I learn how far below the threshold it is.
- Planted systems at 10 to 100 units on the deep noise, with the recall by flux and separation.
- Scan of the deep-mode catalogue pairs at 1 uJy and ratio 5: count first, then score. The area is small (see the Round 7 facts below), so the number of pairs stays manageable: at the measured deep-mode density of 334 to 605 per deg2 at 1 uJy, 30 to 80 deg2 is about 10000 to 48000 pairs (my arithmetic, extrapolated from COSMOS, where the density is highest).
- A caution: the deep field is deeper, so a given uJy value is a better-measured source there than in the wide survey. A limit from the deep fields is for faint systems per deg2 in the deep fields, and it does not carry over to the wide survey, where faint systems would not be detected at all. For COSMOS alone the area is only about 2 deg2, so the limit from it would be loose, of order 1 per deg2 even at a good completeness (3 / (3 x 0.5) is 2, my arithmetic for 3 deg2). Over the whole deep area it could be tighter, but that depends on how many passes each field has.

## What Round 7 of the literature notes adds

All of this is from docs/LITERATURE.md Round 7. Items marked UNVERIFIED there stay unverified here.

- **No published faint floor.** Nobody has published a recall-versus-magnitude curve for recognising double nuclei or rings in VIS. The Euclid ML papers (Galaxy Zoo, mergers, lenses) cut to bright or large objects or give no recall by brightness. So my own recall curve against flux on deep noise is the only way to state a faint limit. This supports the two-bin statement below.
- **Deep-field area.** The DR1 overview abstract (arXiv:2611.16510) gives 77 deg2 for the Euclid Deep Fields combined and 1975 deg2 for the wide part. The figure of about 53 deg2 from search summaries is unverified, and I cannot reconcile 53, 63 (the Q1 released footprints) and 77 without the field papers. So I plan with 77 deg2 as the upper limit and 30 to 50 deg2 of better-than-wide depth as the realistic test set. The passes in DR1 are also uneven (EDF-North and South about 10 to 11, Fornax 2, UNVERIFIED), so the depth gain differs by field and should be read from the tile noise in step 2.
- **COSMOS.** About 2 deg2 at about 5 times the wide depth (UNVERIFIED), in DR1 in full. It holds the Infinity galaxy, so it is the one place with a real positive.
- **Zoobot.** The code is GPL-3.0. The pretrained weights are on HuggingFace, and the Euclid encoder (zoobot-encoder-euclid) is listed as Apache-2.0 with an empty model card. If I use it I cite the JOSS paper (doi 10.21105/joss.05312) and the Galaxy Zoo Euclid paper (arXiv:2503.15310). Fine-tuning needs PyTorch, timm and a long CPU run or a GPU, which is heavy. The cheap option is to freeze the encoder, take embeddings and train a small head as a comparison to my CNN. This needs new dependencies, so it needs the owner's OK, and the GPL reading (installed package versus copied code) should be checked before I rely on it. I think the pretraining may help little here, because it was done on bright resolved galaxies.

## How the limit statement must change

The current statement, 0.05 per deg2 at completeness 0.5, is silent about brightness. After this it must name the brightness and split into two bins:

- Bin A (bright): at least 3 uJy per core, ratio 3 or less. The wide-survey limit of about 0.05 per deg2 (0.03 at 0.8) stands, over about 120 deg2 (about 1900 deg2 if the full run is approved).
- Bin B (faint): 1 to 3 uJy per core, ratio 5 or less. Only with the retrained net, only over the area where the pair catalogue and the net have both been measured, and with the completeness measured for that bin. If it cannot be measured, bin B gets no limit, only the sentence that the search says nothing there.
- Below 1 uJy per core (the Infinity galaxy): no limit. The statement should say this in words, with the Infinity galaxy as the example that sits in it, three sources of 0.16 to 0.5 uJy.

A word on the completeness behind these limits. The 0.5 and 0.8 are tied to my own bracket of roughly 0.6 to 0.95 for the MER pair step, which I took from the Round 11 literature (no published curve exists; DeepDISC-Euclid, arXiv:2604.03182, finds about 30% more sources than MER). That bracket is for bright, equal-flux pairs, so for bin B at a ratio up to 5 and cores of 1 to 3 uJy I expect it to be lower, and the injection test has to measure it there. Gasparetto et al. (arXiv:2611.16825) call the DR1 deep deblending configuration suboptimal, which is another reason not to carry the bright-bin value down to the faint end. The limit formula and the area of about 120 deg2 do not change.

The rate conversion (rate_conversion.py, lifetime 45 Myr) must carry the brightness too. A rate limit for figure eights at least 3 uJy per core is not a rate limit for the population, because the one real example I know is a factor of 6 fainter. If most figure eights are as faint as the Infinity galaxy, the bright-bin limit is nearly empty of information. This is the main reason to do the faint end at all. The fraction of the population above 3 uJy is unknown, and I have exactly one object that says it is probably small.

## Ordered steps

Status as of 2026-12-16. Steps 1 to 3 are done in the form that was possible today. The rest is open, and steps 5 to 7 are heavy and need the owner's OK.

1. **Count only (light). Done.** Wide survey, seven normal cones at floors 3, 2 and 1 uJy: about 56 / 73 / 156 valid pairs per deg2. Deep mode: 56 to 127 / 334 to 605 / 1840 to 2320 / about 9000 per deg2 at 3 / 1 / 0.5 / 0.25 uJy, with the ratio-5 share given above. The outlier field and the NaN rows are explained (see above).
2. **Spurious-flag check and code (light). Done.** The Infinity rows all have spurious_flag 0, the top pilot candidates are mostly not flagged, and scan_dr1.py stores the three flags and has --drop-spurious, --drop-dq-mask, --flux-min and --flux-max. Still open: re-run the pilot with the flags stored, one query per tile (an OR of CONTAINS circles fails at IRSA).
3. **Noise per field and Infinity anchor (light). Open.** Read the background noise (1.4826 times the MAD) of a few wide tiles, COSMOS deep and EDF tiles. Cut out the deep-mode VIS tile at 150.0591, +2.2199 and score it with the existing net at its real noise. If the net is blind there, that is the expected answer and goes into STATUS. The catalogue part of the anchor is done (three sources, flags as above).
4. **Completeness at the faint end (light to medium). Open.** Run inject_completeness.py on deep-mode cutouts with fluxes down to 0.3 uJy per core and ratios to 5. Takes minutes. Gives the pair share for bin B.
5. **Retrain the faint net (heavy, needs the owner's OK).** make_training_set with flux range from 10 and the deep noise, mined with real deep pairs, recall curve by flux. CPU time not estimated. The earlier train runs took tens of minutes for 4000 planted images over 30 epochs, so with two halves and more epochs I would plan on an hour or more. Needs a time window outside 23:00 to 08:00. The Zoobot frozen-embedding comparison belongs here and needs its own OK for new dependencies.
6. **Scan of the deep fields with the faint net (heavy, needs the owner's OK).** Cutouts at about 2.5 s per pair. With 334 to 605 pairs per deg2 at 1 uJy over 30 to 80 deg2 that is about 10000 to 48000 pairs, so about 7 to 33 hours (my arithmetic from the measured COSMOS density). A floor of 3 uJy or a smaller area cuts this a lot. Every flagged pair gets looked at on picture sheets, as before.
7. **Wide survey at 2 uJy (heavy, needs the owner's OK).** The count is now known to be only about 30% above 3 uJy, so the count condition is met. The cost is about 96 hours of reading on one core for the full DR1, and it is the same OK as for the 1900 deg2 run.
8. **Rewrite the limit statement (light).** In RESULTS.md and the paper, with the two bins and the sentence for below 1 uJy. Can be done now for bin A and the below 1 uJy sentence, bin B waits for steps 4 to 6.
9. **Only if all of the above is blind:** the source-free route on the image, which RESULTS.md already lists as the honest next step. Not planned here.

## Open decisions

1. The owner's OK for the heavy steps 5 and 6 (retrain on the deep fields and the deep scan), and a time window outside 23:00 to 08:00.
2. Whether the wide-survey faint scan (step 7) is wanted at all, or whether the faint end stays a deep-field statement only, with the wide limit named as "at least 3 uJy per core".
3. Whether to say in the paper that the Infinity galaxy itself sits below the sensitivity of the search, as written above, or to keep that sentence for the discussion only.

## Summary

- The Infinity galaxy is three deep-mode sources of 0.16 to 0.5 uJy (all spurious_flag 0), so it fails the 3 uJy floor and the ratio cut of 3, and the limit of 0.05 per deg2 holds only for systems at least 3 uJy per core; the net cannot say anything at about 40 noise units.
- The pair count is measured, not guessed: about 56 / 73 / 156 valid pairs per deg2 at floors 3 / 2 / 1 uJy in the wide survey (7 normal cones, wide scatter) and 56 to 127 / 334 to 605 per deg2 at 3 / 1 uJy in deep mode, the outlier field is spurious detections, and Round 7 finds no published faint floor, about 77 deg2 of deep field (53 unverified) plus 2 deg2 COSMOS, and Zoobot as an option that needs the owner's OK.
- Steps 1 to 3 are done or light, the retrain, the deep scan and any wide faint scan (steps 5 to 7) stay heavy and need the owner's OK and a time window outside 23:00 to 08:00.
