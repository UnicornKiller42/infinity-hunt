"""Chance share of close pairs per separation bin, from observed and shuffled pair counts.

The shuffle check (scripts/pair_shuffle.py) gives, per separation bin, the observed pair count O and the mean
count S over the shuffled catalogues. The ratio E = O / S is the excess over chance. The share of the observed
pairs that chance alone explains is S / O = 1 / E, capped at 1 because a bin below chance is all chance. The
rest, 1 - 1/E, is the excess fraction (floored at 0). For E = 1.83 that is 45.4% excess and 54.6% chance, for
E = 1.92 it is 47.9% excess, and for E <= 1 the chance share is 100%. With zero observed pairs nothing is
defined and I report None.

The 68% interval on the chance share uses the exact Garwood limits for the Poisson count O (chi-square form,
tails of 15.87% each). The shuffled mean is treated as known, unless I give --n-shuffles: then its error is
sqrt(S * n) / n, the Poisson error of the summed count over n realisations, and it is added in quadrature to
the relative width of each side. Without --n-shuffles the shuffled mean is taken as exact, so the interval is
too narrow by that amount. The excess interval is just the chance interval turned around.

Usage:
  python scripts/chance_fraction.py --bins "0.3-0.5,0.5-1,1-1.5,1.5-2" --observed 4,127,313,460 \
      --shuffled 21.9,101.5,170.6,239.7 [--n-shuffles 200 --json]
  python scripts/chance_fraction.py --csv counts.csv [--n-shuffles 200 --json]

The csv has the columns bin, observed, shuffled (header optional, extra columns ignored). The ratio is an upper
bound on the real excess only in the sense of pair_shuffle.py: the shuffle has no clustering, so part of the
excess is physical neighbours or deblender splits, and the numbers say nothing about which.
"""
import argparse
import csv
import json
import sys

import numpy as np
from scipy import stats

CONF = 0.6827  # central 68%, so 15.87% in each tail


def garwood(n, conf=CONF):
    """Exact two-sided Poisson limits (lo, hi) on the mean for an observed integer count n."""
    a = 1.0 - conf
    lo = 0.0 if n == 0 else 0.5 * stats.chi2.ppf(a / 2, 2 * n)
    hi = 0.5 * stats.chi2.ppf(1 - a / 2, 2 * (n + 1))
    return float(lo), float(hi)


def check(observed, shuffled, n_shuffles=None):
    """Raise ValueError unless the counts are finite, non-negative and the observed ones are whole numbers."""
    if len(observed) != len(shuffled):
        raise ValueError(f"observed has {len(observed)} values, shuffled has {len(shuffled)}")
    if len(observed) == 0:
        raise ValueError("no bins")
    for v in list(observed) + list(shuffled):
        if not np.isfinite(v) or v < 0:
            raise ValueError("counts must be finite and not negative")
    if any(float(o) != int(o) for o in observed):
        raise ValueError("observed counts must be whole numbers")
    if n_shuffles is not None and (not np.isfinite(n_shuffles) or n_shuffles <= 0):
        raise ValueError("n_shuffles must be positive")


def chance_bin(o, s, n_shuffles=None):
    """One bin: ratio, chance share, excess fraction and the 68% interval on each. None where undefined."""
    o = int(o)
    out = dict(observed=o, shuffled=float(s), ratio=None, chance=None, chance_lo=None, chance_hi=None,
               excess=None, excess_lo=None, excess_hi=None)
    if o == 0:
        return out
    lo_o, hi_o = garwood(o)
    rel = 0.0
    if n_shuffles and s > 0:
        rel = float(1.0 / np.sqrt(s * n_shuffles))  # sqrt(S n) / (S n)
    up = np.hypot(o / lo_o - 1.0, rel)  # relative width upwards: small O means a large share
    dn = np.hypot(1.0 - o / hi_o, rel)
    share = s / o
    c = min(1.0, share)
    c_hi = min(1.0, share * (1.0 + up))
    c_lo = min(c, max(0.0, share * (1.0 - dn)))
    out.update(ratio=float(o / s) if s > 0 else float("inf"), chance=float(c), chance_lo=float(c_lo),
               chance_hi=float(c_hi), excess=float(1 - c), excess_lo=float(1 - c_hi), excess_hi=float(1 - c_lo))
    return out


def compute(bins, observed, shuffled, n_shuffles=None):
    check(observed, shuffled, n_shuffles)
    if len(bins) != len(observed):
        raise ValueError(f"{len(bins)} bins but {len(observed)} counts")
    rows = []
    for b, o, s in zip(bins, observed, shuffled):
        r = chance_bin(o, s, n_shuffles)
        r["bin"] = b
        rows.append(r)
    return {"n_shuffles": n_shuffles, "shuffled_error": "poisson" if n_shuffles else "none (taken as exact)",
            "conf": CONF, "bins": rows}


def read_csv(path):
    """(bins, observed, shuffled) from a csv with bin, observed, shuffled. A header row is skipped."""
    bins, obs, shuf = [], [], []
    with open(path, newline="") as f:
        for i, r in enumerate(csv.reader(f)):
            if not r or not "".join(r).strip():
                continue
            if len(r) < 3:
                raise ValueError(f"line {i + 1}: need bin, observed, shuffled")
            try:
                o, s = float(r[1]), float(r[2])
            except ValueError:
                if i == 0:
                    continue
                raise ValueError(f"line {i + 1}: counts are not numbers")
            bins.append(r[0].strip())
            obs.append(o)
            shuf.append(s)
    return bins, obs, shuf


def parse_list(text, what):
    try:
        return [float(x) for x in text.split(",") if x.strip() != ""]
    except ValueError:
        raise ValueError(f"{what}: not a comma separated list of numbers")


def pct(x):
    return "     -" if x is None else f"{100 * x:5.1f}%"


def table(r):
    err = "shuffled mean exact" if not r["n_shuffles"] else f"{r['n_shuffles']:g} shuffles, Poisson error on the mean"
    lines = [f"chance share of observed pairs, 68% Garwood interval ({err})",
             f"{'bin':<10}{'obs':>7}{'shuf':>9}{'E':>7}{'chance':>9}{'68% low':>9}{'68% high':>9}{'excess':>9}"]
    for b in r["bins"]:
        e = "-" if b["ratio"] is None else f"{b['ratio']:.2f}"
        lines.append(f"{b['bin']:<10}{b['observed']:>7d}{b['shuffled']:>9.1f}{e:>7}{pct(b['chance']):>9}"
                     f"{pct(b['chance_lo']):>9}{pct(b['chance_hi']):>9}{pct(b['excess']):>9}")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--csv", help="file with the columns bin, observed, shuffled")
    ap.add_argument("--bins", help='comma separated labels, e.g. "0.3-0.5,0.5-1,1-1.5,1.5-2"')
    ap.add_argument("--observed", help="observed pair count per bin, comma separated")
    ap.add_argument("--shuffled", help="mean shuffled pair count per bin, comma separated")
    ap.add_argument("--n-shuffles", type=float, default=None,
                    help="number of shuffles behind the mean; without it the mean is taken as exact")
    ap.add_argument("--json", action="store_true", help="print the numbers as json")
    a = ap.parse_args(argv)
    try:
        if a.csv:
            bins, obs, shuf = read_csv(a.csv)
        elif a.bins and a.observed and a.shuffled:
            bins = [x.strip() for x in a.bins.split(",") if x.strip()]
            obs, shuf = parse_list(a.observed, "--observed"), parse_list(a.shuffled, "--shuffled")
        else:
            raise ValueError("give --csv, or --bins with --observed and --shuffled")
        r = compute(bins, obs, shuf, a.n_shuffles)
    except (ValueError, OSError) as e:
        ap.error(str(e))
    if a.json:
        print(json.dumps(r, indent=2))
    else:
        print(table(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
