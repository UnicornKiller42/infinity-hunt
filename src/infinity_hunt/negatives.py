"""Random real cutouts from a tile, used as negatives and as backgrounds for injections."""
from __future__ import annotations

import numpy as np
from astropy.io import fits


def random_cutouts(path_or_url: str, n: int, size_px: int = 128, seed: int = 0,
                   remote: bool = False, max_bad_frac: float = 0.05, max_tries: int = 20):
    """Draw ``n`` random square cutouts, skipping ones that are mostly empty or NaN.

    Returns (array of shape (n, size, size), list of (x0, y0) pixel corners).
    Cutouts that are mostly empty sky edge are rejected, since the tile borders are padded with zeros.
    """
    rng = np.random.default_rng(seed)
    kw = {"use_fsspec": True, "fsspec_kwargs": {"block_size": 1 << 20}} if remote else {}
    cuts, corners = [], []
    with fits.open(path_or_url, **kw) as hdul:
        hdu = hdul[0] if hdul[0].header.get("NAXIS", 0) else hdul[1]
        ny, nx = hdu.shape
        tries = 0
        while len(cuts) < n and tries < n * max_tries:
            tries += 1
            x0 = int(rng.integers(0, nx - size_px))
            y0 = int(rng.integers(0, ny - size_px))
            data = np.asarray(hdu.section[y0 : y0 + size_px, x0 : x0 + size_px], dtype=np.float32)
            bad = np.mean(~np.isfinite(data) | (data == 0))
            if bad > max_bad_frac:
                continue
            cuts.append(data)
            corners.append((x0, y0))
    if len(cuts) < n:
        raise RuntimeError(f"only found {len(cuts)} usable cutouts out of {n} wanted")
    return np.stack(cuts), corners


def noise_sigma(x) -> float:
    """Noise of ``x`` from the median absolute deviation, NaN and inf pixels left out."""
    x = np.asarray(x)
    x = x[np.isfinite(x)]
    return 1.4826 * np.median(np.abs(x - np.median(x)))


def cutouts_at_hits(path: str, hits: list[dict], size_px: int = 64, scale: float = 1.0, max_n: int = 4000):
    """Cut ``size_px`` windows centred on scan hits (dicts with x, y in pixels), divided by ``scale``.

    Used to mine hard negatives: nearly everything a detector flags in a real tile is not a figure eight,
    so these make good negatives for the next round. Hits too close to the edge are skipped.
    """
    out = []
    with fits.open(path) as hdul:
        hdu = hdul[0] if hdul[0].header.get("NAXIS", 0) else hdul[1]
        ny, nx = hdu.shape
        for h in hits[:max_n]:
            x0, y0 = int(h["x"]) - size_px // 2, int(h["y"]) - size_px // 2
            if x0 < 0 or y0 < 0 or x0 + size_px > nx or y0 + size_px > ny:
                continue
            out.append(np.asarray(hdu.section[y0 : y0 + size_px, x0 : x0 + size_px], dtype=np.float32) / scale)
    return np.stack(out) if out else np.empty((0, size_px, size_px), np.float32)
