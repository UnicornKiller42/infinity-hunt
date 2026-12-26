"""Cone searches of X-ray and radio catalogues through the VizieR ASU interface (CfA mirror).

The CDS server was not reachable from here, the CfA mirror answers the same URLs. Tables per field are
in docs/XRAY_RADIO.md. The returned rows are dicts of strings as VizieR prints them.
"""
from __future__ import annotations

import math
import re

import requests

BASE = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
MAX_ROWS = 20  # rows of one cone search that are kept; cone asks for one more, so that an extra row shows truncation

# (field, kind) -> tables to try, in order. Table ids are VizieR ids.
TABLES = {
    ("fornax", "xray"): ["J/ApJS/228/2/sources", "IX/70/csc21mas", "IX/69/xmm4d13s"],
    ("fornax", "radio"): ["J/ApJS/205/13/table3", "J/MNRAS/453/4020/atlasdr3", "J/ApJS/255/30/comp"],
    ("south", "xray"): ["IX/70/csc21mas", "J/A+A/682/A34/erass1-m"],
    ("south", "radio"): ["J/other/PASA/41.3/sourcesm", "J/other/PASA/38.58"],
    ("north", "xray"): ["J/MNRAS/446/911/mainscat", "IX/70/csc21mas"],
    ("north", "radio"): ["J/ApJS/255/30/comp"],
    # COSMOS: only tables confirmed in docs/XRAY_RADIO.md. Deep data are not on VizieR under a confirmed name:
    # TODO Chandra COSMOS Legacy (Civano+2016): HEASARC 'clscat' / IRSA 'cosmos_chandra_2016', not VizieR
    # VLA-COSMOS 3 GHz (Smolcic+2017) 'J/A+A/602/A1/table1' is confirmed (RAJ2000, DEJ2000, Flux uJy, rms uJy/beam)
    # TODO MIGHTEE COSMOS (Heywood+2022): no table name confirmed
    # TODO 4XMM-DR14: VizieR name unconfirmed (IX/69/xmm4d13s is DR13)
    ("cosmos", "xray"): ["IX/70/csc21mas", "J/A+A/682/A34/erass1-m"],
    ("cosmos", "radio"): ["J/A+A/602/A1/table1", "J/ApJS/255/30/comp", "J/other/PASA/41.3/sourcesm"],
    # Wide sky outside every deep field: only tables with confirmed names that are not tied to one field.
    # TODO EMU (ASKAP): no table name confirmed; HEASARC eRASS1 name unverified
    ("wide", "xray"): ["IX/70/csc21mas", "J/A+A/682/A34/erass1-m"],  # CSC only has the fields Chandra pointed at
    ("wide", "radio"): ["J/other/PASA/41.3/sourcesm", "J/other/PASA/38.58"],
}

# Deep-field centres (RA, Dec) and the radius in degrees inside which a position belongs to the field.
FIELD_CENTRES = {
    "cosmos": (150.12, 2.21, 1.5),
    "north": (267.0, 66.4, 5.0),
    "fornax": (53.1, -28.1, 5.0),
    "south": (61.2, -48.4, 5.0),
}


def _sep_deg(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    r1, d1, r2, d2 = map(math.radians, (ra1, dec1, ra2, dec2))
    a = math.sin((d2 - d1) / 2) ** 2 + math.cos(d1) * math.cos(d2) * math.sin((r2 - r1) / 2) ** 2
    return math.degrees(2 * math.asin(min(1.0, math.sqrt(a))))


def field_of(ra: float, dec: float) -> str:
    """Deep field a position lies in ('cosmos', 'north', 'fornax', 'south'), else 'wide' (wide-sky tables only)."""
    for name, (fra, fdec, radius) in FIELD_CENTRES.items():
        if _sep_deg(ra, dec, fra, fdec) <= radius:
            return name
    return "wide"


def parse_tsv(text: str) -> list[dict]:
    """Rows of a VizieR asu-tsv answer. Comment lines start with #; each table is a block of lines between
    comment runs: names, units, dashes, data. Several tables in one answer give several blocks, each parsed on its own."""
    blocks: list[list[str]] = [[]]
    for line in text.splitlines():
        if line.startswith("#"):
            if blocks[-1]:
                blocks.append([])
        elif line.strip():
            blocks[-1].append(line)
    rows: list[dict] = []
    for lines in blocks:
        if len(lines) < 3:
            continue
        names = [n.strip() for n in lines[0].split("\t")]
        # data start after the dashes row; a blank units row is dropped above, so lines[3:] would lose a data row
        start = next((i + 1 for i in range(1, min(3, len(lines))) if all(set(c.strip()) == {"-"} for c in lines[i].split("\t"))), 3)
        rows += [dict(zip(names, (v.strip() for v in l.split("\t")))) for l in lines[start:]]
    return rows


def looks_like_garbage(text: str) -> bool:
    """True for an HTML or VOTable/XML error page where a TSV table was expected."""
    head = text.lstrip()[:200].lower()
    return head.startswith("<") or "<html" in head or "<?xml" in head or "<votable" in head


# comment lines that report a failure, and comment lines that show that a table was looked up
_ERROR_LINE = re.compile(r"^#\s*(INFO\s+)?(QUERY_STATUS\W+ERROR|Error\s*=|ERROR\b|\*{4})", re.M)
_TABLE_LINE = re.compile(r"^#\s*(RESOURCE=|Name:|Table\b|Column\b)", re.M)


def looks_like_error(text: str) -> bool:
    """True if a reply is not a table answer, so that it must not be counted as zero sources.

    That is an empty body, an HTML/XML page, a comment line that reports an error, plain text without the
    dashes row of a table, or comment lines only without any table metadata."""
    if not text.strip() or looks_like_garbage(text) or _ERROR_LINE.search(text):
        return True
    body = [line for line in text.splitlines() if line.strip() and not line.startswith("#")]
    if not body:
        return not _TABLE_LINE.search(text)
    return not any(all(c.strip() and set(c.strip()) == {"-"} for c in line.split("\t")) for line in body)


def cone(table: str, ra: float, dec: float, radius_arcsec: float, max_rows: int = MAX_ROWS + 1, timeout: float = 60) -> list[dict]:
    """Rows of one table within the radius. Raises ValueError if the answer is an error or not a TSV table.
    _RAJ2000/_DEJ2000 are requested so that positions exist even when the table prints sexagesimal ones."""
    params = {"-source": table, "-c": f"{ra},{dec}", "-c.rs": radius_arcsec, "-out.max": max_rows,
              "-out.add": "_r,_RAJ2000,_DEJ2000"}
    r = requests.get(BASE, params=params, timeout=timeout)
    r.raise_for_status()
    if looks_like_error(r.text):
        raise ValueError(f"{table}: answer is not a TSV table (error or empty reply): {r.text.strip()[:200]!r}")
    return parse_tsv(r.text)


def lookup_with_errors(ra: float, dec: float, kind: str, radius_arcsec: float = 2.0,
                       field: str | None = None) -> tuple[list[tuple[str, dict]], list[str]]:
    """Like lookup, but also returns the failures as text, one per failed table: (hits, errors)."""
    field = field or field_of(ra, dec)
    if (field, kind) not in TABLES:
        raise ValueError(f"unknown kind {kind!r} for field {field!r}: use 'xray' or 'radio'")
    hits: list[tuple[str, dict]] = []
    errors: list[str] = []
    for table in TABLES[(field, kind)]:
        try:
            rows = cone(table, ra, dec, radius_arcsec)
            hits += [(table, row) for row in rows]
            if len(rows) > MAX_ROWS:
                errors.append(f"vizier {table}: truncated at {MAX_ROWS} rows")
        except (requests.RequestException, ValueError) as exc:
            errors.append(f"vizier {table}: {exc}")
    return hits, errors


def lookup(ra: float, dec: float, kind: str, radius_arcsec: float = 2.0, field: str | None = None) -> list[tuple[str, dict]]:
    """Hits within the radius in the tables of the field, as (table, row), for 'xray' or 'radio'.
    Raises ValueError for an unknown kind. Failed tables are skipped here; use lookup_with_errors to see them."""
    return lookup_with_errors(ra, dec, kind, radius_arcsec, field)[0]
