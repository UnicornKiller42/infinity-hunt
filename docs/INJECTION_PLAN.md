# Plan: measuring the real MER close-pair completeness

Written 2026-12-16, updated 2026-12-17. GalSim is installed in its own venv and has a smoke test only. The SourceXtractor++ part has not been run. The plan draws on docs/LITERATURE.md (Round 4), docs/STATUS.md, scripts/inject_completeness.py and scripts/catalogue_resolution.py.

## Why this is the number to fix

Our upper limit is the count of confirmed figure eights (zero) divided by the effective area and by a completeness. The completeness is the recall of the net on planted systems (0.86 to 0.97, measured) times the share of real figure eights that the MER catalogue lists as a close pair (not measured). Over about 120 deg2 (the Q1 part, about 15 deg2 in my own count, could not be reproduced, see decision 3 in docs/DECISIONS_NEEDED.md) the limit is roughly 0.05 per deg2 at a completeness of 0.5 and 0.03 at 0.8, so the unmeasured factor moves the limit by a factor of about 1.6 and, if the real value is far below 0.5, by much more. Round 4 found no published MER completeness against separation at 0.3 to 2 arcsec, so the number has to be ours, and the paper has to say it is not the official MER run.

Round 11 of the literature search does not change this, but it narrows what the number can be. DeepDISC-Euclid (arXiv:2604.03182) recovers 93.1% of MER sources within 0.5 arcsec and finds about 30% more sources than MER, so MER loses companions and I should not assume a completeness near 1 above 0.6 arcsec. Gasparetto et al. (arXiv:2611.16825, Sects. 5.3 and 6.4) give DEBLENDED_FLAG fractions (about 40% spec-z deep, about 20% photo-z) but no pair completeness. My working range for MER pair completeness is roughly 0.6 to 0.95, and it is my own, not from a paper. The current bracket of the limit is 0.3 to 0.8, which comes from the injection and catalogue-resolution result in docs/RESULTS.md. Together with the net recall this is why 0.5 and 0.8 are the values I use and 0.3 is the pessimistic case. The injection test still has to measure the real split share across 0.3 to 2 arcsec with Sersic cores and rings, say whether it falls inside 0.6 to 0.95, and state the match tolerance (0.15 arcsec, against 0.5 arcsec in DeepDISC). A pair that DeepDISC recovers and MER does not is a direct MER loss, so it is worth using as a second reference detector if it can be run.

## What we would inject

There are two scripts, and they plant different things.

`scripts/inject_completeness.py` is the Gaussian script. Its cores are idealised Gaussians with a PSF sigma of 0.8 px. Separations run from 0.3 to 2.0 arcsec in 18 steps and flux ratios from 1 to 3. The optional ring is one thin ring around the pair, centred on its midpoint, with a radius of 0.5 to 1.5 times the separation and 0.1 to 0.6 of the core flux, as in synth.py. This is the weak point of the first test, because the peak finder sees the easiest possible case.

`scripts/inject_galsim.py` is the GalSim script. Its cores are Sersic profiles with n drawn from 1, 2 and 4 and a half-light radius of 0.1 to 0.5 arcsec, convolved with a Gaussian PSF. The Infinity galaxy has bright nuclei inside a bulge, so this is closer to the real object. Separations run from 0.2 to 4.0 arcsec in 0.2 steps. That grid comes from my Round 13 estimate of about 0.4 to 3.7 arcsec for 10 to 100 Myr at 300 km/s, with a little room at both ends. Flux ratios run from 1 to 3. There is no magnitude axis. By default the fainter core is planted at a fixed peak S/N (`--peak-snr`, default 20), and the brighter core has the ratio times its flux. With `--core-flux-ujy` and `--magzero` (both needed, no default zero point) the fainter core instead has a total flux of F * 10^((MAGZERO - 23.9) / 2.5) image units for F uJy, and the brighter core is again ratio times that. The catalogue cut is on the PSF flux, so a total flux at the cut is a faint-side bound and not an exact match. The optional rings here are one per core and not one per pair (rule below). A magnitude axis would mean a calibration of the VIS zero point against the cutouts, which I have not done. For now the depth is a single value per run, and a second run with a lower `--peak-snr` shows how the recovery falls when the cores get fainter.

The ring rule in the GalSim script is this. Each core gets its own thin Gaussian ring, with a radius drawn from 2 to 6 half-light radii of that core (at least 3 px) and a flux share drawn from 0.1 to 0.6 of that core's flux. The ring flux is normalised over the full ring, so a ring cut by the image edge adds only the part inside the image.

The PSF has to be the VIS one. The simplest source is the PSF model that comes with the tile if DR1 ships one. If not, the GalSim script uses a Gaussian PSF with a FWHM of 0.14 arcsec, the DR1 VIS median FWHM_IMAGE (a Gaussian-fit width; the source does not say whether it comes from single frames or stacks), by default, and for cutouts from the stacked mosaic I pass `--psf-fwhm 0.2` (the mosaic is broader, about 0.18 to 0.2). The Gaussian script has no FWHM option, its sigma of 0.8 px is about 0.19 arcsec FWHM, which is the mosaic case. I have not checked whether a PSF model ships with the tiles, so that is still the first small thing to look up.

## Into what

Into real DR1 VIS tile cutouts of random sky, one injected system per cutout, and never two systems in the same tile region. Round 4 says the same: PHANGS-JWST removes fakes that blend with each other and the 50% limit moves by 30% if it does not, and the VLA-COSMOS work injects one source at a time. I already have 745 real cutouts from 60 DR1 tiles, read through fastcut.py, so that part is done and cheap. inject_completeness.py itself draws from one tile per run and otherwise reads saved cutouts with `--npz`. For each cutout I keep the catalogue positions of the real sources in it, and I skip or flag any plant that lands within about 2 arcsec of a real source, so that a pair I planted is not confused with one that was already there. A no-injection control stays in every run to count chance matches, and the first control gave 0.9% with a peak inside the matching radius.

## How we get MER-like detections

We cannot re-run MER. The MER pipeline works on single exposures and the Euclid dwarf paper (arXiv:2509.13163) could re-run it only because it is the collaboration. Comparing the released catalogue at the planted position before and after is also not possible, because the catalogue is made once from the real data and does not know about our plant. So the honest options are three, and I would use all three and show them side by side.

The first is our own peak finder, which is what inject_completeness.py does now. It is an upper bound for any real deblender on idealised cores, because a real deblender fails at least as often as a simple local maximum. It has the advantage that it is already written and costs seconds.

The second is SourceXtractor++ called on the injected cutouts. MER uses SourceXtractor++ only for detection (Q1 MER paper, arXiv:2503.15305, Sects. 4.2 and 4.3). Its deblender is a separate component, ASTErIsM, which combines DBSCAN with a modified DENCLUE. The published MER VIS values (filter FWHM 2.4 px, threshold 0.9, minimum area 10, core threshold 1.3) therefore set the detection step only. They do not set a deblender, and I did not find the DENCLUE parameters. A SourceXtractor++ run would be MER-like detection plus a standard multi-threshold deblender, which is a stand-in and not MER. SourceXtractor++ also has no scale factor option, because that belongs to DENCLUE. I would vary its own deblending settings (partition-min-contrast and the threshold count) to show how much the answer moves, and label the output as an estimate. If it moves a lot, that spread is itself the uncertainty to quote. It still closes part of the gap, because it uses real segmentation and a real multi-threshold deblender instead of a smoothed maximum filter.

The third is real close pairs in the released catalogue as an anchor. We already have about 6011 unique DR1 pairs (6929 rows before merging repeats from overlapping tiles). For a set of them we can cut out the image, run our peak finder and the SourceXtractor++ stand-in on it, and see how often they agree with the MER list, which tells us how much our stand-ins over- or under-split compared with MER on real objects. This is a calibration of the stand-in, not of MER on planted figure eights, but it is the only place where real MER output is in the loop. The reverse test is useful too: take the strong double peaks that our finder sees in random real cutouts with no catalogue pair at the same place, and count how many MER misses. A third anchor is the Infinity galaxy itself. Its two cores are 1.17 arcsec apart in the paper, and MER's outer two sources are 1.4 arcsec apart. The catalogue query at its position is done (RESULTS section 2): MER lists three deep-mode sources there, with fluxes of 0.26, 0.50 and 0.16 uJy. So MER split the one real example we have into three. A further external check would be COSMOS, where Gasparetto et al. (arXiv:2611.16825) compare MER with COSMOS2025 positions, and a pair seen in JWST but listed as one source by MER gives a direct miss rate at 0.3 to 2 arcsec. That one needs more reading first.

For each planted system the outcome is sorted as two, merged, shredded or lost, as in the script now, with the matching radius stated (1.5 px, which is 0.15 arcsec) and a one-match and a two-match recovery reported separately. A looser radius can only raise the completeness, so the stated number is an upper bound.

## A safe licence and credit check for SourceXtractor++

GalSim is done, see docs/GALSIM_VET.md. What is still open is SourceXtractor++. Nothing gets installed outside a fresh environment. The steps are these. First, decide on one pinned release, a tagged release or a conda package version, and write the version into the log. Second, download the source archive without installing it (a tagged tarball) into its own empty directory and read it there. Third, read the licence file and the setup hooks before anything runs: setup.py, pyproject.toml, any build backend named in it, any cmake or configure scripts and any post-install or entry-point hooks, looking for network calls, downloads of other code, or shell commands. Fourth, check that the maintainers and the licence match what Round 4 recorded: SourceXtractor++ from astrorama with LGPL-3.0. Round 4 never opened the install scripts of any repository, so this is still open. Fifth, only after the read, install with the pin, and run nothing but a tiny test.

For credit, GalSim asks for citation of Rowe et al. 2015, SourceXtractor++ has the Bertin-style citation requests in its documentation, and the LGPL means we call it as a separate program and keep our own code apart. We should write both into the paper's acknowledgements and into a LICENSES note next to the code, and keep the LGPL tool as an external call only. SourceXtractor++ is a C++ build with several dependencies (the Elements framework, among others) and I have not checked whether a ready conda package exists for an Intel or Apple silicon Mac, so the build path is unknown and may be the hardest part.

## Cost

The injection with our own peak finder on the existing 745 cutouts takes seconds to a few minutes of CPU, because it is a gaussian_filter and a maximum_filter per trial. Adding GalSim rendering for 745 cutouts times a few separations, flux ratios and trials is a few thousand small renderings, on the order of minutes to tens of minutes on one core, I have not timed it. A full run with Sersic cores and rings over all separation bins, several magnitudes and three trials each is a rough 10 to 60 CPU minutes. SourceXtractor++ on small cutouts is also quick per image, but the build or install and the first config trials are the real cost, probably a few hours of my work and some tens of minutes of CPU.

Downloads are small. The cutouts come through fastcut.py at about 16 kB each, so 745 of them are about 12 MB, and a larger set of a few thousand is still under 100 MB. GalSim as a wheel is tens of MB and SourceXtractor++ with its dependencies is probably several hundred MB, which is not checked. A whole VIS tile is hundreds of MB (not measured here), and we do not need one, because cutouts around random positions are enough.

The heavy parts are installing SourceXtractor++ and its build dependencies and any run of more than about 30 minutes of CPU. The light parts are reading the sources, the anchor test on real catalogue pairs with our own peak finder, and the GalSim script, which is already vetted and runs in its own venv.

## What result would change the limit

If the Sersic-core and ring injections with the SourceXtractor++ stand-in split pairs between 0.3 and 2 arcsec at 0.5 or more, the 0.5 we use now is supported and the quoted limit stays at about 0.05 per deg2, with a tighter statement of the uncertainty. If the split share across the pair window is 0.8 or more for the two methods and the anchor on real pairs agrees, we may move to 0.03 per deg2, though I would still quote 0.5 for the main line because the stand-ins are an upper bound. If the SourceXtractor++ stand-in run gives something like 0.2 to 0.3, the limit moves to 0.1 to 0.15 per deg2, which is still a useful number but changes the wording, and we should say the search is weak below about 0.6 arcsec, which is where the current test already drops. The Infinity galaxy query is done and MER lists three sources there, not a clean pair. That alone shows the pair route does not match the one real figure eight we have, so the limit has to be stated for the pair route only, and a second route (source-free detection on the image, not on the catalogue) is the honest next step. The result that decides the most is the two-match recovery at 1 to 1.5 arcsec with rings and Sersic cores, because that is where the Infinity galaxy sits.

## The GalSim script (written 17 December 2026)

`scripts/inject_galsim.py` is the same injection test as `inject_completeness.py`, but the planted cores are GalSim Sersic galaxies instead of Gaussians. Each system has two cores. The Sersic index n is drawn from 1, 2 and 4, the half-light radius from 0.1 to 0.5 arcsec, and the flux ratio runs from 1 to 3. The separations run over 0.2 to 4 arcsec in 0.2 steps. The grid is rounded, so that 2.0 arcsec is exactly 2.0 and lands in the 2.0 to 3.0 bin. Both cores are convolved with a Gaussian PSF. The default FWHM is 0.14 arcsec, the DR1 VIS median FWHM_IMAGE (the source does not say whether it comes from single frames or stacks). The MER mosaic is broader, so I would use `--psf-fwhm 0.2` if the cutouts come from the MER mosaic. The FWHM is the width as measured on the image, with the pixel already in it, so the script samples the model at the pixel centres and does not apply the pixel a second time.

The ratio is a flux ratio. Only core 2, the fainter one, is normalised to the peak S/N. Core 1 has the ratio times that flux, so it can be lower in peak height than core 2 when it is more extended (large half-light radius, low n).

With `--rings` a thin Gaussian ring is added around each core, and it is off by default. The ring flux is normalised analytically over the full ring. A ring that is cut off by the image edge therefore adds only the part inside the image, and is not brightened by squeezing all its flux into the visible pixels.

The peak finder, the four outcome classes (two, merged, shredded, lost), the no-injection control and most tables are imported from `inject_completeness.py`, not copied. The peak finder is a proxy for MER and not MER itself. GalSim was vetted first, see docs/GALSIM_VET.md.

Options added after Round 14 of docs/LITERATURE.md:

- `--match-hlr-frac FRAC` scales the match radius with the size of the cores. The radius becomes the larger of `--match-px` and FRAC times (hlr1 + hlr2). It is off by default (0), which keeps the old rule. The radius still shrinks to a third of the separation for close pairs. The size rule only applies to the two-peak match. The "shredded" and "lost" classes keep the base radius, because a wider reach there would count the wings of a clean pair as fragments. With the rule on, the control has no sizes of its own and uses the mean radius of the planted trials, so its number is only approximate, and the script says so.
- `--save-detections PATH` writes every detection to an npz file (`.npz` is appended if missing). The arrays are trial, x, y, peak, and per trial c1, c2, hlr, n, ratio and radius. This lets me apply other matching rules later without rerunning, as the Balrog authors do.

The output has one extra table per separation bin. It gives n, the clean recovery (class two), the recovery including fragments (two or shredded), and the mean of separation / (hlr1 + hlr2 + FWHM). The last column is the size-based axis from Round 14, so I can see where the recovery turns on independent of the arcsec grid. The "with fragments" column is an upper bound. The peak finder has no PARENT_ID, so I cannot tell shredded cases that MER would re-merge from those it would not. The header also prints the matching rule. A pair with its own peak on each core counts as two even when a third peak is nearby, so "shredded" means three or more peaks without that match. The output gives the recovered share over all separations (0.2 to 4.0 arcsec) and, separately, over 0.3 to 2 arcsec.

To run it, I use the separate GalSim venv and not the main one:

```
~/.cache/ih-galsim-venv/bin/python scripts/inject_galsim.py --npz cutouts.npz --key bg --psf-fwhm 0.2
~/.cache/ih-galsim-venv/bin/python scripts/inject_galsim.py --synthetic 50 --psf-fwhm 0.2 --rings
~/.cache/ih-galsim-venv/bin/python scripts/inject_galsim.py --synthetic 50 --match-hlr-frac 0.5 --save-detections det.npz
```

The options that set the size and depth of a run are these:

- `--peak-snr` is the peak height of the fainter core in noise sigmas (default 20).
- `--trials` is the number of planted pairs per cutout (default 5).
- `--n` uses only the first N cutouts (default 0, which means all).
- `--npz` also takes a directory of the tile files that `scan_dr1.py collect` writes. They are read in name order, and reading stops once `--n` cutouts are there. `--max-tiles` limits the number of tile files (default 0, which means all). The first tiles by name are not a random sample of the sky.
- `--seed` seeds the random draws (default 0). The same seed gives the same plants.
- `--match-px` is the base matching radius in pixels (default 1.5, which is 0.15 arcsec). It shrinks to a third of the separation for close pairs.

With 745 cutouts and 5 trials that is 3725 planted pairs per run.

On the environment: a fresh venv made from the install line in the script docstring (`pip install galsim==2.8.5 numpy scipy`) already has scipy. The venv from the vetting at `~/.cache/ih-galsim-venv` does not, since it only has galsim, numpy and astropy. The peak finder in `inject_completeness.py` needs scipy (gaussian_filter and maximum_filter), so that venv needs `pip install scipy` first (prebuilt wheel only), or I make a new one from the docstring line. The script fails early with a clear message if galsim is missing.

The run on the 745 DR1 background cutouts is pending. Only the 0.4 s smoke test from the vetting has been run so far. The result will replace the 0.6 to 0.95 working range for the MER pair completeness, which is my own guess and not from a paper, with a measured split share for Sersic cores (and rings, if I run it with them). It is still an upper bound for a real deblender, because the peak finder is the easiest detector, so the SourceXtractor++ stand-in and the real-pair anchor stay on the list.

## SourceXtractor++ as a stand-in

MER uses SourceXtractor++ only for detection, and its deblender is ASTErIsM (DBSCAN plus a modified DENCLUE). A SourceXtractor++ run on our cutouts is therefore MER-like detection with a standard deblender, a stand-in and not MER. The real deblender has two tuned parameters, a blend-scale factor and a convergence criterion, and their values are not published for Q1 or DR1. No runnable ASTErIsM is public either: the asterism repository holds a README only and has no licence. So any splitting threshold I quote has to come from my own injection, and it is a stand-in result, not a statement about MER. The vetting note is docs/SEXTRACTORPP_VET.md. If I do it, I install the prebuilt conda package pinned to 1.1.0 or 1.0.3 in a separate Python 3.11 environment, and I stop after 2 to 3 hours. I skip the source build unless the conda package fails. Two prerequisites are known. The Apple-silicon conda build has an open segfault issue (their issue 623), and the mamba on this Mac is broken and has to be repaired first. If it does not work, the fallback is our peak finder plus the real-pair anchor. As an optional extra, I could write a small DENCLUE-like stand-in of my own, following the published description of the idea (smoothing, hill climbing to local maxima, merging them). I would build it only if the SourceXtractor++ route fails, it would be labelled as my own implementation and not MER, and it cannot be checked against the real tuning.

## Open questions

1. Whether SourceXtractor++ is worth the effort, or whether the first answer should be our peak finder plus the real-pair anchor only (the Infinity galaxy query is already done). See the section above. The list of options is not planned further than these three: our peak finder, the SourceXtractor++ stand-in, and real pairs as an anchor.
2. Whether any run over about 30 minutes of CPU is needed, for example the full set with Sersic cores, rings and several depths, or whether the 745-cutout run is enough for a first number.
3. Which depth to plant. The scripts use one peak S/N (default 20) and have no magnitude axis, so I need to decide whether one or two further values of `--peak-snr` are enough.

## Summary

- The unmeasured part of the completeness is how often MER lists a real figure eight as a close pair, and no paper gives that for 0.3 to 2 arcsec, so it has to be our own number.
- Plan: inject one GalSim system per real DR1 cutout (VIS PSF, Sersic cores, optional rings), and detect it with our peak finder (upper bound), a SourceXtractor++ stand-in (MER-like detection, standard deblender), and calibrate both against real catalogue pairs and the Infinity galaxy's own catalogue entry (three MER sources, already queried).
- Cost is small in downloads (tens of MB) and CPU (10 to 60 minutes), the heavy parts are the SourceXtractor++ build and long runs, and GalSim (done) and SourceXtractor++ are first read and pinned in a fresh venv.
- A split share below 0.3 would raise the limit to 0.1 per deg2 or more and force a second route, while 0.5 to 0.8 keeps it at 0.03 to 0.05 per deg2.

## Addition: cells, sample sizes and the recovery definition (22 December 2026)

This is design only. I have run nothing, and it changes nothing above.

**Why these points.** The shuffle check in docs/PAIR_SHUFFLE.md shows far fewer catalogue pairs than chance below 0.5 arcsec. At 0.5 to 1 arcsec the ratio is 1.25, which is above chance. I want one measured C with an error bar at 1.0, 1.5 and 2.0 arcsec instead of my bracket of 0.3 to 0.8. A 0.5 arcsec point is added only if the 1.0 curve falls steeply.

**Grid.** Flux ratios 1, 2, 3 and 5. The default grids stop at 3 (inject_galsim.py can go higher with `--ratio-max`), so 5 is a stress cell and I say so. The faint core is split at 10 uJy into two flux bins. That gives 3 x 4 x 2 = 24 cells.

**Sample sizes.** The binomial error is sqrt(C(1-C)/n). For plus or minus 0.10 I need about 21, 25 and 16 injections at C = 0.3, 0.5 and 0.8. I plan 300 per cell, 7,200 in total (3,600 without the flux split). Cells that end below C = 0.2 get topped up to 500. Cells near 0 or 1 get a Clopper-Pearson interval.

**Recovered means two steps**, recorded separately.

1. Catalogue step: each core has its own detection within the matching radius of 1.5 px (0.15 arcsec). Only the class "two" counts. "Shredded" does not count, because a pair with its own peak on each core is already classed as "two".
2. Network step: the pair, centred as scan_pairs.py does it, scores above a threshold that I fix before I look at the results, at precision 0.80 on the visual truth set.

C for a cell is the share passing both. I also report the catalogue step alone. The no-injection control stays in every run. `recall_curve` in src/infinity_hunt/completeness.py only measures the net on its own planted figure eights, so for these cells I still have to write the two-step count.

**Into the limit.** The cell weights are unmeasured, so I use a flat set over 1 to 2 arcsec and the timing grid, and report both plus the worst cell. The measured C with its binomial width and the weighting spread replaces the 0.3 to 0.8 bracket in scripts/limit_marginal.py. The result is the completeness for planted Sersic pairs with the peak finder as stand-in, not the true MER completeness.
