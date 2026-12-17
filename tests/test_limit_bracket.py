import pytest

from infinity_hunt.limit_bracket import (
    binomial_lower_bound, completeness_chain, limit_bracket, limit_per_deg2,
    poisson_upper_limit,
)


def test_zero_found_is_about_three():
    assert poisson_upper_limit(0) == pytest.approx(2.9957, abs=1e-3)
    assert round(poisson_upper_limit(0), 1) == 3.0
    assert limit_per_deg2(0, 10, 0.5) == pytest.approx(poisson_upper_limit(0) / 5)


def test_poisson_known_values():
    assert poisson_upper_limit(1) == pytest.approx(4.744, abs=1e-3)
    assert poisson_upper_limit(2) == pytest.approx(6.296, abs=1e-3)


@pytest.mark.parametrize("c, expected", [(0.3, 0.083), (0.5, 0.050), (0.8, 0.031)])
def test_120_deg2(c, expected):
    assert round(limit_per_deg2(0, 120, c), 3) == expected


def test_clopper_pearson():
    assert binomial_lower_bound(0, 50) == 0.0
    lb = binomial_lower_bound(50, 50)
    assert lb == pytest.approx(0.05 ** (1 / 50))
    assert 0.9 < lb < 1
    assert binomial_lower_bound(10, 20) == pytest.approx(0.3 + 0.0, abs=0.1)
    assert binomial_lower_bound(10, 20) < 0.5


def test_monotonicity():
    assert binomial_lower_bound(5, 20) < binomial_lower_bound(10, 20) < binomial_lower_bound(19, 20)
    assert binomial_lower_bound(10, 20) < binomial_lower_bound(10, 20, cl=0.5)
    assert poisson_upper_limit(0) < poisson_upper_limit(1) < poisson_upper_limit(5)
    assert limit_per_deg2(0, 100, 0.8) < limit_per_deg2(0, 100, 0.4)


def test_chain():
    assert completeness_chain([0.9, 0.8, 0.5]) == pytest.approx(0.36)
    with pytest.raises(ValueError):
        completeness_chain([])


def test_bracket_order():
    lo, hi = limit_bracket(0, 120, 0.8, 0.3)
    assert lo < hi
    assert round(lo, 3) == 0.031 and round(hi, 3) == 0.083
    with pytest.raises(ValueError):
        limit_bracket(0, 120, 0.3, 0.8)


@pytest.mark.parametrize("args", [(0, 0, 0.5), (0, -1, 0.5), (0, 10, 0), (0, 10, 1.1)])
def test_validation(args):
    with pytest.raises(ValueError):
        limit_per_deg2(*args)
    with pytest.raises(ValueError):
        poisson_upper_limit(-1)
    with pytest.raises(ValueError):
        binomial_lower_bound(3, 2)


def test_non_integer_and_infinite_inputs():
    for k, n in ((1.5, 10), (1, 10.5), (1, float("inf")), (1, float("nan"))):
        with pytest.raises(ValueError):
            binomial_lower_bound(k, n)
    assert binomial_lower_bound(3.0, 10.0) == pytest.approx(binomial_lower_bound(3, 10))
    for n in (float("inf"), float("nan")):
        with pytest.raises(ValueError):
            poisson_upper_limit(n)
    with pytest.raises(ValueError):
        limit_per_deg2(0, float("inf"), 0.5)
