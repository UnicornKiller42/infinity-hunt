# EMU tiles at the two deep fields

Checked 18 Dec 2026. Short answer: EDF-South probably lies inside released tiles; EDF-Fornax has no released tile centred on it.

## Sources
- EMU progress page, https://emu-survey.org/progress/ (updated 13 Dec 2026): 608 of 1014
  fields released, 60% complete. It has no per-field text; the table is at
  https://emu-survey.org/progress/full.html (field, centre, SBID, observe date, release date).
- CASDA TAP, https://casda.csiro.au/casda_vo_tools/tap/sync, works without a login
  (needs REQUEST=doQuery). Table ivoa.obscore, obs_collection 'EMU'. The s_ra/s_dec
  values there are beam centres, so I used the field table above for tile centres.

## EDF-South (RA 61.2, Dec -48.4)
- EMU_0414-46, centre 04:15 -46:30, 2.5 deg away: SBID 51431, observed 2023-07-13, 10 h,
  released 2023-07-31. TAP also returns SBID 51431 beams about 2 deg from the position.
- EMU_0405-51, centre 04:05 -51:07, 2.7 deg away: SBID 71454, observed 2025-02-28, 10 h,
  released 2025-03-11.
- Verdict: two neighbouring fields are observed and released, so the field is probably covered.

## EDF-Fornax (RA 53.1, Dec -28.1)
- Nearest fields: EMU_0324-28 (1.9 deg away) and EMU_0348-28 (3.4 deg away). Both have an
  empty SBID, observe date and release date in the table: not observed, not released.
- A TAP search for EMU beams within 0.1 deg of the position returned nothing.
- Other released EMU data lie to the north-east (beams near RA 56-58, Dec -31 to -33,
  released Aug 2025) and west (RA 48-49, Dec -30 to -32, released July 2026). These are
  other fields; I did not check how far their edges reach.
- Verdict: no released EMU tile centred on it. A partial overlap from a neighbour is UNVERIFIED.

## Caveats
- I assumed a field footprint of roughly 3 deg half-width; I did not check it. The
  South verdict rests on that, so exact coverage of the point is UNVERIFIED.
- I did not read the DR1 or pilot papers for this question; the table gave a direct answer.
