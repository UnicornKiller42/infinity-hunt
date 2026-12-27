import numpy as np
import pytest

from infinity_hunt import synth
from infinity_hunt.cores import find_cores
from infinity_hunt.ring import ring_coverage


def _coverages(kind, n=30):
    rng = np.random.default_rng(0)
    out = []
    for _ in range(n):
        if kind is None:
            p = synth.random_params(rng, (64, 64))
        else:
            p = synth.hard_negative_params(rng, (64, 64), kind)
        p.flux = rng.uniform(300, 1000)
        img = synth.inject(rng.normal(0, 1, (64, 64)), p)[0]
        cores = find_cores(img)
        if cores is not None:
            out.append(ring_coverage(img, *cores))
    return np.array(out)


def test_planted_figure_eights_have_more_ring_than_ringless_pairs():
    eights, plain = _coverages(None), _coverages("ringless_pair")
    assert len(eights) > 20 and len(plain) > 10
    assert np.median(eights) > np.median(plain) + 0.2


@pytest.mark.parametrize("bad", [np.nan, np.inf, -np.inf])
def test_one_bad_pixel_does_not_wipe_out_the_ring(bad):
    y, x = np.mgrid[:64, :64]
    img = np.random.default_rng(0).normal(0, 1, (64, 64))
    cores = ((22.0, 32.0), (42.0, 32.0))
    for cx, cy in cores:
        img += 50 * np.exp(-0.5 * ((np.hypot(x - cx, y - cy) - 20 / 2.1) / 1.5) ** 2)
    clean = ring_coverage(img, *cores)
    img[2, 2] = bad
    assert clean > 0.8
    assert abs(ring_coverage(img, *cores) - clean) < 0.05
    assert np.isnan(img[2, 2]) if np.isnan(bad) else img[2, 2] == bad  # the input is left alone


def test_image_without_finite_pixels_has_no_ring():
    assert ring_coverage(np.full((64, 64), np.nan), (22.0, 32.0), (42.0, 32.0)) == 0.0
