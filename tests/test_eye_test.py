"""eye_test.py on small synthetic npz files (offline, no pictures drawn)."""
import csv
import importlib.util
import pathlib

import numpy as np
import pytest

SCRIPTS = pathlib.Path(__file__).resolve().parents[1] / "scripts"


@pytest.fixture
def et(monkeypatch):
    monkeypatch.syspath_prepend(str(SCRIPTS))
    spec = importlib.util.spec_from_file_location("eye_test_t", SCRIPTS / "eye_test.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def npz_dir(tmp_path):
    """Two tiles with 20 pairs and 8 backgrounds each."""
    rng = np.random.default_rng(0)
    d = tmp_path / "npz"
    d.mkdir()
    yy, xx = np.indices((64, 64))
    blob = np.exp(-((xx - 32) ** 2 + (yy - 32) ** 2) / 8)
    for t in range(2):
        meta = np.zeros((20, 11))
        meta[:, 0] = 50 + t + np.arange(20) * 0.01
        meta[:, 1:5] = -50, 1.0, 10, 10
        pairs = rng.normal(0, 1, (20, 64, 64)) + rng.uniform(15, 800, (20, 1, 1)) * blob
        np.savez(d / f"tile{t}.npz", meta=meta, pairs=pairs.astype(np.float32),
                 bg=rng.normal(0, 0.01, (8, 64, 64)).astype(np.float32))
    return d


def test_draw_has_balanced_plants_fillers_and_repeats(et, npz_dir):
    items = et.draw(npz_dir, plants=12, real=20, repeats=3)
    assert [i["number"] for i in items] == list(range(1, 39))
    first = [i for i in items if not i["repeat_of"]]
    planted = [i for i in first if i["kind"] == "plant"]
    assert len(planted) == 12 and len(first) == 32
    assert np.bincount(np.digitize([i["sep_px"] for i in planted], et.SEP_EDGES[1:-1])).tolist() == [3, 3, 3, 3]
    for again in (i for i in items if i["repeat_of"]):
        original = items[again["repeat_of"] - 1]
        assert again["repeat_of"] < again["number"]
        assert np.array_equal(again["image"], original["image"])
    assert [i["number"] for i in et.draw(npz_dir, plants=12, real=20, repeats=3)] == [i["number"] for i in items]


def test_make_refuses_an_existing_folder(et, npz_dir, tmp_path):
    out = tmp_path / "old"
    out.mkdir()
    with pytest.raises(SystemExit, match="exists"):
        et.main(["make", "--dir", str(npz_dir), "--out", str(out)])
    assert not list(out.iterdir())


def write(path, header, rows):
    with open(path, "w", newline="") as f:
        csv.writer(f).writerows([header] + rows)


def test_score_counts_first_grades_and_repeats(et, tmp_path, capsys):
    write(tmp_path / "key.csv", et.KEY_COLS, [
        [1, "plant", "", 5.0, 200, 0.2, "f", 0],
        [2, "plant", "", 18.0, 900, 0.5, "f", 1],
        [3, "filler", "", "", "", "", "f", 0],
        [4, "plant", 1, 5.0, 200, 0.2, "f", 0],
    ])
    write(tmp_path / "labels.csv", ["number", "label"], [[1, "a"], [2, "X"], [3, "C"], [4, "B"]])
    et.main(["score", "--out", str(tmp_path)])
    text = capsys.readouterr().out
    assert "planted, A or B (E): 1/2 = 0.50, 95% 0.09 to 0.91" in text
    assert "3 to 7.25: 1/1" in text and "15.75 to 20: 0/1" in text
    assert "fillers, A or B:     0/1" in text
    assert "repeats with the same grade: 0/1" in text


def test_score_stops_on_a_missing_grade(et, tmp_path):
    write(tmp_path / "key.csv", et.KEY_COLS, [[1, "filler", "", "", "", "", "f", 0]])
    write(tmp_path / "labels.csv", ["number", "label"], [[1, ""]])
    with pytest.raises(SystemExit, match="lack a grade"):
        et.main(["score", "--out", str(tmp_path)])


def test_sheets_are_written_with_matplotlib(et, tmp_path):
    pytest.importorskip("matplotlib")
    items = [{"number": k, "image": np.random.default_rng(k).normal(size=(64, 64))} for k in range(1, 43)]
    et.write_sheets(items, str(tmp_path))
    assert sorted(p.name for p in tmp_path.iterdir()) == ["sheet_01.png", "sheet_02.png"]


def test_fillers_skip_blank_and_cut_off_cutouts(et, npz_dir):
    for path in npz_dir.glob("*.npz"):
        with np.load(path) as z:
            data = dict(z)
        data["pairs"][::4] = 0.0
        data["pairs"][1::4, :, :32] = 0.0
        np.savez(path, **data)
    got = et.fillers(npz_dir, 20, np.random.default_rng(1))
    assert len(got) == 20 and all(i["row"] % 4 > 1 for i in got)
    with pytest.raises(SystemExit, match="usable real pairs"):
        et.fillers(npz_dir, 21, np.random.default_rng(1))


def test_plants_are_centred_like_real_pairs(et, npz_dir):
    bgs = et.backgrounds(npz_dir, 12, np.random.default_rng(2))
    for (_, _, bg, _), item in zip(bgs, et.plant(bgs, [50.0], np.random.default_rng(3))):
        light = item["image"].astype(float) - bg
        yy, xx = np.indices(light.shape)
        for grid in (xx, yy):
            assert abs((grid * light).sum() / light.sum() - 32) < 0.55


def test_plants_are_as_bright_as_the_real_pairs(et, npz_dir):
    items = [i for i in et.draw(npz_dir, plants=12, real=20, repeats=3) if not i["repeat_of"]]
    peaks = {k: np.array([et.central_peak(i["image"]) for i in items if i["kind"] == k]) for k in ("plant", "filler")}
    for q in (25, 50, 75):
        assert 0.7 < np.percentile(peaks["plant"], q) / np.percentile(peaks["filler"], q) < 1.4


def test_plants_use_the_mosaic_blur_and_equal_cores_by_default(et, npz_dir, monkeypatch):
    seen, real_inject = [], et.inject

    def spy(bg, p, psf_sigma):
        seen.append((psf_sigma, p.flux_ratio))
        return real_inject(bg, p, psf_sigma)

    monkeypatch.setattr(et, "inject", spy)
    bgs = et.backgrounds(npz_dir, 4, np.random.default_rng(2))
    to_fwhm = 0.1 * 2 * np.sqrt(2 * np.log(2))
    et.plant(bgs, [50.0], np.random.default_rng(3))
    assert [s * to_fwhm for s, _ in seen] == pytest.approx([0.20] * 4)
    assert all(r == 1.0 for _, r in seen)
    seen.clear()
    et.plant(bgs, [50.0], np.random.default_rng(3), 0.35, (2.0, 3.0))
    assert [s * to_fwhm for s, _ in seen] == pytest.approx([0.35] * 4)
    assert all(2 <= max(r, 1 / r) <= 3 for _, r in seen)


def test_make_passes_the_blur_and_ratio_options_on(et, monkeypatch, tmp_path):
    got = []
    monkeypatch.setattr(et, "draw", lambda npz_dir, **kw: got.append(kw) or [])
    monkeypatch.setattr(et, "write_sheets", lambda items, out: None)
    et.main(["make", "--dir", "d", "--out", str(tmp_path / "a")])
    et.main(["make", "--dir", "d", "--out", str(tmp_path / "b"), "--psf-fwhm", "0.16", "--core-ratio-range", "1", "3"])
    assert got == [{"seed": 1, "psf_fwhm": 0.20, "core_ratio_range": None},
                   {"seed": 1, "psf_fwhm": 0.16, "core_ratio_range": [1.0, 3.0]}]
