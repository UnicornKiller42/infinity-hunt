"""Recall curve of the baseline CNN with planted figure-eights on real cutouts from one local tile.

Usage: python scripts/recall_real.py TILE.fits [--n 600] [--size 64]
"""
import argparse

import numpy as np

from infinity_hunt.completeness import recall_curve
from infinity_hunt.model import score, train
from infinity_hunt.negatives import random_cutouts
from infinity_hunt.synth import make_training_set


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tile")
    ap.add_argument("--n", type=int, default=6000, help="training images, with 3 backgrounds each so none repeats")
    ap.add_argument("--size", type=int, default=64)
    ap.add_argument("--flux", type=float, nargs=2, default=(100, 1000), help="flux range per core, in noise units")
    a = ap.parse_args()

    train_bg, _ = random_cutouts(a.tile, a.n * 3, a.size, seed=0)
    test_bg, _ = random_cutouts(a.tile, 600, a.size, seed=1)
    # the generator's flux is in units of the background noise, so put the real cutouts on that scale
    sigma = 1.4826 * np.median(np.abs(train_bg - np.median(train_bg)))
    train_bg, test_bg = train_bg / sigma, test_bg / sigma
    print("background sigma %.4g" % sigma)
    X, y, _ = make_training_set(a.n, shape=(a.size, a.size), backgrounds=train_bg, seed=0,
                            flux_range=tuple(a.flux))
    net = train(X, y, epochs=30)
    fn = lambda x: score(net, x)

    print("false positives on untouched real cutouts at 0.5: %.3f" % np.mean(fn(test_bg) >= 0.5))
    bins = np.linspace(0, 0.6 * a.size, 7)
    print("recall by core separation (px):")
    for r in recall_curve(fn, test_bg, bins, key="separation", n_per_bin=100, flux_range=tuple(a.flux)):
        print("  %5.1f-%5.1f  %.2f" % (r["lo"], r["hi"], r["recall"]))
    print("recall by flux per core:")
    for r in recall_curve(fn, test_bg, np.array([3, 10, 30, 100, 300, 1000]), key="flux", n_per_bin=100):
        print("  %5.0f-%5.0f  %.2f" % (r["lo"], r["hi"], r["recall"]))


if __name__ == "__main__":
    main()
