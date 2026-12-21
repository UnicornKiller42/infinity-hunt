# Literature round 70 (2026-12-20): the COSMOS truth set for MER close-pair completeness

Question: can the COSMOS2025 catalogue (COSMOS-Web, JWST NIRCam with HST ACS F814W) serve as the truth list of pairs at 0.3 to 2 arcsec, so that I can count which of them MER lists as two sources? Where is it hosted, how big is it, which columns would I use, how sharp is the image, how many sources it splits into close pairs, and how much of it overlaps the Euclid DR1 deep field in COSMOS. This is the reading that DECISIONS_NEEDED.md item 4 and GAIA_PAIR_TEST_PLAN.md ask for before I run anything.

Method and limits. I read docs/GAIA_PAIR_TEST_PLAN.md, docs/DECISIONS_NEEDED.md, docs/DR1_DEEP_AREA.md and docs/LITERATURE_ROUND_53.md first. Then I opened the COSMOS2025 paper (HTML version, in two parts), the COSMOS-Web DR1 landing page, its catalogue README page, its download page and the Caltech COSMOS release page. The fetch tool summarises pages, so "page opened" means I saw the page text through the summary. I read no PDF in full (the PDF was too large for the tool). I downloaded no data file, ran no code and edited no existing file. Anything I could not confirm at the source is marked UNVERIFIED. This is a reading note, so the five steps at the end are a plan and nothing in them has been run.

## Result in one line

The catalogue is real and usable as a position list: it is hosted only at cosmos2025.iap.fr, behind a short sign-in form, with a documented FITS master file that has a blend flag, a group id and SE++ model positions. But I found no number anywhere for the share of sources split into pairs below 1 arcsec, no deblending completeness test against separation, no file size, and no licence text. So it is a truth set only to the extent that its own deblending beats MER's, and I would have to measure that share myself.

## References

1. Shuntov and 57 others 2025, "COSMOS2025: The COSMOS-Web galaxy catalog of photometry, morphology, redshifts, and physical parameters from JWST, HST, and ground-based imaging", arXiv:2506.03243, A&A 704, A339, doi 10.1051/0004-6361/202555799 (abstract page and the full HTML opened).
   More than 700,000 galaxies (the text gives 784,016 sources), 37 bands from 0.3 to 8 micron. NIRCam F115W, F150W, F277W, F444W cover about 0.54 deg2, contiguous; MIRI F770W covers about 0.2 deg2. The detection image is the square root of a chi2 coaddition of the four NIRCam bands. Source extraction is SourceXtractor++ (SE++), which groups neighbouring sources and fits them together, brightest first, subtracting each fitted model and repeating, with three "meta iterations". Detection runs in a hot and a cold mode: 566,521 sources (72.3%) are cold and 217,495 (27.7%) hot, and hot sources dominate the faint end. Final NIRCam mosaics have 0.03 arcsec pixels. The text gives no PSF FWHM per filter (only "about 0.2 arcsec in NIRCam" as the sharpest end of a range), and PSF-homogenised images use F444W as the target. HST ACS F814W is one of the bands in aperture and SE++ forced photometry, with 5 sigma depth 27.5 mag as printed, and its mosaics were recalibrated and aligned to Gaia DR3. The paper gives no fraction of blended or split sources, no completeness against separation, and no test of shredding. Its completeness discussion is at a fixed aperture and in stellar mass. The data are released at https://cosmos2025.iap.fr/; IRSA is not mentioned, and the only Zenodo link in the text is a spectroscopy dataset, not the catalogue. The conclusions say Euclid has observed COSMOS but the catalogue does not use it.
   What it gives me: the truth-list builder, and the warning that its deblending is the very thing I would be relying on.

2. COSMOS-Web DR1 landing page, cosmos2025.iap.fr (page opened).
   "Public Data Release 1": reduced NIRCam and MIRI mosaics, photometric catalogues, photometric redshifts and physical properties for about 780k galaxies, a map viewer, and a log from June 2025 to May 2026. Catalogue version is v1.1, updated 2026-05-04, with corrected MIRI photometry in three tiles. Later additions: Galight morphology, density maps, group catalogues, star masks, PSFs. Hosted on the CANDIDE cluster at IAP. The page lists no file sizes, no licence and no area.
   What it gives me: the host, and the version number to record.

3. COSMOS2025 catalogue README, cosmos2025.iap.fr/catalog.html (page opened, first 100,000 of about 108,000 characters read).
   One FITS file, COSMOSWeb_mastercatalog_v1.1.fits, with seven extensions: photometry hot/cold and SE++ (287 columns), LePhare (43), SE++ aperture (148), CIGALE (56), ML morphology (150), bulge plus disk (461), Galight morphology (204). Columns I would use: `ra`, `dec` (detection position), `ra_model`, `dec_model` (model position), `id`, `segment-id`, `tile` (tile plus segment-id is unique), `flux_auto_<band>`, `flux_model_<band>`, `a_image`, `b_image`, `theta_image`, `fwhm`, `kron_rad`, `radius_sersic`, `sersic`, `e1`, `e2`, `mode` (hot or cold), `group_id` (sources fitted together), `flag_blend` (set when the Kron aperture correction exceeds 3, "blended in F444W"), `flag_star`, `warn_flag`. The page has no file size. The last 8,000 characters (quality flag section, part of extension 6) I did not read.
   What it gives me: a position (two kinds), a flux, a size and a blend marker for each source. `group_id` lets me see which close pairs SE++ itself treated as one fit group.

4. COSMOS2025 catalogue download page, cosmos2025.iap.fr/catalog_download.php (page opened).
   A form asking for first name, last name, email, an optional message and a small captcha, after which one is redirected to the catalogues. It lists no file names, sizes, formats or licence. I did not fill it in, since that means giving personal details and solving a captcha, and I leave that to myself on a later day.
   What it asks of me: file size stays UNVERIFIED until I do the form.

5. Caltech COSMOS, "Public Data Release", cosmos.astro.caltech.edu/page/cosmosweb-dr (page opened).
   Says the full DR1 is at cosmos2025.iap.fr and that earlier releases DR0.2 and DR0.5 sit on exchg.calet.org. No IRSA, MAST or Zenodo, no file sizes, no licence, no total area. The ACS pixel scale was not on the page.
   What it gives me: confirmation that IAP is the one host. The earlier releases are superseded and I would not use them.

6. Yang and others 2026, "COSMOS-Web: A Multi-wavelength Morphological Catalog of ~780,000 Galaxies", arXiv:2606.14869 (abstract page opened).
   Sersic, bulge plus disk, Gini-M20 and asymmetry-concentration measurements in four NIRCam bands for the COSMOS2025 sources. The abstract says nothing about resolution or deblending.
   What it gives me: a second set of per-band size measurements that I could use to separate two compact sources from one extended galaxy. Not needed for the first pass.

7. Gasparetto and others 2026, arXiv:2611.16825 (already in docs/INJECTION_PLAN.md and DECISIONS_NEEDED.md; not reopened this round).
   Compares MER with COSMOS2025 positions. I take that from my earlier notes and did not check it again, so how they handled pairs is UNVERIFIED here.

8. Euclid DR1 area in COSMOS: docs/DR1_DEEP_AREA.md has only the COSMOS IE exposure time (51853.2, unit not printed, read as seconds) and the "MER Deep + Wide" mode for COSMOS, from the MER paper arXiv:2611.17832. It has no COSMOS area. DECISIONS_NEEDED.md item 4 says "about 2 deg2 in DR1" for COSMOS, which I did not trace to a table (UNVERIFIED). The 77 deg2 and 65.2 deg2 figures in DR1_DEEP_AREA.md are for EDF-N, EDF-F and EDF-S only, and COSMOS is not one of those three.

## Resolution, in my own words

- NIRCam: 0.03 arcsec per pixel in the released mosaics. The 0.04 arcsec per pixel I had in mind for F115W is the native detector scale for the short-wavelength channel in my memory, not something the paper says. I use 0.03 from the paper. The F115W PSF FWHM is not printed in the text I read, so I do not quote one (UNVERIFIED; I recall about 0.05 arcsec and cannot source it).
- The photometry is PSF-homogenised to F444W for the fixed-aperture part, and F444W is the blurriest NIRCam band, so the blend flag (which is defined on F444W) is stricter than the F115W image would need.
- HST ACS F814W: used in photometry, 27.5 mag at 5 sigma. Pixel scale and PSF width were not on any page I opened (UNVERIFIED). ACS is not the detection band, so it would only check a pair, not define one.
- MER VIS: 0.1 arcsec per pixel and a PSF of about 0.16 arcsec are not in this round's reading. I did not reopen them.

## Fraction of sources split into pairs below 1 arcsec

I did not find it. Neither the COSMOS2025 paper nor the README gives a count of sources with a neighbour inside 1 arcsec, a fraction of shredded galaxies, or a completeness against pair separation. What exists is `flag_blend`, `group_id` and the hot/cold split (27.7% hot). None of these is a pair count. I can only get the number by running a pair search on the catalogue, and that is step 2 below. A rough expectation from source density (784,016 sources in 0.54 deg2 is about 400 per arcmin2, my arithmetic: 784,016 / (0.54 x 3600)) would give a few percent of sources with a random neighbour inside 1 arcsec, but this is a Poisson estimate by me and ignores clustering and the fact that SE++ merges real pairs. I would not quote it.

## Overlap with the Euclid DR1 deep field in COSMOS

- COSMOS-Web NIRCam covers about 0.54 deg2 (paper abstract). That is the upper bound for the overlap, since MER in COSMOS covers about 2 deg2 by the unsourced figure in DECISIONS_NEEDED.md, and the NIRCam strip sits inside the COSMOS field, so I expect it to lie inside the MER footprint. That expectation is mine and not checked: I have not compared the two footprints.
- So the truth set would cover up to about 0.54 deg2, roughly a quarter of the MER area in COSMOS, and a small fraction of the 120 deg2 (the Q1 part of that, about 15 deg2 in my own count, could not be reproduced, see decision 3 in docs/DECISIONS_NEEDED.md) behind the current limit formula. A recovery fraction from it carries counting noise from perhaps a few hundred pairs at 0.3 to 2 arcsec (my guess, not a count).
- The Euclid DR1 COSMOS tiles are Deep mode (MER paper), so the result holds for deep deblending only, as DECISIONS_NEEDED.md already says.

## Plan in 5 plain steps (nothing run)

1. Get the master catalogue from cosmos2025.iap.fr (form, then one FITS file, size unknown until I see it) and keep only the first extension with `ra`, `dec`, `flux_auto_f444w` or `flux_model_f115w`, `group_id`, `flag_blend`, `warn_flag`, `flag_star`. Drop rows with `flag_star` or `warn_flag` of 4 or more.
2. Build the truth list: match the catalogue to itself with a 2 arcsec radius and keep every pair with separation from 0.3 to 2 arcsec, recording separation, the two fluxes and the flux ratio. Count how many pairs sit in one `group_id` and how many carry `flag_blend`, because that is my first look at the pair share SE++ itself keeps apart.
3. Cut the truth list to pairs where both members are bright enough for MER to detect (a limit in I_E chosen from the MER catalogue, not from COSMOS) and where the fainter one is at least 10 percent of the brighter, so a miss is a deblending miss and not a depth miss. Check the 0.3 to 0.5 arcsec bin separately, because SE++ itself may be unreliable there.
4. Query the MER DR1 deep catalogue for COSMOS in boxes over the NIRCam footprint, and for each truth pair ask how many MER entries lie within 0.5 arcsec of each member. A pair counts as recovered when the two members have two different MER entries, one near each; merged when one MER entry sits within about half the separation of both; lost when a member has none.
5. Report the recovered share per separation bin (0.3 to 0.5, 0.5 to 0.8, 0.8 to 1.2, 1.2 to 2.0) with a binomial error, against the Gaia bins from the Gaia plan, and say next to each number that COSMOS2025 may itself merge or split pairs. Use the Infinity galaxy as one spot check. Keep the catalogue rows out of the public repo until I have found the licence.

## Not found

- File size of the master catalogue, and any licence or terms of use for it (the download page shows a form only).
- Hosting at IRSA, CDS or Zenodo. I found no sign of any of them in the pages I opened or in one web search, so I treat IAP as the only host. UNVERIFIED that CDS has a copy.
- The share of sources split into close pairs below 1 arcsec, and any deblending completeness against separation.
- F115W and F814W PSF widths and the ACS pixel scale.
- A COSMOS area for Euclid DR1 from a primary table.
- An exact footprint comparison between NIRCam and MER in COSMOS.

## Grep results, which ids are new

Checked against docs/*.md:

- Already in docs: arXiv:2506.03243 (LITERATURE.md, LITERATURE_ROUND_37.md, LITERATURE_ROUND_47.md, MER_DEBLENDING_LIMITS.md), arXiv:2606.14869 (LITERATURE.md only), arXiv:2611.16825, arXiv:2611.17832, arXiv:2611.16510.
- New this round: none by id. What is new is the content of the catalogue README (extensions, flag_blend, group_id), the IAP hosting and form, and the 27.7% hot-mode share.

## Index lines

- docs/LITERATURE_ROUND_70.md: COSMOS2025 as the truth set for MER close-pair completeness; hosted at cosmos2025.iap.fr only (form, no size, no licence); flag_blend and group_id columns; no close-pair fraction published; NIRCam 0.54 deg2 is the upper bound of the Euclid overlap; 5-step plan, nothing run.
- arXiv:2506.03243 (Shuntov 2025, COSMOS2025): 784,016 sources, 0.03 arcsec pixels, SE++ deblending, 27.7% hot-mode, ACS F814W at 27.5 mag; no pair statistics.
- arXiv:2606.14869 (Yang 2026): COSMOS-Web morphology catalogue, 780k galaxies; no deblending statement in the abstract.
