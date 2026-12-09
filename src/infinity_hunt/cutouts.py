"""Cutouts from big survey mosaics without downloading the whole file.

Euclid Q1 VIS tiles are ~1.4 GB each, but the server supports range requests,
so astropy can read just the rows around a position. Open a tile once and cut
many positions from it, otherwise the connection setup dominates.
"""
from __future__ import annotations

import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.nddata import Cutout2D
from astropy.wcs import WCS
import astropy.units as u

EUCLID_Q1_COLLECTION = "euclid_DpdMerBksMosaic"


def euclid_vis_tiles(ra: float, dec: float, radius_arcsec: float = 10.0) -> list[str]:
    """URLs of the Euclid Q1 VIS science mosaics covering a position (IRSA SIA)."""
    from astroquery.ipac.irsa import Irsa

    pos = SkyCoord(ra * u.deg, dec * u.deg)
    tab = Irsa.query_sia(pos=(pos, radius_arcsec * u.arcsec), collection=EUCLID_Q1_COLLECTION)
    keep = (tab["instrument_name"] == "VIS") & (tab["dataproduct_subtype"] == "science")
    return [str(r["access_url"]) for r in tab[keep]]


COSMOS_WEB_BASE = (
    "https://irsa.ipac.caltech.edu/data/COSMOS/images/COSMOS-Web_Jan24/NIRCam/v0.8/sci_mosaics"
)
COSMOS_WEB_BANDS = ("f115w", "f150w", "f277w", "f444w")
COSMOS_WEB_TILES = tuple(f"{r}{i}" for r in "AB" for i in range(1, 11))


def cosmos_web_url(band: str, tile: str) -> str:
    """URL of one COSMOS-Web NIRCam science mosaic (30 mas, v0.8, ~1.9 GB, range requests work)."""
    if band not in COSMOS_WEB_BANDS or tile not in COSMOS_WEB_TILES:
        raise ValueError(f"unknown band/tile: {band} {tile}")
    return f"{COSMOS_WEB_BASE}/mosaic_nircam_{band}_COSMOS-Web_30mas_{tile}_v0_8_sci.fits"


def cutouts_from_tile(path_or_url: str, positions, size_px: int = 128, remote: bool = False):
    """Cut ``size_px`` squares around ``positions`` (list of (ra, dec) in deg).

    Returns a list of (data, wcs) with None for positions that fall outside the tile.
    ``remote=True`` reads over HTTP with range requests.
    """
    kw = {"use_fsspec": True, "fsspec_kwargs": {"block_size": 1 << 20}} if remote else {}
    out = []
    with fits.open(path_or_url, **kw) as hdul:
        hdu = hdul[0] if hdul[0].data is not None or hdul[0].header.get("NAXIS", 0) else hdul[1]
        wcs = WCS(hdu.header)
        for ra, dec in positions:
            c = SkyCoord(ra * u.deg, dec * u.deg)
            try:
                cut = Cutout2D(hdu.section, c, size_px, wcs=wcs, mode="strict")
            except Exception:  # outside the tile or partly off the edge
                out.append(None)
                continue
            out.append((np.asarray(cut.data, dtype=np.float32), cut.wcs))
    return out
