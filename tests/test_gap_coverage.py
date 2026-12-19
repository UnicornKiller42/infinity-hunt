"""Coverage for four known gaps: cmd_train held-out split, close_pairs edges and flat-sky error,
dedup_rows (RA wrap, three-way overlap, ties) and recall_curve with key='separation'. Synthetic inputs only."""
import importlib.util
import pathlib
import sys
import types

import numpy as np
import pytest

from infinity_hunt import catalogues, completeness

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "scan_dr1.py"
spec = importlib.util.spec_from_file_location("scan_dr1_gap", PATH)
scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan)

S = scan.SIZE


# ---- gap 3: cmd_train held-out split ------------------------------------------------------------------

@pytest.fixture
def recorder(monkeypatch):
    """Fake model/synth that record what is trained on and what is scored, per half."""
    rec = {"train_X": [], "score_X": [], "bg": []}

    def make_training_set(n, shape, backgrounds, seed, **kw):
        rec["bg"].append(np.asarray(backgrounds))
        return np.zeros((6, *shape), np.float32), np.array([1, 0] * 3), None

    def train(X, y, epochs=8):
        rec["train_X"].append(np.asarray(X))
        return "net"

    def score(net, X, logit=False):
        X = np.asarray(X)
        rec["score_X"].append(X)
        return X.reshape(len(X), -1).mean(1) if len(X) else np.zeros(0)

    m = types.ModuleType("infinity_hunt.model")
    m.train, m.score = train, score
    s = types.ModuleType("infinity_hunt.synth")
    s.make_training_set = make_training_set
    monkeypatch.setitem(sys.modules, "infinity_hunt.model", m)
    monkeypatch.setitem(sys.modules, "infinity_hunt.synth", s)
    return rec


def _tile_with_constant_pairs(d, n_pairs, n_bg=20, seed=0):
    """Pair i is the constant image i+1 (plus nothing), so its rows are identifiable after normalisation."""
    rng = np.random.default_rng(seed)
    bg = rng.normal(0, 1.0, (n_bg, S, S)).astype(np.float32)
    pairs = np.stack([np.full((S, S), i + 1.0, np.float32) for i in range(n_pairs)])
    meta = np.array([[100.0 + i, -1.0, 1.0, 5.0, 4.0] for i in range(n_pairs)])
    np.savez_compressed(d / "t.npz", meta=meta, pairs=pairs, bg=bg)
    sigma = 1.4826 * np.nanmedian(np.abs(bg - np.nanmedian(bg)))
    return sigma


def _ids(arr, sigma):
    """Recover pair indices (0-based) from constant-valued images normalised by sigma."""
    return sorted(int(round(float(a.mean()) * sigma)) - 1 for a in arr)


def test_train_scores_each_pair_by_the_net_that_did_not_train_on_it(tmp_path, recorder):
    sigma = _tile_with_constant_pairs(tmp_path, 5)
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "o.csv")))
    # call order per half: scored on the held-out synthetic set (6 rows), then on the real pairs
    scored = [x for x in recorder["score_X"] if x.shape[0] != 6]
    train_neg = [x[6:] for x in recorder["train_X"]]  # rows after the 6 synthetic ones are 3 copies of neg
    neg0, neg1 = train_neg[0][: len(train_neg[0]) // 3], train_neg[1][: len(train_neg[1]) // 3]
    assert _ids(neg0, sigma) == [0, 2, 4] and _ids(neg1, sigma) == [1, 3]   # pairs[half::2]
    assert _ids(scored[0], sigma) == [1, 3] and _ids(scored[1], sigma) == [0, 2, 4]  # the other half
    assert set(_ids(neg0, sigma)).isdisjoint(_ids(scored[0], sigma))
    assert set(_ids(neg1, sigma)).isdisjoint(_ids(scored[1], sigma))
    assert sorted(_ids(scored[0], sigma) + _ids(scored[1], sigma)) == [0, 1, 2, 3, 4]  # union is every pair
    rows = [l.split(",") for l in (tmp_path / "o.csv").read_text().splitlines()[1:]]
    assert sorted(float(r[0]) for r in rows) == [100.0, 101.0, 102.0, 103.0, 104.0]


def test_train_single_pair_second_half_is_empty_but_still_scored_once(tmp_path, recorder):
    # Current behaviour: with one pair, half 0 trains on it and scores an empty set; half 1 scores it.
    # Nothing raises (the fake score copes with empty input); every pair is scored exactly once.
    sigma = _tile_with_constant_pairs(tmp_path, 1)
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "o.csv")))
    scored = [x for x in recorder["score_X"] if x.shape[0] != 6]
    assert [len(x) for x in scored] == [0, 1]
    assert _ids(scored[1], sigma) == [0]
    assert len((tmp_path / "o.csv").read_text().splitlines()) == 2  # header + the one pair


def test_train_small_background_count_leaves_a_small_held_out_set(tmp_path, recorder):
    # 5 backgrounds: int(0.8*5) = 4 train, 1 held out (not empty). Held-out and training backgrounds are disjoint.
    _tile_with_constant_pairs(tmp_path, 2, n_bg=5)
    scan.cmd_train(types.SimpleNamespace(dir=str(tmp_path), out=str(tmp_path / "o.csv")))
    train_bg, held_bg = recorder["bg"][0], recorder["bg"][1]
    assert len(train_bg) == 4 and len(held_bg) == 1
    assert not any(np.array_equal(held_bg[0], b) for b in train_bg)


# ---- gap 4: close_pairs --------------------------------------------------------------------------------

def _true_sep(ra1, dec1, ra2, dec2):
    r1, d1, r2, d2 = map(np.radians, (ra1, dec1, ra2, dec2))
    c = np.sin(d1) * np.sin(d2) + np.cos(d1) * np.cos(d2) * np.cos(r1 - r2)
    return np.degrees(np.arccos(np.clip(c, -1, 1))) * 3600


def test_close_pairs_bounds_are_inclusive_on_both_sides():
    # A pure dec offset is exact in the flat frame: a pair at exactly 0.3 and exactly 2.0 arcsec is kept
    # (min is >=, KD-tree max is <=); just outside either bound is dropped.
    def sel(sep):
        return len(catalogues.close_pairs([10.0, 10.0], [0.0, sep / 3600], 0.3, 2.0))

    assert sel(0.3) == 1 and sel(2.0) == 1
    assert sel(0.2999) == 0 and sel(2.0001) == 0


def test_close_pairs_flat_sky_error_at_wide_patch_is_under_two_percent():
    # Known imperfection: cos(dec) is taken at the patch median, so a pair 0.4 deg away from the median
    # has its RA separation scaled by the wrong cos(dec). Pin the size of the error (<~1.5%) rather than fix it.
    dec0 = -49.0
    # three source pairs: the median pair at dec0 and two far pairs 0.4 deg north and south, all with a pure RA offset
    decs = [dec0, dec0, dec0 + 0.4, dec0 + 0.4, dec0 - 0.4, dec0 - 0.4]
    off = 1.9  # arcsec on sky intended
    ras = []
    for d in (dec0, dec0 + 0.4, dec0 - 0.4):
        ras += [150.0, 150.0 + off / 3600 / np.cos(np.radians(d))]
    out = catalogues.close_pairs(ras, decs, 0.3, 2.0)
    by_pair = {(p[0], p[1]): p[2] for p in out}
    assert by_pair[(0, 1)] == pytest.approx(off, rel=1e-4)  # at the median it is exact
    for (i, j), flat in by_pair.items():
        true = _true_sep(ras[i], decs[i], ras[j], decs[j])
        assert abs(flat - true) / true < 0.015
    far_errors = [abs(by_pair[k] - off) / off for k in ((2, 3), (4, 5))]
    assert all(e > 0.003 for e in far_errors)  # the bias is real, not zero


def test_close_pairs_cut_moves_by_about_one_percent_at_the_far_edge():
    # A pair of true separation 2.01 arcsec at 0.4 deg south of the median is selected (flat 1.99-ish), and a
    # true 1.99 arcsec pair at 0.4 deg north is rejected or kept depending on the sign of the bias; check the
    # sep column differs from the true value by well under 1.5%, and that pairs 3% away from the cut agree.
    dec0 = -49.0
    base_ra, base_dec = [150.0, 150.0 + 1.0 / 3600 / np.cos(np.radians(dec0))], [dec0, dec0]
    ras, decs = list(base_ra), list(base_dec)
    for d, true_sep in ((dec0 + 0.4, 2.06), (dec0 + 0.4, 1.94), (dec0 - 0.4, 2.06), (dec0 - 0.4, 1.94)):
        ras += [200.0 + len(ras), 200.0 + len(ras) + true_sep / 3600 / np.cos(np.radians(d))]
        decs += [d, d]
    sel = {(p[0], p[1]) for p in catalogues.close_pairs(ras, decs, 0.3, 2.0)}
    # clearly beyond the cut by 3%: rejected whatever the 1% bias; clearly inside by 3%: accepted
    assert (2, 3) not in sel and (6, 7) not in sel
    assert (4, 5) in sel and (8, 9) in sel


def test_close_pairs_ra_wrap():
    ra = [359.99999, 0.00001, 180.0, 180.0 + 1 / 3600]
    dec = [0.0, 0.0, 0.0, 0.0]
    pairs = catalogues.close_pairs(ra, dec, 0.01, 2.0)
    assert {(p[0], p[1]) for p in pairs} == {(0, 1), (2, 3)}
    wrapped = [p for p in pairs if (p[0], p[1]) == (0, 1)][0]
    assert wrapped[2] == pytest.approx(0.072, abs=1e-3)
    assert 0.0 <= wrapped[3] < 360.0 and (wrapped[3] < 1e-3 or wrapped[3] > 359.999)


# ---- gap 5: dedup_rows ---------------------------------------------------------------------------------

def _row(ra, dec, logit, sep=1.0, f1=5.0, f2=4.0):
    return [ra, dec, sep, f1, f2, logit]


def test_dedup_merges_across_ra_wrap():
    rows = [_row(359.99999, 0.0, 1.0), _row(0.00001, 0.0, 3.0)]  # 0.072 arcsec apart across RA = 0
    out = scan.dedup_rows(rows)
    assert len(out) == 1 and out[0][5] == 3.0


def test_dedup_three_way_overlap_keeps_the_best_and_preserves_order():
    rows = [_row(50.0, 5.0, 9.0, sep=1.5)] + [
        [10.0, -10.0, 1.0, 5.0, 4.0, 1.0], [10.0, -10.0, 1.0, 5.0, 4.0, 5.0], [10.0, -10.0, 1.0, 5.0, 4.0, 3.0]]
    out = scan.dedup_rows(rows)
    assert len(out) == 2
    assert out[0] == rows[0] and out[1][5] == 5.0       # unrelated row kept first, original order preserved
    assert out[1][:5] == [10.0, -10.0, 1.0, 5.0, 4.0]


def test_dedup_merges_near_the_pole():
    # At dec 89.9999 two tiles' midpoints differ by a large RA but are within 0.2 arcsec on the sphere.
    rows = [_row(0.0, 89.99999, 1.0), _row(180.0, 89.99999, 2.0)]  # 0.036 arcsec apart across the pole
    assert len(scan.dedup_rows(rows)) == 1
    far = [_row(0.0, 89.9, 1.0), _row(180.0, 89.9, 2.0)]  # 0.2 deg apart: distinct
    assert len(scan.dedup_rows(far)) == 2


def test_dedup_tie_keeps_the_first_row_and_does_not_chain():
    a, b, c = _row(20.0, 0.0, 2.0), _row(20.0, 0.0, 2.0), _row(20.0 + 0.15 / 3600, 0.0, 1.0)
    out = scan.dedup_rows([a, b, c])
    assert len(out) == 1 and out[0] is a                  # equal logits: first wins, the lower-logit repeat goes
    # no chaining: a-b within 0.2 arcsec, b-c within 0.2 arcsec, a-c 0.3 arcsec apart; b is dropped by a, c kept
    d = [_row(20.0, 0.0, 3.0), _row(20.0 + 0.15 / 3600, 0.0, 2.0), _row(20.0 + 0.30 / 3600, 0.0, 1.0)]
    assert [r[5] for r in scan.dedup_rows(d)] == [3.0, 1.0]


# ---- gap 8: recall_curve with key='separation' ---------------------------------------------------------

def _spread(X):
    """Rms spread of the positive light around its centroid: grows with the separation of the two cores."""
    out = []
    for img in X:
        w = np.clip(img, 0, None)
        yy, xx = np.indices(img.shape)
        cx, cy = (w * xx).sum() / w.sum(), (w * yy).sum() / w.sum()
        out.append(np.sqrt((w * ((xx - cx) ** 2 + (yy - cy) ** 2)).sum() / w.sum()))
    return np.array(out)


def test_recall_curve_separation_key_really_moves_the_cores():
    bg = np.zeros((3, 64, 64))
    near, far = (_spread(np.stack([completeness.synth.inject(bg[0], _params(s))[0]]))[0] for s in (3.0, 30.0))
    assert far > near * 2
    thr = 0.5 * (near + far)  # spread above thr means the cores are wide apart
    res = completeness.recall_curve(lambda X: _spread(X) >= thr, bg, [3, 5, 25, 30], key="separation", n_per_bin=30)
    assert [r["n"] for r in res] == [30, 30, 30]
    assert res[0]["recall"] <= 0.2 and res[2]["recall"] >= 0.9


def _params(sep):
    p = completeness.synth.random_params(np.random.default_rng(0), (64, 64), (20, 200), (0.6, 0.6))
    p.separation = sep
    p.ring_radius = 6.0
    p.angle = 0.3
    return p


def test_recall_curve_with_mistyped_key_is_flat_current_behaviour():
    # Known imperfection: a typo in key silently sets a new attribute on the params dataclass (nothing raises),
    # so the injected systems do not depend on the bin and recall is the same flat curve for every bin.
    bg = np.zeros((3, 64, 64))
    thr = 0.5 * (_spread(np.stack([completeness.synth.inject(bg[0], _params(3.0))[0]]))[0]
                 + _spread(np.stack([completeness.synth.inject(bg[0], _params(30.0))[0]]))[0])
    fn = lambda X: _spread(X) >= thr
    bad = completeness.recall_curve(fn, bg, [3, 5, 25, 30], key="sepration", n_per_bin=40)
    good = completeness.recall_curve(fn, bg, [3, 5, 25, 30], key="separation", n_per_bin=40)
    assert good[0]["recall"] < 0.3 < 0.7 < good[2]["recall"]
    assert max(r["recall"] for r in bad) - min(r["recall"] for r in bad) < 0.45  # no separation dependence
