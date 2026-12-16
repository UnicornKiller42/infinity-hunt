"""Cutouts from a plain float32 FITS mosaic over HTTP with one small range request per image row.

``cutouts_from_tile(remote=True)`` goes through fsspec blocks of 1 MB, which pulls about 10 MB over the
network for a 64 px cutout. A 64 x 64 float32 cutout is 16 kB, so asking for exactly the bytes of each row
(in parallel, on one keep-alive connection pool) is far cheaper in data and time. Works for uncompressed
primary-HDU images with BITPIX -32, which is what the Euclid VIS mosaics are.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor

import numpy as np
import requests
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.wcs import WCS
import astropy.units as u

HEADER_CHUNK = 2880 * 10


def read_header(url: str, session: requests.Session) -> tuple[fits.Header, int]:
    """Header of the primary HDU and the byte offset of its data."""
    r = session.get(url, headers={"Range": f"bytes=0-{HEADER_CHUNK - 1}"}, timeout=120)
    r.raise_for_status()
    txt = r.content.decode("ascii", "ignore")
    cards = [txt[i : i + 80] for i in range(0, len(txt), 80)]
    end = next(i for i, c in enumerate(cards) if c.startswith("END"))
    header = fits.Header.fromstring("".join(cards[: end + 1]))
    offset = ((end * 80) // 2880 + 1) * 2880
    return header, offset


def _row(url, session, start, n_bytes, tries=4):
    for k in range(tries):
        try:
            r = session.get(url, headers={"Range": f"bytes={start}-{start + n_bytes - 1}"}, timeout=60)
            r.raise_for_status()
            if len(r.content) == n_bytes:
                return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
    raise IOError("short read")


def fast_cutouts(url: str, positions, size_px: int = 64, workers: int = 16):
    """(data, wcs) per position (ra, dec in deg), None when it falls outside or too near the edge."""
    with requests.Session() as session:
        session.mount("https://", requests.adapters.HTTPAdapter(pool_connections=workers, pool_maxsize=workers))
        header, offset = read_header(url, session)
        if header["BITPIX"] != -32 or header["NAXIS"] != 2 or "BSCALE" in header and header["BSCALE"] != 1:
            raise ValueError("fast_cutouts needs a plain float32 image")
        nx, ny = header["NAXIS1"], header["NAXIS2"]
        wcs = WCS(header)
        half = size_px // 2
        out = []
        with ThreadPoolExecutor(workers) as pool:
            for ra, dec in positions:
                x, y = wcs.world_to_pixel(SkyCoord(ra * u.deg, dec * u.deg))
                x, y = int(round(float(x))), int(round(float(y)))
                x0, y0 = x - half, y - half
                if x0 < 0 or y0 < 0 or x0 + size_px > nx or y0 + size_px > ny:
                    out.append(None)
                    continue
                starts = [offset + ((y0 + r) * nx + x0) * 4 for r in range(size_px)]
                rows = list(pool.map(lambda s: _row(url, session, s, size_px * 4), starts))
                data = np.frombuffer(b"".join(rows), dtype=">f4").reshape(size_px, size_px).astype(np.float32)
                out.append((data, wcs.slice((slice(y0, y0 + size_px), slice(x0, x0 + size_px)))))
    return out
