# Literature round 37 (2026-12-19): close-pair completeness in deep imaging and ring rates at z around 1

Question: does any published paper give detection or deblending completeness for pairs at 0.3 to 2 arcsec in Euclid, HST/COSMOS, JWST/COSMOS-Web, HSC or LSST data? And is there a published figure-eight, head-on or ring-galaxy collision rate at z around 1?

Method and limits. Web searches by topic, then the arXiv abstract page for each paper I use. Everything below is abstract level, and only the arXiv abstract pages count as read; numbers from search summaries are marked. I opened no full text in this round. Where a number came only from a search summary and not from the abstract page, I mark it UNVERIFIED. I grepped each arXiv id against docs/*.md: all but one are already cited in LITERATURE.md or an earlier round, so this round adds one new id and a few sharper readings.

## Result in one line

No abstract gives a completeness-versus-separation curve for 0.3 to 2 arcsec in any of the five surveys. The completeness at these separations stays an assumption, as in MER_DEBLENDING_LIMITS.md. The only ring-rate source at z up to 1 is still Lavery+ 2004, and Smirnov and Reshetnikov 2022 re-analyse the same counts.

## Papers

1. arXiv:2610.10986, DeepDISC on LSST Data Preview 1 (abstract only; already in LITERATURE.md).
   Galaxy completeness goes from 40.2% to 84.2% after fine-tuning on DP1, stars from 13% to 49.1%. The unrecognised-blend fraction is 14.9% (95% CI 12.5 to 17.8%) for DeepDISC and 18.0% for the production DP1 catalogue. The abstract gives no separation metric. A search summary quoted "about 53% below 1.5 arcsec" and a CANDELS comparison; I could not find that in the abstract, so it is UNVERIFIED and I do not use it. Changes the limit: no. It would help only if the full text has a separation curve, and LSST seeing (about 0.7 arcsec) makes it a weak proxy for VIS.

2. arXiv:2607.28475, DB-Bench, deblender benchmark for LSST DESC (abstract only; already in LITERATURE.md).
   Tests SourceExtractor, SCARLET and DeepDISC on simulated blends while varying separation and brightness. SCARLET is good on segmentation and reconstruction, DeepDISC has strong recall for faint sources, SourceExtractor finds peaks well but segments poorly. The abstract has no numbers by separation. Changes the limit: no. The figures may hold the curve I want; this needs the full text. It is LSST simulation, not VIS.

3. arXiv:2604.03182, DeepDISC-Euclid on Euclid Deep Field North (abstract only; already cited, including in INJECTION_PLAN.md).
   About 93% detection completeness and about 80% purity against the Q1 MER catalogue as truth; about 90% true purity against a JWST catalogue in the same field. It says DeepDISC does as well as or better than other Q1 products in detection and deblending. Changes the limit: no. RESULTS.md and LITERATURE.md read its roughly 30% source excess over MER as a hint that MER loses companions, but the abstract does not show what MER misses. Completeness measured against MER itself cannot tell me that either.

4. arXiv:2611.31204, JAISP, joint Rubin and Euclid detection (abstract only; already in four notes).
   Recovers nearly all VIS-selected Q1 sources on held-out sky. The 50% depth of about 26.7 is recorded in LITERATURE_ROUND_32.md from the paper's Fig. 6 and Table 2; it is an all-band figure and VIS alone is 26.4. I did not see it on the abstract page. The abstract has no close-pair recovery. Changes the limit: no.

5. arXiv:1705.06766, Bosch+ HSC software pipeline paper (search snippet only; NOT in my notes).
   Listed only because a search result pointed to it. I did not open the paper or its abstract page, so I take no number from it and do not use it. Changes the limit: no. The companion arXiv:1705.01599 (Huang+, SynPipe injections, already cited) is the place to look for injected recovery; I did not read it.

6. arXiv:astro-ph/0405128, Lavery+ 2004, collisional ring galaxies in HST WFPC2 (abstract only; already cited).
   25 candidates in 162 deep HST images, all at 0.1 < z < 1. If the merger rate scales as (1+z)^m, then m is at least 5.2 +/- 0.7, perhaps 7 or 8. This is the only observational ring rate at z up to 1 that I have. It is a rate scaling and not an absolute collision rate per deg2. Changes the limit: no. It says rings are more common at z around 1, which supports looking for them there.

7. arXiv:2209.06875, Smirnov and Reshetnikov 2022, luminosity function of ringed galaxies (abstract only; already cited).
   Re-reads published deep-field data and finds the ring volume density rises as (1+z)^m with m of about 5 or more up to z around 1. The abstract page gives no absolute density. Changes the limit: no. It repeats Lavery+ and does not give an independent rate.

8. arXiv:1807.08251, Elagali+ 2018, ring galaxies in EAGLE (abstract only; already cited).
   About 83% of simulated rings have an interaction origin. The abstract says the number density agrees broadly with observations and gives no value. A search summary said the paper includes a ZFOURGE density at 1.8 < z < 2.8; that is UNVERIFIED, and it is outside z around 1 anyway. Changes the limit: no.

## Bearing on the limit

None of these changes it. In particular, items 1 to 5 all measure detection or deblending against a catalogue or a simulation that is not VIS at 0.3 to 2 arcsec, so my injection test and the Gaia and COSMOS2025 matches in MER_DEBLENDING_LIMITS.md are still the only route to a completeness number. I keep reporting the limit as a function of completeness (0.3, 0.5, 0.8).

## Not found

- Any completeness-versus-separation curve for Euclid MER, HSC or JWST/COSMOS-Web at 0.3 to 2 arcsec. COSMOS2025 (arXiv:2506.03243) quotes stellar-mass completeness, not pair completeness (search summary, UNVERIFIED).
- Any HST/COSMOS close-pair recovery study.
- Any absolute figure-eight, head-on or ring collision rate per deg2 at z around 1.

## Index lines

## Round 37 (2026-12-19): close-pair completeness in deep imaging, ring rates at z around 1

Eight papers re-read at abstract level (one new id, arXiv:1705.06766, snippet only); none gives completeness versus separation at 0.3 to 2 arcsec, and the only ring rate at z up to 1 is still Lavery+ 2004 (m of about 5 or more). See LITERATURE_ROUND_37.md.
