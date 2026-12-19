"""95% upper limit on the surface density of objects, with a completeness bracket.

The limit is N_up / (A x C): the Poisson upper limit on the true count, divided
by the searched area A and the completeness C (the fraction of real objects the
pipeline would have found). Because C is uncertain, we quote two limits: an
optimistic one using the planted-only completeness (an upper bound on the real
C, so the smallest limit) and a conservative one using a pessimistic C (the
largest limit). The honest statement is "not stronger than X, not weaker than Y".
"""
from __future__ import annotations

import math
from collections.abc import Iterable

import numpy as np
from scipy import stats


def _check_completeness(c: float, name: str = "completeness") -> None:
    if not 0 < c <= 1:
        raise ValueError(f"{name} must be in (0, 1], got {c!r}")


def poisson_upper_limit(n_found: int, cl: float = 0.95) -> float:
    """Upper limit on the expected count when n_found objects were seen.

    Exact one-sided Poisson limit via the chi-square distribution. For zero
    found at 95% this is 2.996 (about 3.0).
    """
    if isinstance(n_found, (bool, np.bool_)):
        raise ValueError("n_found must be an integer count, not a bool")
    if not math.isfinite(n_found) or n_found < 0 or int(n_found) != n_found:
        raise ValueError("n_found must be a non-negative integer")
    if not 0 < cl < 1:
        raise ValueError("cl must be in (0, 1)")
    return float(stats.chi2.ppf(cl, 2 * (int(n_found) + 1)) / 2.0)


def binomial_lower_bound(k: int, n: int, cl: float = 0.95) -> float:
    """One-sided Clopper-Pearson lower bound on completeness.

    k objects recovered out of n injected; returns the value the true
    completeness is above with confidence cl. Zero recovered gives 0.0; all
    recovered gives a bound below 1.
    """
    if not (math.isfinite(k) and math.isfinite(n)) or int(k) != k or int(n) != n:
        raise ValueError("k and n must be integer-valued")
    if n <= 0 or not 0 <= k <= n:
        raise ValueError("need n > 0 and 0 <= k <= n")
    k, n = int(k), int(n)
    if not 0 < cl < 1:
        raise ValueError("cl must be in (0, 1)")
    if k == 0:
        return 0.0
    return float(stats.beta.ppf(1 - cl, k, n - k + 1))


def completeness_chain(factors: Iterable[float]) -> float:
    """Overall completeness as the product of the stage completeness values.

    Typical stages: catalogue step, network recall, human (eyeball) review.
    """
    factors = list(factors)
    if not factors:
        raise ValueError("need at least one stage")
    total = 1.0
    for f in factors:
        _check_completeness(f, "stage completeness")
        total *= f
    return total


def limit_per_deg2(n_found: int, area_deg2: float, completeness: float,
                   cl: float = 0.95) -> float:
    """Upper limit per square degree: poisson_upper_limit / (area x completeness)."""
    if not area_deg2 > 0 or not math.isfinite(area_deg2):
        raise ValueError("area_deg2 must be finite and > 0")
    _check_completeness(completeness)
    return poisson_upper_limit(n_found, cl) / (area_deg2 * completeness)


def limit_bracket(n_found: int, area_deg2: float, c_optimistic: float,
                  c_conservative: float, cl: float = 0.95) -> tuple[float, float]:
    """Return (smallest, largest) limit per deg2 for the two completeness values.

    c_optimistic is the planted-only completeness (an upper bound on the real
    one) and gives the smallest limit; c_conservative gives the largest.
    """
    _check_completeness(c_optimistic, "c_optimistic")
    _check_completeness(c_conservative, "c_conservative")
    if c_conservative > c_optimistic:
        raise ValueError("c_conservative must not exceed c_optimistic")
    return (limit_per_deg2(n_found, area_deg2, c_optimistic, cl),
            limit_per_deg2(n_found, area_deg2, c_conservative, cl))
