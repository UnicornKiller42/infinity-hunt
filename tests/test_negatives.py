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


def test_hard_negatives_are_labelled_zero_and_differ_from_background():
    from infinity_hunt import synth

    X, y, labels = synth.make_training_set(60, seed=3, hard_frac=1.0)
    assert set(y[1::2]) == {0}
    hard = [l["hard"] for l in labels if l is not None and "hard" in l]
    assert set(hard) == set(synth.HARD_KINDS)
    assert X.shape == (60, 64, 64)


def test_unknown_hard_kind_raises():
    from infinity_hunt import synth

    with pytest.raises(ValueError):
        synth.hard_negative_params(np.random.default_rng(0), (64, 64), "lens")


def test_cutouts_at_hits(tmp_path):
    import numpy as np
    from astropy.io import fits
    from infinity_hunt.negatives import cutouts_at_hits

    data = np.arange(200 * 200, dtype=np.float32).reshape(200, 200)
    p = tmp_path / "t.fits"
    fits.PrimaryHDU(data).writeto(p)
    out = cutouts_at_hits(str(p), [{"x": 100, "y": 100}, {"x": 3, "y": 3}], size_px=32, scale=2.0)
    assert out.shape == (1, 32, 32)
    assert out[0, 0, 0] == data[84, 84] / 2.0


@pytest.mark.parametrize("bad", [np.nan, np.inf])
def test_noise_sigma_ignores_non_finite_pixels(bad):
    bg = np.random.default_rng(0).normal(5, 2, (4, 64, 64))
    bg[0, 0, 0] = bad
    assert negatives.noise_sigma(bg) == pytest.approx(2, rel=0.05)
