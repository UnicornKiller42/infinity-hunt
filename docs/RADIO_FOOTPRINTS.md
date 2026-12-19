# Radio survey footprints versus the Euclid Q1 deep fields

Checked 18 Dec 2026 from survey papers and data-release pages. No catalogues
were downloaded, so tile-level coverage was not tested. Anything marked
"unverified" rests on declination/RA limits only or could not be confirmed.

Fields (Q1 overview, https://arxiv.org/abs/2503.15302):
- EDF-North: RA ~269.7, Dec ~+66.0, ~22 deg2
- EDF-Fornax: RA ~53.1, Dec ~-28.1, ~12 deg2 (contains CDFS)
- EDF-South: RA ~61.2, Dec ~-48.4, ~28 deg2

## Summary table

| Survey   | EDF-North | EDF-Fornax            | EDF-South             |
|----------|-----------|-----------------------|-----------------------|
| EMU      | no        | footprint yes, no released tile centred on it (EMU_TILES_CHECK.md) | footprint yes, probably covered by released tiles (EMU_TILES_CHECK.md) |
| RACS-low | no        | yes                   | yes                   |
| RACS-mid | no        | yes                   | yes                   |
| RACS-high| no (Dec limit +48) | yes | yes |
| LoTSS-DR2| probably outside, by the mosaic list and coverage file (LOTSS_EDFN_CHECK.md) | no    | no                    |
| LOFAR EDF-N deep field | yes (inner 10 deg2 catalogue, arXiv:2312.06247, public; LOTSS_EDFN_CHECK.md) | no | no |
| LoTSS-DR3| probably yes (LOTSS_DR3_CHECK.md; coverage files only) | no | no |
| VLASS    | yes       | yes                   | no                    |

## EMU (ASKAP, 944 MHz)
- Sky: the south pole up to about Dec -10 in the current plan (2 pi sr), with +30
  kept as a future extension; see EMU_DEC_RANGE.md. North is out of reach. Source: https://arxiv.org/abs/2505.08271 and the
  EMU overview at https://www.cambridge.org/core/product/09471E73AC386A909F40A44F6FFE1902
- Depth and resolution: design goal about 25 uJy/beam rms at about 15 arcsec.
  Pilot survey: https://arxiv.org/abs/2108.00569 (about 25-30 uJy, 11-18 arcsec).
- Release status: a team statement quoted in search results says 307 of 1014
  tiles were validated and released through CASDA as of April 2025. The EMU progress
  table of 13 Dec 2026 lists 608 of 1014 fields released. EDF-South (-48) is probably
  covered by the released fields EMU_0414-46 and EMU_0405-51; for Fornax (-28) no
  released tile is centred on it (EMU_TILES_CHECK.md). That rests on an assumed
  footprint half-width of about 3 deg that I did not check.
- No dedicated EMU paper on either southern Euclid field was found.

## RACS (ASKAP, all-sky snapshot)
- RACS-low, 887.5 MHz: Dec up to +41 in the images (catalogue to +30),
  median rms ~0.25 mJy/beam, ~15-18 arcsec. Covers Fornax and South.
  https://research.csiro.au/racs/home/survey
- RACS-mid, 1367.5 MHz: catalogue to Dec +49, median rms ~0.2 mJy/beam,
  8-48 arcsec depending on elevation. Covers Fornax and South.
  https://www.cambridge.org/core/product/42CC05A854F5FCD310A87FAEA1E5F578/core-reader
- RACS-high, 1655.5 MHz: ~0.2 mJy/beam, ~8 arcsec, area ~36,000 deg2. The
  abstract gives the sky up to about Dec +48, so both southern fields are
  inside (see RADIO_OPEN_ITEMS.md; the 36,000 deg2 is a rough figure). https://arxiv.org/html/2501.04978v1
- EDF-North is above every RACS limit (Dec +66).

## LoTSS-DR2 (LOFAR, 144 MHz)
- Two regions, 13h (4178 deg2, centred ~RA 12h45m Dec +44.5) and 0h (1457 deg2,
  centred ~RA 1h Dec +28). Median rms 83 uJy/beam, 6 arcsec (the Figure 2 caption gives 74 and 106 for the two blocks; see RADIO_OPEN_ITEMS.md).
  https://arxiv.org/abs/2202.11733
- Both southern fields are far outside (Dec < 0).
- EDF-North (RA 17h59m, Dec +66): the paper gives only block centres
  (12h45m +44.5 and 1h +28), so the field is probably outside. The DR2 mosaic
  list and coverage file put EDF-N outside DR2, with the edge near RA 260
  (LOTSS_EDFN_CHECK.md). LoTSS-DR3 probably covers EDF-N: both HiPS coverage files
  contain it, but I did not check image pixels (LOTSS_DR3_CHECK.md).

## VLASS (VLA, 3 GHz)
- Sky north of Dec -40, 2.5 arcsec, 120 uJy/beam rms per epoch, ~70 uJy/beam
  for three epochs combined (design goals).
  https://arxiv.org/abs/1907.01981 and https://science.nrao.edu/vlass/technical-implementation-plan
- EDF-North: yes. EDF-Fornax (Dec -28): yes, though quick-look positions
  are weaker south of Dec -20. EDF-South (Dec -48): no.
- Epochs 1-3 are reported complete in a 2026 census, https://arxiv.org/abs/2508.00976
  (not opened in full). A VLASS cross-match in the Euclid sky exists:
  https://arxiv.org/abs/2507.08604 (UNVEIL, UNIONS area).

## Practical reading
- EDF-Fornax has RACS and VLASS everywhere, MIGHTEE and ATCA only over the CDFS part, and no released EMU tile nearby (the nearest are about 6 to 7 deg away, tile half-width unverified; EMU_TILES_CHECK.md).
- EDF-South has EMU (probably covered by released tiles) and RACS only; resolution is coarse (10-18 arcsec). arXiv:2511.22732 describes EMU overlap with "Euclid Deep Field South"; I have not checked which field that means.
- EDF-North has VLASS, its own LOFAR deep field at 144 MHz (arXiv:2312.06247, inner 10 deg2 catalogue, public; LOTSS_EDFN_CHECK.md), and probably LoTSS-DR3 (not DR2).
- Open items: a pixel-level look at LoTSS-DR3 at EDF-North; the tile half-width that decides whether any EMU tile reaches EDF-Fornax.
