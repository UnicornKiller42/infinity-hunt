"""scripts/density_requery.py: the ADQL text, the NaN counting and the density arithmetic (offline)."""
import importlib.util
import math
import pathlib

import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "density_requery.py"
spec = importlib.util.spec_from_file_location("density_requery_t", PATH)
dq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dq)

CSV = ("ra,dec,flux_vis_psf,flux_detection_total,spurious_flag\n"
       "1,2,5.0,6.0,0\n"      # passes both
       "1,2,3.0,2.0,0\n"      # exactly 3 passes, 2 does not
       "1,2,,9.0,0\n"         # NaN psf flux, passes total
       "1,2,8.0,8.0,1\n"      # spurious, never passes
       "1,2,nan,,0\n")        # NaN in both


def test_query_has_cone_and_columns():
    q = dq.build_query(49.078, -55.0, 0.25)
    assert q.startswith("SELECT ra, dec, flux_vis_psf, flux_detection_total, spurious_flag FROM " + dq.CATALOGUE)
    assert "1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', 49.078, -55.0, 0.25))" in q
    assert "flux >=" not in q and "WHERE flux" not in q  # no flux cut, NaN rows must come back


def test_query_follows_flux_columns():
    q = dq.build_query(1.0, 2.0, 0.1, ("flux_x",))
    assert "ra, dec, flux_x, spurious_flag" in q and "flux_vis_psf" not in q


@pytest.mark.parametrize("bad", ["flux; DROP", "a b", "1flux", ""])
def test_bad_column_rejected(bad):
    with pytest.raises(ValueError):
        dq.build_query(1, 2, 0.1, (bad,))


def _rows():
    import csv
    import io
    return list(csv.DictReader(io.StringIO(CSV)))


def test_count_density_psf():
    nan, good, dens = dq.count_density(_rows(), "flux_vis_psf", 3.0, 0.5)
    assert (nan, good) == (2, 2) and dens == 4.0


def test_count_density_total():
    nan, good, dens = dq.count_density(_rows(), "flux_detection_total", 3.0, 2.0)
    assert (nan, good) == (1, 2) and dens == 1.0


def test_truncation_message():
    assert dq.truncation_message(10, 10).startswith("YES")
    assert dq.truncation_message(9, 10) == "no"


def test_dry_run_prints_without_network(monkeypatch, capsys):
    monkeypatch.setattr(dq, "_fetch", lambda *a: pytest.fail("network used"))
    assert dq.main(["--dry-run", "--ra", "10", "--dec", "-20", "--radius", "0.1", "--flux-cols", "flux_a"]) == 0
    out = capsys.readouterr().out
    assert "CIRCLE('ICRS', 10.0, -20.0, 0.1)" in out and "flux_a" in out and "MAXREC=150000" in out


def test_main_prints_densities(monkeypatch, capsys):
    seen = []
    monkeypatch.setattr(dq, "_fetch", lambda q, n: seen.append((q, n)) or CSV)
    assert dq.main(["--radius", "0.5", "--max-rows", "100", "--min-flux", "3.0"]) == 0
    out = capsys.readouterr().out
    area = math.pi * 0.25
    assert seen[0][1] == 100 and "CIRCLE('ICRS', 49.078, -55.0, 0.5)" in seen[0][0]
    assert f"area {area:.4f} deg2" in out and "rows returned: 5, row cap 100, truncated: no" in out
    assert "flux_vis_psf: NaN rows 2 (40%)" in out
    assert f"{2 / area:.0f} per deg2" in out


def test_main_flags_truncation_and_empty(monkeypatch, capsys):
    monkeypatch.setattr(dq, "_fetch", lambda q, n: CSV)
    dq.main(["--max-rows", "5"])
    assert "truncated: YES" in capsys.readouterr().out
    monkeypatch.setattr(dq, "_fetch", lambda q, n: "ra,dec,flux_vis_psf,flux_detection_total,spurious_flag\n")
    dq.main([])
    assert "flux_vis_psf: no rows" in capsys.readouterr().out


def test_fetch_url_and_xml_error(monkeypatch):
    import io
    urls = []

    class R(io.BytesIO):
        def __enter__(self): return self
        def __exit__(self, *a): return False

    monkeypatch.setattr(dq, "urlopen", lambda url, timeout: urls.append(url) or R(b"a,b\n1,2\n"))
    assert dq._fetch("SELECT 1", 77).startswith("a,b")
    assert "MAXREC=77" in urls[0] and "FORMAT=csv" in urls[0]
    monkeypatch.setattr(dq, "urlopen", lambda url, timeout: R(b"<?xml error"))
    with pytest.raises(OSError):
        dq._fetch("SELECT 1", 5)
