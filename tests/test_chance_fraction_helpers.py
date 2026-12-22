"""scripts/chance_fraction.py helpers: read_csv, parse_list, pct (all offline)."""
import importlib.util
import pathlib

import pytest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "chance_fraction.py"
spec = importlib.util.spec_from_file_location("chance_fraction_t", PATH)
cf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cf)


def write(tmp_path, text):
    p = tmp_path / "counts.csv"
    p.write_text(text)
    return str(p)


def test_read_csv_with_header(tmp_path):
    bins, obs, shuf = cf.read_csv(write(tmp_path, "bin,observed,shuffled\n0.3-0.5,4,21.9\n0.5-1,127,101.5\n"))
    assert bins == ["0.3-0.5", "0.5-1"]
    assert obs == [4.0, 127.0]
    assert shuf == [21.9, 101.5]


def test_read_csv_without_header_and_blank_lines(tmp_path):
    bins, obs, shuf = cf.read_csv(write(tmp_path, "a,1,2\n\n  , \nb,3,4\n"))
    assert bins == ["a", "b"]
    assert obs == [1.0, 3.0]
    assert shuf == [2.0, 4.0]


def test_read_csv_ignores_extra_columns_and_strips_label(tmp_path):
    bins, obs, shuf = cf.read_csv(write(tmp_path, " x ,5,6,junk,more\n"))
    assert bins == ["x"]
    assert (obs, shuf) == ([5.0], [6.0])


def test_read_csv_too_few_columns(tmp_path):
    with pytest.raises(ValueError, match="line 1"):
        cf.read_csv(write(tmp_path, "a,1\n"))


def test_read_csv_non_number_after_first_line(tmp_path):
    with pytest.raises(ValueError, match="line 2"):
        cf.read_csv(write(tmp_path, "a,1,2\nb,x,3\n"))


def test_read_csv_empty_file_gives_empty_lists(tmp_path):
    assert cf.read_csv(write(tmp_path, "")) == ([], [], [])


def test_read_csv_missing_file(tmp_path):
    with pytest.raises(OSError):
        cf.read_csv(str(tmp_path / "nope.csv"))


def test_parse_list_basic_and_spaces():
    assert cf.parse_list("1, 2.5 ,3e1", "x") == [1.0, 2.5, 30.0]


def test_parse_list_skips_empty_items():
    assert cf.parse_list("1,,2,", "x") == [1.0, 2.0]
    assert cf.parse_list("", "x") == []


def test_parse_list_bad_value_names_the_option():
    with pytest.raises(ValueError, match="--observed"):
        cf.parse_list("1,abc", "--observed")


def test_pct_none_is_dash_of_same_width():
    assert cf.pct(None).strip() == "-"
    assert len(cf.pct(None)) == len(cf.pct(0.5))


def test_pct_values():
    assert cf.pct(0.546) == " 54.6%"
    assert cf.pct(1.0) == "100.0%"
    assert cf.pct(0.0) == "  0.0%"
