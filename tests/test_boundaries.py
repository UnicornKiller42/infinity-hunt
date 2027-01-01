"""Edges behind the published limit: close_pairs, split_halves, dedup_rows and the area from the logs."""
import importlib.util
import math
from pathlib import Path

import numpy as np
import pytest

from infinity_hunt.catalogues import close_pairs, split_halves

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def _load(name):
    spec = importlib.util.spec_from_file_location(name + "_edges", SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


scan = _load("scan_dr1")
logs = _load("limit_from_logs")
AS = 1 / 3600


def test_close_pairs_and_split_halves_take_empty_input():
    assert close_pairs([], []) == []
    assert split_halves([], []).tolist() == []


def test_non_finite_position_fails_loudly_and_is_not_silently_dropped():
    ra, dec = [10.0, 10.0, float("nan")], [0.0, AS, 0.0]
    with pytest.raises(ValueError):
        close_pairs(ra, dec)
    with pytest.raises(ValueError):
        split_halves(ra, dec)
    # a source that the flux cut removes does not matter
    assert len(close_pairs(ra, dec, flux=[5, 5, 0], min_flux=3)) == 1


@pytest.mark.parametrize("ra0", [270.0, 0.0])
def test_split_halves_scales_ra_by_cos_dec(ra0):
    k = math.cos(math.radians(66.0))

    def half(sky_arcsec):
        d = sky_arcsec / 2 * AS / k
        return split_halves([(ra0 - d) % 360, (ra0 + d) % 360], [66.0, 66.0]).tolist()

    assert half(6.3) == [0, 0]
    assert half(6.5) == [0, 1]


def test_split_halves_cutout_side_and_corner():
    assert split_halves([10.0, 10.0], [0.0, 6.39 * AS]).tolist() == [0, 0]
    assert split_halves([10.0, 10.0], [0.0, 6.41 * AS]).tolist() == [0, 1]
    # overlapping corners are farther apart than one side
    assert split_halves([10.0, 10.0 + 6.3 * AS], [0.0, 6.3 * AS]).tolist() == [0, 0]


def _merged(dec=0.0, shift=0.0, dsep=0.0, flux_factor=1.0, f2=4.0):
    a = [10.0, dec, 1.5, 5.0, f2, 1.0]
    b = [10.0, dec + shift * AS, 1.5 + dsep, 5.0 * flux_factor, f2, 0.0]
    return len(scan.dedup_rows([a, b])) == 1


def test_dedup_rows_tolerance_edges():
    assert _merged(shift=0.19) and not _merged(shift=0.21)
    assert _merged(dsep=0.019) and not _merged(dsep=0.021)
    assert _merged(flux_factor=1.0009) and not _merged(flux_factor=1.002)
    assert _merged(f2=float("nan"))


def test_dedup_rows_separation_tolerance_widens_with_declination():
    # at dec 66 the allowance is 0.02 + 1.6 arcsec * tan(66) * radians(1.6), about 0.12
    for dec in (66.0, -66.0):
        assert _merged(dec=dec, dsep=0.10)
        assert not _merged(dec=dec, dsep=0.14)


def test_effective_area_is_capped_at_half_the_circle():
    log = "900 sources, 100 pairs\n80 scored, 0 above a logit of 2.2 -> x.csv\n"
    assert logs.effective_area_deg2([log], 18) == pytest.approx(math.pi * 0.3 ** 2 / 2)
    assert logs.effective_area_deg2(["9 sources, 0 pairs\n0 scored, 0 above\n"], 18) == 0.0
