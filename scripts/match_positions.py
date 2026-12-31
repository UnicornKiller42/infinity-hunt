"""Match a published position list against my candidate or flagged lists. No network.

Usage: python scripts/match_positions.py LIST.csv MINE.csv [MINE2.csv ...] [--radius 5] [--list-ra ra --list-dec dec]

Both kinds of file need a header line with position columns in degrees. My lists use ``ra`` and ``dec``. For the
other list the column names can be set, because every catalogue names them differently. For each row of my files
I print the nearest list position within the radius (arcsec), and at the end how many rows matched.
"""
import argparse
import csv

import numpy as np


def read_positions(path, ra_col="ra", dec_col="dec"):
    """(rows, ra, dec) of a CSV file. Rows without a finite position are left out and counted on stdout."""
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        missing = {ra_col, dec_col} - set(reader.fieldnames or [])
        if missing:
            raise SystemExit(f"{path} lacks the columns {', '.join(sorted(missing))}; "
                             f"it has {', '.join(reader.fieldnames or [])}")
        rows, ra, dec, bad = [], [], [], 0
        for row in reader:
            try:
                r, d = float(row[ra_col]), float(row[dec_col])
            except (TypeError, ValueError):
                r = d = np.nan
            if not (np.isfinite(r) and np.isfinite(d)):
                bad += 1
                continue
            rows.append(row), ra.append(r), dec.append(d)
    if bad:
        print(f"{path}: {bad} rows without a position left out")
    return rows, np.array(ra), np.array(dec)


def separation_arcsec(ra0, dec0, ra, dec):
    """Angle between one position and many, in arcsec (haversine, so RA wrap and the poles are fine)."""
    a0, d0, a, d = (np.radians(v) for v in (ra0, dec0, ra, dec))
    h = np.sin((d - d0) / 2) ** 2 + np.cos(d0) * np.cos(d) * np.sin((a - a0) / 2) ** 2
    return np.degrees(2 * np.arcsin(np.sqrt(np.clip(h, 0, 1)))) * 3600


def nearest(ra, dec, list_ra, list_dec, radius):
    """For each (ra, dec): (index in the list, arcsec) of the nearest entry within radius, else None."""
    out = []
    for r, d in zip(ra, dec):
        sep = separation_arcsec(r, d, list_ra, list_dec)
        i = int(np.argmin(sep)) if len(sep) else -1
        out.append((i, float(sep[i])) if i >= 0 and sep[i] <= radius else None)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("list")
    ap.add_argument("mine", nargs="+")
    ap.add_argument("--radius", type=float, default=5.0, help="arcsec (default 5)")
    ap.add_argument("--list-ra", default="ra")
    ap.add_argument("--list-dec", default="dec")
    a = ap.parse_args(argv)
    if not a.radius > 0:
        raise SystemExit(f"need a positive --radius, got {a.radius}")

    _, list_ra, list_dec = read_positions(a.list, a.list_ra, a.list_dec)
    if not len(list_ra):  # otherwise "0 matched" would look like a result
        raise SystemExit(f"{a.list}: no row has a position in decimal degrees")
    for path in a.mine:
        rows, ra, dec = read_positions(path)
        hits = 0
        for r, d, m in zip(ra, dec, nearest(ra, dec, list_ra, list_dec, a.radius)):
            if m:
                hits += 1
                print(f"{path}: {r:.6f} {d:.6f} is {m[1]:.1f} arcsec from list position "
                      f"{list_ra[m[0]]:.6f} {list_dec[m[0]]:.6f}")
        print(f"{path}: {hits} of {len(rows)} rows within {a.radius:g} arcsec of one of {len(list_ra)} list positions")


if __name__ == "__main__":
    main()
