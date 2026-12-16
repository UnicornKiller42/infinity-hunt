"""Cone searches of X-ray and radio catalogues through the VizieR ASU interface (CfA mirror).

The CDS server was not reachable from here, the CfA mirror answers the same URLs. Tables per field are
in docs/XRAY_RADIO.md. The returned rows are dicts of strings as VizieR prints them.
"""
from __future__ import annotations

import requests

BASE = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"

# (field, kind) -> tables to try, in order. Table ids are VizieR ids.
TABLES = {
    ("fornax", "xray"): ["J/ApJS/228/2/sources", "IX/70/csc21mas", "IX/69/xmm4d13s"],
    ("fornax", "radio"): ["J/ApJS/205/13/table3", "J/MNRAS/453/4020/atlasdr3", "J/ApJS/255/30/comp"],
    ("south", "xray"): ["IX/70/csc21mas", "J/A+A/682/A34/erass1-m"],
    ("south", "radio"): ["J/other/PASA/41.3/sourcesm", "J/other/PASA/38.58"],
    ("north", "xray"): ["J/MNRAS/446/911/mainscat", "IX/70/csc21mas"],
    ("north", "radio"): ["J/ApJS/255/30/comp"],
}


def field_of(ra: float, dec: float) -> str:
    """Which Euclid Deep Field a position belongs to, from its rough centre."""
    if dec > 50:
        return "north"
    return "fornax" if dec > -40 else "south"


def parse_tsv(text: str) -> list[dict]:
    """Rows of a VizieR asu-tsv answer: comment lines start with #, then names, units, dashes, data."""
    lines = [l for l in text.splitlines() if l.strip() and not l.startswith("#")]
    if len(lines) < 3:
        return []
    names = [n.strip() for n in lines[0].split("\t")]
    return [dict(zip(names, (v.strip() for v in l.split("\t")))) for l in lines[3:]]


def cone(table: str, ra: float, dec: float, radius_arcsec: float, max_rows: int = 20, timeout: float = 60) -> list[dict]:
    params = {"-source": table, "-c": f"{ra},{dec}", "-c.rs": radius_arcsec, "-out.max": max_rows, "-out.add": "_r"}
    r = requests.get(BASE, params=params, timeout=timeout)
    r.raise_for_status()
    return parse_tsv(r.text)


def lookup(ra: float, dec: float, kind: str, radius_arcsec: float = 2.0, field: str | None = None) -> list[tuple[str, dict]]:
    """Hits within the radius in the tables of the field, as (table, row), for 'xray' or 'radio'."""
    field = field or field_of(ra, dec)
    hits = []
    for table in TABLES[(field, kind)]:
        try:
            hits += [(table, row) for row in cone(table, ra, dec, radius_arcsec)]
        except requests.RequestException:
            continue
    return hits
