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

## Update: EDF-Fornax (18 Dec)

On the EMU progress table (emu-survey.org/progress/full.html) the tiles next to EDF-Fornax (EMU_0324-28, 0348-28, 0300-28, 0331-32) are not released. The nearest released tiles, EMU_0355-32 and EMU_0306-32, are about 6 to 7 deg away. This assumes a tile half-width of about 3 deg, which I did not verify. So I see no EMU overlap with EDF-Fornax yet. Other radio data cover only the CDFS part: MIGHTEE DR1 (arXiv:2411.04958, about 1.5 deg²) and ATCA ATLAS (about 3.6 deg²), from search snippets only. RACS and VLASS cover all of Fornax. Open: arXiv:2511.22732 uses "Euclid Deep Field South", and I have not checked which field that means.

arXiv:2511.22732 uses the field at RA 61.241, Dec -48.423 (28 deg²) as "Euclid Deep Field South", not Fornax. It builds on EMU Main Survey scheduling blocks SB51431, SB59442 and SB71454, which overlap that field. So EMU does overlap EDF-South, as I had assumed, but this paper says nothing about Fornax. I read the paper only through fetched summaries; the last part is unread.
