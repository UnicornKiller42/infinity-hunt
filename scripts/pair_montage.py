"""Picture sheets of flagged Euclid pairs, read from the tiles by range request.

Usage: python scripts/pair_montage.py flagged.csv [--per-sheet 40] [--out sheet]   (writes sheet_1.png, sheet_2.png, ...)
Each panel is 64 px (6.4 arcsec) with the logit, the ring coverage and the row number in the CSV.
"""
import argparse
import csv

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from infinity_hunt.cutouts import cutouts_from_tile, euclid_vis_tiles


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--per-sheet", type=int, default=40)
    ap.add_argument("--out", default="sheet")
    a = ap.parse_args()

    rows = sorted(csv.DictReader(open(a.csv)), key=lambda r: -float(r["logit"]))
    panels = []
    for i, r in enumerate(rows):
        ra, dec = float(r["ra"]), float(r["dec"])
        urls = euclid_vis_tiles(ra, dec)
        if not urls:
            continue
        cut = cutouts_from_tile(urls[0], [(ra, dec)], 64, remote=True)[0]
        if cut is not None:
            panels.append((i, r, cut[0]))
    cols = 8
    for s in range(0, len(panels), a.per_sheet):
        chunk = panels[s : s + a.per_sheet]
        n = (len(chunk) + cols - 1) // cols
        fig, ax = plt.subplots(n, cols, figsize=(2 * cols, 2.15 * n))
        ax = np.atleast_1d(ax).ravel()
        for x in ax:
            x.axis("off")
        for x, (i, r, d) in zip(ax, chunk):
            sig = 1.4826 * np.median(np.abs(d - np.median(d))) + 1e-12
            x.imshow(np.arcsinh((d - np.median(d)) / sig / 3), origin="lower", cmap="gray")
            x.set_title(f"#{i} {float(r['logit']):.1f} r{r.get('ring', '')}", fontsize=7)
        plt.tight_layout()
        plt.savefig(f"{a.out}_{s // a.per_sheet + 1}.png", dpi=70)
        plt.close(fig)
        print("wrote", f"{a.out}_{s // a.per_sheet + 1}.png")


if __name__ == "__main__":
    main()
