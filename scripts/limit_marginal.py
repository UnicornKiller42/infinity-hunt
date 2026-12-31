"""95% upper limit on a rate per deg2 after zero detections, with and without a completeness uncertainty.

With zero detections in an area A and a known completeness C, the Poisson limit on the rate is
N_up / (A * C) with N_up = -ln(0.05) = 2.9957. That needs one number for C, and I only know a range.
So I also marginalise: C has a uniform prior between c_lo and c_hi and the rate has a flat prior.
With x = rate * A the likelihood of seeing nothing is L(x) = (exp(-c_lo x) - exp(-c_hi x)) / ((c_hi - c_lo) x),
with L(0) = 1. The 95% point is where the normalised cumulative integral of L reaches 0.95. The limit on the
rate is x_up / A. If c_lo equals c_hi the marginalised value is just the fixed one.
With --log-c the prior on C is flat in log C instead, and L(x) = (E1(c_lo x) - E1(c_hi x)) / ln(c_hi / c_lo).

Usage:
  python scripts/limit_marginal.py [--area 120 --c-lo 0.3 --c-hi 0.8 --log-c --json]

The marginalised value sits between the fixed values at c_hi and c_lo, because it averages over C. It is only
as good as the flat priors I chose: another prior on the rate or on C would move it.
"""
import argparse
import json
import sys

import numpy as np
from scipy import integrate, optimize, special

CONF = 0.95
N_UP = -np.log(1.0 - CONF)  # 2.9957, the 95% Poisson limit on the mean for zero counts


def check(area, c_lo, c_hi):
    """Raise ValueError unless 0 < c_lo <= c_hi <= 1 and area > 0 (all finite)."""
    vals = (area, c_lo, c_hi)
    if not all(np.isfinite(v) for v in vals):
        raise ValueError("area, c_lo and c_hi must be finite numbers")
    if area <= 0:
        raise ValueError("area must be positive")
    if not 0 < c_lo <= c_hi <= 1:
        raise ValueError("need 0 < c_lo <= c_hi <= 1")


def fixed_limit(area, c):
    """Rate limit per deg2 for zero detections at a single known completeness c."""
    check(area, c, c)
    return N_UP / (area * c)


def likelihood(x, c_lo, c_hi, log_c=False):
    """L(x) = (exp(-c_lo x) - exp(-c_hi x)) / ((c_hi - c_lo) x), with L(0) = 1 and the c_lo == c_hi limit."""
    x = np.asarray(x, dtype=float)
    d = c_hi - c_lo
    if d == 0:
        return np.exp(-c_lo * x)
    out = np.ones_like(x)
    nz = x > 0
    xs = x[nz]
    if log_c:
        out[nz] = (special.exp1(c_lo * xs) - special.exp1(c_hi * xs)) / np.log(c_hi / c_lo)
        return out
    out[nz] = np.exp(-c_lo * xs) * -np.expm1(-d * xs) / (d * xs)
    return out


def marginal_x_up(c_lo, c_hi, log_c=False):
    """x_up = rate * area at the 95% point of the normalised cumulative of L(x). Falls back to the fixed value."""
    check(1.0, c_lo, c_hi)
    if c_lo == c_hi:
        return N_UP / c_lo

    def f(x):
        return float(likelihood(np.array([x]), c_lo, c_hi, log_c)[0])

    total = integrate.quad(f, 0, np.inf, limit=200)[0]

    def gap(x):
        return integrate.quad(f, 0, x, limit=200)[0] / total - CONF

    hi = N_UP / c_hi * 4
    while gap(hi) < 0:
        hi *= 2
    return float(optimize.brentq(gap, 0.0, hi, xtol=1e-10))


def marginal_limit(area, c_lo, c_hi, log_c=False):
    """Rate limit per deg2, marginalised over a completeness between c_lo and c_hi (uniform, or flat in log C)."""
    check(area, c_lo, c_hi)
    return marginal_x_up(c_lo, c_hi, log_c) / area


def compute(area, c_lo, c_hi, log_c=False):
    check(area, c_lo, c_hi)
    mid = 0.5 * (c_lo + c_hi)
    return {
        "area_deg2": area, "c_lo": c_lo, "c_hi": c_hi, "n_up": float(N_UP),
        "fixed": {"c_lo": fixed_limit(area, c_lo), "mid": fixed_limit(area, mid), "c_hi": fixed_limit(area, c_hi)},
        "marginal": {"x_up": marginal_x_up(c_lo, c_hi, log_c), "rate": marginal_limit(area, c_lo, c_hi, log_c)},
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--area", type=float, default=120.0, help="searched area in deg2")
    ap.add_argument("--c-lo", type=float, default=0.3, help="lowest completeness")
    ap.add_argument("--c-hi", type=float, default=0.8, help="highest completeness")
    ap.add_argument("--log-c", action="store_true", help="prior on C flat in log C instead of flat in C")
    ap.add_argument("--json", action="store_true", help="print the numbers as json")
    a = ap.parse_args(argv)
    try:
        r = compute(a.area, a.c_lo, a.c_hi, a.log_c)
    except ValueError as e:
        ap.error(str(e))
    if a.json:
        print(json.dumps(r, indent=2))
        return 0
    mid = 0.5 * (a.c_lo + a.c_hi)
    print(f"zero detections, area {a.area:g} deg2, 95% upper limit (N_up = {N_UP:.4f})")
    print(f"{'case':<14}{'C':>7}{'limit / deg2':>14}")
    for name, c, v in (("fixed C_lo", a.c_lo, r["fixed"]["c_lo"]), ("fixed mid", mid, r["fixed"]["mid"]),
                       ("fixed C_hi", a.c_hi, r["fixed"]["c_hi"])):
        print(f"{name:<14}{c:>7.3f}{v:>14.4f}")
    print(f"{'marginalised':<14}{'-':>7}{r['marginal']['rate']:>14.4f}   (x_up = {r['marginal']['x_up']:.2f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
