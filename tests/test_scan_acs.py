import csv
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest
from astropy.io import fits
from astropy.wcs import WCS

from infinity_hunt.cores import find_cores

spec = importlib.util.spec_from_file_location("scan_acs", Path(__file__).parents[1] / "scripts" / "scan_acs.py")
scan_acs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan_acs)


def _two_cores():
    img = np.random.default_rng(0).normal(0, 1, (64, 64))
    y, x = np.mgrid[:64, :64]
    for cx in (22, 42):
        img += 200 * np.exp(-((x - cx) ** 2 + (y - 32) ** 2) / 8)
    return img


@pytest.mark.parametrize("row,col", [(5, 5), (32, 22)])  # in the sky, and on a core
@pytest.mark.parametrize("bad", [np.nan, np.inf])
def test_one_bad_pixel_keeps_the_cores(row, col, bad):
    img = _two_cores()
    img[row, col] = bad
    found = find_cores(img)
    assert found is not None
    np.testing.assert_allclose(sorted(found), [(22, 32), (42, 32)], atol=1)


def test_no_cores_in_an_image_without_finite_pixels():
    assert find_cores(np.full((64, 64), np.nan)) is None


def _run(tmp_path, monkeypatch, *args, hits=()):
    """Run the script with the slow parts stubbed. Returns what went into the training set and the scan."""
    w = WCS(naxis=2)
    w.wcs.ctype = ["RA---TAN", "DEC--TAN"]
    w.wcs.crval = [150.0, 2.0]
    w.wcs.cdelt = [-0.03 / 3600, 0.03 / 3600]
    tile = tmp_path / "t.fits"
    fits.PrimaryHDU(np.ones((1000, 512), np.float32), header=w.to_header()).writeto(tile)
    seen = {}

    def random_cutouts(path, n, size_px, seed=0):
        bg = np.random.default_rng(0).normal(0, 2, (8, size_px, size_px)).astype(np.float32)
        bg[0, 0, 0] = np.nan
        return bg, []

    def make_training_set(n, **kw):
        return np.zeros((2,) + kw["shape"]), np.array([1, 0]), []

    def scan_tile(path, score_fn, **kw):
        seen["scale"] = kw["scale"]
        return [dict(h, ra=150.0, dec=2.0) for h in hits]

    monkeypatch.setattr(scan_acs, "random_cutouts", random_cutouts)
    monkeypatch.setattr(scan_acs, "make_training_set", make_training_set)
    monkeypatch.setattr(scan_acs, "train", lambda *a, **k: None)
    monkeypatch.setattr(scan_acs, "scan_tile", scan_tile)
    out = tmp_path / "c.csv"
    monkeypatch.setattr(sys, "argv", ["scan_acs.py", str(tile), "--rounds", "0", "--out", str(out), *args])
    scan_acs.main()
    with open(out) as f:
        seen["cands"] = list(csv.DictReader(f))
    return seen


@pytest.mark.parametrize("binning", ["1", "2"])
def test_noise_scale_ignores_nan(tmp_path, monkeypatch, binning):
    seen = _run(tmp_path, monkeypatch, "--bin", binning)
    assert seen["scale"] == pytest.approx(2 / int(binning), rel=0.1)


def test_merge_radius_is_in_full_resolution_pixels(tmp_path, monkeypatch):
    hits = [{"x": 200, "y": 200, "score": 5.0}, {"x": 300, "y": 200, "score": 4.0}]
    seen = _run(tmp_path, monkeypatch, "--bin", "2", hits=hits)
    assert len(seen["cands"]) == 1
    assert seen["cands"][0]["n_windows"] == "2"


@pytest.mark.parametrize("args,covered", [
    (["--rows", "400"], "rows 0 to 384 of 1000 (38.4%)"),  # the last window ends before --rows
    (["--rows", "400", "--heldout"], "rows 400 to 784 of 1000 (38.4%)"),
    (["--rows", "4000"], "rows 0 to 992 of 1000 (99.2%)"),
    (["--rows", "1000", "--heldout"], "no rows of 1000 (0.0%)"),
])
def test_covered_share_is_printed(tmp_path, monkeypatch, capsys, args, covered):
    _run(tmp_path, monkeypatch, *args)
    assert f"final scan covers {covered}" in capsys.readouterr().out
