import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "inject_completeness.py"
_s = importlib.util.spec_from_file_location("inject_completeness", _p)
ic = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ic)


def noise(seed=0):
    return np.random.default_rng(seed).normal(0, 1, (64, 64))


def test_robust_sigma_ignores_bright_source():
    img = noise()
    img[30:33, 30:33] += 1000
    assert 0.9 < ic.robust_sigma(img) < 1.1


def test_pure_noise_has_few_peaks():
    assert ic.find_peaks(noise(1))[0].size <= 2


def test_wide_bright_pair_recovered():
    img, (c1, c2) = ic.plant_pair(noise(2), 15, 1.0, 30, 0.3)
    assert ic.recovered_as_two(img, c1, c2)


def test_single_blob_is_not_two():
    img, (c1, c2) = ic.plant_pair(noise(3), 0.0, 1.0, 30, 0.0)
    assert not ic.recovered_as_two(img, c1, c2)


def test_faint_pair_not_recovered():
    img, (c1, c2) = ic.plant_pair(noise(4), 15, 1.0, 1.0, 0.3)
    assert not ic.recovered_as_two(img, c1, c2)


def test_recovery_falls_with_separation_and_table_shape():
    rows = ic.run_trials(ic.synthetic_cutouts(20), np.array([0.35, 1.8]), np.array([1.0, 2.5]), 25, 5)
    frac, count = ic.recovery_table(rows)
    assert frac.shape == count.shape == (4, 3) and count.sum() == len(rows) == 100
    assert np.nanmean(frac[-1]) > np.nanmean(frac[0])
    assert "sep" in ic.format_table(frac, count)


def test_usable_rejects_empty_edge():
    assert not ic.usable(np.zeros((8, 8))) and ic.usable(noise())


def test_cli_synthetic(capsys):
    ic.main(["--synthetic", "5", "--trials", "2"])
    assert "planted pairs" in capsys.readouterr().out
