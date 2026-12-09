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
    assert model.auc(yv, model.score(net, Xv)) > 0.85


def test_eval_mode_matches_train_mode_after_training():
    torch = pytest.importorskip("torch")
    X, y, _ = synth.make_training_set(300, seed=0)
    net = model.train(X, y, epochs=4)
    t = torch.from_numpy(model.normalise(X[:128]))[:, None]
    with torch.no_grad():
        net.eval()
        ev = torch.sigmoid(net(t).squeeze(1)).numpy()
        net.train()
        tr = torch.sigmoid(net(t).squeeze(1)).numpy()
    assert abs(ev.mean() - tr.mean()) < 0.15
