"""Expected number of chance counterparts for a set of candidate pairs, per catalogue and match radius.

I take each candidate pair as one position on the sky and ask how many of them would land within a radius r of a
catalogue source if that catalogue were scattered at random. For a catalogue density rho (sources per deg2) the
area of the match circle is pi r^2, with r in degrees, so one pair has a chance match with probability
p = 1 - exp(-rho pi r^2) (at least one source in the circle, Poisson). The expected number of chance
counterparts over n pairs is N = n rho pi r^2. For small rho pi r^2 the two agree, and for a large circle p
saturates at 1 while N keeps growing, so N can exceed n. I report both.

The defaults are the 35302 candidate pairs and the densities I counted over my scanned patch: RACS-low 90,
RACS-mid 102, eRASS1 80 and SUMSS 26.5 per deg2, at radii of 2, 5, 10 and 15 arcsec. I use 5 arcsec for RACS and EMU and 10 and 15 arcsec for eRASS1. For 5 arcsec and RACS-low that
gives about 19 chance counterparts.

Usage:
  python scripts/chance_counterparts.py
  python scripts/chance_counterparts.py --n-pairs 35302 --density RACS-low=90 --density SUMSS=26.5 \
      --radius 2 --radius 5

When I give --density or --radius at least once, the defaults for that option are replaced, not added to.
The sky is taken as uniform and each pair as one position. Real sources cluster, and using both members of a pair
would roughly double the numbers, so this is a floor for the chance rate and not a model of the real catalogue.
"""
import argparse
import math
import sys

N_PAIRS = 35302
DENSITIES = [("RACS-low", 90.0), ("RACS-mid", 102.0), ("eRASS1", 80.0), ("SUMSS", 26.5)]
RADII = [2.0, 5.0, 10.0, 15.0]


def circle_area_deg2(radius_arcsec):
    """Area of a circle of the given radius in arcsec, in deg2."""
    r = radius_arcsec / 3600.0
    return math.pi * r * r


def check(n_pairs, density, radius_arcsec):
    """Raise ValueError unless the inputs are finite and not negative."""
    for name, v in (("n_pairs", n_pairs), ("density", density), ("radius", radius_arcsec)):
        if not math.isfinite(v) or v < 0:
            raise ValueError(f"{name} must be finite and not negative")


def expected_chance(n_pairs, density, radius_arcsec):
    """Expected number of chance counterparts N = n_pairs * density * pi r^2."""
    check(n_pairs, density, radius_arcsec)
    return n_pairs * density * circle_area_deg2(radius_arcsec)


def pair_probability(density, radius_arcsec):
    """Probability that one pair has at least one chance match, 1 - exp(-density * pi r^2)."""
    check(0, density, radius_arcsec)
    return -math.expm1(-density * circle_area_deg2(radius_arcsec))


def compute(n_pairs, densities, radii):
    """One row per (catalogue, radius): name, density, radius, N and the per-pair probability."""
    if not densities:
        raise ValueError("no densities")
    if not radii:
        raise ValueError("no radii")
    rows = []
    for name, rho in densities:
        for r in radii:
            rows.append(dict(name=name, density=rho, radius=r, expected=expected_chance(n_pairs, rho, r),
                             p_pair=pair_probability(rho, r)))
    return rows


def parse_density(text):
    """NAME=VALUE into (name, float)."""
    name, sep, value = text.partition("=")
    if not sep or not name.strip():
        raise ValueError(f"--density {text!r}: use NAME=VALUE")
    try:
        return name.strip(), float(value)
    except ValueError:
        raise ValueError(f"--density {text!r}: value is not a number")


def table(n_pairs, rows):
    lines = [f"chance counterparts for {n_pairs:g} pairs, one position each, uniform sky",
             f"{'catalogue':<12}{'per deg2':>10}{'r arcsec':>10}{'N chance':>12}{'P(pair)':>12}"]
    for r in rows:
        lines.append(f"{r['name']:<12}{r['density']:>10g}{r['radius']:>10g}{r['expected']:>12.1f}"
                     f"{r['p_pair']:>12.3e}")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--n-pairs", type=float, default=N_PAIRS, help=f"number of candidate pairs (default {N_PAIRS})")
    ap.add_argument("--density", action="append", metavar="NAME=VALUE",
                    help="catalogue density in sources per deg2, repeatable; replaces the defaults")
    ap.add_argument("--radius", action="append", type=float, metavar="ARCSEC",
                    help="match radius in arcsec, repeatable; replaces the defaults (2, 5, 10, 15)")
    a = ap.parse_args(argv)
    try:
        dens = [parse_density(d) for d in a.density] if a.density else DENSITIES
        radii = a.radius if a.radius else RADII
        rows = compute(a.n_pairs, dens, radii)
    except ValueError as e:
        ap.error(str(e))
    print(table(a.n_pairs, rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
