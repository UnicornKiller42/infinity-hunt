"""tap_lookup.cone_search_tap with a stubbed HTTP post: the query text sent and the parsing (offline)."""
import base64
import pathlib
import re
import struct

import pytest

SRC = str(pathlib.Path(__file__).resolve().parents[1] / "src")


@pytest.fixture
def tl(monkeypatch):
    """The module, imported with src on the path only for the duration of the test."""
    monkeypatch.syspath_prepend(SRC)
    from infinity_hunt import tap_lookup as mod
    return mod


class Resp:
    def __init__(self, text, status=200):
        self.text = text
        self.status = status

    def raise_for_status(self):
        if self.status >= 400:
            raise RuntimeError(self.status)


@pytest.fixture
def post(monkeypatch, tl):
    rec = {"calls": [], "resp": Resp("ra,dec,flux\n1.0,2.0,3.5\n1.1,2.1,4.5\n")}

    def fake(url, data=None, timeout=None):
        rec["calls"].append((url, data, timeout))
        return rec["resp"]

    monkeypatch.setattr(tl.requests, "post", fake)
    return rec


def test_rows_are_parsed(post, tl):
    rows = tl.cone_search_tap("http://tap", "tab", 10.0, 20.0, 2.0, ["ra", "dec", "flux"])
    assert rows == [{"ra": "1.0", "dec": "2.0", "flux": "3.5"}, {"ra": "1.1", "dec": "2.1", "flux": "4.5"}]


def test_request_fields_and_query_text(post, tl):
    tl.cone_search_tap("http://tap", "tab", -10.0, 20.0, 3.6, ["ra", "dec"], timeout=5)
    url, data, timeout = post["calls"][0]
    assert url == "http://tap" and timeout == 5
    assert data["REQUEST"] == "doQuery" and data["LANG"] == "ADQL" and data["FORMAT"] == "csv"
    q = data["QUERY"]
    assert q.startswith(f"SELECT TOP {tl.TOP + 1} ra, dec FROM tab ")
    m = re.search(r"CIRCLE\('ICRS',\s*([-\d.eE+]+),\s*([-\d.eE+]+),\s*([-\d.eE+]+)\)", q)
    assert m, q
    ra, dec, radius = map(float, m.groups())
    assert ra == pytest.approx(350.0)  # ra wrapped into 0..360
    assert dec == pytest.approx(20.0)
    assert radius == pytest.approx(0.001)  # 3.6 arcsec in degrees


def test_empty_answer_raises(post, tl):
    post["resp"] = Resp("")
    with pytest.raises(ValueError, match="ra/dec"):
        tl.cone_search_tap("http://tap", "tab", 1, 2, 1, ["ra", "dec"])


def test_header_only_answer_gives_no_rows(post, tl):
    post["resp"] = Resp("ra,dec\n")
    assert tl.cone_search_tap("http://tap", "tab", 1, 2, 1, ["ra", "dec"]) == []


def test_xml_error_document_raises(post, tl):
    post["resp"] = Resp("<?xml version='1.0'?><VOTABLE>error</VOTABLE>")
    with pytest.raises(ValueError, match="XML"):
        tl.cone_search_tap("http://tap", "tab", 1, 2, 1, ["ra", "dec"])


def test_http_error_propagates(post, tl):
    post["resp"] = Resp("", status=500)
    with pytest.raises(RuntimeError):
        tl.cone_search_tap("http://tap", "tab", 1, 2, 1, ["ra", "dec"])


def test_missing_position_columns_raise(post, tl):
    post["resp"] = Resp("name,flux\nA,1\n")
    with pytest.raises(ValueError, match="ra/dec"):
        tl.cone_search_tap("http://tap", "tab", 1, 2, 1, ["name", "flux"])


def test_bad_position_raises_before_any_request(post, tl):
    with pytest.raises(ValueError):
        tl.cone_search_tap("http://tap", "tab", float("nan"), 2, 1, ["ra", "dec"])
    assert post["calls"] == []


def votable(rows, status="OK", message=""):
    """A reply laid out like HEASARC's default: VOTable with a BINARY stream of doubles (ra, dec, flux)."""
    stream = base64.b64encode(b"".join(struct.pack(">3d", *row) for row in rows)).decode()
    fields = "".join(f'<FIELD datatype="double" name="{n}"/>' for n in ("ra", "dec", "flux"))
    return (f'<?xml version="1.0"?><VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.4">'
            f'<RESOURCE type="results"><INFO name="QUERY_STATUS" value="{status}">{message}</INFO>'
            f'<TABLE>{fields}<DATA><BINARY><STREAM encoding="base64">\n{stream}\n</STREAM></BINARY></DATA>'
            f'</TABLE></RESOURCE></VOTABLE>')


def test_heasarc_is_asked_for_its_default_votable(post, tl):
    post["resp"] = Resp(votable([(1.0, 2.0, 3.5e-14), (1.1, 2.1, float("nan"))]))
    rows = tl.cone_search_tap(tl.HEASARC_TAP, "tab", 1.0, 2.0, 2.0, ["ra", "dec", "flux"])
    assert "FORMAT" not in post["calls"][0][1]
    assert rows == [{"ra": "1.0", "dec": "2.0", "flux": "3.5e-14"}, {"ra": "1.1", "dec": "2.1", "flux": ""}]


def test_heasarc_empty_votable_gives_no_rows(post, tl):
    post["resp"] = Resp(votable([]))
    assert tl.cone_search_tap(tl.HEASARC_TAP, "tab", 1, 2, 1, ["ra", "dec", "flux"]) == []


def test_heasarc_error_status_raises_with_message(post, tl):
    post["resp"] = Resp(votable([], status="ERROR", message="Unsupported format: csv"))
    with pytest.raises(ValueError, match="Unsupported format"):
        tl.cone_search_tap(tl.HEASARC_TAP, "tab", 1, 2, 1, ["ra", "dec", "flux"])
