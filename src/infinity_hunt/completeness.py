"""Injection-recovery: how many planted figure-eights does the detector find, by size."""
from __future__ import annotations

import numpy as np

from . import synth


def recall_curve(score_fn, backgrounds, bins, key="separation", n_per_bin=100, threshold=0.5, seed=0,
                 flux_range=(20, 200), ring_frac_range=(0.6, 0.6)):
    """Recall per bin of one parameter (``separation`` or ``flux``).

    ``score_fn`` maps an (N, h, w) array to N scores, ``backgrounds`` is an
    (M, h, w) array of real or fake sky. Returns a list of dicts with the bin
    edges, the recall and the number planted, so the rate can be corrected per bin.
    """
    rng = np.random.default_rng(seed)
    shape = backgrounds.shape[1:]
    out = []
    for lo, hi in zip(bins[:-1], bins[1:]):
        imgs = []
        for _ in range(n_per_bin):
            p = synth.random_params(rng, shape, flux_range, ring_frac_range)
            setattr(p, key, rng.uniform(lo, hi))
            bg = backgrounds[rng.integers(len(backgrounds))]
            imgs.append(synth.inject(bg, p)[0])
        found = np.asarray(score_fn(np.stack(imgs))) >= threshold
        out.append({"lo": float(lo), "hi": float(hi), "recall": float(found.mean()), "n": n_per_bin})
    return out
