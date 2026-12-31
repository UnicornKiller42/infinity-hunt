"""model.score runs the net in pieces, so scoring many thousand pairs does not need many GB at once."""
import numpy as np
import pytest

from infinity_hunt import model


def test_score_in_pieces_gives_the_same_logits():
    torch = pytest.importorskip("torch")
    torch.manual_seed(0)
    net = model.build_cnn()
    X = np.random.default_rng(0).normal(0, 1, (7, 16, 16)).astype(np.float32)
    seen = []
    net.register_forward_pre_hook(lambda module, args: seen.append(len(args[0])))

    whole = model.score(net, X, logit=True, batch=100)
    pieces = model.score(net, X, logit=True, batch=3)

    assert seen == [7, 3, 3, 1]
    assert pieces.shape == (7,)
    assert np.allclose(pieces, whole, atol=1e-5)
