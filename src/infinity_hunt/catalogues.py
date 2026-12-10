"""X-ray and radio sources around a position, from the COSMOS catalogues at IRSA.

astroquery fails on these tables (the VOTable has a precision astropy rejects), so this asks the TAP
service for CSV directly.
"""
from __future__ import annotations

import csv
import io
from urllib.parse import urlencode
from urllib.request import urlopen

import numpy as np

TAP_SYNC = "https://irsa.ipac.caltech.edu/TAP/sync"
XRAY = "cosmos_chandra_2016"
RADIO = "cosmos_vla3ghz"


def _fetch(query: str) -> str:
    url = TAP_SYNC + "?" + urlencode({"QUERY": query, "LANG": "ADQL", "FORMAT": "csv"})
    with urlopen(url, timeout=120) as r:
        return r.read().decode()


def cone(catalog: str, ra: float, dec: float, radius_arcsec: float) -> dict[str, np.ndarray]:
    """All rows of ``catalog`` within ``radius_arcsec`` of (ra, dec), as a dict of columns (ra, dec as floats)."""
    q = (f"SELECT * FROM {catalog} WHERE CONTAINS(POINT('ICRS',ra,dec),"
         f"CIRCLE('ICRS',{ra},{dec},{radius_arcsec / 3600}))=1")
    rows = list(csv.DictReader(io.StringIO(_fetch(q))))
    cols = rows[0].keys() if rows else ["ra", "dec"]
    out = {c: np.array([r[c] for r in rows]) for c in cols}
    for c in ("ra", "dec"):
        out[c] = out[c].astype(float)
    return out


def xray_and_radio(ra: float, dec: float, radius_arcsec: float) -> dict[str, dict[str, np.ndarray]]:
    """Chandra and VLA 3 GHz sources around a position."""
    return {"xray": cone(XRAY, ra, dec, radius_arcsec), "radio": cone(RADIO, ra, dec, radius_arcsec)}
