"""scan_dr1.tile_list and cmd_list with a stubbed archive query and a temp file (offline)."""
import csv
import importlib.util
import pathlib
import sys
import types

import pytest
from astropy.table import Table

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "scan_dr1.py"
spec = importlib.util.spec_from_file_location("scan_dr1_lists_t", PATH)
sd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sd)


def stub_irsa(monkeypatch, table, calls):
    """Put a fake astroquery.ipac.irsa module in place whose query_sia returns ``table``."""
    class Irsa:
        @staticmethod
        def query_sia(pos, collection):
            calls.append((pos, collection))
            return table

    mod = types.ModuleType("astroquery.ipac.irsa")
    mod.Irsa = Irsa
    for name in ("astroquery", "astroquery.ipac"):
        monkeypatch.setitem(sys.modules, name, types.ModuleType(name))
    monkeypatch.setitem(sys.modules, "astroquery.ipac.irsa", mod)


def make_table():
    return Table({
        "obs_id": ["T1", "T2", "T3", "T4"],
        "s_ra": [10.0, 11.0, 12.0, 13.0],
        "s_dec": [-1.0, -2.0, -3.0, -4.0],
        "access_url": ["u1", "u2", "u3", "u4"],
        "instrument_name": ["VIS", "NISP", "VIS", "VIS"],
        "dataproduct_subtype": ["science", "science", "weight", "science"],
    })


def test_tile_list_keeps_only_vis_science_rows(monkeypatch):
    calls = []
    stub_irsa(monkeypatch, make_table(), calls)
    rows = sd.tile_list(10.5, -1.5, 0.3)
    assert rows == [("T1", 10.0, -1.0, "u1"), ("T4", 13.0, -4.0, "u4")]
    assert calls[0][1] == sd.COLLECTION


def test_tile_list_passes_radius_in_degrees(monkeypatch):
    calls = []
    stub_irsa(monkeypatch, make_table(), calls)
    sd.tile_list(10.5, -1.5, 0.3)
    centre, radius = calls[0][0]
    assert radius.to("deg").value == pytest.approx(0.3)
    assert centre.ra.deg == pytest.approx(10.5)
    assert centre.dec.deg == pytest.approx(-1.5)


def test_tile_list_empty_result(monkeypatch):
    t = make_table()[:0]
    stub_irsa(monkeypatch, t, [])
    assert sd.tile_list(0, 0, 1) == []


def test_cmd_list_writes_csv_and_reports(monkeypatch, tmp_path, capsys):
    rows = [("T1", 10.0, -1.0, "u1"), ("T4", 13.0, -4.0, "http://x/a,b")]
    monkeypatch.setattr(sd, "tile_list", lambda ra, dec, r: rows)
    out = tmp_path / "tiles.csv"
    args = types.SimpleNamespace(ra=1.0, dec=2.0, radius=0.5, out=str(out))
    sd.cmd_list(args)
    back = list(csv.reader(out.open()))
    assert back == [["T1", "10.0", "-1.0", "u1"], ["T4", "13.0", "-4.0", "http://x/a,b"]]
    assert "2 tiles" in capsys.readouterr().out


def test_cmd_list_empty_gives_empty_file(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(sd, "tile_list", lambda ra, dec, r: [])
    out = tmp_path / "none.csv"
    sd.cmd_list(types.SimpleNamespace(ra=0, dec=0, radius=1, out=str(out)))
    assert out.read_text() == ""
    assert "0 tiles" in capsys.readouterr().out
