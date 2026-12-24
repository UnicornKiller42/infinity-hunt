# MER flag columns used by scan_dr1.py

I wrote this to settle what spurious_flag, det_quality_flag and deblended_flag actually mean before I trust a pair that carries them. Checked on 17 Dec 2026. The statements below come from the sources listed at the end; what I could not confirm is listed under "What I could not verify".

## What the scan does with the flags today

scripts/scan_dr1.py queries `spurious_flag, det_quality_flag, deblended_flag` from `euclid_dr1_mer_catalogue_wide_survey` and stores all three for both members of each pair (meta columns 5 to 10). Two options filter on them, and both are off by default. `--drop-spurious` drops pairs where either member has `spurious_flag == 1`. `--drop-dq-mask MASK` drops pairs where either member has any of the given det_quality_flag bits set; the default is 0 (no cut), and the word `default` means the mask 1|4|8|128|256|1024. deblended_flag is recorded and never filtered on. spurious_prob is not stored, and the flag threshold is 0.5, so the 0.7 suggestion from DR1 cannot be applied without re-querying the catalogue.

## Column descriptions as IRSA publishes them

Pulled from the IRSA TAP schema (`TAP_SCHEMA.columns`, table `euclid_dr1_mer_catalogue_wide_survey`, https://irsa.ipac.caltech.edu/TAP/sync). The wording is short:

- spurious_flag: "Spurious source flag"
- spurious_prob: "Probability between 0 and 1 that the source is spurious"
- deblended_flag: "Flag marking if the object was originally blended with another one"
- blended_prob: "Probability that the source is blended with another source"
- det_quality_flag: "Detection step flags that could indicate the possible corruption of the MAG_STARGAL_SEP values"
- segmentation_area: isophotal area above the analysis threshold
- flag_vis (and flag_y, flag_j, flag_h): "Objects flag keeping track of the flagged pixels" in the VIS or NIR flag image
- binary_flag: "Flag for potentially binary stars" (stars, so not our case)

## DET_QUALITY_FLAG bit table

It is a bit field. The Euclid MER data product description (Q1 release) lists these bits, counted from 1, so "bit n" has the integer value 2^(n-1). Source: https://euclid.esac.esa.int/dr/q1/dpdd/merdpd/merphotometrycookbook.html

| Bit | Value | Meaning (documentation wording) |
|---|---|---|
| 1 | 1 | Source contaminated by close neighbors or has bad pixels |
| 2 | 2 | Source blended with another one (must comply with PARENT_ID not equal to -1) |
| 3 | 4 | Source saturated |
| 4 | 8 | Source close to a border |
| 8 | 128 | Source within the VIS bright star mask |
| 9 | 256 | Source within the NIR bright star mask |
| 10 | 512 | Source within an extended object area |
| 11 | 1024 | Source skipped by the deblending algorithm due to large pixel size |

Bits 5 to 7 are not listed on that page. The single-band FLAG_<band> columns use only the first four bits.

Supporting statements in the papers:

- Q1 MER paper (Romelli et al., arXiv:2503.15305, https://arxiv.org/abs/2503.15305), Sect. 8.3: objects inside the bright star masks (VIS, or any of Y, J, H) are marked in DET_QUALITY_FLAG "in two separate bits". In the star/galaxy separation part (section number not checked): POINT_LIKE_FLAG means POINT_LIKE_PROB > 0.96 and bits 1 to 4 of DET_QUALITY_FLAG equal to zero. I read the text from the arXiv v5 PDF.
- DR1 MER paper (arXiv:2611.17832, https://arxiv.org/abs/2611.17832), Sect. 2.8: same bright star masking as Q1, saturated centres and diffraction spikes are marked in DET_QUALITY_FLAG. Sect. 5.1: false detections along wide-survey diffraction spikes are marked in DET_QUALITY_FLAG, and wide versus deep data give different deblending results.

## SPURIOUS_FLAG

- It comes from a random forest classifier trained on simulation labels. SPURIOUS_PROB is the classifier output and the flag is set where the probability is above 0.5. In the Q1 test sample that threshold catches up to 90% of true spurious sources while wrongly labelling 0.13% of real ones. A threshold of 0.75 gives 0.04% real losses and 80% completeness. Source: Q1 MER paper, Sect. 8.2.
- Inputs include DET_QUALITY_FLAG and DEBLENDED_FLAG themselves, so the spurious flag is partly a function of them.
- DR1 uses the same tool (DR1 MER paper, Sect. 2.7). It says feedback from Euclid science working groups found 0.5 too aggressive and suggests 0.7 instead. The model was trained on pre-launch simulations and is tuned for the wide survey, with a better version still being worked on. So in the deep tables it is less trustworthy than in the wide one.

## DEBLENDED_FLAG and the other blending columns

- IRSA says it marks an object "originally blended with another one". The Q1 paper only says it is a flag "telling if the source comes from a blended parent" (Sect. 8.2). Deblending itself is done with ASTErIsM (a DENCLUE based clustering) on the VIS mosaic and the NIR stack separately, then merged (Q1 paper, Sect. 4.3).
- The Q1 paper shows two failure cases in Fig. 5: a galaxy next to two bright stars where a diffraction spike pulls another source into its segmentation, and spiral galaxies being cut into pieces. The DR1 paper (Sect. 5.1) finds over-deblending in the wide data compared to the deep data. So a deblended pair can be a real double, or one galaxy that was cut in two.
- Related columns that I did not use and could not define beyond the IRSA line: BLENDED_PROB, PARENT_ID (appears only as a condition for bit 2), SEGMENTATION_AREA, SEGMENTATION_MAP_ID.

## What I measured myself

I pulled 20,000 rows from the wide table in a 0.3 degree cone at RA 62.0, Dec -48.0 through the IRSA TAP endpoint. This is one field, so it is an illustration and not a statistic for the survey.

- Overall 5.0% have spurious_flag 1, 15.9% have deblended_flag 1.
- Rows with DET_QUALITY_FLAG 0: 76.7% of the sample, 0.3% spurious, 1.6% deblended.
- Bit 2 (value 2) is set in 2,856 rows and every one of them has deblended_flag 1. Another 334 rows have deblended_flag 1 without bit 2. So the two flags overlap almost fully but are not identical in this sample. That sample is all sources; on my 35,302 close pairs the two flags are identical.
- Share spurious among rows with a given bit: bit 2 33%, bit 128 38%, bit 256 33%, bit 1 18%, bit 512 5%, bit 3 (saturated) 5% (only 43 rows). Bit 4 (border) and bit 11 did not occur in a meaningful number (0 and 1 rows).
- Most common values: 0, 2, 512, 514, 386 (=2+128+256), 130, 128, 1.

## Which bits matter for real double versus artefact

For deciding whether a close pair is a real double:

- Bits 128 and 256 (bright star masks) are the clearest artefact signal. These sit on diffraction spikes and saturated halos, where false detections are common and the 33 to 38% spurious rate in my sample fits that. Drop.
- Bit 3 (saturated) means the photometry cannot be used for a flux ratio. Drop.
- Bit 1 (close neighbours or bad pixels) is the flag closest to what we look for, but it is raised for any contamination, including cosmic rays or bad pixels. It does not separate a real double from an artefact, it only says the measurement is suspect. I would not use it as a keep signal.
- Bit 2 and deblended_flag are one flag on my pairs. They say that the pair exists because the deblender split a blob. That is how a real double looks too, so dropping on it would throw away the very objects we want. But it is also how an over-deblended single galaxy looks, so the flag does not tell me which of the two I have. I keep these pairs and record it as one caution.
- Bit 512 (inside an extended object area) means the pair sits inside a larger galaxy, so clumps in a disk are a likely false positive. Only 5% spurious here, so the catalogue does not call them junk, but physically they are suspect. Keep but flag for the visual check.
- Bit 4 (border) and bit 1024 (skipped by deblending) are edge cases I would drop if they show up, since a skipped blob cannot have a trustworthy split.

## Recommendation for scan_dr1.py

Drop pairs where either member has spurious_flag 1 (a spurious_prob cut at 0.7, as DR1 suggests, would need the probability to be queried and stored first) or any of the DET_QUALITY_FLAG bits 1, 3, 4, 128, 256, 1024, and keep but mark the blend flag (bit 2 and deblended_flag together, one mark) and bit 512.

## What I could not verify

- The bit table above is from the Q1 data product description. A DR1 version of that page exists and lists the same table (see MER_FLAGS_CHECK.md), so the bits look unchanged in DR1; I read it only as a text summary. On 2026-12-17 I checked the DR1 MER paper (arXiv:2611.17832) text: it has no bit table for DET_QUALITY_FLAG (its Table 2 covers only the Sersic fit flags), so the assumption is neither confirmed nor contradicted. The values I saw in the DR1 table (0, 2, 512, 514, 386, 130, 128, 1, 384, 256, 3, 258, 390, 640, 642) are all sums of bits on that list, which is consistent but not proof. Bits 5 to 7 are undocumented.
- The exact definition of DEBLENDED_FLAG and BLENDED_PROB. IRSA and the Q1 paper give one line each, and the real rule (and how BLENDED_PROB is derived) is not stated in anything I read.
- I did not find an official recipe for separating real doubles from over-deblended single galaxies using these flags. The recommendation above is my own reading of the bit meanings plus one small sample, not a Euclid rule.
- Whether the spurious fractions per bit hold outside the one field I sampled.
- I read the DR1 cookbook page and the product card only partly (see MER_FLAGS_CHECK.md), plus the IRSA schema, the Q1 cookbook page and the two papers.

## Sources

- IRSA TAP schema query: https://irsa.ipac.caltech.edu/TAP/sync (TAP_SCHEMA.columns, table euclid_dr1_mer_catalogue_wide_survey)
- Euclid Q1 MER data product, photometry cookbook (DET_QUALITY_FLAG table): https://euclid.esac.esa.int/dr/q1/dpdd/merdpd/merphotometrycookbook.html
- Romelli et al., Euclid Q1, The Euclid MERge Processing Function: https://arxiv.org/abs/2503.15305
- Euclid DR1, The MERge processing: https://arxiv.org/abs/2611.17832
