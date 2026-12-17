import importlib.util
import pathlib

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "pair_montage.py"
spec = importlib.util.spec_from_file_location("pair_montage", PATH)
pm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pm)


def test_old_six_columns():
    rows = pm.parse_rows(["ra,dec,sep_arcsec,flux1,flux2,logit", "1,2,1.0,5,6,0.5", "3,4,1.1,5,6,2.5"])
    assert [r["ra"] for r in rows] == ["3", "1"]
    assert not any(r["spur"] for r in rows)


def test_spur_columns_with_empty_cells():
    rows = pm.parse_rows([
        "ra,dec,sep_arcsec,flux1,flux2,logit,spur1,spur2",
        "1,2,1.0,5,6,1.0,,",
        "3,4,1.1,5,6,2.0,0,1",
        "5,6,1.2,5,6,3.0,0,0",
        "7,8,1.3,5,6,0.1,1,",
    ])
    assert [r["ra"] for r in rows] == ["5", "3", "1", "7"]
    assert [r["spur"] for r in rows] == [False, True, False, True]


def test_q1_columns_and_reordered_header():
    rows = pm.parse_rows(["logit,ra,dec,sep_arcsec,ring", "0.5,10,20,1.0,0.8", "1.5,11,21,1.0,0.9"])
    assert rows[0]["ra"] == "11" and rows[0]["ring"] == "0.9" and not rows[0]["spur"]


def test_headerless_falls_back_to_old_positions():
    rows = pm.parse_rows(["1,2,1.0,5,6,0.5", "3,4,1.1,5,6,2.5"])
    assert rows[0]["ra"] == "3" and rows[0]["logit"] == "2.5"


def test_empty_input_and_blank_lines():
    assert pm.parse_rows([]) == []
    assert len(pm.parse_rows(["ra,dec,logit", "", "1,2,0.1"])) == 1


def test_row_index_is_original_csv_position():
    rows = pm.parse_rows(["ra,dec,logit", "1,2,0.5", "3,4,2.5", "5,6,1.5"])
    assert [r["ra"] for r in rows] == ["3", "5", "1"]
    assert [r["row"] for r in rows] == [1, 2, 0]


def test_header_case_insensitive():
    rows = pm.parse_rows(["RA,Dec,Logit", "1,2,0.5", "3,4,2.5"])
    assert [r["ra"] for r in rows] == ["3", "1"]
    assert rows[0]["logit"] == "2.5"


def test_bad_logits_skipped():
    rows = pm.parse_rows(["ra,dec,logit", "1,2,", "3,4,abc", "5,6,nan", "7,8,1.0", "9,10"])
    assert [r["ra"] for r in rows] == ["7"]
    assert rows[0]["row"] == 3


def test_headerless_short_row_skipped():
    rows = pm.parse_rows(["1,2,1.0,5,6,0.5", "3,4"])
    assert [r["ra"] for r in rows] == ["1"]


def test_panel_image_handles_nan():
    import numpy as np

    d = np.random.default_rng(0).normal(size=(64, 64))
    d[:5, :5] = np.nan
    img = pm.panel_image(d)
    assert np.isfinite(img).all() and img.std() > 0
    assert np.isfinite(pm.panel_image(np.full((4, 4), np.nan))).all()
