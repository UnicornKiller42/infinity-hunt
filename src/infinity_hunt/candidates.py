"""Merge the many windows that fire around one system into one candidate."""
from __future__ import annotations

import numpy as np


def merge_hits(hits: list[dict], radius_px: float) -> list[dict]:
    """Group hits (dicts with x, y, score) that lie within ``radius_px`` of each other.

    Greedy by score: the best hit starts a group, everything within the radius joins it, then the next
    best one that is left starts the next group. Each candidate is the best hit of its group plus
    ``n_windows`` and ``max_score`` (the same as score, kept for the table), sorted by score.
    """
    order = sorted(range(len(hits)), key=lambda i: -hits[i]["score"])
    xy = np.array([[hits[i]["x"], hits[i]["y"]] for i in order], dtype=float).reshape(-1, 2)
    taken = np.zeros(len(order), bool)
    out = []
    for k in range(len(order)):
        if taken[k]:
            continue
        near = (np.hypot(*(xy - xy[k]).T) <= radius_px) & ~taken
        taken |= near
        best = dict(hits[order[k]])
        best["n_windows"] = int(near.sum())
        best["max_score"] = best["score"]
        out.append(best)
    return out
