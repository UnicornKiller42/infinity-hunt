"""Merge the CSVs of scan_pairs.py runs, drop duplicates from overlapping circles and list the flagged pairs.

Usage: python scripts/collect_pairs.py /tmp/grid/p_*.csv [--threshold 2.2] [--out flagged.csv]
"""
import argparse
import csv

import numpy as np


def collect(paths, threshold=2.2, dedup_arcsec=1.0):
    """All rows of the files with a logit above ``threshold``, one per position, strongest first.

    Returns (n_scored, flagged rows as dicts). Rows within ``dedup_arcsec`` of a stronger one are dropped, also across RA = 0/360.
    """
    rows = []
    for p in paths:
        rows += list(csv.DictReader(open(p)))
    scored = len(rows)
    rows = sorted((r for r in rows if float(r["logit"]) > threshold), key=lambda r: -float(r["logit"]))
    kept = []
    for r in rows:
        ra, dec = float(r["ra"]), float(r["dec"])
        if all(np.hypot(((ra - float(k["ra"]) + 180.0) % 360.0 - 180.0) * np.cos(np.radians(dec)), dec - float(k["dec"])) * 3600 > dedup_arcsec
               for k in kept):
            kept.append(r)
    return scored, kept


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--threshold", type=float, default=2.2)
    ap.add_argument("--out", default="flagged.csv")
    a = ap.parse_args()
    scored, kept = collect(a.files, a.threshold)
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(kept[0].keys()) if kept else ["ra", "dec"])
        w.writeheader()
        w.writerows(kept)
    print(f"{scored} scored, {len(kept)} flagged -> {a.out}")


if __name__ == "__main__":
    main()
