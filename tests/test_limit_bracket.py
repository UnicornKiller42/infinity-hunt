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


# --- hand-computed values (Erik: numbers checked on paper / chi2 tables, not just "looks fine") ---

@pytest.mark.parametrize("n, expected", [(0, 2.996), (1, 4.744), (2, 6.296), (3, 7.754)])
def test_poisson_95_table_n0_to_3(n, expected):
    # the classic 95% one-sided upper limits, to three decimals
    assert poisson_upper_limit(n) == pytest.approx(expected, abs=5e-4)


def test_poisson_upper_limit_is_above_n_and_steps_by_about_one_and_a_half():
    # the limit must always sit above the count, and each extra event adds between 1 and 2
    for n in range(0, 6):
        assert poisson_upper_limit(n) > n
        step = poisson_upper_limit(n + 1) - poisson_upper_limit(n)
        assert 1.0 < step < 2.0


def test_clopper_pearson_all_found_is_alpha_root():
    # k=n: lower bound is 0.05**(1/n), no beta function needed, easy to do by hand
    assert binomial_lower_bound(10, 10) == pytest.approx(0.05 ** (1 / 10), rel=1e-9)
    assert binomial_lower_bound(10, 10) == pytest.approx(0.7411, abs=1e-4)
    assert binomial_lower_bound(1, 1) == pytest.approx(0.05, rel=1e-9)
    assert binomial_lower_bound(3, 3) == pytest.approx(0.05 ** (1 / 3), rel=1e-9)
    # a looser confidence level gives a different root: 0.5**(1/10)
    assert binomial_lower_bound(10, 10, cl=0.5) == pytest.approx(0.5 ** (1 / 10), rel=1e-9)


def test_clopper_pearson_none_found_is_exactly_zero():
    for n in (1, 10, 1000):
        assert binomial_lower_bound(0, n) == 0.0


def test_clopper_pearson_more_trials_tighten_the_bound():
    # same all-found result, more trials -> the lower bound climbs towards 1
    vals = [binomial_lower_bound(n, n) for n in (5, 10, 50, 500)]
    assert vals == sorted(vals) and len(set(vals)) == 4
    assert vals[-1] > 0.99


@pytest.mark.parametrize("n_up, area, c", [(0, 10, 0.5), (1, 4, 0.25), (2, 100, 0.8), (3, 0.5, 1.0)])
def test_limit_per_deg2_is_n_up_over_area_times_completeness(n_up, area, c):
    table = {0: 2.996, 1: 4.744, 2: 6.296, 3: 7.754}[n_up]
    assert limit_per_deg2(n_up, area, c) == pytest.approx(table / (area * c), rel=2e-4)


def test_limit_per_deg2_by_hand_numbers():
    # 0 found, 10 deg2, C=0.5: 2.996 / 5 = 0.599 ; 3 found, 0.5 deg2, C=1: 7.754 / 0.5 = 15.508
    assert limit_per_deg2(0, 10, 0.5) == pytest.approx(0.5991, abs=1e-3)
    assert limit_per_deg2(3, 0.5, 1.0) == pytest.approx(15.507, abs=1e-2)
    # double the area or the completeness, halve the limit
    assert limit_per_deg2(1, 20, 0.5) == pytest.approx(limit_per_deg2(1, 10, 0.5) / 2)
    assert limit_per_deg2(1, 10, 1.0) == pytest.approx(limit_per_deg2(1, 10, 0.5) / 2)


def test_poisson_upper_limit_rejects_bool():
    with pytest.raises(ValueError):
        poisson_upper_limit(True)
