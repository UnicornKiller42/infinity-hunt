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


def test_close_pairs():
    ra = [150.0, 150.0 + 1 / 3600, 150.1, 150.1 + 10 / 3600, 150.2, 150.2 + 0.1 / 3600]
    dec = [2.0] * 6
    flux = [5, 5, 5, 5, 5, 5]
    pairs = catalogues.close_pairs(ra, dec, 0.3, 2.0, flux, 1)
    assert [(p[0], p[1]) for p in pairs] == [(0, 1)]  # 10 arcsec too wide, 0.1 arcsec too close
    assert abs(pairs[0][2] - 1.0) < 0.01
    assert catalogues.close_pairs(ra, dec, 0.3, 2.0, flux, 10) == []
