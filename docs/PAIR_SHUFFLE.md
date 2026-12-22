# Shuffle check on four DR1 cones

I wanted to know how many of the close pairs in the catalogue are just chance neighbours. For four tiles I took the catalogue (flux_detection_total, vis_det=1, spurious_flag=0, 3 uJy floor), counted pairs 0.3 to 2.0 arcsec apart with a flux ratio of at most 3, and compared that with 200 shuffled catalogues. In each shuffle I kept the fluxes and drew the positions uniformly inside the same 0.40 deg cone, area-weighted on the sphere, and counted again with the same close_pairs call. The tiles are 102017741, 102020991, 102024480 and 102026029, one from each quarter of the tile list (seed 88). The source density is about 31,600 per deg2 at 3 uJy, 21,600 at 5 uJy and 12,900 at 10 uJy.

Pooled over the four cones (observed / shuffled mean, with the summed counts):

| Floor | 0.3-0.5" | 0.5-1" | 1-1.5" | 1.5-2" |
|---|---|---|---|---|
| 3 uJy | 0.18 (4 / 21.9) | 1.25 (127 / 101.5) | 1.83 (313 / 170.6) | 1.92 (460 / 239.7) |
| 5 uJy | 0.39 (4 / 10.2) | 1.07 (51 / 47.7) | 1.69 (134 / 79.5) | 1.90 (211 / 111.1) |
| 10 uJy | 0.29 (1 / 3.5) | 1.47 (25 / 17.0) | 1.48 (42 / 28.3) | 1.88 (75 / 39.8) |

The shuffled standard deviation per cone is about 2 at 0.3-0.5", 5 at 0.5-1", 6 to 7 at 1-1.5" and 8 at 1.5-2" for the 3 uJy floor, so a single cone is noisy in the two inner bins. The per-cone ratios vary a lot: at 3 uJy the 0.5-1" bin goes from 0.57 to 2.79.

What I read from it: below 0.5 arcsec the catalogue has far fewer pairs than chance, because the detection step rarely splits sources that close. From 0.5 to 1 arcsec the observed count is close to chance. Only at 1 to 2 arcsec is there a clear excess, about 1.5 to 1.9 times chance. This shuffle has no clustering, so observed/shuffled is an upper bound on the excess that clustering plus deblender splits cause. Real galaxies cluster, so some of that excess is physical neighbours or splits and not something new. If anything, the figure-eight window of about 1 arcsec is where chance pairs make up just over half of the 1 to 2 arcsec candidates (the share is shuffled/observed = 1/E, which is 52% to 55% for the ratios above). The excess is 45% to 48% (1 - 1/E), and part of it is galaxy clustering, which is physical, so the chance share is the shuffle estimate with no clustering.

What is not shown: only four cones, so the per-bin numbers are rough and the cone-to-cone scatter is large. There is no completeness correction, so the missing close pairs below 0.5 arcsec are not corrected for. The shuffle also keeps the flux list fixed and ignores the real sky density variation inside a tile, and I did not look at any images.
