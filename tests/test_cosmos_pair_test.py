"""Tests of scripts/cosmos_pair_test.py on small made-up files. No network."""
import csv
import pathlib
import sys

import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import cosmos_pair_test as cp  # noqa: E402

AS = 1 / 3600


def cat_rows():
    """Three pairs 1 arcmin apart along Dec 0 (two listed, merged, one lost), then 30 isolated sources."""
    rows = []
    for k, (sep, f1, f2) in enumerate([(1.0, 10, 10), (0.4, 10, 5), (1.5, 30, 10)]):
        ra = 150.0 + k * 60 * AS
        rows += [(ra, 0.0, f1, k, 0), (ra + sep * AS, 0.0, f2, k, 1 if k == 1 else 0)]
    for k in range(30):
        rows.append((150.0 + k * 20 * AS, 100 * AS, 8.0, 100 + k, 0))
    return rows


def write(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return str(path)


HEADER = ["ra", "dec", "flux_model_f115w", "group_id", "flag_blend", "flag_star", "warn_flag"]


def mer_rows():
    r = cat_rows()
    pos = [r[0][:2], r[1][:2], (150.0 + 60 * AS + 0.2 * AS, 0.0), r[4][:2]] + [x[:2] for x in r[6:]]
    return [(i, ra, dec, 0) for i, (ra, dec) in enumerate(pos)]


@pytest.fixture
def files(tmp_path):
    cat = write(tmp_path / "cat.csv", HEADER, [(*r, 0, 0) for r in cat_rows()])
    mer = write(tmp_path / "mer.csv", ["object_id", "ra", "dec", "spurious_flag"], mer_rows())
    return cat, mer


def test_classes_by_separation_and_ratio(files):
    cat, mer = files
    report, rows = cp.run(cp.load_cosmos(cat), cp.load_mer([mer]), min_flux=1)
    got = {round(r["sep"], 1): r for r in rows}
    assert [got[s]["cls"] for s in (1.0, 0.4, 1.5)] == ["recovered", "merged", "lost_one"]
    assert [got[s]["ratio"] for s in (1.0, 0.4, 1.5)] == [1, 2, 3]
    assert got[0.4]["blend"] and got[0.4]["group"] and not got[1.0]["blend"]
    groups = dict(cp.table_groups(rows))
    assert len(groups["sep 0.3-0.5"]) == 1 and len(groups["sep 0.6-2.0"]) == 2 and len(groups["sep 0.3-2.0"]) == 3
    assert "3 pairs" in report and "0.50 arcsec: n=2 two=0.50" in report


def test_cuts_stars_warnings_ratio_and_area(files):
    cat, mer = files
    c = cp.load_cosmos(cat)
    c["star"][0] = 1
    c["warn"][2] = 4
    assert len(cp.run(c, cp.load_mer([mer]), min_flux=1)[1]) == 1
    assert len(cp.run(cp.load_cosmos(cat), cp.load_mer([mer]), min_flux=1, max_ratio=2.5)[1]) == 2
    far = {"ra": np.array([10.0]), "dec": np.array([0.0])}  # MER elsewhere: nothing counts as lost
    assert cp.run(cp.load_cosmos(cat), far, min_flux=1)[1] == []


def test_depth_limit():
    flux = np.repeat([1.0, 10.0, 100.0], 30)
    assert 5 < cp.depth_limit(flux, flux > 5) <= 10
    with pytest.raises(ValueError):
        cp.depth_limit(flux, flux < 0)


def test_measured_limit_and_output(files, tmp_path, capsys):
    cat, mer = files
    assert cp.main(["--cosmos", cat, "--mer", mer, "--out", str(tmp_path / "out")]) == 0
    assert "from 30 isolated sources" in capsys.readouterr().out
    assert (tmp_path / "out" / "report.txt").exists() and (tmp_path / "out" / "pairs.csv").exists()


def test_fits_case_column_options_and_none(tmp_path):
    from astropy.io import fits

    cols = [fits.Column(name=n, format="D", array=np.arange(3.0)) for n in ("RA_MODEL", "DEC_MODEL", "F")]
    path = str(tmp_path / "c.fits")
    fits.HDUList([fits.PrimaryHDU(), fits.BinTableHDU.from_columns(cols)]).writeto(path)
    names = dict(cp.ROLES, ra="ra_model", dec="dec_model", flux="f", group="none", blend="none",
                 star="none", warn="none")
    assert sorted(cp.load_cosmos(path, names)) == ["dec", "flux", "ra"]
    with pytest.raises(ValueError, match="no column ra"):
        cp.load_cosmos(path)


def test_query_and_fetch(tmp_path):
    q = cp.mer_query([149.9, 150.1], [2.2, 2.2])
    assert cp.TABLE in q and "150.000000, 2.2000" in q and "0.116" in q
    path = tmp_path / "new" / "mer.csv"
    cp.fetch_mer(str(path), [150.0], [2.2],
                 get=lambda query: "object_id,ra,dec,spurious_flag\n1,150,2.2,1\n2,150,2.2,0\n")
    assert len(cp.load_mer([str(path)])["ra"]) == 1


@pytest.mark.parametrize("seen, cls", [((0.0, 1.4), "lost_one"), ((0.0, 1.0, 1.4), "recovered")])
def test_mer_source_of_a_third_catalogue_source(seen, cls):
    """A at 0, B at 1.0 and a third source at 1.4 arcsec (a star here): its MER entry is neither B nor a shred."""
    cat = {"ra": 150.0 + np.array([0.0, 1.0, 1.4]) * AS, "dec": np.zeros(3), "flux": np.array([10.0, 10.0, 10.0]),
           "star": np.array([0.0, 0.0, 1.0])}
    mer = {"ra": 150.0 + np.array(seen) * AS, "dec": np.zeros(len(seen))}
    assert [r["cls"] for r in cp.run(cat, mer, min_flux=1)[1]] == [cls]
