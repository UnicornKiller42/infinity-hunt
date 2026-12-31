"""Offline tests for the runs that wait for a yes: Gaia fetch, scoring resume, blind check, spurious check."""
import argparse
import csv
import importlib.util
import io
import os
import sys

import numpy as np
import pytest

import infinity_hunt.model as model
import infinity_hunt.synth as synth

_SCRIPTS = os.path.join(os.path.dirname(__file__), "..", "scripts")
sys.path.insert(0, _SCRIPTS)


def _load(name):
    spec = importlib.util.spec_from_file_location(f"{name}_runs", os.path.join(_SCRIPTS, f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gf, scan, bc, sc = (_load(n) for n in ("gaia_fetch", "scan_dr1", "blind_check", "spurious_check"))
S = scan.SIZE


def _text(fields, rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fields)
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def _box_answers(ra0, dec0, calls):
    k = np.cos(np.radians(dec0))

    def mer(q):
        calls.append("mer")
        pts = [(x, y) for x in (-0.3, 0.3) for y in (-0.3, 0.3)] + [(0, 0), (1.2 / 3600, 0)]
        return _text(["object_id", "ra", "dec", "spurious_flag", "det_quality_flag"],
                     [{"object_id": f"{ra0}_{i}", "ra": ra0 + x / k, "dec": dec0 + y, "spurious_flag": 0,
                       "det_quality_flag": 0} for i, (x, y) in enumerate(pts)])

    def gaia(q):
        calls.append("gaia")
        rows = []
        for name, off in (("in", 0.0), ("out", 0.3)):  # the second pair is in the cone but outside the box
            row = dict.fromkeys(gf.gp.GAIA_COLS, 0)
            row.update(id1=f"{name}{ra0}a", id2=f"{name}{ra0}b", ra1=ra0, dec1=dec0 + off, g1=18, g2=18,
                       ra2=ra0 + 1.2 / 3600 / k, dec2=dec0 + off, aps1=31, aps2=31)
            rows.append(row)
        return _text(list(gf.gp.GAIA_COLS), rows)

    return gaia, mer


def test_grid_is_fixed_and_grows():
    small, large = gf.boxes(8, 5), gf.boxes(16, 10)
    assert len(small) == 40 and set(small) <= set(large)
    assert small[0][1:] == (gf.RA_START, gf.DEC_START)


def test_gaia_run_resumes_after_a_failed_box(tmp_path, capsys):
    box = ("b", 50.0, -50.0)
    calls = []
    gaia, mer = _box_answers(50.0, -50.0, calls)

    def broken(q):
        raise OSError("down")

    with pytest.raises(SystemExit, match="1 of 1"):
        gf.run(str(tmp_path), [box], broken, mer)
    report = gf.run(str(tmp_path), [box], gaia, mer)
    assert calls == ["mer", "gaia"]  # the MER answer was kept from the first try
    assert "1 boxes" in report and "1 Gaia pairs in range" in report
    assert (tmp_path / "report_1.txt").read_text() == report
    assert [r["cls"] for r in csv.DictReader(open(tmp_path / "classes_1.csv"))] == ["recovered"]
    assert gf.run(str(tmp_path), [box], broken, broken) == report


def test_mer_answer_that_misses_part_of_the_box_is_not_saved(tmp_path):
    _, mer = _box_answers(50.0, -50.0, [])
    half = "\n".join(mer("").splitlines()[:3])  # only the western corners
    with pytest.raises(SystemExit):
        gf.run(str(tmp_path), [("b", 50.0, -50.0)], None, lambda q: half)
    assert os.listdir(tmp_path / "boxes") == []


def test_gaia_answer_becomes_csv_with_empty_cells_for_missing_values(monkeypatch):
    from astropy.table import MaskedColumn, Table

    table = Table({"id1": [4295806720123456789], "pmra1": MaskedColumn([1.0], mask=[True])})

    class Gaia:
        @staticmethod
        def launch_job_async(q):
            return argparse.Namespace(get_results=lambda: table)

    monkeypatch.setitem(sys.modules, "astroquery.gaia", argparse.Namespace(Gaia=Gaia))
    rows = gf.rows_of(gf.fetch_gaia("q"))[1]
    assert rows == [{"id1": "4295806720123456789", "pmra1": ""}]


def test_truncated_irsa_answer_is_refused(monkeypatch):
    import infinity_hunt.catalogues as cat

    monkeypatch.setattr(cat, "_fetch", lambda q: "n\n3\n" if "COUNT" in q else "ra,dec\n1,2\n")
    with pytest.raises(ValueError, match="1 rows of 3"):
        gf.fetch_mer("SELECT ra,dec FROM t WHERE x")


def test_plan_sends_nothing(capsys):
    assert gf.main(["--plan", "--max-boxes", "1"]) == 0
    assert "1 boxes, 0.25 deg2" in capsys.readouterr().out


@pytest.fixture
def stub(monkeypatch):
    state = {"trained": 0, "die_at": None}

    def train(X, y, epochs, **kw):
        state["trained"] += 1
        if state["trained"] == state["die_at"]:
            raise RuntimeError("died")
        return kw.get("seed", 0)

    monkeypatch.setattr(synth, "make_training_set",
                        lambda n, shape, backgrounds, seed, **kw: (np.zeros((4, *shape), np.float32),
                                                                   np.array([1, 0, 1, 0]), None))
    monkeypatch.setattr(model, "train", train)
    monkeypatch.setattr(model, "score",
                        lambda net, X, logit=False: np.array([float(x[0, 0]) + net / 3000 for x in X]))
    return state


def _tile(d, base=(0.0, 1.5, 2.1999, 5.0, 1.0)):
    bg = np.where(np.indices((6, S, S)).sum(0) % 2, 1.0, -1.0) / 1.4826
    meta = [[10.0 + i, 0.0, 1.0, 10.0, 8.0, 0, 0, 0, 0, 0, 0] for i in range(len(base))]
    np.savez(d / "a.npz", meta=np.array(meta, float), bg=bg,
             pairs=np.stack([np.full((S, S), v, np.float32) for v in base]))


def _train(d, name, **kw):
    scan.cmd_train(argparse.Namespace(dir=str(d), out=str(d / name), **kw))


def test_resumed_scoring_equals_an_uninterrupted_one(tmp_path, stub):
    _tile(tmp_path)
    _train(tmp_path, "full.csv", seeds=3, resume=True)
    stub.update(trained=0, die_at=5)
    with pytest.raises(RuntimeError):
        _train(tmp_path, "cut.csv", seeds=3, resume=True)
    with open(tmp_path / "cut.csv.partial", "a") as f:
        f.write("1,1,10.0,0.0,1.0")  # a line cut off by a kill
    stub.update(trained=0, die_at=None)
    _train(tmp_path, "cut.csv", seeds=3, resume=True)
    assert stub["trained"] == 2  # four of the six nets were done
    assert (tmp_path / "cut.csv").read_bytes() == (tmp_path / "full.csv").read_bytes()
    assert sorted(os.listdir(tmp_path)) == ["a.npz", "cut.csv", "full.csv"]


def test_resume_refuses_other_input(tmp_path, stub):
    _tile(tmp_path)
    stub["die_at"] = 2
    with pytest.raises(RuntimeError):
        _train(tmp_path, "f.csv", resume=True)
    before = (tmp_path / "f.csv.partial").read_bytes()
    with pytest.raises(SystemExit, match="cannot resume"):
        _train(tmp_path, "f.csv", resume=True, flux_min=50)
    assert (tmp_path / "f.csv.partial").read_bytes() == before


@pytest.mark.parametrize("mod", [synth, model])
def test_resume_refuses_changed_planting_or_model_code(tmp_path, stub, monkeypatch, mod):
    _tile(tmp_path)
    stub["die_at"] = 2
    with pytest.raises(RuntimeError):
        _train(tmp_path, "f.csv", resume=True)
    edited = tmp_path / "edited.py"
    edited.write_text("# another version\n")
    monkeypatch.setattr(mod, "__file__", str(edited))
    stub["die_at"] = None
    with pytest.raises(SystemExit, match="cannot resume"):
        _train(tmp_path, "f.csv", resume=True)


def test_dry_run_writes_nothing(tmp_path, stub, capsys):
    _tile(tmp_path)
    _train(tmp_path, "f.csv", dry_run=True)
    assert stub["trained"] == 0 and os.listdir(tmp_path) == ["a.npz"]
    assert "5 pairs" in capsys.readouterr().out


def test_blind_check(tmp_path, capsys):
    pytest.importorskip("matplotlib")  # the sheets need it, and it is an optional extra
    rng = np.random.default_rng(0)
    meta = np.array([[10 + 0.01 * i, -50, 0.4 + 0.1 * (i % 8), 5, 4, 0, 0, 512 if i < 8 else 2,
                      4 if i == 0 else 2, 1, 1] for i in range(40)], float)
    np.savez(tmp_path / "a.npz", meta=meta, pairs=rng.normal(size=(40, 8, 8)))
    kept, where = bc.load(str(tmp_path))
    assert len(kept) == 39 and len(where) == 39  # one pair falls to mask 1421
    assert bc.cutouts(where, [0, 3])[3].shape == (8, 8)
    chosen = bc.draw(kept, n=5)
    sets = {s: sorted(kept[i, 2] for i, name in chosen if name == s) for s in ("flagged", "control")}
    assert len(chosen) == 10 and sets["control"] == pytest.approx(sets["flagged"])
    out = tmp_path / "out"
    bc.main(["make", "--dir", str(tmp_path), "--out", str(out), "--n", "5"])
    assert (out / "sheet_1.png").stat().st_size > 0
    with pytest.raises(SystemExit, match="exists"):
        bc.main(["make", "--dir", str(tmp_path), "--out", str(out), "--n", "5"])
    with pytest.raises(SystemExit, match="lack a label"):
        bc.main(["score", "--out", str(out)])
    key = list(csv.DictReader(open(out / "key.csv")))
    with open(out / "labels.csv", "w", newline="") as f:
        csv.writer(f).writerows([["number", "label"]]
                                + [[r["number"], "split" if r["set"] == "flagged" else "two"] for r in key])
    bc.main(["score", "--out", str(out)])
    assert "difference +1.00" in capsys.readouterr().out


def test_spurious_check_counts_the_added_pairs_and_resumes(tmp_path):
    def src(x, prob, flag):
        return {"ra": 50 + x / 3600, "dec": 0.0, "flux_detection_total": 5, "spurious_prob": prob,
                "spurious_flag": flag, "object_id": x}

    text = _text(list(sc.COLS), [src(0, 0.1, 0), src(1, 0.1, 0), src(100, 0.1, 0), src(101, 0.6, 1)])
    tiles = tmp_path / "tiles.csv"
    tiles.write_text("A,50,0,url\nB,50,0,url\n")
    answers = iter([text, OSError("down")])

    def get(q):
        value = next(answers)
        if isinstance(value, Exception):
            raise value
        return value

    with pytest.raises(SystemExit, match="1 of 2"):
        sc.run(str(tiles), str(tmp_path / "d"), get)
    result = sc.run(str(tiles), str(tmp_path / "d"), lambda q: text)
    assert "spurious_flag=0: 1\n" in result and "spurious_prob<0.7: 2\n" in result and "added: 1 " in result


def test_spurious_check_keeps_flag_zero_sources_without_a_probability():
    rows = [{"ra": 50 + x / 3600, "dec": 0.0, "flux_detection_total": 5, "spurious_prob": "", "spurious_flag": 0,
             "object_id": x} for x in (0, 1)]
    text = _text(list(sc.COLS), rows)
    assert len(sc.pairs_of(text, True)) == len(sc.pairs_of(text, False)) == 1


def test_blind_check_interval_has_a_width_without_any_split():
    lo, hi = bc.difference_interval(0, 40, 0, 40)
    assert lo == pytest.approx(-0.088, abs=0.001) and hi == pytest.approx(0.088, abs=0.001)
    lo, hi = bc.difference_interval(56, 70, 48, 80)  # the worked example of Newcombe (1998), method 10
    assert (lo, hi) == pytest.approx((0.0524, 0.3339), abs=0.0002)
