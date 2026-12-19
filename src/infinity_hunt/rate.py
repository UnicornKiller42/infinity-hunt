"""Rate of gap black holes among collisions, with completeness correction.

Model: of N_true figure-eight collisions in the covered sample, a fraction f
host a gap AGN. We observe k gap AGN among n detected collisions, where
detection completeness is c (recall) and AGN detectability is a (fraction of
gap AGN that the X-ray/radio data could reveal). Then k ~ Binomial(n, f * a).
With a Beta(1,1) prior on p = f*a, the posterior is Beta(k+1, n-k+1); we
divide by a to get f. Zero hits gives a clean upper limit.
"""
from __future__ import annotations

import math

from scipy import stats


def rate_interval(k: int, n: int, a: float = 1.0, cl: float = 0.95) -> dict:
    """Posterior median and equal-tailed interval for f, plus one-sided upper limit."""
    if not (0 <= k <= n) or n == 0:
        raise ValueError("need 0 <= k <= n and n > 0")
    if not 0 < a <= 1:
        raise ValueError("a must be in (0, 1]")
    post = stats.beta(k + 1, n - k + 1)
    lo, hi = post.ppf((1 - cl) / 2), post.ppf(1 - (1 - cl) / 2)
    return {
        "k": k,
        "n": n,
        "median": min(post.median() / a, 1.0),
        "lo": lo / a,
        "hi": min(hi / a, 1.0),
        "upper_limit": min(post.ppf(cl) / a, 1.0),
        "cl": cl,
    }


def expected_true_collisions(n_detected: int, completeness: float) -> float:
    """Number of real collisions implied by detections and recall."""
    if not 0 < completeness <= 1:
        raise ValueError("completeness must be in (0, 1]")
    return n_detected / completeness


def poisson_upper_limit(k: int, cl: float = 0.95) -> float:
    """One-sided upper limit on a Poisson mean after seeing ``k`` events (3.0 for k = 0 at 95%)."""
    if isinstance(k, bool) or not math.isfinite(k) or k < 0 or int(k) != k:
        raise ValueError("k must be a non-negative integer")
    return float(stats.chi2.ppf(cl, 2 * (k + 1)) / 2)


def surface_density_limit(k: int, area_deg2: float, completeness: float, cl: float = 0.95) -> float:
    """Upper limit on figure eights per square degree, from ``k`` confirmed ones in ``area_deg2``.

    ``completeness`` is the fraction of real figure eights the whole chain would have found, the recall of the
    detector times the share the catalogue resolves as a close pair. A low completeness weakens the limit.
    """
    if not (area_deg2 > 0 and math.isfinite(area_deg2)):
        raise ValueError("area must be positive and finite")
    if not 0 < completeness <= 1:
        raise ValueError("completeness must be in (0, 1]")
    return poisson_upper_limit(k, cl) / (completeness * area_deg2)
