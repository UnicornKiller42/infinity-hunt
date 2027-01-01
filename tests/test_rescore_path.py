"""The guards around the DR1 rescore (issue #181). No network and no real training."""
import argparse
import csv
import importlib.util
import os
import pathlib

import numpy as np
import pytest
import requests

import infinity_hunt.model as model
import infinity_hunt.synth as synth
from infinity_hunt.catalogues import close_pairs

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "scan_dr1.py"
spec = importlib.util.spec_from_file_location("scan_dr1_rescore", PATH)
scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan)

S = scan.SIZE
PSF, TOTAL = scan.FLUX_COLS


def _tile(d, name, flux_col=None, ra=10.0):
    bg = np.random.default_rng(0).normal(0, 1, (6, S, S))
    meta = np.array([[ra + i, 0.0, 1.0, 10.0, 8.0] for i in range(4)])
    extra = {} if flux_col is None else {"flux_col": np.array(flux_col)}
    np.savez(d / f"{name}.npz", meta=meta, bg=bg, pairs=np.zeros((4, S, S)), **extra)


def _tiles_csv(d, ids):
    path = d / "tiles.csv"
    path.write_text("".join(f"{i},1.0,2.0,u\n" for i in ids))
    return str(path)


def _collect_args(tmp_path, ids, **kw):
    out = tmp_path / "npz"
    out.mkdir(exist_ok=True)
    return argparse.Namespace(tiles=_tiles_csv(tmp_path, ids), dir=str(out), max_tiles=100, shard=0, shards=1,
                              retries=1, **kw), out


@pytest.fixture
def stub(monkeypatch):
    calls = []
    monkeypatch.setattr(synth, "make_training_set",
                        lambda n, shape, backgrounds, seed, **kw: (np.zeros((4, *shape)), np.array([1, 0, 1, 0]), None))
    monkeypatch.setattr(model, "train", lambda X, y, epochs, **kw: calls.append(kw))
    monkeypatch.setattr(model, "score", lambda net, X, logit=False: np.full(len(X), 3.0))
    return calls


def _train(d, out, **kw):
    scan.cmd_train(argparse.Namespace(dir=str(d), out=str(out), **kw))


# 1. flux column

@pytest.mark.parametrize("old,new", [(TOTAL, PSF), (PSF, TOTAL), (None, TOTAL)])
def test_collect_stops_on_tiles_of_the_other_flux_column(tmp_path, monkeypatch, old, new):
    args, out = _collect_args(tmp_path, ["A", "B"], flux_col=new)
    _tile(out, "Z", old)  # not in the tile list, but train would still read it
    monkeypatch.setattr(scan, "collect_tile", lambda *a, **kw: pytest.fail("nothing may be collected"))
    with pytest.raises(SystemExit, match="Z.npz.*flux"):
        scan.cmd_collect(args)


def test_collect_takes_files_without_a_column_as_psf(tmp_path, monkeypatch):
    args, out = _collect_args(tmp_path, ["A"], flux_col=PSF)
    _tile(out, "A", None)
    monkeypatch.setattr(scan, "collect_tile", lambda *a, **kw: pytest.fail("A is there already"))
    scan.cmd_collect(args)


def test_train_stops_on_mixed_flux_columns(tmp_path, stub):
    _tile(tmp_path, "a", PSF)
    _tile(tmp_path, "b", TOTAL, ra=20.0)
    with pytest.raises(SystemExit, match="b.npz.*flux"):
        _train(tmp_path, tmp_path / "f.csv")
    assert stub == [] and not (tmp_path / "f.csv").exists()


def test_train_accepts_old_files_next_to_psf_files(tmp_path, stub):
    _tile(tmp_path, "a", None)
    _tile(tmp_path, "b", PSF, ra=20.0)
    _train(tmp_path, tmp_path / "f.csv")
    assert len((tmp_path / "f.csv").read_text().splitlines()) == 9


# 2. the same pair from two tiles

def _row_from_tile(other_dec):
    """Meta row of one pair near dec -50 as a tile whose median dec is ``other_dec`` measures it."""
    dra = 1.9 / 3600 / np.cos(np.radians(-50.0))
    ra = [60.0, 60.0 + dra, 60.1, 60.2, 60.3]
    dec = [-50.0, -50.0, other_dec, other_dec, other_dec]
    (_, _, sep, mra, mdec), = close_pairs(ra, dec, 0.3, 2.0)
    return [mra, mdec, sep, 5.0, 4.0, 0.0]


def test_dedup_merges_one_pair_measured_from_two_tile_medians():
    a, b = _row_from_tile(-49.4), _row_from_tile(-50.6)
    assert abs(a[2] - b[2]) > 0.02  # the case the fixed tolerance missed
    assert len(scan.dedup_rows([a, b])) == 1


def test_dedup_still_keeps_different_separations_apart_at_high_dec():
    rows = [[60.0, -50.0, 1.0, 5.0, 4.0, 0.0], [60.0, -50.0, 1.15, 5.0, 4.0, 0.0]]
    assert scan.dedup_rows(rows) == rows


# 3. the output file

def test_train_creates_the_folder_of_out(tmp_path, stub):
    _tile(tmp_path, "a")
    out = tmp_path / "new" / "deeper" / "f.csv"
    _train(tmp_path, out)
    assert out.exists() and os.listdir(out.parent) == ["f.csv"]


def test_train_refuses_an_existing_out_before_training(tmp_path, stub):
    _tile(tmp_path, "a")
    out = tmp_path / "f.csv"
    out.write_text("keep")
    with pytest.raises(SystemExit, match="--overwrite"):
        _train(tmp_path, out)
    assert out.read_text() == "keep" and stub == []
    _train(tmp_path, out, overwrite=True)
    assert out.read_text().startswith("ra,dec,")


@pytest.mark.parametrize("kind", ["folder", "parent_is_a_file", "read_only"])
def test_train_stops_early_when_out_cannot_be_written(tmp_path, stub, kind):
    _tile(tmp_path, "a")
    target = tmp_path / "t"
    if kind == "folder":
        target.mkdir()
        out, kw = target, {"overwrite": True}
    elif kind == "parent_is_a_file":
        target.write_text("x")
        out, kw = target / "f.csv", {}
    else:
        target.mkdir(mode=0o500)
        out, kw = target / "f.csv", {}
    with pytest.raises(SystemExit, match="cannot write"):
        _train(tmp_path, out, **kw)
    assert stub == []


def test_scores_of_finished_runs_survive_a_later_failure(tmp_path, stub, monkeypatch):
    _tile(tmp_path, "a")

    def train(X, y, epochs, **kw):
        stub.append(kw)
        if len(stub) == 4:  # second half, second seed
            raise RuntimeError("died")

    monkeypatch.setattr(model, "train", train)
    out = tmp_path / "f.csv"
    with pytest.raises(RuntimeError):
        _train(tmp_path, out, seeds=2)
    assert not out.exists()
    part = tmp_path / "f.csv.partial"
    rows = list(csv.DictReader(open(part)))
    assert [(r["half"], r["run"]) for r in rows] == [("0", "0")] * 2 + [("0", "1")] * 2 + [("1", "0")] * 2
    assert {r["logit"] for r in rows} == {"3.0"}
    with pytest.raises(SystemExit, match="partial"):  # a restart must not wipe them
        _train(tmp_path, out, seeds=2)
    assert list(csv.DictReader(open(part))) == rows


def test_partial_file_is_removed_after_a_full_run(tmp_path, stub):
    _tile(tmp_path, "a")
    _train(tmp_path, tmp_path / "f.csv", seeds=2)
    assert sorted(os.listdir(tmp_path)) == ["a.npz", "f.csv"]


# 4. requests errors and the exit code

def _http(code):
    r = requests.Response()
    r.status_code = code
    return requests.HTTPError(f"{code}", response=r)


@pytest.mark.parametrize("err", [_http(429), _http(500), _http(502), _http(503), _http(504),
                                 requests.ConnectionError("reset"), requests.ReadTimeout("slow"),
                                 requests.exceptions.ChunkedEncodingError("cut")])
def test_transient_requests_errors(err):
    assert scan.is_transient(err)


@pytest.mark.parametrize("err", [_http(403), _http(404), requests.HTTPError("no response"),
                                 requests.exceptions.InvalidURL("bad")])
def test_permanent_requests_errors(err):
    assert not scan.is_transient(err)


def test_a_503_from_the_header_read_is_retried(tmp_path, monkeypatch):
    import infinity_hunt.fastcut as fc

    class Unavailable:
        def get(self, url, **kw):
            r = requests.Response()
            r.status_code, r.url = 503, url
            return r

    with pytest.raises(requests.HTTPError) as e:
        fc.read_header("http://x", Unavailable())
    assert scan.is_transient(e.value)


def test_collect_exits_non_zero_after_trying_every_tile(tmp_path, monkeypatch, capsys):
    args, out = _collect_args(tmp_path, ["A", "B", "C"])
    seen = []

    def fake(obs_id, *a, **kw):
        seen.append(obs_id)
        if obs_id == "B":
            raise ValueError("boom")
        return 1, 2

    monkeypatch.setattr(scan, "collect_tile", fake)
    with pytest.raises(SystemExit) as e:
        scan.cmd_collect(args)
    assert e.value.code not in (0, None) and seen == ["A", "B", "C"]
    last = capsys.readouterr().out.splitlines()[-1]
    assert last == "1 of 3 tiles failed: B (run collect again for them)"


# 5. no half-written tile file

def test_a_killed_save_leaves_no_npz_behind(tmp_path, monkeypatch):
    import infinity_hunt.fastcut as fc

    monkeypatch.setattr(scan, "catalogue", lambda *a, **k: (np.array([]), np.array([]), np.array([])))
    monkeypatch.setattr(fc, "random_sky_positions", lambda *a, **kw: [])
    monkeypatch.setattr(fc, "fast_cutouts", lambda *a: [])

    class Killed(BaseException):
        pass

    def half_a_file(f, **kw):
        if hasattr(f, "write"):
            f.write(b"PK\x03\x04")
        else:
            pathlib.Path(f).write_bytes(b"PK\x03\x04")
        assert not (tmp_path / "T.npz").exists()  # a hard kill here must leave nothing that resume would skip
        raise Killed

    monkeypatch.setattr(np, "savez_compressed", half_a_file)
    with pytest.raises(Killed):
        scan.collect_tile("T", 10.0, -10.0, "u", str(tmp_path))
    assert os.listdir(tmp_path) == []


def test_saved_tile_has_the_plain_name(tmp_path, monkeypatch):
    import infinity_hunt.fastcut as fc

    monkeypatch.setattr(scan, "catalogue", lambda *a, **k: (np.array([]), np.array([]), np.array([])))
    monkeypatch.setattr(fc, "random_sky_positions", lambda *a, **kw: [])
    monkeypatch.setattr(fc, "fast_cutouts", lambda *a: [])
    scan.collect_tile("T", 10.0, -10.0, "u", str(tmp_path))
    assert os.listdir(tmp_path) == ["T.npz"] and str(np.load(tmp_path / "T.npz")["flux_col"]) == PSF
