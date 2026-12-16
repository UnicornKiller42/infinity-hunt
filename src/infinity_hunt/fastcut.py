"""Cutouts from a plain float32 FITS mosaic over HTTP with one small range request per image row.

``cutouts_from_tile(remote=True)`` goes through fsspec blocks of 1 MB, which pulls about 10 MB over the
network for a 64 px cutout. A 64 x 64 float32 cutout is 16 kB, so asking for exactly the bytes of each row
(in parallel, on one keep-alive connection pool) is far cheaper in data and time. Works for uncompressed
primary-HDU images with BITPIX -32, which is what the Euclid VIS mosaics are.
"""
from __future__ import annotations

import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import requests
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.wcs import WCS
import astropy.units as u

HEADER_CHUNK = 2880 * 10


def resolve(url: str, session: requests.Session) -> str:
    """Follow the archive's redirect once, so the many small range requests go straight to the storage bucket.

    IRSA answers every request with a 302 to S3, and the redirecting front end throttles (503) long before S3 does.
    """
    r = session.get(url, headers={"Range": "bytes=0-0"}, allow_redirects=False, timeout=120)
    return r.headers["location"] if r.status_code in (301, 302, 303, 307, 308) else url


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


def _row(url, session, start, n_bytes, tries=6):
    for k in range(tries):
        try:
            r = session.get(url, headers={"Range": f"bytes={start}-{start + n_bytes - 1}"}, timeout=60)
            r.raise_for_status()
            if len(r.content) == n_bytes:
                return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2 ** k)  # a 503 means the server wants fewer requests at once
    raise IOError("short read")


def fast_cutouts(url: str, positions, size_px: int = 64, workers: int = 32):
    """(data, wcs) per position (ra, dec in deg), None when it falls outside or too near the edge."""
    with requests.Session() as session:
        session.mount("https://", requests.adapters.HTTPAdapter(pool_connections=4, pool_maxsize=workers))
        url = resolve(url, session)
        header, offset = read_header(url, session)
        if header["BITPIX"] != -32 or header["NAXIS"] != 2 or "BSCALE" in header and header["BSCALE"] != 1:
            raise ValueError("fast_cutouts needs a plain float32 image")
        nx, ny = header["NAXIS1"], header["NAXIS2"]
        wcs = WCS(header)
        half = size_px // 2
        boxes = []  # (x0, y0) per position, None when outside
        for ra, dec in positions:
            x, y = wcs.world_to_pixel(SkyCoord(ra * u.deg, dec * u.deg))
            x0, y0 = int(round(float(x))) - half, int(round(float(y))) - half
            inside = not (x0 < 0 or y0 < 0 or x0 + size_px > nx or y0 + size_px > ny)
            boxes.append((x0, y0) if inside else None)
        # every row of every cutout goes into one pool so the connections stay busy
        jobs = [offset + ((y0 + r) * nx + x0) * 4 for box in boxes if box for (x0, y0) in [box] for r in range(size_px)]
        with ThreadPoolExecutor(workers) as pool:
            rows = list(pool.map(lambda st: _row(url, session, st, size_px * 4), jobs))
        out, k = [], 0
        for box in boxes:
            if box is None:
                out.append(None)
                continue
            x0, y0 = box
            data = np.frombuffer(b"".join(rows[k : k + size_px]), dtype=">f4").reshape(size_px, size_px).astype(np.float32)
            k += size_px
            out.append((data, wcs.slice((slice(y0, y0 + size_px), slice(x0, x0 + size_px)))))
    return out


def random_sky_positions(url: str, n: int, size_px: int = 64, seed: int = 0, margin: int = 200):
    """``n`` random (ra, dec) positions inside a mosaic, away from its edge, for plain-background cutouts."""
    with requests.Session() as session:
        header, _ = read_header(resolve(url, session), session)
    rng = np.random.default_rng(seed)
    nx, ny = header["NAXIS1"], header["NAXIS2"]
    x = rng.integers(margin, nx - margin, n)
    y = rng.integers(margin, ny - margin, n)
    sky = WCS(header).pixel_to_world(x, y)
    return list(zip(sky.ra.deg, sky.dec.deg))
