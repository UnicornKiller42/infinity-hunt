# Literature round 79 (2027-01-01): settling claims left unverified, and a check for new papers

Question: can the claims that rounds 49 and 74 to 77 left open be checked against the source text, and has anything new appeared?

Method and limits. I read arXiv HTML pages as plain text and searched them for the relevant passages, so the statements below come from the page text and not from a summary. I read only those passages, not whole papers. I saved no PDF or data file and ran no analysis. The Peyton item is on alphaxiv, not arXiv.

## Result in one line

The 0.2 arcsec, 0.75 arcsec and EAGLE 700 Myr statements are in their sources, but the 0.75 arcsec figure describes the authors' own pair search and not the MER catalogue, and I saw nothing new that changes the note.

## The claims

**1. A possible binary at 0.2 arcsec (rounds 76 and 77 index): confirmed.**
URL: https://arxiv.org/html/2611.35138 (version 1, 25 Nov 2026).
Read: Sect. IX.3 and Table 6. E50205963 (J032049.431-532659.31) is described as very close, 0.2 arcsec, to another object, possibly of the same spectral type. The authors call it a possible binary and say that a PSF subtraction study is still under way. Table 6 gives the companion the separate label E50205971. The page text does not use the word MER, so it still says nothing about whether the MER catalogue has one row or two.

**2. Pairs closer than about 0.75 arcsec are lost (rounds 49 and 76): confirmed for the authors' search, not a statement about MER.**
URL: https://arxiv.org/html/2611.21896 (version 1, 16 Nov 2026).
Read: Appendix E, "Close pairs in the DR1 VIS images". The authors ran a local-maximum search on VIS images from the DR1 MER mosaics and say that it loses pairs closer than about 0.75 arcsec. For smaller separations they fitted one and two point-spread functions, and they say this second search has no completeness calibration. The passage gives no completeness for the MER source list. I should not use 0.75 arcsec as a MER deblending limit.

Two other statements that round 49 took from a search summary also need correcting.

- Injected point sources: recovery of at least 97% from 1 to 2.5 arcsec up to a VIS magnitude difference of 2.25, strongly dependent on that difference at 0.75 arcsec, and close to zero at 0.5 arcsec. This is confirmed, but it belongs to the companion search on Q1 mosaics with 38 targets, not to the DR1 search.
- Pair counts as an upper limit: the paper says this about point-like neighbours at 0.5 to 1 arcsec in the Legacy Surveys DR10 catalogue, because of deblending artefacts. It is not about Euclid VIS.

**3. EAGLE ring lifetime of about 700 Myr (rounds 76 and earlier): confirmed.**
URL: https://arxiv.org/html/1807.08251
Read: Sect. 5 with Table 2, and the conclusions. The median lifespan of the ring morphology for one companion dropping once through the disc is 700 Myr. Table 2 gives averages of 700 Myr for 37 single encounters, 1100 Myr for 9 multiple encounters and 2400 Myr for 9 barred galaxies. The caption of Fig. 17 calls it the lifetime of the ring of star formation. These are single-ring systems, so the number still does not measure how long two rings are seen together.

**4. Peyton Survey V (left unchecked in round 77): confirmed as round 74 described it, from the web page only.**
URL: https://www.alphaxiv.org/abs/2612.peyton-survey-5-euclid-ring-galaxies (not peer reviewed; the page showed version 3).
Read: the abstract and the overview text on the page, not the paper itself. It reports 853 further ring-like galaxies (667 clear and 186 doubtful), 1,428 together with paper II, and 13 that may be lenses. It gives a neighbour within 50 kpc for 24.9% (105 of 421) of rings with off-centre, on-ring or unclear cores, 15.3% of their controls and 20.2% (22 of 109) of disturbed non-ring galaxies. It says that an AI model did all of the looking and that no professional astronomer has checked the result. I found no mention of pairs with two rings or of the Infinity galaxy. The page also says that 44 of the objects had been listed or noted before.

## New papers

I saw no new paper on the Infinity galaxy, the Cosmic Owl or a Euclid search for collisional ring pairs.

- arXiv API searches for "Infinity galaxy" and "Cosmic Owl" returned only older entries: arXiv:2506.15618 (version 1), 2506.15619 (version 2), 2506.10058 (version 2, 19 Feb 2026) and one 2026 paper on intermediate-mass black holes (arXiv:2603.24550).
- An API search for Euclid with "ring" or "rings" in the abstract listed nothing newer than November 2026 among the entries I saw.
- A search for ring and head-on terms in astro-ph.GA since 25 Nov 2026 returned five entries. The only collisional ring candidate among them is arXiv:2612.30053, which is already in LITERATURE.md.

This does not cover ADS, journal pages or work outside arXiv, and a keyword search on abstracts can miss papers.

## Still unverified

- Whether MER keeps the 0.2 to 0.75 arcsec pairs above as one row or two.
- The original Gerber paper behind the "under 100 Myr" ring visibility, which I did not try to open.
- The rows of the Peyton partner file and the cross-match with my candidates (decision 16).

## Index lines

- LITERATURE_ROUND_79: 0.2 arcsec possible binary (2611.35138) and EAGLE 700 Myr confirmed; the 0.75 arcsec limit (2611.21896, App. E) is for the authors' own search, not MER; nothing new seen that changes the note.
