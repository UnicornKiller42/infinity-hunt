# GalSim vetting (17 December 2026)

I vetted GalSim before using it in the injection test. I want to plant fake lens-like objects in images and see whether my detector finds them. GalSim is the standard tool for that.

## What I checked

- Package: PyPI `galsim`, version **2.8.5** (uploaded 2026-08-05), pinned as `galsim==2.8.5`.
- Project: github.com/GalSim-developers/GalSim, owned by the GalSim-developers organisation. It started in 2012, has been on PyPI since 2018, and has no security advisories. The last push was 2026-12-16.
- Licence: BSD (two-clause wording, plus a no-liability paragraph). Reuse is fine as long as I keep the copyright notice.
- Paper: Rowe et al. 2015, Astronomy and Computing 10, 121 (arXiv:1407.7676).

## What I read

I downloaded the sdist (`galsim-2.8.5.tar.gz`, 8.6 MB, sha256 `e449bb0d...cfe5ad3`) and read it without building it. I did not use `pip download`, because that would run `setup.py`.

- `pyproject.toml` only asks for setuptools, wheel and pybind11 at build time.
- `setup.py` has a custom `build_ext`. If it cannot find the Eigen headers, it downloads Eigen 3.4.0 from gitlab.com during the build. That is the one network action in the build. It only happens when you build from source, so installing the prebuilt wheel avoids it.
- The only other subprocess calls in `setup.py` are compiler probes and `sysctl -n hw.ncpu`.
- There are no `.pth` files, no bundled `.so` files and no pickles in the sdist.
- The entry points are `galsim` and `galsim_download_cosmos`. The second one downloads COSMOS data only when someone runs it by hand, and I will not run it.
- In the package code, `eval`, `exec` and `pickle` appear only in documented paths that handle user-supplied strings or files (WCS and SED parsing, catalog loading, test helpers). Nothing runs at import time.

## What I ran

- Venv: `python3 -m venv ~/.cache/ih-galsim-venv`. It is throw-away and separate from the main `ih-venv`.
- Install: `pip install --only-binary=:all: galsim==2.8.5 numpy astropy`, with a clean environment (`env -i`, no secrets), `OMP_NUM_THREADS=1` and `nice -n 19`.
- Wheel or source: **wheel** (`galsim-2.8.5-cp314-cp314-macosx_14_0_arm64.whl`, 5.9 MB, sha256 `969a16e4...a02fd`). Nothing was compiled and nothing was fetched from gitlab.
- Installed: GalSim 2.8.5, numpy 2.5.5, astropy 8.0.3, LSSTDESC.Coord 1.3.1, pybind11 3.1.0, PyYAML, pyerfa, astropy-iers-data and a few small helpers.
- Install size: **141 MB** for the whole venv.
- Smoke test (`python -I`, run from outside the venv and the repo): a 64x64 image at 0.1 arcsec/px with two Sersic profiles (n=1 and n=4, half-light radius 0.3 arcsec, shifted by -0.4 and +0.4 arcsec, so 0.8 arcsec apart), convolved with a Gaussian PSF of FWHM 0.14 arcsec, plus Gaussian noise (sigma 2).
- Result: it finished in about 0.4 s of CPU time (5.5 s wall, mostly startup). The peaks were at (y=32, x=35) with value 512 and at (y=31, x=28) with value 299. The 7 px spacing is about 0.7 arcsec instead of 0.8, because the broad n=1 peak is shifted a little by the noise and the n=4 core. That is fine for a smoke test.

## Open points

- I did not check who the PyPI maintainers are, only the author field. The GitHub org, the version history and the matching sdist and wheel contents all look normal.
- I did not compare the sdist to the GitHub tag line by line.

## Credit line for the README Credits section

> Test objects for the injection tests are planted with GalSim 2.8.5 (GalSim Developers, BSD licence, https://github.com/GalSim-developers/GalSim; Rowe et al. 2015, Astronomy and Computing 10, 121). I do not change GalSim; I only use it to draw synthetic objects.
