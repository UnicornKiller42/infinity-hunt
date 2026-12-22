"""Tests for the optional ring radius / separation range in synth.random_params."""
import numpy as np
import pytest
from dataclasses import astuple

from infinity_hunt.synth import random_params

SHAPE = (64, 64)


def _p(seed, **kw):
    return random_params(np.random.default_rng(seed), SHAPE, **kw)


def test_default_unchanged_byte_for_byte():
    # Reference built with the original formula and the same draw order.
    for seed in range(5):
        rng = np.random.default_rng(seed)
        h, w = SHAPE
        ring_r = rng.uniform(4, 10)
        sep = rng.uniform(1.6, 2.6) * ring_r
        cx = rng.uniform(0.35 * w, 0.65 * w)
        got = _p(seed)
        assert np.float64(got.ring_radius).tobytes() == np.float64(ring_r).tobytes()
        assert np.float64(got.separation).tobytes() == np.float64(sep).tobytes()
        assert np.float64(got.cx).tobytes() == np.float64(cx).tobytes()


def test_explicit_none_equals_default():
    assert astuple(_p(3)) == astuple(_p(3, ring_ratio_range=None))


def test_ratio_within_range_over_many_draws():
    rng = np.random.default_rng(0)
    r = [random_params(rng, SHAPE, ring_ratio_range=(0.35, 0.60)) for _ in range(500)]
    ratio = np.array([p.ring_radius / p.separation for p in r])
    assert ratio.min() >= 0.35 - 1e-12 and ratio.max() <= 0.60 + 1e-12
    assert ratio.max() - ratio.min() > 0.2  # actually spread out


def test_reproducible_with_seed():
    a = _p(7, ring_ratio_range=(0.35, 0.60))
    b = _p(7, ring_ratio_range=(0.35, 0.60))
    assert astuple(a) == astuple(b)
    assert astuple(a) != astuple(_p(8, ring_ratio_range=(0.35, 0.60)))


def test_degenerate_range_gives_fixed_ratio():
    p = _p(1, ring_ratio_range=(0.5, 0.5))
    assert p.ring_radius / p.separation == pytest.approx(0.5)


@pytest.mark.parametrize("bad", [(0.6, 0.35), (0.0, 0.5), (-0.1, 0.5), (0.3,), "ab", 5, (np.nan, 0.5)])
def test_bad_range_raises_value_error(bad):
    with pytest.raises(ValueError):
        _p(0, ring_ratio_range=bad)
