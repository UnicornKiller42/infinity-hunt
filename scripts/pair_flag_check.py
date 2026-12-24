"""Share of close pairs that carry the deblended flag or bit 2 of DET_QUALITY_FLAG, and how they overlap.

I read the meta arrays of the total-flux npz files (11 columns per row: ra, dec, separation in arcsec,
the two fluxes in uJy, the two spurious flags (always 0 here), the two DET_QUALITY_FLAG values in columns 7 and 8,
and the two deblended flags in columns 9 and 10). I keep rows in the pair window, drop duplicates with
dedup_rows from scan_dr1.py, and print the shares per separation bin.

Usage: python scripts/pair_flag_check.py [--dir ~/ih-runs/dr1_total/npz]
"""
import argparse
import glob
import os

import numpy as np

from scan_dr1 import dedup_rows

BINS = ((0.3, 1.0), (1.0, 1.5), (1.5, 2.01))


def load_meta(npz_dir):
    files = sorted(glob.glob(os.path.join(os.path.expanduser(npz_dir), "*.npz")))
    if not files:
        raise SystemExit(f"no npz files in {npz_dir}")
    out = []
    for f in files:
        m = np.asarray(np.load(f)["meta"], float)
        m = m.reshape(-1, m.shape[-1])
        if m.shape[1] < 11:  # old 5-column file: flags unknown
            m = np.hstack([m, np.full((len(m), 11 - m.shape[1]), np.nan)])
        out.append(m)
    return np.concatenate(out)


def pair_window(meta):
    # both fluxes at least 3 uJy, within a factor 3 of each other, separation 0.3 to 2 arcsec
    lo = np.minimum(meta[:, 3], meta[:, 4])
    hi = np.maximum(meta[:, 3], meta[:, 4])
    keep = (lo >= 3) & (hi / lo <= 3) & (meta[:, 2] >= 0.3) & (meta[:, 2] <= 2)
    return meta[keep]


def deduplicate(rows):
    # dedup_rows works on the first five columns, so I map the kept rows back to the full rows
    def key(r):
        return (round(r[0], 7), round(r[1], 7), round(r[2], 5), round(r[3], 4), round(r[4], 4))

    lookup = {key(r): r for r in rows}
    kept = dedup_rows([[*r[:5], 0.0] for r in rows])
    if not kept:
        return np.empty((0, 11))
    return np.array([lookup[key(r)] for r in kept])


def pct(mask, base):
    return round(100 * (mask & base).sum() / max(base.sum(), 1), 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="~/ih-runs/dr1_total/npz")
    a = ap.parse_args()

    D = deduplicate(pair_window(load_meta(a.dir)))
    print("pairs after the window and deduplication:", len(D))

    db1, db2 = D[:, 9], D[:, 10]
    db_any = (db1 == 1) | (db2 == 1)
    db_both = (db1 == 1) & (db2 == 1)
    bit2_1 = (np.nan_to_num(D[:, 7]).astype(np.int64) & 2) > 0
    bit2_2 = (np.nan_to_num(D[:, 8]).astype(np.int64) & 2) > 0
    bit2 = bit2_1 | bit2_2
    bit2_both = bit2_1 & bit2_2
    print("rows with a missing deblended flag:", int((np.isnan(db1) | np.isnan(db2)).sum()))

    print("separation   n   deblended any  deblended both  bit2 any  bit2 both  any and bit2  both but no bit2  (percent)")
    for lo, hi in ((0.3, 2.01),) + BINS:
        m = (D[:, 2] >= lo) & (D[:, 2] < hi)
        print(
            f"{lo}-{hi}  {int(m.sum())}  {pct(db_any, m)}  {pct(db_both, m)}  {pct(bit2, m)}  "
            f"{pct(bit2_both, m)}  {pct(db_any & bit2, m)}  {pct(db_both & ~bit2, m)}"
        )


if __name__ == "__main__":
    main()
