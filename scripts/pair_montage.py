"""Picture sheets of flagged Euclid pairs, read from the tiles by range request.

Usage: python scripts/pair_montage.py flagged.csv [--per-sheet 40] [--out sheet]   (writes sheet_1.png, sheet_2.png, ...)
Each panel is 64 px (6.4 arcsec) with the logit, the ring coverage and the row number in the CSV.
"""
import argparse
import csv
import multiprocessing as mp

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def _read_one(ra, dec, dr1=False):
    """Runs in a child process: look up the tile and cut one 64 px panel."""
    from infinity_hunt.cutouts import cutouts_from_tile, euclid_vis_tiles

    if dr1:
        from infinity_hunt.fastcut import fast_cutouts

        for url in euclid_vis_tiles(ra, dec, collection="euclid_dr1_wide_DpdMerBksMosaic"):
            cut = fast_cutouts(url, [(ra, dec)], 64)[0]
            if cut is not None:
                return cut[0]
        return None
    urls = euclid_vis_tiles(ra, dec)
    if not urls:
        return None
    cut = cutouts_from_tile(urls[0], [(ra, dec)], 64, remote=True)[0]
    return None if cut is None else cut[0]


_POOL = None


def read_panel(ra, dec, seconds=240, tries=3, dr1=False):
    """Read one panel in a child process that is killed after ``seconds``.

    The remote reads once hung for hours and once grew to 36 GB in a single process, so no read runs
    in this one: a stuck or fat child is terminated and its memory goes back to the system.
    """
    global _POOL
    for attempt in range(tries):
        if _POOL is None:
            _POOL = mp.get_context("spawn").Pool(1, maxtasksperchild=5)
        try:
            return _POOL.apply_async(_read_one, (ra, dec, dr1)).get(timeout=seconds)
        except Exception as e:
            print("retry", type(e).__name__, flush=True)
            _POOL.terminate()
            _POOL = None
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--per-sheet", type=int, default=40)
    ap.add_argument("--out", default="sheet")
    ap.add_argument("--dr1", action="store_true", help="the pairs are in Euclid DR1 instead of Q1")
    a = ap.parse_args()

    rows = sorted(csv.DictReader(open(a.csv)), key=lambda r: -float(r["logit"]))
    panels = []
    for i, r in enumerate(rows):
        ra, dec = float(r["ra"]), float(r["dec"])
        d = read_panel(ra, dec, dr1=a.dr1)
        if d is not None:
            panels.append((i, r, d))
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
