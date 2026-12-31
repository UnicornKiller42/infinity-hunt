import csv
import importlib.util
import math
import pathlib

import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "gaia_pair_test.py"
spec = importlib.util.spec_from_file_location("gaia_pair_test", PATH)
gp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gp)

RA, DEC = 50.0, -50.0


def at(x, y):
    """(ra, dec) x arcsec east and y arcsec north of the reference point."""
    return RA + x / 3600 / math.cos(math.radians(DEC)), DEC + y / 3600


def pair_row(name, x, y, sep=1.2, g1=18.0, g2=18.0, pm=0.0, aps=31, ruwe=1.0):
    (ra1, dec1), (ra2, dec2) = at(x, y), at(x + sep, y)
    return {"id1": name + "a", "id2": name + "b", "ra1": ra1, "dec1": dec1, "ra2": ra2, "dec2": dec2,
            "g1": g1, "g2": g2, "pmra1": pm, "pmdec1": 0.0, "pmra2": pm, "pmdec2": 0.0, "aps1": aps, "aps2": 31,
            "ruwe1": ruwe, "ruwe2": ruwe}


def mer_row(name, x, y, spur=0, dq=0):
    ra, dec = at(x, y)
    return {"object_id": name, "ra": ra, "dec": dec, "spurious_flag": spur, "det_quality_flag": dq}


def write(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return path


def run(tmp_path, pairs, mer, **kw):
    g = gp.load_gaia(write(tmp_path / "g.csv", pairs))
    m = gp.load_mer(write(tmp_path / "m.csv", mer))
    return gp.classify_all(g, m, **kw)


def test_every_class(tmp_path):
    # pairs 100 arcsec apart in y, so they cannot see each other
    pairs = [pair_row(n, 0, 100 * i) for i, n in enumerate(["rec", "one", "both", "shred", "blend"])]
    pairs.append(pair_row("mrg", 0, 500, sep=0.55))
    mer = [mer_row("r1", 0, 0), mer_row("r2", 1.2, 0),
           mer_row("o1", 0, 100),
           mer_row("s1", 0, 300), mer_row("s2", 1.2, 300), mer_row("s3", 0.6, 300.5),
           mer_row("b", 0.6, 400),
           mer_row("m", 0.275, 500)]
    rows = run(tmp_path, pairs, mer)
    got = {r["id1"][:-1]: (r["cls"], r["near_mid"]) for r in rows}
    assert got["rec"][0] == "recovered"
    assert got["one"] == ("lost_one", False)
    assert got["both"] == ("lost_both", False)
    assert got["shred"][0] == "shredded"
    assert got["blend"] == ("lost_both", True)
    assert got["mrg"][0] == "merged"
    s = gp.summarise(rows)
    assert (s["n"], s["recovered"], s["shredded"], s["lost_mid"]) == (6, 1, 1, 1)
    assert s["share"] == pytest.approx(1 / 6)
    assert s["upper"] == pytest.approx(2 / 6)


def test_offset_control_finds_nothing_in_empty_sky_and_something_in_a_crowd(tmp_path):
    pairs = [pair_row("p", 0, 0)]
    mer = [mer_row("a", 0, 0), mer_row("b", 1.2, 0)]
    assert run(tmp_path, pairs, mer)[0]["control"] == "lost_both"
    # sources on a ring of radius 30 arcsec, fine enough that any direction hits both members
    crowd = [mer_row(f"c{i}{j}", 30 * math.cos(math.radians(i / 4)) + dx, 30 * math.sin(math.radians(i / 4)))
             for i in range(1440) for j, dx in enumerate((0.0, 1.2))]
    assert run(tmp_path, pairs, crowd)[0]["control"] in ("recovered", "shredded")


def test_proper_motion_is_applied(tmp_path):
    pairs = [pair_row("p", 0, 0, pm=100.0)]  # 0.9 arcsec east in 9 years
    mer = [mer_row("a", 0.9, 0), mer_row("b", 2.1, 0)]
    assert run(tmp_path, pairs, mer)[0]["cls"] == "recovered"
    assert run(tmp_path, pairs, mer, mer_epoch=2016.0)[0]["cls"] != "recovered"


def test_load_gaia_cuts_dedups_and_marks_two_param(tmp_path):
    rows = [pair_row("ok", 0, 0), pair_row("ok", 0, 0), pair_row("close", 0, 10, sep=0.4),
            pair_row("wide", 0, 20, sep=2.1), pair_row("bright", 0, 30, g1=16.5), pair_row("two", 0, 40, aps=3)]
    out = gp.load_gaia(write(tmp_path / "g.csv", rows))
    assert [(p["id1"], p["two_param"]) for p in out] == [("oka", False), ("twoa", True)]
    assert out[0]["sep"] == pytest.approx(1.2, abs=1e-3)


def test_mer_cuts_turn_a_flagged_member_into_a_loss(tmp_path):
    mer = write(tmp_path / "m.csv", [mer_row("a", 0, 0, spur=1), mer_row("b", 1.2, 0, dq=4), mer_row("b", 1.2, 0, dq=4)])
    assert list(gp.load_mer(mer)["id"]) == ["a", "b"]
    assert list(gp.load_mer(mer, drop_spurious=True)["id"]) == ["b"]
    assert list(gp.load_mer(mer, dq_mask="default")["id"]) == ["a"]
    assert len(gp.load_mer(mer, drop_spurious=True, dq_mask=4)["id"]) == 0


def test_missing_column_is_an_error(tmp_path):
    path = write(tmp_path / "m.csv", [{"ra": 1, "dec": 2}])
    with pytest.raises(ValueError, match="object_id"):
        gp.load_mer(path)


def test_wilson():
    assert gp.wilson(5, 10) == pytest.approx((0.2366, 0.7634), abs=1e-3)
    assert gp.wilson(0, 10)[0] == 0.0
    assert gp.wilson(10, 10)[1] == pytest.approx(1.0)
    assert math.isnan(gp.wilson(0, 0)[0])


def test_binning_in_separation_g_and_ratio(tmp_path):
    pairs = [pair_row("lo", 0, 0, sep=0.6), pair_row("edge", 0, 100, sep=1.0),
             pair_row("top", 0, 200, sep=1.99, g1=18.0, g2=20.5), pair_row("two", 0, 300, sep=0.6, aps=3)]
    groups = {}
    label = None
    for name, part in gp.table_groups(run(tmp_path, pairs, [mer_row("x", 0, 900)])):
        if not name.startswith("  "):
            label = name
        groups[(label, name.strip())] = [r["id1"][:-1] for r in part]
    assert groups[("sep 0.50-0.75 (upper bound)",) * 2] == ["lo"]
    assert groups[("sep 1.00-1.25",) * 2] == ["edge"]
    assert groups[("sep 1.75-2.00",) * 2] == ["top"]
    assert groups[("headline 1.0-2.0",) * 2] == ["edge", "top"]
    assert groups[("headline 1.0-2.0", "G 17-19 (fainter)")] == ["edge"]
    assert groups[("headline 1.0-2.0", "G 19-21 (fainter)")] == ["top"]
    assert groups[("headline 1.0-2.0", "G 17-20 (both)")] == ["edge"]
    assert groups[("headline 1.0-2.0", "flux ratio >= 2")] == ["top"]
    assert groups[("2-param 0.5-0.7",) * 2] == ["two"]


def test_main_prints_tables_and_writes_classes(tmp_path, capsys):
    g = write(tmp_path / "g.csv", [pair_row("p", 0, 0)])
    m = write(tmp_path / "m.csv", [mer_row("a", 0, 0), mer_row("b", 1.2, 0)])
    out = tmp_path / "c.csv"
    assert gp.main(["--gaia", str(g), "--mer", str(m), "--drop-spurious", "--out", str(out)]) == 0
    text = capsys.readouterr().out
    assert "headline 1.0-2.0" in text and "cut MER sources" in text and "Wilson" in text
    assert next(csv.DictReader(open(out)))["cls"] == "recovered"


def test_print_queries_only_prints(capsys):
    assert gp.main(["--print-queries", "--ra0", "50", "--dec0", "-60"]) == 0
    text = capsys.readouterr().out
    assert "gaiadr3.gaia_source" in text and "euclid_dr1_mer_catalogue_wide_survey" in text
    assert "CIRCLE('ICRS', 50.0, -60.0, 0.357089)" in text  # the cone around the 0.5 deg Gaia box
    assert "CIRCLE('ICRS', 50.0, -60.0, 0.370976)" in text  # and around the wider MER box
    assert "a.ra AS ra1, b.ra AS ra2, a.dec AS dec1, b.dec AS dec2" in text
