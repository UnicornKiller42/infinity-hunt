import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("limit_from_logs", Path(__file__).parent.parent / "scripts" / "limit_from_logs.py")
lim = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lim)

LOG = "162498 sources, 100 pairs\nmining with 30 real pairs as negatives, scoring 30 others\n30 scored, 2 above a logit of 2.2 -> x.csv\n"


def test_parse_log():
    assert lim.parse_log(LOG) == (100, 30)
    assert lim.parse_log("Traceback ...") is None


def test_effective_area_counts_half_of_the_inside_pairs():
    full = 3.141592653589793 * (18 / 60) ** 2
    assert abs(lim.effective_area_deg2([LOG], 18) - full * 0.6 / 2) < 1e-9
    assert lim.effective_area_deg2(["crash"], 18) == 0.0


def test_truncated_log_is_not_counted():
    assert lim.parse_log(LOG + "\npairs truncated: kept 400 of 650") is None
    assert lim.effective_area_deg2([LOG + "\npairs truncated: kept 400 of 650"], 18) == 0.0
