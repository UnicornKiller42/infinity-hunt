"""Cone searches through TAP services (HEASARC, IRSA) for tables that are not on VizieR.

Only tables confirmed in docs/XRAY_RADIO.md are listed in TAP_TABLES.
"""
from __future__ import annotations

import csv
import io
import math

import requests

HEASARC_TAP = "https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync"
IRSA_TAP = "https://irsa.ipac.caltech.edu/TAP/sync"
TOP = 500  # rows of one cone search that are kept; cone_search_tap asks for one more, so that an extra row shows truncation

# name -> (service url, table, columns). Positions are in degrees.
TAP_TABLES = {
    # eRASS1 main catalogue, 0.2-2.3 keV; b1_flux in erg/s/cm2, ra_pos_err in arcsec.
    "erass1main": (HEASARC_TAP, "erass1main", ["ra", "dec", "b1_flux", "ra_pos_err"]),
    # xmmssc is now 5XMM-DR15 (not 4XMM-DR14); ep_flux is EPIC 0.2-12 keV, error_radius in arcsec.
    "xmmssc": (HEASARC_TAP, "xmmssc", ["ra", "dec", "ep_flux", "error_radius"]),
    # Chandra COSMOS Legacy (Civano+2016); flux_s is the soft 0.5-2 keV flux.
    "cosmos_chandra_2016": (IRSA_TAP, "cosmos_chandra_2016", ["ra", "dec", "flux_s"]),
    # VLA-COSMOS 3 GHz (Smolcic+2017); flux in uJy.
    "cosmos_vla3ghz": (IRSA_TAP, "cosmos_vla3ghz", ["ra", "dec", "flux"]),
}


def build_query(table: str, ra: float, dec: float, radius_arcsec: float, columns: list[str],
                top: int | None = TOP) -> str:
    """ADQL text for a cone search: the columns of up to `top` rows (None: no limit) within the radius
    (given in arcsec) of the position. ra is normalised into [0, 360); NaN/inf or dec outside +-90 raise ValueError."""
    if not (math.isfinite(ra) and math.isfinite(dec) and math.isfinite(radius_arcsec)):
        raise ValueError(f"non-finite position or radius: ra={ra}, dec={dec}, radius={radius_arcsec}")
    if not -90.0 <= dec <= 90.0:
        raise ValueError(f"dec out of range: {dec}")
    if radius_arcsec < 0:
        raise ValueError(f"negative radius: {radius_arcsec}")
    if top is not None and top < 1:
        raise ValueError(f"top must be positive: {top}")
    ra = ra % 360.0
    if ra >= 360.0:  # tiny negative ra rounds up to 360.0
        ra = 0.0
    radius_deg = radius_arcsec / 3600.0
    limit = f"TOP {int(top)} " if top is not None else ""
    return (
        f"SELECT {limit}{', '.join(columns)} FROM {table} "
        f"WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {radius_deg:.8g}))"
    )


def parse_csv(text: str) -> list[dict]:
    """Rows of a TAP CSV answer (header line, then data) as dicts of strings.

    A header without any data is zero sources. Raises ValueError for an XML/VOTable error document and for
    a reply without a header with ra and dec columns (empty body, comment or error line)."""
    if text.lstrip().startswith("<"):
        raise ValueError(f"TAP service returned XML instead of CSV: {text.strip()[:200]}")
    reader = csv.DictReader(io.StringIO(text))
    header = {(h or "").strip().lower() for h in (reader.fieldnames or [])}
    if not {"ra", "dec"} <= header:  # no header means a failed query, not zero sources
        raise ValueError(f"TAP answer lacks ra/dec columns: {text.strip()[:200]!r}")
    return [dict(row) for row in reader]


def cone_search_tap(service_url: str, table: str, ra: float, dec: float, radius_arcsec: float,
                    columns: list[str], timeout: float = 60) -> list[dict]:
    """Run the cone search on a TAP sync service and return the rows."""
    data = {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
            "QUERY": build_query(table, ra, dec, radius_arcsec, columns, top=TOP + 1)}
    r = requests.post(service_url, data=data, timeout=timeout)
    r.raise_for_status()
    return parse_csv(r.text)


def lookup_registered(name: str, ra: float, dec: float, radius_arcsec: float = 2.0) -> list[dict]:
    """Cone search of one table from TAP_TABLES by its short name."""
    url, table, columns = TAP_TABLES[name]
    return cone_search_tap(url, table, ra, dec, radius_arcsec, columns)
