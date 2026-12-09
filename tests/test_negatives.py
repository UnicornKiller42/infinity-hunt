import numpy as np
import pytest
from astropy.io import fits

from infinity_hunt import negatives


def _tile(path, pad=True):
    data = np.random.default_rng(0).normal(1, 0.1, (600, 600)).astype(np.float32)
    if pad:
        data[:, :300] = 0  # empty left half, like a tile border
    fits.PrimaryHDU(data).writeto(path)


def test_random_cutouts_skip_empty_regions(tmp_path):
    p = tmp_path / "t.fits"
    _tile(p)
    X, corners = negatives.random_cutouts(str(p), 10, size_px=32, seed=1)
    assert X.shape == (10, 32, 32)
    assert all(x0 >= 300 - 1 for x0, _ in corners)
    assert (X != 0).mean() > 0.95


def test_random_cutouts_fail_loudly(tmp_path):
    p = tmp_path / "empty.fits"
    fits.PrimaryHDU(np.zeros((200, 200), dtype=np.float32)).writeto(p)
    with pytest.raises(RuntimeError):
        negatives.random_cutouts(str(p), 3, size_px=32, max_tries=2)
