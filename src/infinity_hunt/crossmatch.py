"""Gap test and catalogue matching.

A source is a gap candidate if it lies near the midpoint of the two cores
and outside a ring radius of each core, i.e. it is between the cores and
not inside either.
"""
from __future__ import annotations

import numpy as np


def gap_test(
    core1: tuple[float, float],
    core2: tuple[float, float],
    source: tuple[float, float],
    ring_radius: float,
    max_axis_frac: float = 0.35,
    max_perp_frac: float = 0.25,
) -> bool:
    """True if ``source`` is in the gap.

    Coordinates share one flat frame (pixels, or arcsec on a tangent plane).
    ``max_axis_frac``: allowed offset from midpoint along the core axis,
    as a fraction of separation. ``max_perp_frac``: allowed perpendicular offset.
    The source must also be more than ``ring_radius`` * 0.5 from each core, so
    a nucleus sitting inside a core does not count.
    """
    c1, c2, s = map(np.asarray, (core1, core2, source))
    sep_vec = c2 - c1
    sep = float(np.hypot(*sep_vec))
    if sep == 0:
        return False
    u = sep_vec / sep
    mid = (c1 + c2) / 2
    d = s - mid
    axial = float(d @ u)
    perp = float(abs(d[0] * u[1] - d[1] * u[0]))
    if abs(axial) > max_axis_frac * sep or perp > max_perp_frac * sep:
        return False
    if min(np.hypot(*(s - c1)), np.hypot(*(s - c2))) < 0.5 * ring_radius:
        return False
    return True


def gap_candidates(core1, core2, sources, ring_radius, **kw):
    """Indices of ``sources`` (N,2 array) that pass the gap test."""
    return [i for i, s in enumerate(sources) if gap_test(core1, core2, tuple(s), ring_radius, **kw)]


def match_catalogue(ra_deg: float, dec_deg: float, cat_ra, cat_dec, radius_arcsec: float):
    """Indices of catalogue entries within ``radius_arcsec`` of a position (astropy)."""
    from astropy import units as u
    from astropy.coordinates import SkyCoord

    centre = SkyCoord(ra_deg * u.deg, dec_deg * u.deg)
    cat = SkyCoord(np.asarray(cat_ra) * u.deg, np.asarray(cat_dec) * u.deg)
    return np.where(centre.separation(cat) < radius_arcsec * u.arcsec)[0]


def _flat_frame(core1, core2):
    """Function that puts (ra, dec) in degrees on a flat plane (arcsec) around the midpoint of two cores."""
    ra0 = (core1[0] + core2[0]) / 2
    if abs(core1[0] - core2[0]) > 180.0:  # the cores are on both sides of RA 0/360
        ra0 = (ra0 + 180.0) % 360.0
    dec0 = (core1[1] + core2[1]) / 2
    k = np.cos(np.radians(dec0)) * 3600

    def flat(ra, dec):
        d = np.asarray(ra) - ra0
        d = d - 360.0 * np.round(d / 360.0)  # subtracts exactly 0 away from the wrap
        return np.stack([d * k, (np.asarray(dec) - dec0) * 3600], axis=-1)

    return flat


def gap_sources(core1, core2, cat_ra, cat_dec, ring_radius_arcsec: float | None = None, **kw):
    """Indices of catalogue sources that sit in the gap between two cores given on the sky.

    ``core1`` and ``core2`` are (ra, dec) in degrees. Positions are put on a flat plane around the midpoint
    (arcsec, ra scaled by cos dec), then the gap test runs. Without ``ring_radius_arcsec`` it is taken as
    the core separation divided by 2.1, the middle of what the generator plants.
    """
    cat_ra, cat_dec = np.asarray(cat_ra, float), np.asarray(cat_dec, float)
    flat = _flat_frame(core1, core2)
    c1, c2 = flat(*core1), flat(*core2)
    if ring_radius_arcsec is None:
        ring_radius_arcsec = float(np.hypot(*(c2 - c1))) / 2.1
    return gap_candidates(tuple(c1), tuple(c2), flat(cat_ra, cat_dec), ring_radius_arcsec, **kw)


COUNTERPART_MODES = ("gap", "nuclei", "either")


def counterpart_hypothesis(
    core1: tuple[float, float],
    core2: tuple[float, float],
    source: tuple[float, float],
    ring_radius: float,
    mode: str = "gap",
    nucleus_frac: float = 0.15,
    **kw,
) -> str | None:
    """Say which hypothesis a counterpart fits, or None if it fits none.

    The first Infinity paper puts one AGN in the gap between the two nuclei. The Cosmic Owl paper puts one AGN
    on each nucleus. I keep both readings available. ``mode='gap'`` is the old behaviour and only runs
    ``gap_test``. ``mode='nuclei'`` accepts a source within ``nucleus_frac`` * separation of a core.
    ``mode='either'`` checks the gap first and then the nuclei. The labels are 'gap', 'nucleus_a' (core1)
    and 'nucleus_b' (core2). If a source is inside both nucleus circles I take the closer core, and core1
    on an exact tie. Extra keywords go to ``gap_test``.
    """
    if mode not in COUNTERPART_MODES:
        raise ValueError(f"mode must be one of {COUNTERPART_MODES}, got {mode!r}")
    if mode in ("gap", "either") and gap_test(core1, core2, source, ring_radius, **kw):
        return "gap"
    if mode == "gap":
        return None
    c1, c2, s = map(np.asarray, (core1, core2, source))
    sep = float(np.hypot(*(c2 - c1)))
    if sep == 0:
        return None
    d1, d2 = float(np.hypot(*(s - c1))), float(np.hypot(*(s - c2)))
    limit = nucleus_frac * sep
    if min(d1, d2) > limit:
        return None
    return "nucleus_a" if d1 <= d2 else "nucleus_b"


def counterpart_sources(core1, core2, cat_ra, cat_dec, ring_radius_arcsec: float | None = None,
                        mode: str = "gap", nucleus_frac: float = 0.15, **kw):
    """List of (index, hypothesis) for catalogue sources that fit the chosen reading of a pair.

    Same sky set-up as ``gap_sources``, which I leave untouched. With ``mode='gap'`` the indices are exactly
    those of ``gap_sources``, each labelled 'gap'.
    """
    if mode not in COUNTERPART_MODES:
        raise ValueError(f"mode must be one of {COUNTERPART_MODES}, got {mode!r}")
    cat_ra, cat_dec = np.asarray(cat_ra, float), np.asarray(cat_dec, float)
    flat = _flat_frame(core1, core2)
    c1, c2 = tuple(flat(*core1)), tuple(flat(*core2))
    if ring_radius_arcsec is None:
        ring_radius_arcsec = float(np.hypot(c2[0] - c1[0], c2[1] - c1[1])) / 2.1
    out = []
    for i, s in enumerate(flat(cat_ra, cat_dec)):
        h = counterpart_hypothesis(c1, c2, tuple(s), ring_radius_arcsec, mode, nucleus_frac, **kw)
        if h is not None:
            out.append((i, h))
    return out
