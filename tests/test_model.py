import numpy as np
import pytest

from infinity_hunt import model, synth


def test_auc_basic():
    assert model.auc([0, 0, 1, 1], [0.1, 0.2, 0.8, 0.9]) == 1.0
    assert model.auc([0, 0, 1, 1], [0.9, 0.8, 0.2, 0.1]) == 0.0


def test_normalise_ignores_scale():
    a = np.random.default_rng(0).normal(5, 2, (2, 16, 16))
    assert np.allclose(model.normalise(a), model.normalise(a * 10 + 3), atol=1e-3)


def test_cnn_learns_synthetic_eights():
    pytest.importorskip("torch")
    X, y, _ = synth.make_training_set(400, seed=0)
    Xv, yv, _ = synth.make_training_set(200, seed=1)
    net = model.train(X, y, epochs=6)
    assert model.auc(yv, model.score(net, Xv)) > 0.9
