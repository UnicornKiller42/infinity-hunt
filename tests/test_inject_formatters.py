"""scripts/inject_completeness.py format_class_table and format_control, plus inject_galsim.per_trial_arrays (offline)."""
import importlib.util
import pathlib

import numpy as np
import pytest

SCRIPTS = pathlib.Path(__file__).resolve().parents[1] / "scripts"


def load(name, alias):
    spec = importlib.util.spec_from_file_location(alias, SCRIPTS / name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ic = load("inject_completeness.py", "inject_completeness_t")
# inject_galsim imports GalSim only inside plant_galsim_pair, so it imports fine without it. If this line
# fails, that is a real break and should show up as a failure, not a skip.
ig = load("inject_galsim.py", "inject_galsim_t")

SEP = (0.3, 1.0, 2.0)
RAT = (1.0, 2.0, 3.0)


def shares_and_counts():
    shares = np.full((2, 2, 4), np.nan)
    count = np.zeros((2, 2), int)
    shares[0, 0] = [0.6, 0.3, 0.05, 0.05]
    count[0, 0] = 20
    shares[1, 1] = [1.0, 0.0, 0.0, 0.0]
    count[1, 1] = 3
    return shares, count


def test_class_table_header_and_rows():
    shares, count = shares_and_counts()
    lines = ic.format_class_table(shares, count, SEP, RAT).split("\n")
    assert lines[0] == "class shares in %, two/merged/shredded/lost"
    assert lines[1] == "sep \\ ratio  " + "1-2".rjust(14) + "  " + "2-3".rjust(14)
    assert len(lines) == 4


def test_class_table_cell_values_and_empty_cells():
    shares, count = shares_and_counts()
    lines = ic.format_class_table(shares, count, SEP, RAT).split("\n")
    assert lines[2].startswith('0.3-1"')
    assert "60/30/5/5" in lines[2]
    assert lines[2].rstrip().split()[-1] == "-"          # empty cell shows a dash
    assert "100/0/0/0" in lines[3]
    assert lines[3].split()[1] == "-"


def test_class_table_cells_are_right_aligned_width_14():
    shares, count = shares_and_counts()
    line = ic.format_class_table(shares, count, SEP, RAT).split("\n")[2]
    # intended layout: a 13 character row label, then two cells of 14 characters joined by two spaces
    assert len(line) == 13 + 14 + 2 + 14
    assert line[13:] == "60/30/5/5".rjust(14) + "  " + "-".rjust(14)


def test_class_table_default_bins_shape():
    n_s, n_r = len(ic.SEP_BINS) - 1, len(ic.RATIO_BINS) - 1
    shares = np.full((n_s, n_r, 4), 0.25)
    out = ic.format_class_table(shares, np.ones((n_s, n_r), int))
    assert len(out.split("\n")) == 2 + n_s
    assert "25/25/25/25" in out


def test_control_line_text():
    ctl = {"n": 200, "any_match": 0.123, "two": 0.005, "classes": {"two": 0.005, "merged": 0.1, "shredded": 0.0, "lost": 0.895}}
    s = ic.format_control(ctl)
    assert s.startswith("control (nothing planted, 200 trials)")
    assert "12.3%" in s and "0.5%" in s
    assert s.endswith("two/merged/shredded/lost = 0/10/0/90%")


def test_control_rounds_class_shares_to_whole_percent():
    ctl = {"n": 1, "any_match": 0.0, "two": 0.0, "classes": {"two": 0.0, "merged": 0.0, "shredded": 0.0, "lost": 1.0}}
    assert "= 0/0/0/100%" in ic.format_control(ctl)


def test_per_trial_arrays_stacks_columns():
    extras = [
        (1.2, 1.5, (1.0, 2.0), (3.0, 4.0), (0.2, 0.3), (1, 4), 1.5),
        (0.8, 1.0, (5.0, 6.0), (7.0, 8.0), (0.1, 0.5), (2, 2), 2.5),
    ]
    out = ig.per_trial_arrays(extras)
    assert out["c1"].shape == (2, 2) and out["c2"].shape == (2, 2)
    assert out["c1"][1].tolist() == [5.0, 6.0]
    assert out["hlr"][0].tolist() == [0.2, 0.3]
    assert out["n"].dtype.kind == "i" and out["n"][0].tolist() == [1, 4]
    assert out["ratio"].tolist() == [1.5, 2.5]
    assert out["radius"].tolist() == [1.5, 1.0]


def test_per_trial_arrays_empty_has_right_shapes():
    out = ig.per_trial_arrays([])
    assert out["c1"].shape == (0, 2) and out["hlr"].shape == (0, 2) and out["n"].shape == (0, 2)
    assert out["ratio"].shape == (0,) and out["radius"].shape == (0,)
