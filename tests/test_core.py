import numpy as np
import pytest

from infinity_hunt import synth, crossmatch, rate


def test_render_has_two_cores_and_flux():
    p = synth.EightParams(cx=32, cy=32, separation=16, angle=0.0, ring_radius=6,
                          ring_width=1.0, bulge_re=1.5, flux=100)
    img = synth.render((64, 64), p)
    assert img.shape == (64, 64)
    assert img.sum() == pytest.approx(200, rel=0.02)  # flux is per core
    (x1, y1), (x2, y2) = synth.core_centres(p)
    assert (x1, x2) == (24.0, 40.0)
    assert img[32, 24] > img[32, 32 - 16 // 2 - 14]  # core brighter than far field


def test_gap_agn_adds_flux_at_midpoint():
    base = synth.EightParams(32, 32, 16, 0.0, 6, 1.0, 1.5, 100)
    with_agn = synth.EightParams(32, 32, 16, 0.0, 6, 1.0, 1.5, 100, gap_agn_flux=50)
    d = synth.render((64, 64), with_agn) - synth.render((64, 64), base)
    assert d.sum() == pytest.approx(50, rel=0.01)
    assert np.unravel_index(d.argmax(), d.shape) == (32, 32)


def test_training_set_balanced():
    X, y, labels = synth.make_training_set(20, seed=1)
    assert X.shape == (20, 64, 64) and y.sum() == 10
    assert all((l is None) == (yy == 0) for l, yy in zip(labels, y))


def test_gap_test():
    c1, c2 = (24, 32), (40, 32)
    assert crossmatch.gap_test(c1, c2, (32, 32), ring_radius=6)
    assert not crossmatch.gap_test(c1, c2, (24, 32), ring_radius=6)   # inside core
    assert not crossmatch.gap_test(c1, c2, (32, 50), ring_radius=6)   # off axis
    assert not crossmatch.gap_test(c1, c1, (24, 32), ring_radius=6)   # degenerate


def test_gap_candidates_picks_only_gap():
    srcs = np.array([[32, 32], [24, 32], [60, 60]])
    assert crossmatch.gap_candidates((24, 32), (40, 32), srcs, 6) == [0]


def test_match_catalogue():
    idx = crossmatch.match_catalogue(150.0, 2.0, [150.0, 150.01], [2.0, 2.0], 5.0)
    assert list(idx) == [0]


def test_rate_zero_hits_upper_limit():
    r = rate.rate_interval(0, 100)
    assert r["upper_limit"] == pytest.approx(1 - 0.05 ** (1 / 101), rel=1e-6)
    assert r["lo"] < r["median"] < r["hi"]


def test_rate_completeness_scaling():
    assert rate.rate_interval(2, 20, a=0.5)["median"] > rate.rate_interval(2, 20)["median"]
    with pytest.raises(ValueError):
        rate.rate_interval(5, 3)
    assert rate.expected_true_collisions(30, 0.6) == pytest.approx(50)


def test_flux_range_is_used():
    X, y, labels = synth.make_training_set(40, seed=0, flux_range=(500, 600))
    fluxes = [lab["flux"] for lab, yy in zip(labels, y) if yy == 1]
    assert fluxes and all(500 <= f <= 600 for f in fluxes)


def test_gap_sources_on_the_sky():
    c1, c2 = (150.0, 2.0), (150.0 + 2 / 3600 / np.cos(np.radians(2.0)), 2.0)  # 2 arcsec apart
    mid = (150.0 + 1 / 3600 / np.cos(np.radians(2.0)), 2.0)
    ra = [mid[0], c1[0], mid[0]]
    dec = [mid[1], c1[1], mid[1] + 3 / 3600]
    assert crossmatch.gap_sources(c1, c2, ra, dec) == [0]
