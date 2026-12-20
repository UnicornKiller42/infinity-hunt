# Literature round 69 (2026-12-20): Gaia close-pair completeness against separation and magnitude, and where the Shen FCOMP table lives

Question: what is Gaia's completeness for resolved pairs of similar brightness at 0.5, 1.0, 1.5 and 2.0 arcsec, how does it depend on magnitude, and where is the machine-readable Shen et al. table (FCOMP)? These are the open items in docs/GAIA_PAIR_TEST_PLAN.md (section "Gaia's own incompleteness", points 1 and 4).

Method and limits. I opened the arXiv abstract pages of three papers and downloaded the PDFs of Fabricius et al. (2021) and Shen et al. (2023), ran pdftotext on both, and looked at the figures as images. The numbers below for 0.5 to 2.0 arcsec are read off curves by eye. They are good to roughly 0.05 to 0.1, and no paper prints them in a table or in text. I ran no query, edited no existing file and did not download the FITS table itself. Anything I did not open is marked UNVERIFIED.

## Result in one line

For two sources of similar brightness (magnitude difference below 0.5) and a primary at G 17 to 20, Gaia EDR3 resolves roughly 0.5 to 0.7 of pairs at 0.6 arcsec, about 0.85 to 0.9 at 1.0 arcsec, about 0.95 at 1.5 arcsec and close to 1 at 2.0 arcsec. For a primary at G 20 to 21 it is clearly worse: roughly 0.6 at 1.0, 0.85 at 1.5 and 0.95 at 2.0 arcsec. The Shen table is an electronic FITS file attached to the ApJ article. I found no CDS or VizieR id for it.

## References

1. Fabricius, Luri, Arenou and others 2021, "Gaia Early Data Release 3: Catalogue validation", A&A 649, A5, arXiv:2012.06242 (abstract page and full PDF opened).
   Section 2.3 and Fig. 7: a pair-separation histogram in a crowded field (radius 0.5 deg at l,b = 330,-4) is compared with the expected random relation. The normalised completeness is near 1 from about 1.5 arcsec outward, falls to about 0.8 near 0.7 arcsec, and drops steeply below that (read from the figure). Text: below 0.4 arcsec as many as 74% of the pairs are 2-parameter solutions, between 0.4 and 0.5 arcsec 40%. Fig. 8, visual double stars from the Washington Double Star catalogue: the text says incompleteness is "severe below 0.7 arcsec" and much better than in DR2. Read from the EDR3 curve: about 0.4 at 0.5 arcsec, about 0.85 to 0.9 at 1.0, about 0.95 at 1.5 and about 0.97 at 2.0 arcsec. WDS stars are much brighter than the Euclid-relevant G 17 to 21, so this is the optimistic curve. The paper does not give a magnitude dependence for pairs.
   What it gives me: the shape of the curve and the 2-parameter fractions already in the plan. It does not give numbers by magnitude.

2. Shen, Hwang, Zakamska and others 2023, "Statistics of Galactic-Scale Quasar Pairs at Cosmic Noon", ApJ 943, 38, DOI 10.3847/1538-4357/aca662, arXiv:2208.04979 (abstract page and full PDF opened).
   Section 2.2 and Fig. 5. They build the pair completeness from 16.7 million random pairs (parallax below 0.5 mas) in the crowded field 30 < l < 55, 5 < b < 7, as observed over expected pair counts, on a grid of primary magnitude (15 to 21 in 1 mag steps), magnitude difference (0 to 3 in 0.5 mag steps) and separation (0.1 to 4 arcsec in 0.2 arcsec steps). The magnitude difference is defined as G_secondary minus G_primary, so it is zero or positive. They quote the WDS-based completeness as about 50% at 0.5 arcsec and 20% at 0.3 arcsec. Read from Fig. 5 for the smallest contrast bin (0 to 0.5 mag):
   - G 17 to 18: about 0.1 at 0.5, 0.9 at 1.0, 0.97 at 1.5, 1.0 at 2.0 arcsec.
   - G 19 to 20: about 0.6 at 0.5, 0.85 at 1.0, 0.95 at 1.5, 1.0 at 2.0 arcsec.
   - G 20 to 21: about 0.05 at 0.5, 0.6 at 1.0, 0.85 at 1.5, 0.95 at 2.0 arcsec.
   Large contrast is much worse at the faint end: at G 20 to 21 and contrast 1 to 1.5 mag the curve is near 0.15 at 1.0, 0.3 at 1.5 and about 0.7 at 2.0 arcsec, and the curve only reaches 1 near 2.2 arcsec. At G 15 to 17 all contrasts reach about 0.8 by 1.0 arcsec. The very low value at 0.5 arcsec for the G 17 to 18 bin is as I read the plot; I did not check it, and the bins below 0.7 arcsec are noisy because fewer than 3 observed pairs give NAN.
   Table location: "an electronic FITS table", described in the paper's Table 2: GPRI (FLOAT[2], mag), DG (FLOAT[7], mag), DTHETA (FLOAT[20], arcsec) and FCOMP (FLOAT[19,6], the completeness). The 0.2 arcsec bins and 0.5 mag steps are in the notes; FCOMP is NAN where the observed count is below 3. The paper says the file is "available in the online version" and I found no CDS, VizieR or Zenodo id in the text (the one Zenodo DOI in the PDF, 10.5281/zenodo.1451799, is a software reference, not the table). I did not open the journal page, so the file name and URL are UNVERIFIED; the table sits with the article at iopscience.iop.org via the DOI above.
   What it gives me: the first numeric basis for the 1.0 to 2.0 arcsec headline. The sign convention (secondary minus primary, so positive) should be checked against Jiang et al. before the two are mixed.

3. Ziegler, Law, Baranec and others 2018, "Measuring the Recoverability of Close Binaries in Gaia DR2 with the Robo-AO Kepler Survey", arXiv:1806.10142 (abstract page opened; full text not read).
   The id in my task note (1710.xxxx) was wrong; this is the right paper. Abstract: Gaia DR2 recovers binaries down to about 1 arcsec at contrasts as large as 6 mag, and does not resolve systems closer than about 1 arcsec regardless of brightness; recovery is not strongly dependent on orientation. This is DR2, and EDR3 resolves closer pairs (item 1), so it is a conservative bound. The abstract gives no completeness curve.

4. Torra and others 2021 on Gaia EDR3 crowding and scanning (UNVERIFIED, not opened). I did not find a primary source for this in two searches and I cannot give an id. Fabricius Sect. 2.4 and Fig. 9 cover crowding for globular clusters only: completeness is 60% at G 19 and about 10^5 stars per square degree, and low in the densest cores. At high Galactic latitude, where I plan the test, crowding should be irrelevant (my reading, not stated in a source).

5. Lindegren and others 2021, Gaia EDR3 astrometric solution, theoretical minimum separation of 0.18 arcsec; "small fraction resolved below 0.6 arcsec, mostly 2-parameter" (search-result summary only, UNVERIFIED, no arXiv id taken). Also from a summary only: about 50% of similar-brightness pairs resolved at 0.6 arcsec in DR3 (UNVERIFIED, no source named). My own reading of items 1 and 2 puts it between 0.4 and 0.7.

6. Jiang and others 2025, arXiv:2504.06415 (already in docs/LITERATURE_ROUND_47.md, only found in a search listing this round, not opened). The plan says they reuse the Shen functions for DR3. I did not check this.

## Numbers for the plan (equal brightness, separation in arcsec)

Read off curves, approximate, EDR3:

| separation | WDS, bright stars (item 1) | G 17 to 20, contrast below 0.5 (item 2) | G 20 to 21, contrast below 0.5 (item 2) |
|---|---|---|---|
| 0.5 | about 0.4 | 0.1 to 0.6 (noisy) | about 0.05 |
| 1.0 | about 0.85 to 0.9 | about 0.85 to 0.9 | about 0.6 |
| 1.5 | about 0.95 | about 0.95 to 0.97 | about 0.85 |
| 2.0 | about 0.97 | about 1.0 | about 0.95 |

What this means for the plan: with G 17 to 21 the 1.0 to 2.0 arcsec bins are not free of Gaia bias for faint pairs, since the G 20 to 21 bin is 0.6 complete at 1.0 arcsec. Using the headline from 1.0 to 2.0 arcsec is fine for G below 20, and I should either cut at G 20 or apply the FCOMP weights for the faint bin. With contrast above 1 mag the loss in the faintest bin runs out to 2 arcsec.

## Not found

- A printed table of completeness at 0.5, 1.0, 1.5 and 2.0 arcsec in either paper; only curves.
- A CDS or VizieR id for the Shen FCOMP table.
- The Torra et al. paper on crowding; Ziegler et al. with the id given in the task note (it was 1806.10142).
- A DR3-specific completeness measurement different from the EDR3 one (catalogue astrometry is the same, so I would expect the EDR3 numbers to apply, my assumption).

## Index lines

## Round 69 (2026-12-20): Gaia close-pair completeness and the Shen FCOMP table

Three sources opened (arXiv:2012.06242 and arXiv:2208.04979 as full PDFs with figures, arXiv:1806.10142 abstract only); Torra et al. on crowding, Lindegren et al. and arXiv:2504.06415 not opened (UNVERIFIED). No paper prints a completeness table; numbers read off curves: for similar-brightness pairs at G 17 to 20 about 0.85 to 0.9 at 1.0 arcsec, 0.95 at 1.5 and 1.0 at 2.0; at G 20 to 21 about 0.6, 0.85 and 0.95; about 0.4 to 0.5 at 0.5 arcsec in WDS (Shen quotes 50% at 0.5 and 20% at 0.3 arcsec). Shen et al. (ApJ 943, 38) FCOMP is an electronic FITS table with the article (columns GPRI, DG, DTHETA, FCOMP; 0.2 arcsec and 0.5 mag bins; magnitude difference = secondary minus primary); no CDS, VizieR or Zenodo id found, URL UNVERIFIED. The Ziegler id in my note (1710.xxxx) was wrong, the paper is arXiv:1806.10142 (DR2, about 1 arcsec). Details in docs/LITERATURE_ROUND_69.md.
