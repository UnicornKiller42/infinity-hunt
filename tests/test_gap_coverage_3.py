"""Coverage for two more known gaps: the edge rule and centring of cutouts_from_tile, and the boundaries of
crossmatch.gap_sources plus the dedup in collect_pairs. Synthetic inputs only, no network."""
import csv
import importlib.util
import pathlib
import sys

import numpy as np
import pytest
from astropy.io import fits
from astropy.wcs import WCS

from infinity_hunt import crossmatch, cutouts

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules.setdefault(name, mod)
    spec.loader.exec_module(mod)
    return mod


collect_pairs = _load("collect_pairs_gap3", "scripts/collect_pairs.py")


# ---- gap 9: cutouts_from_tile ---------------------------------------------------------------------------

def _wcs():
    w = WCS(naxis=2)
    w.wcs.ctype = ["RA---TAN", "DEC--TAN"]
    w.wcs.crval = [150.0, 2.0]
    w.wcs.crpix = [500, 500]
    w.wcs.cdelt = [-0.1 / 3600, 0.1 / 3600]
    return w


def _data():
    return np.arange(1000 * 1000, dtype=np.float32).reshape(1000, 1000)


def _tile(path):
    fits.PrimaryHDU(_data(), header=_wcs().to_header()).writeto(path)


def _radec(x, y):
    """Sky position of the 0-based pixel (x, y) of the test tile."""
    c = _wcs().pixel_to_world(x, y)
    return float(c.ra.deg), float(c.dec.deg)


def test_edge_exactly_touching_is_accepted_one_pixel_further_is_not(tmp_path):
    p = tmp_path / "tile.fits"
    _tile(p)
    size = 32
    # x = 16 gives x0 = 0, which still fits. x = 15 gives x0 = -1, which does not.
    res = cutouts.cutouts_from_tile(str(p), [_radec(16, 500), _radec(15, 500)], size_px=size)
    assert res[0] is not None and res[0][0].shape == (size, size)
    assert res[1] is None
    # the accepted cutout starts exactly at column 0 of the tile
    assert res[0][0][0, 0] == _data()[500 - 16, 0]


def test_far_edges_follow_the_same_rule(tmp_path):
    p = tmp_path / "tile.fits"
    _tile(p)
    size = 32
    # x0 + size must not exceed nx: x = 984 gives x0 = 968 and the last column is 999, x = 985 runs over.
    res = cutouts.cutouts_from_tile(str(p), [_radec(984, 500), _radec(985, 500),
                                             _radec(500, 984), _radec(500, 985)], size_px=size)
    assert res[0] is not None and res[2] is not None
    assert res[1] is None and res[3] is None
    assert res[0][0][0, -1] == _data()[500 - 16, 999]


def test_position_sits_at_pixel_half_size(tmp_path):
    p = tmp_path / "tile.fits"
    _tile(p)
    size = 32
    ra, dec = _radec(300.0, 400.0)
    (data, w), = cutouts.cutouts_from_tile(str(p), [(ra, dec)], size_px=size)
    # integer pixel positions round to themselves, so the centre is exact
    assert data[size // 2, size // 2] == _data()[400, 300]
    back = w.pixel_to_world(size // 2, size // 2)
    assert abs(back.ra.deg - ra) * 3600 * np.cos(np.radians(dec)) < 0.1 * 0.1  # within 0.1 px (0.1 arcsec/px)
    assert abs(back.dec.deg - dec) * 3600 < 0.1 * 0.1


def test_half_pixel_offset_stays_within_half_a_pixel(tmp_path):
    p = tmp_path / "tile.fits"
    _tile(p)
    size = 32
    ra, dec = _radec(300.4, 400.4)  # the position is not on a pixel centre, so rounding moves it
    (data, w), = cutouts.cutouts_from_tile(str(p), [(ra, dec)], size_px=size)
    x, y = w.world_to_pixel(_wcs().pixel_to_world(300.4, 400.4))
    assert abs(x - size // 2) <= 0.5 + 1e-6 and abs(y - size // 2) <= 0.5 + 1e-6


def test_cutout_wcs_maps_back_to_the_tile(tmp_path):
    p = tmp_path / "tile.fits"
    _tile(p)
    ra, dec = _radec(700.0, 250.0)
    (data, w), = cutouts.cutouts_from_tile(str(p), [(ra, dec)], size_px=64)
    full = _wcs()
    for px, py in [(0, 0), (63, 63), (10, 40)]:
        a = w.pixel_to_world(px, py)
        b = full.pixel_to_world(700 - 32 + px, 250 - 32 + py)
        assert a.separation(b).arcsec < 1e-4


def test_empty_primary_hdu_reads_the_first_extension(tmp_path):
    p = tmp_path / "ext.fits"
    fits.HDUList([fits.PrimaryHDU(), fits.ImageHDU(_data(), header=_wcs().to_header())]).writeto(p)
    (data, w), = cutouts.cutouts_from_tile(str(p), [_radec(300.0, 400.0)], size_px=32)
    assert data.shape == (32, 32) and data.dtype == np.float32
    assert data[16, 16] == _data()[400, 300]


# ---- gap 10: crossmatch.gap_sources ---------------------------------------------------------------------

RA0, DEC0 = 150.0, 2.0
SEP = 1.4  # arcsec between the cores
COSD = np.cos(np.radians(DEC0))


def _ra(arcsec_along_axis, centre=RA0):
    """RA in degrees that lies the given number of arcsec from `centre` along the RA axis on the sky."""
    return centre + arcsec_along_axis / 3600 / COSD


CORE1 = (_ra(-SEP / 2), DEC0)
CORE2 = (_ra(+SEP / 2), DEC0)


def _gap(src_ra, src_dec, **kw):
    return crossmatch.gap_sources(CORE1, CORE2, [src_ra], [src_dec], **kw)


def test_gap_sources_midpoint_in_and_core_out():
    cat_ra = [RA0, CORE1[0], CORE2[0]]
    cat_dec = [DEC0, DEC0, DEC0]
    assert crossmatch.gap_sources(CORE1, CORE2, cat_ra, cat_dec) == [0]


def test_gap_sources_perpendicular_boundary():
    # max_perp_frac is 0.25 of the separation, so 0.24 is in and 0.26 is out
    assert _gap(RA0, DEC0 + 0.24 * SEP / 3600, ring_radius_arcsec=0.1) == [0]
    assert _gap(RA0, DEC0 + 0.26 * SEP / 3600, ring_radius_arcsec=0.1) == []
    assert _gap(RA0, DEC0 + 0.30 * SEP / 3600) == []  # the default ring radius does not change that


def test_gap_sources_axial_boundary():
    # max_axis_frac is 0.35. A small ring radius keeps the core-distance rule out of the way.
    assert _gap(_ra(0.349 * SEP), DEC0, ring_radius_arcsec=0.1) == [0]
    assert _gap(_ra(0.351 * SEP), DEC0, ring_radius_arcsec=0.1) == []
    assert _gap(_ra(-0.349 * SEP), DEC0, ring_radius_arcsec=0.1) == [0]
    assert _gap(_ra(-0.351 * SEP), DEC0, ring_radius_arcsec=0.1) == []


def test_gap_sources_default_ring_radius_is_sep_over_2_1():
    # With the default ring radius of 1.4/2.1 = 0.667 arcsec the source must be 0.333 arcsec from each core.
    # At 0.34 of the separation it is 0.7 - 0.476 = 0.224 from the near core, which is too close.
    src = _ra(0.34 * SEP)
    assert _gap(src, DEC0) == []
    # An explicit smaller ring radius lets the same source through, so the default really is in play.
    assert _gap(src, DEC0, ring_radius_arcsec=0.1) == [0]
    # And a ring radius of exactly sep / 2.1 given by hand behaves like the default.
    assert _gap(src, DEC0, ring_radius_arcsec=SEP / 2.1) == []


def test_gap_sources_ra_scaling_uses_cos_dec():
    # The same sky geometry at dec 60: a source 0.349 sep along the axis is in, 0.351 is out.
    dec = 60.0
    k = np.cos(np.radians(dec))
    c1 = (RA0 - SEP / 2 / 3600 / k, dec)
    c2 = (RA0 + SEP / 2 / 3600 / k, dec)
    inside = RA0 + 0.349 * SEP / 3600 / k
    outside = RA0 + 0.351 * SEP / 3600 / k
    assert crossmatch.gap_sources(c1, c2, [inside], [dec], ring_radius_arcsec=0.1) == [0]
    assert crossmatch.gap_sources(c1, c2, [outside], [dec], ring_radius_arcsec=0.1) == []


def test_gap_sources_empty_catalogue():
    assert crossmatch.gap_sources(CORE1, CORE2, [], []) == []


# ---- gap 10: collect_pairs.collect ----------------------------------------------------------------------

def _csv(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["ra", "dec", "logit"])
        w.writeheader()
        w.writerows({"ra": r, "dec": d, "logit": l} for r, d, l in rows)
    return str(path)


def test_collect_threshold_scored_and_order(tmp_path):
    a = _csv(tmp_path / "a.csv", [(10.0, 1.0, 2.5), (11.0, 1.0, 2.2), (12.0, 1.0, 5.0)])
    b = _csv(tmp_path / "b.csv", [(13.0, 1.0, 3.0)])
    scored, kept = collect_pairs.collect([a, b], threshold=2.2)
    assert scored == 4  # every row counts as scored, including the one exactly at the threshold
    assert [float(r["logit"]) for r in kept] == [5.0, 3.0, 2.5]  # strictly above 2.2, strongest first


def test_collect_dedup_keeps_the_stronger_row(tmp_path):
    # 0.5 arcsec apart is a duplicate, 3 arcsec apart is not
    a = _csv(tmp_path / "a.csv", [(10.0, 1.0, 3.0), (10.0 + 0.5 / 3600, 1.0, 4.0), (10.0 + 3.0 / 3600, 1.0, 2.5)])
    scored, kept = collect_pairs.collect([a], threshold=2.2)
    assert [float(r["logit"]) for r in kept] == [4.0, 2.5]


def test_collect_dedup_bound_is_strict_at_one_arcsec(tmp_path):
    # the keep test is `> dedup_arcsec`, so a pair a hair inside 1 arcsec is merged and a hair outside is kept
    inside = _csv(tmp_path / "i.csv", [(10.0, 1.0, 4.0), (10.0, 1.0 + 0.99 / 3600, 3.0)])
    outside = _csv(tmp_path / "o.csv", [(10.0, 1.0, 4.0), (10.0, 1.0 + 1.01 / 3600, 3.0)])
    assert len(collect_pairs.collect([inside])[1]) == 1
    assert len(collect_pairs.collect([outside])[1]) == 2


def test_collect_nothing_above_threshold(tmp_path):
    a = _csv(tmp_path / "a.csv", [(10.0, 1.0, 0.5)])
    assert collect_pairs.collect([a]) == (1, [])


def test_collect_dedup_across_ra_wrap(tmp_path):
    a = _csv(tmp_path / "a.csv", [(359.99999, 10.0, 4.0), (0.00001, 10.0, 3.0)])
    scored, kept = collect_pairs.collect([a])
    assert len(kept) == 1


# ---- counterpart hypotheses: gap, nucleus_a, nucleus_b ---------------------------------------------------

def _cp(src_ra, src_dec, **kw):
    return crossmatch.counterpart_sources(CORE1, CORE2, [src_ra], [src_dec], **kw)


def test_counterpart_default_matches_gap_sources():
    cat_ra = [RA0, CORE1[0], CORE2[0], _ra(0.1)]
    cat_dec = [DEC0] * 4
    old = crossmatch.gap_sources(CORE1, CORE2, cat_ra, cat_dec)
    new = crossmatch.counterpart_sources(CORE1, CORE2, cat_ra, cat_dec)
    assert [i for i, _ in new] == old
    assert {h for _, h in new} == {"gap"}


def test_counterpart_midpoint_is_gap_in_every_mode_that_looks_at_gap():
    assert _cp(RA0, DEC0, mode="gap") == [(0, "gap")]
    assert _cp(RA0, DEC0, mode="either") == [(0, "gap")]


def test_counterpart_midpoint_rejected_in_nuclei_mode():
    assert _cp(RA0, DEC0, mode="nuclei") == []


def test_counterpart_on_nucleus_a_and_b():
    assert _cp(CORE1[0], DEC0, mode="nuclei") == [(0, "nucleus_a")]
    assert _cp(CORE2[0], DEC0, mode="either") == [(0, "nucleus_b")]


def test_counterpart_on_nucleus_ignored_by_default():
    assert _cp(CORE1[0], DEC0) == []
    assert _cp(CORE1[0], DEC0, mode="gap") == []


def test_counterpart_outside_both_hypotheses():
    far = _ra(5.0)
    assert _cp(far, DEC0, mode="either") == []
    assert _cp(RA0, DEC0 + 3 / 3600, mode="either") == []


def test_counterpart_nucleus_radius_boundary():
    inside = _ra(-SEP / 2 + 0.14 * SEP)
    outside = _ra(-SEP / 2 + 0.16 * SEP)
    assert _cp(inside, DEC0, mode="nuclei") == [(0, "nucleus_a")]
    assert _cp(outside, DEC0, mode="nuclei") == []
    assert _cp(outside, DEC0, mode="nuclei", nucleus_frac=0.2) == [(0, "nucleus_a")]


def test_counterpart_tie_between_nuclei_goes_to_a():
    # a wide nucleus circle covers the midpoint, which is equally far from both cores
    got = crossmatch.counterpart_hypothesis((-1.0, 0.0), (1.0, 0.0), (0.0, 0.0), 0.1,
                                            mode="nuclei", nucleus_frac=0.6)
    assert got == "nucleus_a"


def test_counterpart_gap_wins_over_nucleus_in_either():
    got = crossmatch.counterpart_hypothesis((-1.0, 0.0), (1.0, 0.0), (0.0, 0.0), 0.1,
                                            mode="either", nucleus_frac=0.6)
    assert got == "gap"


def test_counterpart_closer_nucleus_wins_when_circles_overlap():
    got = crossmatch.counterpart_hypothesis((-1.0, 0.0), (1.0, 0.0), (0.3, 0.0), 0.1,
                                            mode="nuclei", nucleus_frac=0.9)
    assert got == "nucleus_b"


def test_counterpart_bad_mode_and_degenerate_pair():
    with pytest.raises(ValueError):
        _cp(RA0, DEC0, mode="both")
    assert crossmatch.counterpart_hypothesis((0, 0), (0, 0), (0, 0), 1.0, mode="nuclei") is None


# ---- midpoint across RA 0/360 -----------------------------------------------------------------------------

@pytest.mark.parametrize("dec", [2.0, 60.0])
def test_gap_and_counterpart_sources_across_ra_zero(dec):
    half = SEP / 2 / 3600 / np.cos(np.radians(dec))
    c1, c2 = (360.0 - half, dec), (half, dec)
    cat_ra, cat_dec = [0.0, 360.0 - 1e-6, 180.0, c1[0]], [dec] * 4
    for a, b in ((c1, c2), (c2, c1)):
        assert crossmatch.gap_sources(a, b, cat_ra, cat_dec) == [0, 1]
        assert crossmatch.counterpart_sources(a, b, cat_ra, cat_dec) == [(0, "gap"), (1, "gap")]
