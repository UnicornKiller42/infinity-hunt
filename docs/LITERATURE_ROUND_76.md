# Literature round 76 (2026-12-31): close pairs in the DR1 MER catalogue, and ring visibility again

Questions: (a) is there anything new on how completely the Euclid MER catalogue keeps or splits pairs below 1 arcsec, especially for DR1, and (b) is there a measured or simulated visibility time for two-ringed head-on collisions that could replace the borrowed 45 Myr?

Method and limits. I skimmed rounds 74 and 75, grepped LITERATURE.md, and checked arXiv ids against docs/. I used about 20 web searches and page requests, HTML and abs pages only. The fetch tool summarises pages and cuts long ones, so "read" means I saw part of a page through that summary. I ran no astronomy code.

## Result in one line

I found no DR1 completeness curve against separation and no visibility time for two rings, so nothing changes in the numbers; the closest new item is a count of known lensed quasars in a DR1 catalogue search.

## (a) Close pairs in MER

1. He, Tang and Shu, DR1 lensed quasar search, arXiv:2611.39459 (HTML read in part; the paper is already in docs, but I did not find these counts there).
   Sect. 2.2: of 23 known lensed quasars, 4 have at least two counterparts in the parent catalogue, 12 have one and 7 have none. Sect. 5: looser cuts and Gaia neighbours raise the number recovered to 14 of 23. In five systems MER records a single extended or blended source.
   How to read it: the parent catalogue is filtered for quasar candidates, so "4 of 23" mixes selection cuts with deblending and is not a MER completeness. The five blended cases are the deblending part. I saw no separations for these 23, so I cannot say how many are below 1 arcsec.

2. White dwarf companion search in DR1, arXiv:2611.36036 (HTML read in part; NEW).
   It searched MER within 3 arcsec of each target. In 179 of 193 ambiguous cases, a component shares the target's MER deblend parent. I saw no recovery against separation. The 3 arcsec search and the 179 of 193 are in Sect. 3.5, on contamination by resolved neighbours (seen in a later check).

3. Wide ultracool companions to white dwarfs in DR1, arXiv:2612.17138 (HTML read in part; NEW).
   The neighbour search starts at 1 arcsec (Sect. 2.3), so it says nothing about closer pairs. I saw no completeness curve against separation.

4. Ultracool dwarf papers, arXiv:2611.35138 (NEW) and arXiv:2611.21896 (in docs since round 49).
   The first lists a possible binary at 0.2 arcsec, and the second reports three VIS binaries at 0.22 to 0.53 arcsec. Neither part I saw says whether MER has one row or two. Appendix E of 2611.21896 again did not come through, so the round 49 claim that pairs are lost below about 0.75 arcsec stays UNVERIFIED.

The best direct statement is still the Q1 one already in docs (arXiv:2508.19494, Sect. 4.4): MER is not effective below 0.8 arcsec at flux ratios above 2.

## (b) Visibility time for two rings

I found nothing new. The searches led back to work already in docs: the equal-mass runs of Gerber and others, where a ring is identifiable for under 100 Myr (as cited by Romano and others, arXiv:0807.1477; these are not runs by Romano and others), the EAGLE median of about 700 Myr for single drop-through rings (arXiv:1807.08251), and the Taffy model of round 75. None of these measures how long two rings around two nuclei are seen together. The 45 Myr stays a borrowed number, and the text should keep saying so.

Not checked: the full text of any paper above, and ADS or journal pages for work that is not on arXiv.

## Later check, 31 Dec 2026

I compared identifiers, authors and the main numbers with arXiv abstract or HTML pages, through page summaries. The lens counts in item 1, the 179 of 193, the 1 arcsec inner limit, the three binaries at 0.22 to 0.53 arcsec and the 0.8 arcsec statement in arXiv:2508.19494 Sect. 4.4 agreed. Still UNVERIFIED: the 0.2 arcsec possible binary in arXiv:2611.35138, the 0.75 arcsec claim from Appendix E of arXiv:2611.21896, the EAGLE 700 Myr (not in the abstract, not rechecked in the text), and the original Gerber paper.

## Index lines

- LITERATURE_ROUND_76: no DR1 pair completeness curve and no two-ring visibility time found; arXiv:2611.39459 has 5 of 23 known lensed quasars as a single MER source (separations not seen). 45 Myr unchanged.
