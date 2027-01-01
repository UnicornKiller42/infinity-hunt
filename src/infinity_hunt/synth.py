"""Synthetic figure-eight (Infinity-galaxy-like) collisions.

Each core is a Sersic bulge plus a thin Gaussian ring. Two such cores are
placed ``separation`` pixels apart; an optional point source (the gap quasar)
sits between them. Output is a float image and a label dict with the true
geometry so recall can be measured as a function of the parameters.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict

import numpy as np


@dataclass
class EightParams:
    cx: float
    cy: float
    separation: float      # px between cores
    angle: float           # rad, orientation of the core-core axis
    ring_radius: float     # px
    ring_width: float      # px (sigma)
    bulge_re: float        # px effective radius
    flux: float = 1.0
    ring_frac: float = 0.6  # fraction of core flux in ring
    gap_agn_flux: float = 0.0
    gap_offset: float = 0.0  # fraction of separation from midpoint along axis, in [-0.5, 0.5]
    flux_ratio: float = 1.0  # flux of the second core over the first; ``flux`` stays the mean per core


def core_centres(p: EightParams) -> tuple[tuple[float, float], tuple[float, float]]:
    dx, dy = np.cos(p.angle) * p.separation / 2, np.sin(p.angle) * p.separation / 2
    return (p.cx - dx, p.cy - dy), (p.cx + dx, p.cy + dy)


def gap_position(p: EightParams) -> tuple[float, float]:
    ux, uy = np.cos(p.angle), np.sin(p.angle)
    return p.cx + ux * p.gap_offset * p.separation, p.cy + uy * p.gap_offset * p.separation


def _sersic(r: np.ndarray, re: float, n: float = 2.0) -> np.ndarray:
    b = 2 * n - 1 / 3
    return np.exp(-b * ((r / re) ** (1 / n) - 1))


def _bulge_binned(shape: tuple[int, int], x0: float, y0: float, re: float, psf_sigma: float,
                  n: int) -> np.ndarray:
    """One bulge of unit flux, rendered and blurred on an ``n`` times finer grid and then summed into pixels.

    Summing into pixels already widens the image by a variance of 1/12 px^2, so I take that off the
    Gaussian in quadrature.
    """
    h, w = shape
    y = (np.arange(h * n) + 0.5) / n - 0.5
    x = (np.arange(w * n) + 0.5) / n - 0.5
    bulge = _sersic(np.hypot(x[None, :] - x0, y[:, None] - y0), re)
    bulge = _blur(bulge / bulge.sum(), n * np.sqrt(max(psf_sigma**2 - 1 / 12, 0.0)))
    return bulge.reshape(h, n, w, n).sum((1, 3))


def render(shape: tuple[int, int], p: EightParams, psf_sigma: float = 1.5,
           bulge_oversample: int = 1) -> np.ndarray:
    """Noiseless image of ``p``, blurred with a Gaussian of ``psf_sigma`` pixels.

    By default I sample every component at the pixel centres. A sharp blur then leaves the peak of a core
    dependent on where it falls inside the pixel, because of the Sersic cusp. With ``bulge_oversample=n``
    above 1, I render the bulges on an ``n`` times finer grid and sum them into pixels; ring and gap source
    are sampled as before. An even ``n`` keeps every subpixel centre off the middle of a core that sits on a
    pixel centre.
    """
    if bulge_oversample < 1 or bulge_oversample != int(bulge_oversample):
        raise ValueError(f"bulge_oversample must be a whole number of at least 1, got {bulge_oversample!r}")
    n = int(bulge_oversample)
    h, w = shape
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    img = np.zeros(shape)
    fine = np.zeros(shape)  # oversampled bulges, already blurred
    scales = (2 / (1 + p.flux_ratio), 2 * p.flux_ratio / (1 + p.flux_ratio))
    for (x0, y0), scale in zip(core_centres(p), scales):
        r = np.hypot(xx - x0, yy - y0)
        if n == 1:
            bulge = _sersic(r, p.bulge_re)
            bulge /= bulge.sum()
        else:
            bulge = 0.0
            fine += p.flux * scale * (1 - p.ring_frac) * _bulge_binned(shape, x0, y0, p.bulge_re, psf_sigma, n)
        ring = np.exp(-0.5 * ((r - p.ring_radius) / p.ring_width) ** 2)
        ring /= ring.sum()
        img += p.flux * scale * ((1 - p.ring_frac) * bulge + p.ring_frac * ring)
    if p.gap_agn_flux > 0:
        gx, gy = gap_position(p)
        pt = np.exp(-0.5 * ((xx - gx) ** 2 + (yy - gy) ** 2) / psf_sigma**2)
        img += p.gap_agn_flux * pt / pt.sum()
    out = _blur(img, psf_sigma)
    return out if n == 1 else out + fine


def _blur(img: np.ndarray, sigma: float) -> np.ndarray:
    from scipy.ndimage import gaussian_filter

    return gaussian_filter(img, sigma)


def _check_ratio_range(r) -> tuple[float, float]:
    """Return (lo, hi) as floats, or raise ValueError if it is not a usable ratio range."""
    try:
        lo, hi = (float(v) for v in r)
    except (TypeError, ValueError):
        raise ValueError(f"ring_ratio_range must be two numbers, got {r!r}") from None
    if not (np.isfinite(lo) and np.isfinite(hi)) or lo <= 0 or hi < lo:
        raise ValueError(f"ring_ratio_range needs 0 < lo <= hi, got {r!r}")
    return lo, hi


def random_params(rng: np.random.Generator, shape: tuple[int, int], flux_range=(20, 200),
                  ring_frac_range=(0.6, 0.6), ring_ratio_range=None, sep_range=None,
                  core_ratio_range=None) -> EightParams:
    """Draw one random figure eight.

    By default the separation is 1.6 to 2.6 ring radii, so the rings nearly touch. With
    ``ring_ratio_range=(lo, hi)`` I draw the ratio ring radius / separation uniformly from that range
    instead, and the separation follows as ring radius over ratio. The fixed 1/2.1 used elsewhere
    sits near the middle of the range I suggest, (0.35, 0.60). The ratio is taken from the same
    generator, so a seed still gives the same image. Left at None, the output is the same as before.

    With ``sep_range=(lo, hi)`` in pixels I draw the separation uniformly from that range, independent of
    the ring radius. It takes one number from the generator like the default, so a seed keeps every other
    parameter and only the separation changes. It cannot be combined with ``ring_ratio_range``.

    With ``core_ratio_range=(lo, hi)``, ``1 <= lo <= hi``, I draw the flux ratio of the brighter to the fainter
    core uniformly from that range and pick the brighter side at random. The sum of the two cores stays
    ``2 * flux``. This takes two more numbers from the generator; left at None it takes none.
    """
    h, w = shape
    if ring_ratio_range is not None:
        lo, hi = _check_ratio_range(ring_ratio_range)
    if sep_range is not None:
        if ring_ratio_range is not None:
            raise ValueError("give sep_range or ring_ratio_range, not both")
        sep_lo, sep_hi = sep_range
        if not 0 < sep_lo <= sep_hi < np.inf:
            raise ValueError(f"sep_range needs 0 < lo <= hi, got {sep_range!r}")
    if core_ratio_range is not None:
        ratio_lo, ratio_hi = core_ratio_range
        if not 1 <= ratio_lo <= ratio_hi < np.inf:
            raise ValueError(f"core_ratio_range needs 1 <= lo <= hi, got {core_ratio_range!r}")
    ring_r = rng.uniform(4, 10)
    if sep_range is not None:
        sep = rng.uniform(sep_lo, sep_hi)
    elif ring_ratio_range is None:
        sep = rng.uniform(1.6, 2.6) * ring_r  # rings nearly touching: the figure eight
    else:
        sep = ring_r / rng.uniform(lo, hi)
    p = EightParams(
        cx=rng.uniform(0.35 * w, 0.65 * w),
        cy=rng.uniform(0.35 * h, 0.65 * h),
        separation=sep,
        angle=rng.uniform(0, np.pi),
        ring_radius=ring_r,
        ring_width=rng.uniform(0.8, 1.6),
        bulge_re=rng.uniform(1.0, 2.5),
        flux=rng.uniform(*flux_range),
        ring_frac=rng.uniform(*ring_frac_range),
    )
    if core_ratio_range is not None:
        ratio = rng.uniform(ratio_lo, ratio_hi)
        p.flux_ratio = ratio if rng.random() < 0.5 else 1 / ratio
    return p


HARD_KINDS = ("single_ring", "wide_pair", "ringless_pair")


def hard_negative_params(rng: np.random.Generator, shape: tuple[int, int], kind: str,
                         flux_range=(20, 200), core_ratio_range=None) -> EightParams:
    """Things that look a bit like a figure eight but are not one.

    single_ring: one ring galaxy (both cores on top of each other), wide_pair: two ring galaxies
    too far apart to touch, ringless_pair: two touching bulges with no rings (an ordinary merger).
    """
    p = random_params(rng, shape, flux_range, core_ratio_range=core_ratio_range)
    if kind == "single_ring":
        p.separation = 0.0
    elif kind == "wide_pair":
        p.separation = rng.uniform(3.5, 6.0) * p.ring_radius
    elif kind == "ringless_pair":
        p.ring_frac = 0.0
    else:
        raise ValueError(f"unknown hard negative kind {kind!r}")
    return p


def inject(background: np.ndarray, p: EightParams, psf_sigma: float = 1.5,
           bulge_oversample: int = 1) -> tuple[np.ndarray, dict]:
    """Add a rendered figure-eight to a real (or fake) background image."""
    out = background + render(background.shape, p, psf_sigma, bulge_oversample)
    label = asdict(p)
    if p.flux_ratio == 1.0:
        del label["flux_ratio"]  # equal cores: the label has the same keys as before
    return out, label


def make_training_set(n: int, shape=(64, 64), noise=1.0, seed=0, backgrounds=None, hard_frac=0.0,
                      flux_range=(20, 200), ring_frac_range=(0.6, 0.6), sep_range=None, psf_sigma=1.5,
                      core_ratio_range=None, bulge_oversample=1):
    """Balanced set of positives (injected) and negatives. Returns X, y, labels.

    ``flux_range`` is the flux per core of the planted ones, in units of the background noise. The default
    (20 to 200) is mostly too faint to see on real images, 100 to 1000 is detectable.
    ``ring_frac_range`` is the share of each core's flux that sits in the ring; a low lower end gives
    bright cores with a faint ring, as in the real Infinity galaxy, and so a harder test.
    ``hard_frac`` is the share of the negatives that get a hard negative (single ring, wide pair,
    ringless pair) planted into them instead of staying plain background.
    ``sep_range`` is passed to ``random_params`` for the positives only (separation in pixels, default off).
    ``psf_sigma`` is the Gaussian blur of everything I plant, in pixels. ``core_ratio_range`` is passed to
    ``random_params`` for the positives and the hard negatives (default off: equal cores).
    ``bulge_oversample`` is passed to ``render`` for everything I plant (default 1: off).
    """
    rng = np.random.default_rng(seed)
    X, y, labels = [], [], []
    for i in range(n):
        if backgrounds is not None:
            bg = backgrounds[rng.integers(len(backgrounds))].copy()
        else:
            bg = rng.normal(0, noise, shape)
        if i % 2 == 0:
            p = random_params(rng, shape, flux_range, ring_frac_range, sep_range=sep_range,
                              core_ratio_range=core_ratio_range)
            img, lab = inject(bg, p, psf_sigma, bulge_oversample)
            X.append(img), y.append(1), labels.append(lab)
        elif rng.random() < hard_frac:
            kind = HARD_KINDS[rng.integers(len(HARD_KINDS))]
            img, lab = inject(bg, hard_negative_params(rng, shape, kind, flux_range, core_ratio_range), psf_sigma,
                              bulge_oversample)
            X.append(img), y.append(0), labels.append({**lab, "hard": kind})
        else:
            X.append(bg), y.append(0), labels.append(None)
    return np.stack(X), np.array(y), labels
