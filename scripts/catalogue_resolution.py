"""Rough share of planted figure eights that a catalogue would list as a close pair.

A catalogue needs two things: a peak on each core (so the deblender sees two sources) and a separation
inside the pair window of scan_pairs.py (0.3 to 2.0 arcsec, 3 to 20 px at 0.1 arcsec per px).
Peaks are found on a smoothed image with a local-maximum filter, a stand-in for the real deblender,
so the number is an estimate of the right size, not a measurement.

Usage: python scripts/catalogue_resolution.py [--n 1000] [--ring-frac-min 0.1]
"""
import argparse

import numpy as np
from scipy.ndimage import gaussian_filter, maximum_filter

from infinity_hunt.synth import core_centres, random_params, render


def resolved_share(n=1000, ring_frac_min=0.1, flux_range=(100, 1000), window_px=(3, 20), seed=1):
    rng = np.random.default_rng(seed)
    peaks, window = [], []
    for _ in range(n):
        p = random_params(rng, (64, 64), flux_range=flux_range, ring_frac_range=(ring_frac_min, 0.6))
        sm = gaussian_filter(render((64, 64), p) + rng.normal(0, 1, (64, 64)), 1.0)
        # noise of the smoothed image is about 0.28, so 1.5 is a 5 sigma peak
        ys, xs = np.nonzero((sm == maximum_filter(sm, size=5)) & (sm > 1.5))
        c1, c2 = core_centres(p)
        peaks.append(all(np.any(np.hypot(xs - c[0], ys - c[1]) < 4) for c in (c1, c2)))
        window.append(window_px[0] <= p.separation <= window_px[1])
    peaks, window = np.array(peaks), np.array(window)
    return peaks.mean(), window.mean(), (peaks & window).mean()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=1000)
    ap.add_argument("--ring-frac-min", type=float, default=0.1)
    a = ap.parse_args()
    two, win, both = resolved_share(a.n, a.ring_frac_min)
    print(f"two peaks {two:.2f}, separation in the pair window {win:.2f}, both {both:.2f}")
