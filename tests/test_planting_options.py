"""Tests for the opt-in planting options (blur, core flux ratio, separation). No real training."""
import argparse
import importlib.util
import os

import numpy as np
import pytest

import infinity_hunt.model as model
from infinity_hunt.synth import EightParams, make_training_set, random_params, render

_ROOT = os.path.join(os.path.dirname(__file__), "..")
_spec = importlib.util.spec_from_file_location("scan_dr1_plant", os.path.join(_ROOT, "scripts", "scan_dr1.py"))
scan_dr1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scan_dr1)

S = scan_dr1.SIZE

# Computed with make_training_set(8, seed=5, ...) before the options existed: total and peak of every image.
BEFORE = [
    ({}, 1033.410964555864,
     [3.4890919637359685, 3.567311248075742, 4.742906568099443, 3.7545904553479095,
      4.020789423135233, 3.353095210151327, 4.084099754319482, 4.358133761646918]),
    ({"hard_frac": 1.0, "ring_frac_range": (0.1, 0.6), "flux_range": (100, 1000)}, 10251.14141162359,
     [4.423706019579118, 18.738996047818155, 31.126601235123882, 10.24002849072226,
      18.134859977971136, 31.992921673141606, 18.76635896148354, 11.374670378634956]),
]


@pytest.mark.parametrize("kw,total,peaks", BEFORE)
def test_default_images_are_as_before(kw, total, peaks):
    X, y, labels = make_training_set(8, seed=5, **kw)
    assert X.sum() == pytest.approx(total, rel=1e-12)
    np.testing.assert_allclose(np.abs(X).max((1, 2)), peaks, rtol=1e-12)
    assert y.tolist() == [1, 0] * 4
    assert "flux_ratio" not in labels[0]


def test_default_draws_no_extra_numbers_and_the_ratio_draws_two():
    a, b = np.random.default_rng(3), np.random.default_rng(3)
    old, new = random_params(a, (S, S)), random_params(b, (S, S), core_ratio_range=(1, 3))
    assert old.flux_ratio == 1.0
    assert 1 <= max(new.flux_ratio, 1 / new.flux_ratio) <= 3
    assert (old.cx, old.separation, old.flux) == (new.cx, new.separation, new.flux)
    a.random(2)
    assert a.random() == b.random()


def test_ratio_keeps_the_total_flux_and_unbalances_the_cores():
    p = EightParams(cx=32, cy=32, separation=24, angle=0.0, ring_radius=5, ring_width=1.0, bulge_re=1.5, flux=100)
    even = render((S, S), p)
    p.flux_ratio = 3.0
    uneven = render((S, S), p)
    assert uneven.sum() == pytest.approx(even.sum(), rel=1e-6)
    assert uneven[:, 32:].sum() / uneven[:, :32].sum() == pytest.approx(3.0, rel=0.02)


def test_narrower_blur_gives_higher_peaks_on_the_same_systems():
    X, _, lab = make_training_set(4, noise=0.0, seed=1)
    X2, _, lab2 = make_training_set(4, noise=0.0, seed=1, psf_sigma=0.7)
    assert lab == lab2
    assert (X2[::2].max((1, 2)) > X[::2].max((1, 2))).all()


@pytest.mark.parametrize("bad", [(0.5, 2), (3, 2), (np.nan, 2), (1, np.inf)])
def test_bad_ratio_range_is_refused(bad):
    with pytest.raises(ValueError):
        random_params(np.random.default_rng(0), (S, S), core_ratio_range=bad)


def test_options_become_keyword_arguments():
    assert scan_dr1.planting_options(argparse.Namespace()) == {}
    kw = scan_dr1.planting_options(argparse.Namespace(plant_blur=0.16, plant_ratio=[1, 3], plant_sep=[0.3, 2.0]))
    assert kw["psf_sigma"] == pytest.approx(0.679, abs=1e-3)
    assert kw["core_ratio_range"] == (1.0, 3.0)
    assert kw["sep_range"] == pytest.approx((3.0, 20.0))
    for bad in ({"plant_blur": 0.0}, {"plant_ratio": [0.5, 2]}, {"plant_sep": [2.0, 0.3]}):
        with pytest.raises(SystemExit):
            scan_dr1.planting_options(argparse.Namespace(**bad))


@pytest.mark.parametrize("option", [{"plant_blur": 0.16}, {"plant_ratio": [1.0, 3.0]}, {"plant_sep": [0.3, 2.0]}])
def test_options_cannot_resume_a_default_partial(tmp_path, monkeypatch, option):
    def stop(net, X, logit=False):
        raise KeyboardInterrupt  # leaves the .partial and .key files of an unfinished run

    monkeypatch.setattr(model, "train", lambda X, y, epochs, **kw: None)
    monkeypatch.setattr(model, "score", stop)
    bg = np.random.default_rng(0).normal(0, 1, (6, S, S))
    meta = [[10.0 + i, 0.0, 1.0, 10.0, 8.0] for i in range(4)]
    np.savez(tmp_path / "a.npz", meta=np.array(meta), bg=bg, pairs=np.zeros((4, S, S)))
    args = {"dir": str(tmp_path), "out": str(tmp_path / "o.csv")}
    with pytest.raises(KeyboardInterrupt):
        scan_dr1.cmd_train(argparse.Namespace(**args))
    with pytest.raises(SystemExit, match="cannot resume"):
        scan_dr1.cmd_train(argparse.Namespace(**args, resume=True, **option))
