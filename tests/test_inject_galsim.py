import importlib.util
import pathlib
import sys

import numpy as np
import pytest

_p = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "inject_galsim.py"
_s = importlib.util.spec_from_file_location("inject_galsim", _p)
ig = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ig)


def noise(seed=0):
    return np.random.default_rng(seed).normal(0, 1, (64, 64))


# pure helpers, these always run (no galsim needed)

def test_module_imports_without_galsim_and_reuses_ic():
    assert ig.ic.CLASSES == ("two", "merged", "shredded", "lost")
    assert ig.DEFAULT_PSF_FWHM == 0.14
    # the module really reuses inject_completeness: same function objects, same module, not copies
    assert ig.ic.__name__ == "inject_completeness" and ig.ic.classify_outcome is sys.modules["inject_completeness"].classify_outcome
    assert ig.PIX_ARCSEC == ig.ic.PIX_ARCSEC and ig.RATIO_BINS is ig.ic.RATIO_BINS
    for name in ("find_peaks", "recovered_as_two", "peaks_near_system", "format_table", "run_control", "random_system"):
        assert callable(getattr(ig.ic, name))


def test_default_psf_fwhm_is_arcsec_not_pixels():
    # DEFAULT_PSF_FWHM is in arcsec: render_core hands it to galsim.Gaussian(fwhm=...) next to a scale in arcsec per pixel.
    # 0.14 arcsec is 1.4 px at 0.1 arcsec per pixel; read as pixels it would be 0.014 arcsec, far too sharp.
    assert ig.PIX_ARCSEC == 0.1
    assert abs(ig.DEFAULT_PSF_FWHM / ig.PIX_ARCSEC - 1.4) < 1e-9
    assert 0.1 <= ig.DEFAULT_PSF_FWHM <= 0.25


def test_module_imports_with_galsim_blocked():
    # sys.modules["galsim"] = None makes `import galsim` raise ImportError, so this really exercises the no-galsim path
    saved = sys.modules.get("galsim", "absent")
    sys.modules["galsim"] = None
    try:
        spec = importlib.util.spec_from_file_location("inject_galsim_nogalsim", _p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)   # must not raise: galsim is imported lazily
        assert mod.ic is ig.ic and mod.ic.classify_outcome is ig.ic.classify_outcome
        assert mod.ic.find_peaks is ig.ic.find_peaks and mod.ic.format_table is ig.ic.format_table
        assert mod.PIX_ARCSEC == mod.ic.PIX_ARCSEC
        with pytest.raises(ImportError):
            import galsim  # noqa: F401
    finally:
        if saved == "absent":
            sys.modules.pop("galsim", None)
        else:
            sys.modules["galsim"] = saved


def test_core_params_in_range():
    rng = np.random.default_rng(0)
    for _ in range(50):
        for n, hlr in ig.draw_core_params(rng):
            assert n in (1, 2, 4) and 0.1 <= hlr <= 0.5


def test_core_centres_separation_and_midpoint():
    c1, c2 = ig.core_centres(12.0, 0.7, (32.0, 32.0))
    assert np.isclose(np.hypot(c1[0] - c2[0], c1[1] - c2[1]), 12.0)
    assert np.allclose(((c1[0] + c2[0]) / 2, (c1[1] + c2[1]) / 2), (32, 32))


def test_sep_grid_covers_literature_range():
    assert ig.SEP_GRID[0] == 0.2 and np.isclose(ig.SEP_GRID[-1], 4.0)
    assert ig.SEP_BINS[0] == 0.2 and ig.SEP_BINS[-1] == 4.0


def test_sep_grid_edges_fall_in_bin_with_that_lower_edge():
    edges = ig.SEP_BINS
    for v in ig.SEP_GRID:
        a = int(np.searchsorted(edges, v, side="right") - 1)      # bin as used by recovery_including_fragments
        a = min(a, len(edges) - 2)
        rows = np.array([[v, 1, 1, 0]], float)
        res = ig.recovery_including_fragments(rows, edges)
        assert [i for i, r in enumerate(res) if r[2] == 1] == [a]
        if v in edges[:-1]:
            assert edges[a] == v, v
    assert 2.0 in set(ig.SEP_GRID) and 3.0 in set(ig.SEP_GRID)       # exact floats, not 1.9999999
    res = ig.recovery_including_fragments(np.array([[2.0, 1, 1, 0]], float), ig.SEP_BINS)
    assert [r[2] for r in res] == [0, 0, 0, 0, 1, 0]                  # the 2.0-3.0 bin


def test_ring_adds_flux_around_core():
    out = ig.plant_core_ring(np.zeros((64, 64)), (32, 32), 100.0, 0.3, np.random.default_rng(1))
    assert 10 <= out.sum() <= 60 + 1e-6


def _flux_in_image_expected(shape, centre, radius, sigma):
    """Fraction of an analytic Gaussian ring that lies inside the image, from a big padded grid."""
    pad = 200
    yy, xx = np.mgrid[-pad : shape[0] + pad, -pad : shape[1] + pad]
    r = np.hypot(xx - centre[0], yy - centre[1])
    ring = np.exp(-0.5 * ((r - radius) / sigma) ** 2)
    return ring[pad : pad + shape[0], pad : pad + shape[1]].sum() / ring.sum()


def test_cropped_ring_does_not_get_brighter():
    flux, sigma = 100.0, ig.ic.RING_WIDTH_PX
    full = ig.add_ring_cropped(np.zeros((64, 64)), (32, 32), 10.0, flux).sum()
    assert np.isclose(full, flux, rtol=0.02)                          # uncropped: full flux
    cropped = ig.add_ring_cropped(np.zeros((64, 64)), (12, 32), 30.0, flux).sum()
    frac = _flux_in_image_expected((64, 64), (12, 32), 30.0, sigma)
    assert 0.2 < frac < 0.7                                           # genuinely cropped
    assert np.isclose(cropped, flux * frac, rtol=0.03)
    # the old normalisation would put (almost) all of the nominal flux into the image
    old = ig.ic.add_ring(np.zeros((64, 64)), (12, 32), 30.0, flux).sum()
    assert np.isclose(old, flux) and cropped < 0.75 * old
    # per-pixel surface brightness at a given radius is the same cropped or not
    a = ig.add_ring_cropped(np.zeros((64, 64)), (32, 32), 10.0, flux)[32, 42] / flux * 2 * np.pi * 10.0
    b = ig.add_ring_cropped(np.zeros((64, 64)), (12, 32), 30.0, flux)[32, 42] / flux * 2 * np.pi * 30.0
    assert np.isclose(a, b, rtol=1e-6)


def test_ring_uses_core_index_not_identity(monkeypatch):
    pytest.importorskip("galsim")
    seen = []
    monkeypatch.setattr(ig, "plant_core_ring", lambda out, c, f, hlr, rng: (seen.append((c, f, hlr)), out)[1])
    # identical params for both cores and a zero separation make c1 == c2 by value; index logic must still give both
    _, (c1, c2), (f1, f2) = ig.plant_galsim_pair(noise(4), 0.0, 2.0, 30, 0.0, params=((1, 0.2), (2, 0.4)),
                                                 ring_rng=np.random.default_rng(0))
    assert [h for _, _, h in seen] == [0.2, 0.4] and [f for _, f, _ in seen] == [f1, f2]


def test_shredded_uses_base_reach_not_scaled_radius():
    img = noise(5)
    c1, c2 = (22.0, 32.0), (42.0, 32.0)
    # one blob between the cores and two unrelated sources 25 px away: inside a 15 px-scaled reach (10 + 30),
    # outside the base one (10 + 3). No peak matches either core.
    for x, y in ((32, 32), (32, 57), (32, 7)):
        img = img + ig.ic.gaussian_core(img.shape, x, y, 30, 0.8)
    assert ig.classify_outcome_two_reach(img, c1, c2, 1.5, 1.5) == "merged"
    assert ig.classify_outcome_two_reach(img, c1, c2, 1.5, 15.0) == "merged"   # frac>0 must not turn this into shredded
    assert ig.ic.classify_outcome(img, c1, c2, 15.0) == "shredded"            # one wide radius for both would do so


def test_two_reach_counts_a_split_pair_with_a_third_peak():
    img = noise(8)
    for x in (26, 32, 38):
        img = img + ig.ic.gaussian_core(img.shape, x, 32, 30, 0.8)
    assert ig.classify_outcome_two_reach(img, (26, 32), (38, 32), 1.5, 1.5) == "two"


def test_two_reach_wider_match_radius_applies_before_shredded():
    img = noise(8)
    for x in (28, 32, 36):                  # outer peaks are 2 px from the cores
        img = img + ig.ic.gaussian_core(img.shape, x, 32, 30, 0.8)
    assert ig.classify_outcome_two_reach(img, (26, 32), (38, 32), 1.5, 1.5) == "shredded"
    assert ig.classify_outcome_two_reach(img, (26, 32), (38, 32), 1.5, 3.0) == "two"


def run_main_on_rows(monkeypatch, capsys, sep_and_recovered):
    """Run main() on fixed trial rows, so that the printed summary can be checked without GalSim."""
    rows = np.array([(s, 1.0, k, 0 if k else 1) for s, k in sep_and_recovered], float)

    def fake_trials(*args, **kwargs):
        args[10].extend((1.0, 1.5, (0, 0), (1, 1), (0.2, 0.2), (1, 1), 1.0) for _ in rows)   # args[10] is extras
        return rows

    monkeypatch.setattr(ig, "need_galsim", lambda: None)
    monkeypatch.setattr(ig, "run_trials_galsim", fake_trials)
    ig.main(["--synthetic", "1", "--trials", "1"])
    return capsys.readouterr().out


def test_summary_states_both_separation_ranges(monkeypatch, capsys):
    out = run_main_on_rows(monkeypatch, capsys, [(0.2, 0), (0.4, 1), (2.0, 1), (2.2, 0), (4.0, 0)])
    assert "overall recovered 0.40 (separations 0.2 to 4 arcsec)" in out
    assert "recovered at separations 0.3 to 2 arcsec: 1.00 (2 pairs)" in out


def test_summary_with_no_pair_between_0p3_and_2_arcsec(monkeypatch, capsys):
    out = run_main_on_rows(monkeypatch, capsys, [(0.2, 1), (3.0, 0)])
    assert "recovered at separations 0.3 to 2 arcsec: - (0 pairs)" in out


def test_missing_galsim_gives_clear_message(monkeypatch):
    monkeypatch.setitem(sys.modules, "galsim", None)   # makes "import galsim" raise ImportError
    with pytest.raises(ImportError, match="ih-galsim-venv"):
        ig.need_galsim()


def test_effective_match_px_default_unchanged_and_scaled():
    assert ig.effective_match_px(1.5, 0.4, 0.5) == 1.5
    assert ig.effective_match_px(1.5, 0.4, 0.5, 0.0) == 1.5
    assert np.isclose(ig.effective_match_px(1.5, 0.4, 0.5, 1.0), 9.0)      # 0.9 arcsec / 0.1
    assert ig.effective_match_px(1.5, 0.1, 0.1, 0.5) == 1.5                # floor is the pixel radius


def test_scaled_separation_matches_literature_range():
    assert np.isclose(ig.scaled_separation(0.5, 0.1, 0.1, 0.14), 0.5 / 0.34)
    assert np.isclose(ig.scaled_separation(1.14, 0.5, 0.5, 0.14), 1.0)


def test_recovery_including_fragments():
    rows = np.array([[0.3, 1, 1, 0], [0.3, 1, 0, 2], [0.3, 1, 0, 1], [0.3, 1, 0, 3], [2.0, 1, 1, 0]], float)
    (c0, f0, n0), (c1, f1, n1) = ig.recovery_including_fragments(rows, (0.2, 1.0, 4.0))
    assert (n0, c0, f0) == (4, 0.25, 0.5) and (n1, c1, f1) == (1, 1.0, 1.0)
    assert np.isnan(ig.recovery_including_fragments(rows, (0.2, 0.25, 1.0, 4.0))[0][0])


def test_extra_table_and_rule_text():
    rows = np.array([[0.3, 1, 1, 0], [2.0, 1, 0, 1]], float)
    txt = ig.format_extra_table(rows, [0.9, 3.0], (0.2, 1.0, 4.0))
    assert "0.90" in txt and "3.00" in txt and "fragments" in txt
    assert "1.5 px" in ig.match_rule_text(1.5, 0) and "hlr" not in ig.match_rule_text(1.5, 0)
    assert "0.5 * (hlr1 + hlr2)" in ig.match_rule_text(1.5, 0.5)
    assert "proxy for MER" in ig.__doc__


def test_save_detections_roundtrip(tmp_path):
    det = [(np.array([0, 0]), np.array([1.0, 2.0]), np.array([3.0, 4.0]), np.array([5.0, 6.0])),
           (np.array([1]), np.array([7.0]), np.array([8.0]), np.array([9.0]))]
    ig.save_detections(tmp_path / "d.npz", det)
    z = np.load(tmp_path / "d.npz")
    assert list(z["trial"]) == [0, 0, 1] and list(z["x"]) == [1, 2, 7] and list(z["peak"]) == [5, 6, 9]
    ig.save_detections(tmp_path / "e.npz", [])
    assert np.load(tmp_path / "e.npz")["x"].size == 0


# GalSim needed from here on

def test_render_core_unit_flux_and_position():
    pytest.importorskip("galsim")
    st = ig.render_core((64, 64), (20.0, 40.0), 2, 0.3, 0.14)
    assert 0.98 < st.sum() < 1.01
    y, x = np.unravel_index(np.argmax(st), st.shape)
    assert abs(x - 20) <= 1 and abs(y - 40) <= 1


def test_wide_bright_sersic_pair_recovered_as_two():
    pytest.importorskip("galsim")
    img, (c1, c2), (f1, f2) = ig.plant_galsim_pair(noise(2), 20, 1.5, 40, 0.3, params=((1, 0.2), (4, 0.2)))
    assert np.isclose(f1 / f2, 1.5)
    assert ig.ic.classify_outcome(img, c1, c2) == "two"


def test_same_position_cores_merge():
    pytest.importorskip("galsim")
    img, (c1, c2), _ = ig.plant_galsim_pair(noise(3), 0.0, 1.0, 40, 0.0, params=((2, 0.3), (2, 0.3)))
    assert ig.ic.classify_outcome(img, c1, c2) == "merged"


def test_run_trials_rows_and_rings():
    pytest.importorskip("galsim")
    for rings in (False, True):
        rows = ig.run_trials_galsim(ig.ic.synthetic_cutouts(3), np.array([0.5, 3.0]), np.array([1.0, 2.5]), 30, 2,
                                    rings=rings)
        assert rows.shape == (6, 4) and set(rows[:, 3]) <= {0, 1, 2, 3}
        assert set(rows[:, 2]) <= {0.0, 1.0} and np.all((rows[:, 2] == 1) == (rows[:, 3] == 0))
    # a clean synthetic case (wide, bright, no rings, noise-free background) is class 0 = 'two'.
    # Deterministic: background drawn from default_rng(9) and run_trials_galsim is seeded (seed=1), no global RNG.
    clean = [np.zeros((64, 64)) + np.random.default_rng(9).normal(0, 1, (64, 64)) * 0.5]
    rows = ig.run_trials_galsim(clean, np.array([3.0]), np.array([1.5]), 60, 3, seed=1)
    assert ig.ic.CLASSES[0] == "two" and np.all(rows[:, 3] == 0) and np.all(rows[:, 2] == 1)


def test_cli_synthetic(capsys):
    pytest.importorskip("galsim")
    ig.main(["--synthetic", "3", "--trials", "2", "--psf-fwhm", "0.19"])
    out = capsys.readouterr().out
    assert "planted pairs" in out and "control" in out


def test_default_rule_unchanged_and_collectors():
    pytest.importorskip("galsim")
    args = (ig.ic.synthetic_cutouts(2), np.array([0.5, 3.0]), np.array([1.0, 2.5]), 30, 2)
    base = ig.run_trials_galsim(*args)
    ex, det = [], []
    again = ig.run_trials_galsim(*args, match_hlr_frac=0.0, extras=ex, detections=det)
    assert np.array_equal(base, again) and len(ex) == 4 and len(det) == 4 and all(e[1] == 1.5 for e in ex)


def test_cli_hlr_rule_and_save(capsys, tmp_path, monkeypatch):
    pytest.importorskip("galsim")
    # spy on the classification: base reach must stay 1.5 while the two-peak radius follows the size rule
    calls = []
    orig = ig.classify_outcome_two_reach
    monkeypatch.setattr(ig, "classify_outcome_two_reach", lambda img, c1, c2, base, two, **kw: (calls.append((base, two)), orig(img, c1, c2, base, two, **kw))[1])
    out_path = tmp_path / "det"                                       # no .npz suffix: np.savez adds it
    ig.main(["--synthetic", "2", "--trials", "2", "--match-hlr-frac", "0.5", "--save-detections", str(out_path)])
    out = capsys.readouterr().out
    assert "matching rule" in out and "PSF FWHM" in out and "fragments" in out and "real source within" in out
    assert "only approximate" in out
    assert len(calls) == 4 and all(b == 1.5 for b, _ in calls) and any(t > 1.5 for _, t in calls)
    assert not out_path.exists() and (tmp_path / "det.npz").exists()
    assert f"detections written to {tmp_path / 'det.npz'}" in out
    z = np.load(tmp_path / "det.npz")
    for k in ("trial", "x", "y", "peak", "c1", "c2", "hlr", "n", "ratio", "radius"):
        assert k in z.files
    assert z["c1"].shape == (4, 2) and z["hlr"].shape == (4, 2) and z["n"].shape == (4, 2)
    assert z["ratio"].shape == (4,) and np.allclose(z["radius"], [t for _, t in calls])
    assert np.all(z["radius"] >= 1.5) and z["radius"].max() > 1.5


def test_frac_zero_leaves_radius_at_base_and_control_note_absent(capsys):
    pytest.importorskip("galsim")
    ex = []
    ig.run_trials_galsim(ig.ic.synthetic_cutouts(1), np.array([2.0]), np.array([1.5]), 30, 2, match_hlr_frac=0.0, extras=ex)
    ig.run_trials_galsim(ig.ic.synthetic_cutouts(1), np.array([2.0]), np.array([1.5]), 30, 2, match_hlr_frac=0.5, extras=ex)
    assert [e[1] for e in ex[:2]] == [1.5, 1.5] and all(e[1] > 1.5 for e in ex[2:])
    ig.main(["--synthetic", "1", "--trials", "1"])
    assert "only approximate" not in capsys.readouterr().out


def fitted_fwhm(stamp, centre):
    """FWHM in arcsec of a round Gaussian fitted to the pixel values, as a width measured on an image."""
    curve_fit = pytest.importorskip("scipy.optimize").curve_fit
    yy, xx = np.mgrid[0 : stamp.shape[0], 0 : stamp.shape[1]]

    def gauss(_, a, x0, y0, s):
        return (a * np.exp(-0.5 * ((xx - x0) ** 2 + (yy - y0) ** 2) / s**2)).ravel()

    p, _ = curve_fit(gauss, np.arange(stamp.size), stamp.ravel(), p0=(stamp.max(), *centre, 0.7))
    return 2 * np.sqrt(2 * np.log(2)) * abs(p[3]) * ig.PIX_ARCSEC


@pytest.mark.parametrize("psf_fwhm", [0.14, 0.16, 0.2])
@pytest.mark.parametrize("centre", [(32.0, 32.0), (32.3, 31.6)])
def test_point_source_has_the_asked_image_width(psf_fwhm, centre):
    # --psf-fwhm is a width measured on the image, so the pixel is already in it and must not be applied again.
    pytest.importorskip("galsim")
    st = ig.render_core((64, 64), centre, 1, 1e-4, psf_fwhm)   # a core far smaller than the PSF
    assert abs(fitted_fwhm(st, centre) - psf_fwhm) < 0.002
    assert abs(st.sum() - 1) < 0.005


def write_tiles(d, names=("102", "101", "103"), n_bg=3):
    """Tile files as scan_dr1.py collect names them; every background of a tile holds the tile number."""
    for name in names:
        np.savez(d / f"{name}.npz", bg=np.full((n_bg, 64, 64), float(name), np.float32))


def test_load_cutouts_reads_a_tile_directory_in_name_order(tmp_path):
    write_tiles(tmp_path)
    cuts, read, found = ig.load_cutouts(str(tmp_path), "bg")
    assert [c[0, 0] for c in cuts] == [101] * 3 + [102] * 3 + [103] * 3
    assert (read, found) == (3, 3)


def test_load_cutouts_limits_tiles_and_backgrounds(tmp_path):
    write_tiles(tmp_path)
    cuts, read, found = ig.load_cutouts(str(tmp_path), "bg", max_tiles=2)
    assert [c[0, 0] for c in cuts] == [101] * 3 + [102] * 3 and (read, found) == (2, 3)
    cuts, read, found = ig.load_cutouts(str(tmp_path), "bg", n=4)
    assert [c[0, 0] for c in cuts] == [101] * 3 + [102] and (read, found) == (2, 3)   # stops once it has enough


def test_load_cutouts_skips_tiles_without_usable_backgrounds(tmp_path):
    write_tiles(tmp_path, names=("102",))
    np.savez(tmp_path / "101.npz", bg=np.zeros((0, 64, 64), np.float32))   # collect writes this when none passed
    cuts, read, found = ig.load_cutouts(str(tmp_path), "bg")
    assert len(cuts) == 3 and (read, found) == (2, 2)


def test_load_cutouts_fails_clearly_on_a_directory_without_cutouts(tmp_path):
    with pytest.raises(ValueError, match="no .npz tile files"):
        ig.load_cutouts(str(tmp_path), "bg")
    np.savez(tmp_path / "101.npz", bg=np.zeros((0, 64, 64), np.float32))
    with pytest.raises(ValueError, match="no usable cutouts"):
        ig.load_cutouts(str(tmp_path), "bg")


def test_main_takes_a_tile_directory(tmp_path, capsys):
    pytest.importorskip("galsim")
    rng = np.random.default_rng(0)
    for name in ("101", "102"):
        np.savez(tmp_path / f"{name}.npz", bg=rng.normal(0, 1, (2, 64, 64)).astype(np.float32))
    ig.main(["--npz", str(tmp_path), "--max-tiles", "1", "--trials", "1"])
    out = capsys.readouterr().out
    assert "read 1 of 2 tile files" in out and "2 cutouts, 2 planted pairs" in out


@pytest.mark.parametrize("args, message", [(["--synthetic", "1", "--max-tiles", "1"], "needs --npz with a directory"),
                                           (["--npz", ".", "--max-tiles", "-1"], "must be 0 or more")])
def test_main_rejects_a_tile_limit_that_cannot_apply(args, message, capsys):
    with pytest.raises(SystemExit):
        ig.main(args)
    assert message in capsys.readouterr().err


def test_core_flux_sets_total_flux_of_both_cores():
    pytest.importorskip("galsim")
    img = np.random.default_rng(1).normal(0, 1, (64, 64))
    _, _, (f1, f2) = ig.plant_galsim_pair(img, 10.0, 2.0, 20.0, 0.3, core_flux=5.0)
    assert f2 == 5.0 and f1 == 10.0


def test_uJy_to_image_units():
    assert ig.ujy_to_image_units(3.0, 23.9) == pytest.approx(3.0)
    assert ig.ujy_to_image_units(3.0, 24.5) == pytest.approx(3.0 * 10 ** 0.24)


def test_core_flux_reaches_the_planted_cores(monkeypatch):
    pytest.importorskip("galsim")
    seen = []
    real = ig.plant_galsim_pair

    def spy(*args, **kwargs):
        out = real(*args, **kwargs)
        seen.append(out[2])
        return out

    monkeypatch.setattr(ig, "plant_galsim_pair", spy)
    ig.main(["--synthetic", "1", "--trials", "2", "--core-flux-ujy", "3", "--magzero", "24.5"])
    assert [f2 for _, f2 in seen] == pytest.approx([3.0 * 10 ** 0.24] * 2)


def test_header_prints_core_flux_and_magzero_only_when_set(capsys):
    pytest.importorskip("galsim")
    ig.main(["--synthetic", "1", "--trials", "1"])
    assert "MAGZERO" not in capsys.readouterr().out
    ig.main(["--synthetic", "1", "--trials", "1", "--core-flux-ujy", "3", "--magzero", "24.5"])
    out = capsys.readouterr().out
    assert "3 uJy" in out and "MAGZERO 24.5" in out


@pytest.mark.parametrize("args", [["--core-flux-ujy", "3"], ["--magzero", "24.5"],
                                  ["--core-flux-ujy", "0", "--magzero", "24.5"],
                                  ["--core-flux-ujy", "nan", "--magzero", "24.5"],
                                  ["--core-flux-ujy", "3", "--magzero", "inf"]])
def test_core_flux_and_magzero_are_checked(args, capsys):
    with pytest.raises(SystemExit):
        ig.main(["--synthetic", "1", *args])
    err = capsys.readouterr().err
    assert "must be given together" in err or "need --core-flux-ujy > 0" in err
