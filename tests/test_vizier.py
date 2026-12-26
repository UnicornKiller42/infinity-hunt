import pytest

from infinity_hunt import vizier
from infinity_hunt.vizier import field_of, parse_tsv

SAMPLE = """#
#Table with a comment
RAJ2000\tDEJ2000\tFFB\tVizieR_r
deg\tdeg\tmW/m2\tarcs
------\t------\t------\t------
53.1234\t-27.8123\t1.2e-16\t0.45
53.1240\t-27.8120\t\t1.80
"""


def test_parse_tsv_rows_and_missing_values():
    rows = parse_tsv(SAMPLE)
    assert len(rows) == 2
    assert rows[0]["RAJ2000"] == "53.1234" and rows[1]["FFB"] == ""


def test_parse_tsv_of_an_empty_answer():
    assert parse_tsv("#\n#no rows\n") == []


def test_field_of_the_three_deep_fields():
    assert field_of(267.0, 66.4) == "north"
    assert field_of(53.1, -28.1) == "fornax"
    assert field_of(61.2, -48.4) == "south"


def test_field_of_infinity_galaxy_and_cosmos_centre():
    assert field_of(150.0591, 2.2199) == "cosmos"
    assert field_of(150.12, 2.21) == "cosmos"


def test_field_of_pilot_area_is_wide_sky():
    assert field_of(49.0, -50.0) == "wide"


def test_tables_exist_for_every_field_label():
    from infinity_hunt.vizier import TABLES
    for f in ("cosmos", "wide", "north", "fornax", "south"):
        for kind in ("xray", "radio"):
            assert TABLES[(f, kind)]


def test_cosmos_radio_includes_vla_3ghz():
    from infinity_hunt.vizier import TABLES
    assert "J/A+A/602/A1/table1" in TABLES[("cosmos", "radio")]


def test_parse_tsv_several_blocks():
    text = ("#RESOURCE=a\nA\tB\ndeg\tdeg\n---\t---\n1\t2\n3\t4\n"
            "#\n#RESOURCE=b\nC\nmag\n---\n5\n")
    assert parse_tsv(text) == [{"A": "1", "B": "2"}, {"A": "3", "B": "4"}, {"C": "5"}]


class _Resp:
    def __init__(self, text):
        self.text = text

    def raise_for_status(self):
        pass


def test_cone_requests_computed_positions_and_rejects_html(monkeypatch):
    seen = {}

    def fake_get(url, params=None, timeout=None):
        seen.update(params)
        return _Resp("<html><body>Error</body></html>")

    monkeypatch.setattr(vizier.requests, "get", fake_get)
    with pytest.raises(ValueError):
        vizier.cone("T", 1.0, 2.0, 3.0)
    assert "_RAJ2000" in seen["-out.add"] and "_DEJ2000" in seen["-out.add"]


def test_lookup_unknown_kind_and_errors_returned(monkeypatch):
    with pytest.raises(ValueError):
        vizier.lookup(150.12, 2.21, "optical")
    monkeypatch.setattr(vizier.requests, "get", lambda *a, **k: _Resp("<?xml version='1.0'?><VOTABLE/>"))
    hits, errors = vizier.lookup_with_errors(150.12, 2.21, "xray")
    assert hits == [] and len(errors) == len(vizier.TABLES[("cosmos", "xray")])
    assert vizier.lookup(150.12, 2.21, "xray") == []


def test_parse_tsv_blank_units_row_keeps_first_data_row():
    assert parse_tsv("#c\nA\tB\n\t\n---\t---\n1\t2\n3\t4\n") == [{"A": "1", "B": "2"}, {"A": "3", "B": "4"}]


def test_parse_tsv_data_row_of_dashes_is_not_the_separator():
    # blank units row dropped: names, dashes, then a real data row made only of '-', then a normal row
    assert parse_tsv("#c\nA\tB\n\t\n---\t---\n-\t-\n1\t2\n") == [{"A": "-", "B": "-"}, {"A": "1", "B": "2"}]
    # units row present: names, units, dashes, then the dash data row
    assert parse_tsv("#c\nA\tB\nmJy\tmJy\n---\t---\n--\t--\n1\t2\n") == [{"A": "--", "B": "--"}, {"A": "1", "B": "2"}]
    # a dash data row as the only row
    assert parse_tsv("#c\nA\tB\n---\t---\n-\t-\n") == [{"A": "-", "B": "-"}]



def _tsv(n):
    return "RAJ2000\tDEJ2000\ndeg\tdeg\n---\t---\n" + "".join(f"1.0\t2.0\n" for _ in range(n))


def test_lookup_reports_truncation_when_the_cap_is_reached(monkeypatch):
    monkeypatch.setattr(vizier.requests, "get", lambda *a, **k: _Resp(_tsv(vizier.MAX_ROWS + 1)))
    hits, errors = vizier.lookup_with_errors(150.12, 2.21, "xray")
    assert len(hits) == (vizier.MAX_ROWS + 1) * len(vizier.TABLES[("cosmos", "xray")])  # rows unchanged
    assert len(errors) == len(vizier.TABLES[("cosmos", "xray")])
    assert all("truncated" in e for e in errors)


def test_lookup_no_truncation_at_the_cap(monkeypatch):
    monkeypatch.setattr(vizier.requests, "get", lambda *a, **k: _Resp(_tsv(vizier.MAX_ROWS)))
    assert vizier.lookup_with_errors(150.12, 2.21, "xray")[1] == []


@pytest.mark.parametrize("body", [
    "",
    "  \n\n",
    "#INFO\tError=1 table not found\n",
    "#\n#   VizieR Astronomical Server\n#INFO\tQUERY_STATUS=ERROR\n",
    "#\n#Too many requests, try later\n",
    "#RESOURCE=yCat\n#INFO\tError=server overloaded\n",
    "Service Temporarily Unavailable\n",
])
def test_cone_rejects_error_replies(monkeypatch, body):
    monkeypatch.setattr(vizier.requests, "get", lambda *a, **k: _Resp(body))
    with pytest.raises(ValueError):
        vizier.cone("T", 1.0, 2.0, 3.0)
    hits, errors = vizier.lookup_with_errors(150.12, 2.21, "xray")
    assert hits == [] and len(errors) == len(vizier.TABLES[("cosmos", "xray")])


@pytest.mark.parametrize("body", [
    "#\n#RESOURCE=yCat_9057\n#Name: IX/70\n#Column\te_Flux\t(E8.3)\tError on flux\n",
    "#c\nRAJ2000\tDEJ2000\ndeg\tdeg\n---\t---\n",
])
def test_cone_accepts_empty_answers(monkeypatch, body):
    monkeypatch.setattr(vizier.requests, "get", lambda *a, **k: _Resp(body))
    assert vizier.cone("T", 1.0, 2.0, 3.0) == []


def test_wide_sky_asks_the_chandra_source_catalogue():
    assert "IX/70/csc21mas" in vizier.TABLES[(field_of(49.0, -50.0), "xray")]
    assert all("IX/70/csc21mas" in t for (_, kind), t in vizier.TABLES.items() if kind == "xray")
