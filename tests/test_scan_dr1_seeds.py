"""Offline tests for ``train --seeds K``. The training is stubbed, so they run in seconds."""
import argparse
import csv
import importlib.util
import os
import sys

import numpy as np
import pytest

import infinity_hunt.model as model
import infinity_hunt.synth as synth

_ROOT = os.path.join(os.path.dirname(__file__), "..")
_spec = importlib.util.spec_from_file_location("scan_dr1_seeds", os.path.join(_ROOT, "scripts", "scan_dr1.py"))
scan_dr1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scan_dr1)

S = scan_dr1.SIZE
# added to a pair's base logit in run 0, 1, 2
OFFSETS = (0.0, 1.0, -0.5)


@pytest.fixture
def stub(monkeypatch):
    calls = {"sets": [], "train": []}

    def make_training_set(n, shape, backgrounds, seed, **kw):
        calls["sets"].append((n, seed))
        return np.zeros((4, *shape), np.float32), np.array([1, 0, 1, 0]), None

    def train(X, y, epochs, **kw):
        calls["train"].append(kw)
        return kw.get("seed", 0)

    def score(net, X, logit=False):
        # the test set is all zeros; a pair is filled with one value which is its base logit
        return np.array([float(x[0, 0]) + OFFSETS[net] for x in X])

    monkeypatch.setattr(synth, "make_training_set", make_training_set)
    monkeypatch.setattr(model, "train", train)
    monkeypatch.setattr(model, "score", score)
    return calls


def _tile(d, spurs=False):
    # the backgrounds have a MAD of 1/1.4826, so the normalised pair values are the base logits
    bg = np.where(np.indices((6, S, S)).sum(0) % 2, 1.0, -1.0) / 1.4826
    base = [0.0, 1.5, 3.0, 5.0]
    meta = [[10.0 + i, 0.0, 1.0, 10.0, 8.0] + ([0, 1, 0, 0, 0, 0] if spurs else []) for i in range(4)]
    np.savez(d / "a.npz", meta=np.array(meta, float), bg=bg,
             pairs=np.stack([np.full((S, S), v) for v in base]))


def _run(d, name="f.csv", **kw):
    out = d / name
    scan_dr1.cmd_train(argparse.Namespace(dir=str(d), out=str(out), **kw))
    return out


def test_one_seed_keeps_columns_bytes_and_seeds(tmp_path, stub):
    _tile(tmp_path)
    plain = _run(tmp_path).read_bytes()
    calls = dict(stub)
    assert calls["sets"] == [(4000, 0), (300, 10), (4000, 1), (300, 11)]
    assert calls["train"] == [{}, {}]
    assert _run(tmp_path, "g.csv", seeds=1).read_bytes() == plain
    assert plain.splitlines()[0] == b"ra,dec,sep_arcsec,flux1,flux2,logit"


def test_three_seeds_mean_count_and_max(tmp_path, stub):
    _tile(tmp_path, spurs=True)
    rows = list(csv.DictReader(open(_run(tmp_path, seeds=3))))
    assert list(rows[0]) == ["ra", "dec", "sep_arcsec", "flux1", "flux2", "logit", "spur1", "spur2",
                             "runs_flagged", "logit_max"]
    got = [(float(r["ra"]), float(r["logit"]), int(r["runs_flagged"]), float(r["logit_max"])) for r in rows]
    assert got == [(13.0, 5.167, 3, 6.0), (12.0, 3.167, 3, 4.0), (11.0, 1.667, 1, 2.5), (10.0, 0.167, 0, 1.0)]
    # planted training images and net start change per run, the test sets do not
    assert [s for n, s in stub["sets"] if n == 4000] == [0, 100, 200, 1, 101, 201]
    assert [s for n, s in stub["sets"] if n == 300] == [10, 10, 10, 11, 11, 11]
    assert stub["train"] == [{}, {"seed": 1}, {"seed": 2}] * 2


def test_montage_reader_takes_the_extra_columns(tmp_path, stub):
    _tile(tmp_path)
    spec = importlib.util.spec_from_file_location("pair_montage_seeds",
                                                  os.path.join(_ROOT, "scripts", "pair_montage.py"))
    pm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pm)
    rows = pm.parse_rows(_run(tmp_path, seeds=2).read_text().splitlines())
    assert [float(r["ra"]) for r in rows] == [13.0, 12.0, 11.0, 10.0]
    assert rows[0]["runs_flagged"] == "2"


def test_zero_seeds_is_refused(tmp_path, stub):
    with pytest.raises(SystemExit, match="--seeds"):
        _run(tmp_path, seeds=0)


def test_command_line_passes_seeds(monkeypatch):
    seen = []
    monkeypatch.setattr(scan_dr1, "cmd_train", lambda a: seen.append(a.seeds))
    for extra in ([], ["--seeds", "4"]):
        monkeypatch.setattr(sys, "argv", ["scan_dr1.py", "train", "--dir", "d", *extra])
        scan_dr1.main()
    assert seen == [1, 4]
