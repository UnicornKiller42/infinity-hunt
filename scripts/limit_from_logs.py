"""Upper limit on figure eights per square degree from the logs of many scan_pairs.py runs.

Usage: python scripts/limit_from_logs.py LOG... [--radius 18] [--found 0] [--completeness 0.5]

Each log says how many pairs the catalogue has in the circle and how many were scored. With --mine only
every second pair is scored, and pairs outside the tile are dropped, so the effective area is the circle
area times 2 * scored / pairs, halved because half of the inside pairs are negatives that were not judged.
Circles that overlap count twice, so this is a rough area, good to a few tens of percent.
"""
import argparse
import math
import re

from infinity_hunt.rate import surface_density_limit


def parse_log(text: str):
    """(pairs in the circle, pairs scored) from a scan_pairs log, or None if the run did not finish or
    kept only part of the pairs (--max-pairs), since the circle would then be credited as fully searched."""
    if "pairs truncated" in text:
        return None
    m1 = re.search(r"(\d+) sources, (\d+) pairs", text)
    m2 = re.search(r"(\d+) scored, (\d+) above", text)
    if not (m1 and m2):
        return None
    return int(m1.group(2)), int(m2.group(1))


def effective_area_deg2(logs, radius_arcmin: float) -> float:
    circle = math.pi * (radius_arcmin / 60) ** 2
    area = 0.0
    for t in logs:
        r = parse_log(t)
        if r is None or r[0] == 0:
            continue
        pairs, scored = r
        inside = min(1.0, 2 * scored / pairs)
        area += circle * inside / 2
    return area


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("logs", nargs="+")
    ap.add_argument("--radius", type=float, default=18.0, help="arcmin, as used in the runs")
    ap.add_argument("--found", type=int, default=0, help="confirmed figure eights")
    ap.add_argument("--completeness", type=float, default=0.5, help="assumed share of real ones the chain finds")
    a = ap.parse_args()
    area = effective_area_deg2([open(p).read() for p in a.logs], a.radius)
    lim = surface_density_limit(a.found, area, a.completeness)
    print(f"effective area {area:.2f} deg2, 95% upper limit {lim:.2f} per deg2 at completeness {a.completeness}")


if __name__ == "__main__":
    main()
