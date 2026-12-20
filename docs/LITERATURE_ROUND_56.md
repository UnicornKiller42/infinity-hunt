# Literature round 56 (2026-12-19): the effective sky area of Euclid Q1 and DR1, and how Euclid papers compute area

Question: my docs use 15 deg2 for Q1, and a union of my cone-search circles gives 26.1 deg2 (12.67 + 6.38 + 7.05, STATUS.md 2026-12-18). Which published numbers (per field, per tile, overlap, masked fraction) could settle which figure is right, and does the figure depend on my cuts?

Method and limits. Web searches, then the HTML versions of the papers through a fetch tool that summarises and truncates pages. "Opened" means I saw the relevant passage through that summary; "snippet" means a search summary only. I read no PDF in full (the Q1 PDFs were too large for the tool). I ran no code and edited no existing file. Anything I could not confirm at the source is marked UNVERIFIED.

## Result in one line

The two numbers answer different questions, so neither is "the Q1 area". The published Q1 footprint is 63.1 deg2 (22.9, 28.1 and 12.1 in EDF-N, EDF-S and EDF-F), the area left after masking in all four bands is about 57.8 deg2, and my circles cover only part of it. The 26.1 is the geometric union of my circles. The 15 is that union weighted by the share of pairs I judged, so it depends on my own cuts (the 0.3 to 2 arcsec window, the flux floor, the net score). For a source density the geometric area of the circles that were really searched, minus masks, is the defensible denominator; for a limit on a rate, the area has to be where a figure eight could have been found, which is what the weighting tries to do.

## References

1. Euclid Collaboration, Aussel et al., "Euclid Quick Data Release (Q1): data release overview", arXiv:2503.15302 (HTML opened, abstract and Sect. 6 only; the part with Sect. 2 and Appendix A I could not read).
   Abstract and Sect. 1: Q1 "comprises 63.1 deg2 of the Euclid Deep Fields". Table 1 as read through the summary: Q1 area against the DR3-depth area, EDF-N 22.9 against 20 deg2, EDF-S 28.1 against 23, EDF-F 12.1 against 10. These sum to 63.1. Sect. 6: MER tiles are 32 x 32 arcmin with a 2 arcmin overlap; masks are HEALPix maps at Nside = 16384 (about 12.9 arcsec); a HEALPix pixel is set in the footprint mask when its MER pixels are observed, and the coverage mask is "the fraction of valid MER tile pixels" per HEALPix pixel; bright-star regions are polygon masks per Euclid band. No fraction masked is printed in the part I read. The summary also flagged an inconsistency in the paper: Sect. 6.1 says "all bands", Table 3 says "any band" for the footprint.
   What it settles: the 63.1 and its split. What it does not: how the 63.1 was computed (union of tiles, overlaps removed or not) is UNVERIFIED; Appendix A (footprint region files) is unread.

2. Euclid Collaboration, Romelli et al., "Euclid Quick Data Release (Q1): From images to multiwavelength catalogues: the Euclid MERge Processing Function", arXiv:2503.15305 (HTML Sect. 1 and 2 opened; Sect. 3.1 not reached).
   Sect. 1: Q1 "covers 63.1 deg2". Tile definition: not in the part I read. A search summary (snippet only, UNVERIFIED against the paper) gave an extended tile of 32 arcmin, centres 30 arcmin apart, 2 arcmin overlap, and catalogues delivered for the non-overlapping core area only. That agrees with ref. 1 and with a 0.25 deg2 core (30 x 30 arcmin = 0.25 deg2, my arithmetic) against 0.284 deg2 for the extended tile (32 x 32 arcmin, my arithmetic).
   What it would settle: whether my pair list drops sources outside the core. If the catalogue is core-only, the overlap strip is not double counted in the density, and the area to divide by is the core union, not the extended one.

3. Euclid Collaboration, Bisigello et al., "Extending the quest for little red dots to z<4", arXiv:2503.15323, Sect. 4.3.1 and Table 5 (HTML opened).
   The only Q1 paper I found that prints a per-field area for a source density. Quote: "The area associated with each field has been derived considering the coverage map for the four Euclid filters", combined "to remove the area in which at least one filter has been masked", and then also removed "bright stars, both halo and ground bleeding trails" and "extended bright foreground sources". Table 5, "after masking": EDF-F 11.85, EDF-N 19.76, EDF-S 26.16 deg2, total 57.77 deg2 (my arithmetic). With IRAC coverage: 2.57, 13.46, 21.10. No mention of HEALPix, tile cores or overlap handling beyond the coverage-map combination, and no mask-by-mask breakdown.
   What it settles: the masked fraction is about 8% of the 63.1 (63.1 - 57.8 = 5.3 deg2, my arithmetic), and it depends on the cut: it is the strictest case (a hole in any of four bands removes the area), and requiring other data (IRAC) removes up to 78% in EDF-F. A catalogue that needs only VIS would keep more.
   Coincidence to avoid: the 26.16 in EDF-S is close to my 26.1 total, but they mean different things.

4. Euclid Collaboration, "Euclid Quick Data Release (Q1) dwarf galaxy census", arXiv:2503.15335 (search snippet only, UNVERIFIED).
   The snippet gave 351 Q1 tiles, 344 without the seven Lynds 1641 tiles, and of those 203 with good data and full coverage (57 poor quality, 91 partial coverage). If true, the tile count of 344 times 0.25 deg2 is 86 deg2, which is far above 63.1, so the tiles cannot all be full: partial tiles and the fact that EDF-S and EDF-N are covered by visits of different shape matter (my arithmetic, UNVERIFIED reading). I would open the paper before using any of these numbers.

5. Euclid Collaboration, "Euclid Quick Data Release (Q1): The average far-infrared properties of Euclid-selected star-forming galaxies", arXiv:2511.02989 (search snippet only, UNVERIFIED).
   Snippet: an EDF-F and SPIRE CDFS-SWIRE overlap of 10.8 deg2. A cross-survey overlap, not the Q1 footprint. Included only because it also shows a paper computing area as an intersection of footprints.

6. ESA, Euclid Q1 Explanatory Supplement, euclid.esac.esa.int/dr/q1/expsup/master.html (page opened, executive summary and contents only).
   Gives 63.1 deg2 and no per-field numbers in the part served. The MER and mask chapters are listed but their text was not in what I could read. UNVERIFIED for tile core, overlap deduplication and coverage mask details.

7. DR1: arXiv:2611.16510 (overview) and arXiv:2611.17832 (MER), already read in docs/DR1_DEEP_AREA.md; I did not reopen them this round.
   From that note: Table 3 gives EDFs 77.0 deg2 (IE), EDF-N 24.3, EDF-F 13.1, EDF-S 27.8, with the three rows and the total of 65.2 under footnote (a) "deep area with maximum overlap"; the wide survey is 1975 deg2 (NIR) or 2092.2 (IE). So DR1 itself prints two area definitions for the deep fields, and which one a density should use is exactly my question. MER Sect. 1 says "approximately 63 deg2" for the deep fields in Q1 terms. The DR1 Wide tile is also not stated by me beyond the nominal 0.28 deg2 in STATUS.md; the DR1 tile geometry in the MER paper is UNVERIFIED this round.

## What this means for my two numbers

- The 26.1 is a union of 18 arcmin circles on a nearly tangent grid. It is geometry only: it knows nothing about masks, tile cores, empty corners or whether pairs were judged. Inside the 63.1 it is 41% (my arithmetic). It could only be a density denominator if the circles sit on valid data, which is why I kept only circles with tile coverage.
- The 15 is not a footprint. It is the circles weighted by the share of pairs that were judged, so it falls if I tighten the pair window, the flux floor or the net-score gate, and rises if I loosen them. A limit per deg2 built on it is a limit on figure eights that pass those cuts. That is a legitimate way to state a limit, but then the cuts belong in the statement, and the completeness (recall 0.93 at 100 to 1000 per core, catalogue part 0.82 to 0.87) should not be multiplied in twice.
- Published papers do the opposite order: they fix the footprint first (coverage mask, all four bands, bright-star polygons), publish it as a per-field area (ref. 3: 57.77 deg2 for Q1), and put selection effects into a completeness or selection function, not into the area. If I follow that, the area for the Q1 part is the masked geometric area of the searched circles, and the weighting by judged pairs moves into the completeness.
- Published numbers that would settle it: the masked per-field area (ref. 3), the 63.1 and its split (ref. 1), the tile geometry and core rule (ref. 2, UNVERIFIED), and for DR1 the choice between 65.2 and 77.0 (ref. 7). A direct check I can run later: take the HEALPix coverage mask from the Q1 release (Nside 16384), count the pixels inside my circles with coverage above a threshold, and divide by the pixel area. That gives a masked geometric area for my circles. I have not run it.

## Not found

- A Euclid paper that states how it removes the 2 arcmin tile overlap when it quotes an area. Ref. 3 does not say, and ref. 1 and 2 give the geometry only.
- Any published mask fraction per mask type (bright stars, ghosts, bleeding) for Q1. Ref. 1 shows maps, not numbers, in the part I read.
- Appendix A of arXiv:2503.15302 (footprint region files) and Sect. 3.1 of arXiv:2503.15305 in the text, both UNVERIFIED.
- Any DR1 science paper that prints a density with an area definition.

## Index lines

## Round 56 (2026-12-19): the effective sky area of Euclid Q1 and DR1, and how Euclid papers compute area

Seven entries, HTML level, no PDF read in full. Opened: arXiv:2503.15302 (Table 1 split 22.9, 28.1, 12.1 = 63.1 deg2; MER tiles 32 x 32 arcmin with 2 arcmin overlap; HEALPix Nside 16384 footprint and coverage masks), arXiv:2503.15323 (Sect. 4.3.1, Table 5: area after masking in all four bands 11.85, 19.76, 26.16 = 57.77 deg2). Snippet only: arXiv:2503.15305 tile and core details, arXiv:2503.15335 tile counts (351, 344, 203), arXiv:2511.02989. Not opened: Appendix A of arXiv:2503.15302, Q1 explanatory supplement mask chapters. Finding: 26.1 is a geometric circle union and 15 is a judged-pair-weighted area that depends on my cuts; papers fix a masked footprint first and put selection into completeness.
