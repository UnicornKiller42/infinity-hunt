import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

from infinity_hunt import cutouts


def _tile(path):
    w = WCS(naxis=2)
    w.wcs.ctype = ["RA---TAN", "DEC--TAN"]
    w.wcs.crval = [150.0, 2.0]
    w.wcs.crpix = [500, 500]
    w.wcs.cdelt = [-0.1 / 3600, 0.1 / 3600]
    data = np.arange(1000 * 1000, dtype=np.float32).reshape(1000, 1000)
    fits.PrimaryHDU(data, header=w.to_header()).writeto(path)


def test_cosmos_web_url():
    assert cutouts.cosmos_web_url("f150w", "B3").endswith("f150w_COSMOS-Web_30mas_B3_v0_8_sci.fits")
    assert len(cutouts.COSMOS_WEB_TILES) == 20
    try:
        cutouts.cosmos_web_url("f999w", "A1")
    except ValueError:
        pass
    else:
        raise AssertionError


def test_cutouts_from_local_tile(tmp_path):
    p = tmp_path / "tile.fits"
    _tile(p)
    res = cutouts.cutouts_from_tile(str(p), [(150.0, 2.0), (151.0, 2.0)], size_px=32)
    assert res[0][0].shape == (32, 32)
    assert res[1] is None  # far outside the tile
    centre = res[0][0][16, 16]
    assert abs(centre - (499 * 1000 + 499)) < 1100  # near the reference pixel


def test_acs_tiles():
    assert len(cutouts.ACS_TILES) == 81
    assert cutouts.ACS_TILES[0] == "013" and cutouts.ACS_TILES[-1] == "117"
    assert cutouts.acs_tile_url("025").endswith("acs_I_030mas_025_sci.fits.gz")
    try:
        cutouts.acs_tile_url("022")
    except ValueError:
        pass
    else:
        raise AssertionError


def test_fetch_acs_tile_unzips_once(tmp_path, monkeypatch):
    import gzip
    calls = []

    def fake_retrieve(url, dest):
        calls.append(url)
        with gzip.open(dest, "wb") as f:
            f.write(b"SIMPLE")

    monkeypatch.setattr(cutouts, "urlretrieve", fake_retrieve)
    path = cutouts.fetch_acs_tile("013", tmp_path)
    assert path.name == "acs_I_030mas_013_sci.fits" and path.read_bytes() == b"SIMPLE"
    assert cutouts.fetch_acs_tile("013", tmp_path) == path
    assert len(calls) == 1
