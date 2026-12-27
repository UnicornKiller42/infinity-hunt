"""Ring test for a candidate: does each core have a ring around it, with the rings touching in the gap?

The network sees a 64 px window and cannot say much about the thin rings. This takes the two cores from
``find_cores`` and looks at the light on a circle around each, which is a much stricter second stage.
"""
from __future__ import annotations

import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates


def ring_coverage(img: np.ndarray, core1, core2, radius: float | None = None, n_angles: int = 24,
                  smooth: float = 1.0, min_snr: float = 3.0) -> float:
    """Fraction of the circle around a core that is brighter than the background, averaged over both cores.

    The circle has ``radius`` pixels, by default the separation over 2.1 (rings that nearly touch).
    A point on it counts when the smoothed image is ``min_snr`` noise units above the median, the noise is
    the median absolute deviation. A ring gives values near 1, a plain galaxy or a star pair gives little.
    NaN and inf pixels are set to the median of the finite ones first.
    """
    img = np.asarray(img, dtype=float)
    good = np.isfinite(img)
    if not good.any():
        return 0.0
    s = gaussian_filter(np.where(good, img, np.median(img[good])), smooth)
    med = np.median(s)
    sig = 1.4826 * np.median(np.abs(s - med)) + 1e-12
    sep = float(np.hypot(core1[0] - core2[0], core1[1] - core2[1]))
    r = sep / 2.1 if radius is None else radius
    t = np.linspace(0, 2 * np.pi, n_angles, endpoint=False)
    fracs = []
    for cx, cy in (core1, core2):
        vals = map_coordinates(s, [cy + r * np.sin(t), cx + r * np.cos(t)], order=1, mode="nearest")
        fracs.append(np.mean(vals - med > min_snr * sig))
    return float(np.mean(fracs))
