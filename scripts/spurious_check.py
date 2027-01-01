"""How many close pairs a spurious probability cut of 0.7 adds to the total-flux list (round 341).

For every tile of the collect run I ask the catalogue once for the sources with spurious_flag = 0 or
spurious_prob below 0.7, at the same cone, flux floor and vis_det cut as scan_dr1.py collect. No images are
read. From the same answers I build the pair list twice (flag = 0, and flag = 0 or probability below 0.7) with the pair
window of the collect and print both counts. One file per tile is kept, so a stopped run goes on.

Usage: python scripts/spurious_check.py --tiles ~/ih-runs/dr1_total/tiles.csv --dir ~/ih-runs/spurious07
"""
import argparse
import csv
import io
import os

import numpy as np

from infinity_hunt.catalogues import _fetch, close_pairs
from scan_dr1 import CATALOGUE, QUERY_RADIUS_DEG, RETRY_WAITS, _sleep, dedup_rows, is_transient

LIMIT = 0.7
MIN_FLUX = 3.0
COLS = ("ra", "dec", "flux_detection_total", "spurious_prob", "spurious_flag", "object_id")


def query(ra, dec):
    return (f"SELECT {','.join(COLS)} FROM {CATALOGUE} WHERE flux_detection_total>={MIN_FLUX} AND vis_det=1 AND "
            f"(spurious_flag=0 OR spurious_prob<{LIMIT}) AND "
            f"CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},{QUERY_RADIUS_DEG}))=1")


def fetch(q, waits=RETRY_WAITS):
    """CSV text of one query. On top of the tries in _fetch, I repeat it with the retry waits of collect."""
    for tries in range(len(waits) + 1):
        try:
            text = _fetch(q)
            break
        except Exception as e:
            if tries == len(waits) or not is_transient(e):
                raise
            _sleep(waits[tries])
    missing = [c for c in COLS if c not in text.split("\n", 1)[0].strip().split(",")]
    if missing:
        raise ValueError(f"answer lacks the columns {', '.join(missing)}")
    return text


def pairs_of(text, by_flag):
    """Pair rows (ra, dec, sep, flux1, flux2, 0) of one tile answer under one of the two cuts."""
    def num(v):
        try:
            return float(v)
        except (TypeError, ValueError):
            return float("nan")

    rows = list(csv.DictReader(io.StringIO(text)))
    a = np.array([[num(r[c]) for c in COLS[:5]] for r in rows]).reshape(-1, 5)
    flag0 = a[:, 4] == 0  # the second list only adds to the first, also where a probability is empty
    keep = np.isfinite(a[:, 2]) & (flag0 if by_flag else flag0 | (a[:, 3] < LIMIT))
    ra, dec, flux = a[keep, 0], a[keep, 1], a[keep, 2]
    return [[p[3], p[4], p[2], flux[p[0]], flux[p[1]], 0.0]
            for p in close_pairs(ra, dec, 0.3, 2.0, flux=flux, min_flux=MIN_FLUX)
            if max(flux[p[0]], flux[p[1]]) / min(flux[p[0]], flux[p[1]]) <= 3.0]


def run(tiles, folder, get=fetch):
    folder = os.path.expanduser(folder)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.expanduser(tiles), newline="") as f:
        rows = list(csv.reader(f))
    failed, lists, streak = [], {True: [], False: []}, 0
    for k, (obs_id, ra0, dec0, _) in enumerate(rows):
        path = os.path.join(folder, f"{obs_id}.csv")
        try:
            if not os.path.exists(path):
                text = get(query(float(ra0), float(dec0)))
                with open(path + ".tmp", "w", newline="") as f:
                    f.write(text)
                os.replace(path + ".tmp", path)
                print(f"{k + 1}/{len(rows)} {obs_id}: fetched", flush=True)
            with open(path, newline="") as f:
                text = f.read()
            for by_flag, out in lists.items():
                out += pairs_of(text, by_flag)
            streak = 0
        except Exception as e:  # fetched again on the next run
            print(f"{k + 1}/{len(rows)} {obs_id}: failed {type(e).__name__} {e}", flush=True)
            failed.append(obs_id)
            streak += 1
            if streak == 5:  # a wrong column name or a dead service, not one bad tile
                raise SystemExit("5 tiles in a row failed, I stop here; see the errors above")
    if failed:
        raise SystemExit(f"{len(failed)} of {len(rows)} tiles failed, no result; run the same command again")
    old, new = (len(dedup_rows(lists[k])) for k in (True, False))
    text = (f"{len(rows)} tiles, unique pairs with spurious_flag=0: {old}\n"
            f"unique pairs with spurious_flag=0 or spurious_prob<{LIMIT}: {new}\n"
            f"added: {new - old} ({100 * (new - old) / max(old, 1):.2f} %)\n")
    with open(os.path.join(folder, "result.txt"), "w") as f:
        f.write(text)
    return text


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tiles", required=True, help="tiles.csv of the collect run")
    ap.add_argument("--dir", required=True, help="folder for one answer per tile and result.txt")
    a = ap.parse_args(argv)
    print(run(a.tiles, a.dir), end="")


if __name__ == "__main__":
    main()
