import pytest

from infinity_hunt.rate_conversion import (
    comoving_volume_per_deg2, density_limit, expected_count, formation_rate_limit)


def test_volume_in_expected_range():
    assert 4.4e6 < comoving_volume_per_deg2(0.9, 1.4) < 4.9e6


def test_volume_grows_with_range():
    assert comoving_volume_per_deg2(0.9, 1.6) > comoving_volume_per_deg2(0.9, 1.4)
    assert comoving_volume_per_deg2(0.5, 1.4) > comoving_volume_per_deg2(0.9, 1.4)


def test_density_and_rate_scaling():
    d = density_limit(3.0, 0.9, 1.4)
    assert d == pytest.approx(3.0 / comoving_volume_per_deg2(0.9, 1.4))
    assert density_limit(6.0, 0.9, 1.4) == pytest.approx(2 * d)
    r = formation_rate_limit(3.0, 0.9, 1.4, 500)
    assert r == pytest.approx(d / 0.5)
    assert formation_rate_limit(3.0, 0.9, 1.4, 250) == pytest.approx(2 * r)


def test_expected_count_scalings_and_roundtrip():
    base = expected_count(1e-6, 10, (0.9, 1.4), 500, 0.5)
    assert expected_count(2e-6, 10, (0.9, 1.4), 500, 0.5) == pytest.approx(2 * base)
    assert expected_count(1e-6, 20, (0.9, 1.4), 500, 0.5) == pytest.approx(2 * base)
    assert expected_count(1e-6, 10, (0.9, 1.4), 1000, 0.5) == pytest.approx(2 * base)
    assert expected_count(1e-6, 10, (0.9, 1.4), 500, 0.25) == pytest.approx(base / 2)
    # a rate equal to the limit-rate for 3 events at C=1 gives 3 events back
    rate = formation_rate_limit(3.0 / 10, 0.9, 1.4, 500)
    assert expected_count(rate, 10, (0.9, 1.4), 500, 1.0) == pytest.approx(3.0, rel=1e-3)


def test_evolution_monotonic_and_bounded():
    vals = [expected_count(1e-6, 10, (0.9, 1.4), 500, 0.5, m) for m in range(6)]
    assert all(b > a for a, b in zip(vals, vals[1:]))
    assert vals[0] * 2.4 ** 5 > vals[5] > vals[0] * 1.9 ** 5


@pytest.mark.parametrize("call", [
    lambda: comoving_volume_per_deg2(1.4, 0.9),
    lambda: comoving_volume_per_deg2(-0.1, 1.0),
    lambda: density_limit(-1, 0.9, 1.4),
    lambda: formation_rate_limit(3, 0.9, 1.4, 0),
    lambda: expected_count(1e-6, 0, (0.9, 1.4), 500, 0.5),
    lambda: expected_count(1e-6, 10, (0.9, 1.4), 500, 0.0),
    lambda: expected_count(1e-6, 10, (0.9, 1.4), 500, 1.5),
    lambda: expected_count(1e-6, 10, (0.9, 1.4), 500, 0.5, 6),
    lambda: expected_count(-1, 10, (0.9, 1.4), 500, 0.5),
])
def test_validation(call):
    with pytest.raises(ValueError):
        call()


def test_expected_count_input_checks():
    for kw in ({"n_steps": 0}, {"area_deg2": 41254.0}, {"area_deg2": float("nan")}):
        args = dict(rate_density=1e-6, area_deg2=10.0, z_range=(0.9, 1.4), lifetime_myr=500, completeness=0.5)
        args.update(kw)
        with pytest.raises(ValueError):
            expected_count(**args)


def test_density_limit_rejects_nan():
    with pytest.raises(ValueError):
        density_limit(float("nan"), 0.9, 1.4)


# --- monotonic in lifetime (longer-lived sources mean more of them in the field) ---

def test_expected_count_grows_with_lifetime_and_rate_limit_falls():
    lifetimes = [50, 100, 250, 500, 1000, 5000]
    counts = [expected_count(1e-6, 10, (0.9, 1.4), t, 0.5) for t in lifetimes]
    assert all(b > a for a, b in zip(counts, counts[1:]))
    rates = [formation_rate_limit(3.0, 0.9, 1.4, t) for t in lifetimes]
    assert all(b < a for a, b in zip(rates, rates[1:]))


def test_expected_count_is_exactly_linear_in_lifetime():
    # count = rate x lifetime x volume, so 10x the lifetime is 10x the count (checked at three base values)
    for t in (100, 500, 800):
        assert expected_count(1e-6, 10, (0.9, 1.4), 10 * t, 0.5) == pytest.approx(
            10 * expected_count(1e-6, 10, (0.9, 1.4), t, 0.5), rel=1e-9)


def test_rate_limit_by_hand_number():
    # 3 events, V = comoving volume per deg2, 500 Myr = 0.5 Gyr: rate = 3 / V / 0.5 = 6 / V
    v = comoving_volume_per_deg2(0.9, 1.4)
    assert formation_rate_limit(3.0, 0.9, 1.4, 500) == pytest.approx(6.0 / v, rel=1e-9)
    assert 1.2e-6 < formation_rate_limit(3.0, 0.9, 1.4, 500) < 1.5e-6  # 6 / 4.6e6 is about 1.3e-6


def test_non_finite_inputs_rejected():
    inf, nan = float("inf"), float("nan")
    with pytest.raises(ValueError):
        comoving_volume_per_deg2(0.9, inf)
    with pytest.raises(ValueError):
        density_limit(inf, 0.9, 1.4)
    with pytest.raises(ValueError):
        formation_rate_limit(1.0, 0.9, 1.4, inf)
    with pytest.raises(ValueError):
        expected_count(nan, 10, (0.9, 1.4), 45, 0.5)
    with pytest.raises(ValueError):
        expected_count(1e-8, 10, (0.9, 1.4), inf, 0.5)


def test_string_n_steps_raises_value_error():
    args = dict(rate_density=1e-6, area_deg2=10.0, z_range=(0.9, 1.4), lifetime_myr=500, completeness=0.5)
    for bad in ("10", "", "abc"):
        with pytest.raises(ValueError):
            expected_count(**args, n_steps=bad)
