from infinity_hunt import vizier, xmatch_all


def fake_vizier(table, ra, dec, r):
    if table == "J/ApJS/255/30/comp":
        raise RuntimeError("boom")
    if table == "J/MNRAS/446/911/mainscat":
        return []
    return [{"RAJ2000": str(ra + 1.0 / 3600), "DEJ2000": str(dec), "Fint": "3.5"}]


def fake_tap(name, ra, dec, r):
    if name == "xmmssc":
        raise ValueError("down")
    col = {"erass1main": "b1_flux", "cosmos_chandra_2016": "flux_s", "cosmos_vla3ghz": "flux"}[name]
    return [{"ra": str(ra + 0.5 / 3600), "dec": str(dec), col: "1e-14"}]


FAKES = {"vizier": fake_vizier, "tap": fake_tap}


def test_cosmos_queries_cosmos_tables_sorted_with_errors():
    matches, errors = xmatch_all.lookup_all(150.12, 2.21, 5.0, FAKES)
    names = {m["table"] for m in matches}
    assert {"cosmos_chandra_2016", "cosmos_vla3ghz", "erass1main"} <= names
    assert "xmmssc" not in names
    seps = [m["sep_arcsec"] for m in matches]
    assert seps == sorted(seps)
    assert abs(matches[0]["sep_arcsec"] - 0.5) < 0.01
    assert any("xmmssc" in e for e in errors) and any("comp" in e for e in errors)
    assert all({"survey", "table", "ra", "dec", "sep_arcsec", "flux", "flux_unit"} <= set(m) for m in matches)


def test_wide_field_skips_cosmos_tap_tables():
    seen = []

    def tap(name, ra, dec, r):
        seen.append(name)
        return []

    matches, errors = xmatch_all.lookup_all(45.0, -50.0, 5.0, {"vizier": lambda *a: [], "tap": tap})
    assert matches == [] and errors == []
    assert seen == ["erass1main", "xmmssc"]


def test_rank_bonus_never_negative():
    assert xmatch_all.rank_bonus([]) == 0
    assert xmatch_all.rank_bonus([{"kind": "xray", "table": "a"}]) == 1
    both = [{"kind": "xray", "table": "a"}, {"kind": "radio", "table": "b"}]
    assert xmatch_all.rank_bonus(both) == 2
    assert xmatch_all.rank_bonus(both + [{"kind": "xray", "table": "c"}]) == 2  # duplicates count once
    matches, _ = xmatch_all.lookup_all(150.12, 2.21, 5.0, FAKES)
    assert xmatch_all.rank_bonus(matches) >= 2


def test_unusable_and_far_rows_are_dropped():
    def viz(table, ra, dec, r):
        return [{"RAJ2000": "03 32 15", "DEJ2000": "-27 48"},  # sexagesimal, no fallback
                {"Fint": "1"},  # no position
                {"RAJ2000": str(ra + 60.0 / 3600), "DEJ2000": str(dec), "Fint": "1"},  # outside radius
                {"RAJ2000": "03 32", "_RAJ2000": str(ra), "_DEJ2000": str(dec), "Fint": "2"}]  # fallback works

    matches, _ = xmatch_all.lookup_all(150.12, 2.21, 5.0, {"vizier": viz, "tap": lambda *a: []})
    assert matches and all(m["sep_arcsec"] is not None and m["sep_arcsec"] <= 5.0 for m in matches)
    assert all(m["flux"] == 2.0 for m in matches)


def test_garbage_answer_gives_no_matches_and_an_error(monkeypatch):
    class R:
        text = "<html>Service unavailable</html>"

        def raise_for_status(self):
            pass

    monkeypatch.setattr(vizier.requests, "get", lambda *a, **k: R())
    matches, errors = xmatch_all.lookup_all(45.0, -50.0, 5.0, {"tap": lambda *a: []})
    assert matches == [] and any("vizier" in e for e in errors)


def test_flux_keys_and_kind():
    def viz(table, ra, dec, r):
        return [{"RAJ2000": str(ra), "DEJ2000": str(dec), "FFB": "1e-3"},
                {"RAJ2000": str(ra), "DEJ2000": str(dec), "Fpeak": "7"},
                {"RAJ2000": str(ra), "DEJ2000": str(dec), "Fint": "9", "Fpeak": "7"},
                {"RAJ2000": str(ra), "DEJ2000": str(dec)}]

    matches, _ = xmatch_all.lookup_all(45.0, -50.0, 5.0, {"vizier": viz, "tap": lambda *a: []})
    got = {(m["flux"], m["flux_kind"]) for m in matches}
    assert got == {(1e-3, "integrated"), (7.0, "peak"), (9.0, "integrated"), (None, None)}


def test_rank_bonus_docstring_and_nameless_matches():
    assert "3" in xmatch_all.rank_bonus.__doc__
    assert xmatch_all.rank_bonus([{"kind": "xray"}, {"kind": "radio", "table": ""}]) == 0
    both = [{"kind": "xray", "table": "a"}, {"kind": "radio", "table": "b"}, {"kind": "xray", "table": None}]
    assert xmatch_all.rank_bonus(both) == 2


def test_each_kind_counts_once():
    many = [{"kind": "xray", "table": f"x{i}"} for i in range(5)] + [{"kind": "radio", "table": f"r{i}"} for i in range(5)]
    assert xmatch_all.rank_bonus(many) == 2
    assert xmatch_all.rank_bonus(many[:5]) == 1


def test_extra_tier_only_above_threshold():
    # at z=1.14 4 pi D_L^2 is about 7.5e57 cm2: 1e-13 -> 7.5e44 (above), 1e-14 -> 7.5e43 (below)
    hi = {"kind": "xray", "table": "a", "flux": 1e-13, "flux_unit": "erg/s/cm2"}
    lo = {"kind": "xray", "table": "a", "flux": 1e-14, "flux_unit": "erg/s/cm2"}
    assert xmatch_all.rank_bonus([hi]) == 2
    assert xmatch_all.rank_bonus([lo]) == 1
    assert xmatch_all.rank_bonus([hi, {"kind": "radio", "table": "b"}]) == 3
    assert xmatch_all.rank_bonus([{"kind": "xray", "table": "a", "lum_erg_s": 2e44}]) == 2
    assert xmatch_all.rank_bonus([{"kind": "xray", "table": "a", "lum_erg_s": 5e43}]) == 1
    assert xmatch_all.rank_bonus([lo], z=3.0) == 2  # farther away, same flux is brighter
    # no flux info, wrong unit, radio flux: no extra and no crash
    assert xmatch_all.rank_bonus([{"kind": "xray", "table": "a", "flux": 1e-13}]) == 1
    assert xmatch_all.rank_bonus([{"kind": "radio", "table": "a", "flux": 1e9, "flux_unit": "uJy"}]) == 1


def test_coarse_beam_never_beats_fine_and_gives_no_extra():
    coarse = {"kind": "xray", "table": "a", "beam_arcsec": 25.0, "flux": 1e-13, "flux_unit": "erg/s/cm2"}
    fine = {"kind": "xray", "table": "b", "beam_arcsec": 1.0}
    assert xmatch_all.rank_bonus([coarse], radius_arcsec=5.0) == 1
    assert xmatch_all.rank_bonus([coarse, dict(coarse, table="c")], radius_arcsec=5.0) == 1
    assert xmatch_all.rank_bonus([coarse], radius_arcsec=5.0) <= xmatch_all.rank_bonus([fine], radius_arcsec=5.0)
    assert xmatch_all.rank_bonus([dict(coarse, radius_arcsec=5.0)]) == 1


def test_empty_none_garbage_and_range():
    for bad in (None, [], "xray", 5, {}, [None, 3, "a", {"kind": "xray"}, {"kind": "gamma", "table": "t"},
                                         {"kind": "xray", "table": "t", "flux": "nan", "flux_unit": "erg/s/cm2"}]):
        assert xmatch_all.rank_bonus(bad) in (0, 1)
    assert xmatch_all.rank_bonus(None) == 0 and xmatch_all.rank_bonus("xray") == 0
    assert xmatch_all.rank_bonus([{"kind": "xray", "table": "t"}], z="junk") == 1
    top = [{"kind": "xray", "table": "a", "lum_erg_s": 1e46}, {"kind": "radio", "table": "b"}]
    assert 0 <= xmatch_all.rank_bonus(top) <= xmatch_all.MAX_BONUS == 3


def test_cosmos_limit_text_inside_has_luminosities():
    import re
    text = xmatch_all.cosmos_limit_text(150.12, 2.21)
    soft, hard = (float(x) for x in re.findall(r"< ([0-9.]+e[+-]\d+) erg/s", text))
    assert 1.7e42 / 1.5 < soft < 1.7e42 * 1.5
    assert 1.1e43 / 1.5 < hard < 1.1e43 * 1.5
    radio = float(re.search(r"< ([0-9.]+e[+-]\d+) W/Hz", text).group(1))
    assert 1.19e23 / 1.5 < radio < 1.19e23 * 1.5  # L_nu at rest 1.4 GHz, alpha=-0.7, Planck18 hand calc 1.19e23
    assert "1.4 GHz" in text and "alpha=-0.7" in text and "\n" not in text


def test_cosmos_limit_text_outside():
    assert xmatch_all.cosmos_limit_text(10.0, -30.0) == "no deep X-ray/radio limits outside COSMOS"


def test_cosmos_limit_text_invalid_input():
    import pytest
    for args in ((float("nan"), 2.0), (150.0, float("nan")), (400.0, 2.0), (150.0, 95.0), (-1.0, 0.0), ("x", 2.0),
                 (150.12, 2.21, float("nan")), (150.12, 2.21, -1.0), (150.12, 2.21, 0.0)):
        with pytest.raises(ValueError):
            xmatch_all.cosmos_limit_text(*args)
