# Literature round 44 (2026-12-19): JWST and HST studies of compact double nuclei and kpc-scale dual AGN at z of 1 to 2, and what a 0.1 arcsec/pixel VIS image would resolve

Question: how many compact double nuclei and dual AGN at 2 to 10 kpc projected separation have JWST and HST studies found at z of 1 to 2, what is their separation distribution, what share of such pairs would a VIS image (0.1 arcsec per pixel, PSF FWHM 0.16 arcsec) resolve, and has anyone compared Euclid VIS source counts with JWST counts at the same position to measure deblending loss? Does any of this change my completeness bracket of 0.3 to 0.8?

Method and limits. Web searches by topic, then the arXiv abstract page for most of the papers below. For each paper I say whether I opened the abstract page or only saw a search snippet. For one paper (item 1) I also read most of the HTML full text (first 100,000 of about 109,500 characters). Everything else is abstract level. I grepped every id against docs/*.md. Anything I could not confirm is marked UNVERIFIED. Statements that start with "my reading" or "my arithmetic" are mine and not in a paper.

## Result in one line

The only JWST study I found that measures a separation distribution of kpc-scale pairs near z of 1 to 2 is the COSMOS-Web dual and offset AGN paper (arXiv:2405.14980). It finds a flat distribution from 2 to 15 kpc and no pairs below about 2 kpc. At z of 1 to 2 one arcsec is 8.0 to 8.6 kpc (my arithmetic, Planck-like cosmology), so 2 kpc is about 0.23 to 0.25 arcsec, 3 kpc is about 0.35, 5 kpc is about 0.6 and 10 kpc is about 1.2 arcsec. A 0.16 arcsec PSF resolves equal-flux pairs from about 0.25 arcsec up, so geometry alone says VIS can split nearly all 2 to 10 kpc pairs. The real limit is MER deblending, which has no published separation floor (see docs/MER_DEBLENDING_LIMITS.md). If the floor is 0.3, 0.5 or 0.8 arcsec and the distribution is flat in 2 to 10 kpc, I lose about 6%, 27% or 59% of the pairs (my arithmetic, UNVERIFIED because both the flat shape and the floor are assumptions). I found no paper that compares Euclid VIS counts with JWST counts at the same position, and no JADES, CEERS or PRIMER paper that gives a pair fraction at 1 to 10 kpc. My completeness bracket of 0.3 to 0.8 does not change. For an Infinity-like system at about 1.2 arcsec the separation part of the completeness is not the weak link; the ring and nucleus detection is.

## Papers

1. arXiv:2405.14980, Li, Zhuang, Shen, Volonteri, Chen and Di Matteo 2024, "AGN and Host Galaxies in COSMOS-Web II: First Look at the Kpc-scale Dual and Offset AGN Population" (abstract page opened and HTML full text mostly read; already in LITERATURE.md).
   571 X-ray selected moderate-luminosity AGN, z of about 0.5 to 5, HST ACS F814W plus NIRCam. 59 dual and 30 offset candidates in late-stage mergers (89 projected pairs under 15 kpc); after chance-superposition correction about 28 duals and 10 offsets are real. The separation distribution is flat from 2 to 15 kpc and no pair lies below about 2 kpc, although the F277W PSF (FWHM about 0.11 arcsec) should allow pairs down to about 1 kpc. The pair fraction goes from about 4.5% at z of 0.5 to 22.9 (+27.5, -17.7)% at z of 4.5; the z of 1 to 2 values are only in Fig. 8 and I did not read them. The text says most sub-arcsec companions are not deblended from the central AGN in the ground-based COSMOS2020 catalogue. The paper gives no counts per separation bin. Changes my bracket: no. It supports a flat 2 to 10 kpc distribution, which is the input I need for the resolved share above. It is selected on X-ray AGN, so it is not a pure double-nucleus sample.

2. arXiv:2512.16844, Chen, Zhou, Dadiani, Di Matteo, Wang, Palmese, Shen, Li and others 2025, ASTRID dual AGN catalogues matched to COSMOS-Web, DESI, AXIS and Roman (abstract page opened; already in LITERATURE_ROUND_36.md).
   Predicts a sizeable population of pairs closer than 5 kpc that current surveys miss, and the authors say the lack of sub-kpc pairs in COSMOS-Web is mostly selection. About 30 to 70% of duals coalesce within about 1 Gyr. Changes my bracket: no. It argues the true distribution rises towards small separations, so the flat 2 to 15 kpc shape in item 1 may understate the numbers at 2 to 4 kpc, which is exactly where VIS deblending starts to fail. That makes my loss estimate above a lower bound for the small-separation end (my reading).

3. arXiv:2510.09059, Wang, Ding, Silverman, Prochaska, Treu and others 2025, "HST Confirms Sub-5 kpc Dual Quasar Pairs at Cosmic Noon" (abstract page opened; NEW).
   59,025 SDSS quasars screened in the HSC footprint; two confirmed duals with HST imaging and slitless spectroscopy: z = 1.647 at 0.55 arcsec (4.7 kpc) and z = 3.174 at 0.42 arcsec (3.2 kpc). Host effective radii 4.7 and 1.4 kpc; line-of-sight offsets about 0.7 and 1.0e3 km/s. Changes my bracket: no. It is a clean example at the separations of interest: 0.55 arcsec is well above the VIS PSF and above my guessed MER floor of 0.3 to 0.5 arcsec. The pair is two bright point sources, which is the easy case.

4. arXiv:2208.04970, Chen, Di Matteo, Ni, Tremmel, DeGraf, Shen, Holgado, Bird, Croft and Feng 2022, dual and offset AGN in ASTRID at z of 2 (abstract page opened; NEW).
   About 2,000 pairs at z of 2 to 3 with separations 0.5 to 30 kpc; duals are about 3.0% and offsets about 2.2% of AGN at z = 2. Offsets stall near 5 kpc for a few hundred Myr because of gas stripping. About 80% of the bright close pairs merge within about 500 Myr. The abstract gives no separation histogram. Changes my bracket: no. It says the 3 to 6 kpc range is where pairs spend time, which sits at 0.35 to 0.7 arcsec, right where VIS can split them but MER may not.

5. arXiv:2310.03067, Perna, Arribas, Lamperti and others 2023 (A&A 2025), GA-NIFS dual AGN at z of 2 to 6 (abstract page opened; already in LITERATURE.md).
   16 AGN with NIRSpec IFS; one triple and four dual systems (two candidates); separations 3 to 28 kpc; 3 to 5 of 16 systems, about 20 to 30%, above the roughly 10% in simulations. Changes my bracket: no. It is spectroscopic and at higher z, but it shows duals at 3 to 28 kpc are not rare in a spectroscopic selection. It does not tell me the imaging-only fraction.

6. arXiv:2412.14246, Tanaka, Silverman and others 2024 (v3 2026), "Hidden in Pixels I: Discovery of dual little red dots" (abstract page opened; NEW).
   Four dual LRD candidates in COSMOS-Web at 0.2 to 1.2 arcsec; two have spectroscopic z of 5.822 and 5.464 with 1.64 and 7.36 kpc separation. The angular autocorrelation of LRDs on sub-arcsec scales is 20 to 30 times the extrapolated power law. Changes my bracket: no. It is at z of about 5.5, not 1 to 2, and compact red sources in pairs at 0.2 arcsec are exactly what Euclid VIS cannot split. It shows JWST finds sub-0.3 arcsec pairs that VIS would see as one source.

7. arXiv:2611.16825, Euclid Collaboration (Gasparetto and others) 2026, DR1 multi-band photometry validation on COSMOS (abstract page opened; already in docs, including MER_DEBLENDING_LIMITS.md).
   DR1 catalogues cover 1,900 deg2; median photometric offsets against COSMOS2025 (JWST-based) predictions are mostly within 10%, best for bright and isolated sources. The abstract does not mention deblending and does not give counts. A search snippet says undeblended sources can have inflated fluxes because the segmentation includes neighbours, and that the share with DEBLENDED_FLAG = 1 in the deep catalogue is about 40% for a spec-z subsample (snippet only, UNVERIFIED here; docs/MER_DEBLENDING_LIMITS.md records what I read in the full text earlier). Changes my bracket: no. This is the closest thing to a Euclid versus JWST comparison at the same positions, but it compares fluxes, not counts of resolved pairs.

8. arXiv:2503.15305 (Romelli and the Euclid Collaboration 2025, Q1 MER paper) and arXiv:2611.17832 (Kümmel and the Euclid Collaboration 2026, DR1 MERge paper) (abstract pages opened this round; both already in docs, full text read earlier per MER_DEBLENDING_LIMITS.md).
   Neither abstract mentions deblending, blending rates or completeness. A search snippet says the Q1 deblender was tuned on the True Universe simulation by minimising over- and under-deblended counts, and that the DR1 deep data are under-deblended (snippet and earlier reading, no separation numbers). Changes my bracket: no. Together they confirm the gap: no published separation floor for MER.

## Seen only in snippets, not opened, all UNVERIFIED

- arXiv:2508.19494, the Euclid CNN dual and lensed AGN search (abstract page opened in round 41, so already in docs). New this round only as a snippet: completeness of about 60% on average at 0.2 to 0.3 arcsec for flux contrasts up to a factor of ten, and "significantly better than classical detection methods". I did not open the page for this number. If true, it is a Euclid-only figure for a detector aimed at companions to known quasars, not for MER.
- arXiv:2503.15323, Euclid Q1 little red dots paper (NEW). Snippet only. It says JWST has 4 to 6 times the resolution of Euclid, so sources compact in Euclid may be extended in JWST, and that its selection removes blended sources. I did not check the full text.
- arXiv:2308.00851, "On the detectability of strong lensing in near-infrared surveys" (NEW). Snippet only. Sources found by COSMOS-Web but missing from COSMOS-HST are typically 1.3 mag fainter in F814W and at higher z. This is a JWST versus HST depth comparison, not Euclid.
- arXiv:2308.01230, JADES infant black holes at 4 < z < 11 (NEW). Snippet only. Putative dual AGN candidates closer than about 1 kpc. Below my range and at higher z.
- arXiv:2407.09472, Duan and others, JWST pair fractions at z of 4.5 to 11.5 (already in docs). Snippet only for this round; pairs at 20 to 50 kpc, not my range.
- arXiv:0906.3517, Comerford and others, a 1.75 h^-1 kpc dual AGN at z = 0.36 in COSMOS with HST (NEW). Snippet only. Low z.

## Grep results, which ids are new

Checked against docs/*.md:

- Already in docs: arXiv:2405.14980, arXiv:2512.16844, arXiv:2607.27390 (DESI dual AGN census, abstract page opened this round: more than 7,000 duals at 0 < z < 3.6, no separation or resolution numbers; in LITERATURE_ROUND_36.md), arXiv:2611.16825, arXiv:2503.15305, arXiv:2611.17832, arXiv:2310.03067, arXiv:2508.19494, arXiv:2407.09472.
- New this round, abstract page opened: arXiv:2510.09059, arXiv:2208.04970, arXiv:2412.14246.
- New this round, snippet only: arXiv:2503.15323, arXiv:2308.00851, arXiv:2308.01230, arXiv:0906.3517.

## What this means for the completeness bracket

- Separation part. Using the flat 2 to 15 kpc shape of item 1 (an assumption for 2 to 10 kpc), the share of pairs resolved by VIS and kept by MER is about 94%, 73% or 41% for a MER floor of 0.3, 0.5 or 0.8 arcsec (my arithmetic, UNVERIFIED). The ASTRID papers (items 2 and 4) suggest more pairs at small separation than a flat shape, so these shares are probably too high for the floors of 0.5 and 0.8.
- For my target, two ringed nuclei about 1.2 arcsec apart (about 10 kpc), the separation is well above any floor I guessed. So the 0.3 to 0.8 range is about ring and compact-core detection plus the simulation-to-sky gap of round 41, not about splitting the pair. No change to the bracket, and no change to the limit 3 / (A x C).
- A search aimed at tighter pairs at 2 to 5 kpc (0.25 to 0.6 arcsec) would have a bracket nearer 0.1 to 0.6, but that is outside my target and I did not compute it further.

## Not found

- A JADES, CEERS or PRIMER paper with a dual AGN or double nucleus pair fraction at 1 to 10 kpc and z of 1 to 2. The CEERS hit I saw (arXiv:2409.19205) is a z = 5 dual-line emitter search, not a pair search, and I did not open it. This may be a search gap and not a gap in the literature; UNVERIFIED.
- A paper that matches Euclid VIS and JWST catalogues over the same area and reports counts of resolved pairs or a blend-loss fraction versus separation. The Euclid DR1 COSMOS paper (item 7) is the nearest and covers fluxes.
- A published MER deblending completeness versus separation and flux ratio (already noted in docs/MER_DEBLENDING_LIMITS.md); this round did not change that.
- The z of 1 to 2 pair-fraction values from Fig. 8 of arXiv:2405.14980. A figure read is the cheapest next step.

## Index lines

## Round 44 (2026-12-19): JWST and HST dual AGN and double nuclei at z of 1 to 2, and VIS resolvability at 2 to 10 kpc

Eight entries at abstract-page level (arXiv:2405.14980 also mostly full text; arXiv:2512.16844, arXiv:2510.09059, arXiv:2208.04970, arXiv:2310.03067, arXiv:2412.14246, arXiv:2611.16825, and the two MER papers arXiv:2503.15305 and arXiv:2611.17832); three new ids opened (arXiv:2510.09059, arXiv:2208.04970, arXiv:2412.14246); four more new ids from snippets only, UNVERIFIED (arXiv:2503.15323, arXiv:2308.00851, arXiv:2308.01230, arXiv:0906.3517). COSMOS-Web finds a flat separation distribution from 2 to 15 kpc and no pairs below about 2 kpc (1 arcsec is 8.0 to 8.6 kpc at z of 1 to 2, so 2 to 10 kpc is 0.23 to 1.2 arcsec). My arithmetic: with a flat shape and a MER floor of 0.3, 0.5 or 0.8 arcsec, VIS keeps about 94%, 73% or 41% of 2 to 10 kpc pairs (UNVERIFIED, both inputs assumed). No JADES, CEERS or PRIMER pair fraction and no Euclid versus JWST pair-count comparison found. Completeness bracket 0.3 to 0.8 unchanged; for a 1.2 arcsec Infinity-like pair separation is not the limiting term. Details in docs/LITERATURE_ROUND_44.md.
