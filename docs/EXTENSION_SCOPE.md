# Should issue 6 include COSMOS-Web and Hubble?

Checked 1 January 2027, from web pages only. Nothing was downloaded.

## Area and depth

| Data | Area (deg2) | 5 sigma depth (AB) |
|---|---|---|
| [COSMOS-Web NIRCam](https://arxiv.org/abs/2211.07865) | 0.54 | 27.5 to 28.2 (planned, 5 sigma point source, NIRCam survey) |
| [Hubble ACS COSMOS, F814W](https://arxiv.org/abs/astro-ph/0703095) | 1.64 | 27.2 (point source) |
| Other public JWST imaging | not totalled | varies |

The 27.5 to 28.2 range is the planned 5 sigma point-source depth in the Casey et al. overview abstract, not a measured value. Round 24 cites Franco et al. (arXiv:2506.03256), whose abstract gives 26.7 to 28.3 AB at 5 sigma in 0.15 arcsec apertures for the final mosaics, without naming the bands the range covers.

For other JWST fields I only saw search summaries: [JADES](https://arxiv.org/abs/2601.15954) about 0.13 deg2 and [PANORAMIC](https://arxiv.org/html/2410.01875v1) about 0.15 deg2. I found no archive total. COSMOS-Web and ACS share the COSMOS field (overlap not measured).

## Effect on the limit

The limit is 3 / (A x C). At A = 120 deg2 and C = 0.5 it is 0.050 per deg2. Adding ACS gives 0.0493, about 1.4% tighter. Even 3 deg2 of new area, my generous guess for ACS plus other JWST fields, gives 0.049. On its own, ACS would give 3.7 per deg2 and COSMOS-Web 11.

This arithmetic also flatters the addition. The 120 deg2 limit holds for cores above about 3 uJy. Deeper data would mainly open a fainter range, with its own unmeasured C and a much weaker limit. COSMOS-Web also contains the Infinity galaxy, so a zero-detection formula does not apply there without deciding how to treat it.

## Cost

[COSMOS2025](https://cosmos2025.iap.fr/nircam.html) science mosaics are about 7.7 GB per filter at 60 mas and 31 GB at 30 mas. The [IRSA page](https://irsa.ipac.caltech.edu/data/COSMOS/images/acs_mosaic_2.0/) lists 144 ACS tiles, each under 2 GB unzipped. It states no compressed total. The issue thread counted 81 tiles, about 140 GB unzipped, and measured 37 kB/s from IRSA. At that rate, 7.7 GB would take about 58 hours.

No page I read states a price or a compute time. The larger cost is vetting. The first ACS tile gave many false candidates, and `scripts/scan_acs.py` trains on each tile it scans.

## Recommendation

Close the COSMOS-Web and Hubble part of issue 6 as not worth doing for the limit. Note that one ACS tile was partly scanned (rows 0 to 8000) with no figure-eight candidate among its flagged windows, and that no full run was made. A recovery test on the Infinity galaxy or a faint-end study could be a separate issue later.

## Unverified

Other JWST areas, download times and licence terms are unchecked, and the depths are not strictly comparable. The COSMOS2025 and IRSA figures come from automatic page summaries.
