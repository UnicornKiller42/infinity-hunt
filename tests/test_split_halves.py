import importlib.util
import os

import numpy as np
import pytest

from infinity_hunt.catalogues import split_halves


def test_neighbours_in_list_order_stay_in_one_half():
    ra = [10.0, 10.0 + 2 / 3600, 20.0, 30.0]  # the first two cutouts overlap
    half = split_halves(ra, np.zeros(4))
    assert half[0] == half[1] != half[2]
    assert np.array_equal(half, split_halves(ra, np.zeros(4)))


def test_scan_pairs_asks_for_a_fixed_row_order(monkeypatch):
    pytest.importorskip("torch")  # scan_pairs imports the model
    spec = importlib.util.spec_from_file_location(
        "scan_pairs", os.path.join(os.path.dirname(__file__), "..", "scripts", "scan_pairs.py"))
    scan_pairs = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(scan_pairs)
    seen = []
    monkeypatch.setattr(scan_pairs, "_fetch", lambda q: seen.append(q) or "ra,dec,flux_vis_psf\n")
    scan_pairs.catalogue(269.7, 66.0, 6)
    assert seen[0].endswith("ORDER BY ra, dec")
