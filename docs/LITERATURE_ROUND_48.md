# Literature round 48 (2026-12-19): Euclid Wide Survey area, depth and schedule per data release, and the follow-up resources a wide-area candidate would need

Question: how much Euclid Wide Survey area and VIS depth will I have at DR1, DR2 and DR3 for a later wide search, and how much of that footprint do DESI, Euclid's own NISP spectra, JWST and HST archives, eROSITA DR1, EMU, LoTSS and VLASS cover? Does any of it change my area assumption of A = 120 deg2 (the Q1 part of that, about 15 deg2 in my own count, could not be reproduced, see decision 3 in docs/DECISIONS_NEEDED.md) or my follow-up plan?

Method and limits. Web searches by topic, then the arXiv abstract page or an HTML version where the fetch worked. The fetch tool summarises pages, so "opened" means the summary of the page text, not that I read it myself. For the DR1 surveys paper (arXiv:2611.17040) I got the abstract and characters 0 to 200,000 of about 254,000 of the HTML, through the summariser; the last part I did not read. Two PDFs (the ESA DR1 memo, and one paper) came back as binary. Nothing here is a full read. Statements that start "my reading" or "my arithmetic" are mine. I grepped every id against docs/*.md. I did not edit any existing file.

## Result in one line

The Euclid side is clear and does not change my A = 120 deg2: that number is what I have scored, not what exists. DR1 has about 1,900 deg2 validated (2,099 deg2 valid and complete, 2,639 deg2 scheduled), the nominal survey ends on 31 December 2029, and ESA lists DR2 for March 2029 and DR3 for October 2031, all tentative. The follow-up side is thin: I found a forecast of DESI overlap (9,015 deg2 of the full footprint) but no DR1-specific overlap number for DESI, eROSITA, EMU, LoTSS, VLASS, JWST or HST. Those fractions need a footprint cross-match that I can run myself and that no paper I found has done.

## Papers and pages

1. arXiv:2611.17040, Euclid Collaboration 2026, "Euclid Data Release 1 (DR1): The Euclid surveys at DR1" (abstract page opened; HTML opened through the summariser, characters 0 to 200,000 of about 254,000).
   The Wide Survey covers about 2,100 deg2 at DR1 in two separate regions, of which 1,900 deg2 is validated in higher-level processing. From the HTML: scheduled footprint 2,639.1 deg2 before exclusions, valid and complete area 2,099.3 deg2 (560.7 deg2 north, 1,538.6 deg2 south), and DR1 excludes 302.3 deg2 (633 tiles) that lack ground-based data. Wide Survey observations began on 14 February 2024 and the nominal end of the mission is 31 December 2029; DR1 uses observing periods from 2024A to 2025A. The tessellation overlap was raised from 4% to 14%, which lowers efficiency and the final area; the requirement is at least 14,000 deg2 of extragalactic sky. No final area figure, no DR2 or DR3 area and no VIS depth were in the part I read. The summary said nothing about DESI, eROSITA, radio, JWST or HST. Changes my area assumption: no. It does confirm the 1,900 deg2 I already use for the full run. Already in docs (LITERATURE.md); the 560.7 / 1,538.6 split and the 302.3 deg2 exclusion are not in docs, as far as grep shows (my reading).

2. arXiv:2611.16510, Euclid Collaboration 2026, DR1 data release overview (abstract page opened).
   Wide Survey 1,975 deg2, Deep Fields 77 deg2; about a billion catalogued objects; images, spectra and catalogues released in November 2026 as DR1-Foundation, shear measurements and Level 3 products in June 2027 to complete DR1. A search snippet from the same paper said a spectrum has been extracted for every MER object with H_E < 23.5 and that many spectra show no measurable features (snippet, UNVERIFIED). Note the two area numbers, 1,975 here and 1,900 to 2,100 in item 1, which differ by definition (my reading). Changes my area: no. Follow-up plan: yes, a little. Euclid's own spectra exist for the bright part of any candidate list, but I should not expect a usable redshift for a faint ring system. Already in docs (DR1_DEEP_AREA.md, FAINT_END.md, LITERATURE.md).

3. https://www.cosmos.esa.int/web/euclid/dr1-timeline and https://www.cosmos.esa.int/web/euclid/timeline, ESA Euclid timeline pages (first opened; the second only seen in a search result).
   DR1-Foundation in November 2026 at about 1,900 deg2; complete DR1 in mid-2027. A search summary of the timeline page gave DR2 in March 2029 and DR3 in October 2031, tentative. The DR1 page I opened does not mention DR2 or DR3, so the DR2 and DR3 dates are UNVERIFIED from my side. The same search summary quoted an older plan of 2,500 deg2 at DR1, 7,500 deg2 at DR2 and 15,000 deg2 at DR3 (UNVERIFIED, from the DR1 memo, which I could not read). Changes my area: no for now. If the old plan still holds in rough shape, DR2 would give about 7,500 deg2, which is four times the full DR1 run (my arithmetic).

4. arXiv:2108.01201, Scaramella and others 2022, "Euclid preparation: I. The Euclid Wide Survey" (abstract page opened).
   About 14,500 deg2 within about 15,000 deg2 of extragalactic sky over six years; 5 sigma point-source depth 26.2 in VIS and 24.5 in the NIR bands; diffuse surface brightness limits 29.8 (VIS) and 28.4 (NIR) mag per arcsec2; H-alpha line flux limit 2e-16 erg/cm2/s at 1600 nm. Four dithered frames per pointing. The abstract only says synergies with ground-based coverage are considered, and names no external survey. Changes my area: no. Changes my depth assumption: no, 26.2 is the number I should quote for VIS. This is the design value; whether the DR1 median reaches it I did not find (UNVERIFIED). Already in docs (LITERATURE.md).

5. arXiv:2511.22732, EMU and Euclid cross-correlation, first measurement with Euclid Q1 (abstract page opened).
   Detection above 8 sigma of the clustering cross-spectrum between EMU radio sources and Euclid Q1 galaxies; the abstract says the EMU data overlap with the Euclid Deep Field South. No overlap area and no source counts on the abstract page. Changes my follow-up plan: no. It shows the EMU overlap so far is a single Q1 field, about 28 deg2 by my own RADIO_FOOTPRINTS.md. Already in docs (EMU_TILES_CHECK.md, RADIO_FOOTPRINTS.md, STATUS.md, RADIO_OPEN_ITEMS.md).

6. arXiv:2208.10503, Euclid Collaboration 2022, calibrating photometric redshifts with spectroscopic cross-correlations (seen only in search snippets).
   A snippet said Euclid is projected to overlap DESI over 9,015 deg2 and both BOSS and DESI over 6,005 deg2. This is a forecast for the full footprint, not a DR1 measurement. My arithmetic: 9,015 over 14,500 is about 62% of the final Wide Survey. I did not open the page, so the numbers are UNVERIFIED. For my plan: if DR1 behaved the same, about 1,200 deg2 of the 1,900 deg2 would have a DESI neighbour, but DR1 is mostly southern (1,538.6 of 2,099 deg2), where DESI reaches only as far as its own footprint, so the real share could differ either way (my reading, UNVERIFIED). Not in docs.

7. arXiv:2611.17960, Euclid DR1 redshift measurement and spectroscopic analysis (abstract page opened; ids not in docs).
   Compares Euclid spectroscopic redshifts with DESI DR1 in EDF-N only; 98.5% agreement for high-quality samples (98.9% with the reliability estimators), about 4,000 sources visually inspected. A search snippet added that DESI is the reference catalogue up to z = 1.6 and that the fraction of correct redshifts is low at z < 0.1 (42%) (snippet, UNVERIFIED). Number of spectra and a completeness against magnitude were not on the page. Follow-up plan: yes. The only DESI overlap used so far in DR1 is the Deep Field North, so DESI redshifts for a Wide Survey candidate would come from my own cross-match, not from a published one. Not in docs.

8. arXiv:2401.17274 and arXiv:2402.08452, Merloni and others 2024, eROSITA-DE DR1 catalogue and the eRASS1 release (search results only; both already in docs).
   eROSITA-DE DR1 is the western Galactic hemisphere (Galactic longitude from about 180 to 360 degrees), released on 31 January 2024; flux limit at 50% completeness F(0.5 to 2 keV) above 5e-14 erg/s/cm2 (search summary, UNVERIFIED); about 900,000 sources (press release). The cluster catalogue footprint is 13,116 deg2. A search found no published overlap in deg2 between eROSITA-DE DR1 and the Euclid DR1 Wide area. Changes my follow-up plan: only in that I must do the cross-match myself. Already in docs (LITERATURE.md).

## Seen only in snippets, UNVERIFIED

- VLASS covers the sky north of Dec -40 degrees (about 33,885 deg2, 3 GHz, about 120 uJy rms per epoch, 2.5 arcsec) according to the NRAO survey page via a search summary. My reading: the Euclid northern patch, and the part of the southern patch above Dec -40, are inside it, but I did not compute the fraction. Already in docs in the Q1 context (RADIO_FOOTPRINTS.md); no new id here.
- The eROSITA multiwavelength-overlap plots at mpe.mpg.de (Dwelly) are visual and give no Euclid overlap numbers in what I saw.
- Euclid Q1 EDF-N overlaps DESI EDR over about 12.5 deg2 with about 24,900 DESI counterparts, according to a snippet of a 2026 paper (DESI-to-Euclid generative bridge, arXiv:2607.06891; UNVERIFIED; new id, snippet only).
- JWST and HST archival overlap: the Euclid auxiliary fields are COSMOS (2.0 deg2), AEGIS (1.0), GOODS-North (0.5) and VVDS-Deep (0.5), and the Deep Fields were chosen to overlap Herschel, AKARI and Chandra data (snippet, UNVERIFIED). I found no statement of how much of the Wide Survey has JWST or HST data, and my reading is that it is small, since JWST and HST fields are mostly well below 1 deg2 each. COSMOS-Web is 0.54 deg2 in NIRCam (Round 47), about 0.03% of the 1,900 deg2.

## Not found

- A published area of DR2 and DR3, and the final Wide Survey area after the 14% tile overlap. The DR1 surveys paper only says close to the requirement of at least 14,000 deg2.
- A VIS 5 sigma depth actually measured for the DR1 Wide Survey. Only the design value of 26.2 (item 4).
- Any overlap fraction of the Euclid DR1 Wide footprint with eROSITA-DE DR1, EMU, LoTSS (DR2 or DR3), VLASS, DESI DR1 or DR2. I found forecasts for DESI only.
- Any count of JWST or HST pointings inside the Euclid Wide footprint.

## Grep results, which ids are new

Checked against docs/*.md:

- Already in docs: arXiv:2611.17040, arXiv:2611.16510, arXiv:2108.01201, arXiv:2511.22732, arXiv:2401.17274, arXiv:2402.08452.
- New this round, page opened: arXiv:2611.17960.
- New this round, snippet only: arXiv:2208.10503, arXiv:2607.06891, the ESA timeline page https://www.cosmos.esa.int/web/euclid/timeline (the DR1 timeline page was opened).
- Not read: the ESA DR1 memo PDF (https://www.cosmos.esa.int/documents/10647/12245842/DR1-memo_250624.pdf/), came back as binary.

## What this means for my area assumption and follow-up plan

- Area. A = 120 deg2 stays, because it is my scored effective area. The available area is about 1,900 deg2 at DR1 (the scale-up already in FAINT_END.md and DR1_DEEP_AREA.md) and, if the old plan holds, about 7,500 deg2 at DR2 in March 2029 (UNVERIFIED). Nothing I found makes the 1,900 deg2 wrong. The "1,975" in the overview and "2,099" valid area are definitions, and I should keep quoting 1,900 for the validated area.
- Depth. 26.2 for VIS at 5 sigma for point sources is the design number. I should not claim it for DR1 without a measured value.
- Follow-up. For a wide candidate list, DESI redshifts are a likely but unmeasured part of the area, eROSITA-DE DR1 covers about half the sky and so likely a large part of the northern and part of the southern patch (my reading), EMU and LoTSS cover only the parts in their declination ranges, and JWST and HST are negligible. The one action that follows is to compute the fractions myself, by intersecting the DR1 tile list with the DESI, eROSITA-DE, EMU, LoTSS and VLASS footprints, before I promise any follow-up step in a paper.

## Index lines

Round 48 (2026-12-19): Euclid Wide Survey area, depth and schedule per release, and follow-up coverage (DESI, NISP spectra, JWST/HST, eROSITA DR1, EMU, LoTSS, VLASS). Eight entries at abstract, summariser or snippet level, no full texts; new ids: arXiv:2611.17960 (opened), arXiv:2208.10503, arXiv:2607.06891 (snippets only); already in docs: arXiv:2611.17040, arXiv:2611.16510, arXiv:2108.01201, arXiv:2511.22732, arXiv:2401.17274, arXiv:2402.08452. DR1 Wide Survey about 2,100 deg2 (2,099.3 valid and complete: 560.7 north, 1,538.6 south; about 1,900 validated; 302.3 deg2 excluded for missing ground data), nominal end 31 December 2029, ESA DR2 March 2029 and DR3 October 2031 (tentative, UNVERIFIED), design VIS depth 26.2 at 5 sigma, DESI overlap forecast 9,015 deg2 over the full footprint. No DR1 overlap numbers found for DESI, eROSITA, EMU, LoTSS, VLASS or JWST/HST. A = 120 deg2 unchanged; the overlap fractions have to be computed by footprint intersection.
