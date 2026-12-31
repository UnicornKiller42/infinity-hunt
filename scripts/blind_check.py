"""Blind cutout check of DET_QUALITY_FLAG value 512 on the total-flux pairs. Local files only.

``make`` takes the collected npz files, removes repeated pairs and pairs that mask 1421 drops, draws n pairs
with value 512 on a member and one control without it at about the same separation for each, shuffles them and
writes picture sheets that show only a number. labels.csv gets one line per picture for me to fill in with
split (one galaxy cut in two), two (two objects) or unsure. key.csv says which set a number belongs to and
stays closed until the labels are done. ``score`` then prints the split share of both sets and the difference.

Usage:
  python scripts/blind_check.py make --dir ~/ih-runs/dr1_total/npz --out ~/ih-runs/blind512
  python scripts/blind_check.py score --out ~/ih-runs/blind512
"""
import argparse
import csv
import glob
import math
import os

import numpy as np

from gaia_pair_test import wilson
from pair_montage import panel_image
from scan_dr1 import DQ_DROP_DEFAULT, META_COLS, dedup_rows, dq_drop

VALUE = 512
LABELS = ("split", "two", "unsure")


def load(npz_dir):
    """(meta, where) of the unique pairs that survive mask 1421; where is (file, row in the file) per pair."""
    files = sorted(glob.glob(os.path.join(os.path.expanduser(npz_dir), "*.npz")))
    if not files:
        raise SystemExit(f"no npz files in {npz_dir}")
    metas, where = [], []
    for k, path in enumerate(files):
        with np.load(path) as z:
            m = np.asarray(z["meta"], float)
        if m.size and m.shape[-1] < META_COLS:
            raise SystemExit(f"{path} has no flag columns")
        m = m.reshape(-1, META_COLS)
        metas.append(m)
        where += [(k, i) for i in range(len(m))]
    meta = np.concatenate(metas)
    keep = np.flatnonzero(~dq_drop(meta[:, 7], meta[:, 8], DQ_DROP_DEFAULT))
    keep = [r[6] for r in dedup_rows([[*meta[i, :5], 0.0, i] for i in keep])]
    return meta[keep], [(files[where[i][0]], where[i][1]) for i in keep]


def cutouts(where, rows):
    """{row: cutout}, reading only the files that hold one of the rows."""
    out = {}
    for path in sorted({where[i][0] for i in rows}):
        with np.load(path) as z:
            pairs = z["pairs"]
        out.update({i: pairs[where[i][1]].copy() for i in rows if where[i][0] == path})
    return out


def draw(meta, n=40, seed=1):
    """(row, set name) for n flagged pairs and n controls matched one to one in separation, shuffled."""
    dq = np.nan_to_num(meta[:, 7:9]).astype(np.int64)
    flagged = np.flatnonzero(((dq & VALUE) != 0).any(axis=1))
    free = np.flatnonzero(((dq & VALUE) == 0).all(axis=1))
    if len(flagged) < n or len(free) < n:
        raise SystemExit(f"need {n} pairs of each kind, found {len(flagged)} with {VALUE} and {len(free)} without")
    rng = np.random.default_rng(seed)
    chosen = rng.choice(flagged, n, replace=False)
    used = np.zeros(len(free), bool)
    out = []
    for i in chosen:
        gap = np.where(used, np.inf, np.abs(meta[free, 2] - meta[i, 2]))
        j = rng.choice(np.flatnonzero(gap <= gap.min() + 0.02))  # any of the closest
        used[j] = True
        out += [(int(i), "flagged"), (int(free[j]), "control")]
    return [out[k] for k in rng.permutation(len(out))]


def cmd_make(a):
    out = os.path.expanduser(a.out)
    if os.path.exists(os.path.join(out, "key.csv")):
        raise SystemExit(f"{out}/key.csv exists; I do not draw again over an earlier check, choose another --out")
    meta, where = load(a.dir)
    chosen = draw(meta, a.n, a.seed)
    cuts = cutouts(where, [i for i, _ in chosen])
    os.makedirs(out, exist_ok=True)
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    for s in range(0, len(chosen), 20):
        fig, ax = plt.subplots(4, 5, figsize=(12.5, 10.5))
        for x in ax.ravel():
            x.axis("off")
        for x, (k, (i, _)) in zip(ax.ravel(), enumerate(chosen[s : s + 20], s + 1)):
            x.imshow(panel_image(cuts[i]), origin="lower", cmap="gray")
            x.set_title(str(k))
        plt.tight_layout()
        plt.savefig(os.path.join(out, f"sheet_{s // 20 + 1}.png"), dpi=110)
        plt.close(fig)
    with open(os.path.join(out, "labels.csv"), "w", newline="") as f:
        csv.writer(f).writerows([["number", "label"]] + [[k, ""] for k in range(1, len(chosen) + 1)])
    with open(os.path.join(out, "key.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["number", "set", "ra", "dec", "sep_arcsec"])
        w.writerows([k, name, *meta[i, :3]] for k, (i, name) in enumerate(chosen, 1))
    print(f"{len(chosen)} pictures -> {out}; label them in labels.csv ({', '.join(LABELS)}), then run score")


def cmd_score(a):
    out = os.path.expanduser(a.out)
    with open(os.path.join(out, "labels.csv"), newline="") as f:
        labels = {r["number"]: r["label"].strip().lower() for r in csv.DictReader(f)}
    with open(os.path.join(out, "key.csv"), newline="") as f:
        key = list(csv.DictReader(f))
    bad = [r["number"] for r in key if labels.get(r["number"]) not in LABELS]
    if bad:
        raise SystemExit(f"{len(bad)} pictures lack a label of {', '.join(LABELS)}, first: {' '.join(bad[:10])}")
    share = {}
    for name in ("flagged", "control"):
        got = [labels[r["number"]] for r in key if r["set"] == name]
        count = {c: got.count(c) for c in LABELS}
        share[name] = (count["split"], len(got))
        print(f"{name}: n={len(got)} " + " ".join(f"{c} {v}" for c, v in count.items())
              + f", split share {count['split'] / len(got):.2f}")
    (a, n), (b, m) = share["flagged"], share["control"]
    lo, hi = difference_interval(a, n, b, m)
    print(f"difference {a / n - b / m:+.2f}, 95% about {lo:+.2f} to {hi:+.2f}")


def difference_interval(a, n, b, m):
    """95% interval of a/n - b/m (Newcombe, from the two Wilson intervals), not of zero width at 0 or 1."""
    p, q = a / n, b / m
    (l1, u1), (l2, u2) = wilson(a, n), wilson(b, m)
    return p - q - math.hypot(p - l1, u2 - q), p - q + math.hypot(u1 - p, q - l2)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("make")
    p.add_argument("--dir", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--n", type=int, default=40, help="pairs per set")
    p.add_argument("--seed", type=int, default=1)
    p.set_defaults(fn=cmd_make)
    p = sub.add_parser("score")
    p.add_argument("--out", required=True)
    p.set_defaults(fn=cmd_score)
    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
