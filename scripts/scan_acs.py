"""First scan: train on one ACS tile, scan it, merge the hits and look for cores. Writes a CSV of candidates.

Usage: python scripts/scan_acs.py TILE.fits [--rows 4000] [--threshold 0.9] [--out candidates.csv]
"""
import argparse
import csv

import numpy as np
from astropy.io import fits

from infinity_hunt.candidates import merge_hits
from infinity_hunt.cores import find_cores
from infinity_hunt.model import score, train
from infinity_hunt.negatives import cutouts_at_hits, random_cutouts
from infinity_hunt.scan import scan_tile
from infinity_hunt.synth import make_training_set


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tile")
    ap.add_argument("--rows", type=int, default=4000, help="only scan this many rows from the bottom")
    ap.add_argument("--threshold", type=float, default=2.2, help="logit of the score, 2.2 is a probability of 0.9")
    ap.add_argument("--size", type=int, default=64, help="window size after binning")
    ap.add_argument("--bin", type=int, default=1, help="average blocks of this many pixels, for larger systems")
    ap.add_argument("--heldout", action="store_true", help="final scan on the rows after --rows, which mining never saw")
    ap.add_argument("--rounds", type=int, default=2, help="rounds of hard negative mining before the final scan")
    ap.add_argument("--out", default="candidates.csv")
    a = ap.parse_args()

    bg, _ = random_cutouts(a.tile, 18000 // a.bin, a.size * a.bin, seed=0)
    if a.bin > 1:
        bg = bg.reshape(len(bg), a.size, a.bin, a.size, a.bin).mean((2, 4))
    sigma = 1.4826 * np.median(np.abs(bg - np.median(bg)))
    X, y, _ = make_training_set(6000, shape=(a.size, a.size), backgrounds=bg / sigma, seed=0, flux_range=(100, 1000))
    net = train(X, y, epochs=30)

    def binned_cutouts(hits):
        # windows at the hits, binned like the scan (cutouts_at_hits takes the full-resolution size)
        c = cutouts_at_hits(a.tile, hits, a.size * a.bin, 1.0)
        c = c.reshape(len(c), a.size, a.bin, a.size, a.bin).mean((2, 4))
        return c / sigma

    def scan(start=0):
        return scan_tile(a.tile, lambda x: score(net, x, logit=True), size_px=a.size, stride=a.size // 2,
                         threshold=a.threshold, scale=sigma, bin_factor=a.bin,
                         row_start=start, row_limit=start + a.rows)

    # mining: what the detector flags in the real tile is almost all not a figure eight, add it as negatives.
    # Mining on the rows that are scanned makes the final count there too low, judge the effect on other rows.
    mined = []
    for r in range(a.rounds):
        hits = scan(0)
        print(f"round {r}: {len(hits)} windows above a logit of {a.threshold}")
        mined.append(binned_cutouts(hits))
        neg = np.concatenate(mined)
        Xn = np.concatenate([X, neg, neg])
        yn = np.concatenate([y, np.zeros(2 * len(neg), int)])
        net = train(Xn, yn, epochs=30)
    hits = scan(a.rows if a.heldout else 0)
    cands = merge_hits(hits, radius_px=a.size)
    print(f"{len(hits)} windows above a logit of {a.threshold}, {len(cands)} candidates")

    with fits.open(a.tile) as h:
        data = h[0].data if h[0].data is not None else h[1].data
        for c in cands:
            half = a.size * a.bin // 2
            x0, y0 = int(c["x"]) - half, int(c["y"]) - half
            cut = np.asarray(data[y0 : y0 + 2 * half, x0 : x0 + 2 * half], dtype=np.float32)
            if cut.shape != (2 * half, 2 * half):
                c["cores"] = None
                continue
            cut = cut.reshape(a.size, a.bin, a.size, a.bin).mean((1, 3)) / sigma
            cores = find_cores(cut)
            c["cores"] = None if cores is None else [(x0 + p[0] * a.bin, y0 + p[1] * a.bin) for p in cores]
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ra", "dec", "x", "y", "logit", "n_windows", "core1_x", "core1_y", "core2_x", "core2_y"])
        for c in sorted(cands, key=lambda c: -c["score"]):
            k = c["cores"] or [(None, None), (None, None)]
            w.writerow([c["ra"], c["dec"], c["x"], c["y"], round(c["score"], 3), c["n_windows"], *k[0], *k[1]])
    print("with two cores:", sum(c["cores"] is not None for c in cands), "->", a.out)


if __name__ == "__main__":
    main()
