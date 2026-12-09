# Plan

Question: how often does a head-on collision leave a black hole in the gap between the cores?

Data: Euclid Q1, COSMOS-Web, Hubble archive. X-ray from Chandra, XMM, eROSITA. Radio from VLA, LOFAR, ASKAP.

Steps

1. Positives are synthetic figure-eights injected into real cutouts. Negatives are real cutouts plus hard ones (single rings, mergers, lenses). The real Infinity galaxy stays out of training as a check.
2. Small CNN first, bigger backbone only if needed.
3. Re-inject synthetics to measure recall. That is the completeness correction.
4. Gap test: source near the midpoint of the cores, not inside either one (`crossmatch.py`).
5. Rate with a Bayesian interval, upper limit if zero hits (`rate.py`).
6. Look at the top candidates by eye before claiming anything.

Rules

- No rate without the completeness correction.
- X-ray coverage is patchy, so only the covered sample counts towards the limit.
- Euclid only for larger systems, COSMOS-Web tells us how much that loses.

Milestones and tasks live on GitHub.
