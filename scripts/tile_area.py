"""Sky area covered by a list of Euclid DR1 tiles, and how many pairs per square degree that gives.

Usage:
  python scripts/tile_area.py --tiles tiles.csv --dir /tmp/dr1 [--min-bg 5] [--pairs 6929]

It reads the tile list written by ``scan_dr1.py list`` (columns: id, ra, dec, url; a header row is fine) and
prints, for all tiles and again for the tiles that ``scan_dr1.py train`` would actually score (their .npz
holds at least --min-bg background cutouts): the sum of the tile areas, the area of their union on the sky,
and the share of the summed area that is overlap. With --pairs it also prints pairs per square degree.

The union is computed by cutting the sky into thin declination bands. In each band every tile that reaches
it contributes an interval in right ascension (wider away from the equator, by 1/cos(dec)); overlapping
intervals are merged, and the merged length times cos(dec) times the band height is the band's area.
Tiles are treated as north-up squares. The train step also skips a tile whose background noise sigma is zero
or undefined (constant or all-NaN backgrounds); scored_tiles applies the same rule, so those tiles are left
out of the scored area too.
"""
import argparse
import csv
import os

import numpy as np

TILE_SIDE_DEG = 1920 / 3600.0  # a DR1 VIS tile is 1920 arcsec on a side
BAND_DEG = 0.01


def ra_width_deg(dec, side_deg=TILE_SIDE_DEG):
    """Width in right-ascension degrees of a north-up square of the given side, centred at declination dec."""
    return side_deg / np.cos(np.radians(dec))


def merged_length(lo, hi):
    """Total length covered by a set of intervals [lo, hi], counting overlaps once."""
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    if lo.size == 0:
        return 0.0
    order = np.argsort(lo)
    lo, hi = lo[order], hi[order]
    total, cur_lo, cur_hi = 0.0, lo[0], hi[0]
    for a, b in zip(lo[1:], hi[1:]):
        if a > cur_hi:
            total += cur_hi - cur_lo
            cur_lo, cur_hi = a, b
        else:
            cur_hi = max(cur_hi, b)
    return total + cur_hi - cur_lo


def tile_union_area(ra, dec, side_deg=TILE_SIDE_DEG, band_deg=BAND_DEG):
    """Area in square degrees of the union of north-up square tiles centred at (ra, dec), in degrees."""
    ra, dec = np.asarray(ra, float), np.asarray(dec, float)
    if ra.size == 0:
        return 0.0
    half = side_deg / 2
    if dec.max() + half >= 89 or dec.min() - half <= -89:
        raise ValueError("tiles reaching |dec| >= 89 degrees are not supported (pole)")
    ra = np.mod(ra, 360.0)
    y0 = np.floor((dec.min() - half) / band_deg) * band_deg
    n_bands = int(np.ceil((dec.max() + half - y0) / band_deg))
    total = 0.0
    for b in range(n_bands):
        yc = y0 + (b + 0.5) * band_deg
        m = np.abs(dec - yc) <= half
        if not m.any():
            continue
        w = ra_width_deg(dec[m], side_deg)
        lo, hi = ra[m] - w / 2, ra[m] + w / 2
        neg, over = lo < 0, hi > 360
        lo, hi = (np.concatenate([np.clip(lo, 0, 360), lo[neg] + 360, np.zeros(over.sum())]),
                  np.concatenate([np.clip(hi, 0, 360), np.full(neg.sum(), 360.0), hi[over] - 360]))
        length = merged_length(lo, hi)
        total += length * np.cos(np.radians(yc)) * band_deg
    return total


def overlap_share(n_tiles, union_area, side_deg=TILE_SIDE_DEG):
    """Fraction of the summed tile area that is overlap (0 when tiles do not touch)."""
    summed = n_tiles * side_deg ** 2
    return 0.0 if summed == 0 else (summed - union_area) / summed


def read_tiles(path):
    """Read the tile list: returns (ids, ra array, dec array); a header row is skipped."""
    with open(path) as f:
        rows = [r for r in csv.reader(f) if r]
    if rows and len(rows[0]) > 1 and rows[0][1].strip().lower() == "ra":
        rows = rows[1:]
    for n, r in enumerate(rows, 1):
        if len(r) < 4:
            raise ValueError(f"{path}: data row {n} has {len(r)} columns, need 4 (id, ra, dec, url)")
    return [r[0] for r in rows], np.array([float(r[1]) for r in rows]), np.array([float(r[2]) for r in rows])


def background_counts(ids, npz_dir):
    """Number of background cutouts in each tile's npz (0 if the file is missing)."""
    counts = []
    for i in ids:
        f = os.path.join(npz_dir, f"{i}.npz")
        if os.path.exists(f):
            with np.load(f) as z:
                counts.append(len(z["bg"]))
        else:
            counts.append(0)
    return np.array(counts, int)


def scored_tiles(ids, npz_dir, min_bg=5):
    """Boolean mask of the tiles cmd_train scores: >= min_bg backgrounds and a background sigma above zero.

    The sigma is computed exactly as in scan_dr1.cmd_train (NaN pixels ignored)."""
    keep = []
    for i in ids:
        f = os.path.join(npz_dir, f"{i}.npz")
        ok = False
        if os.path.exists(f):
            with np.load(f) as z:
                bg = z["bg"]
                if len(bg) >= min_bg:
                    with np.errstate(all="ignore"):
                        sigma = 1.4826 * np.nanmedian(np.abs(bg - np.nanmedian(bg)))
                    ok = bool(sigma > 0)
        keep.append(ok)
    return np.array(keep, bool)


def report(label, ra, dec, pairs=None):
    """Return the printed lines for one set of tiles."""
    n = len(ra)
    summed = n * TILE_SIDE_DEG ** 2
    union = tile_union_area(ra, dec)
    lines = [f"{label}: {n} tiles",
             f"  sum of tile areas: {summed:.2f} deg2",
             f"  union area:        {union:.2f} deg2",
             f"  overlap share:     {overlap_share(n, union) * 100:.1f}% of summed area"]
    if pairs is not None and union > 0:
        lines.append(f"  pairs per deg2:    {pairs / union:.2f}  ({pairs} pairs / union)")
    return lines


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tiles", required=True)
    ap.add_argument("--dir", required=True, help="folder with one <tile id>.npz per tile")
    ap.add_argument("--min-bg", type=int, default=5, help="tiles with fewer backgrounds are not scored")
    ap.add_argument("--pairs", type=int, default=None, help="number of pairs, to print pairs per deg2")
    a = ap.parse_args()
    ids, ra, dec = read_tiles(a.tiles)
    scored = scored_tiles(ids, a.dir, a.min_bg)
    print(f"tile side {TILE_SIDE_DEG:.4f} deg, area {TILE_SIDE_DEG ** 2:.4f} deg2, band {BAND_DEG} deg")
    print("\n".join(report("all listed tiles", ra, dec, a.pairs)))
    print("\n".join(report(f"scored tiles (>= {a.min_bg} backgrounds, sigma > 0)", ra[scored], dec[scored], a.pairs)))


if __name__ == "__main__":
    main()
