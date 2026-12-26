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


def test_normalise_single_nan_pixel_does_not_poison_image():
    rng = np.random.default_rng(0)
    x = rng.normal(0, 1, (3, 16, 16)).astype(np.float32)
    clean = model.normalise(x)
    x[1, 4, 4] = np.nan
    out = model.normalise(x)
    assert np.isfinite(out).all() and out[1, 4, 4] == 0
    np.testing.assert_allclose(out[[0, 2]], clean[[0, 2]])


def _batches_seen_by_refresh(seed):
    torch = pytest.importorskip("torch")
    seen = []

    class Record(torch.nn.Module):
        def forward(self, x):
            seen.append(x[:, 0].tolist())
            return x

    model._refresh_batchnorm(Record(), torch.arange(100.0)[:, None], 16, seed=seed)
    return seen


def test_batchnorm_refresh_shuffles_with_its_own_seeded_generator():
    torch = pytest.importorskip("torch")
    torch.manual_seed(123)
    before = torch.get_rng_state()
    first = _batches_seen_by_refresh(0)
    assert torch.equal(torch.get_rng_state(), before)  # the global stream is left alone
    order = sum(first, [])
    assert sorted(order) == list(range(100)) and order != sorted(order)
    assert [len(b) for b in first] == [16] * 6 + [4]
    assert _batches_seen_by_refresh(0) == first
    assert _batches_seen_by_refresh(1) != first


def test_train_passes_its_seed_to_the_batchnorm_refresh(monkeypatch):
    pytest.importorskip("torch")
    got = []
    monkeypatch.setattr(model, "_refresh_batchnorm", lambda net, Xt, batch, seed: got.append(seed))
    model.train(np.zeros((4, 16, 16)), [0, 1, 0, 1], epochs=0, seed=7)
    assert got == [7]
