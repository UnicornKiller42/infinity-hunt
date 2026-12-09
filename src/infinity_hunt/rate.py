"""Rate of gap black holes among collisions, with completeness correction.

Model: of N_true figure-eight collisions in the covered sample, a fraction f
host a gap AGN. We observe k gap AGN among n detected collisions, where
detection completeness is c (recall) and AGN detectability is a (fraction of
gap AGN that the X-ray/radio data could reveal). Then k ~ Binomial(n, f * a).
With a Beta(1,1) prior on p = f*a, the posterior is Beta(k+1, n-k+1); we
divide by a to get f. Zero hits gives a clean upper limit.
"""
from __future__ import annotations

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
