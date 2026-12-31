# Plan after the total-flux collect (462 pilot tiles)

Update 31 Dec: the run times below are replaced by item 12 of docs/DECISIONS_NEEDED.md, which scales from measured logs.

The full set is 35,264 unique pairs, and the train step removes repeats before scoring, so the estimate is about 24.5 hours, not 30.

## 1. How many pairs, how long to score
The collect is not finished. When I counted, the log was at tile 260 of 462 and 242 files were in ~/ih-runs/dr1_total/npz, holding 22,597 pair rows (read from the meta arrays). If the remaining tiles look like these, the full set is about 43,000 rows (22,597 x 462/242, UNVERIFIED). Repeats from overlapping tiles are not removed in that count. The earlier psf pilot had 6,929 rows, so this is about six times larger.

At 2.5 s per pair, taken from an earlier run and not measured on these files, 43,000 pairs take about 30 hours on one core (UNVERIFIED). The training step comes on top and I have no timing for it.

## 2. Why the net may behave differently
cmd_train plants synthetic figure eights and uses half of the real pairs as negatives, three copies each. The psf pilot negatives were mostly pairs that were really two galaxies. The total-flux pairs are about 97.7% blended (bit 2, the same flag as deblended_flag) on at least one member and 96.5% on both (11,951-pair snapshot; 97.0% and 95.6% on the full 35,264), and in my thumbnails about 45% of the 0.3-1 arcsec pairs and about 18% of the 1.5-2 arcsec pairs look like one galaxy cut in two (rough, one look). So the negatives now contain many clumpy discs and spiral arms. The net may learn that "two blobs in one disc" means background. That could lower its score on a real figure eight, or raise it, and I cannot say which without a test. The flagged rate on plain backgrounds and the 2.2 logit threshold from the psf run would not carry over. I would train on total-flux files only, in a separate directory, and compare recall on the planted systems with the psf run.

## 3. Cutting the split share before scoring
Shares are of the 22,597 collected rows. Min flux means the fainter member. Medians: separation about 1.5 arcsec, fainter flux 4.3 uJy.

| Cut | Share kept | Projected pairs (UNVERIFIED) | Time at 2.5 s |
|---|---|---|---|
| All (3 uJy floor, ratio 3) | 100% | 43,000 | 30 h |
| Separation >= 1 arcsec | 89.7% | 38,700 | 27 h |
| Floor 5 uJy | 38.9% | 16,800 | 12 h |
| Floor 5 uJy and sep >= 1 | 34.5% | 14,900 | 10 h |
| Floor 10 uJy | 12.0% | 5,200 | 3.6 h |
| Floor 10 uJy and sep >= 1 | 9.5% | 4,100 | 2.9 h |

The separation cut barely changes the count and removes only the 0.3-1 bin. The thumbnails say the 1-1.5 bin is still about 30% split, so it does not solve the problem. A higher floor cuts the count a lot, but I have not checked whether it removes splits or just faint pairs. The 5 uJy floor would also move away from the 3 uJy floor in the stated limit. Flux ratio at or above 0.5 keeps 76% and flux sum above 20 keeps 19%, but I have no evidence that either one tracks splits. The parent columns do not help (parent_id is shared in nearly every pair). I would first draw a sheet of 40 pairs per option, look at it, and only then pick.

## 4. What it could change
The stated limit would not change. It is 3.0 divided by area times completeness, so about 0.05 per deg2 at 120 deg2 and completeness 0.5. A total-flux scan adds pairs, not area, and does not measure completeness. A null result leaves the limit where it is.

It would add a larger pair sample (about 43,000 against 6,929 rows), and it would show whether the net's top candidates look different on a population that includes fainter cores. It could also feed a faint-end check, because the total-flux cut reaches pairs that psf misses (72 of 89 on the test tile). It cannot test the Infinity galaxy range of 0.16 to 0.5 uJy, since the floor is 3 uJy. Those are flux_vis_psf values. On flux_detection_total the three Infinity sources are 7.3, 5.5 and 1.8 uJy, and the pair window edge is 0.3 arcsec, so A and B at 0.299 arcsec are dropped.

## 5. What needs my yes
- The scoring run, including training: it is heavy (hours of CPU), so it needs a yes. One yes covers one run.
- Any change of the floor or the separation cut counts as a new run.
- It must pause from 23:00 to 08:00 and keep to one core at low priority.
- I would not start until the collect is complete and I have chosen the cut from the sheets.

## Short report
242 files, 22,597 rows now, about 43,000 expected (UNVERIFIED), about 30 hours at 2.5 s (rate from an earlier run). Separation >= 1 keeps 90%. A floor of 5 keeps 39%, a floor of 10 keeps 12%. The limit stays as it is.

The collect over all 462 pilot tiles is finished: docs/TOTAL_FLUX_FULL_SET.md.
