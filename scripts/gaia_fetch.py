"""Fetch the Gaia pairs and MER sources of docs/GAIA_PAIR_TEST_PLAN.md and run the pair test on them.

This is the network part; scripts/gaia_pair_test.py stays offline. The area is a fixed grid of 0.5 deg boxes
inside the DR1 pilot tiles, taken row by row from --ra-start, --dec-start. --max-boxes takes only the first n,
and a larger --nx or --ny keeps the boxes already on disk. Each box is saved as soon as it is complete, so a
stopped run goes on where it was when started again with the same --dir.

Usage:
  python scripts/gaia_fetch.py --dir ~/ih-runs/gaia --max-boxes 1     # trial, one box
  python scripts/gaia_fetch.py --dir ~/ih-runs/gaia                   # 40 boxes, about 10 deg2
  python scripts/gaia_fetch.py --dir ~/ih-runs/gaia --nx 16 --ny 10   # 160 boxes, about 40 deg2

It writes boxes/<box>_gaia.csv and _mer.csv, then gaia_<n>.csv and mer_<n>.csv for the n boxes used,
classes_<n>.csv and report_<n>.txt. --plan only lists the boxes and sends nothing.
"""
import argparse
import contextlib
import csv
import io
import math
import os

import gaia_pair_test as gp

RA_START, DEC_START = 42.5, -51.5  # centre of the first box, inside the pilot tiles


def boxes(nx, ny, ra_start=RA_START, dec_start=DEC_START):
    """(name, ra, dec) of every box centre, row by row."""
    out = []
    for j in range(ny):
        dec = dec_start + j * gp.BOX_DEG
        step = gp.BOX_DEG / math.cos(math.radians(dec))
        for i in range(nx):
            ra = round((ra_start + i * step) % 360.0, 6)
            out.append((f"ra{ra:.4f}_dec{dec:+.4f}", ra, round(dec, 6)))
    return out


def fetch_gaia(query):
    """CSV text of one asynchronous job at the Gaia archive (synchronous jobs cut off at 2000 rows)."""
    from astroquery.gaia import Gaia

    buf = io.StringIO()
    Gaia.launch_job_async(query).get_results().write(buf, format="ascii.csv")
    return buf.getvalue()


def fetch_mer(query):
    """CSV text of one IRSA query, checked against a COUNT(*) so that a cut-off answer is not used."""
    from infinity_hunt.catalogues import _fetch

    text = _fetch(query)
    count = _fetch("SELECT COUNT(*) AS n FROM " + query.split(" FROM ", 1)[1])
    want = int(next(csv.DictReader(io.StringIO(count)))["n"])
    got = sum(1 for _ in csv.DictReader(io.StringIO(text)))
    if got != want:
        raise ValueError(f"IRSA returned {got} rows of {want}")
    return text


def inside(ra, dec, ra0, dec0, half):
    """True when (ra, dec) lies in the square of this half side (deg on the sky) around (ra0, dec0)."""
    dra = (ra - ra0 + 180.0) % 360.0 - 180.0
    return abs(dra) * math.cos(math.radians(dec0)) <= half and abs(dec - dec0) <= half


def check_mer(rows, ra0, dec0):
    """Stop when the MER rows do not reach the edges of the Gaia box, since its pairs would count as lost."""
    half = gp.BOX_DEG / 2
    pos = [(float(r["ra"]), float(r["dec"])) for r in rows]
    x = [((ra - ra0 + 180.0) % 360.0 - 180.0) * math.cos(math.radians(dec0)) for ra, _ in pos]
    y = [dec - dec0 for _, dec in pos]
    if not pos or min(x) > -half or max(x) < half or min(y) > -half or max(y) < half:
        raise ValueError(f"the {len(pos)} MER sources do not cover the box at {ra0}, {dec0}")


def save(path, text):
    with open(path + ".tmp", "w", newline="") as f:
        f.write(text)
    os.replace(path + ".tmp", path)


def rows_of(text):
    reader = csv.DictReader(io.StringIO(text))
    return reader.fieldnames or [], list(reader)


def write_rows(path, fields, rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fields, extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
    save(path, buf.getvalue())


def fetch_box(folder, box, get_gaia, get_mer):
    """Fetch what is missing for one box. Returns (gaia path, mer path)."""
    name, ra0, dec0 = box
    q = gp.build_queries(ra0, dec0)
    gaia, mer = (os.path.join(folder, f"{name}_{k}.csv") for k in ("gaia", "mer"))
    if not os.path.exists(mer):
        text = get_mer(q["query2"])
        check_mer(rows_of(text)[1], ra0, dec0)
        save(mer, text)
    if not os.path.exists(gaia):
        fields, rows = rows_of(get_gaia(q["query1"]))
        missing = [c for c in gp.GAIA_COLS if c not in fields]
        if missing:
            raise ValueError(f"Gaia answer lacks the columns {', '.join(missing)}")
        keep = [r for r in rows if inside(float(r["ra1"]), float(r["dec1"]), ra0, dec0, gp.BOX_DEG / 2)]
        write_rows(gaia, fields, keep)
    return gaia, mer


def run(folder, chosen, get_gaia=fetch_gaia, get_mer=fetch_mer):
    """Fetch the boxes, merge them and run the pair test. Returns the report text."""
    folder = os.path.expanduser(folder)
    os.makedirs(os.path.join(folder, "boxes"), exist_ok=True)
    paths, failed = [], []
    for k, box in enumerate(chosen):
        try:
            paths.append(fetch_box(os.path.join(folder, "boxes"), box, get_gaia, get_mer))
            print(f"{k + 1}/{len(chosen)} {box[0]}: done", flush=True)
        except Exception as e:  # fetched again on the next run
            print(f"{k + 1}/{len(chosen)} {box[0]}: failed {type(e).__name__} {e}", flush=True)
            failed.append(box[0])
    if failed:
        raise SystemExit(f"{len(failed)} of {len(chosen)} boxes failed, no report; run the same command again")
    n = len(chosen)
    merged = []
    for kind, column in (("gaia", 0), ("mer", 1)):
        fields, rows = [], []
        for p in paths:
            with open(p[column], newline="") as f:
                got = rows_of(f.read())
            fields = fields or got[0]
            rows += got[1]
        merged.append(os.path.join(folder, f"{kind}_{n}.csv"))
        write_rows(merged[-1], fields, rows)  # repeats across boxes are removed by the pair test, by id
    args = ["--gaia", merged[0], "--mer", merged[1], "--drop-spurious", "--drop-dq-mask", "default",
            "--out", os.path.join(folder, f"classes_{n}.csv")]
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        gp.main(args)
    report = f"{n} boxes of {gp.BOX_DEG} deg, {n * gp.BOX_DEG ** 2:g} deg2\n" + out.getvalue()
    save(os.path.join(folder, f"report_{n}.txt"), report)
    return report


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dir", help="folder for the boxes and the results")
    p.add_argument("--nx", type=int, default=8, help="boxes along RA")
    p.add_argument("--ny", type=int, default=5, help="boxes along Dec")
    p.add_argument("--max-boxes", type=int, help="only the first n boxes")
    p.add_argument("--ra-start", type=float, default=RA_START)
    p.add_argument("--dec-start", type=float, default=DEC_START)
    p.add_argument("--plan", action="store_true", help="list the boxes and send nothing")
    a = p.parse_args(argv)
    if min(a.nx, a.ny, 1 if a.max_boxes is None else a.max_boxes) < 1:
        p.error("--nx, --ny and --max-boxes must be at least 1")
    chosen = boxes(a.nx, a.ny, a.ra_start, a.dec_start)[: a.max_boxes]
    if a.plan:
        for name, ra, dec in chosen:
            print(name)
        print(f"{len(chosen)} boxes, {len(chosen) * gp.BOX_DEG ** 2:g} deg2")
        return 0
    if not a.dir:
        p.error("--dir is needed")
    print(run(a.dir, chosen))
    return 0


if __name__ == "__main__":
    main()
