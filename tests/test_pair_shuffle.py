"""scripts/pair_shuffle.py: random positions, bin counting, pooling, floors, dry run, determinism (all offline)."""
import importlib.util
import pathlib
import socket

import numpy as np
import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "pair_shuffle.py"
spec = importlib.util.spec_from_file_location("pair_shuffle_t", PATH)
ps = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ps)


def sep_deg(ra, dec, ra0, dec0):
    a, d, a0, d0 = map(np.radians, (ra, dec, ra0, dec0))
    c = np.sin(d) * np.sin(d0) + np.cos(d) * np.cos(d0) * np.cos(a - a0)
    return np.degrees(np.arccos(np.clip(c, -1, 1)))


@pytest.mark.parametrize("ra0,dec0", [(49.078, -55.0), (10.0, 85.0), (359.9, 0.0)])
def test_positions_inside_cone(ra0, dec0):
    ra, dec = ps.random_positions(5000, ra0, dec0, 0.4, np.random.default_rng(1))
    assert ((ra >= 0) & (ra < 360)).all()
    assert sep_deg(ra, dec, ra0, dec0).max() <= 0.4 + 1e-9


def test_positions_area_uniform():
    r = sep_deg(*ps.random_positions(40000, 49.0, -55.0, 0.4, np.random.default_rng(2)), 49.0, -55.0)
    # uniform in area means P(r < x) = (x / R)^2 in the flat limit: the median is R / sqrt(2)
    assert abs(np.median(r) - 0.4 / np.sqrt(2)) < 0.005
    assert abs((r < 0.2).mean() - 0.25) < 0.015
    assert abs((r < 0.3).mean() - 0.5625) < 0.015


def test_positions_deterministic():
    a = ps.random_positions(50, 1, 2, 0.4, np.random.default_rng(5))
    b = ps.random_positions(50, 1, 2, 0.4, np.random.default_rng(5))
    assert np.array_equal(a[0], b[0]) and np.array_equal(a[1], b[1])


def test_cone_area():
    assert ps.cone_area_deg2(0.4) == pytest.approx(np.pi * 0.16, rel=1e-3)


def arcsec(s):
    return s / 3600.0


def test_bin_counting_edges_and_ratio():
    # pairs along RA at dec 0, one pair per separation, far apart from each other
    seps = [0.2, 0.4, 0.5, 0.9, 1.2, 1.9, 2.0, 2.5]
    ra, dec, fl = [], [], []
    for n, s in enumerate(seps):
        ra += [n * 0.01, n * 0.01 + arcsec(s)]
        dec += [0.0, 0.0]
        fl += [10.0, 10.0]
    c = ps.bin_counts(ra, dec, fl, 3)
    # 0.2 and 2.5 outside; 0.5 goes to the 0.5-1 bin; 2.0 sits on the last upper edge (float fuzz allowed either way)
    assert c.tolist()[:3] == [1, 2, 1] and c[3] in (1, 2)
    assert c.sum() in (5, 6)


def test_bin_counting_flux_ratio():
    ra = [0.0, arcsec(0.8), 1.0, 1.0 + arcsec(0.8)]
    dec = [0.0] * 4
    fl = [10.0, 30.0, 10.0, 30.1]  # ratio exactly 3 passes, 3.01 fails
    assert ps.bin_counts(ra, dec, fl, 3).tolist() == [0, 1, 0, 0]


def test_floor_filter_after_query():
    ra = [0.0, arcsec(0.8), 1.0, 1.0 + arcsec(0.8)]
    dec = [0.0] * 4
    fl = [4.0, 4.5, 12.0, 11.0]
    assert ps.bin_counts(ra, dec, fl, 3).tolist() == [0, 2, 0, 0]
    assert ps.bin_counts(ra, dec, fl, 5).tolist() == [0, 1, 0, 0]  # the 4 uJy pair is dropped
    assert ps.bin_counts(ra, dec, fl, 20).tolist() == [0, 0, 0, 0]


def test_pool_arithmetic():
    rec = [dict(floor=3, obs=[1, 2, 3, 4], mean=[2.0, 2.0, 1.5, 8.0]),
           dict(floor=3, obs=[0, 2, 3, 4], mean=[2.0, 4.0, 1.5, 0.0]),
           dict(floor=5, obs=[9, 9, 9, 9], mean=[1, 1, 1, 1])]
    obs, mean, ratio = ps.pool(rec, 3)
    assert obs == [1, 4, 6, 8] and mean == [4.0, 6.0, 3.0, 8.0]
    assert ratio == pytest.approx([0.25, 4 / 6, 2.0, 1.0])
    assert np.isnan(ps.pool([dict(floor=3, obs=[1] * 4, mean=[0.0] * 4)], 3)[2]).all()


def fake_catalogue(calls):
    rg = np.random.default_rng(0)

    def cat(ra0, dec0, radius, min_flux, flux_col):
        calls.append((ra0, dec0, radius, min_flux, flux_col))
        ra, dec = ps.random_positions(3000, ra0, dec0, radius, rg)
        fl = rg.uniform(min_flux, 30, 3000)
        return ra, dec, fl, np.zeros((3000, 3))

    return cat


def write_tiles(p, n=8):
    p.write_text("obs_id,ra,dec,url\n" + "".join(f"T{i}_VIS,{40 + i},-50,http://x/{i}\n" for i in range(n)))
    return str(p)


def test_run_queries_once_per_tile_at_lowest_floor(monkeypatch, tmp_path):
    calls = []
    monkeypatch.setattr(ps.scan_dr1, "catalogue", fake_catalogue(calls))
    out = tmp_path / "o.json"
    ps.main(["--tiles", write_tiles(tmp_path / "t.csv"), "--n-tiles", "2", "--n-shuffles", "3",
             "--floors", "5", "3", "--out", str(out)])
    assert len(calls) == 2 and all(c[3] == 3 and c[4] == "flux_detection_total" for c in calls)
    import json
    d = json.loads(out.read_text())
    assert len(d["res"]) == 4 and set(d["pooled"]) == {"5", "3"}


def test_deterministic_with_seed(monkeypatch, tmp_path):
    t = write_tiles(tmp_path / "t.csv")
    res = []
    for _ in range(2):
        monkeypatch.setattr(ps.scan_dr1, "catalogue", fake_catalogue([]))
        monkeypatch.setattr(ps.time, "sleep", lambda s: None)
        tiles = ps.read_tiles(t)
        res.append(ps.run(tiles, ps.pick_tiles(len(tiles), 2, 88), [3, 5], 4, 88, "flux_detection_total"))
    assert res[0] == res[1]
    assert ps.pick_tiles(8, 4, 88) == ps.pick_tiles(8, 4, 88)
    assert all(i * 2 <= t < i * 2 + 2 for i, t in enumerate(ps.pick_tiles(8, 4, 1)))


def test_dry_run_uses_no_network(monkeypatch, tmp_path, capsys):
    def boom(*a, **k):
        raise AssertionError("network used")

    monkeypatch.setattr(socket, "socket", boom)
    monkeypatch.setattr(socket, "create_connection", boom)
    monkeypatch.setattr(ps.scan_dr1, "catalogue", ps.scan_dr1.catalogue)  # the real one, fetch is swapped inside
    assert ps.main(["--tiles", write_tiles(tmp_path / "t.csv"), "--n-tiles", "2", "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert out.count("SELECT ra,dec,flux_detection_total") == 2
    assert "vis_det=1" in out and "CIRCLE('ICRS'" in out and ">=3" in out
    assert "seed 88" in out and "200 shuffles" in out and "floors [3, 5, 10]" in out
