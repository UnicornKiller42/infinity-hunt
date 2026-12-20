# Literature round 73 (2026-12-20): uncertainty on a pair density measured in tiles

Question: how do I put an error bar on the pair density from 6011 unique pairs in about 105 deg2 over 430 tiles, when pairs share members and one field has about 1000 pairs per deg2 at 3 uJy against a mean near 57 per deg2? How do published clustering papers estimate such errors, how many jackknife regions do they use, and how should an outlier tile be handled?

Method and limits. Web searches by topic, then the arXiv abstract page for most items below. The fetch tool summarises pages, so "abstract page opened" means I saw the abstract through the summary; "snippet" means a search-result summary only. I read no full text and no figure. I ran one short script for the toy in the last section and edited no existing file. I grepped docs/LITERATURE.md and docs/LITERATURE_ROUND_60.md first: Landy and Szalay 1993 (ApJ 412, 64) and Szapudi and Szalay are already in round 60 and I do not repeat them. Anything I could not confirm at the source is marked UNVERIFIED.

## Result in one line

Published work does not treat Poisson counts on pairs as the error; the usual choice is a delete-one jackknife over sky patches, and the tests I could see (Norberg and others 2009, Friedrich and others 2016) say it is the best internal option but not exact. I found no source that says how many patches are enough, and none that says how to treat an outlier patch, so the outlier rule below is my own and has to be stated as such in the note.

## References

1. arXiv:0810.1885, Norberg, Baugh, Gaztanaga and Croton 2009, MNRAS 396, 19, "Statistical analysis of galaxy surveys I. Robust error estimation for two-point clustering statistics" (abstract page opened; NEW).
   They compare jackknife and bootstrap with errors from many N-body realisations, for 3D clustering at about 1 to 25 Mpc/h. None of the internal methods reproduces the external errors reliably. The standard bootstrap overestimates the variance of xi by about 40% but gets the main eigenvectors right. The jackknife is fine on large scales and overestimates the variance on small scales. Gaussian tests show that a nominal 2 sigma interval from an internal estimator can be anywhere from about 1 to 3 sigma. The abstract page gives no number of regions and says nothing on Poisson errors (UNVERIFIED in the full text).
   What it asks of me: quote the jackknife error as an estimate good to tens of percent, not as exact, and show that two different region choices agree.

2. arXiv:1508.00895, Friedrich, Seitz, Eifler and Gruen 2016, MNRAS 456, 2662, "Performance of internal covariance estimators for cosmic shear correlation functions" (abstract page opened; NEW).
   Log-normal simulations; the delete-one jackknife and sub-sample covariance give a workable balance between bias and variance. For a DES-like survey the parameter-space volume from internal covariances is at least about 85% of the true one. A search snippet says the paper compares a "pair jackknife" and a "galaxy jackknife" and prefers deleting sub-volumes of galaxies; the page did not define them (UNVERIFIED). Region counts were not on the page.
   What it asks of me: delete whole tiles with all their sources (the galaxy-jackknife idea), not single pairs, because pairs share members.

3. arXiv:2109.07071, Mohammad and Percival 2022, MNRAS, "Creating jackknife and bootstrap estimates of the covariance matrix for the two-point correlation function" (abstract page opened; NEW).
   Correction terms so that delete-one jackknife and bootstrap give unbiased covariance estimates for xi(r), tested on 1000 QUIJOTE boxes. After correction the amplitude and the principal components agree to about 10%. Cutting the volume into 64 or 125 pieces changes mainly the structure of the covariance, because there are few independent realisations. A snippet says the reason pair counts are harder is that cross-pairs between regions are weighted differently (UNVERIFIED).
   What it asks of me: the factor n/(n-1) in the jackknife variance is what undoes the deletion of 1/n of the data; for a single number (not a matrix) no further correction is needed in my reading.

4. arXiv:astro-ph/0608064, Hartlap, Simon and Schneider 2007, "Why your model parameter confidences might be too optimistic" (abstract page opened; NEW).
   The inverse of an estimated covariance matrix is biased when the number of realisations is not much larger than the number of bins; the matrix is singular if bins exceed realisations. The page did not give the factor. A KiDS snippet gives it as (N_JK - N_bins - 2)/(N_JK - 1) (UNVERIFIED at the source).
   What it asks of me: only matters if I fit several bins together. For one density with 430 tiles it is negligible; for a fit across 10 separation bins with 20 regions it would not be.

5. arXiv:2306.16332, Trusov and others (snippet only, UNVERIFIED), a "fitted jackknife" that uses jackknife regions on mocks to cut the number of mocks; the snippet says the Mohammad and Percival correction leaves a bias that grows with number density.
   What it asks of me: nothing now; it shows the field still disputes the jackknife on small scales.

6. arXiv:2404.03007, DESI 2024 semi-analytical two-point covariances (snippet only, UNVERIFIED). The snippet says the problem gets worse with more, smaller regions and that regions are not fully independent.
   What it asks of me: do not make tiles smaller than the largest separation of interest. My tiles are far larger than the 0.3 to 2 arcsec pair separations, so tile-to-tile correlation from pair separation is not an issue; large-scale structure across neighbouring tiles is, and I do not know how it compares (not measured).

7. Efron and Stein 1981, Annals of Statistics 9, 586, "The jackknife estimate of variance" (search result only, UNVERIFIED against the paper).
   Result as summarised: for a symmetric statistic of independent identically distributed data, the jackknife variance estimate is biased upward on average, not downward.
   What it asks of me: the jackknife will not make my error too small by construction; the risk is the reverse. That holds for independent tiles; correlated tiles are a separate matter.

8. Number of regions as used in practice (snippets only, UNVERIFIED): 20 equal-area HEALPix-based regions in arXiv:1105.2320; 64 k-means regions in arXiv:2106.14303; 100 k-means regions in the sum-stat code; 200 regions in Euclid clustering-redshift work (arXiv:2505.10416), where the Hartlap correction is then at the percent level; k-means region areas scatter by about 16% in arXiv:2506.09118, which motivated a different partition. Methods from arXiv:2001.06018: regions made of HEALPix pixels grouped by k-means, large compared with the largest scale of interest.
   What it asks of me: I have no source that derives a minimum. The practice runs from 20 to 200. My 430 tiles are already of near-equal area, so I can use tiles directly and also a coarser grouping into 43 and 86 blocks as a check.

Also seen, not counted: the lecture notes arXiv:0810.2631 that I guessed for Norberg were a different paper (fluid/gravity), so that id is wrong and not used. Ling, Frenk and Barrow 1986 and Bernstein 1994 (bootstrap and variance of pair counts) were not opened; I cannot cite what they say.

## Why plain Poisson on pairs is too small

This is my reasoning, not a quoted result. If n sources sit in a tile, the number of unique pairs is not a sum of independent events: a source with two neighbours is in two pairs, and clusters of three give three pairs from three sources. The pair count is then over-dispersed relative to Poisson, with variance above the mean, and the excess is largest where there are many triples. In my 6011 pairs a Poisson error of sqrt(6011) = 78, or 1.3%, is therefore a floor. Landy and Szalay (round 60) say their estimator has variance close to Poisson, but that statement concerns the random-pair term and I have not checked what it says about clustered data (UNVERIFIED). Tile-level scatter measures the over-dispersion directly.

## Formula: delete-one jackknife over n tiles

Let the density be d = N_pairs / A for the whole sample. Delete tile i and recompute d_(i) = (N_pairs - c_i) / (A - a_i), where c_i and a_i are the pairs and area of tile i. Then

    d_bar = (1/n) * sum_i d_(i)
    Var_JK(d) = ((n - 1) / n) * sum_i (d_(i) - d_bar)^2
    sigma_JK = sqrt(Var_JK)

The factor (n - 1)/n is the one in the covariance formula that the snippets for arXiv:2012.12224 and arXiv:1601.00357 give (UNVERIFIED at the source); for a mean it reproduces the usual standard error of the mean. For a covariance between bins j and k use the same factor with (d_(i),j - d_bar,j)(d_(i),k - d_bar,k).

## Toy, with invented numbers only

This is a toy, not data. I made 430 tile counts from a Poisson distribution with mean 13.98 pairs per tile (6011 / 430), tile area 105 / 430 = 0.244 deg2, so the mean density is 57.2 per deg2. No clustering, no shared members, no real tile. Random seed 73.

- One draw gave 6027 pairs, 57.4 per deg2. Naive Poisson error: 0.74 per deg2. Delete-one jackknife: 0.71. Bootstrap over tiles (2000 draws): 0.71. The three agree within 5%, as they should when the scatter is Poisson only.
- Same data cut into 20 random blocks of about 21 tiles each: jackknife 0.74. Fewer blocks change the answer by a few percent here, because the truth is Poisson; with real over-dispersion it would show up in this comparison.
- Now I replaced one toy tile by a field at 1000 per deg2 (244 pairs in that tile, similar to my outlier). Delete-one jackknife: mean 59.6, error 2.30. The error is 3.2 times larger than before, from one tile of 430. The median of tile densities is 57.3 and a 10% trimmed mean is 57.2, both unmoved.

What the toy shows: one tile can raise the error bar by a factor of three and the mean by 4%, so the outlier rule decides the result. It does not show how large the real over-dispersion is; that needs the real tile counts.

## Outlier tiles: what I can and cannot cite

I found no paper in this search that handles one extreme patch in a clustering jackknife. The options and what I would do, as my own practice:

- Report both numbers: all tiles, and without the outlier tile, with the rule written before looking at the answer (for example "a tile is masked if its count exceeds the Poisson 99.9% limit of the other tiles' mean", or "if its 3 uJy depth is outside the survey depth range"). The depth is a better reason than the count, because a different depth is a known systematic, whereas masking by count alone throws away real clustering.
- Median of tile densities and a trimmed mean as robust centre values; the jackknife on the median is not guaranteed to work (the delete-one jackknife is known to fail for the median, a standard statistics result that I did not source here, UNVERIFIED).
- Keep the outlier field out of the area normalisation too: remove its area as well as its pairs.
- Say how many tiles are masked and show a plot of tile densities against depth.

## Not found

- A source that gives the minimum number of jackknife regions for a pair-density or pair-fraction measurement.
- A source on outlier tiles in a jackknife.
- A source for the over-dispersion of unique pair counts compared with Poisson (the reasoning above is mine).

## Index lines

- LITERATURE_ROUND_73: delete-one jackknife over tiles is the usual error for pair statistics; Norberg and others 2009 (arXiv:0810.1885) find internal estimators off by tens of percent (bootstrap about 40% high, jackknife high at small scales), Friedrich and others 2016 (arXiv:1508.00895) find jackknife by deleting sub-volumes best, at least 85% of true parameter volume; Mohammad and Percival (arXiv:2109.07071) give the n/(n-1) correction idea; Hartlap and others (arXiv:astro-ph/0608064) matter only for multi-bin fits. Practice runs from 20 to 200 regions (snippets). Toy with 430 Poisson tiles: Poisson 0.74, jackknife 0.71, bootstrap 0.71 per deg2; one 1000 per deg2 tile raises the jackknife error to 2.30. No source on outlier tiles, so I state my own masking rule in advance and quote results with and without that tile.
