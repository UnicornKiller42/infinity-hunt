"""Cutouts from big survey mosaics without downloading the whole file.

Euclid Q1 VIS tiles are ~1.4 GB each, but the server supports range requests,
so astropy can read just the rows around a position. Open a tile once and cut
many positions from it, otherwise the connection setup dominates.
"""
from __future__ import annotations

import gzip
import shutil
from pathlib import Path
from urllib.request import urlretrieve

import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.wcs import WCS
import astropy.units as u

EUCLID_Q1_COLLECTION = "euclid_DpdMerBksMosaic"


def euclid_vis_tiles(ra: float, dec: float, radius_arcsec: float = 10.0, collection: str = EUCLID_Q1_COLLECTION) -> list[str]:
    """URLs of the Euclid VIS science mosaics covering a position (IRSA SIA), Q1 by default, DR1 with
    ``collection="euclid_dr1_wide_DpdMerBksMosaic"``."""
    from astroquery.ipac.irsa import Irsa

    pos = SkyCoord(ra * u.deg, dec * u.deg)
    tab = Irsa.query_sia(pos=(pos, radius_arcsec * u.arcsec), collection=collection)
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
        # the header says where the image is; touching .data would read the whole tile (GBs over the network)
        hdu = hdul[0] if hdul[0].header.get("NAXIS", 0) else hdul[1]
        wcs = WCS(hdu.header)
        ny, nx = hdu.shape
        half = size_px // 2
        for ra, dec in positions:
            x, y = wcs.world_to_pixel(SkyCoord(ra * u.deg, dec * u.deg))
            x, y = int(round(float(x))), int(round(float(y)))
            x0, y0 = x - half, y - half
            if x0 < 0 or y0 < 0 or x0 + size_px > nx or y0 + size_px > ny:
                out.append(None)  # outside the tile or too close to the edge
                continue
            # slicing the section directly reads only these rows, Cutout2D on the
            # section pulled far more data (130 s instead of 2 s on a real tile)
            data = np.asarray(hdu.section[y0 : y0 + size_px, x0 : x0 + size_px], dtype=np.float32)
            out.append((data, wcs.slice((slice(y0, y0 + size_px), slice(x0, x0 + size_px)))))
    return out


ACS_BASE = "https://irsa.ipac.caltech.edu/data/COSMOS/images/acs_mosaic_2.0/tiles"
# 9 x 9 tiles, numbered in rows of twelve with the first nine of each row present
ACS_TILES = tuple(f"{12 * r + c:03d}" for r in range(1, 10) for c in range(1, 10))


def acs_tile_url(tile: str) -> str:
    """URL of one COSMOS ACS F814W 30 mas science tile (about 49 MB, gzipped, so no range requests)."""
    if tile not in ACS_TILES:
        raise ValueError(f"unknown ACS tile {tile!r}")
    return f"{ACS_BASE}/acs_I_030mas_{tile}_sci.fits.gz"


def fetch_acs_tile(tile: str, cache_dir: str | Path = "~/.cache/infinity-hunt") -> Path:
    """Download an ACS tile once, unzip it and return the plain FITS path, later calls reuse the file.

    Reading a gzipped tile decompresses all of it for every cutout (200 s each on a real tile),
    a plain file can be sliced in a fraction of a second.
    """
    cache = Path(cache_dir).expanduser()
    cache.mkdir(parents=True, exist_ok=True)
    gz = cache / Path(acs_tile_url(tile)).name
    path = gz.with_suffix("")
    if path.exists():
        return path
    if not gz.exists():
        part = gz.with_suffix(gz.suffix + ".part")
        urlretrieve(acs_tile_url(tile), part)
        part.rename(gz)
    part = path.with_suffix(".part")
    with gzip.open(gz, "rb") as src, open(part, "wb") as dst:
        shutil.copyfileobj(src, dst)
    part.rename(path)
    gz.unlink()
    return path
