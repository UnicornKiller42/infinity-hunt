# Literature round 49 (2026-12-19): source-extraction and deblending codes as an independent check of MER close-pair completeness

Question: which public detection or deblending codes (SExtractor++/SE++ model fitting, ProFound, scarlet and scarlet2, ML deblenders, Tractor) could serve as a second opinion on MER completeness for close pairs at 1 to 3 VIS pixels (about 0.1 to 0.3 arcsec, my arithmetic from the 0.1 arcsec pixel), what separation limits or recovery tests are published for them, what a laptop trial costs, and what a minimal injection test would need. Does any of it change the SE++ block in docs/DECISIONS_NEEDED.md (section 8)?

Method and limits. Web searches by topic, then the arXiv abstract page or the GitHub README where the fetch worked. The fetch tool summarises pages, so "opened" means I saw a summary of the page text, not that I read it myself. No full texts. Nothing was installed or run. I grepped every id against docs/*.md. I did not edit any existing file.

## Result in one line

I found no published recovery fraction against separation at 1 to 3 pixels for any of these codes on Euclid-like VIS data. The only quantitative hint is a 2026 Euclid DR1 paper that seems to say a local-maximum search loses pairs closer than about 0.75 arcsec (snippet, UNVERIFIED). My plans do not change: SE++ stays a stand-in for MER detection, and no other code is a better stand-in for MER's own deblender, ASTErIsM. The one addition worth considering is a second, model-based check with scarlet2 or a hand-written two-PSF fit, which answers a different question (can a pair be told apart at all) and not what MER does.

## Papers and pages

1. arXiv:2212.02428, Kümmel and others 2022, "Using the SourceXtractor++ package for data reduction" (abstract page opened).
   SE++ is the C++ rewrite of SExtractor, built for Euclid, modular, able to fit several overlapping sources over images with different pixel grids; the paper demonstrates v0.19. The page does not state the software licence, the install steps or any separation limit. From my earlier vetting (docs/SEXTRACTORPP_VET.md, read on 17 Dec): LGPL-3.0, conda package `conda install -c conda-forge -c astrorama sourcextractor`, open macOS segfault issue 623, latest release 1.2.0 of 15 Dec. A search summary adds that Euclid joint-fits groups of neighbours with SE++ and uses a robust loss to lower the pull of neighbours (snippet, UNVERIFIED). Changes my plans: no. Already in docs.

2. arXiv:2209.12906, Euclid Collaboration 2023, "Euclid preparation XXV: the Euclid Morphology Challenge" (abstract page opened).
   Five packages (DeepLeGATo, Galapagos-2, Morfometryka, ProFit, SourceXtractor++) on five simulated VIS fields of 0.48 deg2, one also with NISP and LSST bands. The abstract says all "typically" gave good results and gives no ranking, no number and nothing on blends or separation. SE++ was chosen for model fitting after this (search summary). Changes my plans: no. It is the best public test of SE++ photometry on Euclid-like simulations, but not of pair completeness. Already in docs (LITERATURE.md).

3. arXiv:1802.10157, Melchior and others 2018, "scarlet: Source separation in multi-band images by Constrained Matrix Factorization" (search results only).
   Non-negative, symmetric, monotonic models per source, fitted jointly over bands; used in HSC and Rubin pipelines. It beats the HSC-SDSS deblender on simulated crowded scenes (flux errors, per the search summary). I saw no breakdown by separation. It needs a detection step with peak positions first, and works best with several bands; VIS alone is single band, so I would be using it in its weakest mode (my reading). Licence not checked for this older version. Changes my plans: no. NEW to our notes (snippet only).

4. scarlet2, Melchior and others 2026, JOSS 11(120), 9646 (search summary only), repository https://github.com/pmelchior/scarlet2 (README opened), and arXiv:2409.15427 (abstract opened), the time-domain extension.
   scarlet2 is a JAX rewrite that can run on CPU, GPU or TPU, with optimisation and sampling. Licence MIT. Install: install `jax` first, then `pip install scarlet2`, optionally `optax`, `numpyro`, `h5py`. The README names no Python version and says nothing about Apple silicon (UNVERIFIED that JAX CPU on this Mac is trouble-free; jax has had arm64 wheels for some time, but I did not check). The README states no minimum separation. The time-domain paper tests host and transient offsets on LSST-like simulations, ZTF and HSC, and reports "accurate" offsets without a minimum separation in the abstract. Changes my plans: only as a candidate for a second check, see the last section. NEW to our notes: 2409.15427 (opened), the JOSS paper (summary only).

5. arXiv:1802.00937, Robotham and others 2018, "ProFound: Source Extraction and Application to Modern Survey Data" (search results only), repository https://github.com/asgr/ProFound (README opened).
   Segmentation by watershed across saddle points in flux, then iterative dilation of the segments (search summaries of the paper and of a DEVILS paper). Licence LGPL-3+. Install: from R with `remotes::install_github("asgr/ProFound")`; macOS users sometimes need `devtools` instead; dependencies magicaxis, FITSio, data.table; no minimum R version stated. I saw no separation limit. Because it is a saddle-point method, two sources with no saddle between them (as at 1 to 2 pixels with a VIS PSF of about 1.6 pixels FWHM, my recollection and UNVERIFIED) cannot be split, so it would behave like the multi-threshold deblender and add little beyond SE++ (my reading). Changes my plans: no. NEW to our notes (snippet only). A 2020 comparison of extraction tools, arXiv:2009.07586, appeared in the same search and I did not open it (NEW, snippet only).

6. Tractor, Lang, Hogg and Schlegel 2016, "WISE photometry for 400 million SDSS sources", arXiv:1410.7397 (listed in search results, title only; the author list is from my memory, UNVERIFIED), repository https://github.com/dstndstn/tractor (README opened).
   Forward model of whole images, all sources fitted at once with the PSF, for crowded blended fields. Licence GPLv2. Install: needs astrometry.net built first, then `make` or `python3 setup.py build_ext --inplace`, optionally with Ceres and Cython; scipy, numpy, fitsio, emcee. The README says nothing about macOS. I saw no recovery test against separation. Install effort is the highest of the list because of the compiled dependencies, and GPLv2 would force a separate program as well. A model-fitting tool needs input positions, which is what I would have to supply from the injection, so it tests the fit and not detection (my reading). Changes my plans: no. NEW to our notes (snippet only).

7. ML deblenders, three papers, all search results or one abstract: arXiv:1905.01324 (Boucaud and others 2019, opened), arXiv:2005.12039 (Arcelin and others 2020, VAE deblending, snippet), arXiv:2408.15236 (MADNESS, snippet).
   Boucaud: networks recover the photometry of artificially blended CANDELS pairs in monochrome Euclid-like images, about 7% error and at least a factor 4 better than SExtractor; the abstract gives no separation or overlap numbers (my reading: still not a completeness curve). Arcelin: VAE trained on isolated galaxies as a prior, tested on GalSim images including Euclid VIS. MADNESS: about 29% lower relative r-band flux residual than scarlet on a simulated 10-year LSST set (snippet, UNVERIFIED). None of these gives a separation-dependent recovery rate in what I saw, all are trained on simulated data, and I found no maintained package I could install in an hour. The name "DeblenderNet" returned no paper (UNVERIFIED that it exists). Changes my plans: no. All three NEW to our notes.

8. arXiv:2611.21896, Euclid DR1 legacy science on ultracool dwarfs (abstract page opened; Appendix E not reached).
   The abstract says VIS resolves three close binaries at 0.22 to 0.53 arcsec with common proper motion. A search summary said the local-maximum pair search loses pairs closer than about 0.75 arcsec, that injected point sources at 0.5 arcsec are recovered at close to zero, and that deblending artefacts make pair counts an upper bound. I fetched the HTML twice; the page lists "Close pairs in the DR1 VIS images" under Appendix E, but the text I got was cut off before it, so these three statements are UNVERIFIED and might describe the authors' own search and not MER. If correct, they would match my bracket 0.3 to 0.8 and the Gaia plan (weight 1.0 to 2.0). Changes my plans: it should send me to read Appendix E next, nothing more. NEW to our notes.

Also seen: arXiv:2610.10986 (DeepDISC on LSST DP1), where a search summary gave completeness falling from about 88% for well separated sources to about 53% below 1.5 arcsec (snippet, UNVERIFIED; the abstract page did not show it). Already in docs (LITERATURE.md, ROUND_37).

## What this means for the SE++ block

- The block stays as written. SE++ with detection only remains a stand-in for MER detection, with a standard deblender in place of ASTErIsM, and that label has to stay.
- Nothing published gives me a number to compare the SE++ result against at 1 to 3 pixels. If SE++ splits pairs at 0.2 arcsec, I should not trust it, because nothing I found shows MER does.
- None of the codes is a drop-in for MER's own deblender. ASTErIsM is still not runnable (docs/SEXTRACTORPP_VET.md).
- Install effort ranking for a laptop trial, my judgement and not measured: scarlet2 (pip, MIT, after jax) is the cheapest; ProFound next if R is already here (not checked); SE++ costs the most of my own time because of the macOS segfault and the config; Tractor needs a compiled astrometry.net and is last. Disk and download sizes UNVERIFIED for all.
- Order stays: runs 3 to 5 first, SE++ trial only if completeness is still uncertain.

## What a minimal injection test needs (any of these codes)

1. Noise and PSF. A real VIS background cutout without sources and without NaN (SE++ is built with -ffast-math, see VET note), plus a VIS PSF (the Euclid PSF model, or a Gaussian of FWHM about 0.16 arcsec as a rough stand-in, UNVERIFIED).
2. A grid of injected pairs: separations 0.1, 0.15, 0.2, 0.3, 0.5, 0.8, 1.2 arcsec (1 to 12 pixels), flux ratios 1:1, 1:3, 1:10, magnitudes around I_E of 22 to 25, random position angles, at least 200 pairs per cell, each in its own stamp so that stamps do not interfere. This is the GalSim run (run 5) that I already plan.
3. Truth and match rule. Count a pair as recovered when two catalogue entries each lie within 0.5 pixel of different injected centres, or two segments each contain one centre. Report the fraction with two, one and zero detections per separation bin.
4. For SE++ or ProFound: detection with the MER VIS settings from the VET note (filter FWHM 2.4 pixels, threshold 0.9, minimum area 10), then each code's own deblending, with the deblending parameters varied to give the spread.
5. For scarlet2 or Tractor: the starting positions must come from a detection step, so run them after SE++ on the same stamps, and also with the true positions as a best-case bound. The difference between those two runs measures the detection loss, and the best-case result measures the physical limit.
6. Output: one table of recovered fraction against separation, flux ratio and magnitude, set against the SE++ result and the 0.3, 0.5 and 0.8 arcsec bracket. Time: my own few hours for SE++, probably less than 2 hours for a first scarlet2 run on 1,000 stamps (UNVERIFIED guess).

## Not found

- Any recovery fraction against separation at 1 to 3 pixels for SE++, ProFound, scarlet, Tractor or an ML deblender on Euclid-like VIS images.
- The SE++ licence on the paper page, and any statement on Apple silicon for scarlet2 or Tractor.
- Appendix E of arXiv:2611.21896, so the 0.75 arcsec claim is unchecked.
- The scarlet2 JOSS paper text and an arXiv version of it.

## Grep results, which ids are new

Checked against docs/*.md:

- Already in docs: arXiv:2212.02428, arXiv:2209.12906, arXiv:2503.15305, arXiv:2610.10986, arXiv:2307.05826.
- New this round, page opened: arXiv:2611.21896 (abstract), arXiv:2409.15427 (abstract), arXiv:1905.01324 (abstract), https://github.com/pmelchior/scarlet2, https://github.com/dstndstn/tractor, https://github.com/asgr/ProFound (READMEs).
- New this round, snippet only: arXiv:1802.10157, arXiv:1802.00937, arXiv:1410.7397, arXiv:2005.12039, arXiv:2408.15236, arXiv:2009.07586, JOSS 11(120) 9646 (scarlet2), arXiv:2310.07757 (The Farmer, listed in the Tractor search, not read).

## Index lines

Round 49 (2026-12-19): source-extraction and deblending codes as a second check of MER close-pair completeness (SE++, ProFound, scarlet and scarlet2, ML deblenders, Tractor). Eight entries at abstract, README or snippet level, no full texts, nothing installed; new ids: arXiv:2611.21896, arXiv:2409.15427, arXiv:1905.01324 (opened), arXiv:1802.10157, arXiv:1802.00937, arXiv:1410.7397, arXiv:2005.12039, arXiv:2408.15236, arXiv:2009.07586 (snippets only); already in docs: arXiv:2212.02428, arXiv:2209.12906, arXiv:2610.10986. No published recovery against separation at 1 to 3 VIS pixels found for any of them; a snippet of arXiv:2611.21896 says a local-maximum pair search loses pairs under about 0.75 arcsec (UNVERIFIED, Appendix E not reached). Licences: SE++ LGPL-3.0, scarlet2 MIT, ProFound LGPL-3+, Tractor GPLv2. Cheapest laptop trial scarlet2 (pip after jax), dearest Tractor (astrometry.net build). SE++ block in DECISIONS_NEEDED.md unchanged (stand-in for MER detection, not its ASTErIsM deblender); a scarlet2 or two-PSF fit would add a physical-limit check, not a MER check. Minimal test: real source-free VIS cutout, PSF, GalSim pairs at 0.1 to 1.2 arcsec, recovered fraction in two, one, zero detections.
