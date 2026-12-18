# LoTSS-DR3 and EDF-North (RA 269.7, Dec +66): check of 18 Dec 2026

Follows LOTSS_EDFN_CHECK.md, which left DR3 open. Only text pages and two small
coverage files (20 kB and 60 kB) were read; no images or mosaics were downloaded.

## Result: EDF-N is probably inside DR3 (coverage files only, not a pixel-level check)

- DR3 page, https://lofar-surveys.org/dr3.html: its mosaic table lists 1580
  HEALPix mosaics (centre RA/Dec, about 13.4 deg2 each). Nearest to EDF-N:
  mosaic 135 (264.375, +66.444, 2.2 deg away) and 136 (275.625, +66.444,
  2.4 deg away), then 170 (265.0, +63.448) and 171 (275.0, +63.448).
  No tile is centred exactly on EDF-N, so the tiles alone leave it near
  the seam between 135 and 136. That reading is my own geometry and is not certain.
- Coverage files (HiPS MOC), which I decoded by hand with a short script:
  - https://lofar-surveys.org/public_hips/LoTSS_DR3_low_hips/Moc.fits
  - https://lofar-surveys.org/public_hips/LoTSS_DR3_high_hips/Moc.fits
  Both contain RA 269.7, Dec +66.0 (and RA 266 and 272 at Dec +66). Both
  also exclude two test points that should be outside (RA 100, Dec +30 and
  Dec -20), so the test is not returning "inside" for everything.
- The low-resolution file lists moc_sky_fraction = 0.469 in its properties.
- DR2 for comparison: the earlier check put EDF-N outside DR2 (edge near RA 260).

## Not verified

- No image pixel was read at the position, so I cannot say the data there are
  free of gaps, edge noise, or bad calibration. A MOC only says a tile exists.
- The MOC decoder is my own code (no astropy or mocpy installed); a second
  tool would confirm it. The point sits at 269.7, and RA 270 is a HEALPix
  base-pixel edge, so a bug there would matter. The nearby test points on both
  sides (269.99 and 270.01) both came back inside.
- The paper, arXiv 2602.15949 (A&A 707, A198, DOI 10.1051/0004-6361/202557749),
  was found by search but not read; its coverage figure is not checked.
- Next step: open the HiPS viewer at the DR3 page or fetch the mosaic 135 low-res
  image around RA 269.7 and check the noise.
