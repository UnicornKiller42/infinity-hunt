"""One-cone density re-query of the Euclid DR1 wide-survey MER catalogue.

I asked for the density of sources above 3 uJy twice with different answers (1.0e4 per deg2 from flux_vis_psf,
2.75e4 from a published count that I only saw in a search summary). This script asks IRSA for one cone and
counts sources per deg2 above 3 uJy twice, once with flux_vis_psf and once with flux_detection_total, always with
spurious_flag = 0. Rows with a NaN flux never pass the cut, and I report how many there are, because they are
part of the area I divide by.

The default cone is the one of my earlier measurement (docs/PAIR_DENSITY_CHECK.md, /tmp/dr1/density_check.py):
RA 49.078, Dec -55.0, radius 0.25 deg, a normal field. One query, no loop.

Usage:
  python scripts/density_requery.py --dry-run
  python scripts/density_requery.py [--ra 49.078 --dec -55.0 --radius 0.25 --min-flux 3.0 --max-rows 150000
                                     --flux-cols flux_vis_psf flux_detection_total]

The service caps the number of rows it returns. I ask for max-rows and, if I get exactly that many, I say the
answer was truncated, because then the density is too low and must not be quoted.
"""
from __future__ import annotations

import argparse
import csv
import io
import math
import re
import sys
from urllib.parse import urlencode
from urllib.request import urlopen

TAP_SYNC = "https://irsa.ipac.caltech.edu/TAP/sync"
CATALOGUE = "euclid_dr1_mer_catalogue_wide_survey"
# Column name flux_detection_total is from my notes and not checked against the table schema (UNVERIFIED).
FLUX_COLS = ("flux_vis_psf", "flux_detection_total")


def build_query(ra: float, dec: float, radius_deg: float, flux_cols=FLUX_COLS) -> str:
    """ADQL for all rows in the cone. I make no flux cut here, because I want the NaN rows counted too.
    The column names go straight into the text, so I only accept plain identifiers."""
    for c in flux_cols:
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", c):
            raise ValueError(f"not a column name: {c!r}")
    columns = ("ra", "dec", *flux_cols, "spurious_flag")
    return (f"SELECT {', '.join(columns)} FROM {CATALOGUE} "
            f"WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {radius_deg}))")


def _fetch(query: str, max_rows: int) -> str:
    """CSV text of one synchronous TAP query. Same retry as src/infinity_hunt/catalogues.py, IRSA is sometimes slow."""
    url = TAP_SYNC + "?" + urlencode({"QUERY": query, "LANG": "ADQL", "FORMAT": "csv", "MAXREC": max_rows})
    for attempt in range(4):
        try:
            with urlopen(url, timeout=600) as r:
                text = r.read().decode()
            if text.lstrip().startswith("<?xml"):  # an error page instead of CSV
                raise OSError(text[:300])
            return text
        except (TimeoutError, OSError):
            if attempt == 3:
                raise
    raise OSError("unreachable")


def _num(s: str) -> float:
    try:
        return float(s)
    except ValueError:
        return float("nan")


def count_density(rows: list[dict], col: str, min_flux: float, area: float) -> tuple[int, int, float]:
    """(NaN rows, sources passing, per deg2) for one flux column. Pass means spurious_flag == 0 and flux >= min_flux.
    A flux of exactly min_flux passes, and a NaN flux never does."""
    nan = sum(1 for r in rows if math.isnan(_num(r[col])))
    good = sum(1 for r in rows if _num(r["spurious_flag"]) == 0 and _num(r[col]) >= min_flux)  # NaN >= x is False
    return nan, good, good / area


def truncation_message(n: int, cap: int) -> str:
    """Exactly cap rows back means the service stopped early, so I say so."""
    return "YES, do not quote the densities" if n >= cap else "no"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ra", type=float, default=49.078)
    p.add_argument("--dec", type=float, default=-55.0)
    p.add_argument("--radius", type=float, default=0.25, help="cone radius in degrees")
    p.add_argument("--min-flux", type=float, default=3.0, help="flux floor in uJy")
    p.add_argument("--max-rows", type=int, default=150000, help="row cap I ask the service for")
    p.add_argument("--flux-cols", nargs="+", default=list(FLUX_COLS), help="flux columns to count, one density each")
    p.add_argument("--dry-run", action="store_true", help="print the ADQL and exit without any network access")
    a = p.parse_args(argv)

    query = build_query(a.ra, a.dec, a.radius, a.flux_cols)
    if a.dry_run:
        print(query)
        print(f"# MAXREC={a.max_rows}, endpoint {TAP_SYNC}")
        return 0

    area = math.pi * a.radius ** 2  # flat approximation, fine for a quarter of a degree
    rows = list(csv.DictReader(io.StringIO(_fetch(query, a.max_rows))))
    n = len(rows)
    print(f"cone RA {a.ra} Dec {a.dec} radius {a.radius} deg, area {area:.4f} deg2")
    print(f"rows returned: {n}, row cap {a.max_rows}, truncated: {truncation_message(n, a.max_rows)}")
    for col in a.flux_cols:
        nan, good, dens = count_density(rows, col, a.min_flux, area)
        print(f"{col}: NaN rows {nan} ({nan / n:.0%})" if n else f"{col}: no rows")
        print(f"{col}: sources with spurious_flag = 0 and flux >= {a.min_flux} uJy: {good}, "
              f"{dens:.0f} per deg2 (no correction for the NaN rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
