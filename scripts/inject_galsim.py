"""Same injection test as inject_completeness.py, but the planted cores are GalSim Sersic galaxies, not Gaussians.

Each system is two Sersic cores (n drawn from 1, 2, 4; half-light radius 0.1 to 0.5 arcsec; flux ratio 1 to 3)
convolved with a Gaussian PSF. Separations run over 0.2 to 4 arcsec, the grid from docs/LITERATURE.md Round 13
(core separation of about 0.4 to 3.7 arcsec for 10 to 100 Myr at 300 km/s). The peak finder, the four outcome
classes (two / merged / shredded / lost), the no-injection control and the tables all come from
inject_completeness.py, I import them and do not copy them.

PSF: the default FWHM is 0.14 arcsec, the DR1 single-exposure value. The stacked mosaic is broader, about
0.18 to 0.2 arcsec, so use --psf-fwhm 0.19 if the cutouts come from the MER mosaic.
--rings adds a thin Gaussian ring around each core (off by default). Still an estimate of the right size,
not a measurement of the real MER catalogue.

GalSim is only imported inside plant_galsim_pair, so this file imports fine without it. To install it:
  python3 -m venv ~/.cache/ih-galsim-venv && ~/.cache/ih-galsim-venv/bin/pip install galsim==2.8.5 numpy scipy
(see docs/GALSIM_VET.md) and run this script with ~/.cache/ih-galsim-venv/bin/python.

Usage:
  python scripts/inject_galsim.py --npz cutouts.npz --key bg
  python scripts/inject_galsim.py --synthetic 50 --psf-fwhm 0.19 --rings
"""
from __future__ import annotations

import argparse
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import inject_completeness as ic  # noqa: E402  (peak finder, classes, tables, loaders)

PIX_ARCSEC = ic.PIX_ARCSEC
SEP_GRID = np.linspace(0.2, 4.0, 20)            # arcsec, 0.2 steps
SEP_BINS = (0.2, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0)  # arcsec edges for the table
RATIO_BINS = ic.RATIO_BINS
SERSIC_N = (1, 2, 4)
HLR_RANGE = (0.1, 0.5)                          # arcsec
DEFAULT_PSF_FWHM = 0.14                         # arcsec, single exposure. Mosaic is about 0.18 to 0.2


def need_galsim():
    """Import galsim when it is needed and say clearly where to find it if it is missing."""
    try:
        import galsim
    except ImportError as e:
        raise ImportError(
            "galsim is not installed in this Python. Use the throw-away venv: "
            "~/.cache/ih-galsim-venv/bin/python scripts/inject_galsim.py ... "
            "(see docs/GALSIM_VET.md; galsim==2.8.5, plus numpy and scipy)") from e
    return galsim


def draw_core_params(rng):
    """Random Sersic index and half-light radius (arcsec) for the two cores: ((n1, hlr1), (n2, hlr2))."""
    return tuple((int(rng.choice(SERSIC_N)), float(rng.uniform(*HLR_RANGE))) for _ in range(2))


def core_centres(sep_px, angle, centre):
    """The two true centres in pixel coordinates, ``sep_px`` apart along ``angle``, symmetric about ``centre``."""
    dx, dy = np.cos(angle) * sep_px / 2, np.sin(angle) * sep_px / 2
    return (centre[0] - dx, centre[1] - dy), (centre[0] + dx, centre[1] + dy)


def render_core(shape, centre_px, n, hlr, psf_fwhm, scale=PIX_ARCSEC):
    """One Sersic core with unit total flux, convolved with the Gaussian PSF, drawn on an array of ``shape``.

    ``centre_px`` uses the same convention as inject_completeness (pixel index, 0-based, so the middle of
    a 64 px image is 32.0).
    """
    galsim = need_galsim()
    h, w = shape
    prof = galsim.Convolve(galsim.Sersic(n, half_light_radius=hlr, flux=1.0), galsim.Gaussian(fwhm=psf_fwhm))
    # galsim's own image centre sits at index (w - 1) / 2 when counting from 0
    prof = prof.shift((centre_px[0] - (w - 1) / 2) * scale, (centre_px[1] - (h - 1) / 2) * scale)
    return prof.drawImage(nx=w, ny=h, scale=scale).array.astype(float)


def plant_galsim_pair(img, sep_px, ratio, peak_snr, angle, psf_fwhm=DEFAULT_PSF_FWHM, centre=None, noise=None,
                      params=None, ring_rng=None):
    """Add two Sersic cores to ``img``. The fainter one peaks at ``peak_snr`` noise sigmas, the brighter has ratio times its flux.

    ``params`` is ((n1, hlr1), (n2, hlr2)); core 1 is the brighter one. With ``ring_rng`` (a numpy
    Generator) a thin Gaussian ring is added around each core as well. Returns the new image, the two true
    centres and the two total core fluxes.
    """
    h, w = img.shape
    centre = centre if centre is not None else (w / 2, h / 2)
    noise = ic.robust_sigma(img) if noise is None else noise
    params = params if params is not None else ((SERSIC_N[0], 0.3), (SERSIC_N[0], 0.3))
    c1, c2 = core_centres(sep_px, angle, centre)
    stamp1 = render_core(img.shape, c1, *params[0], psf_fwhm)
    stamp2 = render_core(img.shape, c2, *params[1], psf_fwhm)
    flux2 = peak_snr * noise / stamp2.max()      # the fainter core sets the scale
    flux1 = ratio * flux2
    out = img + flux1 * stamp1 + flux2 * stamp2
    if ring_rng is not None:
        for c, f in ((c1, flux1), (c2, flux2)):
            out = plant_core_ring(out, c, f, params[0][1] if c is c1 else params[1][1], ring_rng)
    return out, (c1, c2), (flux1, flux2)


def plant_core_ring(img, centre, core_flux, hlr, rng):
    """Thin Gaussian ring around one core: radius 2 to 6 half-light radii (at least 3 px), 0.1 to 0.6 of the core flux."""
    radius_px = max(rng.uniform(2, 6) * hlr / PIX_ARCSEC, 3.0)
    return ic.add_ring(img, centre, radius_px, rng.uniform(0.1, 0.6) * core_flux)


def run_trials_galsim(cutouts, seps_arcsec, ratios, peak_snr=20.0, trials=5, psf_fwhm=DEFAULT_PSF_FWHM, seed=0,
                      match_px=1.5, rings=False):
    """One row per planted pair, same layout as inject_completeness: (sep_arcsec, ratio, recovered_as_two, class index)."""
    rng = np.random.default_rng(seed)
    rows = []
    for img in cutouts:
        noise = ic.robust_sigma(img)
        for _ in range(trials):
            sep, ratio, centre, angle = ic.random_system(img, rng, seps_arcsec, ratios)
            params = draw_core_params(rng)
            planted, (c1, c2), _ = plant_galsim_pair(img, sep / PIX_ARCSEC, ratio, peak_snr, angle, psf_fwhm, centre,
                                                    noise, params, rng if rings else None)
            k = ic.CLASSES.index(ic.classify_outcome(planted, c1, c2, match_px))
            rows.append((sep, ratio, float(k == 0), k))
    return np.array(rows, dtype=float).reshape(-1, 4)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--npz", help="npz with saved cutouts")
    src.add_argument("--synthetic", type=int, metavar="N", help="N pure-noise cutouts")
    ap.add_argument("--key", default="bg")
    ap.add_argument("--trials", type=int, default=5, help="planted pairs per cutout")
    ap.add_argument("--n", type=int, default=0, help="use only the first N cutouts (0 = all)")
    ap.add_argument("--peak-snr", type=float, default=20.0, help="peak height of the fainter core in noise sigmas")
    ap.add_argument("--psf-fwhm", type=float, default=DEFAULT_PSF_FWHM,
                    help="Gaussian PSF FWHM in arcsec: 0.14 single exposure (default), 0.18-0.2 mosaic")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--match-px", type=float, default=1.5, help="matching radius in pixels (shrinks to sep/3 for close pairs)")
    ap.add_argument("--rings", action="store_true", help="plant a thin Gaussian ring around each core")
    a = ap.parse_args(argv)
    need_galsim()  # fail early with the clear message
    cuts = ic.load_npz_cutouts(a.npz, a.key) if a.npz else ic.synthetic_cutouts(a.synthetic, seed=a.seed)
    if a.n:
        cuts = cuts[: a.n]
    ratios = np.linspace(1, 3, 9)
    rows = run_trials_galsim(cuts, SEP_GRID, ratios, a.peak_snr, a.trials, a.psf_fwhm, a.seed, a.match_px, a.rings)
    ctl = ic.run_control(cuts, SEP_GRID, ratios, a.trials, a.seed, a.match_px)
    frac, count = ic.recovery_table(rows, SEP_BINS, RATIO_BINS)
    print(f"GalSim Sersic cores (n in {SERSIC_N}, hlr {HLR_RANGE[0]}-{HLR_RANGE[1]} arcsec), PSF FWHM {a.psf_fwhm:g} arcsec, "
          f"matching radius {a.match_px:g} px, rings {'on' if a.rings else 'off'}")
    print(f"{len(cuts)} cutouts, {len(rows)} planted pairs, overall recovered {rows[:, 2].mean():.2f}")
    print(ic.format_table(frac, count, SEP_BINS, RATIO_BINS))
    print(ic.format_class_table(ic.class_table(rows, SEP_BINS, RATIO_BINS), count, SEP_BINS, RATIO_BINS))
    print(ic.format_control(ctl))


if __name__ == "__main__":
    main()
