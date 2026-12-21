# Total-flux collect, full set (462 tiles)

The collect is finished. I read all 462 files in ~/ih-runs/dr1_total/npz (flux column flux_detection_total) and removed repeats from overlapping tiles with dedup_rows from scan_dr1.py. I gave it a constant score so it keeps the first copy.

## 1. Counts

| Item | Value |
|---|---|
| Files | 462 |
| Pair rows | 43,027 |
| Unique pairs | 35,302 (18% of rows were repeats) |
| Tiles with fewer than 5 backgrounds | 32 (14 of them have none) |
| Rows in those tiles | 2,144 |
| Unique pairs in those tiles | 425 |

## 2. Cuts on the fainter member (unique pairs)

| Fainter flux | Pairs | Hours at 2.5 s | With sep >= 1" | Hours |
|---|---|---|---|---|
| >= 3 uJy | 35,302 | 24.5 | 31,379 | 21.8 |
| >= 5 uJy | 13,814 | 9.6 | 12,107 | 8.4 |
| >= 10 uJy | 4,358 | 3.0 | 3,408 | 2.4 |
| >= 20 uJy | 1,825 | 1.3 | 1,199 | 0.8 |

The 2.5 s per pair comes from an earlier run and I have not measured it on these files. The training step is not included.

## 3. Separation of unique pairs

| Separation (arcsec) | 3 uJy cut | 10 uJy cut |
|---|---|---|
| 0.3-0.5 | 210 | 97 |
| 0.5-1 | 3,713 | 853 |
| 1-1.5 | 12,246 | 1,236 |
| 1.5-2 | 19,133 | 2,172 |

## 4. Star masks (det_quality bit 128 or 256 on either member)

| Cut | All separations | Sep >= 1" |
|---|---|---|
| >= 3 uJy | 4.7% | 4.1% |
| >= 5 uJy | 6.9% | 5.1% |
| >= 10 uJy | 17.3% | 12.6% |
| >= 20 uJy | 38.4% | 31.9% |

## 5. Pair density

| Cut | Per deg2 on 105.1 | Per deg2 on 107.3 |
|---|---|---|
| >= 3 uJy | 336 | 329 |
| >= 5 uJy | 131 | 129 |
| >= 10 uJy | 41.5 | 40.6 |

The PSF-based number was 57 per deg2 (unique, 3 uJy). Total flux gives about six times that at 3 uJy. At 10 uJy it is a bit below the PSF number. The 105.1 deg2 belongs to the 430 scored tiles, but these pairs come from all 462 tiles, so the 107.3 column is the consistent one.

## What is not shown
I did not check which of these pairs are one galaxy cut in two, so the cuts are counted but not judged. I did not look at the repeat removal by eye. The star-mask share is a union over both members. Flux is read as uJy from the file and not checked against the catalogue. The time estimates are not measured.
