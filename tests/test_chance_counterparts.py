"""scripts/chance_counterparts.py: formula values, zero cases, saturation, CLI table, bad input (all offline)."""
import importlib.util
import math
import pathlib

import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "chance_counterparts.py"
spec = importlib.util.spec_from_file_location("chance_counterparts_t", PATH)
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)


def test_circle_area_5_arcsec():
    assert cc.circle_area_deg2(5) == pytest.approx(6.06e-6, rel=1e-3)


def test_expected_formula_known_value():
    assert cc.expected_chance(35302, 90, 5) == pytest.approx(35302 * 90 * math.pi * (5 / 3600) ** 2)
    assert cc.expected_chance(35302, 90, 5) == pytest.approx(19.3, abs=0.1)


@pytest.mark.parametrize("rho,expected", [(102, 21.8), (26.5, 5.7), (80, 17.1)])
def test_expected_other_catalogues_5_arcsec(rho, expected):
    assert cc.expected_chance(35302, rho, 5) == pytest.approx(expected, abs=0.1)


def test_erass1_10_arcsec_is_69():
    assert cc.expected_chance(35302, 80, 10) == pytest.approx(68.5, abs=0.5)


def test_scales_linearly_in_pairs_and_density_and_r_squared():
    base = cc.expected_chance(1000, 50, 3)
    assert cc.expected_chance(2000, 50, 3) == pytest.approx(2 * base)
    assert cc.expected_chance(1000, 100, 3) == pytest.approx(2 * base)
    assert cc.expected_chance(1000, 50, 6) == pytest.approx(4 * base)


def test_zero_density():
    assert cc.expected_chance(35302, 0, 5) == 0.0
    assert cc.pair_probability(0, 5) == 0.0


def test_zero_radius():
    assert cc.expected_chance(35302, 90, 0) == 0.0
    assert cc.pair_probability(90, 0) == 0.0


def test_zero_pairs():
    assert cc.expected_chance(0, 90, 5) == 0.0


def test_pair_probability_matches_small_x_limit():
    x = 90 * cc.circle_area_deg2(5)
    assert cc.pair_probability(90, 5) == pytest.approx(x, rel=1e-3)
    assert cc.pair_probability(90, 5) == pytest.approx(1 - math.exp(-x), rel=1e-9)


def test_large_radius_saturates_probability_but_not_count():
    # 1 deg radius, 100 per deg2: expected 314 sources in the circle, so p is 1 to double precision
    assert cc.pair_probability(100, 3600) == pytest.approx(1.0, abs=1e-12)
    assert cc.pair_probability(100, 3600) <= 1.0
    assert cc.expected_chance(10, 100, 3600) > 10


def test_probability_monotone_in_radius():
    ps = [cc.pair_probability(90, r) for r in (1, 2, 5, 10, 100, 1000)]
    assert ps == sorted(ps) and all(0 <= p <= 1 for p in ps)


@pytest.mark.parametrize("args", [(-1, 90, 5), (10, -90, 5), (10, 90, -5), (float("nan"), 90, 5),
                                  (10, float("inf"), 5)])
def test_rejects_bad_input(args):
    with pytest.raises(ValueError):
        cc.expected_chance(*args)


def test_parse_density():
    assert cc.parse_density("RACS-low=90") == ("RACS-low", 90.0)
    for bad in ("RACS", "=5", "x=abc"):
        with pytest.raises(ValueError):
            cc.parse_density(bad)


def test_compute_row_count_and_order():
    rows = cc.compute(100, [("a", 1.0), ("b", 2.0)], [1.0, 2.0, 3.0])
    assert len(rows) == 6
    assert [(r["name"], r["radius"]) for r in rows[:3]] == [("a", 1.0), ("a", 2.0), ("a", 3.0)]


def test_cli_default_table(capsys):
    assert cc.main([]) == 0
    out = capsys.readouterr().out
    for name in ("RACS-low", "RACS-mid", "eRASS1", "SUMSS"):
        assert name in out
    assert "35302" in out
    assert len(out.strip().splitlines()) == 2 + 4 * 4
    assert "19.3" in out
    assert "154.0" in out


def test_cli_custom_options_replace_defaults(capsys):
    assert cc.main(["--n-pairs", "1000", "--density", "X=10", "--density", "Y=20", "--radius", "5"]) == 0
    out = capsys.readouterr().out
    assert "X" in out and "Y" in out and "RACS" not in out
    assert len(out.strip().splitlines()) == 2 + 2


@pytest.mark.parametrize("argv", [["--n-pairs", "-1"], ["--radius", "-2"], ["--density", "X=-3"],
                                  ["--density", "bad"]])
def test_cli_rejects_negative_or_malformed(argv, capsys):
    with pytest.raises(SystemExit) as e:
        cc.main(argv)
    assert e.value.code == 2
