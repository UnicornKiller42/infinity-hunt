import pytest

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


def heasarc_votable(rows):
    """A HEASARC style VOTable reply with the given (ra, dec) rows."""
    cells = "".join(f"<TR><TD>{ra}</TD><TD>{dec}</TD></TR>" for ra, dec in rows)
    return ('<VOTABLE version="1.4"><RESOURCE type="results"><TABLE><FIELD datatype="double" name="ra"/>'
            f'<FIELD datatype="double" name="dec"/><DATA><TABLEDATA>{cells}</TABLEDATA></DATA></TABLE></RESOURCE></VOTABLE>')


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
    # at z=1.14 4 pi D_L^2 is about 7.5e57 cm2: 1e-14 -> 7.5e43 (above 1e43), 1e-15 -> 7.5e42 (below)
    hi = {"kind": "xray", "table": "a", "flux": 1e-14, "flux_unit": "erg/s/cm2"}
    lo = {"kind": "xray", "table": "a", "flux": 1e-15, "flux_unit": "erg/s/cm2"}
    assert xmatch_all.rank_bonus([hi]) == 2
    assert xmatch_all.rank_bonus([lo]) == 1
    assert xmatch_all.rank_bonus([hi, {"kind": "radio", "table": "b"}]) == 3
    assert xmatch_all.rank_bonus([{"kind": "xray", "table": "a", "lum_erg_s": 2e43}]) == 2
    assert xmatch_all.rank_bonus([{"kind": "xray", "table": "a", "lum_erg_s": 5e42}]) == 1
    assert xmatch_all.rank_bonus([lo], z=3.0) == 2  # farther away, same flux is brighter
    # no flux info, wrong unit, radio flux: no extra and no crash
    assert xmatch_all.rank_bonus([{"kind": "xray", "table": "a", "flux": 1e-14}]) == 1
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


def test_rank_bonus_exact_values_from_the_rules():
    rb = xmatch_all.rank_bonus
    x = {"kind": "xray", "table": "a"}
    r = {"kind": "radio", "table": "b"}
    assert rb([]) == 0 and rb(None) == 0 and rb([{"kind": "xray"}]) == 0           # nothing, garbage, nameless
    assert rb([x]) == 1 and rb([r]) == 1 and rb([x, r]) == 2
    assert rb([x, dict(x, table="c"), dict(x, table="d")]) == 1                    # one point per kind, counted once
    bright = dict(x, lum_erg_s=2e43)
    assert rb([bright]) == 2 and rb([bright, r]) == 3                              # fine-beam X-ray above 1e43: +1
    assert rb([dict(x, lum_erg_s=5e42), r]) == 2                                   # below threshold: no extra
    assert rb([dict(bright, beam_arcsec=1.0)], radius_arcsec=5.0) == 2             # beam inside radius is fine
    assert rb([dict(bright, beam_arcsec=25.0)], radius_arcsec=5.0) == 1            # coarse beam: capped at 1, no extra
    assert rb([dict(bright, beam_arcsec=25.0), r], radius_arcsec=5.0) == 2
    assert rb([dict(bright, pos_err_arcsec=25.0, radius_arcsec=5.0)]) == 1
    assert rb([dict(bright, beam_arcsec=25.0), dict(bright, table="f", beam_arcsec=1.0)], radius_arcsec=5.0) == 2
    assert rb([bright, r, dict(r, table="q")]) == xmatch_all.MAX_BONUS == 3        # never above 3
    assert rb([dict(bright, kind="gamma"), 7, "xray", None]) == 0                  # garbage gives 0


def test_rank_bonus_random_garbage_stays_between_0_and_3():
    import random
    rng = random.Random(1234)  # seeded, so a failure can be replayed
    junk_values = [None, "", "xray", "radio", 0, -5, 1e300, float("nan"), float("inf"), -float("inf"), [], {}, "1e-13"]
    keys = ["kind", "table", "flux", "flux_unit", "lum_erg_s", "beam_arcsec", "pos_err_arcsec", "radius_arcsec"]
    kinds = ["xray", "radio", "gamma", None, 7]
    units = ["erg/s/cm2", "uJy", "", None]
    for _ in range(500):
        matches = []
        for _ in range(rng.randint(0, 8)):
            m = {}
            for k in keys:
                if rng.random() < 0.6:
                    if k == "kind":
                        m[k] = rng.choice(kinds)
                    elif k == "table":
                        m[k] = rng.choice(["a", "b", "c", "", None])
                    elif k == "flux_unit":
                        m[k] = rng.choice(units)
                    elif rng.random() < 0.5:
                        m[k] = rng.choice(junk_values)
                    else:
                        m[k] = 10 ** rng.uniform(-20, 50) * rng.choice([1, -1])
            matches.append(m if rng.random() < 0.9 else rng.choice(junk_values))
        z = rng.choice([None, "junk", -1, 0, 1.14, 3.0, float("nan"), 1e9])
        radius = rng.choice([None, 5.0, -1.0, 0.0, float("nan"), "x"])
        got = xmatch_all.rank_bonus(matches, z=z, radius_arcsec=radius)
        assert isinstance(got, int) and 0 <= got <= 3


def test_rank_bonus_miss_never_lowers_the_score():
    hit = [{"kind": "xray", "table": "a"}, {"kind": "radio", "table": "b"}]
    base = xmatch_all.rank_bonus(hit)
    for junk in ({}, {"kind": "xray"}, {"kind": "xray", "table": "", "flux": 1e-30}, None):
        assert xmatch_all.rank_bonus(hit + [junk]) >= base


def test_extra_point_at_1e43_threshold():
    assert xmatch_all.LX_EXTRA_ERG_S == 1e43
    x = {"kind": "xray", "table": "a"}
    assert xmatch_all.rank_bonus([dict(x, lum_erg_s=2e43)]) == 2   # above 1e43: extra point
    assert xmatch_all.rank_bonus([dict(x, lum_erg_s=5e42)]) == 1   # below 1e43: no extra


def test_lookup_returning_none_is_reported_not_raised():
    matches, errors = xmatch_all.lookup_all(150.12, 2.21, 5.0, {"vizier": lambda *a: None, "tap": lambda *a: None})
    assert matches == [] and any("vizier" in e for e in errors) and any("tap" in e for e in errors)


def test_make_bug_is_not_swallowed_but_lookup_failure_is_reported():
    import pytest

    # a failing lookup is recorded like any failed table
    def boom(*a):
        raise RuntimeError("down")

    matches, errors = xmatch_all.lookup_all(45.0, -50.0, 5.0, {"vizier": boom, "tap": lambda *a: []})
    assert matches == [] and any("vizier" in e and "down" in e for e in errors)
    # a row of the wrong shape is a programming error in the caller or in _make: it must raise
    with pytest.raises(TypeError):
        xmatch_all.lookup_all(45.0, -50.0, 5.0, {"vizier": lambda *a: [5], "tap": lambda *a: []})
    with pytest.raises(TypeError):
        xmatch_all.lookup_all(45.0, -50.0, 5.0, {"vizier": lambda *a: [], "tap": lambda *a: [None]})



def test_soft_band_flux_is_converted_to_rest_hard_band():
    # 4 pi D_L^2 ~ 7.22e57 cm2 at z=1.14. Gamma=1.8 factors to rest 2-10 keV: eRASS1 0.82, Chandra 1.35, XMM 0.41.
    def b(survey, flux):
        return [{"kind": "xray", "table": "t", "survey": survey, "flux": flux, "flux_unit": "erg/s/cm2"}]
    # Chandra 0.5-2: 1.2e-15 raw 9e42 (no extra), converted 1.2e43 (extra)
    assert xmatch_all.rank_bonus(b("Chandra COSMOS Legacy", 1.2e-15)) == 2
    # XMM 0.2-12: 1.8e-15 raw 1.35e43 (extra), converted 5.5e42 (none)
    assert xmatch_all.rank_bonus(b("XMM-SSC", 1.8e-15)) == 1
    # eRASS1 0.2-2.3: 1.5e-15 raw 1.1e43 (extra), converted 9.2e42 (none)
    assert xmatch_all.rank_bonus(b("eRASS1", 1.5e-15)) == 1
    # unknown survey: unchanged, no conversion
    assert xmatch_all.rank_bonus(b("Whatever", 1.5e-15)) == 2
    # an explicit band_kev on the match wins over the table
    assert xmatch_all.rank_bonus([dict(b("Whatever", 1.8e-15)[0], band_kev=(0.2, 12.0))]) == 1


def test_band_factor_values():
    z = 1.14
    assert abs(xmatch_all._band_factor((2.0, 10.0), 0.0) - 1.0) < 1e-12
    assert abs(xmatch_all._band_factor((0.2, 2.3), z) - 0.82) < 0.01
    assert abs(xmatch_all._band_factor((0.5, 2.0), z) - 1.35) < 0.01
    assert abs(xmatch_all._band_factor((0.2, 12.0), z) - 0.41) < 0.01
    assert xmatch_all._band_factor((3, 1), z) == 1.0



def test_truncation_is_reported_for_vizier_and_tap_caps(monkeypatch):
    from infinity_hunt import tap_lookup

    def full_vizier(table, ra, dec, r):
        return [{"RAJ2000": str(ra), "DEJ2000": str(dec)}] * (vizier.MAX_ROWS + 1)

    class R:
        def __init__(self, url, **kwargs):
            n = tap_lookup.TOP + 1
            self.text = (heasarc_votable([(150.0, 2.2)] * n) if url == tap_lookup.HEASARC_TAP
                         else "ra,dec,flux\n" + "150.0,2.2,1\n" * n)
        def raise_for_status(self): pass

    monkeypatch.setattr(tap_lookup.requests, "post", R)
    matches, errors = xmatch_all.lookup_all(150.12, 2.21, 5.0, {"vizier": full_vizier})
    assert any(e.startswith("vizier") and "truncated" in e for e in errors)
    assert any(e.startswith("tap erass1main") and "truncated" in e for e in errors)


def test_no_truncation_error_below_caps():
    matches, errors = xmatch_all.lookup_all(150.12, 2.21, 5.0, FAKES)
    assert not any("truncated" in e for e in errors)


@pytest.mark.parametrize("body, failed", [("", True), ("# ERROR: query failed\n", True),
                                          ("error\n", True), ("ra,dec\n", False)])
def test_failed_tap_reply_is_an_error_not_zero_sources(monkeypatch, body, failed):
    from infinity_hunt import tap_lookup

    class R:
        text = body if failed else heasarc_votable([])  # only HEASARC tables are asked at this position
        def raise_for_status(self): pass

    monkeypatch.setattr(tap_lookup.requests, "post", lambda *a, **k: R())
    matches, errors = xmatch_all.lookup_all(45.0, -50.0, 5.0, {"vizier": lambda *a: []})
    assert matches == []
    assert [e.split(":")[0] for e in errors] == (["tap erass1main", "tap xmmssc"] if failed else [])
