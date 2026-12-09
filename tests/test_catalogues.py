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
