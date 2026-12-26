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
    for attempt in range(4):
        try:
            with urlopen(url, timeout=600) as r:
                text = r.read().decode()
            if not text.strip() or text.lstrip().startswith(("<", "#")):  # empty or an error page instead of CSV
                raise OSError(f"no CSV in the answer: {text[:300]!r}")
            return text
        except (TimeoutError, OSError):
            # IRSA is sometimes slow for minutes, a retry usually works
            if attempt == 3:
                raise


def cone(catalog: str, ra: float, dec: float, radius_arcsec: float) -> dict[str, np.ndarray]:
    """All rows of ``catalog`` within ``radius_arcsec`` of (ra, dec), as a dict of columns (ra, dec as floats)."""
    q = (f"SELECT * FROM {catalog} WHERE CONTAINS(POINT('ICRS',ra,dec),"
         f"CIRCLE('ICRS',{ra},{dec},{radius_arcsec / 3600}))=1")
    text = _fetch(q)
    reader = csv.DictReader(io.StringIO(text))
    if not {"ra", "dec"} <= set(reader.fieldnames or []):  # no header means an error, not zero sources
        raise ValueError(f"{catalog}: answer lacks ra/dec columns: {text[:300]!r}")
    rows = list(reader)
    cols = rows[0].keys() if rows else ["ra", "dec"]
    out = {c: np.array([r[c] for r in rows]) for c in cols}
    for c in ("ra", "dec"):
        out[c] = out[c].astype(float)
    return out


def xray_and_radio(ra: float, dec: float, radius_arcsec: float) -> dict[str, dict[str, np.ndarray]]:
    """Chandra and VLA 3 GHz sources around a position."""
    return {"xray": cone(XRAY, ra, dec, radius_arcsec), "radio": cone(RADIO, ra, dec, radius_arcsec)}


def close_pairs(ra, dec, min_sep_arcsec: float = 0.3, max_sep_arcsec: float = 2.0, flux=None, min_flux: float = 0.0):
    """Pairs of catalogue sources whose separation lies in a range, as (i, j, sep_arcsec, mid_ra, mid_dec).

    A figure eight is two cores about an arcsec apart, so these are the only places a cutout is worth
    fetching, which is far cheaper than scanning every pixel of a tile. ``flux`` and ``min_flux`` drop faint
    sources first. Uses a flat approximation around the median position, fine for a patch of a few arcmin.
    """
    from scipy.spatial import cKDTree

    ra, dec = np.asarray(ra, float), np.asarray(dec, float)
    keep = np.arange(len(ra)) if flux is None else np.nonzero(np.asarray(flux, float) >= min_flux)[0]
    if len(keep) < 2:
        return []
    # Unwrap RA around the first kept source so pairs straddling RA = 0/360 stay together; sources within
    # 180 deg of it are untouched, so away from the wrap the numbers equal the plain formula bit for bit.
    d = ra - ra[keep][0]
    ra = ra + 360.0 * (d < -180.0) - 360.0 * (d > 180.0)
    ra0, dec0 = np.median(ra[keep]), np.median(dec[keep])
    k = np.cos(np.radians(dec0)) * 3600
    xy = np.stack([(ra[keep] - ra0) * k, (dec[keep] - dec0) * 3600], axis=1)
    out = []
    for a, b in cKDTree(xy).query_pairs(max_sep_arcsec):
        sep = float(np.hypot(*(xy[a] - xy[b])))
        if sep >= min_sep_arcsec:
            i, j = int(keep[a]), int(keep[b])
            mid = float((ra[i] + ra[j]) / 2)
            if not 0.0 <= mid < 360.0:  # only wrapped or out-of-range input is touched
                mid %= 360.0
            out.append((i, j, sep, mid, float((dec[i] + dec[j]) / 2)))
    return out
