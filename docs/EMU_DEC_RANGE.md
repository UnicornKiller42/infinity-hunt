# EMU declination range

Checked 18 Dec 2026. Short answer: neither number in our docs is the planned limit.

## What the sources say
- Hopkins et al. 2025, https://arxiv.org/abs/2505.08271 (HTML: https://arxiv.org/html/2505.08271).
  The original 2011 plan covered 3 pi sr, from the south pole up to Dec +30.
  The current plan is 2 pi sr, and +30 is kept only as a future ambition.
  The survey is 853 tile footprints; 161 are split into two 5 h visits, so 1014 tile
  observations. North of Dec -10 each footprint needs two 5 h visits instead of one 10 h.
- Norris et al. 2021 pilot paper, arXiv:2108.00569 (https://ar5iv.labs.arxiv.org/html/2108.00569).
  The full survey is stated as the southern sky up to Dec +30, tiled by 1280 tiles. The
  pilot itself was restricted to Dec below -30.
- EMU survey page, https://emu-survey.org/ : "as far North as +30 deg". It shows
  a progress map only; no tile list in text.
- Note: arXiv:2011.13716 is an unrelated theory paper, not EMU. Do not cite it.

## Verdict
- Dec < +30 (XRAY_RADIO.md) is the original nominal limit, now a future goal.
  The 1280 tile count belongs to that old plan; the current count is 1014 observations.
- The "-11.4 to the pole, plus equatorial areas up to +7" wording was NOT found in
  either paper. UNVERIFIED. It may come from the footprint map or the Cambridge overview.
  The papers only say the north edge is near Dec -10, with a split-visit scheme there.
  Use "south pole to about Dec -10 (current plan), +30 only as a future extension".

## Released tiles
- As of April 2025, 307 of 1014 tiles (about 30%) were validated and released via CASDA; the progress table of 13 Dec 2026 lists 608 of 1014.
- A map of tiles released as of July 2024 is Figure 7 (image only).
- No text source lists tiles at EDF-Fornax (53.1, -28.1) or EDF-South (61.2, -48.4).
  The later check of 18 Dec read the EMU progress table (608 of 1014 released): EDF-South is
  probably covered, Fornax has no released tile centred on it (EMU_TILES_CHECK.md).
- I read the Hopkins text up to character 200000 of 222470; the last part is unread.
