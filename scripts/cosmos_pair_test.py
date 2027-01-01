"""COSMOS2025 truth-set test of MER close pairs (DECISIONS_NEEDED.md item 6, docs/LITERATURE_ROUND_70.md).

I take every pair at 0.3 to 2 arcsec from a local copy of the COSMOS2025 catalogue (FITS or CSV) and report
the share that MER lists as two sources, by separation and flux ratio. MER comes from a saved CSV answer
(object_id, ra, dec, spurious_flag). Only --fetch touches the network, and only when the --mer file is
missing: it then asks IRSA for the deep-mode sources around the catalogue and saves them there.

COSMOS names checked on 2027-01-01 against the web pages only, not against the file:
- ra, dec, flux_model_f115w [microJy], group_id, flag_blend, flag_star, warn_flag (0 good, 1 to 6 problems): all
  listed under the first extension in the README, https://cosmos2025.iap.fr/catalog.html
- that extension is HDU 1: hdu.info() output in
  https://cosmos2025.iap.fr/tutorials/catalog_usage_tutorial.html
The README describes flag_star as overlap with the NIRCam star mask, not as a star classification, so "star" below
means that flag. Unverified: that the v1.1 file matches these pages, that group_id is unique across tiles, and
that the MER deep table has the columns of the wide one. Every name is an option, --list-columns prints what the
file holds, and "none" turns off group, blend, star or warn.

Depth: a pair counts only when both members are brighter than a flux limit. Without --min-flux I take the
limit from COSMOS sources with no neighbour within 2 arcsec: the faintest flux from which MER has a match for
at least 90% of them in every well filled bin. A miss is then a deblending miss more than a depth miss.

recovered = one MER source near each member; shredded = the same with a third MER source within 1 arcsec of
the midpoint; merged = one MER source for both; lost = a member has none. COSMOS2025 may itself merge or
split pairs, so its pair list is not the truth in every case. A MER source that lies closer to a third COSMOS
source above the flux limit (stars included) than to both members belongs to that source: it counts neither for a
member nor as a shred. The chance control does not apply this rule.
"""
from __future__ import annotations

import argparse
import csv
import math
import os

import numpy as np

import gaia_pair_test as gp

SEP_EDGES = (0.3, 0.5, 0.8, 1.2, 2.0)
RATIO_EDGES = (1.0, 2.0, 4.0, 10.0)
RADIUS = 0.5  # step 4 of the plan in round 70
TABLE = "euclid_dr1_mer_catalogue_deep_mode"
ROLES = {"ra": "ra", "dec": "dec", "flux": "flux_model_f115w", "group": "group_id", "blend": "flag_blend",
         "star": "flag_star", "warn": "warn_flag"}
OPTIONAL = ("group", "blend", "star", "warn")


def read_columns(path, hdu=1) -> dict:
    """Columns of a CSV file or of one FITS table extension, by name."""
    if path.lower().endswith(".csv"):
        with open(path, newline="") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        return {c: [r[c] for r in rows] for c in reader.fieldnames or []}
    from astropy.io import fits

    hdul = fits.open(path, memmap=True)
    data = hdul[hdu].data
    return {c: data[c] for c in data.columns.names}


def _numbers(values) -> np.ndarray:
    a = np.asarray(values)
    if a.ndim != 1:
        raise ValueError("a column holds more than one value per row, pick another")
    if a.dtype.kind in "OSU":
        words = {"true": 1.0, "false": 0.0}
        return np.array([words.get(str(v).strip().lower(), gp._num(v)) for v in a])
    return a.astype(float)


def pick(cols, name, path) -> np.ndarray:
    """The column of this name, ignoring case."""
    by_lower = {c.lower(): c for c in cols}
    if name.lower() not in by_lower:
        raise ValueError(f"{path}: no column {name} (--list-columns shows the names)")
    return _numbers(cols[by_lower[name.lower()]])


def load_cosmos(path, names=ROLES, hdu=1) -> dict:
    cols = read_columns(path, hdu)
    out = {}
    for role, name in names.items():
        if not (role in OPTIONAL and name.lower() == "none"):
            out[role] = pick(cols, name, path)
    return out


def load_mer(paths, id_col="object_id", ra_col="ra", dec_col="dec", keep_spurious=False) -> dict:
    """MER sources of one or more CSV files, each id once, without spurious_flag = 1."""
    seen = {}
    for path in paths:
        with open(path, newline="") as f:
            reader = csv.DictReader(f)
            missing = [c for c in (id_col, ra_col, dec_col) if c not in (reader.fieldnames or [])]
            if missing:
                raise ValueError(f"{path}: missing columns {', '.join(missing)}")
            for r in reader:
                seen[r[id_col].strip()] = r
    rows = [r for r in seen.values() if keep_spurious or gp._num(r.get("spurious_flag")) != 1]
    ra = np.array([gp._num(r[ra_col]) for r in rows])
    dec = np.array([gp._num(r[dec_col]) for r in rows])
    ok = np.isfinite(ra) & np.isfinite(dec)
    if not ok.any():
        raise ValueError("no MER source with a position")
    return {"ra": ra[ok], "dec": dec[ok]}


def mer_query(ra, dec) -> str:
    """One cone that holds all catalogue positions, with 1 arcmin to spare."""
    xyz = gp._xyz(ra, dec)
    c = xyz.mean(axis=0)
    c /= np.linalg.norm(c)
    ra0 = math.degrees(math.atan2(c[1], c[0])) % 360.0
    dec0 = math.degrees(math.asin(c[2]))
    radius = math.degrees(2 * math.asin(min(np.linalg.norm(xyz - c, axis=1).max() / 2, 1.0))) + 1 / 60
    return (f"SELECT object_id, ra, dec, spurious_flag FROM {TABLE} WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), "
            f"CIRCLE('ICRS', {ra0:.6f}, {dec0:.6f}, {radius:.6f}))")


def fetch_mer(path, ra, dec, get=None):
    """Save the IRSA answer to path, only if it arrived complete."""
    import gaia_fetch

    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    gaia_fetch.save(path, (get or gaia_fetch.fetch_mer)(mer_query(ra, dec)))


def select_sources(cat, max_warn=4) -> np.ndarray:
    """Rows with a position and a positive flux that are not stars and have warn_flag below max_warn."""
    keep = np.isfinite(cat["ra"]) & np.isfinite(cat["dec"]) & np.isfinite(cat["flux"]) & (cat["flux"] > 0)
    if "star" in cat:
        keep &= cat["star"] != 1
    if "warn" in cat:
        keep &= ~(cat["warn"] >= max_warn)
    return keep


def depth_limit(flux, found, share=0.9, min_n=20, step=0.2) -> float:
    """Lower edge of the faintest log10 flux bin from which every bin with min_n sources reaches the share."""
    k = np.floor(np.log10(flux) / step).astype(int)
    limit = None
    for b in sorted(set(k.tolist()), reverse=True):
        n = int((k == b).sum())
        if n < min_n:
            continue
        if found[k == b].mean() < share:
            break
        limit = 10 ** (b * step)
    if limit is None:
        raise ValueError("MER does not reach the share for isolated sources at any flux, set --min-flux")
    return limit


def make_pairs(cat, keep, max_ratio=10.0) -> list[dict]:
    """All pairs of kept sources inside the separation range and up to max_ratio."""
    from scipy.spatial import cKDTree

    idx = np.nonzero(keep)[0]
    if len(idx) < 2:
        return []
    xyz = gp._xyz(cat["ra"][idx], cat["dec"][idx])
    found = cKDTree(xyz).query_pairs(gp._chord(SEP_EDGES[-1] + 1e-4), output_type="ndarray")
    out = []
    for a, b in found:
        i, j = idx[a], idx[b]
        sep = math.degrees(2 * math.asin(np.linalg.norm(xyz[a] - xyz[b]) / 2)) * 3600
        ratio = max(cat["flux"][i], cat["flux"][j]) / min(cat["flux"][i], cat["flux"][j])
        if not SEP_EDGES[0] - 1e-4 <= sep <= SEP_EDGES[-1] + 1e-4 or ratio > max_ratio:
            continue
        p = {"i": int(i), "j": int(j), "sep": sep, "ratio": float(ratio),
             "pos": [(float(cat["ra"][x]), float(cat["dec"][x])) for x in (i, j)]}
        p["group"] = bool(cat["group"][i] == cat["group"][j]) if "group" in cat else None
        p["blend"] = bool(cat["blend"][i] > 0 or cat["blend"][j] > 0) if "blend" in cat else None
        out.append(p)
    return out


def mer_hosts(cat, tree, min_flux, max_warn=4) -> np.ndarray:
    """For every MER source the row of the nearest catalogue source that MER could list, stars included."""
    from scipy.spatial import cKDTree

    idx = np.nonzero(select_sources({k: v for k, v in cat.items() if k != "star"}, max_warn)
                     & (cat["flux"] >= min_flux))[0]
    if not len(idx):
        return np.full(tree.n, -1)
    return idx[cKDTree(gp._xyz(cat["ra"][idx], cat["dec"][idx])).query(tree.data)[1]]


def _own_tree(p, tree, hosts, radius):
    """The MER sources around a pair without those of a third catalogue source."""
    from scipy.spatial import cKDTree

    mid = gp._xyz(*p["pos"][0]) + gp._xyz(*p["pos"][1])
    reach = SEP_EDGES[-1] / 2 + max(radius, gp.SHRED_RADIUS, gp.MID_RADIUS) + 0.1
    near = tree.query_ball_point(mid / np.linalg.norm(mid), gp._chord(reach))
    own = [m for m in near if hosts[m] in (p["i"], p["j"])]
    return cKDTree(tree.data[own].reshape(-1, 3))


def classify_pairs(pairs, tree, radius=RADIUS, seed=1, hosts=None) -> list[dict]:
    """Class of every pair at its place and 30 arcsec away in a random direction (the chance control)."""
    angles = np.random.default_rng(seed).uniform(0, 2 * math.pi, len(pairs))
    out = []
    for p, th in zip(pairs, angles):
        d_dec = gp.OFFSET_ARCSEC * math.sin(th) / 3600
        d_ra = gp.OFFSET_ARCSEC * math.cos(th) / 3600 / math.cos(math.radians(p["pos"][0][1]))
        shifted = [((ra + d_ra) % 360.0, dec + d_dec) for ra, dec in p["pos"]]
        local = tree if hosts is None else _own_tree(p, tree, hosts, radius)
        cls, near = gp.classify(*p["pos"], local, radius)
        out.append({**p, "cls": cls, "near_mid": near, "control": gp.classify(*shifted, tree, radius)[0]})
    return out


def _between(rows, key, lo, hi, edges):
    top = edges[-1]
    return [r for r in rows if (lo <= r[key] or lo == edges[0]) and (r[key] < hi or hi == top)]


def table_groups(rows) -> list[tuple[str, list[dict]]]:
    seps = [(a, b) for a, b in zip(SEP_EDGES[:-1], SEP_EDGES[1:])]
    ratios = [(a, b) for a, b in zip(RATIO_EDGES[:-1], RATIO_EDGES[1:])]
    spans = seps + [(0.6, 2.0), (SEP_EDGES[0], SEP_EDGES[-1])]
    out = []
    for a, b in spans:
        part = _between(rows, "sep", a, b, SEP_EDGES)
        out.append((f"sep {a:.1f}-{b:.1f}", part))
        for c, d in ratios:
            high = [r for r in part if c <= r["ratio"] and (r["ratio"] < d or d == RATIO_EDGES[-1])]
            out.append((f"  ratio {c:g}-{d:g}" if d != RATIO_EDGES[-1] else f"  ratio {c:g} and up", high))
    for key, label in (("group", "one SE++ group"), ("blend", "a flag_blend member")):
        if rows and rows[0][key] is not None:
            out += [(label, [r for r in rows if r[key]]), ("not " + label, [r for r in rows if not r[key]])]
    return out


def format_table(rows) -> str:
    lines = [f"{'group':<26}{'n':>6}{'two':>6}{'95% Wilson':>12}{'+shred':>8}{'merged':>8}{'lost':>6}"
             f"{'l+mid':>7}{'ctrl':>6}"]

    def f(x):
        return "-" if math.isnan(x) else f"{x:.2f}"

    for label, part in table_groups(rows):
        s = gp.summarise(part)
        ci = f"{s['lo']:.2f}-{s['hi']:.2f}" if s["n"] else "-"
        lines.append(f"{label:<26}{s['n']:>6}{f(s['share']):>6}{ci:>12}{f(s['upper']):>8}"
                     f"{f(s['merged_share']):>8}{f(s['lost_share']):>6}{s['lost_mid']:>7}{f(s['control']):>6}")
    return "\n".join(lines)


def run(cat, mer, radius=RADIUS, min_flux=None, max_ratio=10.0, max_warn=4, cover=10.0, seed=1):
    """(report text, classified pairs)."""
    from scipy.spatial import cKDTree

    tree = gp.make_tree(mer)
    keep = select_sources(cat, max_warn)
    good = np.nonzero(keep)[0]
    xyz = gp._xyz(cat["ra"][good], cat["dec"][good]).reshape(-1, 3)
    covered = np.zeros(len(keep), bool)  # MER lists something nearby, so the place is inside its area
    covered[good] = tree.query(xyz, distance_upper_bound=gp._chord(cover))[0] < np.inf
    lines = [f"{len(keep)} catalogue rows, {len(good)} kept (not a star, warn_flag below {max_warn}, flux above 0), "
             f"{int(covered.sum())} of them with a MER source within {cover:g} arcsec; {len(mer['ra'])} MER sources"]
    if min_flux is None:
        finite = np.isfinite(cat["ra"]) & np.isfinite(cat["dec"])
        everything = cKDTree(gp._xyz(cat["ra"][finite], cat["dec"][finite]).reshape(-1, 3))
        alone = np.array([len(x) == 1 for x in everything.query_ball_point(xyz, gp._chord(2.0))], bool)
        alone &= covered[good]
        near = tree.query(xyz[alone], distance_upper_bound=gp._chord(radius))[0] < np.inf
        min_flux = depth_limit(cat["flux"][good][alone], near)
        source = f"from {int(alone.sum())} isolated sources"
    else:
        source = "set by hand"
    pairs = make_pairs(cat, keep & covered & (cat["flux"] >= min_flux), max_ratio)
    hosts = mer_hosts(cat, tree, min_flux, max_warn)
    rows = classify_pairs(pairs, tree, radius, seed, hosts)
    lines.append(f"flux limit for both members {min_flux:.4g} (unit of the flux column), {source}; "
                 f"flux ratio up to {max_ratio:g}; matching radius {radius:g} arcsec; {len(rows)} pairs")
    lines += ["", format_table(rows), "", "radius check (sep 0.6-2.0):"]
    for r in gp.CHECK_RADII:
        s = gp.summarise(_between(classify_pairs(pairs, tree, r, seed, hosts), "sep", 0.6, 2.0, SEP_EDGES))
        lines.append(f"  {r:.2f} arcsec: n={s['n']} two={s['share']:.2f} +shred={s['upper']:.2f} "
                     f"control={s['control']:.2f}")
    lines += ["", "two: MER has one source near each member. +shred: also those with a third MER source near the "
              "midpoint. l+mid: lost pairs with a MER source within 0.5 arcsec of the midpoint. ctrl: chance share "
              "of 'two' at a 30 arcsec offset (not subtracted).",
              "A MER source closer to a third catalogue source than to both members is not counted (not in ctrl).",
              "COSMOS2025 may itself merge or split pairs. The result holds for deep mode only."]
    return "\n".join(lines) + "\n", rows


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cosmos", required=True, help="COSMOS2025 catalogue, FITS or CSV")
    p.add_argument("--hdu", type=int, default=1, help="FITS extension with the columns")
    p.add_argument("--list-columns", action="store_true", help="print the column names of --cosmos and exit")
    for role, name in ROLES.items():
        p.add_argument(f"--{role}-col", default=name, help=f"catalogue column (default {name})")
    p.add_argument("--mer", nargs="+", help="saved MER answer(s), CSV")
    p.add_argument("--mer-id-col", default="object_id")
    p.add_argument("--mer-ra-col", default="ra")
    p.add_argument("--mer-dec-col", default="dec")
    p.add_argument("--keep-spurious", action="store_true", help="keep MER sources with spurious_flag = 1")
    p.add_argument("--fetch", action="store_true", help="if the --mer file is missing, get it from IRSA (network)")
    p.add_argument("--radius", type=float, default=RADIUS, help="matching radius in arcsec")
    p.add_argument("--min-flux", type=float, help="flux limit for both members, instead of the measured one")
    p.add_argument("--max-ratio", type=float, default=10.0, help="largest flux ratio of a pair")
    p.add_argument("--max-warn", type=float, default=4, help="drop rows with warn_flag at or above this")
    p.add_argument("--out", help="folder for report.txt and pairs.csv")
    a = p.parse_args(argv)

    if a.list_columns:
        print("\n".join(read_columns(a.cosmos, a.hdu)))
        return 0
    if not a.mer:
        p.error("--mer is needed")
    cat = load_cosmos(a.cosmos, {r: getattr(a, f"{r}_col") for r in ROLES}, a.hdu)
    if a.fetch and len(a.mer) == 1 and not os.path.exists(a.mer[0]):
        ok = np.isfinite(cat["ra"]) & np.isfinite(cat["dec"])
        fetch_mer(a.mer[0], cat["ra"][ok], cat["dec"][ok])
    mer = load_mer(a.mer, a.mer_id_col, a.mer_ra_col, a.mer_dec_col, a.keep_spurious)
    report, rows = run(cat, mer, a.radius, a.min_flux, a.max_ratio, a.max_warn)
    print(report, end="")
    if a.out:
        folder = os.path.expanduser(a.out)
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "report.txt"), "w") as f:
            f.write(report)
        with open(os.path.join(folder, "pairs.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, ["i", "j", "sep", "ratio", "group", "blend", "cls", "near_mid", "control"],
                               extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
