"""The async TAP path of collect, with a fake urlopen and a fake clock: nothing leaves the machine."""
import http.client
import importlib.util
import io
import pathlib
import sys
import types
import urllib.error
from urllib.parse import parse_qs

import pytest

from infinity_hunt import catalogues

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "scan_dr1.py"
spec = importlib.util.spec_from_file_location("scan_dr1", PATH)
scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan)

JOB = catalogues.TAP_ASYNC + "/123"
CSV = "ra,dec\n1.0,2.0\n"


def _job(phase, message=""):
    error = f"<uws:errorSummary><uws:message>{message}</uws:message></uws:errorSummary>" if message else ""
    return (f'<?xml version="1.0"?><uws:job xmlns:uws="http://www.ivoa.net/xml/UWS/v1.0">'
            f"<uws:phase>{phase}</uws:phase>{error}</uws:job>")


class _Answer(io.BytesIO):
    def __init__(self, text, url):
        super().__init__(text.encode())
        self.url = url

    def geturl(self):
        return self.url


def _serve(monkeypatch, answers, redirect=True):
    """urlopen hands out `answers` in turn after the submit; the last one repeats. The clock only moves in sleep."""
    calls, now = [], [0.0]
    left = list(answers)

    def submit(url, data=None, timeout=None):
        calls.append((url, data))
        if redirect:
            raise urllib.error.HTTPError(url, 303, "See Other", {"Location": JOB}, None)
        return _Answer(CSV, url)

    def fake(url, data=None, timeout=None):
        calls.append((url, data))
        if url == JOB + "/phase":
            return _Answer("", JOB)
        a = left.pop(0) if len(left) > 1 else left[0]
        if isinstance(a, Exception):
            raise a
        return _Answer(a, url)

    def sleep(seconds):
        now[0] += seconds

    monkeypatch.setattr(catalogues, "_submit", submit)
    monkeypatch.setattr(catalogues, "urlopen", fake)
    monkeypatch.setattr(catalogues, "time", types.SimpleNamespace(monotonic=lambda: now[0], sleep=sleep))
    return calls, now


def test_submits_polls_and_reads_the_result(monkeypatch):
    calls, now = _serve(monkeypatch, [_job("QUEUED"), _job("EXECUTING"), _job("COMPLETED"), CSV])
    assert catalogues._fetch_async("SELECT 1", poll=5, limit=100) == CSV
    assert parse_qs(calls[0][1].decode()) == {"QUERY": ["SELECT 1"], "LANG": ["ADQL"], "FORMAT": ["csv"],
                                              "PHASE": ["RUN"]}
    assert [u for u, _ in calls[1:]] == [JOB, JOB, JOB, JOB + "/results/result"]
    assert now[0] == 10


@pytest.mark.parametrize("phase, message, kind", [
    ("ERROR", "Job ran but timed out", TimeoutError),
    ("ABORTED", "", TimeoutError),
    ("ERROR", "unknown column", OSError),
    ("ARCHIVED", "", OSError),
])
def test_terminal_phases_that_failed(monkeypatch, phase, message, kind):
    _serve(monkeypatch, [_job(phase, message)])
    with pytest.raises(OSError) as e:
        catalogues._fetch_async("q", poll=5, limit=100)
    assert type(e.value) is kind
    assert phase in str(e.value) and message in str(e.value)


def test_time_limit_aborts_the_job(monkeypatch):
    calls, now = _serve(monkeypatch, [_job("EXECUTING")])
    with pytest.raises(catalogues.JobTimeout):
        catalogues._fetch_async("q", poll=5, limit=20)
    assert now[0] == 20
    assert calls[-1] == (JOB + "/phase", b"PHASE=ABORT")


def test_time_limit_is_outage_but_not_retried():
    e = catalogues.JobTimeout("t")
    assert scan.is_outage_error(e) and not scan.is_transient(e)


def _http(code):
    return urllib.error.HTTPError(JOB, code, "x", {}, None)


# what a single GET can go wrong with; the job itself is still fine
HICCUPS = [_http(503), _http(429), urllib.error.URLError("down"), TimeoutError("t"), ConnectionResetError("r"),
           http.client.RemoteDisconnected("gone"), http.client.IncompleteRead(b"x")]


@pytest.mark.parametrize("bad", HICCUPS + ["<html><br></html>", "<html></html>", _job("")])
def test_a_failed_status_get_is_repeated_on_the_same_job(monkeypatch, bad):
    calls, _ = _serve(monkeypatch, [bad, _job("COMPLETED"), CSV])
    assert catalogues._fetch_async("q", poll=5, limit=100) == CSV
    assert [u for u, _ in calls] == [catalogues.TAP_ASYNC, JOB, JOB, JOB + "/results/result"]


@pytest.mark.parametrize("bad", HICCUPS + ["", "<html>error</html>"])
def test_a_failed_result_get_is_repeated_on_the_same_job(monkeypatch, bad):
    calls, _ = _serve(monkeypatch, [_job("COMPLETED"), bad, CSV])
    assert catalogues._fetch_async("q", poll=5, limit=100) == CSV
    assert [u for u, _ in calls][2:] == [JOB + "/results/result"] * 2


@pytest.mark.parametrize("answers", [[_http(503)], ["<html></html>"], [_job("COMPLETED"), "<html>error</html>"]])
def test_gets_that_keep_failing_abort_the_job_at_the_limit(monkeypatch, answers):
    calls, now = _serve(monkeypatch, answers)
    with pytest.raises(catalogues.JobTimeout):
        catalogues._fetch_async("q", poll=5, limit=20)
    assert now[0] == 20
    assert calls[-1] == (JOB + "/phase", b"PHASE=ABORT")


def test_a_lasting_http_error_gives_up_at_once_and_aborts(monkeypatch):
    calls, now = _serve(monkeypatch, [_http(404)])
    with pytest.raises(urllib.error.HTTPError):
        catalogues._fetch_async("q", poll=5, limit=100)
    assert now[0] == 0
    assert calls[-1] == (JOB + "/phase", b"PHASE=ABORT")


def test_a_pending_job_is_started_once(monkeypatch):
    calls, _ = _serve(monkeypatch, [_job("PENDING"), _job("PENDING"), _job("COMPLETED"), CSV])
    assert catalogues._fetch_async("q", poll=5, limit=100) == CSV
    assert [c for c in calls if c[1] and c[0] != catalogues.TAP_ASYNC] == [(JOB + "/phase", b"PHASE=RUN")]


@pytest.mark.parametrize("bad", [ConnectionResetError("r"), http.client.RemoteDisconnected("gone"),
                                 http.client.IncompleteRead(b"x")])
def test_raw_errors_at_submit_are_retried_and_count_as_outage(monkeypatch, bad):
    def fake(*a, **k):
        raise bad

    monkeypatch.setattr(catalogues, "_submit", fake)
    with pytest.raises(urllib.error.URLError) as e:
        catalogues._fetch_async("q")
    assert scan.is_transient(e.value) and scan.is_outage_error(e.value)


def test_submit_without_a_job_url_is_an_error(monkeypatch):
    calls, _ = _serve(monkeypatch, [CSV], redirect=False)
    with pytest.raises(urllib.error.URLError, match="no job") as e:
        catalogues._fetch_async("q")
    assert scan.is_transient(e.value) and scan.is_outage_error(e.value)
    assert len(calls) == 1


@pytest.mark.parametrize("use_async", [False, True])
@pytest.mark.parametrize("body", ["Service unavailable\n", "ra,dec\n1,2\n", "ra,flux_vis_psf\n"])
def test_catalogue_rejects_an_answer_without_its_columns(monkeypatch, use_async, body):
    monkeypatch.setattr(catalogues, "_fetch", lambda q, **k: body)
    monkeypatch.setattr(catalogues, "_fetch_async", lambda q: body)
    with pytest.raises(ValueError, match="columns"):
        scan.catalogue(1.0, 2.0, 0.4, 3.0, use_async=use_async)


@pytest.mark.parametrize("use_async", [False, True])
def test_catalogue_picks_the_query_path(monkeypatch, use_async):
    seen = []
    text = "ra,dec,flux_vis_psf,spurious_flag,det_quality_flag,deblended_flag\n1,2,5,0,0,0\n"
    monkeypatch.setattr(catalogues, "_fetch", lambda q, **k: seen.append("sync") or text)
    monkeypatch.setattr(catalogues, "_fetch_async", lambda q: seen.append("async") or text)
    ra, *_ = scan.catalogue(1.0, 2.0, 0.4, 3.0, **({"use_async": True} if use_async else {}))
    assert len(ra) == 1 and seen == ["async" if use_async else "sync"]


@pytest.mark.parametrize("flag", [False, True])
def test_flag_reaches_collect_tile(monkeypatch, tmp_path, flag):
    seen = []
    monkeypatch.setattr(scan, "collect_tile", lambda *a, **k: seen.append(k) or (0, 0))
    tiles = tmp_path / "t.csv"
    tiles.write_text("T1,1.0,2.0,u\n")
    argv = ["scan_dr1.py", "collect", "--tiles", str(tiles), "--dir", str(tmp_path / "out")]
    monkeypatch.setattr(sys, "argv", argv + ["--async"] * flag)
    scan.main()
    assert seen == [{"flux_col": scan.FLUX_COL, **({"use_async": True} if flag else {})}]
