import pytest

from infinity_hunt.rate import poisson_upper_limit, surface_density_limit


def test_poisson_limit_known_values():
    assert poisson_upper_limit(0) == pytest.approx(2.9957, abs=1e-3)
    assert poisson_upper_limit(1) == pytest.approx(4.7439, abs=1e-3)


def test_surface_density_limit_scales_with_area_and_completeness():
    base = surface_density_limit(0, 1.0, 1.0)
    assert surface_density_limit(0, 2.0, 1.0) == pytest.approx(base / 2)
    assert surface_density_limit(0, 1.0, 0.5) == pytest.approx(base * 2)


def test_surface_density_limit_rejects_bad_input():
    with pytest.raises(ValueError):
        surface_density_limit(0, 0.0, 1.0)
    with pytest.raises(ValueError):
        surface_density_limit(0, 1.0, 0.0)
