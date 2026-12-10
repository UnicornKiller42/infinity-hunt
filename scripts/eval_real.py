"""Train the baseline CNN on figure-eights planted into real Euclid VIS cutouts, then look at real ones.

Usage: python scripts/eval_real.py [--n 400] [--size 64]
"""
import argparse

import numpy as np

from infinity_hunt.cutouts import euclid_vis_tiles
from infinity_hunt.model import auc, score, train
from infinity_hunt.negatives import random_cutouts
from infinity_hunt.synth import make_training_set


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=400)
    ap.add_argument("--size", type=int, default=64)
    ap.add_argument("--ra", type=float, default=269.7)
    ap.add_argument("--dec", type=float, default=66.0)
    a = ap.parse_args()

    url = euclid_vis_tiles(a.ra, a.dec, 60)[0]
    print("tile", url)
    bg, _ = random_cutouts(url, a.n, a.size, seed=0, remote=True)
    held, _ = random_cutouts(url, a.n, a.size, seed=1, remote=True)

    X, y, _ = make_training_set(a.n, shape=(a.size, a.size), backgrounds=bg, seed=0)
    Xt, yt, _ = make_training_set(a.n, shape=(a.size, a.size), backgrounds=held, seed=1)
    net = train(X, y)
    s = score(net, Xt)
    print("AUC planted vs plain real, held-out:", round(auc(yt, s), 3))

    real = score(net, held)
    print("score on untouched real cutouts: median %.3f, 99th pct %.3f, share above 0.5: %.3f"
          % (np.median(real), np.percentile(real, 99), np.mean(real > 0.5)))


if __name__ == "__main__":
    main()
