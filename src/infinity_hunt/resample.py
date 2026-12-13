"""Show a deep, sharp image of a galaxy the way Euclid VIS would see it."""
from __future__ import annotations

import numpy as np
from scipy.ndimage import gaussian_filter, zoom


def euclid_view(img: np.ndarray, pix_in: float, total_flux: float, size: int = 64, pix_out: float = 0.1,
                psf_fwhm: float = 0.16, noise: float = 1.0, rng: np.random.Generator | None = None) -> np.ndarray:
    """Resample ``img`` (pixel scale ``pix_in`` arcsec) to ``pix_out``, blur to the VIS PSF and add noise.

    The background is taken out first and the flux above it is scaled to ``total_flux`` in units of the
    noise (the same units the planted systems use). The galaxy is cut to a ``size`` square around the
    brightest pixel of the smoothed image. Returns the image with unit-variance-ish noise, ready for the net.
    """
    rng = rng or np.random.default_rng(0)
    d = np.nan_to_num(np.asarray(img, dtype=float))
    d = d - np.median(d)
    sigma_in = psf_fwhm / 2.355 / pix_in  # the input is much sharper than VIS, so only the VIS PSF is applied
    d = gaussian_filter(d, sigma_in)
    d = zoom(d, pix_in / pix_out, order=1)
    d = np.clip(d, 0, None)
    d = d * (total_flux / d.sum())
    h, w = d.shape
    yy, xx = np.unravel_index(np.argmax(gaussian_filter(d, 2)), d.shape)
    out = np.zeros((size, size))
    y0, x0 = yy - size // 2, xx - size // 2
    ys, xs = max(0, y0), max(0, x0)
    ye, xe = min(h, y0 + size), min(w, x0 + size)
    out[ys - y0 : ye - y0, xs - x0 : xe - x0] = d[ys:ye, xs:xe]
    return out + rng.normal(0, noise, out.shape)
