# LoTSS-DR3 paper (Shimwell et al. 2026, arXiv:2602.15949): numbers for EDF-N

Read on 18 Dec 2026 via arxiv.org/html. The page is about 161,000 characters
long and I read all of it, but through a summarising fetch tool, not line by
line myself. Figures below are the tool's quotes of the text and were not
checked against the PDF.

## Numbers

- Area: 19,035 deg2 for the 1,580 mosaics (Sec. 4), given as 46.1% of the whole
  sky. The paper also says "88% of the northern sky". It does not reconcile
  the two percentages.
- Declination range: not stated for the survey. The text gives no north or
  south limit. Only the 10 deg line is mentioned (lower resolution below it).
- Median rms: 92 uJy/beam for the mosaics (abstract, Sec. 4, Sec. 7).
- Best and worst rms: the abstract says 68 uJy/beam at high observing
  elevations and 183 uJy/beam at the celestial equator. These are described
  as typical values, not as a mosaic minimum and maximum. For single 8x8 deg
  field images (Sec. 3.3, Galactic plane excluded): range 29 to 438, median
  112 uJy/beam.
- Resolution: 6 arcsec (9 arcsec below Dec +10). 20 arcsec mosaics also exist.
- Frequency: 120 to 168 MHz, centre 144 MHz.

## Noise versus declination and edge

- Noise depends on observing elevation. Higher elevation gives lower noise
  (Sec. 3.3, Fig. 8, which plots median noise in 5 deg declination strips;
  the text gives no per-strip numbers). Minimum elevation is 30 deg.
- Fields above Dec +20 usually get the full integration in one observation.
- No statement on survey-edge noise was found.
- Dec +66, RA 18h is not mentioned anywhere. Nothing in the text says it is a
  high-noise region. By the elevation argument it should be on the low-noise
  side, but that is my inference, not a statement from the paper.

## Not verified

- The Fig. 8 curve value near Dec +66 (need the figure or the rms maps).
- Whether the northern edge of the footprint lies near Dec +66.
- Anything in the appendices, which the fetch tool may have summarised only partly.
- Next step: read the Fig. 8 plot, or sample the DR3 rms map at the position.
