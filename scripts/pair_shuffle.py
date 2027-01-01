"""Shuffle check: how many of the close pairs in the catalogue are just chance neighbours?

For some tiles I take the catalogue (cone of 0.40 deg around the tile centre), count pairs 0.3 to 2 arcsec
apart with a flux ratio of at most 3, and compare with shuffled catalogues. In a shuffle I keep the fluxes and
draw the positions uniformly inside the same cone (area-weighted on the sphere), then count again with the
same close_pairs call. Observed / shuffled is an upper bound on the excess, because there is no clustering in
the shuffle: real galaxies cluster, so part of any excess is physical neighbours or deblender splits.

Usage:
  python scripts/pair_shuffle.py --tiles /tmp/dr1/tiles.csv --dry-run
  python scripts/pair_shuffle.py --tiles /tmp/dr1/tiles.csv [--n-tiles 4 --seed 88 --n-shuffles 200
                                 --flux-col flux_detection_total --floors 3 5 10 --out shuffle.json]

The tiles come one per equal slice of the tile list (seed picks which one in each slice). The catalogue is
fetched once per tile at the lowest floor and the higher floors are cut afterwards, so the query count stays
the same however many floors I ask for. There is no completeness correction and no sky density variation
inside a tile, so the numbers are rough. Dry run: prints the ADQL and settings, never touches the network.
"""
import argparse
import csv
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan_dr1  # noqa: E402

RADIUS = 0.40  # deg, the cone every tile is queried with
BINS = ((0.3, 0.5), (0.5, 1.0), (1.0, 1.5), (1.5, 2.0))  # arcsec, the last one includes its upper edge
MAX_RATIO = 3.0


def read_tiles(path):
    """(obs_id, ra, dec) per tile. Header and junk rows are skipped, the url column is not needed."""
    rows = []
    with open(path, newline="") as f:
        for r in csv.reader(f):
            if len(r) >= 3 and r[0] != "obs_id":
                try:
                    rows.append((r[0], float(r[1]), float(r[2])))
                except ValueError:
                    continue
    return rows


def pick_tiles(n_rows, n_tiles, seed):
    """One random index per equal slice of the list, so the tiles are spread over the whole survey."""
    rng = np.random.default_rng(seed)
    return [int(rng.integers(i * n_rows // n_tiles, (i + 1) * n_rows // n_tiles)) for i in range(n_tiles)]


def random_positions(n, ra0, dec0, radius_deg, rng):
    """n points uniform in area inside a cone of radius_deg around (ra0, dec0), as (ra, dec) in degrees.

    On a sphere the area of a cap grows with 1 - cos(theta), so cos(theta) is drawn uniform between
    cos(radius) and 1. The points are made around the pole and then turned to the cone centre.
    """
    cz = rng.uniform(np.cos(np.radians(radius_deg)), 1.0, n)
    sz = np.sqrt(1.0 - cz ** 2)
    ph = rng.uniform(0.0, 2.0 * np.pi, n)
    v = np.stack([sz * np.cos(ph), sz * np.sin(ph), cz], axis=1)
    a, d = np.radians(ra0), np.radians(dec0)
    z = np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])
    x = np.array([-np.sin(a), np.cos(a), 0.0])
    y = np.cross(z, x)
    w = v[:, 0:1] * x + v[:, 1:2] * y + v[:, 2:3] * z
    return np.degrees(np.arctan2(w[:, 1], w[:, 0])) % 360.0, np.degrees(np.arcsin(np.clip(w[:, 2], -1, 1)))


def cone_area_deg2(radius_deg):
    return 2.0 * np.pi * (1.0 - np.cos(np.radians(radius_deg))) * (180.0 / np.pi) ** 2


def bin_counts(ra, dec, flux, floor):
    """Pairs per separation bin, above the flux floor, flux ratio at most 3. Same close_pairs call as the scan."""
    from infinity_hunt.catalogues import close_pairs

    ra, dec, flux = (np.asarray(a, float) for a in (ra, dec, flux))
    m = flux >= floor
    ra, dec, flux = ra[m], dec[m], flux[m]
    counts = np.zeros(len(BINS), int)
    for i, j, sep, *_ in close_pairs(ra, dec, BINS[0][0], BINS[-1][1], flux=flux, min_flux=floor):
        if max(flux[i], flux[j]) / min(flux[i], flux[j]) > MAX_RATIO:
            continue
        for k, (lo, hi) in enumerate(BINS):
            if lo <= sep < hi or (k == len(BINS) - 1 and sep == hi):
                counts[k] += 1
                break
    return counts


def shuffle_tile(ra, dec, flux, ra0, dec0, floors, n_shuffles, rng, radius_deg=RADIUS):
    """One record per floor: observed counts and mean / sd over n_shuffles shuffled catalogues."""
    ra, dec, flux = (np.asarray(a, float) for a in (ra, dec, flux))
    area = cone_area_deg2(radius_deg)
    out = []
    for floor in floors:
        obs = bin_counts(ra, dec, flux, floor)
        sh = np.array([bin_counts(*random_positions(len(ra), ra0, dec0, radius_deg, rng), flux, floor)
                       for _ in range(n_shuffles)]).reshape(n_shuffles, len(BINS))
        n = int((flux >= floor).sum())
        out.append(dict(floor=floor, nsrc=n, dens=float(n / area), obs=obs.tolist(),
                        mean=sh.mean(0).tolist(), sd=sh.std(0).tolist()))
    return out


def pool(records, floor):
    """Sum observed and mean shuffled counts over all cones at one floor, plus the ratio per bin (nan if 0)."""
    r = [x for x in records if x["floor"] == floor]
    obs = np.sum([x["obs"] for x in r], axis=0) if r else np.zeros(len(BINS))
    mean = np.sum([x["mean"] for x in r], axis=0) if r else np.zeros(len(BINS))
    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = np.where(mean > 0, obs / mean, np.nan)
    return obs.tolist(), mean.tolist(), ratio.tolist()


def summary(records, floors):
    lines = []
    for floor in floors:
        obs, mean, ratio = pool(records, floor)
        lines.append(f"floor {floor} uJy  (observed / shuffled mean, ratio)")
        for (lo, hi), o, m, q in zip(BINS, obs, mean, ratio):
            lines.append(f"  {lo}-{hi} arcsec: {int(o):6d} / {m:9.1f}   ratio {q:.2f}")
    return "\n".join(lines)


def adql_for(ra, dec, min_flux, flux_col):
    """The ADQL text catalogue() would send, taken from the real call with the fetch swapped for a recorder."""
    from unittest import mock

    seen = []

    def fake(q, **kwargs):
        seen.append(q)
        return f"ra,dec,{flux_col}\n"

    with mock.patch("infinity_hunt.catalogues._fetch", fake):
        scan_dr1.catalogue(ra, dec, RADIUS, min_flux, flux_col)
    return seen[0]


def run(tiles, picks, floors, n_shuffles, seed, flux_col, pause=2.0):
    records = []
    for t in picks:
        oid, ra0, dec0 = tiles[t]
        ra, dec, flux, _ = scan_dr1.catalogue(ra0, dec0, RADIUS, min(floors), flux_col)
        print(oid, len(ra), flush=True)
        rng = np.random.default_rng([seed, t])
        for rec in shuffle_tile(ra, dec, flux, ra0, dec0, floors, n_shuffles, rng):
            rec["tile"] = oid
            records.append(rec)
        time.sleep(pause)  # be gentle with the archive
    return records


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tiles", required=True, help="tiles.csv from scan_dr1.py list")
    ap.add_argument("--n-tiles", type=int, default=4)
    ap.add_argument("--seed", type=int, default=88)
    ap.add_argument("--n-shuffles", type=int, default=200)
    ap.add_argument("--flux-col", default="flux_detection_total", choices=scan_dr1.FLUX_COLS)
    ap.add_argument("--floors", type=float, nargs="+", default=[3, 5, 10])
    ap.add_argument("--out", help="write the results as json")
    ap.add_argument("--dry-run", action="store_true", help="print ADQL and settings, no network")
    a = ap.parse_args(argv)

    tiles = read_tiles(a.tiles)
    if not tiles:
        ap.error(f"no tiles in {a.tiles}")
    if not 1 <= a.n_tiles <= len(tiles):
        ap.error(f"--n-tiles must be between 1 and {len(tiles)}")
    picks = pick_tiles(len(tiles), a.n_tiles, a.seed)
    floors = [int(f) if float(f).is_integer() else f for f in a.floors]

    print(f"tiles {a.tiles} ({len(tiles)} rows), picked rows {picks}: {[tiles[t][0] for t in picks]}")
    print(f"seed {a.seed}, {a.n_shuffles} shuffles, flux column {a.flux_col}, floors {floors} uJy, "
          f"cone {RADIUS} deg ({cone_area_deg2(RADIUS):.4f} deg2)")
    if a.dry_run:
        for t in picks:
            print(adql_for(tiles[t][1], tiles[t][2], min(floors), a.flux_col))
        return 0

    records = run(tiles, picks, floors, a.n_shuffles, a.seed, a.flux_col)
    print(summary(records, floors))
    if a.out:
        with open(a.out, "w") as f:
            json.dump(dict(area=cone_area_deg2(RADIUS), seed=a.seed, n_shuffles=a.n_shuffles,
                           flux_col=a.flux_col, bins=BINS, res=records,
                           pooled={str(fl): dict(zip(("obs", "mean", "ratio"), pool(records, fl))) for fl in floors}),
                      f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
