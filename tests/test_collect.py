import csv
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("collect_pairs", Path(__file__).parent.parent / "scripts" / "collect_pairs.py")
collect_pairs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(collect_pairs)


def _write(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ra", "dec", "logit"])
        w.writerows(rows)


def test_collect_drops_duplicates_and_low_scores(tmp_path):
    _write(tmp_path / "a.csv", [(10.0, 20.0, 5.0), (10.5, 20.0, 1.0)])
    _write(tmp_path / "b.csv", [(10.0, 20.00001, 7.0), (11.0, 21.0, 3.0)])
    scored, kept = collect_pairs.collect([tmp_path / "a.csv", tmp_path / "b.csv"])
    assert scored == 4
    assert [float(r["logit"]) for r in kept] == [7.0, 3.0]
