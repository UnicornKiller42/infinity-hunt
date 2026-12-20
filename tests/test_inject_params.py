"""Tests for the new injection parameters (Sersic n, hlr range, flux ratio max, ring width, ring radius, PSF, --realistic).

Goes next to tests/test_inject_galsim.py and uses the same module loading. Only the last two tests need GalSim.
"""
import importlib.util
import pathlib

import numpy as np
import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "inject_galsim.py"
_s = importlib.util.spec_from_file_location("inject_galsim", _p)
ig = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ig)


def test_draw_core_params_defaults_give_the_same_draws():
    old = ig.draw_core_params(np.random.default_rng(5))
    new = ig.draw_core_params(np.random.default_rng(5), ig.SERSIC_N, ig.HLR_RANGE)
    assert old == new


def test_draw_core_params_follow_the_given_ranges():
    rng = np.random.default_rng(2)
    for _ in range(200):
        for n, hlr in ig.draw_core_params(rng, (1, 2), (0.05, 0.15)):
            assert n in (1, 2) and 0.05 <= hlr <= 0.15


def test_realistic_preset_has_the_literature_numbers():
    r = ig.REALISTIC
    assert r["sersic_n"] == (1, 2) and r["hlr_range"] == (0.05, 0.15) and r["ratio_max"] == 1.5
    assert r["ring_sep_frac"] == 0.4 and r["ring_width_px"] == 2.0 and r["psf_fwhm"] == 0.16


def test_ring_radius_follows_the_separation():
    centre, flux = (60.0, 60.0), 100.0
    img = np.zeros((120, 120))
    out = ig.plant_core_ring(img, centre, flux, 0.3, np.random.default_rng(1), sep_px=50.0, sep_frac=0.4)
    yy, xx = np.mgrid[0:120, 0:120]
    r = np.hypot(xx - centre[0], yy - centre[1])
    assert abs((r * out).sum() / out.sum() - 20.0) < 0.5      # 0.4 * 50 px


def test_ring_width_changes_the_profile_width():
    centre = (60.0, 60.0)
    yy, xx = np.mgrid[0:120, 0:120]
    r = np.hypot(xx - centre[0], yy - centre[1])
    spread = []
    for w in (1.0, 2.0):
        out = ig.plant_core_ring(np.zeros((120, 120)), centre, 100.0, 0.3, np.random.default_rng(1), 50.0, 0.4, w)
        m = (r * out).sum() / out.sum()
        spread.append(np.sqrt((((r - m) ** 2) * out).sum() / out.sum()))
    assert abs(spread[0] - 1.0) < 0.15 and abs(spread[1] - 2.0) < 0.2


def test_default_ring_call_is_unchanged():
    a = ig.plant_core_ring(np.zeros((64, 64)), (32, 32), 100.0, 0.3, np.random.default_rng(3))
    b = ig.plant_core_ring(np.zeros((64, 64)), (32, 32), 100.0, 0.3, np.random.default_rng(3), None, 0.0, None)
    assert np.array_equal(a, b)


def test_new_options_exist_and_defaults_are_the_old_values(monkeypatch):
    pytest.importorskip("galsim")
    seen = {}
    monkeypatch.setattr(ig, "run_trials_galsim", lambda *a, **k: (seen.update(args=a), np.zeros((0, 4)))[1])
    monkeypatch.setattr(ig.ic, "run_control", lambda *a, **k: {})
    with pytest.raises(Exception):               # the printing after the empty run fails, only the arguments matter
        ig.main(["--synthetic", "1", "--trials", "1"])
    args = seen["args"]
    assert args[2][0] == 1 and args[2][-1] == 3
    assert args[5] == ig.DEFAULT_PSF_FWHM and args[-4:] == (ig.SERSIC_N, ig.HLR_RANGE, 0.0, None)


def test_realistic_flag_reaches_the_trials(monkeypatch):
    pytest.importorskip("galsim")
    seen = {}
    monkeypatch.setattr(ig, "run_trials_galsim", lambda *a, **k: (seen.update(args=a), np.zeros((0, 4)))[1])
    monkeypatch.setattr(ig.ic, "run_control", lambda *a, **k: {})
    with pytest.raises(Exception):
        ig.main(["--synthetic", "1", "--trials", "1", "--realistic", "--psf-fwhm", "0.19"])
    args = seen["args"]
    assert args[2][-1] == 1.5 and args[5] == 0.19      # explicit flag beats the preset
    assert args[-4:] == ((1, 2), (0.05, 0.15), 0.4, 2.0)
