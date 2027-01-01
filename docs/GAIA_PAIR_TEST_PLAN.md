# Gaia DR3 pair test for MER close-pair completeness (plan, 19 Dec 2026)

Status: plan only. Nothing in this file has been run. The fetch script is scripts/gaia_fetch.py (tested on made-up answers), and it runs the matching in scripts/gaia_pair_test.py afterwards. It sends Queries 1 and 2 below as cones around the box (radius 0.357 and 0.371 deg) instead of an ADQL BOX, keeps the Gaia pairs whose first member lies in the box, and compares each MER answer with a COUNT(*). The test needs small network queries (a Gaia archive query and a loop of box queries to the Euclid DR1 MER catalogue at IRSA, one per 0.5 deg box), so I will not start it until I have given my go-ahead. Numbers I could not verify are marked UNVERIFIED. This follows on from docs/MER_DEBLENDING_LIMITS.md (truth set A) and docs/INJECTION_PLAN.md.

## What the test measures

I want to know which share of real, resolved point-source pairs with separation 0.5 to 2 arcsec MER lists as two entries. Gaia DR3 gives the pairs and MER is the thing being tested. The result is a recovery fraction per separation bin. It feeds the completeness assumption that scales my upper limit (limit = 3 / (120 deg2 x completeness), currently 0.083, 0.050 and 0.031 per deg2 for 0.3, 0.5 and 0.8). The Q1 part of that 120 deg2, about 15 deg2 in my own count, could not be reproduced, see decision 3 in docs/DECISIONS_NEEDED.md.

The test says nothing below about 0.5 arcsec, because Gaia does not resolve pairs there reliably. That range stays with COSMOS2025 and the injection runs.

## Gaia's own incompleteness: what the 0.5 to 1.0 arcsec bins can and cannot say

Added after literature round 47 (docs/LITERATURE_ROUND_47.md; Fabricius et al., arXiv:2012.06242; Shen et al., arXiv:2208.04979; Jiang et al., arXiv:2504.06415). None of it has been run.

1. **The 0.5 to 1.0 arcsec result is only an upper bound on MER recovery.** Gaia is itself incomplete there: the EDR3 validation paper says completeness falls fast below about 1.5 arcsec and especially below 0.7 arcsec. The pairs Gaia does resolve in that range are a biased, easier subsample, and there are few of them. A high recovered share in the 0.5 to 1.0 bins therefore does not show that MER recovers true pairs at that separation, and a small or empty bin does not show that MER loses nothing. I will quote that row as an upper bound and say so next to the number.
2. **Where the headline number comes from.** The headline completeness, the one that scales the upper limit, is taken from the 1.0 to 2.0 arcsec bins, where Gaia is least biased. For separations below 1.0 arcsec I use the COSMOS truth set (with its own floor stated, see docs/LITERATURE_ROUND_47.md) and the injection runs, not this test.
3. **Two-parameter solutions at 0.5 to 0.7 arcsec are a separate group.** Fabricius et al. report that 74% of Gaia pairs below 0.4 arcsec and 40% between 0.4 and 0.5 arcsec are 2-parameter solutions, so many of the closest pairs may not be genuine (shares as read from the validation paper, not rechecked). I do not use pairs below 0.5 arcsec. For 0.5 to 0.7 arcsec I split the sample with astrometric_params_solved (already in Query 1, aps1 and aps2): pairs where either member has a 2-parameter solution form their own group with their own recovery row, and they are left out of the headline. How large the 2-parameter share is in this range is UNVERIFIED.
4. **Possible correction with the Shen completeness table.** Shen et al. publish Gaia pair completeness against primary magnitude, magnitude contrast and separation as an electronic table (column FCOMP). If I can get hold of it, I could divide Gaia's own completeness out of the 0.5 to 1.0 recovery fractions and turn the upper bound into an estimate for the true-pair population. The location of the table is UNVERIFIED: I have not found the file, and I would take it from the data availability statement of ApJ 943, 38. Jiang et al. reuse the same functions for DR3, and the sign convention of the magnitude difference differs between the two papers, so I would check that before using it. The correction needs the primary magnitude and contrast of each pair, which Query 1 provides. I will only do this if the raw 0.5 to 1.0 result is not already clear, and the plan does not depend on it.

## Fields and area

- Choose fields at high Galactic latitude so that Gaia stars are sparse and the pairs are mostly clean two-star systems. I have not checked whether the EDF fields are in the Wide-mode or the deep-mode MER table (see docs/RESULTS.md and docs/DR1_DEEP_AREA.md). So the first run uses the pilot Wide tiles I already scanned, and I would add EDF-South only after that is checked. EDF-North and the Fornax field lie at lower latitude and I would use them only if the count is too small.
- I would start with about 10 deg2 of DR1 Wide-mode tiles (roughly 40 tiles, with a tile covering about 0.25 deg2 from 105 deg2 over 430 tiles in RESULTS.md) and go to about 40 deg2 only if the pair count in the 0.5 to 1.0 arcsec bin is below 100.
- Restrict to tile interiors, at least 30 arcsec from a tile edge, so that a pair is not cut by the overlap region and I do not count the same pair twice from neighbouring tiles. Duplicates are removed by Gaia source_id.
- Do the Wide-mode table first. The Deep-mode table needs a separate run because the deep tiles use a different deblending configuration (Gasparetto et al., arXiv:2611.16825). The Deep-mode table is euclid_dr1_mer_catalogue_deep_mode (name from RESULTS.md); I did not recheck it against the schema. I would list the tables first (query 0).

## Queries (written out, not run)

All positions below are placeholders for one test box. I would loop over boxes of 0.5 deg on a side to keep each answer small.

### Query 0: table names at IRSA (tiny)

```sql
SELECT table_name FROM TAP_SCHEMA.tables WHERE table_name LIKE 'euclid_dr1_mer%'
```

Service: the IRSA TAP endpoint that my existing `catalogues._fetch` already uses. The Wide table is `euclid_dr1_mer_catalogue_wide_survey`, as in scripts/scan_dr1.py.

### Query 1: Gaia pairs, computed on the server

The script (`build_queries` in scripts/gaia_pair_test.py) sends a cone around the box in Queries 1 and 2 instead of the `BOX` written below, because services differ in how they read an ADQL `BOX`.

Service: the ESA Gaia archive TAP, table `gaiadr3.gaia_source` (asynchronous job). The box is RA0 +/- 0.25 deg and Dec0 +/- 0.25 deg, with the RA width scaled by 1/cos(Dec0).

```sql
SELECT a.source_id AS id1, b.source_id AS id2,
       a.ra AS ra1, a.dec AS dec1, b.ra AS ra2, b.dec AS dec2,
       a.phot_g_mean_mag AS g1, b.phot_g_mean_mag AS g2,
       a.pmra AS pmra1, a.pmdec AS pmdec1, b.pmra AS pmra2, b.pmdec AS pmdec2,
       a.parallax AS plx1, b.parallax AS plx2,
       a.astrometric_params_solved AS aps1, b.astrometric_params_solved AS aps2,
       a.ruwe AS ruwe1, b.ruwe AS ruwe2,
       DISTANCE(POINT('ICRS', a.ra, a.dec), POINT('ICRS', b.ra, b.dec))*3600.0 AS sep_arcsec
FROM gaiadr3.gaia_source AS a
JOIN gaiadr3.gaia_source AS b
  ON 1 = CONTAINS(POINT('ICRS', b.ra, b.dec), CIRCLE('ICRS', a.ra, a.dec, 2.0/3600.0))
WHERE a.source_id < b.source_id
  AND 1 = CONTAINS(POINT('ICRS', a.ra, a.dec), BOX('ICRS', RA0, DEC0, WIDTH_RA, 0.5))
  AND a.phot_g_mean_mag < 21 AND b.phot_g_mean_mag < 21
  AND a.phot_g_mean_mag > 17 AND b.phot_g_mean_mag > 17
  AND DISTANCE(POINT('ICRS', a.ra, a.dec), POINT('ICRS', b.ra, b.dec))*3600.0 BETWEEN 0.5 AND 2.0
```

The lower cut G > 17 keeps both members away from VIS saturation. The exact saturation level is UNVERIFIED, I would check it on the first cutouts. I use G 17 to 21 here while docs/MER_DEBLENDING_LIMITS.md says 17 to 20, because I want the extra faint magnitude to get more pairs; the catch is that the 20 to 21 stars include more compact galaxies and quasars (see the risks below). I will report the result for 17 to 20 as well, so it can be compared directly with that note. If the server refuses the self-join, the fallback is to download all sources in the box (one query without the join, same columns) and do the pairing with a KD-tree in Python. That is a larger download but a simpler query.

### Query 2: MER sources in the same box

Service: IRSA TAP, Wide table. Slightly larger box than the Gaia one (add 35 arcsec on each side, so the 0.5 deg box becomes 0.5195 deg) so that members at the edge and their control positions 30 arcsec away still fall inside the MER list. On the first box I check the returned RA range, because I have not verified how the service reads the BOX width.

```sql
SELECT object_id, ra, dec, flux_vis_psf, flux_detection_total,
       spurious_flag, det_quality_flag, deblended_flag
FROM euclid_dr1_mer_catalogue_wide_survey
WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), BOX('ICRS', RA0, DEC0, WIDTH_RA_PLUS, 0.5195))
```

I do not cut on flux or on spurious_flag here, because a cut would hide exactly the losses I want to see. I apply those cuts afterwards, as a second table of results. Of these columns, scripts/scan_dr1.py selects ra, dec, the flux column (flux_vis_psf by default, or the one given with --flux-col) and the three flags. `flux_detection_total` is used in the 21 Dec re-query and works; `object_id` is the name in my notes and I have not rechecked it against the table schema (UNVERIFIED).

### Query 3 (control): MER sources around random offsets

No extra query. The control uses the same MER list from Query 2 and moves each Gaia pair by a fixed offset of 30 arcsec in a random direction. It measures how often two MER sources lie near a random position by chance.

## Expected number of pairs

All of this is my own arithmetic.

- Gaia source density at G < 21 in the chosen high-latitude fields: about 3000 to 5000 per deg2 (UNVERIFIED, from memory of typical high-latitude counts, includes some compact galaxies and quasars).
- Random pairs in the 0.5 to 2 arcsec annulus: area pi (4 - 0.25) = 11.8 arcsec2 = 9.1e-7 deg2. With n = 4000 per deg2 the expected number of random pairs is 0.5 x n^2 x area = 0.5 x 1.6e7 x 9.1e-7 = about 7 per deg2.
- Physical binaries and lens-like pairs add to that. I would guess a total of 5 to 20 per deg2, and fewer after the G > 17 cut (UNVERIFIED).
- Gaia loses pairs as the separation shrinks. Its completeness for pairs drops below about 1 to 1.5 arcsec (UNVERIFIED, the figure from the earlier note). So most of the pairs I get will lie at 1.0 to 2.0 arcsec, with few at 0.5 to 1.0.
- For 10 deg2 I therefore expect 50 to 200 pairs in total, and perhaps only 10 to 40 below 1 arcsec. For 40 deg2 the totals are 200 to 800 and 40 to 160. With 100 pairs in a bin the statistical error on a recovery fraction near 0.5 is about 0.05. With 20 pairs it is about 0.11.
- This is a small test. If the sub-arcsecond bins stay under about 30 pairs after 40 deg2, I will say that and not claim a number there.

## Matching and bookkeeping

1. Epoch. Gaia positions are at epoch 2016.0. I do not know which epoch the MER positions refer to (UNVERIFIED, I would read it from the tile header), and I assume the data were taken roughly 2023 to 2026 (UNVERIFIED). Using about 9 years, a proper motion of 50 mas per year moves a star by 0.45 arcsec, which is as large as my matching radius. I propagate each Gaia member with its pmra and pmdec to the Euclid epoch. Members with a 2-parameter solution have no proper motion. I keep them but report them as a separate group, since they are the faint, ill-measured ones.
2. Matching radius. I match each Gaia member to MER within 0.3 arcsec after propagation. This is about twice the 0.15 arcsec I use in the injection test, because the proper-motion and Gaia-to-Euclid astrometric errors are larger than for planted sources. A smaller radius of 0.15 arcsec is run as a check, and a larger one of 0.5 arcsec to see how much changes. A looser radius can only raise the recovery.
3. Counting. For each Gaia pair, take every MER source within the matching radius of each member.
4. Classes:
   - **Recovered**: member 1 and member 2 each have a MER match, and the two matches are different object_ids.
   - **Merged**: both members have a MER match and it is the same object_id, or only one MER source lies within the matching radius of both and no second one lies within 0.5 arcsec of the pair midpoint. The second clause can overlap with a lost member. scripts/gaia_pair_test.py only calls a pair merged when both members match, and it shows lost pairs with a source near the midpoint in their own column. I still have to decide which way to count these before the real run.
   - **Lost, one member**: one member has a MER match and the other has none. This is a companion lost, which is a failure of the pair route even though one entry exists.
   - **Lost, both**: neither member has a MER match. This is usually saturation, a masked region or an edge, and I would review these by eye before counting them against MER.
   - **Shredded**: recovered, but a third MER source lies within 1 arcsec of the midpoint. I report these separately and count them as recovered only in the upper-bound row. This is stricter than the injection test, where such a pair counts as two.
5. Recovery per bin. The bins are 0.25 arcsec wide in separation from 0.5 to 2.0 arcsec (six bins), and in two G ranges (17 to 19 and 19 to 21) and in two flux-ratio ranges (ratio below 2 and above 2, from G). The headline value is the recovered share, with a Wilson interval, and the merged and lost shares next to it. The same table is made again with the optional `--drop-spurious` and `--drop-dq-mask` cuts of scripts/scan_dr1.py, which are off by default, because the completeness I need is the one for the pairs that survive my cuts. The scan never cuts on DEBLENDED_FLAG.
6. Control: apply the same classification to the 30 arcsec offset positions. The share of "recovered" there is the chance level and is subtracted or at least quoted.

## Caveats

- Gaia pairs are stars. Euclid VIS sees them as point sources, which MER probably separates more easily than two extended galaxy cores or a core in a ring (UNVERIFIED). The result is an upper bound for the figure-eight case, the same as for the Gaussian injections.
- Gaia is incomplete for close pairs. Below about 1 arcsec many true pairs are listed as a single source or as one source with a bad astrometric solution (UNVERIFIED threshold). The pairs I can test are the ones Gaia could resolve, which are the easier ones. So the sub-arcsecond recovery from this test is biased high, and an empty or small bin does not mean MER loses nothing there.
- Gaia is selected in G and VIS in I_E. For red or blue stars the two differ by a colour-dependent amount (UNVERIFIED size), so the flux-ratio axis from Gaia is only approximate for VIS.
- Proper motion and variability. Stars with large proper motion move between epochs, and unresolved binaries with orbital motion shift too. I use the propagated position and drop pairs with ruwe above 1.4 in a check run.
- Stars at the bright end saturate VIS and produce spikes and masked regions, so the G > 17 cut is needed. Faint stars near G = 21 are still bright for VIS (UNVERIFIED, I would expect high S/N), so this test is limited by deblending and not by depth.
- Some Gaia "stars" at G near 20 to 21 are compact galaxies and quasars. Quasar pairs at 0.5 to 2 arcsec are mostly lenses. I do not remove them, but I mark Gaia sources with a parallax over error below 1 and a proper motion consistent with zero as possible extragalactic and report that group.
- Chance alignments of two unrelated stars are a real part of the sample. That is fine for a completeness test, because I only need two real sources at that separation, not a physical pair.
- Galaxies differ. Deblending depends on profile and surface brightness. This test cannot say how MER treats a galaxy with two bright nuclei. COSMOS2025 and the Sersic injections are for that.
- Wide-mode results do not carry over to the Deep tiles, where the deblending configuration differs.

## What result would change the bracket 0.3 to 0.8

The current bracket is 0.3 (pessimistic), 0.5 (main line) and 0.8 (optimistic). The moves are decided by the recovered share in the 1.0 to 2.0 arcsec bins, where Gaia is least biased, with the COSMOS truth set for smaller separations. The 0.5 to 1.0 arcsec bins are read separately and only as an upper bound on MER recovery, because Gaia is incomplete there (see the section on Gaia's own incompleteness). Two-parameter pairs at 0.5 to 0.7 arcsec are a separate group and do not enter any rule below.

- **Recovered share at or above 0.8 in the 1.0 to 2.0 arcsec bins**: this supports 0.8 as an upper bound for point sources at those separations. Because the sample is stars and is biased toward easy pairs, I would still keep 0.5 as the main line. The 0.3 case becomes harder to defend for pairs of point sources, but not for galaxies. A share at or above 0.8 in the 0.5 to 1.0 bins adds nothing on its own, since it is only an upper bound; the COSMOS result decides that range.
- **Between 0.5 and 0.8**: the 0.5 main line stays, and I can tighten the statement of its uncertainty.
- **Between 0.3 and 0.5 in the 1.0 to 2.0 arcsec bins**: the point-source result is already poor and the galaxy case cannot be better. I would move the main line to 0.3 and quote a limit of about 0.083 per deg2.
- **Low share (below 0.5) in the 0.5 to 1.0 arcsec bins while the 1.0 to 2.0 bins are fine**: this is the one sub-arcsecond result that is informative, because an upper bound that is already low means MER loses pairs there at least that often. I would lower the completeness assumed for the sub-arcsecond part of my separation range accordingly. If I have the Shen table, I would also report the Gaia-corrected value next to it.
- **Below 0.3 in any bin above 1.0 arcsec**: the bracket has to go down. The limit would be above 0.083 per deg2, for example 0.17 per deg2 at 0.15, and I would state that the catalogue pair route is weak at those separations and a source-free search on the images is needed.
- **A sharp drop with separation** (for example 0.9 at 1.5 to 2 arcsec but 0.3 at 0.5 to 1 arcsec): I would not quote one completeness. The limit would be given as a function of separation, weighted by my expected separation range for a figure eight (about 0.4 to 3.7 arcsec for 10 to 100 Myr at 300 km/s, from my Round 13 estimate in docs/LITERATURE.md).
- **Too few pairs below 1 arcsec** (under about 30, after setting the 2-parameter group aside): no change to the bracket from this test for that range, which stays with COSMOS2025 and the injection runs.

Each of these moves is a statement about point-source pairs only, and I would write that in the same sentence as the number.

## Order of work and cost

1. Ask for the go-ahead. Both services are public, the answers are small (a few thousand Gaia rows and about a million MER rows per 10 deg2 without a flux cut, from the source density in RESULTS.md, UNVERIFIED).
2. Run Query 0, then Queries 1 and 2 on one 0.5 deg box as a trial and check the counts against the estimate above.
3. If the counts and the classes look sane, run the 10 deg2 set, then decide on 40 deg2.
4. Run the matching and classification with scripts/gaia_pair_test.py, which is written. This is a light job, no more than a few minutes of CPU.
5. Log the result in docs/RESULTS.md with the matching radius, the Gaia epoch handling and the class counts, and update the completeness table in docs/MER_DEBLENDING_LIMITS.md.
