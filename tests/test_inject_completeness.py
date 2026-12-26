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


def test_classes_two_merged_lost_shredded():
    img, (c1, c2) = ic.plant_pair(noise(5), 15, 1.0, 30, 0.3)
    assert ic.classify_outcome(img, c1, c2) == "two"
    img, (c1, c2) = ic.plant_pair(noise(6), 0.0, 1.0, 30, 0.0)
    assert ic.classify_outcome(img, c1, c2) == "merged"
    assert ic.classify_outcome(noise(7), (30, 30), (34, 30)) == "lost"
    img = noise(8)
    for x in (29, 32, 35):                  # three peaks, none within 1.5 px of either core
        img = img + ic.gaussian_core(img.shape, x, 32, 30, 0.8)
    assert ic.classify_outcome(img, (26, 32), (38, 32)) == "shredded"


def three_peaks(xs, seed=8):
    img = noise(seed)
    for x in xs:
        img = img + ic.gaussian_core(img.shape, x, 32, 30, 0.8)
    return img


def test_third_peak_does_not_undo_a_split_pair():
    img = three_peaks((26, 32, 38))         # both cores have their own peak, plus one in between
    assert ic.peaks_near_system(img, (26, 32), (38, 32)) == 3
    assert ic.classify_outcome(img, (26, 32), (38, 32)) == "two"


def test_shredded_when_only_one_core_is_matched():
    img = three_peaks((26, 31, 34))
    assert ic.peaks_near_system(img, (26, 32), (38, 32)) == 3
    assert ic.classify_outcome(img, (26, 32), (38, 32)) == "shredded"


def test_rows_have_class_column_and_shares_sum_to_one():
    rows = ic.run_trials(ic.synthetic_cutouts(6), np.array([0.5, 1.8]), np.array([1.0, 2.5]), 25, 3)
    assert rows.shape[1] == 4 and set(rows[:, 3]) <= {0, 1, 2, 3}
    shares = ic.class_table(rows)
    ok = ~np.isnan(shares[..., 0])
    assert np.allclose(shares[ok].sum(axis=-1), 1)


def test_ring_adds_requested_flux_on_ring():
    base = np.zeros((64, 64))
    out = ic.add_ring(base, (32, 32), 8, 100.0)
    assert abs(out.sum() - 100.0) < 1e-6
    assert out[32, 40] > out[32, 32] and out[32, 40] > out[32, 46]


def test_rings_option_changes_image_and_runs():
    rows = ic.run_trials(ic.synthetic_cutouts(4), np.array([1.5]), np.array([1.0]), 25, 2, rings=True)
    assert rows.shape == (8, 4)


def test_control_on_pure_noise_has_few_chance_matches():
    ctl = ic.run_control(ic.synthetic_cutouts(20), np.array([0.5, 1.5]), np.array([1.0]), 5)
    assert ctl["n"] == 100 and ctl["any_match"] < 0.2 and ctl["two"] <= ctl["any_match"]
    assert abs(sum(ctl["classes"].values()) - 1) < 1e-9


def test_cli_prints_radius_rings_and_control(capsys):
    ic.main(["--synthetic", "4", "--trials", "2", "--rings", "--match-px", "2"])
    out = capsys.readouterr().out
    assert "matching radius 2 px" in out and "rings on" in out and "control" in out and "shares" in out


def test_grid_values_on_bin_edges_land_in_upper_bin():
    seps, ratios = np.round(np.linspace(0.3, 2.0, 18), 6), np.round(np.linspace(1, 3, 9), 6)
    for grid, edges in ((seps, ic.SEP_BINS), (ratios, ic.RATIO_BINS)):
        for i, e in enumerate(edges[:-1]):
            assert e in grid
            col = np.array([e])
            rows = np.column_stack([col, col, np.zeros(1), np.zeros(1)])
            other = ic.RATIO_BINS[0] if grid is seps else ic.SEP_BINS[0]
            rows[:, 1 if grid is seps else 0] = other
            nsep, nrat = len(ic.SEP_BINS) - 1, len(ic.RATIO_BINS) - 1
            hit = [(a, b) for a in range(nsep) for b in range(nrat)
                   if ic.in_cell(rows, ic.SEP_BINS, ic.RATIO_BINS, a, b)[0]]
            assert len(hit) == 1 and hit[0][0 if grid is seps else 1] == i


def test_plant_ring_cropped_keeps_surface_brightness():
    class FixedRng:  # uniform(lo, hi) -> midpoint, so radius and flux are deterministic
        def uniform(self, lo, hi):
            return (lo + hi) / 2

    c1, c2 = (-2.0, 32.0), (6.0, 32.0)  # midpoint (2, 32), radius 8: most of the left side is outside
    kw = dict(ratio=1.0, peak_snr=20.0, noise=1.0, rng=FixedRng())
    cropped = ic.plant_ring(np.zeros((64, 64)), c1, c2, **kw).sum()
    full = ic.plant_ring(np.zeros((64, 64)), (28.0, 32.0), (36.0, 32.0), **kw).sum()
    assert 0.5 < cropped / full < 0.8
