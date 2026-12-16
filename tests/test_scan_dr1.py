import csv
import importlib.util
import pathlib
import sys
import types

import numpy as np
import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "scan_dr1.py"
spec = importlib.util.spec_from_file_location("scan_dr1", PATH)
scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan)

S = scan.SIZE
ARCSEC = 1 / 3600 / np.cos(np.radians(10.0))  # RA offset of 1 arcsec on sky at dec -10


def _cut(v=1.0):
    return np.full((S, S), v, np.float32)


@pytest.fixture
def fake_cuts(monkeypatch):
    """Patch catalogue + cutout readers; return the list of requested pair positions."""
    import infinity_hunt.fastcut as fc

    calls = []

    def fast_cutouts(url, pos, size):
        calls.append(list(pos))
        return [(_cut(), None) for _ in pos]

    monkeypatch.setattr(fc, "fast_cutouts", fast_cutouts)
    monkeypatch.setattr(fc, "random_sky_positions", lambda url, n, size, seed=0: [(1.0, 1.0)] * n)
    return calls


def _run_collect(monkeypatch, tmp_path, ra, dec, flux):
    monkeypatch.setattr(scan, "catalogue", lambda *a: (np.array(ra), np.array(dec), np.array(flux, float)))
    n, nb = scan.collect_tile("T1", 10.0, -10.0, "u", str(tmp_path))
    return n, nb, np.load(tmp_path / "T1.npz")


def test_pair_filter_keeps_good_pair(monkeypatch, tmp_path, fake_cuts):
    n, nb, z = _run_collect(monkeypatch, tmp_path, [10.0, 10.0 + 1.0 * ARCSEC], [-10.0, -10.0], [5.0, 4.0])
    assert n == 1 and nb == 12
    assert z["pairs"].shape == (1, S, S) and z["bg"].shape == (12, S, S)
    ra, dec, sep, f1, f2 = z["meta"][0]
    assert sep == pytest.approx(1.0, abs=1e-3) and {f1, f2} == {5.0, 4.0}


@pytest.mark.parametrize("sep,flux,kept", [
    (0.1, [5, 5], 0),      # too close
    (2.5, [5, 5], 0),      # too far
    (1.0, [2.9, 5], 0),    # one below 3 uJy
    (1.0, [3.0, 3.0], 1),  # flux exactly at threshold
    (1.0, [9.0, 3.0], 1),  # ratio exactly 3
    (1.0, [9.1, 3.0], 0),  # ratio above 3
])
def test_pair_filter_cases(monkeypatch, tmp_path, fake_cuts, sep, flux, kept):
    n, _, z = _run_collect(monkeypatch, tmp_path, [10.0, 10.0 + sep * ARCSEC], [-10.0, -10.0], flux)
    assert n == kept and len(z["pairs"]) == kept and z["meta"].shape == (kept, 5)


def test_no_pairs_writes_empty_arrays(monkeypatch, tmp_path, fake_cuts):
    n, _, z = _run_collect(monkeypatch, tmp_path, [10.0, 11.0], [-10.0, -10.0], [5, 5])
    assert n == 0 and z["pairs"].shape == (0, S, S) and z["meta"].shape == (0, 5)


def test_bad_cutouts_dropped(monkeypatch, tmp_path):
    import infinity_hunt.fastcut as fc

    nan = _cut()
    nan[:20] = np.nan  # ~31% non-finite
    monkeypatch.setattr(fc, "fast_cutouts", lambda url, pos, size: [(nan, None)] * len(pos))
    monkeypatch.setattr(fc, "random_sky_positions", lambda url, n, size, seed=0: [(1.0, 1.0)] * n)
    n, nb, _ = _run_collect(monkeypatch, tmp_path, [10.0, 10.0 + ARCSEC], [-10.0, -10.0], [5, 5])
    assert n == 0 and nb == 0


def _write_tiles(path, ids):
    with open(path, "w", newline="") as f:
        csv.writer(f).writerows([[i, "1", "2", f"http://x/{i}"] for i in ids])


def test_collect_resume_skips_existing(monkeypatch, tmp_path):
    d = tmp_path / "out"
    d.mkdir()
    (d / "A.npz").write_bytes(b"keep")
    tiles = tmp_path / "t.csv"
    _write_tiles(tiles, ["A", "B", "C"])
    seen = []

    def fake(obs_id, ra, dec, url, out_dir):
        seen.append(obs_id)
        if obs_id == "C":
            raise RuntimeError("boom")
        np.savez_compressed(d / f"{obs_id}.npz", x=np.zeros(1))
        return 0, 0

    monkeypatch.setattr(scan, "collect_tile", fake)
    ns = types.SimpleNamespace(tiles=str(tiles), dir=str(d), max_tiles=100, shard=0, shards=1)
    scan.cmd_collect(ns)
    assert seen == ["B", "C"]                       # A skipped
    assert (d / "A.npz").read_bytes() == b"keep"    # untouched
    assert not (d / "C.npz").exists()               # failed tile retried next run
    seen.clear()
    scan.cmd_collect(ns)
    assert seen == ["C"]


def test_collect_sharding_and_max_tiles(monkeypatch, tmp_path):
    tiles = tmp_path / "t.csv"
    _write_tiles(tiles, list("ABCDEF"))
    seen = []
    monkeypatch.setattr(scan, "collect_tile", lambda o, *a: seen.append(o) or (0, 0))
    scan.cmd_collect(types.SimpleNamespace(tiles=str(tiles), dir=str(tmp_path / "o"), max_tiles=5, shard=1, shards=2))
    assert seen == ["B", "D"]


def _make_tile(d, name, sigma, n_pairs, meta_base, n_bg=20, seed=0):
    rng = np.random.default_rng(seed)
    bg = rng.normal(0, sigma, (n_bg, S, S)).astype(np.float32)
    pairs = rng.normal(0, sigma, (n_pairs, S, S)).astype(np.float32)
    meta = np.array([[meta_base + i, -1.0, 1.0, 5.0, 4.0] for i in range(n_pairs)]).reshape(-1, 5)
    np.savez_compressed(d / f"{name}.npz", meta=meta, pairs=pairs, bg=bg)
    return bg


@pytest.fixture
def fake_model(monkeypatch):
    rec = {"bg": []}

    def make_training_set(n, shape, backgrounds, seed, **kw):
        rec["bg"].append(backgrounds)
        return np.zeros((6, *shape), np.float32), np.array([1, 0] * 3), None

    def train(X, y, epochs=8):
        return "net"

    def score(net, X, logit=False):
        # deterministic logit: mean pixel value of each input (encodes the pair), tiny for planted zeros
        return np.asarray(X).reshape(len(X), -1).mean(1) + (0 if len(X) != 6 else 0)

    m = types.ModuleType("infinity_hunt.model")
    m.train, m.score = train, score
    s = types.ModuleType("infinity_hunt.synth")
    s.make_training_set = make_training_set
    monkeypatch.setitem(sys.modules, "infinity_hunt.model", m)
    monkeypatch.setitem(sys.modules, "infinity_hunt.synth", s)
    return rec


def test_per_tile_mad_sigma_normalisation(tmp_path, fake_model):
    _make_tile(tmp_path, "a", sigma=10.0, n_pairs=2, meta_base=1.0, seed=1)
    _make_tile(tmp_path, "b", sigma=0.5, n_pairs=2, meta_base=20.0, seed=2)
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv")))
    bg = fake_model["bg"][0]  # first 32 of the 40 normalised backgrounds: 20 of tile a, 12 of tile b
    assert len(bg) == 32
    for chunk in (bg[:20], bg[20:]):
        s = 1.4826 * np.median(np.abs(chunk - np.median(chunk)))
        assert s == pytest.approx(1.0, rel=0.05)


def test_train_skips_tiles_with_few_bg_or_zero_sigma(tmp_path, fake_model):
    _make_tile(tmp_path, "a_ok", 1.0, 2, 1.0, seed=1)
    _make_tile(tmp_path, "b_fewbg", 1.0, 2, 20.0, n_bg=4, seed=2)
    np.savez_compressed(tmp_path / "c_flat.npz", meta=np.array([[30.0, -1, 1, 5, 4]]),
                        pairs=np.ones((1, S, S), np.float32), bg=np.ones((8, S, S), np.float32))
    out = tmp_path / "f.csv"
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(out)))
    assert {float(r["ra"]) for r in csv.DictReader(open(out))} == {1.0, 2.0}


def test_flagged_csv_format_and_sorting(tmp_path, fake_model, capsys):
    _make_tile(tmp_path, "a", 1.0, 5, 1.0, seed=3)
    _make_tile(tmp_path, "b", 1.0, 4, 100.0, seed=4)
    out = tmp_path / "f.csv"
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(out)))
    rows = list(csv.reader(open(out)))
    assert rows[0] == ["ra", "dec", "sep_arcsec", "flux1", "flux2", "logit"]
    body = rows[1:]
    assert len(body) == 9                       # every pair scored exactly once (two halves)
    logits = [float(r[-1]) for r in body]
    assert logits == sorted(logits, reverse=True)
    assert all(len(r) == 6 for r in body)
    assert sorted(float(r[0]) for r in body) == sorted([1.0 + i for i in range(5)] + [100.0 + i for i in range(4)])
    assert "9 scored" in capsys.readouterr().out
