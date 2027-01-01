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
    monkeypatch.setattr(scan, "catalogue", lambda *a, **k: (np.array(ra), np.array(dec), np.array(flux, float)))
    n, nb = scan.collect_tile("T1", 10.0, -10.0, "u", str(tmp_path))
    return n, nb, np.load(tmp_path / "T1.npz")


def test_pair_filter_keeps_good_pair(monkeypatch, tmp_path, fake_cuts):
    n, nb, z = _run_collect(monkeypatch, tmp_path, [10.0, 10.0 + 1.0 * ARCSEC], [-10.0, -10.0], [5.0, 4.0])
    assert n == 1 and nb == 12
    assert z["pairs"].shape == (1, S, S) and z["bg"].shape == (12, S, S)
    ra, dec, sep, f1, f2, *fl = z["meta"][0]
    assert len(fl) == 6 and np.isnan(fl).all()  # 3-tuple catalogue: flags unknown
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
    assert n == kept and len(z["pairs"]) == kept and z["meta"].shape == (kept, 11)


def test_no_pairs_writes_empty_arrays(monkeypatch, tmp_path, fake_cuts):
    n, _, z = _run_collect(monkeypatch, tmp_path, [10.0, 11.0], [-10.0, -10.0], [5, 5])
    assert n == 0 and z["pairs"].shape == (0, S, S) and z["meta"].shape == (0, 11)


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

    def fake(obs_id, ra, dec, url, out_dir, **kw):
        seen.append(obs_id)
        if obs_id == "C":
            raise RuntimeError("boom")
        np.savez_compressed(d / f"{obs_id}.npz", x=np.zeros(1))
        return 0, 0

    monkeypatch.setattr(scan, "collect_tile", fake)
    ns = types.SimpleNamespace(tiles=str(tiles), dir=str(d), max_tiles=100, shard=0, shards=1)
    with pytest.raises(SystemExit):                 # C fails, and A cannot be read
        scan.cmd_collect(ns)
    assert seen == ["B", "C"]                       # A skipped
    assert (d / "A.npz").read_bytes() == b"keep"    # untouched
    assert not (d / "C.npz").exists()               # failed tile retried next run
    seen.clear()
    with pytest.raises(SystemExit):
        scan.cmd_collect(ns)
    assert seen == ["C"]


def test_collect_sharding_and_max_tiles(monkeypatch, tmp_path):
    tiles = tmp_path / "t.csv"
    _write_tiles(tiles, list("ABCDEF"))
    seen = []
    monkeypatch.setattr(scan, "collect_tile", lambda o, *a, **kw: seen.append(o) or (0, 0))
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
    m.__file__ = s.__file__ = __file__  # run_key reads both files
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


def test_collect_carries_flags(monkeypatch, tmp_path, fake_cuts):
    flags = np.array([[1, 0, 2], [0, 4, 0]], float)
    monkeypatch.setattr(scan, "catalogue", lambda *a, **k: (np.array([10.0, 10.0 + ARCSEC]), np.array([-10.0, -10.0]),
                                                      np.array([5.0, 4.0]), flags))
    scan.collect_tile("T1", 10.0, -10.0, "u", str(tmp_path))
    m = np.load(tmp_path / "T1.npz")["meta"][0]
    assert m.shape == (11,)
    # order of members may vary; check spur/dq/db pairs stay consistent with their flux
    f1, f2 = m[3], m[4]
    exp = {5.0: (1, 0, 2), 4.0: (0, 4, 0)}
    assert (m[5], m[7], m[9]) == exp[f1] and (m[6], m[8], m[10]) == exp[f2]


def test_catalogue_selects_flags_and_drops_nan_flux(monkeypatch):
    import infinity_hunt.catalogues as cat

    seen = []
    text = ("ra,dec,flux_vis_psf,spurious_flag,det_quality_flag,deblended_flag\n"
            "1,2,5.0,1,0,0\n3,4,,0,0,0\n5,6,7.0,,0,1")
    monkeypatch.setattr(cat, "_fetch", lambda q, **k: seen.append(q) or text)
    ra, dec, flux, fl = scan.catalogue(1, 2, 0.4, 3.0)
    assert all(f in seen[0] for f in scan.FLAGS)
    assert list(ra) == [1.0, 5.0] and list(flux) == [5.0, 7.0]
    assert fl[0].tolist() == [1, 0, 0] and np.isnan(fl[1, 0]) and fl[1, 2] == 1


def _make_flag_tile(d, name, spurs, base):
    rng = np.random.default_rng(5)
    n = len(spurs)
    meta = np.array([[base + i, -1.0, 1.0, 5.0, 4.0, s1, s2, 0, 0, 0, 0] for i, (s1, s2) in enumerate(spurs)], float)
    np.savez_compressed(d / f"{name}.npz", meta=meta, pairs=rng.normal(0, 1, (n, S, S)).astype(np.float32),
                        bg=rng.normal(0, 1, (20, S, S)).astype(np.float32))


def test_flag_columns_in_csv_and_drop_spurious(tmp_path, fake_model):
    _make_flag_tile(tmp_path, "a", [(0, 0), (1, 0), (0, 1), (0, 0)], 1.0)
    out = tmp_path / "f.csv"
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(out)))
    rows = list(csv.reader(open(out)))
    assert rows[0] == ["ra", "dec", "sep_arcsec", "flux1", "flux2", "logit", "spur1", "spur2"] and len(rows) == 5
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(out), drop_spurious=True, overwrite=True))
    body = list(csv.DictReader(open(out)))
    assert sorted(float(r["ra"]) for r in body) == [1.0, 4.0]
    assert all(r["spur1"] == "0" and r["spur2"] == "0" for r in body)


def test_old_five_column_files_have_unknown_flags(tmp_path, fake_model):
    _make_tile(tmp_path, "old", 1.0, 3, 1.0, seed=1)
    out = tmp_path / "f.csv"
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(out), drop_spurious=True))
    rows = list(csv.reader(open(out)))
    assert rows[0] == ["ra", "dec", "sep_arcsec", "flux1", "flux2", "logit"] and len(rows) == 4


def test_mixed_old_and_new_files(tmp_path, fake_model):
    _make_tile(tmp_path, "old", 1.0, 2, 1.0, seed=1)
    _make_flag_tile(tmp_path, "new", [(1, 0), (0, 0)], 50.0)
    out = tmp_path / "f.csv"
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(out), drop_spurious=True))
    body = list(csv.DictReader(open(out)))
    assert sorted(float(r["ra"]) for r in body) == [1.0, 2.0, 51.0]
    assert {r["spur1"] for r in body if float(r["ra"]) < 10} == {""}


def test_flux_bins_log_spaced():
    e = scan.flux_bins(10, 1000)
    assert len(e) == 6 and e[0] == pytest.approx(10) and e[-1] == pytest.approx(1000)
    assert np.allclose(np.diff(np.log(e)), np.log(100) / 5)


def test_recall_by_flux_follows_range():
    fluxes = [12, 12, 900, 1000, 900]
    y = np.array([1, 1, 1, 1, 0])
    labels = [{"flux": f} for f in fluxes[:4]] + [None]
    logits = np.array([0.0, 3.0, 3.0, 3.0, 9.0])
    r = scan.recall_by_flux(logits, y, labels, 10, 1000)
    assert len(r) == 5 and r[0][2] == 0.5 and r[0][3] == 2
    assert r[-1][2] == 1.0 and r[-1][3] == 2  # 1000 falls in the last bin, the negative is ignored
    assert np.isnan(r[2][2])


def test_train_passes_flux_range(tmp_path, fake_model, monkeypatch):
    _make_tile(tmp_path, "a", sigma=1.0, n_pairs=2, meta_base=1.0, seed=1)
    seen = []
    orig = sys.modules["infinity_hunt.synth"].make_training_set
    def spy(*a, **kw):
        seen.append(kw.get("flux_range"))
        return orig(*a, **kw)
    monkeypatch.setattr(sys.modules["infinity_hunt.synth"], "make_training_set", spy)
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv")))
    assert set(seen) == {(100.0, 1000.0)}
    seen.clear()
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv"), flux_min=10, flux_max=300,
                                         overwrite=True))
    assert set(seen) == {(10.0, 300.0)}
    with pytest.raises(SystemExit):
        scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv"), flux_min=50, flux_max=50,
                                             overwrite=True))


def test_old_file_with_no_pairs_does_not_crash(tmp_path, fake_model):
    _make_tile(tmp_path, "old_empty", 1.0, 0, 1.0, seed=1)
    z = np.load(tmp_path / "old_empty.npz")
    np.savez_compressed(tmp_path / "old_empty.npz", meta=np.zeros((0, 5)), pairs=z["pairs"][:0], bg=z["bg"])
    _make_tile(tmp_path, "old", 1.0, 2, 1.0, seed=2)
    out = tmp_path / "f.csv"
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(out)))
    assert len(list(csv.reader(open(out)))) == 3


def test_dq_default_value():
    assert scan.DQ_DROP_DEFAULT == 1421


def test_dq_off_by_default():
    assert not scan.dq_drop([1, 4, 1024, 0], [0, 0, 0, 0], 0).any()


@pytest.mark.parametrize("bit", [1, 4, 8, 128, 256, 1024])
def test_dq_each_bit_dropped_from_either_member(bit):
    assert scan.dq_drop([bit], [0], bit).tolist() == [True]
    assert scan.dq_drop([0], [bit], bit).tolist() == [True]
    assert scan.dq_drop([bit | 2], [0], scan.DQ_DROP_DEFAULT).tolist() == [True]
    assert scan.dq_drop([bit], [0], "default").tolist() == [True]


def test_dq_mask_is_by_value_not_bit_number():
    assert scan.dq_drop([4], [0], 4).tolist() == [True]
    assert scan.dq_drop([4], [0], 3).tolist() == [False]


def test_dq_nan_never_dropped():
    nan = float("nan")
    assert scan.dq_drop([nan, nan], [nan, 0], "default").tolist() == [False, False]
    assert scan.dq_drop([nan, 4], [0, nan], scan.DQ_DROP_DEFAULT).tolist() == [False, True]


def test_dq_blended_and_extended_kept():
    assert not scan.dq_drop([2, 512, 514, 0], [0, 0, 2, 512], "default").any()


def test_dq_parse():
    assert scan.parse_dq_mask("default") == scan.DQ_DROP_DEFAULT
    assert scan.parse_dq_mask("12") == 12 and scan.parse_dq_mask(0) == 0


@pytest.mark.parametrize("bad", [-1, "-4", "abc", "", None, 1.5, "1.5", True])
def test_dq_invalid_raises(bad):
    with pytest.raises(ValueError):
        scan.parse_dq_mask(bad)
    with pytest.raises(ValueError):
        scan.dq_drop([0], [0], bad)


def _make_dq_tile(d, name, dqs, base):
    rng = np.random.default_rng(7)
    meta = np.array([[base + i, -1.0, 1.0, 5.0, 4.0, 0, 0, a, b, 0, 0] for i, (a, b) in enumerate(dqs)], float)
    np.savez_compressed(d / f"{name}.npz", meta=meta, pairs=rng.normal(0, 1, (len(dqs), S, S)).astype(np.float32),
                        bg=rng.normal(0, 1, (20, S, S)).astype(np.float32))


# ra 1: clean, 2: bit 128 on member 1, 3: only 2 (blended), 4: only 512, 5: 128 on member 2, 6: NaN dq (unknown), 7: 4|2
_DQS = [(0, 0), (128, 0), (2, 0), (512, 0), (0, 128 | 2), (np.nan, np.nan), (4 | 2, 0)]


def test_train_drop_dq_mask_integration(tmp_path, fake_model, capsys, monkeypatch):
    _make_dq_tile(tmp_path, "a", _DQS, 1.0)
    out = tmp_path / "f.csv"
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(out)))
    printed = capsys.readouterr().out
    assert "7 pairs," in printed and "det_quality_flag" not in printed
    assert len(list(csv.DictReader(open(out)))) == 7

    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(out), drop_dq_mask="default", overwrite=True))
    printed = capsys.readouterr().out
    assert "dropping 3 pairs with a det_quality_flag member matching mask %d" % scan.DQ_DROP_DEFAULT in printed
    assert "4 pairs," in printed
    assert sorted(float(r["ra"]) for r in csv.DictReader(open(out))) == [1.0, 3.0, 4.0, 6.0]

    # a custom mask by value: only 512 dropped
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(out), drop_dq_mask=512, overwrite=True))
    assert sorted(float(r["ra"]) for r in csv.DictReader(open(out))) == [1.0, 2.0, 3.0, 5.0, 6.0, 7.0]

    # through the CLI parser with the word 'default'
    monkeypatch.setattr(sys, "argv", ["scan_dr1", "train", "--dir", str(tmp_path), "--out", str(out),
                                      "--drop-dq-mask", "default", "--overwrite"])
    scan.main()
    assert len(list(csv.DictReader(open(out)))) == 4


def test_train_drop_dq_mask_old_files_kept(tmp_path, fake_model, capsys):
    _make_tile(tmp_path, "old", 1.0, 3, 1.0, seed=1)  # 5-column file: dq unknown, nothing may be dropped
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv"), drop_dq_mask="default"))
    assert "dropping 0 pairs" in capsys.readouterr().out
    assert len(list(csv.DictReader(open(tmp_path / "f.csv")))) == 3


def test_train_warns_when_filters_have_no_flags(tmp_path, fake_model, capsys):
    _make_tile(tmp_path, "old", 1.0, 3, 1.0, seed=1)
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv"), drop_spurious=True))
    assert "WARNING" in capsys.readouterr().out
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv"), drop_dq_mask="default",
                                         overwrite=True))
    assert "no flag columns" in capsys.readouterr().out
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv"), overwrite=True))
    assert "WARNING" not in capsys.readouterr().out


def test_train_no_warning_with_flags(tmp_path, fake_model, capsys):
    _make_dq_tile(tmp_path, "a", _DQS, 1.0)
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv"), drop_dq_mask="default"))
    assert "WARNING" not in capsys.readouterr().out


def test_train_clear_error_when_no_pairs_remain(tmp_path, fake_model):
    with pytest.raises(ValueError, match=r"no pairs remain after filters.*0 of 0"):
        scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv")))
    _make_dq_tile(tmp_path, "a", [(128, 0), (0, 128)], 1.0)
    with pytest.raises(ValueError, match=r"no pairs remain after filters: 2 pairs loaded from 1 tile"):
        scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv"), drop_dq_mask="default"))


def test_nan_pixel_in_pair_and_bg_does_not_poison_scores(tmp_path, fake_model):
    bg = _make_tile(tmp_path, "a", 1.0, 4, 1.0, seed=5)
    z = dict(np.load(tmp_path / "a.npz"))
    z["pairs"][1, 3, 3] = np.nan
    z["bg"][0, 5, 5] = np.nan
    np.savez_compressed(tmp_path / "a.npz", **z)
    out = tmp_path / "f.csv"
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(out)))
    logits = [float(r["logit"]) for r in csv.DictReader(open(out))]
    assert len(logits) == 4 and np.isfinite(logits).all()
    assert all(np.isfinite(b).all() for b in fake_model["bg"])


def test_dedup_rows_merges_within_tolerance_and_keeps_best():
    d = 0.1 / 3600
    rows = [[10.0, -5.0, 1.0, 5, 4, 1.0], [10.0 + d, -5.0, 1.0, 5, 4, 3.0],
            [359.99999, 0.0, 1.0, 5, 4, 0.5], [0.00001, 0.0, 1.0, 5, 4, 0.7],
            [10.0 + 5 * d, -5.0, 1.0, 5, 4, 2.0]]  # 0.5 arcsec away: separate
    out = scan.dedup_rows(rows)
    assert sorted(r[5] for r in out) == [0.7, 2.0, 3.0]


def test_dedup_rows_keeps_pairs_sharing_a_source():
    # split figure eight: A-B (1.0") and A-C (1.3"), midpoints 0.15" apart, different separation
    d = 0.15 / 3600
    rows = [[10.0, 0.0, 1.0, 5, 4, 1.0], [10.0 + d, 0.0, 1.3, 5, 4, 2.0]]
    assert scan.dedup_rows(rows) == rows
    # same separation but different companion flux: also a different pair
    rows = [[10.0, 0.0, 1.0, 5, 4, 1.0], [10.0 + d, 0.0, 1.0, 5, 3, 2.0]]
    assert scan.dedup_rows(rows) == rows
    # A-B, A-C, B-C triple
    tri = [[10.0, 0.0, 1.0, 5, 4, 1.0], [10.0 + d, 0.0, 1.3, 5, 3, 0.5], [10.0 + 2 * d, 0.0, 0.6, 4, 3, 0.2]]
    assert scan.dedup_rows(tri) == tri


def test_dedup_rows_no_chaining():
    d = 0.15 / 3600  # neighbours match (0.15" < 0.2"), ends 0.3" apart do not
    rows = [[10.0 + k * d, 0.0, 1.0, 5, 4, float(k)] for k in range(8)]
    out = scan.dedup_rows(rows)
    assert 1 < len(out) < 8 and len({r[5] for r in out}) == len(out)
    assert out[-1][5] == 7.0  # the best row always survives
    for a in out:
        for b in out:
            if a is not b:
                assert abs(a[0] - b[0]) * 3600 > 0.2


def test_dedup_rows_nan_logit_never_wins_and_ties_keep_first():
    nan = float("nan")
    for rows in ([[10, 0, 1.0, 5, 4, nan], [10, 0, 1.0, 5, 4, 3.0]], [[10, 0, 1.0, 5, 4, 3.0], [10, 0, 1.0, 5, 4, nan]]):
        out = scan.dedup_rows(rows)
        assert [r[5] for r in out] == [3.0]
    out = scan.dedup_rows([[10, 0, 1.0, 5, 4, nan], [10, 0, 1.0, 5, 4, nan]])
    assert len(out) == 1
    a, b = [10, 0, 1.0, 5, 4, 2.0], [10, 0, 1.0, 5, 4, 2.0]
    out = scan.dedup_rows([a, b])
    assert len(out) == 1 and out[0] is a


def test_dedup_rows_order_preserved_and_flux_order_irrelevant():
    rows = [[30.0, 0.0, 1.0, 5, 4, 1.0], [10.0, 0.0, 1.0, 5, 4, 1.0], [10.0, 0.0, 1.0, 4, 5, 2.0]]
    out = scan.dedup_rows(rows)
    assert [r[0] for r in out] == [30.0, 10.0] and out[1][5] == 2.0
    assert scan.dedup_rows([]) == [] and scan.dedup_rows(rows[:1]) == rows[:1]


def test_cmd_train_summary_matches_limit_from_logs(tmp_path, fake_model, capsys):
    _make_tile(tmp_path, "a", 1.0, 4, 1.0, seed=3)
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "f.csv")))
    text = capsys.readouterr().out
    spec = importlib.util.spec_from_file_location("limit_from_logs", PATH.parent / "limit_from_logs.py")
    lim = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lim)
    import re
    m = re.search(r"(\d+) scored, (\d+) above", text)
    assert m and int(m.group(1)) == 4
    assert re.search(r"\d+ unique pairs", text)
