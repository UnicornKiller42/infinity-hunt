import numpy as np
import pytest

from infinity_hunt.synth import EightParams, core_centres, gap_position
from infinity_hunt.vizier import looks_like_garbage


def _p(**kw):
    base = dict(cx=50.0, cy=40.0, separation=20.0, angle=0.0, ring_radius=5.0, ring_width=1.0, bulge_re=3.0)
    base.update(kw)
    return EightParams(**base)


def test_gap_position_zero_offset_is_midpoint():
    assert gap_position(_p(angle=0.7)) == pytest.approx((50.0, 40.0))


def test_gap_position_along_x_axis():
    assert gap_position(_p(gap_offset=0.25)) == pytest.approx((55.0, 40.0))
    assert gap_position(_p(gap_offset=-0.5)) == pytest.approx((40.0, 40.0))


def test_gap_position_along_y_axis():
    assert gap_position(_p(angle=np.pi / 2, gap_offset=0.5)) == pytest.approx((50.0, 50.0), abs=1e-9)


def test_gap_position_offset_half_hits_core():
    _, c2 = core_centres(_p(angle=0.3, gap_offset=0.5))
    assert gap_position(_p(angle=0.3, gap_offset=0.5)) == pytest.approx(c2)


@pytest.mark.parametrize("text", [
    "<html><body>Error 500</body></html>",
    "  \n<!DOCTYPE html><html>",
    '<?xml version="1.0"?><VOTABLE>',
    "<VOTABLE version='1.3'>",
    "<Error>bad</Error>",
])
def test_looks_like_garbage_true(text):
    assert looks_like_garbage(text)


@pytest.mark.parametrize("text", [
    "",
    "#Title\nRA\tDec\n---\t---\n1\t2\n",
    "name\tz\n----\t--\nA\t1.1\n",
])
def test_looks_like_garbage_false(text):
    assert not looks_like_garbage(text)
