import io

import numpy as np
import pytest

from infinity_hunt import catalogues

CSV = "id,ra,dec,flux\n1,150.1,2.2,3.5\n2,150.101,2.201,1.0\n"


def test_cone_parses_csv(monkeypatch):
    seen = []
    monkeypatch.setattr(catalogues, "_fetch", lambda q: seen.append(q) or CSV)
    t = catalogues.cone("cosmos_vla3ghz", 150.1, 2.2, 36)
    assert list(t["ra"]) == [150.1, 150.101] and t["flux"][0] == "3.5"
    assert "cosmos_vla3ghz" in seen[0] and "0.01" in seen[0]


def test_cone_empty(monkeypatch):
    monkeypatch.setattr(catalogues, "_fetch", lambda q: "id,ra,dec\n")
    t = catalogues.cone("cosmos_chandra_2016", 150.1, 2.2, 10)
    assert len(t["ra"]) == 0


@pytest.mark.parametrize("body", [
    "",
    "\n",
    "#ERROR: table not available\n",
    "# comment\n# another comment\n",
    "<!DOCTYPE html><html><body>Service unavailable</body></html>",
    "  <html>\n<body>down</body></html>\n",
    "Service Temporarily Unavailable\n",
])
def test_cone_rejects_error_replies(monkeypatch, body):
    monkeypatch.setattr(catalogues, "urlopen", lambda *a, **k: io.BytesIO(body.encode()))
    with pytest.raises((OSError, ValueError)):
        catalogues.cone("cosmos_vla3ghz", 150.1, 2.2, 10)


def test_close_pairs():
    ra = [150.0, 150.0 + 1 / 3600, 150.1, 150.1 + 10 / 3600, 150.2, 150.2 + 0.1 / 3600]
    dec = [2.0] * 6
    flux = [5, 5, 5, 5, 5, 5]
    pairs = catalogues.close_pairs(ra, dec, 0.3, 2.0, flux, 1)
    assert [(p[0], p[1]) for p in pairs] == [(0, 1)]  # 10 arcsec too wide, 0.1 arcsec too close
    assert abs(pairs[0][2] - 1.0) < 0.01
    assert catalogues.close_pairs(ra, dec, 0.3, 2.0, flux, 10) == []


def test_close_pairs_across_ra_zero():
    s = 0.5 / 3600  # 0.5 arcsec in RA at dec 0
    out = catalogues.close_pairs([360 - s, s], [0, 0])
    assert len(out) == 1 and out[0][2] == __import__("pytest").approx(1.0, abs=1e-6)
    assert min(out[0][3], 360 - out[0][3]) < 1e-3  # mid RA is near 0/360, not 180


def _cp_mid(ra0, dec0=0.0, off=0.5):
    s = off / 3600
    return catalogues.close_pairs([ra0 - s, ra0 + s], [dec0, dec0])


def test_close_pairs_ra_range_and_no_noise_away_from_wrap():
    import pytest
    for ra0 in (150.0, 0.5, 359.5, 10.0):
        out = _cp_mid(ra0)
        assert len(out) == 1 and 0.0 <= out[0][3] < 360.0 and out[0][3] == pytest.approx(ra0, abs=1e-9)
    # away from the wrap the midpoint is the plain arithmetic mean (no wrap round trip)
    a, b = 150.0, 150.0 + 1 / 3600
    out = catalogues.close_pairs([a, b], [2.0, 2.0])
    assert out[0][3] == (a + b) / 2
    # out-of-range input RA comes back in 0..360
    out = catalogues.close_pairs([-1e-4, 1e-4], [0.0, 0.0])
    assert 0.0 <= out[0][3] < 360.0 and out[0][2] == pytest.approx(0.72, abs=1e-6)


def test_close_pairs_across_ra_zero_at_high_dec():
    import pytest
    s = 0.5 / 3600 / np.cos(np.radians(60))
    out = catalogues.close_pairs([360 - s, s], [60.0, 60.0])
    assert len(out) == 1 and out[0][2] == pytest.approx(1.0, abs=1e-6) and out[0][4] == 60.0
    assert min(out[0][3], 360 - out[0][3]) < 1e-3


def test_close_pairs_flux_filter_excluding_first_source():
    import pytest
    s = 1 / 3600
    out = catalogues.close_pairs([5.0, 359.99999, 0.00001 + s], [0, 0, 0], flux=[0.1, 5, 5], min_flux=1)
    assert [(p[0], p[1]) for p in out] == [(1, 2)] and 0 <= out[0][3] < 360
