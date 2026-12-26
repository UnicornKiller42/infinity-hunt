import pytest

from infinity_hunt.tap_lookup import TAP_TABLES, build_query, parse_csv


def test_build_query_is_a_cone_with_radius_in_degrees():
    q = build_query("erass1main", 150.0, 2.2, 3.6, ["ra", "dec"])
    assert q.startswith("SELECT TOP 500 ra, dec FROM erass1main WHERE 1=CONTAINS(")
    assert "POINT('ICRS', ra, dec)" in q
    assert "CIRCLE('ICRS', 150.0, 2.2, 0.001)" in q


def test_parse_csv_rows_and_empty():
    rows = parse_csv("ra,dec,flux\n150.1,2.2,12.5\n150.2,2.3,\n")
    assert rows == [{"ra": "150.1", "dec": "2.2", "flux": "12.5"}, {"ra": "150.2", "dec": "2.3", "flux": ""}]
    assert parse_csv("ra,dec\n") == []


def test_parse_csv_rejects_empty_and_headerless_replies():
    for body in ("", "  \n", "error\n", "# ERROR: query failed\n", "Query timed out\n"):
        with pytest.raises(ValueError, match="ra/dec"):
            parse_csv(body)


def test_registry_has_the_four_confirmed_tables():
    assert set(TAP_TABLES) == {"erass1main", "xmmssc", "cosmos_chandra_2016", "cosmos_vla3ghz"}
    assert TAP_TABLES["xmmssc"][2] == ["ra", "dec", "ep_flux", "error_radius"]


def test_build_query_rejects_non_finite_and_bad_dec():
    for ra, dec in ((float("nan"), 1.0), (1.0, float("nan")), (float("inf"), 1.0), (1.0, 95.0)):
        with pytest.raises(ValueError):
            build_query("t", ra, dec, 3.0, ["ra"])


def test_build_query_normalises_ra_and_top():
    assert "CIRCLE('ICRS', 10.0, " in build_query("t", 370.0, 0.0, 3.0, ["ra"])
    assert "CIRCLE('ICRS', 350.0, " in build_query("t", -10.0, 0.0, 3.0, ["ra"])
    assert build_query("t", 1.0, 0.0, 3.0, ["ra"], top=7).startswith("SELECT TOP 7 ra FROM")
    assert build_query("t", 1.0, 0.0, 3.0, ["ra"], top=None).startswith("SELECT ra FROM")
    with pytest.raises(ValueError):
        build_query("t", 1.0, 0.0, 3.0, ["ra"], top=0)


def test_parse_csv_rejects_xml_error_documents():
    for body in ('<?xml version="1.0"?><VOTABLE><INFO name="QUERY_STATUS" value="ERROR"/></VOTABLE>',
                 '  \n<VOTABLE version="1.4">oops</VOTABLE>'):
        with pytest.raises(ValueError, match="XML"):
            parse_csv(body)
    with pytest.raises(ValueError, match="x" * 150):
        parse_csv("<" + "x" * 500)


def test_parse_csv_rejects_rows_without_ra_dec():
    with pytest.raises(ValueError, match="ra/dec"):
        parse_csv("error\nsomething broke\n")


def test_cone_search_tap_raises_on_xml_200(monkeypatch):
    from infinity_hunt import tap_lookup

    class R:
        text = "<?xml version='1.0'?><VOTABLE>error</VOTABLE>"
        def raise_for_status(self): pass

    monkeypatch.setattr(tap_lookup.requests, "post", lambda *a, **k: R())
    with pytest.raises(ValueError):
        tap_lookup.lookup_registered("erass1main", 150.0, 2.0)


def test_build_query_tiny_negative_ra_is_zero_not_360():
    q = build_query("t", -1e-20, 0.0, 3.0, ["ra"])
    assert "CIRCLE('ICRS', 0.0, " in q
