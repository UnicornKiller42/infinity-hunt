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
    for t in range(2):
        meta = np.zeros((20, 11))
        meta[:, 0] = 50 + t + np.arange(20) * 0.01
        meta[:, 1:5] = -50, 1.0, 10, 10
        np.savez(d / f"tile{t}.npz", meta=meta, pairs=rng.normal(0, 1, (20, 64, 64)).astype(np.float32),
                 bg=rng.normal(0, 0.01, (8, 64, 64)).astype(np.float32))
    return d


def test_draw_has_balanced_plants_fillers_and_repeats(et, npz_dir):
    items = et.draw(npz_dir, plants=12, real=20, repeats=3)
    assert [i["number"] for i in items] == list(range(1, 39))
    first = [i for i in items if not i["repeat_of"]]
    planted = [i for i in first if i["kind"] == "plant"]
    assert len(planted) == 12 and len(first) == 32
    cells = {(np.digitize(i["sep_px"], et.SEP_EDGES[1:-1]).item(),
              np.digitize(i["flux_snr"], et.FLUX_EDGES[1:-1]).item()) for i in planted}
    assert len(cells) == 12
    for again in (i for i in items if i["repeat_of"]):
        original = items[again["repeat_of"] - 1]
        assert again["repeat_of"] < again["number"]
        assert np.array_equal(again["image"], original["image"])
    # the flux follows the noise of the background (0.01), not unit noise
    assert all(np.nanmax(i["image"]) < 0.01 * i["flux_snr"] for i in planted)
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
