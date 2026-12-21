# Total-flux test, one DR1 tile (21 December 2026)

I ran collect once for one wide-survey tile, 102015157_646177069_VIS, centred at RA 49.078, Dec -54.99999, which is the centre of the cone in the density note. I used the 3 uJy floor and the flux ratio cut of 3 for both columns. Nothing was trained or scored.

## What I changed
Only in a copy. scan_dr1.py collect has a new --flux-col option, default flux_vis_psf. The column goes into the SELECT, the WHERE and the key in num(), and it is saved as flux_col in the npz. I checked with one small TAP_SCHEMA query that vis_det and spurious_flag exist in the table, so the total-flux query adds AND vis_det=1 AND spurious_flag=0. The psf query is unchanged and has no such filter. That is a difference between the two cuts, not only the column. A new offline test checks the ADQL text; the suite in the copy gives 326 passed, 11 skipped. The diff is fluxcol.diff and applies cleanly to a fresh copy.

## Result
- flux_vis_psf: 18 pairs.
- flux_detection_total: 89 pairs.
- Shared within 0.1 arcsec: 17. Only in the total cut: 72. Only in the psf cut: 1.
- The 72 total-only pairs have a median separation of 1.65 arcsec and a median core flux of 5.8 uJy, against 11.6 uJy for the psf pairs.
- The catalogue cone is 0.40 deg radius, 0.50 deg2. That gives about 36 pairs per deg2 for psf and about 177 for total, which is lower than my 57 and 245 estimates, but one tile is one tile.
- Time: 57 s for psf and 82 s for total, about 2.3 minutes together, collect only.
- Data: the tile file is 1.47 GB but collect reads small byte ranges. The reads I could count were about 0.7 MB (psf) and 1.8 MB (total). The catalogue answers were 2.0 MB and 0.6 MB. I did not measure the interface traffic, so those are lower bounds.

## What I did not check
Whether the 72 extra pairs are real. 142 of the member flags in them have a nonzero det_quality_flag, and the NaN cutout filter was applied after the pair cut. The one psf-only pair most likely fails vis_det or the spurious filter, not verified.
