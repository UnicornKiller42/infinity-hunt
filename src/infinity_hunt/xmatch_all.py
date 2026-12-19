"""One call that asks every X-ray and radio table that covers a position.

It joins the VizieR tables of the field (vizier.py) and the TAP tables (tap_lookup.py) into one flat list.
A missing counterpart is never a reason to rank a candidate lower (docs/XRAY_RADIO.md, Round 8): the surveys
are too shallow and too coarse for that, so rank_bonus only ever gives zero or more.
"""
from __future__ import annotations

import math

from . import tap_lookup, vizier

# TAP tables that cover a field: (short name in TAP_TABLES, kind, survey label, flux column, unit).
_TAP_ALL_SKY = [
    ("erass1main", "xray", "eRASS1", "b1_flux", "erg/s/cm2"),
    ("xmmssc", "xray", "XMM-SSC", "ep_flux", "erg/s/cm2"),
]
_TAP_BY_FIELD = {
    "cosmos": [
        ("cosmos_chandra_2016", "xray", "Chandra COSMOS Legacy", "flux_s", "erg/s/cm2"),
        ("cosmos_vla3ghz", "radio", "VLA-COSMOS 3GHz", "flux", "uJy"),
    ],
}

_RA_KEYS = ("RAJ2000", "_RAJ2000", "RA_ICRS", "RAICRS", "_RA", "RA", "ra")
_DEC_KEYS = ("DEJ2000", "_DEJ2000", "DE_ICRS", "DEICRS", "_DE", "DEC", "Dec", "dec")
_FLUX_KEYS = ("Fint", "Sint", "Stot", "Flux", "FX", "Fx", "FFB", "FB", "FSB", "Fluxb", "S1.4")
_PEAK_KEYS = ("Fpeak", "Speak")  # only used when no integrated flux exists; flagged by flux_kind="peak"


def _num(value) -> float | None:
    try:
        x = float(str(value).strip())
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def _first(row: dict, keys) -> float | None:
    for k in keys:
        if k in row and (x := _num(row[k])) is not None:
            return x
    return None


def _flux(row: dict, flux_keys, peak_keys=()) -> tuple[float | None, str | None]:
    """(flux, flux_kind): 'integrated' from flux_keys, else 'peak' from peak_keys, else (None, None)."""
    if (x := _first(row, flux_keys)) is not None:
        return x, "integrated"
    if (x := _first(row, peak_keys)) is not None:
        return x, "peak"
    return None, None


def _make(survey, table, kind, row, ra, dec, ra_keys, dec_keys, flux_keys, unit, peak_keys=()) -> dict:
    """One match dict; the separation is computed from the positions, so units of the catalogue do not matter."""
    mra, mdec = _first(row, ra_keys), _first(row, dec_keys)
    sep = vizier._sep_deg(ra, dec, mra, mdec) * 3600.0 if mra is not None and mdec is not None else None
    flux, flux_kind = _flux(row, flux_keys, peak_keys)
    return {"survey": survey, "table": table, "kind": kind, "ra": mra, "dec": mdec,
            "sep_arcsec": sep, "flux": flux, "flux_kind": flux_kind, "flux_unit": unit}


def _default_lookups() -> dict:
    return {"vizier": vizier.cone, "tap": tap_lookup.lookup_registered}


def _fetch(fn, name, ra, dec, radius_arcsec, label, errors):
    """Rows from one lookup, or None after recording the failure in errors (an exception, or a None answer)."""
    try:
        rows = fn(name, ra, dec, radius_arcsec)
    except Exception as exc:  # noqa: BLE001 - any failure of one table is only reported
        errors.append(f"{label} {name}: {exc}")
        return None
    if rows is None:
        errors.append(f"{label} {name}: lookup returned None")
        return None
    return rows


def lookup_all(ra: float, dec: float, radius_arcsec: float, lookups: dict | None = None):
    """Ask all tables covering the position and return (matches, errors).

    matches: flat list of dicts (survey, table, kind, ra, dec, sep_arcsec, flux, flux_kind, flux_unit), nearest first;
    rows with no position or outside radius_arcsec are dropped. flux_kind is 'integrated' or 'peak' (fallback).
    errors: text of every table that failed or returned more rows than its cap ("truncated"); one failing table never stops the others.
    lookups may replace the two callables: {"vizier": f(table, ra, dec, radius_arcsec) -> rows,
    "tap": f(name, ra, dec, radius_arcsec) -> rows}. By default the real network functions are used.
    """
    fns = {**_default_lookups(), **(lookups or {})}
    field = vizier.field_of(ra, dec)
    matches: list[dict] = []
    errors: list[str] = []

    for kind in ("xray", "radio"):
        for table in vizier.TABLES.get((field, kind), []):
            rows = _fetch(fns["vizier"], table, ra, dec, radius_arcsec, "vizier", errors)
            if rows is None:
                continue
            if len(rows) > vizier.MAX_ROWS:
                errors.append(f"vizier {table}: truncated at {vizier.MAX_ROWS} rows")
            # outside the try: a bug in _make (bad record shape) must raise, not be reported as a failed table
            matches += [_make(table, table, kind, r, ra, dec, _RA_KEYS, _DEC_KEYS, _FLUX_KEYS, "", _PEAK_KEYS) for r in rows]

    for name, kind, survey, flux_col, unit in _TAP_BY_FIELD.get(field, []) + _TAP_ALL_SKY:
        rows = _fetch(fns["tap"], name, ra, dec, radius_arcsec, "tap", errors)
        if rows is None:
            continue
        if len(rows) > tap_lookup.TOP:
            errors.append(f"tap {name}: truncated at {tap_lookup.TOP} rows")
        matches += [_make(survey, name, kind, r, ra, dec, ("ra",), ("dec",), (flux_col,), unit) for r in rows]

    # rows without a usable position, or farther away than the radius, are no matches
    matches = [m for m in matches if m["sep_arcsec"] is not None and m["sep_arcsec"] <= radius_arcsec + 1e-6]
    matches.sort(key=lambda m: m["sep_arcsec"])
    return matches, errors


# Assumed redshift for the luminosity check (the Infinity galaxy, docs/XRAY_RADIO.md Round 12).
ASSUMED_Z = 1.14
# Observed band (keV) of the X-ray flux column of each TAP survey (keys = survey label in _TAP_*). A match from a
# survey not in this table (e.g. VizieR rows, unit "") keeps the old behaviour: flux * 4 pi D_L^2, no conversion.
# A match may also carry its own "band_kev": (lo, hi), which wins over the table.
_BAND_KEV = {
    "eRASS1": (0.2, 2.3),
    "Chandra COSMOS Legacy": (0.5, 2.0),
    "XMM-SSC": (0.2, 12.0),
}
_GAMMA = 1.8  # assumed photon index of the AGN power law
_REST_BAND_KEV = (2.0, 10.0)
# Above this hard-band (rest 2-10 keV) X-ray luminosity a match is very likely a real AGN. My own choice, not from a paper: about the
# Chandra COSMOS depth, and below the corrected Infinity value of about 1.5e43 erg/s (van Dokkum et al. paper II).
LX_EXTRA_ERG_S = 1e43
MAX_BONUS = 3
_MPC_CM = 3.0857e24


def _lum_dist_cm(z: float, h0: float = 70.0, om: float = 0.3) -> float:
    """Luminosity distance in cm for a flat LCDM universe (simple trapezoid integral, good enough here)."""
    n = 200
    dz = z / n
    f = lambda x: 1.0 / math.sqrt(om * (1 + x) ** 3 + (1 - om))  # noqa: E731
    integral = sum((f(i * dz) + f((i + 1) * dz)) * dz / 2 for i in range(n))
    return (299792.458 / h0) * integral * (1 + z) * _MPC_CM


def _band_factor(band, z: float, gamma: float = _GAMMA) -> float:
    """Factor turning an observed flux in band (keV) into the flux that gives the rest-frame 2-10 keV luminosity.

    Power law N(E) ~ E^-gamma: energy flux in a band ~ (hi^(2-g) - lo^(2-g)) / (2-g), and the k-correction for a
    rest band equal to the flux band is (1+z)^(gamma-2), so
    L(2-10 rest) = 4 pi D_L^2 F(band) * (10^(2-g) - 2^(2-g)) / (hi^(2-g) - lo^(2-g)) * (1+z)^(g-2).
    gamma = 2 is the log limit (ratio of ln); returns 1.0 for a bad band."""
    try:
        lo, hi = float(band[0]), float(band[1])
    except (TypeError, ValueError, IndexError, KeyError):
        return 1.0
    if not (0 < lo < hi and math.isfinite(hi)):
        return 1.0
    e = 2.0 - gamma
    r1, r2 = _REST_BAND_KEV
    if abs(e) < 1e-9:
        ratio = math.log(r2 / r1) / math.log(hi / lo)
    else:
        ratio = (r2**e - r1**e) / (hi**e - lo**e)
    return ratio * (1.0 + z) ** (gamma - 2.0)


def _xray_lum(m: dict, z: float) -> float | None:
    """X-ray luminosity in erg/s of one match, or None when we cannot tell.
    Uses m["lum_erg_s"] if given (taken as rest 2-10 keV), else flux (erg/s/cm2 only) times 4 pi D_L^2 at redshift z,
    converted from the survey's observed band to rest 2-10 keV (_band_factor, gamma 1.8). Unknown survey and no
    "band_kev": no conversion (old behaviour)."""
    if (lum := _num(m.get("lum_erg_s"))) is not None:
        return lum
    flux = _num(m.get("flux"))
    if flux is None or flux <= 0 or m.get("flux_unit") != "erg/s/cm2":
        return None
    band = m.get("band_kev") or _BAND_KEV.get(m.get("survey"))
    factor = _band_factor(band, z) if band else 1.0
    return 4 * math.pi * _lum_dist_cm(z) ** 2 * flux * factor


def rank_bonus(matches, z: float | None = None, radius_arcsec: float | None = None) -> int:
    """Small ranking bonus, always between 0 and 3 (MAX_BONUS). It is a prior, not a test.

    +1 if any X-ray match exists, +1 if any radio match exists. Each kind counts once, however many tables or
    catalogues list it (several catalogues often list the same source). +1 extra only when a fine-beam X-ray match
    has a luminosity above about 1e43 erg/s at redshift z (default 1.14); that needs a flux in erg/s/cm2 or an
    "lum_erg_s" in the match, otherwise there is no extra and nothing breaks.
    Coarse-beam matches (beam_arcsec or pos_err_arcsec bigger than the search radius, given as radius_arcsec or as
    "radius_arcsec" in the match) still give the one point for their kind, never more than a fine match, and
    they never trigger the extra tier.
    Never negative: no hit, empty list, None or garbage input all give 0. A miss never lowers the score.
    Matches without a table name are ignored."""
    if not isinstance(matches, (list, tuple)):
        return 0
    try:
        zz = float(z) if z is not None else ASSUMED_Z
        if not math.isfinite(zz) or zz <= 0:
            zz = ASSUMED_Z
    except (TypeError, ValueError):
        zz = ASSUMED_Z
    kinds: set[str] = set()
    extra = False
    for m in matches:
        if not isinstance(m, dict) or not m.get("table") or m.get("kind") not in ("xray", "radio"):
            continue
        kinds.add(m["kind"])
        radius = _num(radius_arcsec) if radius_arcsec is not None else _num(m.get("radius_arcsec"))
        beam = _first(m, ("beam_arcsec", "pos_err_arcsec"))
        coarse = radius is not None and beam is not None and beam > radius
        if m["kind"] == "xray" and not coarse and not extra:
            lum = _xray_lum(m, zz)
            extra = lum is not None and lum > LX_EXTRA_ERG_S
    return max(0, min(MAX_BONUS, len(kinds) + (1 if extra and "xray" in kinds else 0)))


_RADIO_ALPHA = -0.7  # S_nu ~ nu^alpha
_NO_LIMITS_TEXT = "no deep X-ray/radio limits outside COSMOS"


def cosmos_limit_text(ra: float, dec: float, z: float = 1.14) -> str:
    """One line for a candidate with no X-ray or radio hit: what the COSMOS surveys could have seen at z.

    Inside COSMOS (field_of says 'cosmos') a miss is a real upper limit, so I print it. Outside there is nothing
    that deep, so the line just says so. The depths are Chandra COSMOS Legacy 2.2e-16 (soft) and 1.5e-15 (hard)
    erg/s/cm2, and VLA-COSMOS 3 GHz at 5 sigma (rms 2.3 uJy at 0.75 arcsec).

    Luminosity is 4 pi D_L^2 times flux, with D_L from astropy Planck18 (flat). I ignore the k-correction, so
    the X-ray numbers are rough (a factor of a few at most).

    The radio value is the spectral luminosity L_nu in W/Hz at rest-frame 1.4 GHz (not nu L_nu), assuming a power
    law S_nu ~ nu^alpha with alpha = -0.7. The 5 sigma flux of 5 x 2.3 uJy at observed 3 GHz is scaled to observed
    1.4 GHz / (1+z), so L_nu = 4 pi D_L^2 S(3 GHz) (1.4/3)^alpha (1+z)^(-(1+alpha)). At z=1.14 this is about 1.2e23.

    This only makes text. It never touches rank_bonus, a miss stays neutral. Bad input raises ValueError.
    """
    vals = []
    for v in (ra, dec, z):
        try:
            vals.append(float(v))
        except (TypeError, ValueError):
            raise ValueError(f"not a number: {v!r}") from None
    ra, dec, z = vals
    if not all(math.isfinite(v) for v in vals):
        raise ValueError("ra, dec and z must be finite")
    if not 0.0 <= ra <= 360.0 or not -90.0 <= dec <= 90.0:
        raise ValueError(f"position out of range: ra={ra}, dec={dec}")
    if not 0.0 < z <= 10.0:
        raise ValueError(f"z out of range: {z}")
    if vizier.field_of(ra, dec) != "cosmos":
        return _NO_LIMITS_TEXT
    from astropy.cosmology import Planck18

    d_cm = Planck18.luminosity_distance(z).to("cm").value
    area = 4.0 * math.pi * d_cm**2
    soft = area * 2.2e-16
    hard = area * 1.5e-15
    alpha = _RADIO_ALPHA
    s_3ghz = 5 * 2.3e-6 * 1e-23  # 5 sigma, uJy -> erg/s/cm2/Hz
    radio = area * s_3ghz * (1.4 / 3.0) ** alpha * (1.0 + z) ** (-(1.0 + alpha))  # erg/s/Hz at rest 1.4 GHz
    radio_w = radio * 1e-7  # W/Hz
    return (
        f"inside COSMOS, no hit at z={z:g}: L_X(0.5-2 keV) < {soft:.1e} erg/s, L_X(2-10 keV) < {hard:.1e} erg/s "
        f"(Chandra COSMOS Legacy), L_nu(1.4 GHz rest) < {radio_w:.1e} W/Hz "
        f"(VLA-COSMOS 3 GHz 5 sigma, alpha=-0.7); no k-correction for X-ray"
    )
