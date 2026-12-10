"""Slide a window over a mosaic and keep the positions the detector likes."""
from __future__ import annotations

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS


def scan_tile(path_or_url: str, score_fn, size_px: int = 64, stride: int = 32, threshold: float = 0.5,
              scale: float = 1.0, bin_factor: int = 1, remote: bool = False, batch: int = 256,
              max_bad_frac: float = 0.05, row_limit: int | None = None, row_start: int = 0):
    """Score every window of a tile and return the ones at or above ``threshold``.

    ``scale`` divides the pixels first (the noise of the image, so the flux scale matches the training
    data), ``bin_factor`` averages blocks of pixels so larger systems fit the window. ``size_px`` and
    ``stride`` are in binned pixels. Windows that are mostly empty or NaN are skipped, since the tile
    borders are padded. Returns a list of dicts with the window centre (x, y in full-resolution pixels),
    the sky position and the score. The tile is read one strip of rows at a time, ``row_start`` and
    ``row_limit`` pick the rows to scan (full resolution).
    """
    kw = {"use_fsspec": True, "fsspec_kwargs": {"block_size": 1 << 20}} if remote else {}
    hits, pending, pending_xy = [], [], []

    def flush():
        if not pending:
            return
        s = np.asarray(score_fn(np.stack(pending)))
        for sc, (x, y) in zip(s, pending_xy):
            if sc >= threshold:
                hits.append({"x": x, "y": y, "score": float(sc)})
        pending.clear(), pending_xy.clear()

    with fits.open(path_or_url, **kw) as hdul:
        hdu = hdul[0] if hdul[0].header.get("NAXIS", 0) else hdul[1]
        wcs = WCS(hdu.header)
        ny, nx = hdu.shape
        win = size_px * bin_factor
        step = stride * bin_factor
        for y0 in range(row_start, (ny if row_limit is None else min(ny, row_limit)) - win + 1, step):
            strip = np.asarray(hdu.section[y0 : y0 + win, :], dtype=np.float32)
            for x0 in range(0, nx - win + 1, step):
                w = strip[:, x0 : x0 + win]
                if np.mean(~np.isfinite(w) | (w == 0)) > max_bad_frac:
                    continue
                w = w / scale
                if bin_factor > 1:
                    w = w.reshape(size_px, bin_factor, size_px, bin_factor).mean((1, 3))
                pending.append(w)
                pending_xy.append((x0 + win // 2, y0 + win // 2))
                if len(pending) >= batch:
                    flush()
    flush()
    if hits:
        ra, dec = wcs.pixel_to_world_values([h["x"] for h in hits], [h["y"] for h in hits])
        for h, r, d in zip(hits, np.atleast_1d(ra), np.atleast_1d(dec)):
            h["ra"], h["dec"] = float(r), float(d)
    return hits
