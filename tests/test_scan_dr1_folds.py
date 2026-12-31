import argparse
import importlib.util
import os

import numpy as np

import infinity_hunt.model as model
import infinity_hunt.synth as synth

_spec = importlib.util.spec_from_file_location(
    "scan_dr1", os.path.join(os.path.dirname(__file__), "..", "scripts", "scan_dr1.py"))
scan_dr1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scan_dr1)


def test_pair_seen_in_two_tiles_is_never_scored_by_a_net_that_trained_on_it(tmp_path, monkeypatch):
    size = scan_dr1.SIZE
    bg = np.random.default_rng(0).normal(0, 1, (6, size, size))

    def tile(name, rows, values):
        meta = [[ra, 0.0, 1.0, 10.0, 8.0] for ra in rows]
        pairs = np.stack([np.full((size, size), v) for v in values])
        np.savez(tmp_path / name, meta=meta, pairs=pairs, bg=bg)

    # pair A sits in both tiles, at an even and at an odd position of the joined list
    tile("a.npz", [10.0, 20.0], [100.0, 200.0])
    tile("b.npz", [30.0, 10.0], [300.0, 100.0])

    def fake_training_set(n, shape, backgrounds, seed, flux_range, ring_frac_range):
        labels = np.arange(4) % 2
        return np.zeros((4, *shape)), labels, [None] * 4

    def fake_train(X, y, epochs):
        return {float(x.max()) for x, label in zip(X, y) if label == 0}

    def fake_score(net, X, logit):
        return np.array([-9.0 if float(x.max()) in net else 5.0 for x in X])

    monkeypatch.setattr(synth, "make_training_set", fake_training_set)
    monkeypatch.setattr(model, "train", fake_train)
    monkeypatch.setattr(model, "score", fake_score)
    out = tmp_path / "flagged.csv"
    scan_dr1.cmd_train(argparse.Namespace(dir=str(tmp_path), out=str(out)))

    rows = out.read_text().strip().splitlines()[1:]
    assert len(rows) == 3
    assert [float(r.split(",")[5]) for r in rows] == [5.0, 5.0, 5.0]


def test_pairs_with_overlapping_cutouts_share_a_half():
    arcsec = 1 / 3600
    # A-B and A-C share a source, D overlaps C only, E and F are far from everything
    ra = np.array([10.0, 20.0, 10.0 + 1 * arcsec, 10.0 + 5 * arcsec, 10.0 + 10 * arcsec, 30.0])
    half = scan_dr1.split_halves(ra, np.zeros(6))
    assert len({half[0], half[2], half[3], half[4]}) == 1
    assert half[1] == half[5] != half[0]


def test_pairs_without_neighbours_alternate_and_ra_wraps():
    assert list(scan_dr1.split_halves([10.0, 20.0, 30.0, 40.0], np.zeros(4))) == [0, 1, 0, 1]
    half = scan_dr1.split_halves([359.9999, 20.0, 0.0001], np.zeros(3))
    assert half[0] == half[2] != half[1]
