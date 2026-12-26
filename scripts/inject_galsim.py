"""Same injection test as inject_completeness.py, but the planted cores are GalSim Sersic galaxies, not Gaussians.

Each system is two Sersic cores (n drawn from 1, 2, 4; half-light radius 0.1 to 0.5 arcsec; flux ratio 1 to 3)
convolved with a Gaussian PSF. Separations run over 0.2 to 4 arcsec, the grid from docs/LITERATURE.md Round 13
(core separation of about 0.4 to 3.7 arcsec for 10 to 100 Myr at 300 km/s). The peak finder, the four outcome
classes (two / merged / shredded / lost), the no-injection control and the tables all come from
inject_completeness.py, I import them and do not copy them.

PSF: the default FWHM is 0.14 arcsec (1.4 px at 0.1 arcsec per pixel), the DR1 VIS median FWHM_IMAGE, a Gaussian-fit
width. The source does not say whether it comes from single frames or stacks. The MER mosaic is broader, about
0.18 to 0.2 arcsec, so use --psf-fwhm 0.2 if the cutouts come from the mosaic.
--psf-fwhm is the width as measured on the image, pixel included, so the model is only sampled at the pixel centres
and not integrated over the pixel a second time.
--rings adds a thin Gaussian ring around each core (off by default). Still an estimate of the right size,
not a measurement of the real MER catalogue.
The peak finder is a proxy for MER, not MER itself.
--sersic-n, --hlr-range, --ratio-max, --ring-width-px, --ring-sep-frac and --psf-fwhm change one planted-object
setting each; the defaults are the numbers above. --realistic sets them all to the round 71 values in one go
(n in 1 and 2, hlr 0.05 to 0.15 arcsec, flux ratio 1 to 1.5, ring radius 0.4 of the separation, ring width 2 px,
PSF 0.16 arcsec). A flag I give explicitly wins over the preset.

--core-flux-ujy with --magzero sets the faint core by total flux and not by peak signal to noise: F uJy is
F * 10**((magzero - 23.9) / 2.5) image units, and the brighter core is ratio times that. Both must be given, there is
no default zero point. The MER catalogue cut is on PSF flux, so a total flux at that cut is a faint-side bound.

GalSim is only imported inside plant_galsim_pair, so this file imports fine without it. To install it:
  python3 -m venv ~/.cache/ih-galsim-venv && ~/.cache/ih-galsim-venv/bin/pip install galsim==2.8.5 numpy scipy
(see docs/GALSIM_VET.md) and run this script with ~/.cache/ih-galsim-venv/bin/python.

Usage:
  python scripts/inject_galsim.py --npz cutouts.npz --key bg
  python scripts/inject_galsim.py --npz tiles_dir --max-tiles 70 --n 745
  python scripts/inject_galsim.py --synthetic 50 --psf-fwhm 0.2 --rings
  python scripts/inject_galsim.py --synthetic 50 --match-hlr-frac 0.5 --save-detections det.npz
"""
from __future__ import annotations

import argparse
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import inject_completeness as ic  # noqa: E402  (peak finder, classes, tables, loaders)

PIX_ARCSEC = ic.PIX_ARCSEC
SEP_GRID = np.round(np.linspace(0.2, 4.0, 20), 6)  # arcsec, 0.2 steps; rounded so 2.0 is exactly 2.0 and lands in the 2.0-3.0 bin
SEP_BINS = (0.2, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0)  # arcsec edges for the table
RATIO_BINS = ic.RATIO_BINS
SERSIC_N = (1, 2, 4)
HLR_RANGE = (0.1, 0.5)                          # arcsec
PAIR_WINDOW = (0.3, 2.0)                        # arcsec, the pair window of docs/INJECTION_PLAN.md, both ends included
DEFAULT_PSF_FWHM = 0.14                         # arcsec (not px). DR1 VIS median FWHM_IMAGE, frames or stacks unstated. Mosaic is about 0.18 to 0.2


# The round 71 numbers for --realistic: the two Infinity nuclei are n about 1.2, hlr 0.05 to 0.11 arcsec, flux ratio 1.2,
# the ring radius is about 0.4 of the core separation, and 0.16 arcsec is the Q1 VIS single-frame FWHM.
REALISTIC = dict(sersic_n=(1, 2), hlr_range=(0.05, 0.15), ratio_max=1.5, ring_sep_frac=0.4, ring_width_px=2.0,
                 psf_fwhm=0.16)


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


def draw_core_params(rng, sersic_n=SERSIC_N, hlr_range=HLR_RANGE):
    """Random Sersic index and half-light radius (arcsec) for the two cores: ((n1, hlr1), (n2, hlr2))."""
    return tuple((int(rng.choice(sersic_n)), float(rng.uniform(*hlr_range))) for _ in range(2))


def core_centres(sep_px, angle, centre):
    """The two true centres in pixel coordinates, ``sep_px`` apart along ``angle``, symmetric about ``centre``."""
    dx, dy = np.cos(angle) * sep_px / 2, np.sin(angle) * sep_px / 2
    return (centre[0] - dx, centre[1] - dy), (centre[0] + dx, centre[1] + dy)


def render_core(shape, centre_px, n, hlr, psf_fwhm, scale=PIX_ARCSEC):
    """One Sersic core with unit total flux, convolved with the Gaussian PSF, drawn on an array of ``shape``.

    ``centre_px`` uses the same convention as inject_completeness (pixel index, 0-based, so the middle of
    a 64 px image is 32.0). ``psf_fwhm`` is a width measured on an image, so it already holds the pixel:
    method="no_pixel" samples at the pixel centres instead of convolving with the pixel again.
    """
    galsim = need_galsim()
    h, w = shape
    prof = galsim.Convolve(galsim.Sersic(n, half_light_radius=hlr, flux=1.0), galsim.Gaussian(fwhm=psf_fwhm))
    # galsim's own image centre sits at index (w - 1) / 2 when counting from 0
    prof = prof.shift((centre_px[0] - (w - 1) / 2) * scale, (centre_px[1] - (h - 1) / 2) * scale)
    return prof.drawImage(nx=w, ny=h, scale=scale, method="no_pixel").array.astype(float)


def ujy_to_image_units(flux_ujy, magzero):
    """Total flux in uJy to image units, for an image with AB zero point ``magzero`` (23.9 is the zero point of 1 uJy)."""
    return flux_ujy * 10 ** ((magzero - 23.9) / 2.5)


def plant_galsim_pair(img, sep_px, ratio, peak_snr, angle, psf_fwhm=DEFAULT_PSF_FWHM, centre=None, noise=None,
                      params=None, ring_rng=None, ring_sep_frac=0.0, ring_width_px=None, core_flux=None):
    """Add two Sersic cores to ``img``. The fainter one peaks at ``peak_snr`` noise sigmas, the brighter has ratio times its flux.

    ``params`` is ((n1, hlr1), (n2, hlr2)); core 1 is the brighter one in total flux. ``ratio`` is a FLUX ratio
    (flux1 / flux2); only core 2 is normalised to ``peak_snr``, so core 1 can be fainter in PEAK height when
    it is more extended (large hlr, low n). With ``ring_rng`` (a numpy
    Generator) a thin Gaussian ring is added around each core as well. ``ring_sep_frac`` > 0 sets the ring radius to
    that fraction of the separation and ``ring_width_px`` sets the ring sigma; the defaults keep the old rings.
    ``core_flux`` (total flux of the fainter core in image units) replaces the ``peak_snr`` scaling. Returns the new image, the two true
    centres and the two total core fluxes.
    """
    h, w = img.shape
    centre = centre if centre is not None else (w / 2, h / 2)
    noise = ic.robust_sigma(img) if noise is None else noise
    params = params if params is not None else ((SERSIC_N[0], 0.3), (SERSIC_N[0], 0.3))
    c1, c2 = core_centres(sep_px, angle, centre)
    stamp1 = render_core(img.shape, c1, *params[0], psf_fwhm)
    stamp2 = render_core(img.shape, c2, *params[1], psf_fwhm)
    # the fainter core sets the scale: a given total flux, else its peak height
    flux2 = peak_snr * noise / stamp2.max() if core_flux is None else core_flux
    flux1 = ratio * flux2
    out = img + flux1 * stamp1 + flux2 * stamp2
    if ring_rng is not None:
        for idx, (c, f) in enumerate(((c1, flux1), (c2, flux2))):   # by index, never by identity
            if ring_sep_frac > 0 or ring_width_px is not None:
                out = plant_core_ring(out, c, f, params[idx][1], ring_rng, sep_px, ring_sep_frac, ring_width_px)
            else:
                out = plant_core_ring(out, c, f, params[idx][1], ring_rng)
    return out, (c1, c2), (flux1, flux2)


def plant_core_ring(img, centre, core_flux, hlr, rng, sep_px=None, sep_frac=0.0, width_px=None):
    """Thin Gaussian ring around one core: radius 2 to 6 half-light radii (at least 3 px), 0.1 to 0.6 of the core flux.

    With ``sep_frac`` > 0 the radius is ``sep_frac`` times the core separation ``sep_px`` instead (still at least 3 px),
    and the half-light radius is not used. ``width_px`` is the ring sigma, None keeps the old width.
    """
    if sep_frac > 0 and sep_px is not None:
        radius_px = max(sep_frac * sep_px, 3.0)
    else:
        radius_px = max(rng.uniform(2, 6) * hlr / PIX_ARCSEC, 3.0)
    return add_ring_cropped(img, centre, radius_px, rng.uniform(0.1, 0.6) * core_flux, width_px)


def add_ring_cropped(img, centre, radius_px, flux, width_px=None):
    """Thin Gaussian ring of total flux ``flux`` over the FULL ring, normalised analytically (2*pi*r*sigma*sqrt(2*pi)).

    inject_completeness.add_ring normalises by the sum over in-image pixels, so a ring cut off by the image edge
    would get all its flux squeezed into the visible part and look brighter. Here only the part that really lies
    inside the image is added, so a half-cropped ring adds about half the flux.
    """
    width_px = ic.RING_WIDTH_PX if width_px is None else width_px
    yy, xx = np.mgrid[0 : img.shape[0], 0 : img.shape[1]]
    r = np.hypot(xx - centre[0], yy - centre[1])
    ring = np.exp(-0.5 * ((r - radius_px) / width_px) ** 2)
    return img + flux * ring / (2 * np.pi * radius_px * width_px * np.sqrt(2 * np.pi))


def classify_outcome_two_reach(img, c1, c2, base_px, two_px, **peak_kw):
    """Like ic.classify_outcome, but 'shredded'/'lost' use ``base_px`` and only the two-peak match uses ``two_px``.

    Scaling the reach of the shredded count with the size rule would swallow a clean pair's own wings and
    call it shredded; the size rule belongs to the match only.
    """
    n = ic.peaks_near_system(img, c1, c2, base_px, **peak_kw)
    if n == 0:
        return "lost"
    if ic.recovered_as_two(img, c1, c2, two_px, **peak_kw):
        return "two"
    return "shredded" if n >= 3 else "merged"


def effective_match_px(match_px, hlr1, hlr2, hlr_frac=0.0, scale=PIX_ARCSEC):
    """Match radius in pixels: ``match_px``, or with ``hlr_frac`` > 0 the larger of it and hlr_frac * (hlr1 + hlr2) (arcsec).

    ``hlr_frac`` = 0 returns ``match_px`` unchanged (the old rule). recovered_as_two still shrinks the radius to
    sep/3 for close pairs, so the size-scaled rule only widens the radius where the pair is wide enough.
    """
    return max(float(match_px), hlr_frac * (hlr1 + hlr2) / scale)


def scaled_separation(sep_arcsec, hlr1, hlr2, psf_fwhm):
    """Separation divided by (hlr1 + hlr2 + PSF FWHM), all in arcsec (the size-based resolved axis, R14.1)."""
    return sep_arcsec / (hlr1 + hlr2 + psf_fwhm)


def recovery_including_fragments(rows, sep_bins=SEP_BINS):
    """Per separation bin: (clean, with_fragments, n). clean = class 'two'; with_fragments = 'two' or 'shredded'.

    The peak finder has no PARENT_ID, so 'shredded' (3+ peaks near the pair, cores not both matched) cannot be split into
    re-mergeable and not; with_fragments is therefore an upper bound on Urbano-style recovery.
    NaN where a bin is empty.
    """
    out = []
    k, sep = rows[:, 3], rows[:, 0]
    for a in range(len(sep_bins) - 1):
        last = a == len(sep_bins) - 2
        m = (sep >= sep_bins[a]) & ((sep <= sep_bins[a + 1]) if last else (sep < sep_bins[a + 1]))
        n = int(m.sum())
        out.append((np.mean(k[m] == 0) if n else np.nan, np.mean((k[m] == 0) | (k[m] == 2)) if n else np.nan, n))
    return out


def format_recovered_summary(rows, seps=SEP_GRID, window=PAIR_WINDOW) -> str:
    """The recovered share over all planted separations and over the pair window alone, each with its range."""
    m = (rows[:, 0] >= window[0]) & (rows[:, 0] <= window[1])
    inside = f"{rows[m, 2].mean():.2f}" if m.any() else "-"
    return (f"overall recovered {rows[:, 2].mean():.2f} (separations {min(seps):g} to {max(seps):g} arcsec)\n"
            f"recovered at separations {window[0]:g} to {window[1]:g} arcsec: {inside} ({int(m.sum())} pairs)")


def format_extra_table(rows, scaled, sep_bins=SEP_BINS) -> str:
    """Per separation bin: n, clean recovery, recovery including fragments, mean sep/(hlr1+hlr2+PSF FWHM)."""
    scaled = np.asarray(scaled, float)
    lines = ["sep bin     n   clean  +fragments(upper bound)  mean sep/(hlr1+hlr2+FWHM)"]
    for a, (clean, frag, n) in enumerate(recovery_including_fragments(rows, sep_bins)):
        last = a == len(sep_bins) - 2
        m = (rows[:, 0] >= sep_bins[a]) & ((rows[:, 0] <= sep_bins[a + 1]) if last else (rows[:, 0] < sep_bins[a + 1]))
        sc = f"{scaled[m].mean():.2f}" if n and scaled.size == len(rows) else "-"
        cl, fr = (f"{clean:.2f}", f"{frag:.2f}") if n else ("-", "-")
        lines.append(f"{sep_bins[a]:g}-{sep_bins[a + 1]:g}\"".ljust(11) + f"{n:<5d}{cl:>5}{fr:>14}{sc:>27}")
    return "\n".join(lines)


def match_rule_text(match_px, hlr_frac):
    """One-line statement of the matching rule for the output header."""
    if hlr_frac > 0:
        return (f"radius = max({match_px:g} px, {hlr_frac:g} * (hlr1 + hlr2)), shrunk to sep/3 for close pairs")
    return f"radius = {match_px:g} px, shrunk to sep/3 for close pairs"


def save_detections(path, det, per_trial=None):
    """Write every detection to an npz and return the path actually written (np.savez appends .npz).

    ``det`` is a list of (trial_id, x, y, peak) arrays-or-scalars per trial. ``per_trial`` (optional dict of
    arrays, one entry per trial, indexed by trial id) is saved alongside: c1, c2, hlr, n, ratio, radius.
    """
    path = str(path)
    if not path.endswith(".npz"):
        path += ".npz"
    cols = [np.concatenate([np.atleast_1d(np.asarray(d[i], float)) for d in det]) if det else np.zeros(0) for i in range(4)]
    np.savez(path, trial=cols[0].astype(int), x=cols[1], y=cols[2], peak=cols[3], **(per_trial or {}))
    return path


def per_trial_arrays(extras):
    """Stack the ``extras`` collected by run_trials_galsim into c1, c2, hlr, n, ratio, radius arrays (one row per trial)."""
    return dict(c1=np.array([e[2] for e in extras], float).reshape(-1, 2), c2=np.array([e[3] for e in extras], float).reshape(-1, 2),
                hlr=np.array([e[4] for e in extras], float).reshape(-1, 2), n=np.array([e[5] for e in extras], int).reshape(-1, 2),
                ratio=np.array([e[6] for e in extras], float), radius=np.array([e[1] for e in extras], float))


def load_cutouts(path, key="bg", max_tiles=0, n=0):
    """Cutouts from one npz file, or from a directory of tile files as scan_dr1.py collect writes them.

    Tile files are read in name order. ``max_tiles`` reads at most that many, ``n`` keeps the first n cutouts and
    stops reading once it has them (0 = no limit for both). Returns (cutouts, tile files read, tile files found);
    a single file counts as 0 read and 0 found.
    """
    path = pathlib.Path(path)
    if not path.is_dir():
        cuts = ic.load_npz_cutouts(path, key)
        return (cuts[:n] if n else cuts), 0, 0
    files = sorted(path.glob("*.npz"))
    if not files:
        raise ValueError(f"no .npz tile files in {path}")
    cuts, read = [], 0
    for f in files[: max_tiles or None]:
        cuts += ic.load_npz_cutouts(f, key)
        read += 1
        if n and len(cuts) >= n:
            break
    if not cuts:
        raise ValueError(f"no usable cutouts under key {key!r} in {read} tile files of {path}")
    return (cuts[:n] if n else cuts), read, len(files)


def run_trials_galsim(cutouts, seps_arcsec, ratios, peak_snr=20.0, trials=5, psf_fwhm=DEFAULT_PSF_FWHM, seed=0,
                      match_px=1.5, rings=False, match_hlr_frac=0.0, extras=None, detections=None,
                      sersic_n=SERSIC_N, hlr_range=HLR_RANGE, ring_sep_frac=0.0, ring_width_px=None,
                      core_flux=None):
    """One row per planted pair, same layout as inject_completeness: (sep_arcsec, ratio, recovered_as_two, class index).

    Optional collectors (default None = off, rows unchanged): ``extras`` gets per trial a tuple
    (scaled separation, effective match radius px, c1, c2, (hlr1, hlr2), (n1, n2), ratio); ``detections`` gets (trial ids, xs, ys, peak values), the trial id being the row index.
    """
    rng = np.random.default_rng(seed)
    rows = []
    for img in cutouts:
        noise = ic.robust_sigma(img)
        for _ in range(trials):
            sep, ratio, centre, angle = ic.random_system(img, rng, seps_arcsec, ratios)
            params = draw_core_params(rng, sersic_n, hlr_range)
            planted, (c1, c2), _ = plant_galsim_pair(img, sep / PIX_ARCSEC, ratio, peak_snr, angle, psf_fwhm, centre,
                                                    noise, params, rng if rings else None, ring_sep_frac, ring_width_px,
                                                    core_flux)
            rad = effective_match_px(match_px, params[0][1], params[1][1], match_hlr_frac)
            k = ic.CLASSES.index(classify_outcome_two_reach(planted, c1, c2, match_px, rad))
            rows.append((sep, ratio, float(k == 0), k))
            if extras is not None:
                extras.append((scaled_separation(sep, params[0][1], params[1][1], psf_fwhm), rad, c1, c2,
                               (params[0][1], params[1][1]), (params[0][0], params[1][0]), ratio))
            if detections is not None:
                xs, ys = ic.find_peaks(planted)
                detections.append((np.full(xs.shape, len(rows) - 1), xs, ys,
                                   planted[ys.astype(int), xs.astype(int)]))
    return np.array(rows, dtype=float).reshape(-1, 4)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--npz", help="npz with saved cutouts, or a directory of scan_dr1.py collect tile files")
    src.add_argument("--synthetic", type=int, metavar="N", help="N pure-noise cutouts")
    ap.add_argument("--key", default="bg")
    ap.add_argument("--trials", type=int, default=5, help="planted pairs per cutout")
    ap.add_argument("--n", type=int, default=0, help="use only the first N cutouts (0 = all)")
    ap.add_argument("--max-tiles", type=int, default=0,
                    help="with a directory: read only the first N tile files in name order (0 = all)")
    ap.add_argument("--peak-snr", type=float, default=20.0, help="peak height of the fainter core in noise sigmas (not used with --core-flux-ujy)")
    ap.add_argument("--core-flux-ujy", type=float, default=None, metavar="UJY",
                    help="total flux of the fainter core in uJy, replaces --peak-snr; needs --magzero")
    ap.add_argument("--magzero", type=float, default=None,
                    help="AB zero point of the cutouts (MAGZERO header), needs --core-flux-ujy; no default")
    ap.add_argument("--psf-fwhm", type=float, default=None,
                    help="Gaussian PSF FWHM in arcsec: as measured on the image, pixel included: 0.14 DR1 VIS median FWHM_IMAGE (default), 0.18-0.2 mosaic")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--match-px", type=float, default=1.5, help="matching radius in pixels (shrinks to sep/3 for close pairs)")
    ap.add_argument("--rings", action="store_true", help="plant a thin Gaussian ring around each core")
    ap.add_argument("--match-hlr-frac", type=float, default=0.0,
                    help="size-scaled match radius: max(match-px, FRAC * (hlr1 + hlr2)); 0 = off (default, old rule)")
    ap.add_argument("--save-detections", metavar="PATH", help="write every detection (trial, x, y, peak) plus per-trial c1, c2, hlr, n, ratio, radius to this npz")
    ap.add_argument("--sersic-n", type=int, nargs="+", default=None, metavar="N",
                    help=f"Sersic indices the cores are drawn from (default {' '.join(map(str, SERSIC_N))})")
    ap.add_argument("--hlr-range", type=float, nargs=2, default=None, metavar=("MIN", "MAX"),
                    help=f"core half-light radius range in arcsec (default {HLR_RANGE[0]:g} {HLR_RANGE[1]:g})")
    ap.add_argument("--ratio-max", type=float, default=None,
                    help="largest flux ratio of the pair, the grid runs from 1 to this in 9 steps (default 3)")
    ap.add_argument("--ring-width-px", type=float, default=None,
                    help=f"ring sigma in pixels, only with --rings (default {ic.RING_WIDTH_PX:g})")
    ap.add_argument("--ring-sep-frac", type=float, default=None,
                    help="ring radius as this fraction of the core separation, only with --rings (default 0 = 2 to 6 half-light radii)")
    ap.add_argument("--realistic", action="store_true",
                    help="preset from round 71: n 1 and 2, hlr 0.05-0.15, flux ratio 1-1.5, ring radius 0.4 of the separation, "
                         "ring width 2 px, PSF 0.16; flags I give explicitly still win")
    a = ap.parse_args(argv)

    def pick(value, key, default):
        """The explicit flag, else the --realistic value, else the old default."""
        return value if value is not None else (REALISTIC[key] if a.realistic else default)

    sersic_n = tuple(pick(a.sersic_n, "sersic_n", SERSIC_N))
    hlr_range = tuple(pick(a.hlr_range, "hlr_range", HLR_RANGE))
    ratio_max = pick(a.ratio_max, "ratio_max", 3.0)
    ring_width = pick(a.ring_width_px, "ring_width_px", None)
    ring_sep_frac = pick(a.ring_sep_frac, "ring_sep_frac", 0.0)
    psf_fwhm = pick(a.psf_fwhm, "psf_fwhm", DEFAULT_PSF_FWHM)
    if ratio_max < 1 or hlr_range[0] > hlr_range[1] or hlr_range[0] <= 0:
        ap.error("need --ratio-max >= 1 and 0 < hlr min <= hlr max")
    core_flux = None
    if (a.core_flux_ujy is None) != (a.magzero is None):
        ap.error("--core-flux-ujy and --magzero must be given together")
    if a.core_flux_ujy is not None:
        if not (np.isfinite(a.core_flux_ujy) and a.core_flux_ujy > 0 and np.isfinite(a.magzero)):
            ap.error("need --core-flux-ujy > 0 and a finite --magzero")
        core_flux = ujy_to_image_units(a.core_flux_ujy, a.magzero)
    if a.max_tiles < 0:
        ap.error("--max-tiles must be 0 or more")
    if a.max_tiles and not (a.npz and pathlib.Path(a.npz).is_dir()):
        ap.error("--max-tiles needs --npz with a directory")
    need_galsim()  # fail early with the clear message
    if a.npz:
        cuts, read, found = load_cutouts(a.npz, a.key, a.max_tiles, a.n)
    else:
        cuts, read, found = ic.synthetic_cutouts(a.synthetic, seed=a.seed), 0, 0
        cuts = cuts[: a.n] if a.n else cuts
    ratios = np.linspace(1, ratio_max, 9)
    extras, det = [], ([] if a.save_detections else None)
    rows = run_trials_galsim(cuts, SEP_GRID, ratios, a.peak_snr, a.trials, psf_fwhm, a.seed, a.match_px, a.rings,
                             a.match_hlr_frac, extras, det, sersic_n, hlr_range, ring_sep_frac, ring_width,
                             core_flux=core_flux)
    # control: plants nothing, so it has no sizes; with the size rule use the mean radius of the planted trials
    ctl_px = float(np.mean([e[1] for e in extras])) if extras and a.match_hlr_frac > 0 else a.match_px
    ctl = ic.run_control(cuts, SEP_GRID, ratios, a.trials, a.seed, ctl_px)
    frac, count = ic.recovery_table(rows, SEP_BINS, RATIO_BINS)
    print(f"GalSim Sersic cores (n in {sersic_n}, hlr {hlr_range[0]}-{hlr_range[1]} arcsec), PSF FWHM {psf_fwhm:g} arcsec, "
          f"rings {'on' if a.rings else 'off'}")
    print(f"matching rule: {match_rule_text(a.match_px, a.match_hlr_frac)}; peak finder is a proxy for MER, not MER itself")
    if core_flux is not None:
        print(f"faint core total flux {a.core_flux_ujy:g} uJy at MAGZERO {a.magzero:g} = {core_flux:.4g} image units, "
              f"brighter core ratio times that")
    if found:
        print(f"read {read} of {found} tile files in {a.npz} (name order)")
    print(f"{len(cuts)} cutouts, {len(rows)} planted pairs")
    print(format_recovered_summary(rows))
    print(ic.format_table(frac, count, SEP_BINS, RATIO_BINS))
    print(ic.format_class_table(ic.class_table(rows, SEP_BINS, RATIO_BINS), count, SEP_BINS, RATIO_BINS))
    print(format_extra_table(rows, [e[0] for e in extras], SEP_BINS))
    print(ic.format_control(ctl))
    print(f"control: real source within match radius ({ctl_px:.2f} px) of a planted core position in "
          f"{100 * ctl['any_match']:.1f}% of trials")
    if a.match_hlr_frac > 0:
        print("control note: with the size rule on, the control uses the mean effective radius of the planted trials, "
              "so it is only approximate (the control plants nothing and has no sizes)")
    if a.save_detections:
        written = save_detections(a.save_detections, det, per_trial_arrays(extras))
        print(f"detections written to {written}")


if __name__ == "__main__":
    main()
