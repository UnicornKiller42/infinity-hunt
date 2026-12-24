"""pair_flag_check: shares of deblended and bit 2 flags on a small synthetic meta array (offline)."""
import importlib.util
import pathlib
import sys

import numpy as np

SCRIPTS = pathlib.Path(__file__).resolve().parents[1] / "scripts"
# the script imports scan_dr1 by name, so I put the scripts folder on the path before loading it
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("pair_flag_check_t", SCRIPTS / "pair_flag_check.py")
pfc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pfc)

NAN = float("nan")


def row(ra, sep, f1=10.0, f2=12.0, q=(0, 0), db=(0, 0)):
    # ra, dec, sep, flux1, flux2, spurious1, spurious2, quality1, quality2, deblended1, deblended2
    return [ra, 1.0, sep, f1, f2, 0, 0, q[0], q[1], db[0], db[1]]


def _write(tmp_path):
    # I spread the rows 0.01 degrees apart so none of them is mistaken for a duplicate
    a = row(10.00, 0.5, q=(6, 2), db=(1, 1))   # both flags, bit 2 on both
    b = row(10.01, 1.2, q=(0, 3), db=(1, 0))   # one deblended, bit 2 on one
    c = row(10.02, 1.7, q=(4, 4), db=(0, 0))   # bit 4 only, so no bit 2
    d = row(10.03, 0.8, db=(NAN, 0))           # missing deblended flag
    dup = list(a)                              # the same pair again, as from an overlapping tile
    dup[3], dup[4] = a[4], a[3]                # with the fluxes swapped, which still counts as the same pair
    out = [
        row(10.04, 0.5, f1=2.0, db=(1, 1)),    # flux below 3 uJy
        row(10.05, 0.5, f1=10.0, f2=40.0, db=(1, 1)),  # flux ratio above 3
        row(10.06, 0.2, db=(1, 1)),            # separation below 0.3
        row(10.07, 2.5, db=(1, 1)),            # separation above 2
    ]
    np.savez(tmp_path / "t1.npz", meta=np.array([a, b, c], dtype=float))
    np.savez(tmp_path / "t2.npz", meta=np.array([d, dup, *out], dtype=float))


def test_window_and_duplicate(tmp_path):
    _write(tmp_path)
    meta = pfc.load_meta(str(tmp_path))
    assert meta.shape == (9, 11)
    win = pfc.pair_window(meta)
    assert len(win) == 5                       # a, b, c, d and the duplicate survive the window
    assert len(pfc.deduplicate(win)) == 4      # the duplicate goes


def test_load_meta_pads_old_files(tmp_path):
    # an old 5-column file (ra, dec, separation, two fluxes) next to a new 11-column one
    old = np.array([row(10.0, 0.5)[:5], row(10.01, 1.0)[:5], row(10.02, 1.5)[:5]], dtype=float)
    new = np.array([row(10.03, 0.8, db=(1, 0))], dtype=float)
    np.savez(tmp_path / "a_old.npz", meta=old)
    np.savez(tmp_path / "b_new.npz", meta=new)
    meta = pfc.load_meta(str(tmp_path))
    assert meta.shape == (4, 11)
    assert np.isnan(meta[:3, 5:]).all()        # the flags of the old rows are unknown
    assert not np.isnan(meta[3]).any()         # the new row keeps its values


def test_deduplicate_empty_window():
    # nothing passes the window (flux below 3 uJy), so I still expect an (0, 11) array
    meta = np.array([row(10.0, 0.5, f1=1.0), row(10.01, 2.5)], dtype=float)
    out = pfc.deduplicate(pfc.pair_window(meta))
    assert out.shape == (0, 11)


def test_shares_and_missing_line(tmp_path, capsys, monkeypatch):
    _write(tmp_path)
    monkeypatch.setattr(sys, "argv", ["pair_flag_check.py", "--dir", str(tmp_path)])
    pfc.main()
    out = capsys.readouterr().out
    assert "pairs after the window and deduplication: 4" in out
    assert "rows with a missing deblended flag: 1" in out   # the NaN row is counted there
    total = next(line.split() for line in out.splitlines() if line.startswith("0.3-2.01"))
    # n, deblended any, deblended both, bit2 any, bit2 both, any and bit2, both but no bit2
    assert [float(x) for x in total[1:]] == [4, 50.0, 25.0, 50.0, 25.0, 50.0, 0.0]
    first_bin = next(line.split() for line in out.splitlines() if line.startswith("0.3-1.0"))
    assert float(first_bin[1]) == 2            # a and d sit below 1 arcsec
    assert float(first_bin[2]) == 50.0         # only a is deblended there (the NaN row is not)
