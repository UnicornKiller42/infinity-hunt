"""The command line of scripts/limit_from_logs.py, which printed the Q1 areas quoted in docs/RESULTS.md (offline)."""
import importlib.util
import math
import pathlib
import sys

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "limit_from_logs.py"
spec = importlib.util.spec_from_file_location("limit_from_logs_cli", PATH)
lim = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lim)


def run(monkeypatch, capsys, *args):
    monkeypatch.setattr(sys, "argv", ["limit_from_logs.py", *map(str, args)])
    lim.main()
    return capsys.readouterr().out.strip()


def write_logs(tmp_path):
    texts = ["500 sources, 100 pairs\n30 scored, 0 above a logit of 2.2 -> a.csv\n",
             "900 sources, 200 pairs\n80 scored, 1 above a logit of 2.2 -> b.csv\n",
             "700 sources, 400 pairs\npairs truncated: kept 400 of 650\n150 scored, 0 above a logit of 2.2 -> c.csv\n",
             "Traceback (most recent call last):\n"]
    paths = [tmp_path / f"{k}.log" for k in range(len(texts))]
    for p, t in zip(paths, texts):
        p.write_text(t)
    return paths


def test_main_adds_up_the_finished_logs(tmp_path, monkeypatch, capsys):
    # shares 0.6 and 0.8 of an 18 arcmin circle, each halved; the truncated and the crashed run add nothing
    area = math.pi * 0.3 ** 2 * (0.6 + 0.8) / 2
    limit = -math.log(0.05) / (area * 0.5)
    out = run(monkeypatch, capsys, *write_logs(tmp_path))
    assert out == f"effective area {area:.2f} deg2, 95% upper limit {limit:.2f} per deg2 at completeness 0.5"


def test_main_passes_radius_and_completeness_on(tmp_path, monkeypatch, capsys):
    area = math.pi * 0.6 ** 2 * (0.6 + 0.8) / 2
    limit = -math.log(0.05) / (area * 0.8)
    out = run(monkeypatch, capsys, *write_logs(tmp_path), "--radius", 36, "--completeness", 0.8)
    assert out == f"effective area {area:.2f} deg2, 95% upper limit {limit:.2f} per deg2 at completeness 0.8"
