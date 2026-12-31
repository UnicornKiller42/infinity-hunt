"""The headline limits in README.md and docs/NOTE_DRAFT.md must match what the code computes (all offline).

I read the numbers out of the two documents and recompute them. A number is compared at the precision it is
written with. A reworded sentence fails here too, so that the pattern gets updated with it.
"""
import importlib.util
import pathlib
import re

import pytest

from infinity_hunt.limit_bracket import limit_per_deg2, poisson_upper_limit
from infinity_hunt.rate_conversion import density_limit, formation_rate_limit

ROOT = pathlib.Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
NOTE = (ROOT / "docs" / "NOTE_DRAFT.md").read_text(encoding="utf-8")

spec = importlib.util.spec_from_file_location("limit_marginal_published", ROOT / "scripts" / "limit_marginal.py")
lm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lm)

NUM = r"(\d+(?:\.\d+)?(?:e-?\d+)?)"
AREA, Q1_AREA = 120, 15


def find(pattern, text):
    """The groups of every match of pattern, where each # stands for one number. At least one match is required."""
    hits = [m.groups() for m in re.finditer(pattern.replace("#", NUM), text)]
    assert hits, f"no sentence matches {pattern!r}"
    return hits


def check(written, computed):
    """computed, rounded to as many digits as written has, equals written."""
    mantissa, _, _ = written.partition("e")
    if "e" in written:
        shown = f"{computed:.{len(mantissa.partition('.')[2])}e}"
    else:
        shown = f"{computed:.{len(mantissa.partition('.')[2])}f}"
    assert float(shown) == float(written), f"document says {written}, code gives {computed:.6g}"


def limit(c, area=AREA):
    return limit_per_deg2(0, area, float(c))


def test_areas():
    for text in (README, NOTE):
        find(rf"about {AREA} (?:square degrees|deg2)", text)
    find(rf"{Q1_AREA} (?:square degrees )?of Q1", README)
    find(rf"Q1 area of about {Q1_AREA} deg2", NOTE)
    find(rf"Q1 only, {Q1_AREA} deg2.*Total, {AREA} deg2", NOTE)


def test_readme_limits():
    for value, c, high, low, c_lo, c_hi in find(
            r"about # per square degree at an assumed completeness of C = # \(# to # for C = # to #", README):
        check(value, limit(c))
        check(high, limit(c_lo))
        check(low, limit(c_hi))
    for *values, c1, c2, c3 in find(r"upper limit is #, # and # figure eights per square degree "
                                    r"at a completeness of #, # and #", README):
        for value, c in zip(values, (c1, c2, c3)):
            check(value, limit(c))


def test_abstract_limits():
    for value, c, high, low, c_lo, c_hi in find(
            r"# per deg2 at C = #, and # to # for C from # to #", NOTE):
        check(value, limit(c))
        check(high, limit(c_lo))
        check(low, limit(c_hi))
    for floor, value in find(r"completeness below # would put the limit above # per deg2", NOTE):
        check(value, limit(floor))


def test_limit_table():
    rows = find(r"\| # \| # \| # \|", NOTE)
    assert [float(r[0]) for r in rows] == [0.3, 0.5, 0.8]
    for c, q1, total in rows:
        check(q1, limit(c, Q1_AREA))
        check(total, limit(c))


def test_poisson_count():
    for exact, rounded in find(r"limit is # events, rounded to #", NOTE):
        check(exact, poisson_upper_limit(0))
        check(rounded, poisson_upper_limit(0))
    for (n_up,) in find(r"95% limit is # / \(A x C\)", NOTE):
        check(n_up, poisson_upper_limit(0))


def test_marginalised_limits():
    (c_lo, c_hi, value), = find(r"flat priors on C \(# to #\) and on the rate, the limit is # per deg2", NOTE)
    check(value, lm.marginal_limit(AREA, float(c_lo), float(c_hi)))
    (log_value,), = find(r"and # with a prior flat in log C", NOTE)
    check(log_value, lm.marginal_limit(AREA, float(c_lo), float(c_hi), log_c=True))


def test_rate_numbers():
    (lifetime, z_lo, z_hi, density, rate), = find(
        r"lifetime of # Myr and redshifts # to #, the total limit corresponds to # per Mpc3 "
        r"and a formation rate of # per Mpc3 per Gyr", NOTE)
    z_lo, z_hi = float(z_lo), float(z_hi)
    check(density, density_limit(limit(0.5), z_lo, z_hi))
    computed = formation_rate_limit(limit(0.5), z_lo, z_hi, float(lifetime))
    check(rate, computed)
    (percent, merger), = find(r"about #% of a rounded major merger rate of # per Mpc3 per Gyr", NOTE)
    assert float(percent) == pytest.approx(float(f"{100 * computed / float(merger):.1g}"))
