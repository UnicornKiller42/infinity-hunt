# Literature round 60 (2026-12-19): clustering excess over random at 0.3 to 2 arcsec, and how others subtract chance pairs

Question: my DR1 pilot has 57 unique close pairs per deg2 (0.3 to 2 arcsec, flux >= 3 uJy, flux ratio <= 3). The random expectation is about 47 per deg2 at a source density of 1e4 per deg2 (n^2 * A / 2 with A = pi (2^2 - 0.3^2) arcsec2), see docs/LITERATURE_ROUND_59.md. What do published small-scale w(theta) results say about the excess over random for z of about 0.5 to 1.5 galaxies, how does the excess change the expected count (expected = random * (1 + w)), how do others subtract chance pairs, and how do I test the 57 against this?

Method and limits. Web searches, then the arXiv abstract page for most items below. The fetch tool summarises pages, so "abstract page opened" means I saw the abstract through the summary; "snippet" means a search-result summary only. I read no full text and no figure. I ran one short script for the arithmetic and edited no existing file. I grepped every arXiv id against docs/*.md. Anything I could not confirm at the source is marked UNVERIFIED. The numbers in the section on the excess factor are my extrapolation, not published values at these separations.

## Result in one line

I found no published w(theta) for galaxies at 0.3 to 2 arcsec at I_E about 22.7; the smallest angular scale I could read about is 1 arcmin (COSMOS, I_AB about 24, w = 0.014). Extrapolating that with a power law of slope 0.8 to 1.2 gives a mean w of about 0.3 to 1.7 over my annulus, and I expect the true value for a sample at 22.7 to sit lower in amplitude but not lower in steepness, so I plan for 1 + w of about 1.2 to 2 (a guess, not a result). At n = 1e4 that makes the expected unique pairs 56 to 94 per deg2 before the flux-ratio and blending effects, so 57 would be at or below the low end of an excess, not a clear excess. The comparison is only worth anything once I measure w(theta) in my own tiles.

## References

1. arXiv:0704.2545, McCracken and others 2007, "The angular correlations of galaxies in the COSMOS field" (abstract page opened; already in docs/PAIR_DENSITY_CHECK.md).
   w(theta) as a function of magnitude limit from HST ACS, Subaru and CFHT catalogues. Bright samples (I_AB < 22) match earlier work; fainter samples cluster more strongly than some earlier studies, with "w(theta = 1 arcmin) about 0.014 at a median I_AB of 24", about double semi-analytic predictions. The abstract page gives no smallest scale, no slope and no break (UNVERIFIED in the full text).
   What it gives me: the only amplitude anchor I opened, at 60 arcsec and a fainter magnitude than mine. Everything below 60 arcsec is my extrapolation.

2. arXiv:astro-ph/0504535, Hennawi and others 2006, "Binary Quasars in the Sloan Digital Sky Survey: Evidence for Excess Clustering on Small Scales" (abstract page opened; NEW).
   218 quasar pairs below 1 Mpc/h, 26 binaries below 50 kpc/h (angular separations under 10 arcsec). The correlation function is measured from 10 to 400 kpc/h; below 40 kpc/h it is about an order of magnitude above the large-scale power law, rising to about 30 near 10 kpc/h, attributed to interactions that trigger activity.
   What it gives me: a published case where the excess over a power-law extrapolation at 10 to 50 kpc/h is large. These are quasars, not general galaxies, so I would not carry the factor over. 2 arcsec at z = 1 is about 16 kpc, so my annulus (0.3 to 2 arcsec, about 2.5 to 16 kpc) sits in the same physical range.

3. arXiv:2507.02515, Ye and others 2025, "Angular correlation functions of bright Lyman-break galaxies at 3 < z < 5" (abstract page opened; NEW).
   About 60,000 galaxies in COSMOS, fitted with one-halo plus two-halo terms. The abstract reports an excess in the correlation function at scales below 20 kpc, which the authors attribute to clumps within a galaxy or to interactions. The page does not give the estimator, the random catalogue or the size of the excess (UNVERIFIED).
   What it gives me: a recent case where the sub-20 kpc excess shows up in w(theta) itself, and a warning that part of a close-pair excess can be one galaxy split into clumps by the detection step. For me that is a deblending effect, not clustering.

4. arXiv:astro-ph/0512166, Masjedi and others 2006, "Very Small-Scale Clustering and Merger Rate of Luminous Red Galaxies" (abstract page opened; already in docs/LITERATURE_ROUND_31.md).
   Projected correlation function of 24,520 SDSS luminous red galaxies at 0.16 < z < 0.36, from 0.01 to 8 Mpc/h, with the real-space function close to r^-2 over more than four orders of magnitude, "too steep at small scales for current halo models". Fiber collisions limit standard measurements below about 0.3 Mpc, so they cross-correlate the spectroscopic and imaging samples.
   What it gives me: support for a steep (slope about 2 in 3D, about 1 in w(theta)) rise at small scales, so my slope range of 0.8 to 1.2 is reasonable. LRGs are not my sample. The abstract does not state the random-pair estimator (UNVERIFIED).

5. arXiv:0705.2266, Kartaltepe and others 2007, "Evolution of the Frequency of Luminous Close Galaxy Pairs at z < 1.2 in the COSMOS Field" (abstract page opened; NEW).
   106,188 galaxies brighter than M_V = -19.8 with photometric redshifts and 1,749 pairs at projected separations of 5 to 20 kpc; pair fraction grows as (1+z)^3.1. The abstract says the pairs are corrected statistically for chance line-of-sight superposition and does not describe the method. A later paper summarised in a search result quotes a correction of about 15% for the photometric-redshift version (snippet, UNVERIFIED).
   What it gives me: the standard case of a published pair count with a chance-pair correction in the same separation range as mine. They use redshift information; I have none at the pair level, so I cannot use their route.

6. arXiv:1409.1142, Lopez-Sanjuan and others 2015, "The ALHAMBRA survey: Accurate merger fractions by PDF analysis of photometric close pairs" (abstract page opened; NEW).
   Merger fractions from the overlap of photometric-redshift PDFs of close sources, so that each system carries a probability of being a real pair. The abstract says nothing on chance pairs beyond that.
   What it gives me: confirmation that surveys without spectroscopy handle chance pairs by weighting, not by counting. I have no redshift PDFs per source in the pilot, so this is a pointer, not a method I can run.

7. arXiv:0910.2704, Quadri and Williams 2010, "Quantifying Photometric Redshift Errors in the Absence of Spectroscopic Redshifts" (abstract page opened; NEW).
   Uses close pairs on the sky to measure photometric-redshift scatter. The abstract page says chance projections are corrected statistically and does not give the method. A search summary said the chance pairs are removed by randomising the object positions and subtracting the resulting distribution, using one large random catalogue and storing the pair separations (snippet, UNVERIFIED against the paper).
   What it gives me: a published example of the random-catalogue subtraction I would use, with the detail that one big random catalogue is cheaper than many small ones.

8. Landy and Szalay 1993, ApJ 412, 64, "Bias and variance of angular correlation functions" (no arXiv id found; search-result summary only, UNVERIFIED against the paper).
   Recommends the estimator (DD - 2DR + RR) / RR, whose variance is close to Poisson, over DD/RR and DD/DR. Szapudi and Szalay 1994, ApJ 424, 569, extend this to covariances between bins (snippet).
   What it gives me: the estimator for w(theta) in my own tiles. The method itself is standard; I only have the summary of what the paper recommends.

Also seen, not counted above (snippets only, UNVERIFIED): arXiv:1612.07364 (CANDELS-COSMOS catalogue paper that reuses the random-subtraction pair method of reference 7) and arXiv:1308.5353 (CANDELS photo-z comparison that uses the excess-over-random approach); arXiv:2503.15313 (a hit for Euclid Q1 clustering, not opened, nothing read from it); arXiv:astro-ph/9704241 (Szapudi and Szalay estimator paper, hit only).

## Excess factor: my extrapolation

Take McCracken's w = 0.014 at 60 arcsec and assume w = C theta^-gamma down to the annulus. Average w over the annulus with the area weight theta d theta, from 0.3 to 2 arcsec:

| gamma | w at 1 arcsec | mean w over 0.3 to 2 arcsec | 1 + w |
|---|---|---|---|
| 0.8 | 0.37 | 0.33 | 1.33 |
| 1.0 | 0.84 | 0.73 | 1.73 |
| 1.2 | 1.9 | 1.7 | 2.7 |

Adjustments I would make, all my reasoning and not sourced:

- The anchor is at median I_AB about 24, and the paper reports that fainter samples cluster more strongly than some earlier studies. I do not know how w(1 arcmin) changes between 24 and 22.7 (UNVERIFIED), so I treat the anchor as good to a factor of about 2 either way.
- The sample is cut at 3 uJy in PSF flux, so it is a mix of compact galaxies and a few stars. Stars have a flat w at these scales, so they lower the mean excess.
- The detection step: at 0.3 arcsec the VIS PSF (FWHM about 0.16 arcsec in the VIS paper, from memory, UNVERIFIED) is still resolved, but MER deblending may merge pairs closer than about 0.4 to 0.5 arcsec (not verified) and may split one galaxy into clumps (Ye and others point to clumps). These push the observed count in opposite directions and both are largest in the inner bins.
- The flux-ratio cut at 3 matters. With clustering the two fluxes are not independent draws from the counts (physical neighbours are closer in flux), so the 0.56 factor from the notes is probably too small for real pairs.

From this I read a plausible 1 + w of 1.2 to 2 for the whole annulus. Expected unique pairs at n = 1e4 per deg2: 47 x (1.2 to 2) = 56 to 94 per deg2, or with the 0.56 factor 32 to 53. At n = 2.75e4 the random count is 358 and the expected count is 430 to 720, so 57 would be a deficit of a factor 8 to 12, which no clustering argument fixes. So the excess factor is not the main uncertainty; the density n is, as in round 59. Whatever n turns out to be, the test below decides.

## How others subtract chance pairs

- Random catalogue: draw random positions over the same footprint and mask, count pairs in the same bins, subtract (Quadri and Williams, via a snippet) or form Landy-Szalay (Landy and Szalay). It needs a random catalogue at least 10 to 20 times larger than the data to keep the random count noise small (my practice, not a source).
- Shuffled positions: keep the catalogue, move each source to a random position inside the mask, or swap positions between sources. This keeps the magnitude distribution and any flux-dependent mask, which matters for me because my cut is on flux. I did not find a paper that names the method for galaxies.
- Background annulus: count neighbours in an annulus at larger radius (for example 5 to 20 arcsec), scale by area, and subtract from the inner count. It needs no mask model but includes the clustering signal in the background, so it underestimates the excess. It is the simplest check and fits a quick test.
- Statistical weighting with redshifts: Kartaltepe and others, Lopez-Sanjuan and others. Not available to me.

## How to test the 57 against the excess

1. Measure n in the same tiles with the same cut, and use that n, not 1e4 or 2.75e4, for the random count.
2. Measure DD in log bins from 0.3 to 60 arcsec on the pilot tiles. Build RR from a random catalogue with the tile mask (and the bright-star mask) and use Landy-Szalay. Fit a power law between 3 and 30 arcsec, where deblending does not act, and extrapolate to 0.3 to 2 arcsec. That extrapolation is the clustering expectation for the same catalogue.
3. Compare the observed pair count in 0.3 to 2 arcsec to RR x (1 + w_extrapolated). Quote the ratio observed over extrapolated per bin. A ratio below 1 in the inner bins is the deblending and completeness loss; a ratio above 1 is an excess beyond the power law (Hennawi and others, Ye and others).
4. Repeat with shuffled positions as a second random set, and with the 5 to 20 arcsec annulus as a third, and report all three.
5. Apply the flux-ratio cut in the random pairs too, with real fluxes, so the 0.56 factor is measured and not assumed.
6. Uncertainty: Poisson on 57 per deg2 times the area in deg2, which I need from the pilot (not in the notes); the Landy-Szalay variance is close to Poisson. Jackknife by tile would be the better error.

## Not found

- Any w(theta) measurement of galaxies at I_AB about 22 to 23 below about 10 arcsec in the pages I could read.
- Euclid Q1 or DR1 clustering papers with small-scale w(theta) (one search hit, not opened).
- The text of any estimator section; all method statements come from abstracts and snippets.
- The VIS PSF size and the MER deblending separation limit, which I would need to say where the inner bin stops being reliable.

## Index lines

## Round 60 (2026-12-19): clustering excess over random at 0.3 to 2 arcsec, and how others subtract chance pairs

Eight entries, all at abstract or snippet level, no full text read. New ids opened at the abstract: arXiv:astro-ph/0504535 (quasar excess about 10 below 40 kpc/h, about 30 near 10 kpc/h), arXiv:2507.02515 (excess below 20 kpc in COSMOS LBG w(theta)), arXiv:0705.2266 (pair fraction 5 to 20 kpc, statistical chance correction), arXiv:1409.1142, arXiv:0910.2704; already in docs: arXiv:0704.2545 (w(1 arcmin) = 0.014 at I_AB about 24), arXiv:astro-ph/0512166. Landy and Szalay 1993 (ApJ 412, 64) from a summary only, no arXiv id. No published w(theta) at 0.3 to 2 arcsec for I_E about 22.7 found. My power-law extrapolation of the COSMOS anchor gives mean w 0.33 (slope 0.8), 0.73 (1.0), 1.7 (1.2) over the annulus; I plan for 1 + w of 1.2 to 2, so 56 to 94 expected unique pairs at n = 1e4 against 57 found, and 430 to 720 at n = 2.75e4. Chance-pair methods: random catalogue with Landy-Szalay, shuffled positions, background annulus, redshift-weighted pairs. Test: measure n and w(theta) in my own tiles, fit 3 to 30 arcsec, extrapolate, compare per bin. Details in docs/LITERATURE_ROUND_60.md.

**Note (20 Dec).** The expectations of 56 to 94 per deg2 at n = 1e4 leave out the flux-ratio factor of 0.56; with it they are 32 to 53, as written a few lines above. The 57 found is then at or above the upper end, not at the low end.
