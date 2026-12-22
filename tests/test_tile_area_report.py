"""tile_area.merged_length and report: interval union, and the printed area lines (offline)."""
import importlib.util
import pathlib
import re

import numpy as np
import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "tile_area.py"
spec = importlib.util.spec_from_file_location("tile_area_t", PATH)
ta = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ta)


def test_merged_length_empty_and_single():
    assert ta.merged_length([], []) == 0.0
    assert ta.merged_length([2.0], [5.0]) == 3.0


def test_merged_length_overlap_counted_once():
    assert ta.merged_length([0, 1], [2, 3]) == 3.0


def test_merged_length_disjoint_adds_up():
    assert ta.merged_length([0, 5], [1, 7]) == 3.0


def test_merged_length_nested_and_unsorted():
    assert ta.merged_length([6, 0, 1], [7, 10, 2]) == 10.0


def test_merged_length_touching_intervals():
    assert ta.merged_length([0, 1], [1, 2]) == 2.0


def number_after(lines, label):
    """The first number on the line that contains ``label``; fails clearly if there is no such line."""
    hits = [l for l in lines if label in l]
    assert hits, f"no line with {label!r} in {lines}"
    return float(re.search(r"-?\d+(?:\.\d+)?", hits[0].split(":", 1)[1]).group())


# The union is cut into 0.01 degree declination bands, and a band is as wide as the tile at its centre.
# That makes the one-tile union about 1.2 percent too large (0.288 instead of 0.2844 deg2), so the overlap
# share of a single tile is -1.2 percent and of two identical tiles 49.4 percent. The tolerance of 0.5
# percentage points is the tightest that still holds for the 0.01 degree band.
def test_report_single_tile_has_no_overlap():
    lines = ta.report("one", [10.0], [0.0])
    assert lines[0] == "one: 1 tiles"
    assert number_after(lines, "overlap share") == pytest.approx(-1.2, abs=0.5)
    assert number_after(lines, "union area") == pytest.approx(0.288, abs=0.005)
    assert not any("pairs per deg2" in l for l in lines)


def test_report_duplicate_tiles_half_overlap_and_pair_density():
    lines = ta.report("dup", [10.0, 10.0], [0.0, 0.0], pairs=10)
    assert number_after(lines, "overlap share") == pytest.approx(49.4, abs=0.5)
    union = number_after(lines, "union area")
    assert union == pytest.approx(0.288, abs=0.005)
    # the density line is pairs / union, printed to two decimals (union is itself rounded to two decimals)
    assert number_after(lines, "pairs per deg2") == pytest.approx(10 / union, rel=0.01)
