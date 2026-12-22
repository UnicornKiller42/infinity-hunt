"""scan_dr1.is_transient and collect_with_retry: which errors are retried, how often, what is returned (offline)."""
import importlib.util
import pathlib
import urllib.error

import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "scan_dr1.py"
spec = importlib.util.spec_from_file_location("scan_dr1_t", PATH)
sd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sd)


def http(code):
    return urllib.error.HTTPError("http://x", code, "msg", {}, None)


@pytest.mark.parametrize("code", [429, 500, 502, 503, 504])
def test_transient_http_codes(code):
    assert sd.is_transient(http(code))


@pytest.mark.parametrize("code", [400, 401, 403, 404])
def test_permanent_http_codes(code):
    assert not sd.is_transient(http(code))


def test_network_and_timeout_errors_are_transient_other_errors_not():
    assert sd.is_transient(urllib.error.URLError("down"))
    assert sd.is_transient(TimeoutError())
    assert not sd.is_transient(ValueError("bad"))


def make_collect(monkeypatch, errors):
    calls = []

    def fake(*a, **k):
        calls.append((a, k))
        if errors:
            raise errors.pop(0)
        return 7, 3

    monkeypatch.setattr(sd, "collect_tile", fake)
    return calls


def test_success_first_try_returns_zero_retries(monkeypatch):
    calls = make_collect(monkeypatch, [])
    assert sd.collect_with_retry((("t", 1.0), {"min_flux": 3.0}), wait=lambda s: None) == (7, 3, 0)
    assert calls == [(("t", 1.0), {"min_flux": 3.0})]


def test_retries_transient_then_succeeds_with_waits_and_callback(monkeypatch):
    first, second = http(503), TimeoutError()
    make_collect(monkeypatch, [first, second])
    waits, seen = [], []
    out = sd.collect_with_retry((("t",), {}), waits=(1, 2, 3), wait=waits.append,
                                on_retry=lambda n, w, e: seen.append((n, w, e)))
    assert out == (7, 3, 2)
    assert waits == [1, 2] and seen == [(1, 1, first), (2, 2, second)]  # the error passed on is the one just raised


def test_gives_up_after_retries_and_raises_last_error(monkeypatch):
    calls = make_collect(monkeypatch, [http(500)] * 10)
    with pytest.raises(urllib.error.HTTPError):
        sd.collect_with_retry((("t",), {}), retries=2, wait=lambda s: None)
    assert len(calls) == 3


def test_permanent_error_is_not_retried(monkeypatch):
    calls = make_collect(monkeypatch, [http(404)])
    with pytest.raises(urllib.error.HTTPError):
        sd.collect_with_retry((("t",), {}), wait=lambda s: None)
    assert len(calls) == 1


def test_wait_list_is_reused_for_the_last_entry(monkeypatch):
    make_collect(monkeypatch, [TimeoutError()] * 3)
    waits = []
    sd.collect_with_retry((("t",), {}), retries=3, waits=(5,), wait=waits.append)
    assert waits == [5, 5, 5]
