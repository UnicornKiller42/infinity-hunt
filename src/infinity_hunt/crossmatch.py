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
