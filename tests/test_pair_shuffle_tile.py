"""pair_shuffle.shuffle_tile and summary: record layout, determinism, floors, and the no-pairs case (offline)."""
import importlib.util
import pathlib

import numpy as np
import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "pair_shuffle.py"
spec = importlib.util.spec_from_file_location("pair_shuffle_t", PATH)
ps = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ps)

RA0, DEC0 = 150.0, 2.0


def catalogue(n=60, seed=1):
    rng = np.random.default_rng(seed)
    ra, dec = ps.random_positions(n, RA0, DEC0, ps.RADIUS, rng)
    flux = rng.uniform(2.0, 20.0, n)
    return ra, dec, flux


def test_one_record_per_floor_with_expected_fields():
    ra, dec, flux = catalogue()
    recs = ps.shuffle_tile(ra, dec, flux, RA0, DEC0, [3, 10], 5, np.random.default_rng(0))
    assert [r["floor"] for r in recs] == [3, 10]
    for r in recs:
        assert len(r["obs"]) == len(r["mean"]) == len(r["sd"]) == len(ps.BINS)
        assert all(m >= 0 for m in r["mean"]) and all(s >= 0 for s in r["sd"])
        assert r["nsrc"] == int((flux >= r["floor"]).sum())
        assert abs(r["dens"] - r["nsrc"] / ps.cone_area_deg2(ps.RADIUS)) < 1e-9
    assert recs[1]["nsrc"] <= recs[0]["nsrc"]


def test_same_rng_seed_gives_same_result():
    ra, dec, flux = catalogue()
    a = ps.shuffle_tile(ra, dec, flux, RA0, DEC0, [3], 6, np.random.default_rng(5))
    b = ps.shuffle_tile(ra, dec, flux, RA0, DEC0, [3], 6, np.random.default_rng(5))
    assert a == b


def test_different_rng_seed_changes_the_shuffled_counts():
    # dense catalogue so that shuffled pairs exist and the counts can differ between seeds
    ra, dec, flux = catalogue(3000)
    a = ps.shuffle_tile(ra, dec, flux, RA0, DEC0, [3], 6, np.random.default_rng(0))[0]
    b = ps.shuffle_tile(ra, dec, flux, RA0, DEC0, [3], 6, np.random.default_rng(1))[0]
    assert a["obs"] == b["obs"]  # the observed catalogue does not depend on the rng
    assert a["mean"] != b["mean"]


def test_mean_and_sd_are_positive_and_exact_for_a_dense_catalogue():
    ra, dec, flux = catalogue(3000)
    rec = ps.shuffle_tile(ra, dec, flux, RA0, DEC0, [3], 6, np.random.default_rng(0))[0]
    # values for seed 0, recorded from the current code; means are multiples of 1/6 because of 6 shuffles
    assert rec["mean"] == pytest.approx([1 / 3, 4 / 3, 7 / 3, 25 / 6])
    assert rec["sd"] == pytest.approx([0.4714045207910317, 0.47140452079103173, 1.4907119849998598, 1.0671873729054748])
    assert sum(rec["mean"]) > 0 and all(s >= 0 for s in rec["sd"])


def test_observed_pair_is_counted_and_shuffle_does_not_copy_it():
    ra, dec, flux = catalogue(30)
    # add one clear pair 0.8 arcsec apart with equal flux
    ra = np.append(ra, [RA0, RA0 + 0.8 / 3600 / np.cos(np.radians(DEC0))])
    dec = np.append(dec, [DEC0, DEC0])
    flux = np.append(flux, [8.0, 8.0])
    rec = ps.shuffle_tile(ra, dec, flux, RA0, DEC0, [3], 10, np.random.default_rng(2))[0]
    assert rec["obs"][1] >= 1  # the 0.5-1.0 arcsec bin
    assert sum(rec["mean"]) < sum(rec["obs"])  # 30 random sources in 0.5 deg2 almost never pair up


def test_floor_above_all_fluxes_gives_zeros():
    ra, dec, flux = catalogue(20)
    rec = ps.shuffle_tile(ra, dec, flux, RA0, DEC0, [1000], 3, np.random.default_rng(0))[0]
    assert rec["nsrc"] == 0 and rec["obs"] == [0] * len(ps.BINS)
    assert rec["mean"] == [0.0] * len(ps.BINS) and rec["sd"] == [0.0] * len(ps.BINS)


def test_summary_lists_every_floor_and_bin_and_handles_zero_mean():
    ra, dec, flux = catalogue(20)
    recs = ps.shuffle_tile(ra, dec, flux, RA0, DEC0, [3, 5], 3, np.random.default_rng(0))
    text = ps.summary(recs, [3, 5])
    assert "floor 3 uJy" in text and "floor 5 uJy" in text
    assert text.count("arcsec:") == 2 * len(ps.BINS)
    zero = [dict(floor=3, nsrc=0, dens=0.0, obs=[0] * 4, mean=[0.0] * 4, sd=[0.0] * 4)]
    row = ps.summary(zero, [3]).split("\n")[1]
    assert row == "  0.3-0.5 arcsec:      0 /       0.0   ratio nan"
