# Literature round 55 (2026-12-19): VIS PSF FWHM for the injection tests, and the Cartwheel X-ray luminosity range

Question: two numbers in my docs need a source check. First, docs/INJECTION_PLAN.md (lines 21 and 59) and scripts/inject_galsim.py call 0.14 arcsec "the DR1 single-exposure" VIS PSF FWHM. Second, the older notes say ring ULXs are at "1e39 to 1e40 erg/s" (docs/XRAY_RADIO.md line 120, docs/LITERATURE.md line 1010), which round 39 already said should read "up to 1e41". There is no docs/LITERATURE_ROUND_12.md; the sentence round 39 quotes sits in LITERATURE.md and XRAY_RADIO.md.

Method and limits. I fetched abstract pages and the HTML versions of the papers through a tool that summarises pages and cuts long ones, so "page opened" means I saw part of the text, not all of it. I read no PDF in full (the VIS instrument PDF was too large to fetch). I ran no code and edited no existing file. Anything I could not confirm at the source is marked UNVERIFIED.

## Result in one line

0.14 arcsec does not match anything I could find. The Q1 VIS paper gives 0.16 arcsec for the PSF, and I found no DR1 paper that gives 0.14 (none opened). The Cartwheel sources reach 1e41 erg/s, so "1e39 to 1e40" is too low at the top.

## References

1. arXiv:2405.13492, Euclid VIS instrument paper (abstract page and HTML, first 200,000 characters of 269,000 opened; the last part was not read).
   The abstract gives 0.1 arcsec sampling and a "spatial resolution of 0.18 arcsec" without calling it a PSF FWHM. The only other angular values I saw are 0.3 arcsec (reference galaxy size for the depth figure, not the PSF) and 0.23 arcsec (the Phase-0 image-quality requirement). The text says the PSF from the optics is within specification and was confirmed so after in-orbit focusing, with no number in the part I read.
   Effect: no support for 0.14. The 0.18 and 0.23 figures are requirement-level, not a measured per-exposure FWHM. A measured value may be in the last 69,000 characters (UNVERIFIED).

2. arXiv:2503.15303, Euclid Q1 VIS processing and data products (abstract and the first 100,000 of 197,000 characters opened).
   Abstract: "Image quality is stable over all Q1 images with a FWHM of 0.16 arcsec." The stacks combine four nominal and two short exposures and reach I_E = 25.6. A search summary gives a model-PSF range of 0.157 to 0.164 arcsec by quadrant with a mean of 0.158 arcsec; I did not see those numbers in the text I opened (UNVERIFIED). I found no separate FWHM for the stacks.
   Effect: this is the best primary value I have for a single VIS exposure, and it is 0.16, not 0.14. It is Q1, not DR1.

3. arXiv:2503.15305, Euclid Q1 MER pipeline (abstract and first 100,000 of 203,000 characters opened).
   Describes that the input PSFs are propagated to each mosaic and evaluated at source positions. No FWHM in the part I read. A search summary says Table 2 gives propagated PSFs 30 to 35 percent larger than the input PSFs; I did not see that table (UNVERIFIED). 0.16 times 1.30 to 1.35 is 0.21 to 0.22 arcsec (my arithmetic, built on an unconfirmed number).
   Effect: this would put the mosaic nearer 0.2 than the 0.19 I use, but only if Table 2 says what the summary claims.

4. arXiv:2503.15302, Euclid Q1 overview (abstract; text up to character 200,000 of 219,000 opened).
   Introduction: "VIS is a broad-band optical imager with a spatial resolution of 0.18 arcsec." The photometric masks include a PSF map that tracks the PSF FWHM, with no values given. No single-exposure or stack FWHM.

5. arXiv:2405.13500, Euclid ERO, globular clusters in Fornax (search snippet only; UNVERIFIED).
   The snippet says the average PSF in a two-exposure VIS stack has FWHM 0.19 arcsec (1.9 pixels), about 20 percent larger than the native frames. That would put the native value near 0.16 arcsec, which agrees with item 2, and the stack near 0.19, which is what my GalSim default for the mosaic already assumes.

6. DR1 MER and VIS papers. Not found, not opened. I did not locate a DR1 paper that states a VIS PSF FWHM, so "DR1 single-exposure 0.14" has no source in my notes. UNVERIFIED either way.

7. arXiv:astro-ph/0309253, Gao, Wang, Appleton and Lucas 2003 (abstract page opened).
   Chandra ACIS-S, 0.5 to 10 keV. More than 20 ULXs at about 3e39 erg/s or more, over a dozen in the outer ring, and one hyperluminous source at about 1e41 erg/s (isotropic). Directly supports "up to 1e41".

8. arXiv:astro-ph/0407446, Wolter and Trinchieri 2004 (abstract page opened).
   Many Chandra sources, mostly along the ring, all at least 1e39 erg/s. The brightest is about 1e41 erg/s, possibly the most luminous non-nuclear source then known, point-like at Chandra resolution, with a distance of 122 Mpc. The abstract names no energy band.

9. arXiv:0905.1230, Crivellari, Wolter and Trinchieri 2009, A&A 501, 445 (search summary only; not opened; UNVERIFIED).
   The summary says eight sources tied to the Cartwheel at or above 1e39 erg/s, the brightest already published earlier, three companion galaxies at 1e39 to 1e40 erg/s, and gas near 1e40 erg/s. This is probably where the "1e39 to 1e40" wording came from: it fits the companions and the bulk of the ring, not the brightest source. I did not read the luminosity table.

10. arXiv:1806.02746, Wolter, Fruscione and Mapelli 2018 (abstract page opened). 63 ring sources in seven galaxies, 50 at 1e39 erg/s or more. The abstract gives no upper bound.

## Replacement wording

PSF (docs/INJECTION_PLAN.md line 21): the single-exposure value in the Q1 VIS paper is 0.16 arcsec (arXiv:2503.15303, abstract). I have no DR1 value, so I should say that and not label any number "DR1".

Cartwheel (docs/XRAY_RADIO.md line 120, docs/LITERATURE.md line 1010): the ring ULXs are mostly at 1e39 to 1e40 erg/s, with the brightest at about 1e41 erg/s (Gao et al. 2003, Wolter and Trinchieri 2004). The conclusion does not change: even 1e41 erg/s at z of 1.1 is far below any survey limit, so a detection still means an AGN.

## Not found

- A DR1 paper stating a VIS PSF FWHM. A source for 0.14 arcsec anywhere.
- The numbers in the last part of arXiv:2405.13492, Table 2 of arXiv:2503.15305 and Section 4.3 of arXiv:2503.15303 (not reached).
- The luminosity table in arXiv:0905.1230.

## Index lines

## Round 55 (2026-12-19): VIS PSF FWHM and Cartwheel X-ray luminosity check

Ten entries, page or abstract level; arXiv:2405.13492, 2503.15302, 2503.15303, 2503.15305 only partly read, arXiv:astro-ph/0309253, astro-ph/0407446 and arXiv:1806.02746 abstracts opened; arXiv:0905.1230 and arXiv:2405.13500 snippet only, UNVERIFIED. The 0.14 arcsec "DR1 single-exposure" PSF label in INJECTION_PLAN.md (lines 21, 59) and scripts/inject_galsim.py (lines 9, 41, 252) has no source; the Q1 VIS paper gives 0.16 arcsec (arXiv:2503.15303 abstract), the VIS instrument abstract 0.18 arcsec resolution without calling it a FWHM, and no DR1 paper was found or opened. Mosaic: about 0.19 from an ERO snippet, 0.21 to 0.22 if the unconfirmed 30 to 35 percent figure in the MER Table 2 is right. Cartwheel: brightest source about 1e41 erg/s (Gao 2003, Wolter and Trinchieri 2004), so "1e39 to 1e40" in XRAY_RADIO.md line 120 and LITERATURE.md line 1010 should read "up to 1e41"; conclusion unchanged. Suggested wording in docs/LITERATURE_ROUND_55.md.

**Correction (20 Dec).** Round 50 opened the DR1 VIS paper (arXiv:2611.15890) and found a median FWHM_IMAGE of 0.140 arcsec across the focal plane (16th to 84th percentile 0.135 to 0.150). So 0.14 does have a source, which I missed here. What stays open is the label: that figure is a SExtractor Gaussian width and the summary does not say whether it comes from single frames or stacks, so "DR1 single-exposure 0.14" should read "DR1 VIS median FWHM_IMAGE 0.140 arcsec".
