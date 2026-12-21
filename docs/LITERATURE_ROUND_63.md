# Literature round 63 (2026-12-19): what rate per deg2 follows from the one known figure eight

Question: the Infinity galaxy (van Dokkum et al., COSMOS-Web) and the Cosmic Owl (Li et al., z 1.14) are the only two named figure eights I know of. What rate per deg2 do they imply, in which survey area and with which selection was each found, was it a search or an accident, and what are the Poisson 68 % and 95 % intervals for one or two objects found in that area?

Method and limits. I read the abstract pages of the four papers below through the fetch tool, which summarises a page. I read no full text this round. The discovery details come from my own earlier notes in docs/LITERATURE.md (section 1, where I read more of the two papers) and are marked as such. I ran only a small Python calculation (no scipy, plain Poisson sums and bisection) and edited no existing file. I grepped docs/LITERATURE.md and docs/RESULTS.md first: the n = 0 limit of 3.0 events (Gehrels 1986, Tables IV and VI read in FC_TABLE_CHECK.md) and the Gehrels and Feldman-Cousins references are already there. What is new here is the n = 1 and n = 2 case.

## Result in one line

The premise of two independent objects does not hold as far as I can tell: both papers give z = 1.14, both are in the COSMOS field, and my LITERATURE.md already notes the Cosmic Owl as the same object as the Infinity galaxy (Chandra source cid_1139). I therefore have one object, found in the 0.54 deg2 COSMOS-Web NIRCam area, which gives a best-fit rate of 1.9 per deg2 with a 68 % interval of 0.32 to 6.1 and a 95 % interval of 0.047 to 10.3 per deg2. The Euclid Q1 area (63.1 deg2) did not produce either object, so it cannot be used as the area for a count of one or two.

## References

1. van Dokkum, Brammer, Baggen, Keim, Natarajan, Pasha 2025, "The Infinity Galaxy: a Candidate Direct-Collapse Supermassive Black Hole Between Two Massive, Ringed Nuclei", arXiv:2506.15618 (abstract page opened).
   The abstract says z = 1.14 and that the object was found in JWST imaging of the COSMOS field. It says nothing about a search method, an area or a rarity. The task brief gave z 0.97; I find 1.14 on the page, so I use 1.14.
   How it was found: my note in docs/LITERATURE.md (from the paper text, not this round) says two authors were looking through the COSMOS-Web NIRCam mosaic by eye, and first took it for one galaxy plus an astrometry artefact. It was not a search for figure eights and the paper gives no rate. That part is not re-checked this round (UNVERIFIED here).

2. Li, Emonts, Cai, Tanaka, Mercier, Wu, Yu, Sun, Bian, Daddi, Fan, Lin, Lyu, Kartaltepe, Valentino 2025, "The Cosmic Owl: Twin Active Collisional Ring Galaxies with Starburst Merging Front at z=1.14", arXiv:2506.10058 (abstract page opened).
   The abstract says z = 1.14, "identified in the COSMOS field", with JWST, ALMA and VLA data, and COSMOS-3D grism spectra showing AGN in both galaxies. It describes the morphology as rare but gives no area and no number. The abstract page does not mention the Infinity galaxy.
   How it was found: my docs/LITERATURE.md note says it was met as the Chandra source cid_1139 in COSMOS-Legacy, so an X-ray source followed up, again not a figure-eight search. That same note records the paper as the same object as the Infinity galaxy; the two abstracts agree on redshift and field, but I did not compare coordinates this round. The Infinity galaxy position is RA 150.0591, Dec +2.2199 (LITERATURE.md). Whether the two names are the same system is therefore consistent but not proved by what I opened today (UNVERIFIED as a one-line check; a coordinate comparison against cid_1139 would settle it).

3. Casey, Kartaltepe and 83 co-authors 2023, "COSMOS-Web: An Overview of the JWST Cosmic Origins Survey", arXiv:2211.07865 (abstract page opened).
   NIRCam imaging covers 0.54 deg2 contiguous in four filters (F115W, F150W, F277W, F444W), 5 sigma point-source depth about 27.5 to 28.2 AB. MIRI covers 0.19 deg2 in one filter (F770W), taken in parallel. For the NIRCam discovery the area is 0.54 deg2.
   Caveat: the 0.54 deg2 is the nominal footprint; the usable area after masking is smaller, and I did not look it up (UNVERIFIED).

4. Euclid Collaboration, Aussel et al. 2025, "Euclid Quick Data Release (Q1) -- Data release overview", arXiv:2503.15302 (abstract page opened).
   63.1 deg2 of the Euclid Deep Fields at nominal wide-survey depth, about 30 million objects, in EDF-North, EDF-South and EDF-Fornax. COSMOS is not one of the three Q1 fields (my reading of this list; LITERATURE.md line 613 says the Infinity galaxy is not in Q1). So neither object was found in Q1, and a Q1 non-detection does not count as a count of one.

5. Gehrels 1986, ApJ 303, 336 and Feldman and Cousins 1998, Phys. Rev. D 57, 3873 (arXiv:physics/9711021). Not opened this round. The Gehrels tables were read earlier (FC_TABLE_CHECK.md). The numbers below are my own calculation, which I checked against the values I remember for Gehrels (n = 1: 0.17 and 3.30 at 68 %, 0.025 and 5.57 at 95 %) and against the known Feldman-Cousins 68 % interval for n = 1 (0.37 to 2.75); the Feldman-Cousins 95 % numbers I did not check against the paper (UNVERIFIED).

## The numbers

Expected count mu in the area, for n observed (no background, so Feldman-Cousins has the usual zero-background form). All intervals are central, equal-tail for Gehrels (Garwood), and Neyman belts ordered by likelihood ratio for Feldman-Cousins.

| n | level | Gehrels / Garwood | Feldman-Cousins |
|---|---|---|---|
| 1 | 68.27 % | 0.173 to 3.30 | 0.37 to 2.75 |
| 1 | 95 % | 0.0253 to 5.57 | 0.052 to 5.14 |
| 2 | 68.27 % | 0.708 to 4.64 | 0.74 to 4.25 |
| 2 | 95 % | 0.242 to 7.22 | 0.36 to 6.72 |

One-sided 95 % upper limit on mu: 4.74 for n = 1 and 6.30 for n = 2 (for comparison, 3.00 for n = 0).

Divided by area, with the Garwood intervals (the Feldman-Cousins ones scale the same way). Case A is the one I think is right, one object in COSMOS-Web NIRCam, 0.54 deg2.

- A, n = 1, area 0.54 deg2: best value 1.85 per deg2; 68 %: 0.32 to 6.11; 95 %: 0.047 to 10.3. Feldman-Cousins 68 %: 0.68 to 5.09.
- B, n = 2 in 0.54 deg2, only if the two names were two objects: best value 3.7 per deg2; 68 %: 1.31 to 8.59; 95 %: 0.45 to 13.4.
- C, n = 1 or 2 in 63.1 deg2 (Euclid Q1): 0.016 per deg2 with 68 % 0.0027 to 0.052, and 0.032 per deg2 with 68 % 0.011 to 0.074. I give these only to show the size; they do not correspond to anything found, because no figure eight was found in Q1.

These are rates of objects visible at the survey depth and resolution, at all redshifts where the object would be recognised, so they are not completeness corrected. Converting to my search's conventions would need the completeness and the visibility window (docs/RESULTS.md, 45 Myr).

Compare with my own limit. RESULTS.md quotes about 0.05 per deg2 at 95 % for the Euclid pair route (completeness 0.5, 120 deg2; the Q1 part, about 15 deg2 in my own count, could not be reproduced, see decision 3 in docs/DECISIONS_NEEDED.md). That is about 37 times below the best value in case A (1.85 per deg2) and close to the lower 95 % edge of case A (0.047 per deg2). The two do not conflict: the COSMOS-Web figure is for objects found by eye in a deep JWST image, mine is for bright pairs that pass the MER pair cut above 3 uJy, and RESULTS.md already says the Infinity galaxy fails those cuts. So the limit and the one-object rate do not constrain each other directly. I would not write that my null result contradicts COSMOS-Web.

## A-posteriori selection bias

- The count of one is conditioned on the object being interesting. Two people found it by eye in one mosaic and it then got JWST, Chandra, VLA, ALMA and grism follow-up; a figure eight that was less striking would never have been written up. The "found in the area" denominator is not an area searched for figure eights.
- The area was not chosen before looking. COSMOS-Web is one field of 0.54 deg2; the object is in it, and I picked the area because it holds the object. A rate from n = 1 in a region chosen because of the one object is biased high. The other fields of the same depth (JADES, CEERS, PRIMER and so on) would need to have been looked through with the same eye; I know of no such search (LITERATURE.md line 353 and 885 say I found none).
- COSMOS is one line of sight. Cosmic variance on 0.54 deg2 at z about 1 is large for a rare, clustered kind of object, and a Poisson interval does not include it. The intervals above are therefore too narrow.
- The sample is of size one, so I cannot test that the rate is Poisson at all, and a best value of 1.85 per deg2 has a relative error of 100 %.
- Counting the Cosmic Owl as a second object would double the count only if it is a different system; if it is the same, case B counts one object twice and is wrong. Choosing n = 2 after seeing two names is a second a-posteriori choice.
- Feldman-Cousins and Gehrels answer slightly different questions (the FC belt avoids empty or flip-flopping intervals; Gehrels is the central interval). With n of 1 or 2 they differ by up to a factor of 2 at the lower edge, and I would quote both rather than choose the one that suits.

What I would say in the write-up: one object in about 0.5 deg2 gives a rate of order one per deg2 within a factor of a few either way, with an unquantified selection bias upward and cosmic variance on top, and I use it only as a plausibility check on the order of magnitude, not as a measured rate.

## Not found

- Any paper that quotes a number density or a rate for twin-ring or figure-eight galaxies from these two objects (the two abstracts and my earlier notes have none).
- A systematic search of COSMOS-Web, JADES, CEERS or PRIMER for more such systems; no area-limited search with a defined selection.
- The usable (masked) COSMOS-Web NIRCam area, and a coordinate comparison of cid_1139 with the Infinity galaxy position.
- The full texts of papers 1 and 2 for the exact discovery story this round.

## Index lines

## Round 63 (2026-12-19): rate per deg2 from the one known figure eight

Four abstract pages opened (arXiv:2506.15618, arXiv:2506.10058, arXiv:2211.07865, arXiv:2503.15302), no full texts. Both named objects are at z = 1.14 (not 0.97) in COSMOS and my earlier notes treat them as one system, so n = 1 in the 0.54 deg2 COSMOS-Web NIRCam area: 1.85 per deg2, Garwood 68 % 0.32 to 6.1, 95 % 0.047 to 10.3; Feldman-Cousins 68 % 0.68 to 5.1. For n = 2 the Garwood 68 % interval of mu is 0.71 to 4.64 and the 95 % interval is 0.24 to 7.22. Euclid Q1 (63.1 deg2) contains neither object. Neither discovery was a search for figure eights; selection bias and cosmic variance are not in the intervals. Gehrels 1986 and Feldman-Cousins 1998 not reopened (numbers are my calculation, FC 95 % unchecked).
