from infinity_hunt.vizier import field_of, parse_tsv

SAMPLE = """#
#Table with a comment
RAJ2000\tDEJ2000\tFFB\tVizieR_r
deg\tdeg\tmW/m2\tarcs
------\t------\t------\t------
53.1234\t-27.8123\t1.2e-16\t0.45
53.1240\t-27.8120\t\t1.80
"""


def test_parse_tsv_rows_and_missing_values():
    rows = parse_tsv(SAMPLE)
    assert len(rows) == 2
    assert rows[0]["RAJ2000"] == "53.1234" and rows[1]["FFB"] == ""


def test_parse_tsv_of_an_empty_answer():
    assert parse_tsv("#\n#no rows\n") == []


def test_field_of_the_three_deep_fields():
    assert field_of(267.0, 66.4) == "north"
    assert field_of(53.1, -28.1) == "fornax"
    assert field_of(61.2, -48.4) == "south"
