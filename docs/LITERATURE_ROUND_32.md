# Literature round 32 (2026-12-18): full-text check of 2601.03422 and 2611.31204

Question: does either paper report detection or deblending recovery against separation of two sources and flux ratio?

Method and limits. I fetched arxiv.org/html for both papers in two chunks each (characters 0 to 100000 and 100000 to the end; 193,995 and 171,164 characters in total). The reader returns a model-written answer to my question, not the raw text, so I saw summaries of the text and captions, not the figures themselves. Page content was cut off by the fetcher near the end of both texts (2601.03422 inside Section 5; 2611.31204 inside Section V.4 in the first chunk). I did not read either paper end to end myself. Anything about figure contents is unverified.

## arXiv:2601.03422 (BLISS, simulated LSST year-10 i-band coadds)

Partly yes, for one controlled pair only, and not as a table.

- Setup (Sec. 4.5, Table 1): two galaxies, galaxy 2 moved from 0 to 20 pixels in 0.1-pixel steps, 200 images of 103x103 pixels. Pixel scale 0.2 arcsec, so 0 to 4 arcsec. Fluxes 2e5 and 1e5 (SNR about 120 and 70), so one fixed flux ratio of about 2:1 (derived by the reader, not stated in the paper). No flux-ratio scan.
- Figure 8: detection probability against separation. Galaxy 1 stays above about 0.85. Galaxy 2 rises with separation overall but swings, and falls below 0.5 at some positions because of the 5-pixel tile boundaries. No numbers given; values only readable from the plot, which I did not see.
- Figure 7: images and residuals at 5, 10 and 15 pixels (1, 2, 3 arcsec). Text says flux residuals improve with separation; no quantitative metric.
- Figure 11 (Appendix D): centroid residuals and uncertainties against separation; decreasing, noisy, no numbers.
- Sections 4.6 (Figures 9, 10) use blendedness and SNR, not separation.

## arXiv:2611.31204 (joint Rubin and Euclid model, ECDFS and EDF-S)

No. Detection is reported against single-source VIS magnitude and detection threshold.

- Figure 6 and Table 2: 50 per cent point-source depth VIS 26.7 (all ten bands) against 26.4 (VIS only); compact galaxies 25.2 against 24.7.
- Figure 11a: completeness 94.5 per cent and purity 92.0 per cent on EDF-S.
- Injected sources are kept isolated (no neighbour within 3 arcsec, at least 1 arcsec from catalogued sources), so pairs are excluded by design. Blending is discussed only in words.
- Pixel scales: VIS 0.1 arcsec, Rubin ComCam 0.2 arcsec, fused grid 0.4 arcsec.

## What this means for us

- 2601.03422 is the only one with a separation curve, but it is LSST-like ground data at 0.2 arcsec per pixel, one flux ratio, and a plot rather than numbers. It cannot calibrate the MER step at 0.1 arcsec per pixel.
- Our 0.6 to 0.95 bracket stays an assumption. Round 31 missed nothing in these two papers.
