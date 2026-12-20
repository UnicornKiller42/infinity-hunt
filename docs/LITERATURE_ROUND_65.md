# Literature round 65 (2026-12-20): which MER flux column is a total flux, and which one the 3 uJy density and pair cuts should use

Question: my 3 uJy floor and the density of 1.0e4 per deg2 use flux_vis_psf. Which MER flux columns are total fluxes and which are PSF or aperture fluxes, how does a PSF flux behave for extended galaxies, what do the Q1 MER paper (arXiv:2503.15305) and the DR1 MER paper (arXiv:2611.17832) and the DR1 documentation say, and how many extra sources would a total-flux cut at 3 uJy add? The open item is the density gap in docs/LITERATURE_ROUND_59.md and docs/DECISIONS_NEEDED.md.

Method and limits. I read the arXiv HTML of both MER papers through the fetch tool, which summarises each page, in chunks (characters 0 to 200,000 of the Q1 paper, 100,000 to 200,000 of the DR1 paper, plus a targeted pass on DR1 Sect. 3.6 and Sect. 5). I did not read the first 100,000 characters of the DR1 paper as a column listing, and I did not read the last 7,000 (Q1) or 17,000 (DR1) characters; the last part of DR1 was only the bibliography. I read the Q1 and DR1 MER Photometry Cookbook pages the same way. I ran no code, opened no catalogue and edited no existing file. I grepped docs/MER_FLAGS.md and docs/LITERATURE.md first: the columns flux_detection_total and flux_vis_psf appear there (LITERATURE.md R3.1 and the Infinity-galaxy notes), but nobody had read what the papers say about which one is a total flux. Anything I could not confirm at the source is marked UNVERIFIED.

## Result in one line

flux_detection_total is the total flux (Kron aperture on the detection mosaic, the equivalent of FLUX_AUTO); flux_vis_psf is a PSF-fitting flux (T-PHOT, VIS only) and is not a total flux; the DR1 MER paper says to use the PSF photometry with caution; and I found no paper that gives the number of extra sources a total-flux cut at 3 uJy adds. That number has to come from my own re-query.

## References

1. Euclid Collaboration, Kümmel et al. 2026, "Euclid Data Release 1 (DR1): The MERge processing", arXiv:2611.17832 (text read in part, through the summariser; abstract, Sect. 2.5, 3.6, 5 read).
   Abstract and Sect. 2.5: four photometric measurements, namely Kron total flux, aperture photometry on PSF-matched images, template fitting, and Sérsic fitting. The Kron total flux is measured on the detection mosaic; the other bands are put on a total scale by adding aperture colours. The paper says T-PHOT can in principle give total fluxes, but that this is limited by the segmentation area and the PSF extent, so it suggests colours instead.
   Sect. 5: the column is printed as FLUX_DETECTION_TOTAL, and the text says this Kron photometry "does not depend on the PSF model and its normalization". The same section says DR1 decided not to re-normalise any PSF, and that PSFs that are not normalised are "not the best choice in all cases", for example for large extended sources.
   Sect. 3.6 (photometry validation): the PSF-fitting offset is about -0.13 mag, mostly from a software bug in the T-PHOT procedure found after the DR1 processing, which affects mainly bright point-like sources. The paper's advice is to use those measurements with caution, "in particular the PSF photometry". The band and magnitude range of the -0.13 mag are not given in what I read (UNVERIFIED).
   What it gives me: the paper itself tells me flux_vis_psf is the weakest of the DR1 fluxes. A -0.13 mag offset at the bright end is a factor 1.13 in flux; I do not know whether it applies at 3 uJy (I_E = 22.7), so I cannot say it moves the count.
   Not found: the column names FLUX_VIS_PSF, FLUX_VIS_SERSIC, FLUX_VIS_1FWHM_APER and FLUX_SEGMENTATION are not printed in the parts I read; Sect. 2.9, 6.2 and 7 (catalogue content) were not opened as text (UNVERIFIED).

2. Euclid Collaboration, Romelli et al. 2025, Q1 "From images to multiwavelength catalogues: the Euclid MERge Processing Function", arXiv:2503.15305 (characters 0 to 200,000 read through the summariser; Sect. 2, 6, 7.2, 9.5, A.3).
   Sect. 6: "the total flux of each object is estimated as the flux within a Kron elliptical aperture on the detection image" (VIS mosaic for most sources, NIR stack for NIR-only sources), corresponding to FLUX_AUTO in SExtractor 2. Circular apertures on PSF-matched images have diameters that are integer multiples of the FWHM of the worst band; the total flux in another band is the aperture flux scaled by the total-to-aperture ratio in the detection band. The flux inside the segmented area is also given (FLUX_ISO in SExtractor 2). PSF-fitting flux is given for VIS only, from T-PHOT. Template-fitting fluxes are typically fainter than aperture totals because blended light is removed. For extended galaxies the paper calls template fitting more accurate; for bright point-like sources aperture totals were more accurate than template fitting in the NIR in Q1.
   Sect. 7.2: the Sérsic flux is the integrated model flux, in VIS and NIR from the first pass and in EXT bands from the second pass with shape parameters fixed from VIS.
   Sect. 9.5: Gaia offsets for I_E < 19.5 in EDF-South are I_E -0.07 mag (A-PHOT), Y_E -0.08 mag (T-PHOT), changing between observing phases.
   Sect. A.3: more than 3,200 columns, so the paper sends the reader to the MER DPDD for names. I did not find a sentence about how PSF flux behaves for extended galaxies in the parts I read.

3. ESA, MER Photometry Cookbook, Q1 page euclid.esac.esa.int/dr/q1/dpdd/merdpd/merphotometrycookbook.html and DR1 page euclid.esac.esa.int/dr/dr1/dpdd/merdpd/merphotometrycookbook.html (both opened through the summariser; the two gave the same descriptions).
   Column descriptions as I could read them:
   - FLUX_DETECTION_TOTAL: "flux measured within a Kron aperture in the detection mosaic"; "the best estimate of the total flux" in the detection band; corresponds to FLUX_AUTO.
   - FLUX_SEGMENTATION (printed on the page as "FLUX SEGMENTATION", no underscore): "flux within the segmented pixels of a source", FLUX_ISO in SExtractor. This is neither a total flux nor a fixed aperture; it is the isophotal flux and misses the wings.
   - FLUX_VIS_PSF: "fluxes from PSF-fitting on VIS only".
   - FLUX_<band>_SERSIC (so FLUX_VIS_SERSIC): "fluxes from model-fitting (single Sersic models) obtained using SourceXtractor++"; "total flux estimates from the model fitting". The VIS name is my reading of the pattern; the page does not print FLUX_VIS_SERSIC itself.
   - FLUX_<band>_nFWHM_APER with n = 1, 2, 4 (so FLUX_VIS_1FWHM_APER): fixed circular apertures on images PSF-matched to the worst band, diameter n times the FWHM of the worst band PSF. Not a total flux.
   - FLUX_<band>_TEMPLFIT: template fit, "can be taken directly as a total flux, especially for EXT bands".
   Recommendation printed: use FLUX_DETECTION_TOTAL as the reference flux and check DET_QUALITY_FLAG; for colours use aperture or template fluxes; for totals in other bands scale the detection flux by a colour. Fluxes are in uJy with m_AB = -2.5 log10(flux) + 23.9.
   What it does not say: nothing on how FLUX_VIS_PSF behaves for extended sources, and no statement for or against using it as a total flux. The description "PSF-fitting on VIS only" implies it is not a total-flux estimator, but that is my inference.

4. Euclid strong-lensing search in DR1, arXiv:2612.10219 (search-result snippet only, UNVERIFIED), and the Explanatory Supplement front page euclid.esac.esa.int/dr/dr1/expsup/ (search result only, titles). The snippet says aperture diameters of 1, 2 and 4 FWHM in VIS; I did not open the paper. Listed only so I do not search for it again.

## How a PSF flux behaves for extended galaxies

No source I read states this for MER. The general behaviour follows from the definition: a PSF fit scales one point-source profile to the central pixels, so a galaxy that is wider than the PSF has flux outside the fit and the PSF flux comes out below the total. The size of the loss depends on the size and profile of the galaxy and on the VIS PSF; I have no number for it from the papers (UNVERIFIED as a MER statement; it is my own reasoning, and the DR1 caution in Sect. 3.6 and the Sect. 5 remark on extended sources are the only supporting text I found). The consequence for my cut is one-sided: a galaxy with a true total of 3 uJy can have a flux_vis_psf below 3 uJy, so flux_vis_psf >= 3 uJy leaves out some sources a total-flux cut would keep, and my density from flux_vis_psf is a lower bound on the density for the same cut on a total flux.

## Which column the cuts should use

- Density: flux_detection_total (positive, spurious_flag = 0) is the column the documentation calls the best total flux, and it does not depend on the PSF model. If the 3 uJy floor means "a source of 3 uJy total", the density should use it. flux_vis_sersic is a second total estimate from a model fit, but it depends on the fit converging, so I would use it only as a cross-check (my choice, not from a paper).
- Pair cuts: the same. A flux ratio between the two members of a pair should be taken on one flux type for both members. For a pair whose members are partly blended, the Kron aperture of one member can include light from the other, so the flux ratio from flux_detection_total can be off for the closest pairs; flux_vis_1FWHM_APER suffers from the same blend problem and is a fixed aperture, so I do not see a better choice in the catalogue. I would report the ratio from flux_detection_total and from flux_vis_psf and say where they disagree.
- What stays on flux_vis_psf: nothing I can defend from the documentation. The existing result (1.0e4 per deg2) should be labelled "flux_vis_psf >= 3 uJy" wherever it appears, until the re-query is done.

## How many extra sources a total-flux cut adds

No paper I read gives this. Neither MER paper compares source counts for the different flux columns, and the DR1 paper's only count in what I read is the wide-to-deep match (96,704 of 114,810 wide objects matched, Sect. 6.1), which is not a flux comparison. A rough bound from the gap in docs/LITERATURE_ROUND_59.md: if the published slope behind 2.75e4 were right, the total-flux density would be up to a factor 2.7 higher; that factor comes from my own scaling, not from a MER paper, and the other reasons listed in round 59 (NaN rows, mask area, galaxies only) could explain part of it. I take the measured number from the one-cone re-query in docs/DECISIONS_NEEDED.md and treat any figure before that as unsettled.

## Not found

- A MER statement on flux_vis_psf for extended galaxies, or any size of the loss.
- The band and magnitude range of the -0.13 mag PSF offset in DR1 Sect. 3.6.
- A count of sources added by a total-flux cut at 3 uJy, in either paper or either cookbook.
- The printed names FLUX_VIS_PSF, FLUX_VIS_SERSIC and FLUX_VIS_1FWHM_APER in the two papers (only FLUX_DETECTION_TOTAL is printed in the DR1 text I read); the exact DR1 DPDD column table for the main catalogue was not opened.
- DR1 text of the first 100,000 characters read for column names, and the last 7,000 characters of the Q1 paper.

## Index lines

## Round 65 (2026-12-20): MER flux columns, total flux against PSF flux, for the 3 uJy density and pair cuts

Four entries, the two MER papers (arXiv:2503.15305 characters 0 to 200,000; arXiv:2611.17832 partly) and the MER Photometry Cookbook Q1 and DR1 pages, all through the fetch summariser; arXiv:2612.10219 snippet only. flux_detection_total is the Kron total flux on the detection mosaic ("best estimate of the total flux", FLUX_AUTO equivalent, independent of the PSF model per DR1 Sect. 5); flux_vis_psf is a T-PHOT PSF-fitting flux on VIS only, and DR1 Sect. 3.6 reports a -0.13 mag PSF-fitting offset, mostly from a bug found after processing, and advises using the PSF photometry with caution; flux_segmentation is the isophotal flux; flux_vis_sersic is the model total; flux_vis_1fwhm_aper is a fixed aperture. No source says how PSF flux behaves for extended galaxies (my reasoning: it underestimates, so my 1.0e4 is a lower bound) and none gives the number of sources a total-flux cut adds at 3 uJy; the re-query in docs/DECISIONS_NEEDED.md has to measure it. The density and pair cuts should use flux_detection_total, with flux_vis_psf as a comparison.
