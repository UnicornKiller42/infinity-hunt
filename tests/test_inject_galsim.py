import importlib.util
import pathlib
import sys

import numpy as np
import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "inject_galsim.py"
_s = importlib.util.spec_from_file_location("inject_galsim", _p)
ig = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ig)


def noise(seed=0):
    return np.random.default_rng(seed).normal(0, 1, (64, 64))


# pure helpers, these always run (no galsim needed)

def test_module_imports_without_galsim_and_reuses_ic():
    assert ig.ic.CLASSES == ("two", "merged", "shredded", "lost")
    assert ig.ic.classify_outcome is not None and ig.DEFAULT_PSF_FWHM == 0.14


def test_core_params_in_range():
    rng = np.random.default_rng(0)
    for _ in range(50):
        for n, hlr in ig.draw_core_params(rng):
            assert n in (1, 2, 4) and 0.1 <= hlr <= 0.5


def test_core_centres_separation_and_midpoint():
    c1, c2 = ig.core_centres(12.0, 0.7, (32.0, 32.0))
    assert np.isclose(np.hypot(c1[0] - c2[0], c1[1] - c2[1]), 12.0)
    assert np.allclose(((c1[0] + c2[0]) / 2, (c1[1] + c2[1]) / 2), (32, 32))


def test_sep_grid_covers_literature_range():
    assert ig.SEP_GRID[0] == 0.2 and np.isclose(ig.SEP_GRID[-1], 4.0)
    assert ig.SEP_BINS[0] == 0.2 and ig.SEP_BINS[-1] == 4.0


def test_ring_adds_flux_around_core():
    out = ig.plant_core_ring(np.zeros((64, 64)), (32, 32), 100.0, 0.3, np.random.default_rng(1))
    assert 10 <= out.sum() <= 60 + 1e-6


def test_missing_galsim_gives_clear_message(monkeypatch):
    monkeypatch.setitem(sys.modules, "galsim", None)   # makes "import galsim" raise ImportError
    with pytest.raises(ImportError, match="ih-galsim-venv"):
        ig.need_galsim()


# GalSim needed from here on

def test_render_core_unit_flux_and_position():
    pytest.importorskip("galsim")
    st = ig.render_core((64, 64), (20.0, 40.0), 2, 0.3, 0.14)
    assert 0.98 < st.sum() < 1.01
    y, x = np.unravel_index(np.argmax(st), st.shape)
    assert abs(x - 20) <= 1 and abs(y - 40) <= 1


def test_wide_bright_sersic_pair_recovered_as_two():
    pytest.importorskip("galsim")
    img, (c1, c2), (f1, f2) = ig.plant_galsim_pair(noise(2), 20, 1.5, 40, 0.3, params=((1, 0.2), (4, 0.2)))
    assert np.isclose(f1 / f2, 1.5)
    assert ig.ic.classify_outcome(img, c1, c2) == "two"


def test_same_position_cores_merge():
    pytest.importorskip("galsim")
    img, (c1, c2), _ = ig.plant_galsim_pair(noise(3), 0.0, 1.0, 40, 0.0, params=((2, 0.3), (2, 0.3)))
    assert ig.ic.classify_outcome(img, c1, c2) == "merged"


def test_run_trials_rows_and_rings():
    pytest.importorskip("galsim")
    for rings in (False, True):
        rows = ig.run_trials_galsim(ig.ic.synthetic_cutouts(3), np.array([0.5, 3.0]), np.array([1.0, 2.5]), 30, 2,
                                    rings=rings)
        assert rows.shape == (6, 4) and set(rows[:, 3]) <= {0, 1, 2, 3}


def test_cli_synthetic(capsys):
    pytest.importorskip("galsim")
    ig.main(["--synthetic", "3", "--trials", "2", "--psf-fwhm", "0.19"])
    out = capsys.readouterr().out
    assert "planted pairs" in out and "control" in out
