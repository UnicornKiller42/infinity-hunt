"""catalogues.xray_and_radio with the network cone query replaced by a stub (offline)."""
import importlib.util
import pathlib

import numpy as np
import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "src" / "infinity_hunt" / "catalogues.py"
spec = importlib.util.spec_from_file_location("catalogues_t", PATH)
cat = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cat)


@pytest.fixture
def calls(monkeypatch):
    log = []

    def fake_cone(catalog, ra, dec, radius):
        log.append((catalog, ra, dec, radius))
        return {"ra": np.array([ra]), "dec": np.array([dec]), "name": np.array([catalog])}

    monkeypatch.setattr(cat, "cone", fake_cone)
    return log


def test_returns_xray_and_radio_keys(calls):
    out = cat.xray_and_radio(150.1, 2.2, 5.0)
    assert set(out) == {"xray", "radio"}


def test_each_key_comes_from_its_own_catalogue(calls):
    out = cat.xray_and_radio(150.1, 2.2, 5.0)
    assert out["xray"]["name"][0] == cat.XRAY
    assert out["radio"]["name"][0] == cat.RADIO


def test_position_and_radius_are_passed_through(calls):
    cat.xray_and_radio(150.1, 2.2, 7.5)
    # the order of the two queries is not part of the contract, so compare as sets
    assert len(calls) == 2
    assert set(calls) == {(cat.XRAY, 150.1, 2.2, 7.5), (cat.RADIO, 150.1, 2.2, 7.5)}


def test_empty_results_are_kept_per_catalogue(monkeypatch):
    empty = {"ra": np.array([], float), "dec": np.array([], float)}
    monkeypatch.setattr(cat, "cone", lambda c, ra, dec, r: dict(empty))
    out = cat.xray_and_radio(0.0, 0.0, 1.0)
    assert out["xray"]["ra"].size == 0 and out["radio"]["dec"].size == 0


def test_network_error_propagates(monkeypatch):
    def boom(*a):
        raise OSError("down")

    monkeypatch.setattr(cat, "cone", boom)
    with pytest.raises(OSError):
        cat.xray_and_radio(1.0, 1.0, 1.0)
