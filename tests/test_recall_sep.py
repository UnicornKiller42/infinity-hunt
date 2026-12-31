"""Tests for the optional separation range of the planted systems. No real training."""
import argparse
import importlib.util
import os
from dataclasses import asdict

import numpy as np
import pytest

import infinity_hunt.model as model
from infinity_hunt.synth import make_training_set, random_params

_ROOT = os.path.join(os.path.dirname(__file__), "..")
_spec = importlib.util.spec_from_file_location("scan_dr1_sep", os.path.join(_ROOT, "scripts", "scan_dr1.py"))
scan_dr1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scan_dr1)

S = scan_dr1.SIZE


def test_only_the_separation_changes_and_the_stream_stays_in_step():
    a, b = np.random.default_rng(3), np.random.default_rng(3)
    for _ in range(100):
        old, new = asdict(random_params(a, (S, S))), asdict(random_params(b, (S, S), sep_range=(3, 20)))
        assert 3 <= new.pop("separation") <= 20
        old.pop("separation")
        assert old == new
    assert a.random() == b.random()


def test_default_training_set_is_the_same_as_with_none():
    X, y, lab = make_training_set(6, seed=4, hard_frac=0.5)
    X2, y2, lab2 = make_training_set(6, seed=4, hard_frac=0.5, sep_range=None)
    assert X.tobytes() == X2.tobytes() and y.tobytes() == y2.tobytes() and lab == lab2


@pytest.mark.parametrize("bad", [(0, 5), (5, 3), (-1, 2), (np.nan, 4), (1, np.inf)])
def test_bad_range_is_refused(bad):
    with pytest.raises(ValueError):
        random_params(np.random.default_rng(0), (S, S), sep_range=bad)


def test_not_both_ranges():
    with pytest.raises(ValueError, match="not both"):
        random_params(np.random.default_rng(0), (S, S), sep_range=(3, 20), ring_ratio_range=(0.4, 0.5))


def test_recall_sep_adds_lines_and_leaves_the_output_file_alone(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(model, "train", lambda X, y, epochs, **kw: None)
    monkeypatch.setattr(model, "score", lambda net, X, logit=False: np.full(len(X), 3.0))
    bg = np.random.default_rng(0).normal(0, 1, (6, S, S))
    meta = [[10.0 + i, 0.0, 1.0, 10.0, 8.0] for i in range(4)]
    np.savez(tmp_path / "a.npz", meta=np.array(meta), bg=bg, pairs=np.zeros((4, S, S)))

    def run(name, **kw):
        scan_dr1.cmd_train(argparse.Namespace(dir=str(tmp_path), out=str(tmp_path / name), **kw))
        return (tmp_path / name).read_bytes(), capsys.readouterr().out.replace(name, "OUT")

    plain, text = run("a.csv")
    with_sep, text_sep = run("b.csv", recall_sep=[0.3, 2.0])
    assert plain == with_sep
    assert "separation" not in text
    added = [line for line in text_sep.splitlines() if line not in text.splitlines()]
    assert sum("separation 0.3 to 2 arcsec: recall 1.00 (n=150)" in line for line in added) >= 1
    assert all("arcsec: recall" in line for line in added)
    kept = [line for line in text_sep.splitlines() if "arcsec: recall" not in line]
    assert kept == text.splitlines()


def test_bad_recall_sep_stops_early(tmp_path):
    with pytest.raises(SystemExit, match="--recall-sep"):
        scan_dr1.cmd_train(argparse.Namespace(dir=str(tmp_path), out="x", recall_sep=[2.0, 0.3]))
