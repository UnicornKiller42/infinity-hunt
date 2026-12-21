# One-cone density re-query (21 December 2026)

I asked for one cone of the Euclid DR1 wide-survey MER catalogue and counted the sources above 3 uJy twice, once with flux_vis_psf and once with flux_detection_total, always with spurious_flag = 0. This settles most of the factor of 2.7 to 4 between my 1.0e4 sources per deg2 and the 2e4 to 3.8e4 implied by the Q1 counts (docs/PAIR_DENSITY_CHECK.md, docs/DECISIONS_NEEDED.md item 1).

## What I ran

One synchronous TAP query to IRSA, table euclid_dr1_mer_catalogue_wide_survey, all rows in a cone of 0.25 deg radius (0.1963 deg2) at RA 49.078, Dec -55.0, which is the cone of my earlier measurement. Columns: ra, dec, flux_vis_psf, flux_detection_total, spurious_flag. No flux cut in the query, so the rows with a NaN flux came along. The row cap was 150000.

## Result

| | flux_vis_psf | flux_detection_total |
| --- | --- | --- |
| Rows returned | 92571 (not truncated) | 92571 (not truncated) |
| NaN rows | 19348 (21%) | 0 |
| spurious_flag = 0 and flux >= 3 uJy | 1910 | 5948 |
| Per deg2 | 9728 | 30293 |

## What I read from it

- The flux_vis_psf count reproduces my earlier 1.0e4 per deg2 for this cone (9.7e3), so the earlier measurement was not an error in the counting. It is a property of the column.
- The flux_detection_total count is 3.0e4 per deg2, which is inside the 2e4 to 3.8e4 that the Q1 counts imply. So the gap is mostly the flux definition. The two columns are different quantities: flux_vis_psf is the T-PHOT PSF-fit flux, flux_detection_total is the total flux in the detection band (docs/LITERATURE.md, round 79).
- 21% of the rows have no flux_vis_psf at all. A source without a PSF flux cannot enter a pair list built with a flux_vis_psf cut. So my pair scan could not see pairs in which one member has no PSF flux, and whether those are mostly extended or blended sources I have not checked.
- The random pair expectation scales with the square of the density. At 9.7e3 per deg2 it is about 45 unique pairs per deg2 (about 25 with the flux-ratio factor of 0.56, which comes from my notes and is not measured). At 3.0e4 it would be about 435 (about 245 with the factor). My formula is n^2 x A / 2 with A = 9.48e-7 deg2.
- My 57 unique pairs per deg2 were counted with the flux_vis_psf cut, so they are comparable with the 45, not with the 435. With a total-flux cut the pair list would be a different and larger sample, and I have not built it.

## What this does not settle

- It is one cone in one field. The earlier 1.0e4 came from seven cones, and I have not repeated the total-flux count in them.
- It does not say how many close pairs the total-flux sample has, or how many of them are real. That needs the pair scan to be rerun with the total-flux cut, which is a heavy run and needs my go-ahead.
- A 3 uJy cut on a total flux and the same cut on a PSF flux are not the same cut, so the 3 uJy floor in the limit (docs/RESULTS.md) is tied to the flux_vis_psf definition that I used for the cores. How much that changes the limit I have not worked out.
- The column definitions come from a summarising reader and the Q1 data-model card, not from the archive schema. The helpdesk questions in the draft email would settle them.

The script is density_requery.py with the default cone, run once. The output is saved with this note's date. The script is now scripts/density_requery.py, with an offline test.

Follow-up on one tile: docs/TOTAL_FLUX_ONE_TILE.md (collect with --flux-col, 18 pairs with flux_vis_psf against 89 with flux_detection_total).

The flags and a quick look at pair thumbnails from the total-flux collect are in docs/TOTAL_FLUX_FLAGS.md.
