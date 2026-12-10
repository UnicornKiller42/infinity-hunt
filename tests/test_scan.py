import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

from infinity_hunt.scan import scan_tile


def _tile(path, shape=(256, 256), blob=(100, 160)):
    w = WCS(naxis=2)
    w.wcs.ctype = ["RA---TAN", "DEC--TAN"]
    w.wcs.crval = [150.0, 2.0]
    w.wcs.crpix = [128, 128]
    w.wcs.cdelt = [-0.03 / 3600, 0.03 / 3600]
    data = np.random.default_rng(0).normal(1, 0.1, shape).astype(np.float32)
    y, x = blob
    data[y - 3 : y + 3, x - 3 : x + 3] += 50
    fits.PrimaryHDU(data, header=w.to_header()).writeto(path)


def test_scan_finds_the_blob(tmp_path):
    p = tmp_path / "t.fits"
    _tile(p)
    hits = scan_tile(str(p), lambda x: x.max(axis=(1, 2)), size_px=32, stride=16, threshold=20)
    assert hits
    assert all(abs(h["x"] - 160) <= 32 and abs(h["y"] - 100) <= 32 for h in hits)
    assert "ra" in hits[0] and "dec" in hits[0]


def test_scan_skips_empty_windows_and_bins(tmp_path):
    p = tmp_path / "t.fits"
    _tile(p)
    with fits.open(p, mode="update") as h:
        h[0].data[:, :128] = 0
    hits = scan_tile(str(p), lambda x: x.max(axis=(1, 2)), size_px=16, stride=8, bin_factor=2, threshold=5)
    assert hits and all(h["x"] >= 128 for h in hits)


def test_scan_row_range(tmp_path):
    p = tmp_path / "t.fits"
    _tile(p)
    hits = scan_tile(str(p), lambda x: x.max(axis=(1, 2)), size_px=32, stride=16, threshold=20, row_start=128)
    assert hits == []  # the blob sits at row 100
