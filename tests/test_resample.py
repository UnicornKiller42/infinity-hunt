import numpy as np

from infinity_hunt.resample import euclid_view


def test_euclid_view_shape_flux_and_scale():
    img = np.zeros((200, 200))
    img[100, 100] = 1.0
    out = euclid_view(img, pix_in=0.03, total_flux=500.0, noise=0.0)
    assert out.shape == (64, 64)
    assert abs(out.sum() - 500.0) < 5.0
    # 0.03 -> 0.1 arcsec per pixel: the blurred point sits at the centre
    assert np.unravel_index(np.argmax(out), out.shape) == (32, 32)
