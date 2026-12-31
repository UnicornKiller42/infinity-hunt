"""Tests for the offline position match."""
import importlib.util
import os

import numpy as np
import pytest

_ROOT = os.path.join(os.path.dirname(__file__), "..")
_spec = importlib.util.spec_from_file_location("match_positions", os.path.join(_ROOT, "scripts", "match_positions.py"))
mp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mp)


def test_separation_handles_ra_wrap_and_declination():
    assert mp.separation_arcsec(359.9999, 0.0, 0.0001, 0.0) == pytest.approx(0.72, rel=1e-6)
    assert mp.separation_arcsec(10.0, 60.0, 10.001, 60.0) == pytest.approx(1.8, rel=1e-4)


def test_nearest_respects_the_radius_and_takes_the_closest():
    ra, dec = np.array([10.0, 20.0]), np.array([0.0, 0.0])
    lra = np.array([10.001, 10.0005, 50.0])
    got = mp.nearest(ra, dec, lra, np.zeros(3), radius=5)
    assert got[0][0] == 1 and got[0][1] == pytest.approx(1.8)
    assert got[1] is None
    assert mp.nearest(ra, dec, np.array([]), np.array([]), radius=5) == [None, None]


def test_main_reports_matches_with_other_column_names(tmp_path, capsys):
    other = tmp_path / "list.csv"
    other.write_text("id,RA_deg,Dec_deg\n1,10.0005,0\n2,,\n")
    mine = tmp_path / "mine.csv"
    mine.write_text("ra,dec,logit\n10.0,0.0,3.1\n30.0,0.0,2.5\n")
    mp.main([str(other), str(mine), "--list-ra", "RA_deg", "--list-dec", "Dec_deg"])
    out = capsys.readouterr().out
    assert "1 rows without a position left out" in out
    assert "1 of 2 rows within 5 arcsec of one of 1 list positions" in out
    assert "is 1.8 arcsec from list position" in out


def test_missing_column_and_bad_radius_stop(tmp_path):
    f = tmp_path / "a.csv"
    f.write_text("x,y\n1,2\n")
    with pytest.raises(SystemExit, match="lacks the columns"):
        mp.main([str(f), str(f)])
    with pytest.raises(SystemExit, match="--radius"):
        mp.main([str(f), str(f), "--radius", "0"])


def test_list_without_a_usable_position_stops(tmp_path):
    other = tmp_path / "list.csv"
    other.write_text("ra,dec\n10:00:00,+02:00:00\n")
    mine = tmp_path / "mine.csv"
    mine.write_text("ra,dec\n10.0,0.0\n")
    with pytest.raises(SystemExit, match="decimal degrees"):
        mp.main([str(other), str(mine)])
