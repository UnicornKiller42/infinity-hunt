import importlib.util
import pathlib
import types
import urllib.error

import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "scan_dr1.py"
spec = importlib.util.spec_from_file_location("scan_dr1", PATH)
scan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scan)


def _http(code):
    return urllib.error.HTTPError("u", code, "x", {}, None)


def _setup(monkeypatch, tmp_path, outcomes, retries=3):
    """collect_tile returns/raises the given outcomes in turn; waits are recorded, never slept."""
    calls, waits = [], []
    it = iter(outcomes)

    def fake(*a, **k):
        calls.append(a[0])
        o = next(it)
        if isinstance(o, Exception):
            raise o
        return o

    monkeypatch.setattr(scan, "collect_tile", fake)
    monkeypatch.setattr(scan, "_sleep", waits.append)
    tiles = tmp_path / "t.csv"
    tiles.write_text("T1,1.0,2.0,u\n")
    a = types.SimpleNamespace(tiles=str(tiles), dir=str(tmp_path / "out"), max_tiles=10,
                              shard=0, shards=1, flux_col=scan.FLUX_COL, retries=retries)
    return a, calls, waits


def test_success_first_time_has_no_suffix(monkeypatch, tmp_path, capsys):
    a, calls, waits = _setup(monkeypatch, tmp_path, [(2, 12)])
    scan.cmd_collect(a)
    assert capsys.readouterr().out == "1/1 T1: 2 pairs, 12 backgrounds\n"
    assert len(calls) == 1 and waits == []


def test_503_then_success(monkeypatch, tmp_path, capsys):
    a, calls, waits = _setup(monkeypatch, tmp_path, [_http(503), _http(503), (2, 12)])
    scan.cmd_collect(a)
    out = capsys.readouterr().out.splitlines()
    assert out[-1] == "1/1 T1: 2 pairs, 12 backgrounds after 2 retries"
    assert len(calls) == 3 and waits == [5, 20]


def test_gives_up_after_three_retries(monkeypatch, tmp_path, capsys):
    a, calls, waits = _setup(monkeypatch, tmp_path, [_http(503)] * 4)
    with pytest.raises(SystemExit):
        scan.cmd_collect(a)
    out = capsys.readouterr().out.splitlines()
    assert out[-2].startswith("1/1 T1: failed HTTPError") and "503" in out[-2]
    assert len(calls) == 4 and waits == [5, 20, 60]


@pytest.mark.parametrize("err", [_http(429), _http(500), _http(502), _http(504),
                                 urllib.error.URLError("timed out"), TimeoutError("t")])
def test_transient_errors_are_retried(monkeypatch, tmp_path, err):
    a, calls, waits = _setup(monkeypatch, tmp_path, [err, (0, 0)])
    scan.cmd_collect(a)
    assert len(calls) == 2 and waits == [5]


@pytest.mark.parametrize("err", [ValueError("bad"), _http(404), _http(403), KeyError("k")])
def test_other_errors_are_not_retried(monkeypatch, tmp_path, capsys, err):
    a, calls, waits = _setup(monkeypatch, tmp_path, [err, (0, 0)])
    with pytest.raises(SystemExit):
        scan.cmd_collect(a)
    assert len(calls) == 1 and waits == []
    assert "failed" in capsys.readouterr().out


def test_retries_zero_is_the_old_behaviour(monkeypatch, tmp_path, capsys):
    a, calls, waits = _setup(monkeypatch, tmp_path, [_http(503), (1, 1)], retries=0)
    with pytest.raises(SystemExit):
        scan.cmd_collect(a)
    assert len(calls) == 1 and waits == []
    assert capsys.readouterr().out.splitlines()[0] == "1/1 T1: failed HTTPError HTTP Error 503: x"


def test_cli_default_is_three():
    import sys
    old = sys.argv
    try:
        sys.argv = ["scan_dr1.py", "collect", "--tiles", "t", "--dir", "d"]
        seen = {}
        monkey = scan.cmd_collect
        scan.cmd_collect = lambda a: seen.setdefault("r", a.retries)
        try:
            scan.main()
        finally:
            scan.cmd_collect = monkey
    finally:
        sys.argv = old
    assert seen["r"] == 3


def _many(monkeypatch, tmp_path, outcomes, ids):
    a, calls, waits = _setup(monkeypatch, tmp_path, outcomes, retries=0)
    pathlib.Path(a.tiles).write_text("".join(f"{i},1.0,2.0,u\n" for i in ids))
    return a, calls


def _requests_http(code):
    import requests

    response = requests.Response()
    response.status_code = code
    return requests.HTTPError("x", response=response)


IDS = ["T1", "T2", "T3", "T4", "T5"]


@pytest.mark.parametrize("make", [_http, _requests_http])
def test_stops_after_three_server_errors_in_a_row(monkeypatch, tmp_path, capsys, make):
    a, calls = _many(monkeypatch, tmp_path, [make(502), make(503), make(500), (1, 1), (1, 1)], IDS)
    with pytest.raises(SystemExit) as e:
        scan.cmd_collect(a)
    assert e.value.code == 1
    assert calls == ["T1", "T2", "T3"]
    out = capsys.readouterr().out
    assert "stopping: 3 tiles in a row failed with a server or connection error" in out
    assert "2 tiles not tried" in out


@pytest.mark.parametrize("between", [(1, 1), ValueError("bad"), _http(404)])
def test_another_outcome_restarts_the_count(monkeypatch, tmp_path, capsys, between):
    a, calls = _many(monkeypatch, tmp_path, [_http(502), _http(502), between, _http(502), _http(502)], IDS)
    with pytest.raises(SystemExit):
        scan.cmd_collect(a)
    assert calls == IDS
    assert "stopping" not in capsys.readouterr().out


def test_rerun_after_an_early_stop_skips_finished_tiles(monkeypatch, tmp_path, capsys):
    a, calls = _many(monkeypatch, tmp_path, [_http(502)] * 3, IDS)
    done = pathlib.Path(a.dir) / "T1.npz"
    done.parent.mkdir()
    scan.np.savez(done, flux_col=scan.np.array(scan.FLUX_COL))
    ids = IDS + ["T6"]
    pathlib.Path(a.tiles).write_text("".join(f"{i},1.0,2.0,u\n" for i in ids))
    with pytest.raises(SystemExit):
        scan.cmd_collect(a)
    assert calls == ["T2", "T3", "T4"] and done.exists()
    assert "2 tiles not tried" in capsys.readouterr().out


def test_existing_tiles_restart_the_count(monkeypatch, tmp_path, capsys):
    # on a rerun only failed and untried tiles are fetched, so failures far apart must not add up
    a, calls = _many(monkeypatch, tmp_path, [_http(502)] * 3 + [(1, 1)], [])
    ids = ["F1", "D1", "F2", "D2", "F3", "NEW"]
    pathlib.Path(a.tiles).write_text("".join(f"{i},1.0,2.0,u\n" for i in ids))
    pathlib.Path(a.dir).mkdir()
    for i in ("D1", "D2"):
        scan.np.savez(pathlib.Path(a.dir) / f"{i}.npz", flux_col=scan.np.array(scan.FLUX_COL))
    with pytest.raises(SystemExit):
        scan.cmd_collect(a)
    assert calls == ["F1", "F2", "F3", "NEW"]
    assert "stopping" not in capsys.readouterr().out


def _outage(name):
    import requests

    return {"url": urllib.error.URLError("down"), "timeout": TimeoutError("t"),
            "requests-connection": requests.ConnectionError("c"), "requests-timeout": requests.Timeout("t")}[name]


@pytest.mark.parametrize("name", ["url", "timeout", "requests-connection", "requests-timeout"])
def test_stops_after_three_connection_failures_in_a_row(monkeypatch, tmp_path, capsys, name):
    a, calls = _many(monkeypatch, tmp_path, [_outage(name)] * 3 + [(1, 1), (1, 1)], IDS)
    with pytest.raises(SystemExit):
        scan.cmd_collect(a)
    assert calls == ["T1", "T2", "T3"]
    assert "stopping: 3 tiles in a row failed with a server or connection error" in capsys.readouterr().out
