# Poisson and Feldman-Cousins limits for zero events (check, 18 Dec 2026)

Historic note (19 Dec): this file records the first pass of 18 Dec, when no Feldman-Cousins value was written down in the docs. That has changed. FC_TABLE_CHECK.md read the paper and RESULTS.md now quotes 3.09 at 95% and 2.44 at 90%, so "no FC value in the docs" below describes the state at the time of the check and is no longer true.

## What the docs say

- docs/RESULTS.md (line 64): N_up = 3.0 is the exact one-sided 95% Poisson limit for zero events (2.9957); the one-sided 90% value is 2.30; a two-sided 95% interval gives 3.69. It says Feldman-Cousins (FC) would change the number "by a few percent at most" and that the two FC values it recalls are from memory. At the time of the check: no FC number is written down in that file.
- docs/LITERATURE.md (section 5, line 155): same 2.996 and 2.3, and it says the FC table values were not quoted from the paper.
- So at the time of the check the docs quoted no FC upper-limit values at all, only the unverified claim of a few percent (now replaced, see the historic note at the top).

## Computation (python stdlib, direct calculation)

- Poisson, n = 0: limit = -ln(alpha). 95%: 2.9957. 90%: 2.3026. Two-sided 95% (alpha 0.025): 3.6889. All three match the docs.
- FC, n = 0, background 0: ordering R = P(n|mu) / P(n|mu_best) with mu_best = n. For each mu, add n in order of falling R until the coverage reaches the confidence level. The upper limit is the largest mu for which n = 0 is still accepted, found by bisection.
  - FC 90%: 2.436. FC 95%: 3.093.

## Comparison with the paper

- I first quoted these from memory. FC_TABLE_CHECK.md then read the paper (arXiv:physics/9711021): Table IV gives 2.44 (90%) and Table VI gives 3.09 (95%) for n = 0, b = 0. The computed 2.436 and 3.093 agree with these to the printed precision.
- Size of the change versus the docs: 90% goes from 2.30 to 2.44 (+6%); 95% goes from 2.9957 to 3.09 (+3%).

## Verdict

- Match: 2.9957, 2.30 and 3.69 (plain Poisson). At the time of the check: no FC values are quoted in the docs, so none can mismatch (RESULTS.md now quotes 3.09 and 2.44, see FC_TABLE_CHECK.md).
- Not exact: "a few percent at most". It holds at 95% (+3%) but at 90% the FC limit is about 6% higher than the Poisson one.
- RESULTS.md now states 3.09 at 95% (3% higher) and 2.44 at 90% (6% higher). Both are confirmed against the paper tables (FC_TABLE_CHECK.md), read off page images to two decimals.
