# What the flags say about the total-flux pairs

I looked at 131 collected tile files from the total-flux collect. All 131 loaded, 130 of them hold pairs, and together they give 11,951 pairs (flux_detection_total). The run was still adding files, so this is a snapshot.

## All collected tiles (11,951 pairs)

Bit set on either member:

| Flag | Pairs | Share |
|---|---|---|
| 1 close neighbours/bad pixels | 269 | 2.3% |
| 2 blended with parent | 11,681 | 97.7% |
| 128 VIS star mask | 454 | 3.8% |
| 256 NIR star mask | 479 | 4.0% |
| 512 extended area | 239 | 2.0% |
| 1024 skipped by deblender | 0 | 0.0% |

In the 11,951-pair snapshot, bit 2 and DEBLENDED_FLAG give the same counts: both members 11,529 (96.5%), at least one 11,681 (97.7%). On the full 35,302 pairs the two flags are identical, 95.6% on both members and 97.0% on at least one. I count them as one flag. The check is in scripts/pair_flag_check.py. Only 187 pairs have no DET_QUALITY bit on either member. The spurious flag is never set.

Separation (range 0.31 to 2.0 arcsec):

| Bin | Pairs | Share |
|---|---|---|
| 0.3-0.5 | 66 | 0.6% |
| 0.5-1 | 1,144 | 9.6% |
| 1-1.5 | 3,985 | 33.3% |
| 1.5-2 | 6,756 | 56.5% |

Flux ratio (fainter over brighter): 0.25-0.5 has 2,929 pairs (24.5%), 0.5-0.75 has 4,554 (38.1%), 0.75-1 has 4,468 (37.4%). Nothing sits below 0.25. The median ratio is 0.67. The median flux is 5.67 over all members, 5.74 for the first member and 5.60 for the second.

## One tile, 102015157_646177069_VIS

The total run has 89 pairs and the psf run has 18. Within 0.1 arcsec, 17 are shared and 72 are total-only.

| | Shared (17) | Total-only (72) |
|---|---|---|
| bit 1 | 0 | 0 |
| bit 2 | 17 | 71 |
| bit 128 | 4 | 1 |
| bit 256 | 4 | 3 |
| bit 512 | 0 | 3 |
| bit 1024 | 0 | 0 |
| deblended_flag on both (same as bit 2) | 17 | 71 |
| median separation | 1.09 | 1.65 |
| median flux | 16.1 | 5.76 |
| median flux ratio | 0.64 | 0.67 |

## What I read from this

Bit 2 and DEBLENDED_FLAG are identical on the full 35,302 pairs, so they are one piece of information, and it does not separate real doubles from junk. The star-mask bits are rare overall. They are more frequent among the shared pairs (4 of 17 each) than among the total-only ones (1 and 3 of 72), but that is a handful of pairs on one tile. The clearer difference is that shared pairs are tighter and brighter.

## Not shown

I did not check which flagged pairs are real lenses or artefacts. I did not look at the pair images. The flux unit is not stated in the files, so the medians carry no unit. The tile comparison is a single tile, so the shared versus total-only differences are small-number comparisons. I did not count the other bits, for example 4 (226 pairs) and 8 (4 pairs), beyond what is in the tables.

# Quick look at thumbnails (21 December 2026)

Three sheets of 40 random pairs from the DR1 npz files so far (seed 82, one asinh stretch, separation under each cutout). Pool sizes: 1271 pairs at 0.3-1.0 arcsec, 4200 at 1.0-1.5, 7091 at 1.5-2.0. This is one reviewer's quick look at thumbnails, not a measurement. The counts are rough, give or take a few.

**0.3-1.0 arcsec.** About 12 look like two separate galaxies. About 18 look like one galaxy cut in two: face-on discs, a bright knot in a disc, a spiral arm, a bar. About 4 look like stars or artefacts, mostly very bright close doubles with diffraction halos. About 6 are unclear.

**1.0-1.5 arcsec.** About 16 look like two separate galaxies. About 12 look like one galaxy cut in two, mostly clumpy discs and faint spirals. About 4 look like stars or artefacts. About 8 are unclear, several of them very faint.

**1.5-2.0 arcsec.** About 24 look like two separate galaxies, often one bright and one fainter, or two in a visible group. About 7 look like one galaxy cut in two, mostly long thin discs and tails. About 3 look like stars or artefacts, including one near a bright star with spikes. About 6 are unclear.

The split-galaxy share falls clearly as the separation grows. In the first sheet it is the biggest group.
