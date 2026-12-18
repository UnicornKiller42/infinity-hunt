# SourceXtractor++ vetting (17 December 2026)

I want to know whether I should get SourceXtractor++ (SE++) running on this Mac so that I can pass our injected cutouts through a real detection step instead of only my own peak finder. This note collects what I could read without installing or running anything. Everything below was read from web pages and the GitHub and Anaconda APIs on 17 Dec 2026. Nothing was built, downloaded or installed. Anything I could not confirm is marked UNVERIFIED.

## The most important finding first

MER does not use SE++ for deblending. In the Q1 MER paper (Romelli et al., arXiv:2503.15305, https://arxiv.org/abs/2503.15305) SE++ does the detection: convolution with a Gaussian segmentation filter, a detection threshold, a minimum area, and a second higher "core" threshold. Deblending is a separate component based on ASTErIsM (DBSCAN plus a modified DENCLUE), tuned on the True Universe simulation. I read this in Sects. 4.2 and 4.3 through a page summariser, not line by line, so the exact wording is UNVERIFIED. This agrees with what I already wrote in docs/LITERATURE.md and docs/MER_FLAGS.md.

What this means for our test: an SE++ run gives me MER's detection and segmentation step (which I can copy closely), but its deblender (multi-threshold partitioning) is a different algorithm from MER's. So the result would be "MER-like detection plus a standard multi-threshold deblender", not MER. That matches how docs/INJECTION_PLAN.md already labels it (an estimate).

MER detection settings as summarised from Table 1 of the Q1 paper (UNVERIFIED, please check the table itself before use):

| Parameter | VIS | NIR |
|---|---|---|
| Segmentation filter (Gaussian FWHM, pixels) | 2.4 | 5.0 |
| Detection threshold | 0.9 | 0.4 |
| Detection minimum area (pixels) | 10 | 10 |
| Core threshold | 1.3 | 0.55 |
| Core minimum area (pixels) | 10 | 10 |

The DENCLUE parameter values are not given in the part I read.

## The project

- Repository: https://github.com/astrorama/SourceXtractorPlusPlus, "SourceXtractor++, the next generation SExtractor", C++, created 2017-09-14, default branch `develop`.
- Owner: the astrorama GitHub organisation. The README names no maintainers. The ADASS papers list Bertin, Schefer, Apostolakos, Alvarez-Ayllon, Dubath, Kuemmel, Gavazzi, Hartley as authors, and the README says much of the development is funded through the Euclid project. Issue comments are from mkuemmel and marcschefer (marked as member). The link to University of Geneva is my assumption from the author list and is UNVERIFIED. Docs: https://astrorama.github.io/SourceXtractorPlusPlus/.
- Licence: LGPL-3.0 (GitHub API). Calling it as an external program is fine; I keep my code apart and credit it, as already planned in docs/INJECTION_PLAN.md.
- Stars 88, forks 10, open issues 56. Last push 2026-12-15, so it is actively maintained.
- Latest release: 1.2.0, published 2026-12-15 (two days ago), with Fedora RPMs only as assets. Before that 1.1.0 (2026-07-07), 1.0.3 (2025-05-22), 1.0.2, 1.0.1. Source: https://api.github.com/repos/astrorama/SourceXtractorPlusPlus/releases. Because 1.2.0 is two days old, it has had almost no outside use. 1.1.0 or 1.0.3 is the safer pin (my judgement).

## Ways to get it

1. Conda, prebuilt. The README and Installing page give `conda install -c conda-forge -c astrorama sourcextractor`. The channel https://anaconda.org/astrorama/sourcextractor has osx-arm64 builds for 1.0.1, 1.0.2, 1.0.3, 1.1.0 and 1.2.0 (read from https://api.anaconda.org/package/astrorama/sourcextractor/files, a long list read in part). The 1.2.0 osx-arm64 file is py311, about 1.5 MB, uploaded 2026-12-15. I saw only Python 3.9 to 3.11 builds, no 3.14, so it needs its own conda environment with Python 3.11. That is fine, because SE++ is a command-line tool and Python 3.14 here is not touched. The package is tiny, but the dependencies it pulls (boost, onnxruntime, opencv-type libraries, wcslib, fftw, gsl, alexandria) are probably a few hundred MB to about 1 GB in total, UNVERIFIED. Disk free is 61 GB, so that is no problem.
2. Source build. Prerequisites from https://astrorama.github.io/SourceXtractorPlusPlus/Installing.html: Elements (branch 5.10) and Alexandria (branch 2.15) from astrorama, plus Boost, CCfits, CFITSIO, FFTW3, Log4cpp, OpenCV, Python 3 and astropy, WCSlib; optional GSL, LevMar, readline, ncurses, ONNXRuntime. The page gives Linux steps (dnf) only and says nothing for macOS. Note that the CMakeLists asks for Alexandria 2.33.0 in the file I read, while the install page names branch 2.15: the page looks out of date (UNVERIFIED which is right).
3. Fedora RPM: not usable on macOS.
4. Docker: no official image mentioned in the README or docs (not found; UNVERIFIED that none exists). /usr/local/bin/docker exists on this machine, but an image would run as x86_64 emulation on arm64 or be absent, so I would not go this way.
5. Homebrew: nothing found. I did not search the formula list directly, so UNVERIFIED.

## Known macOS problems

- Issue 623, "Segmentation Fault on MacOS" (open, since 2025-08-28), https://github.com/astrorama/SourceXtractorPlusPlus/issues/623. The conda package on Apple silicon crashes on a real image right after "Using direct algorithm for the image convolution", while the same file works on Ubuntu. maxmahlke reports the same crash on a MacBook Pro M4 using the conda install (2026-06-04), and fixed it by compiling natively (2026-06-05). marcschefer (2026-06-08) says CI covers only Linux and macOS conda needs manual testing. embray (2026-10-29) guesses it is the NaN-handling bug fixed in PR 649 (open, not merged): background estimation under `-ffast-math` lets NaN values corrupt the statistics. So the crash cause is plausible but not confirmed, and it may or may not be fixed in the 1.1.0 and 1.2.0 conda builds.
- Issue 542 (closed, 2023): v0.18/0.19 on arm64 conda hung with memory problems; it worked only in an osx-64 environment, with re2 and onnx pinned. That is old, but it shows the same family of trouble.
- Old macOS compile fixes (PRs 303, 311, 420, 452, all closed) show that a native macOS build has been done before, last in 2022.
- The build forces `-O3 -ffast-math` (cmake/LocalBuildFlags.cmake). With non-finite pixels this is dangerous. My cutouts must have no NaN at all (replace them with the background and a flagged weight of zero).

## What I read for network or exec surprises

All read from raw files on the `develop` branch, through a summariser, so treat as a first pass, not a proper audit.

- CMakeLists.txt: `find_package(ElementsProject)` and `elements_project(... USE Alexandria 2.33.0 ...)`. No execute_process, file(DOWNLOAD), FetchContent, ExternalProject or git call in the part I saw.
- cmake/LocalBuildFlags.cmake: only compiler flags. No network, no `-march=native`.
- Makefile: a thin entry point that finds `Elements.mk` through CMAKE_PREFIX_PATH or /usr/share/Elements and delegates to CMake. No curl, wget, git, pip or sudo.
- Not read: the cmake/modules directory, the Elements macros (a separate repository, which does the real work), SEMain and the other sub-project CMake files, the packaging folder and `.jenkinsFile`. A real source build would first need these read.- The test data set mentioned in the README is hosted externally; I would not fetch it. A conda install is itself a download of prebuilt code from the astrorama channel, which I cannot inspect; that is a trust decision (the channel is run by the project, and the same people build it).

## Is running it on small cutouts practical?

Yes in principle, with caveats (UNVERIFIED, nothing was run).

- SE++ is made for large Euclid-sized frames but has no minimum image size that I know of. Memory is about 100 MB per input frame, runtime for a tiny stamp should be seconds, dominated by start-up. The cost is the configuration, not the CPU.
- It needs more than a pixel array: a background (it estimates one with a mesh, which on a 16 kB cutout of perhaps 100 x 100 pixels is poor; I would give it a flat background and a constant weight/RMS map from the real DR1 noise), a gain or weight convention, a PSF only if I use model fitting, and a configuration in the Python config style of version 1.x. I would run it with detection only, no model fitting and no measurement images beyond the detection image.
- Each cutout is its own run, so 745 cutouts times several separations and trials is thousands of process starts. Better: tile many injected stamps into a few big mosaics with gaps, run SE++ once per mosaic and match positions. That is also close to how MER sees a tile. This is my idea, not something from the docs.

## Deblender and detection options

From https://astrorama.github.io/SourceXtractorPlusPlus/Config.html (option names as read through a summariser, defaults UNVERIFIED until I run `sourcextractor++ --dump-default-config`; use the name with `--` on the command line):

| Option | Default | Meaning |
|---|---|---|
| detection-threshold | 1.5 | detection threshold above the background |
| detect-minarea | 3 | minimum pixels above threshold |
| segmentation-filter | none | convolution filter file (MER: Gaussian, FWHM 2.4 px VIS) |
| partition-multithreshold | flag | switch on the multi-threshold deblender |
| partition-threshold-count | 32 | number of thresholds |
| partition-min-area | 3 | minimum area to consider partitioning |
| partition-min-contrast | 0.005 | minimum contrast for a split (the SExtractor DEBLEND_MINCONT analogue) |
| use-attractors-partition | flag | use attractors for partitioning |
| grouping-algorithm | NONE | NONE or MOFFAT |

MER's "core" threshold and minimum area (Table 1) have no obvious option name in what I read; I have not found it, so I would have to look in the config reference or the source.

There is no "scale factor" option in SE++ that I could find. In MER the scale parameter belongs to DENCLUE (the typical source scale within a blend), which SE++ does not have. So there are two honest choices for the deblending sweep: vary partition-min-contrast (for example 0.001, 0.005, 0.02) and partition-threshold-count, and say clearly that this is a SExtractor-style deblender and not MER's. The DR1 MER paper (arXiv:2611.17832) is listed in docs/MER_FLAGS.md; I did not re-read it for DENCLUE parameter values, so I do not know whether it gives them. The ASTErIsM code itself is a separate project and I did not look at it; it could be a second, closer stand-in (UNVERIFIED that it is public or installable).

## What I would do

Build from source: no. Try the prebuilt conda package first: yes, with a hard time box.

Plan A, about 2 to 3 hours of my work:
1. Create a fresh conda environment with Python 3.11 and `astrorama::sourcextractor` pinned to 1.1.0 (or 1.0.3). Not into base, not into the Python 3.14 environment. First problem: the local conda install is broken here (`mamba search` crashes with `AttributeError: module 'collections' has no attribute 'MutableMapping'` inside conda's requests library, Python 3.12 with an old requests). So fix that first or use a fresh micromamba; that may cost another 30 to 60 minutes. I did not try to fix it.
2. Run `sourcextractor++ --help` and `--dump-default-config` on its own. If it segfaults on a trivial synthetic image, that is issue 623, and I stop there.
3. Run it on one injected cutout with the MER VIS detection settings, then on a stitched mosaic, and compare with my peak finder on the 745 background cutouts. Sweep partition-min-contrast over three values as INJECTION_PLAN already proposes.

Plan B, only if plan A segfaults: native source build as maxmahlke did. Estimate 4 to 10 hours, probably more, because Elements and Alexandria must be built first, there are no macOS instructions, the install page is out of date, and the ONNX and OpenCV pieces can be painful. Compile time itself is likely 20 to 60 minutes on this machine and a few GB of disk (UNVERIFIED). I would only do this after I have read the Elements macros and the rest of the cmake files listed above under "Not read". The cost is high for a stand-in that is not MER's deblender anyway.

Plan C, skip SE++: use my peak finder, the real-pair anchor and the Infinity galaxy query only, as the plan already lists. This costs nothing and leaves the limit as an upper bound for recall. What I give up is a real segmentation and a real multi-threshold deblender, which is the thing most likely to move the answer.

Risks:
- The conda macOS crash (issue 623) may hit me; the 1.2.0 build is two days old and untested by others.
- Results depend on my own config guesses; the deblender differs from MER's. The honest label is "an SE++ run with MER's published detection settings and a standard deblender".
- `-ffast-math` plus any NaN gives silent wrong numbers, so I check for NaN in every cutout.
- Tiny cutouts give a bad background estimate. I use a flat background.
- A conda package is prebuilt code I cannot read; I mitigate it by using a separate environment and no network use during the run.

What each choice costs: A is about 2 to 3 hours plus possible conda repair, small disk, moderate chance of success. B is 4 to 10 hours or more and removes the crash risk, but the result is still not MER. C is zero hours and a weaker claim. My choice is A with a firm stop at three hours, then C if it fails, and B only if the first two fail and a day is available.

## Sources

- https://github.com/astrorama/SourceXtractorPlusPlus and https://api.github.com/repos/astrorama/SourceXtractorPlusPlus (stars, licence, push date)
- https://api.github.com/repos/astrorama/SourceXtractorPlusPlus/releases
- https://astrorama.github.io/SourceXtractorPlusPlus/Installing.html and https://astrorama.github.io/SourceXtractorPlusPlus/Config.html
- https://anaconda.org/astrorama/sourcextractor and https://api.anaconda.org/package/astrorama/sourcextractor/files
- Issues https://github.com/astrorama/SourceXtractorPlusPlus/issues/623 and /issues/542, PR /pull/649
- Raw files CMakeLists.txt, Makefile and cmake/LocalBuildFlags.cmake on the `develop` branch
- https://arxiv.org/abs/2503.15305 (MER Q1 paper, HTML read through a summariser)

## Summary

1. MER uses SE++ only for detection; its deblender is ASTErIsM/DENCLUE, so an SE++ run is a MER-like stand-in, not MER.
2. SE++ is LGPL-3.0, actively maintained by astrorama (88 stars, release 1.2.0 on 2026-12-15), and a prebuilt osx-arm64 conda package (Python 3.9 to 3.11) exists.
3. The biggest risk is open issue 623, a segfault of the Apple-silicon conda build that was fixed only by a native compile; the local conda install is also currently broken.
4. I would try the conda package for at most 3 hours, skip the source build (4 to 10+ hours) unless the quick test fails and it is judged worth a day, and fall back to the peak finder plus real-pair anchor.
