"""Coverage for two more known gaps: collect_tile with the real 4-tuple catalogue (chains of pairs, NaN flux,
cutout and background rejection at the exact thresholds) and the link between tile_area and the cmd_train
zero-sigma skip. Synthetic inputs only."""
import importlib.util
import pathlib
import sys
import types

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules.setdefault(name, mod)
    spec.loader.exec_module(mod)
    return mod


scan = _load("scan_dr1_gap2", "scripts/scan_dr1.py")
tile_area = _load("tile_area_gap2", "scripts/tile_area.py")

S = scan.SIZE
ARCSEC = 1 / 3600 / np.cos(np.radians(10.0))  # RA offset of 1 arcsec on sky at dec -10


# ---- gap 6: collect_tile --------------------------------------------------------------------------------

def _good():
    return np.ones((S, S), np.float32)


def _with_bad(n_bad, value=np.nan):
    """A cutout with exactly n_bad bad pixels, in reading order."""
    c = _good()
    c.reshape(-1)[:n_bad] = value
    return c


@pytest.fixture
def cuts(monkeypatch):
    """Patch fast_cutouts: pair cutouts come from `pair_cuts` (by position), backgrounds from `bg_cuts`."""
    import infinity_hunt.fastcut as fc

    state = {"pair_cuts": None, "bg_cuts": [], "pair_calls": []}

    def fast_cutouts(url, pos, size):
        pos = list(pos)
        if pos and pos[0] == (1.0, 1.0):  # the stubbed random_sky_positions marks the background request
            return [(c, None) if c is not None else None for c in state["bg_cuts"][: len(pos)]]
        state["pair_calls"].append(pos)
        pc = state["pair_cuts"]
        return [(pc[i] if pc is not None else _good(), None) for i in range(len(pos))]

    monkeypatch.setattr(fc, "fast_cutouts", fast_cutouts)
    monkeypatch.setattr(fc, "random_sky_positions", lambda url, n, size, seed=0: [(1.0, 1.0)] * n)
    state["bg_cuts"] = [_good() for _ in range(18)]
    return state


def _collect(monkeypatch, tmp_path, ra, dec, flux, flags=None):
    ra, dec, flux = np.array(ra, float), np.array(dec, float), np.array(flux, float)
    if flags is None:
        flags = np.zeros((len(ra), 3))
    monkeypatch.setattr(scan, "catalogue", lambda *a, **k: (ra, dec, flux, flags))
    n, nb = scan.collect_tile("T", 10.0, -10.0, "u", str(tmp_path))
    return n, nb, np.load(tmp_path / "T.npz")


def test_three_in_a_row_keeps_the_two_neighbours_and_drops_the_ratio_nine_pair(monkeypatch, tmp_path, cuts):
    # fluxes 3, 9, 27 at 1 arcsec spacing: (0,1) and (1,2) have ratio 3 and are kept; (0,2) is 2 arcsec
    # apart (kept by separation) but has ratio 9, so the ratio cut has to remove it
    n, _, z = _collect(monkeypatch, tmp_path, [10.0, 10.0 + ARCSEC, 10.0 + 2 * ARCSEC], [-10.0] * 3, [3.0, 9.0, 27.0])
    assert n == 2 and z["meta"].shape == (2, scan.META_COLS)
    kept = sorted(tuple(sorted(r[3:5])) for r in z["meta"])
    assert kept == [(3.0, 9.0), (9.0, 27.0)]


def test_nan_flux_member_never_makes_a_pair(monkeypatch, tmp_path, cuts):
    # one member has no flux: close_pairs must drop it by the min_flux comparison, and the ratio filter
    # must never see a NaN. The finite pair next to it survives.
    ra = [10.0, 10.0 + ARCSEC, 10.0 + 2 * ARCSEC]
    n, _, z = _collect(monkeypatch, tmp_path, ra, [-10.0] * 3, [np.nan, 5.0, 4.0])
    assert n == 1
    assert sorted(z["meta"][0][3:5]) == [4.0, 5.0]
    assert np.isfinite(z["meta"][:, :5]).all()


def test_all_nan_fluxes_give_an_empty_tile(monkeypatch, tmp_path, cuts):
    n, nb, z = _collect(monkeypatch, tmp_path, [10.0, 10.0 + ARCSEC], [-10.0] * 2, [np.nan, np.nan])
    assert n == 0 and z["pairs"].shape == (0, S, S) and cuts["pair_calls"] == []  # no cutout request at all


def test_pair_cutout_at_the_nan_threshold(monkeypatch, tmp_path, cuts):
    # the rule is finite share > 0.95. With 64x64 pixels 204 NaN leaves 0.95020 (kept), 205 leaves 0.94995 (dropped).
    total = S * S
    assert 1 - 204 / total > 0.95 >= 1 - 205 / total
    ra, dec, flux = [10.0, 10.0 + ARCSEC], [-10.0] * 2, [5.0, 4.0]
    cuts["pair_cuts"] = [_with_bad(204)]
    n, _, _ = _collect(monkeypatch, tmp_path, ra, dec, flux)
    assert n == 1
    cuts["pair_cuts"] = [_with_bad(205)]
    n, _, _ = _collect(monkeypatch, tmp_path, ra, dec, flux)
    assert n == 0


def test_missing_cutout_is_skipped_not_fatal(monkeypatch, tmp_path, cuts):
    import infinity_hunt.fastcut as fc

    monkeypatch.setattr(fc, "fast_cutouts", lambda url, pos, size: [None] * len(list(pos)))
    n, nb, z = _collect(monkeypatch, tmp_path, [10.0, 10.0 + ARCSEC], [-10.0] * 2, [5.0, 4.0])
    assert (n, nb) == (0, 0) and z["bg"].shape == (0, S, S)


def test_background_rejection_at_five_percent_bad_pixels(monkeypatch, tmp_path, cuts):
    # bad means NaN or exactly 0, and the cutout is rejected from 0.05 up. 204 bad pixels is 0.0498 (kept),
    # 205 is 0.0500 (rejected). Zeros count the same as NaN.
    total = S * S
    assert 204 / total < 0.05 <= 205 / total
    cuts["bg_cuts"] = [_with_bad(204), _with_bad(205), _with_bad(204, 0.0), _with_bad(205, 0.0), _good()]
    n, nb, z = _collect(monkeypatch, tmp_path, [10.0, 11.0], [-10.0] * 2, [5.0, 5.0], )
    assert nb == 3 and len(z["bg"]) == 3


def test_background_count_is_capped_at_n_bg(monkeypatch, tmp_path, cuts):
    _, nb, z = _collect(monkeypatch, tmp_path, [10.0, 11.0], [-10.0] * 2, [5.0, 5.0])
    assert nb == 12 and len(z["bg"]) == 12  # 18 good cutouts offered, 12 kept


def test_flags_follow_the_members_when_one_has_nan_flags(monkeypatch, tmp_path, cuts):
    flags = np.array([[np.nan, np.nan, np.nan], [1.0, 2.0, 3.0]])
    _, _, z = _collect(monkeypatch, tmp_path, [10.0, 10.0 + ARCSEC], [-10.0] * 2, [5.0, 4.0], flags)
    m = z["meta"][0]
    f1, f2 = m[3], m[4]
    own = {5.0: [np.nan] * 3, 4.0: [1.0, 2.0, 3.0]}
    np.testing.assert_array_equal(np.array([m[5], m[7], m[9]]), np.array(own[f1]))
    np.testing.assert_array_equal(np.array([m[6], m[8], m[10]]), np.array(own[f2]))


# ---- gap 7: tile_area against the cmd_train zero-sigma skip ---------------------------------------------

@pytest.fixture
def recorder(monkeypatch):
    def make_training_set(n, shape, backgrounds, seed, **kw):
        return np.zeros((6, *shape), np.float32), np.array([1, 0] * 3), None

    m = types.ModuleType("infinity_hunt.model")
    m.train = lambda X, y, epochs=8: "net"
    m.score = lambda net, X, logit=False: np.asarray(X).reshape(len(X), -1).mean(1)
    s = types.ModuleType("infinity_hunt.synth")
    s.make_training_set = make_training_set
    m.__file__ = s.__file__ = __file__  # run_key reads both files
    monkeypatch.setitem(sys.modules, "infinity_hunt.model", m)
    monkeypatch.setitem(sys.modules, "infinity_hunt.synth", s)


def _write_tile(d, name, bg, meta_base, n_pairs=4, seed=0):
    rng = np.random.default_rng(seed)
    pairs = rng.normal(0, 1.0, (n_pairs, S, S)).astype(np.float32)
    meta = np.array([[meta_base + i, -1.0, 1.0, 5.0, 4.0] for i in range(n_pairs)])
    np.savez_compressed(d / f"{name}.npz", meta=meta, pairs=pairs, bg=bg)


def _three_tiles(d):
    """A: 20 backgrounds. B: 4 backgrounds (too few). C: 20 constant backgrounds, so sigma is 0."""
    rng = np.random.default_rng(1)
    _write_tile(d, "A", rng.normal(0, 1.0, (20, S, S)).astype(np.float32), 100.0)
    _write_tile(d, "B", rng.normal(0, 1.0, (4, S, S)).astype(np.float32), 200.0, seed=2)
    _write_tile(d, "C", np.full((20, S, S), 3.0, np.float32), 300.0, seed=3)
    with open(d / "tiles.csv", "w") as f:
        f.write("id,ra,dec,url\nA,10,-30,u\nB,20,-30,u\nC,30,-30,u\n")


def test_tile_area_skips_the_zero_sigma_tile_like_cmd_train(tmp_path, recorder):
    _three_tiles(tmp_path)
    ids, ra, dec = tile_area.read_tiles(tmp_path / "tiles.csv")
    assert list(tile_area.background_counts(ids, str(tmp_path)) >= 5) == [True, False, True]  # count alone keeps C
    in_area = tile_area.scored_tiles(ids, str(tmp_path))
    assert list(in_area) == [True, False, False]  # A only: B has too few backgrounds, C has sigma 0

    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "o.csv")))
    rows = [l.split(",") for l in (tmp_path / "o.csv").read_text().splitlines()[1:]]
    scored_tiles = {int(float(r[0]) // 100) for r in rows}
    assert scored_tiles == {1}  # cmd_train scores only A: B has too few backgrounds, C has sigma 0
    assert len(rows) == 4

    # the area now covers exactly the one tile that was scored
    one = tile_area.tile_union_area(ra[[0]], dec[[0]])
    assert tile_area.tile_union_area(ra[in_area], dec[in_area]) == pytest.approx(one)


def test_tile_area_and_cmd_train_agree_without_a_zero_sigma_tile(tmp_path, recorder):
    _three_tiles(tmp_path)
    rng = np.random.default_rng(5)
    _write_tile(tmp_path, "C", rng.normal(0, 1.0, (20, S, S)).astype(np.float32), 300.0, seed=3)
    ids, ra, dec = tile_area.read_tiles(tmp_path / "tiles.csv")
    in_area = tile_area.scored_tiles(ids, str(tmp_path))
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "o.csv")))
    rows = [l.split(",") for l in (tmp_path / "o.csv").read_text().splitlines()[1:]]
    scored_tiles = sorted({int(float(r[0]) // 100) for r in rows})
    assert scored_tiles == [i + 1 for i, k in enumerate(in_area) if k] == [1, 3]


def test_tile_with_all_nan_backgrounds_is_also_skipped_by_cmd_train(tmp_path, recorder):
    rng = np.random.default_rng(1)
    _write_tile(tmp_path, "A", rng.normal(0, 1.0, (20, S, S)).astype(np.float32), 100.0)
    _write_tile(tmp_path, "N", np.full((20, S, S), np.nan, np.float32), 400.0, seed=4)
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "o.csv")))
    rows = [l.split(",") for l in (tmp_path / "o.csv").read_text().splitlines()[1:]]
    assert {int(float(r[0]) // 100) for r in rows} == {1}
    assert tile_area.background_counts(["A", "N"], str(tmp_path)).tolist() == [20, 20]  # the raw count still sees both
    assert tile_area.scored_tiles(["A", "N"], str(tmp_path)).tolist() == [True, False]  # the area drops N


def test_flux_ratio_just_above_three_is_dropped(monkeypatch, tmp_path, cuts):
    n, _, _ = _collect(monkeypatch, tmp_path, [10.0, 10.0 + ARCSEC], [-10.0] * 2, [9.001, 3.0])
    assert n == 0
