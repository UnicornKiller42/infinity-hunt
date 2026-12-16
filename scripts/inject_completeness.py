"""How often would the pair catalogue step see a planted close pair on real Euclid VIS background?

Two point-like cores (Gaussian, PSF width in pixels) are planted into cutouts at separations of 0.3 to 2.0
arcsec (3 to 20 px at 0.1 arcsec per px) and flux ratios 1 to 3. A simple peak finder stands in for the real
deblender: smooth, subtract the median sky, keep local maxima above 5 sigma (sigma from the MAD). A planted
pair counts as recovered when each core has its own, different peak within a small match radius. The result
is the recovered fraction per separation bin and flux-ratio bin. It is an estimate of the right size, not a
measurement of the real MER catalogue. photutils is used for nothing here; scipy only.

Usage:
  python scripts/inject_completeness.py --tile-url URL --n-cutouts 200 --trials 5      (network, heavy)
  python scripts/inject_completeness.py --npz cutouts.npz --key bg                      (saved cutouts)
  python scripts/inject_completeness.py --synthetic 100                                 (pure noise, quick)
"""
from __future__ import annotations

import argparse

import numpy as np
from scipy.ndimage import gaussian_filter, maximum_filter

PIX_ARCSEC = 0.1
SEP_BINS = (0.3, 0.6, 1.0, 1.5, 2.0)      # arcsec edges
RATIO_BINS = (1.0, 1.5, 2.0, 3.0)         # flux ratio edges


def robust_sigma(img: np.ndarray) -> float:
    """Noise level of an image from the median absolute deviation, so bright sources hardly matter."""
    v = img[np.isfinite(img)]
    return float(1.4826 * np.median(np.abs(v - np.median(v)))) if v.size else float("nan")


def find_peaks(img: np.ndarray, smooth: float = 0.7, nsigma: float = 5.0, box: int = 3):
    """Local maxima above ``nsigma`` times the MAD noise of the smoothed image. Returns (xs, ys) arrays."""
    clean = np.where(np.isfinite(img), img, np.nanmedian(img))
    sm = gaussian_filter(clean - np.median(clean), smooth)
    thr = nsigma * robust_sigma(sm)
    ys, xs = np.nonzero((sm == maximum_filter(sm, size=box)) & (sm > thr))
    return xs.astype(float), ys.astype(float)


def gaussian_core(shape, x0: float, y0: float, amp: float, sigma: float) -> np.ndarray:
    """A circular Gaussian with peak height ``amp`` centred at (x0, y0) pixels."""
    yy, xx = np.mgrid[0 : shape[0], 0 : shape[1]]
    return amp * np.exp(-0.5 * ((xx - x0) ** 2 + (yy - y0) ** 2) / sigma**2)


def plant_pair(img, sep_px, ratio, peak_snr, angle, sigma_psf=0.8, centre=None, noise=None):
    """Add two cores to ``img``. The fainter has ``peak_snr`` noise sigmas of peak height, the brighter ratio times that.

    Returns the new image and the two true centres ((x1, y1), (x2, y2)).
    """
    h, w = img.shape
    cx, cy = centre if centre is not None else (w / 2, h / 2)
    noise = robust_sigma(img) if noise is None else noise
    dx, dy = np.cos(angle) * sep_px / 2, np.sin(angle) * sep_px / 2
    c1, c2 = (cx - dx, cy - dy), (cx + dx, cy + dy)
    amp = peak_snr * noise
    out = img + gaussian_core(img.shape, *c1, amp * ratio, sigma_psf) + gaussian_core(img.shape, *c2, amp, sigma_psf)
    return out, (c1, c2)


def recovered_as_two(img, c1, c2, match_px: float = 1.5, **peak_kw) -> bool:
    """True when the peak finder gives each true core its own peak (different peaks, both within the match radius).

    For close pairs the radius shrinks to a third of the separation so one blended peak cannot claim both cores.
    """
    xs, ys = find_peaks(img, **peak_kw)
    if xs.size < 2:
        return False
    rad = min(match_px, np.hypot(c1[0] - c2[0], c1[1] - c2[1]) / 3)
    d1, d2 = np.hypot(xs - c1[0], ys - c1[1]), np.hypot(xs - c2[0], ys - c2[1])
    i, j = int(np.argmin(d1)), int(np.argmin(d2))
    return i != j and d1[i] <= rad and d2[j] <= rad


def run_trials(cutouts, seps_arcsec, ratios, peak_snr=20.0, trials=5, sigma_psf=0.8, seed=0):
    """One row per planted pair: (sep_arcsec, ratio, recovered). Positions jitter by a sub-pixel amount."""
    rng = np.random.default_rng(seed)
    rows = []
    for img in cutouts:
        noise = robust_sigma(img)
        for _ in range(trials):
            sep, ratio = rng.choice(seps_arcsec), rng.choice(ratios)
            centre = (img.shape[1] / 2 + rng.uniform(-1, 1), img.shape[0] / 2 + rng.uniform(-1, 1))
            planted, (c1, c2) = plant_pair(img, sep / PIX_ARCSEC, ratio, peak_snr, rng.uniform(0, np.pi),
                                           sigma_psf, centre, noise)
            rows.append((sep, ratio, recovered_as_two(planted, c1, c2)))
    return np.array(rows, dtype=float).reshape(-1, 3)


def recovery_table(rows, sep_bins=SEP_BINS, ratio_bins=RATIO_BINS):
    """Recovered fraction and count per (separation bin, flux-ratio bin) as two arrays (frac, n); NaN where empty."""
    nsep, nrat = len(sep_bins) - 1, len(ratio_bins) - 1
    frac, count = np.full((nsep, nrat), np.nan), np.zeros((nsep, nrat), int)
    for a in range(nsep):
        for b in range(nrat):
            last_s, last_r = a == nsep - 1, b == nrat - 1
            m = ((rows[:, 0] >= sep_bins[a]) & ((rows[:, 0] <= sep_bins[a + 1]) if last_s else (rows[:, 0] < sep_bins[a + 1]))
                 & (rows[:, 1] >= ratio_bins[b]) & ((rows[:, 1] <= ratio_bins[b + 1]) if last_r else (rows[:, 1] < ratio_bins[b + 1])))
            count[a, b] = m.sum()
            if m.any():
                frac[a, b] = rows[m, 2].mean()
    return frac, count


def format_table(frac, count, sep_bins=SEP_BINS, ratio_bins=RATIO_BINS) -> str:
    """Plain text table: rows are separations in arcsec, columns flux-ratio bins, cells fraction (n)."""
    head = "sep \\ ratio  " + "  ".join(f"{ratio_bins[b]:g}-{ratio_bins[b + 1]:g}".rjust(10) for b in range(len(ratio_bins) - 1))
    lines = [head]
    for a in range(len(sep_bins) - 1):
        cells = ["      -   " if count[a, b] == 0 else f"{frac[a, b]:.2f} ({count[a, b]})".rjust(10) for b in range(frac.shape[1])]
        lines.append(f"{sep_bins[a]:g}-{sep_bins[a + 1]:g}\"".ljust(13) + "  ".join(cells))
    return "\n".join(lines)


def usable(img, max_bad: float = 0.05) -> bool:
    """A cutout is usable when almost all pixels are finite and non-zero (no mosaic edge or gap)."""
    return bool(np.mean(~np.isfinite(img) | (img == 0)) < max_bad)


def load_real_cutouts(url: str, n: int, size: int = 64, seed: int = 0):
    """Plain background cutouts from one tile over HTTP (heavy: many small range requests)."""
    from infinity_hunt.fastcut import fast_cutouts, random_sky_positions

    got = fast_cutouts(url, random_sky_positions(url, n + n // 3, size, seed), size)
    return [c[0] for c in got if c is not None and usable(c[0])][:n]


def load_npz_cutouts(path: str, key: str = "bg"):
    """Cutouts saved by scan_dr1.py collect (array ``key`` of shape (n, h, w))."""
    return [c for c in np.load(path)[key] if usable(c)]


def synthetic_cutouts(n: int, size: int = 64, seed: int = 0):
    """Unit-variance Gaussian noise images, for a quick offline self-test."""
    rng = np.random.default_rng(seed)
    return [rng.normal(0, 1, (size, size)) for _ in range(n)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--tile-url", help="VIS mosaic URL (network, heavy)")
    src.add_argument("--npz", help="npz with saved cutouts")
    src.add_argument("--synthetic", type=int, metavar="N", help="N pure-noise cutouts")
    ap.add_argument("--key", default="bg")
    ap.add_argument("--n-cutouts", type=int, default=100)
    ap.add_argument("--trials", type=int, default=5, help="planted pairs per cutout")
    ap.add_argument("--peak-snr", type=float, default=20.0, help="peak height of the fainter core in noise sigmas")
    ap.add_argument("--psf-sigma", type=float, default=0.8, help="PSF sigma in pixels")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args(argv)
    if a.tile_url:
        cuts = load_real_cutouts(a.tile_url, a.n_cutouts, seed=a.seed)
    elif a.npz:
        cuts = load_npz_cutouts(a.npz, a.key)
    else:
        cuts = synthetic_cutouts(a.synthetic, seed=a.seed)
    rows = run_trials(cuts, np.linspace(0.3, 2.0, 18), np.linspace(1, 3, 9), a.peak_snr, a.trials, a.psf_sigma, a.seed)
    frac, count = recovery_table(rows)
    print(f"{len(cuts)} cutouts, {len(rows)} planted pairs, overall recovered {rows[:, 2].mean():.2f}")
    print(format_table(frac, count))


if __name__ == "__main__":
    main()
