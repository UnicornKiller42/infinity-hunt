"""scripts/limit_marginal.py: fixed and marginalised 95% limits, edge case, bad input, CLI (all offline)."""
import importlib.util
import json
import pathlib

import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "limit_marginal.py"
spec = importlib.util.spec_from_file_location("limit_marginal_t", PATH)
lm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lm)


def test_n_up():
    assert lm.N_UP == pytest.approx(2.9957, abs=1e-4)


@pytest.mark.parametrize("c,expected", [(0.3, 0.083), (0.5, 0.050), (0.8, 0.031)])
def test_fixed_values(c, expected):
    assert lm.fixed_limit(120, c) == pytest.approx(expected, abs=5e-4)


def test_marginal_values():
    assert lm.marginal_x_up(0.3, 0.8) == pytest.approx(6.62, abs=5e-3)
    assert lm.marginal_limit(120, 0.3, 0.8) == pytest.approx(0.0552, abs=5e-5)


def test_equal_completeness_falls_back_to_fixed():
    assert lm.marginal_limit(120, 0.5, 0.5) == pytest.approx(lm.fixed_limit(120, 0.5))
    assert lm.marginal_x_up(0.4, 0.4) == pytest.approx(lm.N_UP / 0.4)


def test_nearly_equal_completeness_is_continuous():
    assert lm.marginal_x_up(0.5, 0.5001) == pytest.approx(lm.N_UP / 0.5, rel=1e-3)


@pytest.mark.parametrize("lo,hi", [(0.3, 0.8), (0.1, 0.9), (0.6, 0.7)])
def test_marginal_between_fixed_values(lo, hi):
    m = lm.marginal_limit(120, lo, hi)
    assert lm.fixed_limit(120, hi) < m < lm.fixed_limit(120, lo)


@pytest.mark.parametrize("area,lo,hi", [(0, 0.3, 0.8), (-5, 0.3, 0.8), (120, 0.0, 0.8), (120, 0.8, 0.3),
                                        (120, 0.3, 1.5), (120, -0.1, 0.5), (float("nan"), 0.3, 0.8)])
def test_bad_input_raises(area, lo, hi):
    with pytest.raises(ValueError):
        lm.marginal_limit(area, lo, hi)
    with pytest.raises(ValueError):
        lm.compute(area, lo, hi)


def test_fixed_bad_input_raises():
    with pytest.raises(ValueError):
        lm.fixed_limit(120, 0)


def test_likelihood_at_zero_is_one():
    import numpy as np
    assert lm.likelihood(np.array([0.0]), 0.3, 0.8)[0] == 1.0


def test_cli_table(capsys):
    assert lm.main([]) == 0
    out = capsys.readouterr().out
    assert "marginalised" in out and "0.0552" in out and "0.0832" in out


def test_cli_json(capsys):
    assert lm.main(["--json", "--area", "120"]) == 0
    r = json.loads(capsys.readouterr().out)
    assert r["marginal"]["rate"] == pytest.approx(0.0552, abs=5e-5)


def test_cli_bad_input_exits():
    with pytest.raises(SystemExit):
        lm.main(["--c-lo", "0.9", "--c-hi", "0.2"])
