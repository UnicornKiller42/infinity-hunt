"""scripts/match_candidates.py with the catalogue query replaced by a stub (offline)."""
import csv
import importlib.util
import pathlib
import sys

import numpy as np
import pytest
from astropy.io import fits

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "match_candidates.py"
spec = importlib.util.spec_from_file_location("match_candidates_t", PATH)
mc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mc)

ACS_COLS = ["ra", "dec", "x", "y", "logit", "n_windows", "core1_x", "core1_y", "core2_x", "core2_y"]
PAIR_COLS = ["ra", "dec", "sep_arcsec", "logit", "core1_x", "core1_y", "core2_x", "core2_y", "ring"]


def _tile(path, ra, dec):
    h = fits.Header()
    h["CTYPE1"], h["CTYPE2"] = "RA---TAN", "DEC--TAN"
    h["CRVAL1"], h["CRVAL2"] = ra, dec
    h["CRPIX1"] = h["CRPIX2"] = 100.5
    h["CD1_1"], h["CD2_2"] = -0.1 / 3600, 0.1 / 3600
    h["CD1_2"] = h["CD2_1"] = 0.0
    fits.PrimaryHDU(np.zeros((200, 200), np.float32), h).writeto(path)
    return str(path)


def _run(tmp_path, monkeypatch, ra, dec, cols, row, cone):
    tile = _tile(tmp_path / "t.fits", ra, dec)
    cand, out = tmp_path / "c.csv", tmp_path / "m.csv"
    with open(cand, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerow(row)
    monkeypatch.setattr(mc, "cone", cone)
    monkeypatch.setattr(sys, "argv", ["match_candidates.py", tile, str(cand), "--out", str(out)])
    mc.main()
    return list(csv.DictReader(open(out)))


def _row(ra, dec):
    return {"ra": ra, "dec": dec, "x": 100, "y": 100, "logit": 3, "n_windows": 1,
            "core1_x": 92, "core1_y": 99.5, "core2_x": 107, "core2_y": 99.5}


def test_outside_cosmos_is_not_covered_and_not_queried(tmp_path, monkeypatch, capsys):
    def cone(*a):
        pytest.fail("COSMOS table asked for a position outside COSMOS")

    out = _run(tmp_path, monkeypatch, 60.0, -48.0, ACS_COLS, _row(60.0, -48.0), cone)
    assert out[0]["xray_in_gap"] == out[0]["radio_in_gap"] == "not covered"
    text = capsys.readouterr().out
    assert "not covered" in text and "source in the gap: 0" not in text


def test_inside_cosmos_counts_the_gap_source(tmp_path, monkeypatch):
    def cone(catalog, ra, dec, radius):
        return {"ra": np.array([150.12]), "dec": np.array([2.21])}

    out = _run(tmp_path, monkeypatch, 150.12, 2.21, ACS_COLS, _row(150.12, 2.21), cone)
    assert out[0]["xray_in_gap"] == out[0]["radio_in_gap"] == "1"


def test_cutout_pixels_of_scan_pairs_are_refused(tmp_path, monkeypatch):
    row = {"ra": 150.12, "dec": 2.21, "sep_arcsec": 1.2, "logit": 3, "core1_x": 26, "core1_y": 32,
           "core2_x": 38, "core2_y": 32, "ring": 0.5}
    with pytest.raises(SystemExit, match="cutout pixels"):
        _run(tmp_path, monkeypatch, 150.12, 2.21, PAIR_COLS, row, lambda *a: pytest.fail("queried"))
