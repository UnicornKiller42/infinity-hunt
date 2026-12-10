"""Find the two cores of a figure-eight candidate, the gap test needs their positions."""
from __future__ import annotations

import numpy as np
from scipy.ndimage import gaussian_filter, maximum_filter


def find_cores(img: np.ndarray, smooth: float = 1.5, min_sep: float = 6.0, min_snr: float = 5.0):
    """Two brightest compact peaks of a cutout, as ((x1, y1), (x2, y2)), or None if there aren't two.

    The cutout is smoothed, the background taken from the median and its noise from the median absolute
    deviation. A peak has to be a local maximum, ``min_snr`` noise units above the background, and at
    least ``min_sep`` pixels from the stronger one. Coordinates are pixels, x to the right.
    """
    s = gaussian_filter(np.asarray(img, dtype=float), smooth)
    med = np.median(s)
    sig = 1.4826 * np.median(np.abs(s - med)) + 1e-12
    size = max(3, int(round(min_sep)) | 1)
    peaks = (s == maximum_filter(s, size=size)) & (s - med > min_snr * sig)
    ys, xs = np.nonzero(peaks)
    if len(xs) < 2:
        return None
    order = np.argsort(-s[ys, xs])
    first = (xs[order[0]], ys[order[0]])
    for k in order[1:]:
        if np.hypot(xs[k] - first[0], ys[k] - first[1]) >= min_sep:
            return (float(first[0]), float(first[1])), (float(xs[k]), float(ys[k]))
    return None
