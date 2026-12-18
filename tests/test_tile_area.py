import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "tile_area.py"
_s = importlib.util.spec_from_file_location("tile_area", _p)
ta = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ta)

S = 0.5
A = S * S


def test_one_tile_at_equator_is_side_squared():
    assert abs(ta.tile_union_area([10.0], [0.0], S) - A) < 0.01 * A


def test_identical_tiles_count_once():
    one = ta.tile_union_area([10.0], [0.0], S)
    assert abs(ta.tile_union_area([10.0, 10.0], [0.0, 0.0], S) - one) < 1e-12


def test_half_side_shift_gives_one_and_a_half():
    got = ta.tile_union_area([10.0, 10.0 + S / 2], [0.0, 0.0], S)
    assert abs(got - 1.5 * A) < 0.01 * A
    got = ta.tile_union_area([10.0, 10.0], [0.0, S / 2], S)
    assert abs(got - 1.5 * A) < 0.01 * A


def test_far_apart_tiles_add_up():
    one = ta.tile_union_area([10.0], [0.0], S)
    got = ta.tile_union_area([10.0, 100.0, 200.0], [0.0, 30.0, -40.0], S)
    assert abs(got - 3 * one) < 0.05 * one


def test_ra_width_shrinks_with_cos_dec():
    assert abs(ta.ra_width_deg(0.0, S) - S) < 1e-12
    assert abs(ta.ra_width_deg(60.0, S) - 2 * S) < 1e-9  # wider in RA degrees at dec 60
    # the sky area of a tile at dec 60 is still about side^2
    assert abs(ta.tile_union_area([10.0], [60.0], S) - A) < 0.05 * A


def test_touching_tiles_in_ra_at_dec60_use_wider_steps():
    w = ta.ra_width_deg(60.0, S)
    got = ta.tile_union_area([10.0, 10.0 + w / 2], [60.0, 60.0], S)
    assert abs(got - 1.5 * A) < 0.05 * A


def test_overlap_share():
    assert ta.overlap_share(0, 0.0, S) == 0.0
    assert abs(ta.overlap_share(2, A, S) - 0.5) < 1e-12


def test_read_tiles_and_scored_filter(tmp_path):
    csv_path = tmp_path / "t.csv"
    csv_path.write_text("a,10,0,u\nb,50,0,u\nc,90,0,u\n")
    ids, ra, dec = ta.read_tiles(str(csv_path))
    np.savez(tmp_path / "a.npz", bg=np.zeros((6, 4, 4)))
    np.savez(tmp_path / "b.npz", bg=np.zeros((2, 4, 4)))
    counts = ta.background_counts(ids, str(tmp_path))
    assert list(counts) == [6, 2, 0]
    assert list(ra[counts >= 5]) == [10.0]


def test_ra_wrap_across_zero():
    import pytest
    # -0.1 is the same RA as 359.9, so [359.9, -0.1] is one tile; [0.1, -0.1] is the mirror of [359.9, 0.1]
    for ras in ([359.9, 0.1], [0.1, -0.1], [-0.1, 0.1]):
        assert ta.tile_union_area(ras, [0, 0], S) == pytest.approx(0.35, abs=0.01)
    assert ta.tile_union_area([359.9, -0.1], [0, 0], S) == pytest.approx(A, rel=0.01)
    assert ta.tile_union_area([359.9], [0.0], S) == pytest.approx(A, rel=0.01)
    assert ta.tile_union_area([0.1], [0.0], S) == pytest.approx(A, rel=0.01)


def test_pole_rejected():
    import pytest
    with pytest.raises(ValueError):
        ta.tile_union_area([10.0], [89.0], S)
    with pytest.raises(ValueError):
        ta.tile_union_area([10.0], [-88.9], S)


def test_read_tiles_short_row(tmp_path):
    import pytest
    f = tmp_path / "t.csv"
    f.write_text("id,ra,dec,url\na,1,2\n")
    with pytest.raises(ValueError):
        ta.read_tiles(str(f))


# --- hand-computed cases at known declination (a square is always about side^2 on the sky) ---

def test_cos_dec_scaling_keeps_sky_area_at_every_dec():
    import pytest
    for dec in (0.0, 30.0, 60.0, 75.0):
        assert ta.tile_union_area([10.0], [dec], S) == pytest.approx(A, rel=1e-3)
        assert ta.ra_width_deg(dec, S) == pytest.approx(S / np.cos(np.radians(dec)), rel=1e-12)
    # by hand: at dec 30 the tile is 0.5 / 0.8660 = 0.57735 deg wide in RA
    assert ta.ra_width_deg(30.0, S) == pytest.approx(0.57735, abs=1e-5)


def test_two_overlapping_squares_by_hand_at_several_dec():
    import pytest
    for dec in (0.0, 30.0, 60.0):
        w = ta.ra_width_deg(dec, S)
        # shifted by a quarter width: union = 1.25 squares, summed = 2, so overlap share = 0.375
        got = ta.tile_union_area([10.0, 10.0 + w / 4], [dec, dec], S)
        assert got == pytest.approx(1.25 * A, rel=1e-3)
        assert ta.overlap_share(2, got, S) == pytest.approx(0.375, abs=1e-3)


def test_two_disjoint_and_exactly_touching_squares_add_up_at_dec60():
    import pytest
    w = ta.ra_width_deg(60.0, S)
    apart = ta.tile_union_area([10.0, 10.0 + 2 * w], [60.0, 60.0], S)
    touching = ta.tile_union_area([10.0, 10.0 + w], [60.0, 60.0], S)
    assert apart == pytest.approx(2 * A, rel=1e-3)
    assert touching == pytest.approx(2 * A, rel=1e-3)
    assert ta.overlap_share(2, apart, S) == pytest.approx(0.0, abs=1e-3)


def test_naive_ra_step_would_be_wrong_at_dec60():
    import pytest
    # stepping by S in RA (no cos dec) at dec 60 overlaps by half: union is 1.5 squares, not 2
    got = ta.tile_union_area([10.0, 10.0 + S], [60.0, 60.0], S)
    assert got == pytest.approx(1.5 * A, rel=1e-3)
