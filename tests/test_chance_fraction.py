"""scripts/chance_fraction.py: check values, cap, undefined case, interval, bad input, CLI (all offline)."""
import importlib.util
import json
import pathlib

import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "chance_fraction.py"
spec = importlib.util.spec_from_file_location("chance_fraction_t", PATH)
cf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cf)


@pytest.mark.parametrize("o,s,excess", [(183, 100, 0.454), (192, 100, 0.479)])
def test_check_values(o, s, excess):
    r = cf.chance_bin(o, s)
    assert r["excess"] == pytest.approx(excess, abs=5e-4)
    assert r["chance"] == pytest.approx(1 - excess, abs=5e-4)


def test_below_chance_is_all_chance():
    for o, s in ((50, 100), (100, 100)):
        r = cf.chance_bin(o, s)
        assert r["chance"] == 1.0 and r["excess"] == 0.0 and r["chance_hi"] == 1.0


def test_zero_observed_is_undefined():
    r = cf.chance_bin(0, 5.0)
    assert r["chance"] is None and r["excess"] is None and r["chance_lo"] is None and r["ratio"] is None


def test_zero_shuffled_is_no_chance():
    r = cf.chance_bin(10, 0.0)
    assert r["chance"] == 0.0 and r["excess"] == 1.0


def test_garwood_known_values():
    lo, hi = cf.garwood(0)
    assert lo == 0.0 and hi == pytest.approx(1.84, abs=0.01)
    lo, hi = cf.garwood(10)
    assert lo == pytest.approx(6.89, abs=0.02) and hi == pytest.approx(14.27, abs=0.02)


def test_interval_brackets_and_widens_with_n_shuffles():
    a = cf.chance_bin(313, 170.6)
    b = cf.chance_bin(313, 170.6, n_shuffles=200)
    assert a["chance_lo"] < a["chance"] < a["chance_hi"] < 1
    assert b["chance_lo"] < a["chance_lo"] and b["chance_hi"] > a["chance_hi"]
    assert b["excess_lo"] == pytest.approx(1 - b["chance_hi"])


def test_compute_and_mismatch():
    r = cf.compute(["a", "b"], [4, 127], [21.9, 101.5])
    assert [x["bin"] for x in r["bins"]] == ["a", "b"]
    assert r["bins"][0]["chance"] == 1.0
    with pytest.raises(ValueError):
        cf.compute(["a", "b", "c"], [4, 127], [21.9, 101.5])
    with pytest.raises(ValueError):
        cf.compute(["a", "b"], [4, 127], [21.9])


@pytest.mark.parametrize("obs,shuf,n", [([-1], [5.0], None), ([float("nan")], [5.0], None), ([2.5], [5.0], None),
                                        ([3], [-1.0], None), ([3], [float("inf")], None), ([], [], None),
                                        ([3], [5.0], 0)])
def test_bad_input_raises(obs, shuf, n):
    with pytest.raises(ValueError):
        cf.compute(["x"] * len(obs), obs, shuf, n)


def test_cli_json_and_table(capsys):
    args = ["--bins", "1-1.5,1.5-2", "--observed", "313,460", "--shuffled", "170.6,239.7"]
    assert cf.main(args + ["--json", "--n-shuffles", "200"]) == 0
    r = json.loads(capsys.readouterr().out)
    assert r["bins"][1]["excess"] == pytest.approx(1 - 239.7 / 460)
    assert cf.main(args) == 0
    out = capsys.readouterr().out
    assert "1.5-2" in out and "exact" in out


def test_cli_csv_and_errors(tmp_path, capsys):
    p = tmp_path / "c.csv"
    p.write_text("bin,observed,shuffled\n0.3-0.5,0,3\n1-1.5,313,170.6\n")
    assert cf.main(["--csv", str(p), "--json"]) == 0
    r = json.loads(capsys.readouterr().out)
    assert r["bins"][0]["chance"] is None and r["bins"][1]["chance"] < 1
    with pytest.raises(SystemExit):
        cf.main(["--bins", "a,b", "--observed", "1", "--shuffled", "1"])
    with pytest.raises(SystemExit):
        cf.main([])
