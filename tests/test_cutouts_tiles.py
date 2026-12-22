"""cutouts.euclid_vis_tiles with a stubbed IRSA query (offline). cutouts_from_tile needs FITS files and is skipped."""
import pathlib
import sys
import types

import pytest
from astropy.table import Table

SRC = str(pathlib.Path(__file__).resolve().parents[1] / "src")


@pytest.fixture
def cutouts(monkeypatch):
    """The module, imported with src on the path only for the duration of the test."""
    monkeypatch.syspath_prepend(SRC)
    from infinity_hunt import cutouts as mod
    return mod


@pytest.fixture
def irsa(monkeypatch, cutouts):
    calls = []
    state = {"table": None}

    class Irsa:
        @staticmethod
        def query_sia(pos, collection):
            calls.append((pos, collection))
            return state["table"]

    mod = types.ModuleType("astroquery.ipac.irsa")
    mod.Irsa = Irsa
    for name in ("astroquery", "astroquery.ipac"):
        monkeypatch.setitem(sys.modules, name, types.ModuleType(name))
    monkeypatch.setitem(sys.modules, "astroquery.ipac.irsa", mod)
    return calls, state


def table(inst, sub, urls):
    return Table({"instrument_name": inst, "dataproduct_subtype": sub, "access_url": urls})


def test_keeps_vis_science_only_in_order(irsa, cutouts):
    _, state = irsa
    state["table"] = table(["VIS", "NISP", "VIS", "VIS"], ["science", "science", "science", "weight"], ["a", "b", "c", "d"])
    assert cutouts.euclid_vis_tiles(150.0, 2.0) == ["a", "c"]


def test_default_collection_is_q1_and_radius_in_arcsec(irsa, cutouts):
    calls, state = irsa
    state["table"] = table(["VIS"], ["science"], ["a"])
    cutouts.euclid_vis_tiles(150.0, 2.0)
    (centre, radius), collection = calls[0]
    assert collection == cutouts.EUCLID_Q1_COLLECTION
    assert radius.to("arcsec").value == pytest.approx(10.0)
    assert centre.dec.deg == pytest.approx(2.0)


def test_collection_and_radius_can_be_given(irsa, cutouts):
    calls, state = irsa
    state["table"] = table(["VIS"], ["science"], ["a"])
    cutouts.euclid_vis_tiles(1.0, 2.0, radius_arcsec=30.0, collection="other")
    assert calls[0][1] == "other"
    assert calls[0][0][1].to("arcsec").value == pytest.approx(30.0)


def test_no_match_gives_empty_list(irsa, cutouts):
    _, state = irsa
    state["table"] = table(["NISP"], ["science"], ["a"])
    assert cutouts.euclid_vis_tiles(1.0, 2.0) == []


def test_urls_are_plain_strings(irsa, cutouts):
    _, state = irsa
    state["table"] = table(["VIS"], ["science"], ["a"])
    out = cutouts.euclid_vis_tiles(1.0, 2.0)
    assert type(out[0]) is str
