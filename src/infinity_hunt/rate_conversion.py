"""Turn a limit per square degree into a space density and a formation rate, and back.

Recipe (docs/LITERATURE.md, Round 5, R5.2 and R5.5 item 3): a limit per deg2 divided by the comoving volume per
deg2 gives a density in Mpc^-3; dividing by the time a figure eight stays visible gives a formation rate in
Mpc^-3 Gyr^-1. The reverse direction predicts how many to expect, with the rate scaled as (1+z)^m.
"""
from __future__ import annotations

import math

import numpy as np
from astropy.cosmology import Planck18

# One square degree as a fraction of the full sky (41252.96 deg2).
_SQDEG_PER_SR = (180.0 / math.pi) ** 2
_SR_PER_DEG2 = 1.0 / _SQDEG_PER_SR


def _check_z(z_min: float, z_max: float) -> None:
    if not (math.isfinite(z_min) and math.isfinite(z_max) and 0 <= z_min < z_max):
        raise ValueError("need finite 0 <= z_min < z_max")


def _check_lifetime(lifetime_myr: float) -> None:
    if not (math.isfinite(lifetime_myr) and lifetime_myr > 0):
        raise ValueError("lifetime_myr must be finite and positive")


def comoving_volume_per_deg2(z_min: float, z_max: float, cosmology=Planck18) -> float:
    """Comoving volume (Mpc^3) of the shell z_min < z < z_max seen through one square degree."""
    _check_z(z_min, z_max)
    shell = cosmology.comoving_volume(z_max) - cosmology.comoving_volume(z_min)  # whole sky, Mpc^3
    return float(shell.value) * _SR_PER_DEG2 / (4.0 * math.pi)


def density_limit(limit_per_deg2: float, z_min: float, z_max: float, cosmology=Planck18) -> float:
    """Space-density limit (Mpc^-3) from a limit per deg2 over the redshift range."""
    if not (math.isfinite(limit_per_deg2) and limit_per_deg2 >= 0):  # also rejects NaN and inf
        raise ValueError("limit_per_deg2 must be finite and >= 0")
    return limit_per_deg2 / comoving_volume_per_deg2(z_min, z_max, cosmology)


def formation_rate_limit(limit_per_deg2: float, z_min: float, z_max: float, lifetime_myr: float,
                         cosmology=Planck18) -> float:
    """Formation-rate limit (Mpc^-3 Gyr^-1): the density limit divided by the visible lifetime."""
    _check_lifetime(lifetime_myr)
    return density_limit(limit_per_deg2, z_min, z_max, cosmology) / (lifetime_myr / 1000.0)


def expected_count(rate_density: float, area_deg2: float, z_range: tuple[float, float], lifetime_myr: float,
                   completeness: float, evolution_m: float = 0.0, cosmology=Planck18, n_steps: int = 200) -> float:
    """Expected number of detections for a formation rate at z = 0 (Mpc^-3 Gyr^-1).

    The rate at redshift z is ``rate_density * (1+z)**evolution_m`` (m = 0 is no evolution; the literature range is
    0 to 5). Count = rate x lifetime x volume in the survey x completeness, integrated over the redshift range.
    """
    z_min, z_max = z_range
    _check_z(z_min, z_max)
    _check_lifetime(lifetime_myr)
    if not (math.isfinite(rate_density) and rate_density >= 0):
        raise ValueError("rate_density must be finite and >= 0")
    if not (math.isfinite(area_deg2) and area_deg2 > 0):
        raise ValueError("area_deg2 must be positive")
    if area_deg2 > 41253:
        raise ValueError("area_deg2 exceeds the full sky (41253 deg2)")
    if isinstance(n_steps, str):
        raise ValueError("n_steps must be an integer >= 1")
    if not math.isfinite(n_steps) or int(n_steps) != n_steps or n_steps < 1:
        raise ValueError("n_steps must be an integer >= 1")
    n_steps = int(n_steps)
    if not 0 < completeness <= 1:
        raise ValueError("completeness must be in (0, 1]")
    if not 0 <= evolution_m <= 5:
        raise ValueError("evolution_m must be in 0..5")
    z = np.linspace(z_min, z_max, n_steps + 1)
    dv_dz = cosmology.differential_comoving_volume(z).value * _SR_PER_DEG2  # Mpc^3 per deg2 per unit z
    integrate = getattr(np, "trapezoid", None) or np.trapz
    volume = float(integrate(dv_dz * (1.0 + z) ** evolution_m, z))
    return rate_density * (lifetime_myr / 1000.0) * volume * area_deg2 * completeness
