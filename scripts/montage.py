"""Picture sheet of the top candidates from a scan, for looking at them by eye.

Usage: python scripts/montage.py TILE.fits candidates.csv [--n 40] [--size 128] [--out montage.png]
"""
import argparse
import csv

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tile")
    ap.add_argument("candidates")
    ap.add_argument("--n", type=int, default=40)
    ap.add_argument("--size", type=int, default=128, help="cutout size in full-resolution pixels")
    ap.add_argument("--two-cores", action="store_true", help="only candidates with two cores")
    ap.add_argument("--out", default="montage.png")
    a = ap.parse_args()

    rows = [r for r in csv.DictReader(open(a.candidates)) if r["core1_x"] or not a.two_cores]
    rows = sorted(rows, key=lambda r: -float(r.get("logit", r.get("score"))))[: a.n]
    cols = 8
    fig, axes = plt.subplots((len(rows) + cols - 1) // cols, cols, figsize=(2 * cols, 2.1 * ((len(rows) + cols - 1) // cols)))
    axes = np.atleast_1d(axes).ravel()
    with fits.open(a.tile) as h:
        hdu = h[0] if h[0].header.get("NAXIS", 0) else h[1]
        for ax, r in zip(axes, rows):
            x, y = int(float(r["x"])), int(float(r["y"]))
            half = a.size // 2
            cut = np.asarray(hdu.section[max(y - half, 0) : y + half, max(x - half, 0) : x + half], dtype=float)
            cut = np.where(np.isfinite(cut), cut, np.median(cut[np.isfinite(cut)]))  # one NaN would blank the panel
            med = np.median(cut)
            sig = 1.4826 * np.median(np.abs(cut - med)) + 1e-12
            ax.imshow(np.arcsinh((cut - med) / sig), origin="lower", cmap="gray")
            ax.set_title(f"{float(r.get("logit", r.get("score"))):.1f} {r['ra'][:8]} {r['dec'][:6]}", fontsize=6)
    for ax in axes:
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(a.out, dpi=100)
    print("wrote", a.out, len(rows), "candidates")


if __name__ == "__main__":
    main()
