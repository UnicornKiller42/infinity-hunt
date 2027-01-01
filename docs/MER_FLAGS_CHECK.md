# MER flags: primary-source check (18 Dec 2026)

Question: can the DET_QUALITY_FLAG bits in MER_FLAGS.md be confirmed for DR1 from a primary source?

## Result
A DR1 version of the MER photometry cookbook exists and lists the same bit table as Q1:
- Q1: https://euclid.esac.esa.int/dr/q1/dpdd/merdpd/merphotometrycookbook.html
- DR1: https://euclid.esac.esa.int/dr/dr1/dpdd/merdpd/merphotometrycookbook.html

MER_FLAGS.md said I found no DR1 table. For the table that is now settled. I read the DR1 page only as a text summary, so the wording below is paraphrased and I did not check it line by line.

## Bits (same on both pages)
- Bit 1 (1): contaminated by close neighbours or bad pixels
- Bit 2 (2): blended with another source, requires PARENT_ID not -1
- Bit 3 (4): saturated
- Bit 4 (8): close to a border
- Bits 5 to 7: not listed (undocumented)
- Bit 8 (128): inside the VIS bright star mask
- Bit 9 (256): inside the NIR bright star mask
- Bit 10 (512): inside an extended object area
- Bit 11 (1024): skipped by the deblender because of large pixel size

## SPURIOUS_FLAG and related columns
Neither cookbook page defines SPURIOUS_FLAG. The DR1 product card (https://euclid.esac.esa.int/dr/dr1/dpdd/merdpd/dpcards/mer_finalcatalog.html) gives one line each, with no bit table:
- SPURIOUS_FLAG: "Spurious source flag"
- SPURIOUS_PROB: probability between 0 and 1 that the source is spurious
- DEBLENDED_FLAG: flag marking if the object was originally blended with another one
- DET_QUALITY_FLAG: detection step flags that could indicate possible corruption of the MAG_STARGAL_SEP values

Only the first 100,000 of 180,326 characters of that card were read. The threshold for SPURIOUS_FLAG (0.5) still rests on the Q1 paper, arXiv:2503.15305.

## Unverified
- Whether the DR1 table is a copy of the Q1 table or was re-checked for DR1. Same wording does not prove the bits are produced the same way.
- Bits 5 to 7, the exact DEBLENDED_FLAG rule, and the rest of the product card.
- A search found DR1 papers that keep only DET_QUALITY_FLAG values 0, 2 and 512, and one ADQL query using det_quality_flag < 3. These are user cuts, not definitions.

## Update: the 0.5 spurious cut (18 Dec)

The DR1 MER paper (arXiv:2611.17832, Sect. 2.7) is the only DR1 passage on SPURIOUS_FLAG. It uses the same random-forest tool as Q1 (arXiv:2503.15305, Sect. 8.2: 430k simulated sources, 26 features, 50 % cut, up to 90 % completeness, 0.13 % of real sources lost). It gives no DR1 purity or completeness numbers. It says user feedback finds 0.5 "seems too aggressive" and suggests 0.7. So my 0.5 cut rests on the Q1 paper alone, and the DR1 text argues for a looser cut. Neither paper says how often real close companions (<2 arcsec) are flagged. DET_QUALITY_FLAG and DEBLENDED_FLAG may be inputs to the classifier, so real deblended pairs could be flagged more often than average. That is untested. The check is to store the spurious probability and compare pair recovery at 0.5, 0.7 and no cut. I read the first 100k of 180k characters of the DR1 product card only.

Correction on my side: the scan stores `spurious_flag` per pair member (`scripts/scan_dr1.py`, `FLAGS` and the query in `catalogue()`) and only drops pairs when run with `--drop-spurious`, which is off by default. So the 0.5 cut matters only where that option is used. The stored value is the binary flag, not the probability, so a comparison at 0.7 needs a new catalogue query.
