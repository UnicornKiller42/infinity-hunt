"""Gaia DR3 pair test for MER close-pair completeness, offline part (docs/GAIA_PAIR_TEST_PLAN.md).

I read Gaia pairs (the columns of Query 1) and MER sources (the columns of Query 2) from two local CSV files,
propagate the Gaia positions to the MER epoch, classify every pair and print recovery shares with Wilson
intervals. This script never contacts the network. --print-queries only prints the ADQL text.

Usage:
  python scripts/gaia_pair_test.py --print-queries [--ra0 46.68 --dec0 -49.35]
  python scripts/gaia_pair_test.py --gaia pairs.csv --mer mer.csv [--mer-epoch 2025.0] [--radius 0.3]
                                   [--drop-spurious] [--drop-dq-mask default] [--max-ruwe 1.4] [--out classes.csv]

Classes:
  recovered  both members have a MER match within the radius, and the two matches are different objects
  merged     both members match, but only one object between them
  lost_one   only one member has a match
  lost_both  neither member has a match (look at these by eye: saturation, mask or edge)
  shredded   recovered, but a third MER source lies within 1 arcsec of the pair midpoint
The headline share counts "recovered" only. The upper share adds "shredded". Lost pairs stay in the denominator.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import math
import pathlib
import sys

import numpy as np


def _load_scan_dr1():
    """scripts/ is not a package, so I load the sibling file by path."""
    path = pathlib.Path(__file__).resolve().with_name("scan_dr1.py")
    spec = importlib.util.spec_from_file_location("scan_dr1_for_gaia", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_scan = _load_scan_dr1()

GAIA_EPOCH = 2016.0
MER_EPOCH = 2025.0  # assumed, about 9 years after Gaia; the real epoch is UNVERIFIED
RADIUS = 0.3
CHECK_RADII = (0.15, 0.3, 0.5)
SHRED_RADIUS = 1.0
MID_RADIUS = 0.5
OFFSET_ARCSEC = 30.0
SEP_EDGES = (0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0)
G_MIN, G_SPLIT, G_MAX = 17.0, 19.0, 21.0
CLASSES = ("recovered", "merged", "lost_one", "lost_both", "shredded")
GAIA_COLS = ("id1", "id2", "ra1", "dec1", "ra2", "dec2", "g1", "g2", "pmra1", "pmdec1", "pmra2", "pmdec2",
             "aps1", "aps2")


BOX_DEG = 0.5
MARGIN_DEG = 35.0 / 3600  # MER box wider on each side, for the control positions 30 arcsec away


def cone_radius(half_side: float) -> float:
    """Radius in deg of a cone that holds a square box of this half side (with 1% spare)."""
    return 1.01 * math.sqrt(2) * half_side


def build_queries(ra0: float, dec0: float) -> dict[str, str]:
    """ADQL text of Queries 0 to 2 of the plan for one box of 0.5 deg. Text only, nothing is sent.

    Queries 1 and 2 ask for the cone around the box, because services differ in how they read an ADQL BOX.
    """
    q0 = "SELECT table_name FROM TAP_SCHEMA.tables WHERE table_name LIKE 'euclid_dr1_mer%'"
    dist = "DISTANCE(POINT('ICRS', a.ra, a.dec), POINT('ICRS', b.ra, b.dec))*3600.0"
    pair_cols = ", ".join(f"{t}.{c} AS {n}{i}" for c, n in (
        ("ra", "ra"), ("dec", "dec")) for t, i in (("a", 1), ("b", 2)))
    more = ", ".join(f"a.{c} AS {n}1, b.{c} AS {n}2" for c, n in (
        ("phot_g_mean_mag", "g"), ("pmra", "pmra"), ("pmdec", "pmdec"), ("parallax", "plx"),
        ("astrometric_params_solved", "aps"), ("ruwe", "ruwe")))
    q1 = (f"SELECT a.source_id AS id1, b.source_id AS id2, {pair_cols}, {more}, {dist} AS sep_arcsec "
          "FROM gaiadr3.gaia_source AS a JOIN gaiadr3.gaia_source AS b "
          "ON 1 = CONTAINS(POINT('ICRS', b.ra, b.dec), CIRCLE('ICRS', a.ra, a.dec, 2.0/3600.0)) "
          "WHERE a.source_id < b.source_id "
          f"AND 1 = CONTAINS(POINT('ICRS', a.ra, a.dec), CIRCLE('ICRS', {ra0}, {dec0}, "
          f"{cone_radius(BOX_DEG / 2):.6f})) "
          f"AND a.phot_g_mean_mag < {G_MAX:g} AND b.phot_g_mean_mag < {G_MAX:g} "
          f"AND a.phot_g_mean_mag > {G_MIN:g} AND b.phot_g_mean_mag > {G_MIN:g} "
          f"AND {dist} BETWEEN 0.5 AND 2.0")
    q2 = ("SELECT object_id, ra, dec, flux_vis_psf, flux_detection_total, spurious_flag, det_quality_flag, "
          f"deblended_flag FROM {_scan.CATALOGUE} WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), "
          f"CIRCLE('ICRS', {ra0}, {dec0}, {cone_radius(BOX_DEG / 2 + MARGIN_DEG):.6f}))")
    return {"query0": q0, "query1": q1, "query2": q2}


def _num(v) -> float:
    try:
        return float(v)
    except (TypeError, ValueError):
        return float("nan")


def _read(path, need):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        have = set(reader.fieldnames or [])
        missing = [c for c in need if c not in have]
        if missing:
            raise ValueError(f"{path}: missing columns {', '.join(missing)}")
        return list(reader), have


def load_gaia(path) -> list[dict]:
    """Pairs with both G inside 17 to 21 and separation 0.5 to 2 arcsec, each (id1, id2) only once."""
    rows, _ = _read(path, GAIA_COLS)
    out, seen = [], set()
    for r in rows:
        key = frozenset((r["id1"].strip(), r["id2"].strip()))
        if key in seen:
            continue
        seen.add(key)
        p = {c: _num(r[c]) for c in GAIA_COLS[2:]}
        p["id1"], p["id2"] = r["id1"].strip(), r["id2"].strip()
        p["ruwe1"], p["ruwe2"] = _num(r.get("ruwe1")), _num(r.get("ruwe2"))
        p["sep"] = separation(p["ra1"], p["dec1"], p["ra2"], p["dec2"])
        in_g = all(G_MIN <= p[k] <= G_MAX for k in ("g1", "g2"))
        if in_g and SEP_EDGES[0] - 1e-6 <= p["sep"] <= SEP_EDGES[-1] + 1e-6:
            # 2 parameters solved is aps == 3; a missing proper motion is treated the same way
            p["two_param"] = any(p[f"aps{i}"] == 3 or not math.isfinite(p[f"pmra{i}"] + p[f"pmdec{i}"])
                                 for i in (1, 2))
            out.append(p)
    return out


def load_mer(path, id_col="object_id", drop_spurious=False, dq_mask=0) -> dict:
    """MER sources as arrays. The optional cuts remove sources before matching, so a cut member counts as lost.
    Rows with a repeated id (overlapping boxes) are kept once."""
    dq_mask = _scan.parse_dq_mask(dq_mask)
    need = [id_col, "ra", "dec"] + (["spurious_flag"] if drop_spurious else []) \
        + (["det_quality_flag"] if dq_mask else [])
    rows, _ = _read(path, need)
    uniq = list({r[id_col].strip(): r for r in rows}.items())
    ids = np.array([k for k, _ in uniq], dtype=object)
    ra = np.array([_num(r["ra"]) for _, r in uniq])
    dec = np.array([_num(r["dec"]) for _, r in uniq])
    keep = np.isfinite(ra) & np.isfinite(dec)
    if drop_spurious:
        keep &= np.array([_num(r["spurious_flag"]) != 1 for _, r in uniq], bool)
    if dq_mask and uniq:
        dq = np.array([_num(r["det_quality_flag"]) for _, r in uniq])
        keep &= ~_scan.dq_drop(dq, np.zeros(len(dq)), dq_mask)
    return {"id": ids[keep], "ra": ra[keep], "dec": dec[keep]}


def _xyz(ra, dec):
    ra, dec = np.radians(np.asarray(ra, float)), np.radians(np.asarray(dec, float))
    return np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], axis=-1)


def _chord(arcsec):
    return 2 * math.sin(math.radians(arcsec / 3600) / 2)


def separation(ra1, dec1, ra2, dec2) -> float:
    """Great circle distance in arcsec."""
    d = float(np.linalg.norm(_xyz(ra1, dec1) - _xyz(ra2, dec2)))
    return math.degrees(2 * math.asin(min(d / 2, 1.0))) * 3600


def propagate(ra, dec, pmra, pmdec, years):
    """Position after `years`. pmra (which includes cos dec) and pmdec are in mas per year. No motion if unknown."""
    if not math.isfinite(pmra + pmdec):
        return ra, dec
    return ((ra + pmra * years / 3.6e6 / math.cos(math.radians(dec))) % 360.0, dec + pmdec * years / 3.6e6)


def make_tree(mer):
    from scipy.spatial import cKDTree

    return cKDTree(_xyz(mer["ra"], mer["dec"]).reshape(-1, 3))


def classify(pos1, pos2, tree, radius=RADIUS) -> tuple[str, bool]:
    """(class, MER source near the midpoint) for one pair of (ra, dec) positions.

    The second value only matters for lost pairs: a blend can sit between two stars, farther than the matching
    radius from both, and then it shows up as lost although something is listed there.
    """
    v1, v2 = _xyz(*pos1), _xyz(*pos2)
    mid = (v1 + v2) / np.linalg.norm(v1 + v2)
    m1 = tree.query_ball_point(v1, _chord(radius))
    m2 = tree.query_ball_point(v2, _chord(radius))
    near_mid = bool(tree.query_ball_point(mid, _chord(MID_RADIUS)))
    if not m1 and not m2:
        return "lost_both", near_mid
    if not m1 or not m2:
        return "lost_one", near_mid
    options = [(a, b) for a in m1 for b in m2 if a != b]
    if not options:
        return "merged", near_mid
    used = set(min(options, key=lambda ab: np.linalg.norm(tree.data[ab[0]] - v1)
                   + np.linalg.norm(tree.data[ab[1]] - v2)))
    third = set(tree.query_ball_point(mid, _chord(SHRED_RADIUS))) - used
    return ("shredded" if third else "recovered"), near_mid


def classify_all(pairs, mer, radius=RADIUS, mer_epoch=MER_EPOCH, seed=1) -> list[dict]:
    """Classify every pair at its own place and again 30 arcsec away in a random direction (the control).
    The same seed gives the same directions for every radius and cut."""
    tree = make_tree(mer)
    rng = np.random.default_rng(seed)
    angles = rng.uniform(0, 2 * math.pi, len(pairs))
    years = mer_epoch - GAIA_EPOCH
    out = []
    for p, th in zip(pairs, angles):
        pos = [propagate(p[f"ra{i}"], p[f"dec{i}"], p[f"pmra{i}"], p[f"pmdec{i}"], years) for i in (1, 2)]
        d_dec = OFFSET_ARCSEC * math.sin(th) / 3600
        d_ra = OFFSET_ARCSEC * math.cos(th) / 3600 / math.cos(math.radians(pos[0][1]))
        shifted = [((ra + d_ra) % 360.0, dec + d_dec) for ra, dec in pos]
        cls, near = classify(*pos, tree, radius)
        out.append({**p, "cls": cls, "near_mid": near, "control": classify(*shifted, tree, radius)[0],
                    "g_faint": max(p["g1"], p["g2"]),
                    "ratio": 10 ** (0.4 * abs(p["g1"] - p["g2"]))})
    return out


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval for k successes out of n (95% by default). (nan, nan) for n = 0."""
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def summarise(rows) -> dict:
    n = len(rows)
    count = {c: sum(r["cls"] == c for r in rows) for c in CLASSES}
    k = count["recovered"]
    share = (lambda x: x / n) if n else (lambda x: float("nan"))
    lo, hi = wilson(k, n)
    return {"n": n, **count, "share": share(k), "lo": lo, "hi": hi, "upper": share(k + count["shredded"]),
            "merged_share": share(count["merged"]), "lost_share": share(count["lost_one"] + count["lost_both"]),
            "lost_mid": sum(r["cls"].startswith("lost") and r["near_mid"] for r in rows),
            "control": share(sum(r["control"] == "recovered" for r in rows)),
            "control_upper": share(sum(r["control"] in ("recovered", "shredded") for r in rows))}


def _in(lo, hi, key="sep", closed_hi=False):
    top = hi >= SEP_EDGES[-1] or closed_hi
    slack = 1e-6 if key == "sep" else 0.0

    def f(r):
        v = r[key]
        return lo - slack <= v and (v <= hi + slack if top else v < hi - slack)

    return f


def table_groups(rows) -> list[tuple[str, list[dict]]]:
    """(label, pairs) for every printed row. Pairs with a 2-parameter member only enter the rows named for them."""
    main_ = [r for r in rows if not r["two_param"]]
    two = [r for r in rows if r["two_param"]]
    out = [(f"sep {a:.2f}-{b:.2f}" + (" (upper bound)" if b <= 1.0 else ""), list(filter(_in(a, b), main_)))
           for a, b in zip(SEP_EDGES[:-1], SEP_EDGES[1:])]
    for label, lo, hi in (("headline 1.0-2.0", 1.0, 2.0), ("0.5-1.0 (upper bound)", 0.5, 1.0)):
        part = list(filter(_in(lo, hi), main_))
        out += [(label, part),
                ("  G 17-19 (fainter)", [r for r in part if r["g_faint"] <= G_SPLIT]),
                ("  G 19-21 (fainter)", [r for r in part if r["g_faint"] > G_SPLIT]),
                ("  G 17-20 (both)", [r for r in part if r["g_faint"] <= 20.0]),
                ("  flux ratio < 2", [r for r in part if r["ratio"] < 2]),
                ("  flux ratio >= 2", [r for r in part if r["ratio"] >= 2])]
    out += [("2-param 0.5-0.7", [r for r in two if r["sep"] < 0.7]),
            ("2-param 0.7-2.0", [r for r in two if r["sep"] >= 0.7])]
    return out


def format_table(rows) -> str:
    head = (f"{'group':<28}{'n':>5}{'rec':>5}{'mrg':>5}{'l1':>5}{'l2':>5}{'shr':>5}{'recovered':>10}"
            f"{'95% Wilson':>13}{'upper':>7}{'merged':>8}{'lost':>6}{'l+mid':>6}{'ctrl':>6}{'ctrl_up':>8}")
    lines = [head]

    def f(x):
        return "-" if math.isnan(x) else f"{x:.2f}"

    for label, part in table_groups(rows):
        s = summarise(part)
        ci = "-" if not s["n"] else f"{s['lo']:.2f}-{s['hi']:.2f}"
        lines.append(f"{label:<28}{s['n']:>5}" + "".join(f"{s[c]:>5}" for c in CLASSES)
                     + f"{f(s['share']):>10}{ci:>13}{f(s['upper']):>7}{f(s['merged_share']):>8}"
                     + f"{f(s['lost_share']):>6}{s['lost_mid']:>6}{f(s['control']):>6}{f(s['control_upper']):>8}")
    return "\n".join(lines)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--gaia", help="CSV of Gaia pairs with the column names of Query 1")
    p.add_argument("--mer", help="CSV of MER sources with the column names of Query 2")
    p.add_argument("--id-col", default="object_id", help="MER id column (object_id is UNVERIFIED)")
    p.add_argument("--mer-epoch", type=float, default=MER_EPOCH, help="epoch of the MER positions (assumed)")
    p.add_argument("--radius", type=float, default=RADIUS, help="matching radius in arcsec")
    p.add_argument("--drop-spurious", action="store_true", help="also show a table without spurious MER sources")
    p.add_argument("--drop-dq-mask", type=_scan.parse_dq_mask, default=0, metavar="MASK",
                   help="also show a table without MER sources with det_quality_flag & MASK (or 'default')")
    p.add_argument("--max-ruwe", type=float, help="check run: drop pairs with a member above this ruwe")
    p.add_argument("--seed", type=int, default=1, help="seed for the directions of the offset control")
    p.add_argument("--out", help="write one line per pair with its class (uncut MER list)")
    p.add_argument("--print-queries", action="store_true", help="print the ADQL of the plan and exit")
    p.add_argument("--ra0", type=float, default=46.68, help="box centre for --print-queries")
    p.add_argument("--dec0", type=float, default=-49.35, help="box centre for --print-queries")
    a = p.parse_args(argv)

    if a.print_queries:
        for name, q in build_queries(a.ra0, a.dec0).items():
            print(f"-- {name}\n{q}\n")
        return 0
    if not a.gaia or not a.mer:
        p.error("--gaia and --mer are both needed (or use --print-queries)")

    pairs = load_gaia(a.gaia)
    if a.max_ruwe is not None:
        if any(not math.isfinite(r["ruwe1"] + r["ruwe2"]) for r in pairs):
            print("note: pairs without a ruwe value are dropped by --max-ruwe")
        pairs = [r for r in pairs if r["ruwe1"] <= a.max_ruwe and r["ruwe2"] <= a.max_ruwe]
    print(f"{len(pairs)} Gaia pairs in range, MER epoch {a.mer_epoch} (assumed unless given), "
          f"matching radius {a.radius} arcsec")

    runs = [("all MER sources", {})]
    if a.drop_spurious or a.drop_dq_mask:
        runs.append((f"cut MER sources (drop_spurious={a.drop_spurious}, dq_mask={a.drop_dq_mask})",
                     {"drop_spurious": a.drop_spurious, "dq_mask": a.drop_dq_mask}))
    for title, cuts in runs:
        mer = load_mer(a.mer, a.id_col, **cuts)
        rows = classify_all(pairs, mer, a.radius, a.mer_epoch, a.seed)
        print(f"\n== {title}: {len(mer['id'])} sources")
        print(format_table(rows))
        print("radius check (headline 1.0-2.0, without 2-param pairs):")
        for radius in CHECK_RADII:
            other = classify_all(pairs, mer, radius, a.mer_epoch, a.seed)
            s = summarise([r for r in other if not r["two_param"] and _in(1.0, 2.0)(r)])
            print(f"  {radius:.2f} arcsec: n={s['n']} recovered={s['share']:.2f} upper={s['upper']:.2f} "
                  f"control={s['control']:.2f}")
        if not cuts and a.out:
            cols = ["id1", "id2", "sep", "g_faint", "ratio", "two_param", "cls", "near_mid", "control"]
            with open(a.out, "w", newline="") as f:
                w = csv.DictWriter(f, cols, extrasaction="ignore")
                w.writeheader()
                w.writerows(rows)
    print("\nrec/mrg/l1/l2/shr: recovered, merged, lost one, lost both, shredded. l+mid: lost pairs with a MER "
          "source within 0.5 arcsec of the midpoint. ctrl: chance share at a 30 arcsec offset (not subtracted).")
    print("All shares are about point-source pairs only.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
