"""--flux-col: the chosen column goes into the ADQL, the key, and the saved npz (offline)."""
import importlib.util
import pathlib

import numpy as np
import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "scan_dr1.py"
spec = importlib.util.spec_from_file_location("scan_dr1_fluxcol", PATH)
scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan)


def _text(col):
    return f"ra,dec,{col},spurious_flag,det_quality_flag,deblended_flag\n1,2,5.0,0,0,0\n3,4,7.0,0,0,0"


@pytest.mark.parametrize("col", scan.FLUX_COLS)
def test_adql_and_key_follow_column(monkeypatch, col):
    import infinity_hunt.catalogues as cat

    seen = []
    monkeypatch.setattr(cat, "_fetch", lambda q, **k: seen.append(q) or _text(col))
    ra, dec, flux, fl = scan.catalogue(1, 2, 0.4, 3.0, col)
    assert f"SELECT ra,dec,{col}," in seen[0] and f"WHERE {col}>=3.0" in seen[0]
    assert list(flux) == [5.0, 7.0]
    other = [c for c in scan.FLUX_COLS if c != col][0]
    assert other not in seen[0]
    has_extra = "vis_det=1" in seen[0] and "spurious_flag=0" in seen[0]
    assert has_extra == (col == "flux_detection_total")


def test_default_is_psf(monkeypatch):
    import infinity_hunt.catalogues as cat

    seen = []
    monkeypatch.setattr(cat, "_fetch", lambda q, **k: seen.append(q) or _text("flux_vis_psf"))
    scan.catalogue(1, 2, 0.4, 3.0)
    assert "flux_vis_psf" in seen[0] and "vis_det" not in seen[0]


def test_bad_column_rejected():
    with pytest.raises(ValueError):
        scan.catalogue(1, 2, 0.4, 3.0, "flux_vis_total; DROP")


def test_npz_records_column(monkeypatch, tmp_path):
    import infinity_hunt.fastcut as fc

    got = []
    monkeypatch.setattr(scan, "catalogue", lambda *a, **k: got.append(a) or (
        np.array([10.0, 10.0 + 1.0 / 3600]), np.array([-10.0, -10.0]), np.array([5.0, 4.0])))
    monkeypatch.setattr(fc, "fast_cutouts", lambda url, pos, size: [(np.ones((size, size), np.float32), None) for _ in pos])
    monkeypatch.setattr(fc, "random_sky_positions", lambda url, n, size, seed=0: [(1.0, 1.0)] * n)
    scan.collect_tile("T", 10.0, -10.0, "u", str(tmp_path), flux_col="flux_detection_total")
    assert got[0][4] == "flux_detection_total"
    assert str(np.load(tmp_path / "T.npz")["flux_col"]) == "flux_detection_total"
