# X-ray and radio catalogues for the Euclid Deep Fields

IRSA only has X-ray and radio tables for COSMOS, so for the three Q1 fields the lookup goes through VizieR (the CfA mirror `vizier.cfa.harvard.edu`, the Strasbourg server did not answer from here). `src/infinity_hunt/vizier.py` does the cone searches. Collected and tested by cone search on 2026-12-16; footprints are approximate, so check each candidate against them.

| Field | Centre | X-ray (best first) | Radio (best first) |
| --- | --- | --- | --- |
| EDF-Fornax | 53.1, -28.1 (CDFS about 0.3 deg north) | Luo+2017 CDFS 7 Ms `J/ApJS/228/2/sources` (0.135 deg2, 0.1 to 1.8" positions), Chandra Source Catalog 2.1 `IX/70/csc21mas`, 4XMM `IX/69/xmm4d13s`, eRASS1 `J/A+A/682/A34/erass1-m` (coarse, 1 to 15") | Miller+2013 VLA `J/ApJS/205/13/table3` (0.28 deg2, sexagesimal positions), ATLAS DR3 `J/MNRAS/453/4020/atlasdr3`, VLASS `J/ApJS/255/30/comp`, RACS `J/other/PASA/41.3/sourcesm` |
| EDF-South | 61.2, -48.4 | CSC 2.1, 5XMM-DR15 through HEASARC TAP (`xmmssc`), eRASS1 (4 to 5" errors, flag only) | RACS-mid `J/other/PASA/41.3/sourcesm`, RACS-low `J/other/PASA/38.58` (11 to 25" beams, use 3 to 5" and mark hits weak) |
| EDF-North | 267.0, +66.4 | Krumpe+2015 Chandra `J/MNRAS/446/911/mainscat` (only within about 0.3 deg of 268.85, +66.63), CSC 2.1, 5XMM-DR15 through HEASARC | VLASS `J/ApJS/255/30/comp` (the only radio table checked here); LOFAR EDFN (Bondi+2024) has no cone-search table that I found |

Notes:
- eRASS1 does not cover EDF-North (eastern Galactic half) and VLASS does not cover EDF-South. Round 29 in `docs/LITERATURE.md` checked this against the survey papers; the coverage per field is in the table below.
- RACS only covers Dec below +41, so it does not reach EDF-North.
- I did not check the eRASS1 exposure at each field, nor the upper declination limit of VLASS.
- MIGHTEE E-CDFS and the LOFAR EDFN catalogue are not on VizieR; they would have to come from the survey teams.
- The 7 Ms Luo+2017 flux column FFB showed one negative value (-2.9e-17), check the sign convention before using fluxes.
- In the Infinity galaxy each nucleus is an AGN, so do not require the X-ray or radio source to sit exactly between the cores.
- A catalogue hit with a 5 to 25" beam says little at 1": treat anything but Chandra/VLA positions as a weak flag.

Sky coverage of the cross-match surveys over the three Q1 fields (Round 29 and its addendum):

| Survey | EDF-North (l 95.7, Dec +66) | EDF-Fornax (l 224.1, Dec -28) | EDF-South (l 256.0, Dec -48) |
| --- | --- | --- | --- |
| eRASS1 German half (359.94 > l > 179.94, 20626.5 deg2) | outside | inside | inside |
| VLASS (Dec above -40) | inside | inside | outside |
| RACS (Dec below +41) | outside | inside | inside |
| EMU (current plan up to about Dec -10, +30 only as a future goal; see EMU_DEC_RANGE.md) | outside | inside the footprint, no released tile centred on it (EMU_TILES_CHECK.md) | inside the footprint, probably covered by released tiles (EMU_TILES_CHECK.md) |
| LoTSS-DR2 (5634 deg2) | outside, by the mosaic list and coverage file (LOTSS_EDFN_CHECK.md) | not checked | not checked |
| LOFAR EDF-N deep field (inner 10 deg2 catalogue, arXiv:2312.06247) | inside | outside | outside |
| LoTSS-DR3 | probably inside, coverage files only (LOTSS_DR3_CHECK.md) | not checked | not checked |

## What the surveys can and cannot tell me (Round 8, 2026-12-17)

Source: Round 8 in `docs/LITERATURE.md`. Only items marked VERIFIED were seen in a paper abstract or catalogue page by a search that round. Everything else is from memory or my own arithmetic and is marked UNVERIFIED. No paper body was opened.

### Depth limits

- eRASS1 (German half): 5e-14 erg/s/cm2 in 0.5-2 keV at 50% completeness. VERIFIED from the abstract. Released 31 Jan 2024, VERIFIED.
- 4XMM-DR14: median flux 2.2e-14 in 0.2-12 keV. The stacked 4XMM-DR14s reaches about 2.5e-15 (0.2-2 keV) but only over about 685 deg2. Unique sky of all 4XMM is about 1,383 deg2. All VERIFIED from the HEASARC and AIP catalogue pages.
- Chandra COSMOS Legacy: about 2e-16 in 0.5-2 keV, over 2.2 deg2, 4,016 sources. VERIFIED, but one snippet said 2.8e-16, so quote it as "about 2e-16".
- MIGHTEE: noise below 2 uJy/beam in the COSMOS and XMM-LSS early-science fields. VERIFIED from the abstract.
- RACS-low about 0.3 mJy/beam (888 MHz, 25 arcsec), RACS-mid about 0.2 mJy/beam (1368 MHz, 10 arcsec). VERIFIED from a comparison table.
- EMU pilot 25 to 30 uJy/beam at 11 to 18 arcsec. VERIFIED. The pilot is 270 deg2 in ten tiles at RA 20:27 to 22:05 and Dec -51 to -60, so it does not cover EDF-Fornax or EDF-South. The EMU progress table of 13 Dec 2026 shows EDF-South probably covered by released tiles and no released tile centred on Fornax (EMU_TILES_CHECK.md; the footprint half-width of about 3 deg is assumed, so exact coverage is UNVERIFIED).
- VLASS about 120 uJy per epoch at 2.5 arcsec. VERIFIED from a snippet. Its southern declination limit of Dec -40 comes from an API summary only (Round 29), so it is only partly verified; EDF-South (Dec -48.4) is outside it.
- XMM-SERVS and VLA-COSMOS 3 GHz depths: UNVERIFIED, no number given.

### Luminosity limits at z about 1.1

These are my own arithmetic (flat cosmology with H0 about 68 and Om about 0.31, D_L about 7.6 Gpc at z = 1.1, so 4 pi D_L^2 about 6.9e57 cm2, photon index 2, K-correction close to 1), so they are UNVERIFIED as numbers, even though the flux limits behind them are verified.

| Survey | Flux limit | L_X at z = 1.1 |
| --- | --- | --- |
| eRASS1 | 5e-14 | about 3.5e44 erg/s |
| 4XMM-DR14s stacks | 2.5e-15 | about 1.7e43 erg/s |
| Chandra COSMOS Legacy | 2.2e-16 | about 1.5e42 erg/s |

These numbers are in each survey's observed band with no band conversion, so they are not on the same footing as the rest 2-10 keV threshold in `rank_bonus`. With the conversion factors given below, the eRASS1 value would be about 0.82 times and the Chandra value about 1.35 times these numbers.

eRASS1 only sees luminous quasars at this redshift. A Seyfert-level AGN of 1e42 to 1e43 erg/s is invisible in eRASS1 and in almost all of 4XMM. Absorbed or Compton-thick nuclei are worse still. As a check, the Infinity galaxy (corrected L_X about 1.5e43 erg/s, a factor of 20 below the eRASS1 limit; with the unreconciled Li et al. value of 6.7e43 and flux 9.3e-15 it would be a factor of five below) sits well below the eRASS1 limit. Even the real template object would not show up there. In radio, a 1 mJy source at 1.4 GHz is about 1e25 W/Hz at z = 1.1 (UNVERIFIED), which is radio-loud. Only MIGHTEE reaches radio-quiet AGN.

### A missing counterpart never counts against a candidate

This is the rule for the pipeline. A missing X-ray or radio source must never count against a candidate, for two reasons.

1. eRASS1 only sees quasars at z = 1.1, and the Infinity galaxy itself would be missed. Non-detection tells me nothing below about 3.5e44 erg/s.
2. The all-sky and wide surveys have beams of 2.5 arcsec or more, up to 25 arcsec. None of them resolves a 1.2 arcsec nucleus pair. A hit means "something at this position", not a pair. COSMOS is the exception, see Round 12 below.

So the cross-match is a ranking bonus only. A hit can move a candidate up. A miss changes nothing. Do not use X-ray or radio as a veto or as a negative score term.

### Which fields have what

The pilot area (RA 40-55, Dec -45 to -55) is Wide-survey sky outside the deep fields. It is not EDF-Fornax (centre 53.1, -28.1) and it is not EDF-South (61.2, -48.4), but lies about 6 to 20 degrees west of the latter. That placement is by coordinates only and should be confirmed before it goes into a README. Over the pilot area only these exist: eRASS1, scattered XMM and Chandra pointings, and RACS/EMU. VLASS does not reach that far south by its Dec -40 limit (API summary only, Round 29). The same goes for EDF-South.

COSMOS is the only field with deep X-ray and radio together (Chandra about 1.5e42 erg/s, MIGHTEE 2 uJy, VLA-COSMOS). Only there is a detection a good AGN flag and a non-detection a real limit. Note that Chandra CDFS and MIGHTEE E-CDFS touch the Fornax area, but only over small patches, so they do not change the rule above.

### Table names in `vizier.py`

Confirmed (tested by cone search on 2026-12-16, as recorded above):

- `J/ApJS/228/2/sources` (Luo+2017 CDFS)
- `IX/70/csc21mas` (Chandra Source Catalog 2.1)
- `J/A+A/682/A34/erass1-m` (eRASS1; the paper id `J/A+A/682/A34` is also confirmed)
- `J/ApJS/205/13/table3` (Miller+2013 VLA)
- `J/MNRAS/453/4020/atlasdr3` (ATLAS DR3)
- `J/ApJS/255/30/comp` (VLASS)
- `J/other/PASA/41.3/sourcesm` (RACS-mid)
- `J/other/PASA/38.58` (RACS-low)
- `J/MNRAS/446/911/mainscat` (Krumpe+2015, only within about 0.3 deg of 268.85, +66.63)

Still need checking:

- `IX/69/xmm4d13s` is DR13 per the notes above. A DR14 name on VizieR is not confirmed. HEASARC `xmmssc` and `xmmstack` are VERIFIED as page names, but `vizier.py` does not use them yet.
- The HEASARC name of eRASS1 is `erass1main`, which `tap_lookup.py` uses.
- HEASARC TAP rejects `FORMAT=csv`, so `tap_lookup.py` reads its default VOTable there and still asks IRSA for CSV (checked 31 Dec 2026).
- For Fornax my code does not ask RACS, and it asks eRASS1 only through HEASARC TAP in `lookup_all`, not through VizieR.
- `J/A+A/602/A1/table1` (VLA-COSMOS 3 GHz) is confirmed from the CfA VizieR metadata and a one-row query, and is now in `vizier.py`. IRSA also has `cosmos_vla3ghz`. The non-VizieR tables (HEASARC `erass1main`, `xmmssc` which is 5XMM-DR15 now, IRSA `cosmos_chandra_2016` and `cosmos_vla3ghz`) are in `tap_lookup.py` and are not yet wired into `vizier.lookup`. MIGHTEE and EMU were not found at HEASARC or IRSA.
- XMM-SERVS, MIGHTEE and LOFAR EDFN have no confirmed table.
- `field_of()` in `vizier.py` returns a deep field only inside a circle around its centre (1.5 deg for COSMOS, 5 deg for EDF-North, EDF-Fornax and EDF-South) and "wide" everywhere else, so the pilot area uses the "wide" table list. That list asks CSC 2.1, eRASS1 and RACS. CSC only has the fields Chandra pointed at, so no CSC row does not mean a position was observed. The footprint claims above still need checking per candidate.

## Round 12 (2026-12-17): COSMOS limits, how big the bonus should be

Source: Round 12 in `docs/LITERATURE.md` (R12.1 to R12.4). No paper body was opened that round, so everything here is abstract level. Numbers marked "my arithmetic" are not from a paper; the flux limits behind them are verified.

### COSMOS-only luminosity limits at z = 1.14

| Survey | Limit | Luminosity at z = 1.14 | Source of the number |
| --- | --- | --- | --- |
| Chandra COSMOS Legacy, soft (0.5 to 2 keV) | 2.2e-16 erg/s/cm2 | about 1.7e42 erg/s | flux VERIFIED (Civano+2016, arXiv:1601.00941); luminosity is my arithmetic (4 pi D_L^2 about 7.5e57 cm2, between 7.22e57 for H0 = 70, Om = 0.3 and 7.62e57 for Planck18) |
| Chandra COSMOS Legacy, hard (2 to 10 keV) | 1.5e-15 erg/s/cm2 | about 1.1e43 erg/s | same: flux VERIFIED, luminosity my arithmetic |
| VLA-COSMOS 3 GHz, 5 sigma | 11.5 uJy (rms 2.3 uJy/beam) | about 1.2e23 W/Hz (L_nu at rest 1.4 GHz) | rms VERIFIED (Smolcic+2017, arXiv:1703.09713); luminosity is my arithmetic (D_L = 7.98 Gpc Planck18, alpha = -0.7, recomputed 1.19e23, k-correction (1+z)^-(1+alpha)) |

The soft Chandra number is in the observed 0.5 to 2 keV band. In rest 2-10 keV the code would turn the 2.2e-16 flux into about 1.35 times the plain value (about 2.3e42 erg/s), and the hard number would shrink to about 0.86 times (about 1e43 erg/s) with the same k-correction (my arithmetic).

The Infinity galaxy (corrected L_X about 1.5e43 erg/s from van Dokkum et al. paper II, arXiv:2506.15619; the 6.7e43 from the Cosmic Owl paper (Li et al. 2025, arXiv:2506.10058) is only partly reconciled with it (factor 2 to 2.5 on one footing, XRAY_LUMINOSITY_CHECK.md), and the two are measurements of the same source; 1.66 mJy at 1.4 GHz from the Owl paper, Sect. 3.4, about 1e25 W/Hz by my arithmetic) sits about 1.4 times above the hard X-ray limit with the corrected value (about 6 times with 6.7e43) and about 100 times above the radio limit. The ratios are my arithmetic. About half of AGN are obscured (N_H above 1e22, Civano+2016), so the soft-band number is optimistic for them and the hard-band 1.1e43 is the safer one to quote.

In COSMOS only, a non-detection is a real upper limit on X-ray and radio power. I can print that limit in the output. I still do not use it for ranking, because most AGN are radio-quiet and most true mergers have no X-ray source.

### Why the bonus stays small and a miss stays neutral

- X-ray AGN are only about 2 to 2.5 times more common in mergers than in matched controls (La Marca+2026, arXiv:2602.19997: about 2.5; Lackner+2014, arXiv:1406.2327: about 2). That is a modest likelihood ratio, not a discriminator.
- About 80% of X-ray AGN are not in mergers (Lackner+2014). A miss is what most true mergers show, so it must stay neutral.
- A ring starburst cannot produce a detection at this distance (ULXs reach up to about 1e41 erg/s in the brightest Cartwheel source, still about 2 orders below the 1e43 erg/s threshold), so a detection does mean an AGN. That argues for having a bonus, not for making it large.
- Radio papers (Chiaberge+2015, Magliocchetti+2025) give the fraction of radio AGN in mergers, not the radio fraction of mergers, and the Euclid Q1 effect fades at higher z. So I have no radio detection rate for rings at z about 1.
- The bonus is for "an AGN-like counterpart at the position". The Owl paper's AGN claim is spectroscopic, so X-ray and radio are one route to an AGN flag, not the only one.
- The extra point for L_X above about 1e43 erg/s (rest-frame 2-10 keV) is my own choice, not from a paper. It sits at about the Chandra COSMOS hard-band depth and just below the corrected Infinity value of 1.5e43 erg/s. I first had 1e44, but paper II says paper I used the 16 ks wide-survey exposure instead of the 162 ks that applies to central COSMOS, so 1.5e44 was wrong by a factor of ten. La Marca only shows mergers dominating near 1e46.

### Resolving the pair

For the all-sky surveys the pair stays unresolved. In COSMOS the VLA 3 GHz beam is 0.75 arcsec and Chandra's on-axis resolution is about 0.5 arcsec, so the two partly resolve a 1.2 arcsec pair. I would not require that. The beam is only about 1.6 times smaller than the separation, and whether the published images resolve the Infinity pair is still unchecked (R12.5).

### The weight is untested

There is only one calibration object, the Infinity galaxy itself. Nobody has published a second twin-ring or Infinity-like candidate with X-ray or radio data (R12.3). A weight tuned on one object is not a calibrated weight. The bonus is a prior, not a test, and I cannot derive an expected AGN rate for ring systems at z = 1 (R12.4 point 5).

### What `rank_bonus` does now

`rank_bonus` in `src/infinity_hunt/xmatch_all.py` now follows these recommendations. It returns a whole number from 0 to 3 (`MAX_BONUS`) and is never negative, so a miss, an empty list or bad input gives 0. The rules are:

- Each kind counts once for +1, X-ray and radio, however many tables or catalogues list the same source. The old rule that gave a 3 for hits in at least three tables is gone, because it counted duplicates.
- There is +1 extra only for a fine-beam X-ray match with L_X above 1e43 erg/s (rest-frame 2-10 keV) at redshift z. This threshold is my own choice, not from a paper; the corrected Infinity value is about 1.5e43 erg/s, and the 6.7e43 from the Cosmic Owl paper (Li et al. 2025, arXiv:2506.10058) is a second measurement of the same source and is only partly reconciled with it (factor 2 to 2.5 on one footing, XRAY_LUMINOSITY_CHECK.md). The default for z is 1.14, and the call can pass its own `z`. The luminosity comes from `lum_erg_s` in the match (taken as rest-frame 2-10 keV), or from a flux in erg/s/cm2 (the `flux_unit` has to say so). I convert that flux from the survey's observed band to rest 2-10 keV with a power law of index 1.8 (about 0.82 for eRASS1, 1.35 for Chandra COSMOS Legacy and 0.41 for XMM-SSC at z = 1.14); a match can give its own `band_kev`, and a survey with no known band gets no conversion. If neither is known, there is no extra and nothing breaks.
- A coarse-beam match (`beam_arcsec` or `pos_err_arcsec` bigger than the search radius) still gives its one point for its kind, but never more than a fine match and never the extra. The radius comes from the new optional `radius_arcsec` argument or from `radius_arcsec` in the match.
- Matches without a table name or with another kind are ignored.
- An X-ray flux is converted from its observed band to rest 2-10 keV before it is compared with 1e43, as described above.

So the possible values are 0 for no hit, 1 for one kind, 2 for both kinds or for a bright fine-beam X-ray match alone, and 3 for both kinds plus a bright fine-beam X-ray match.

Still not done (not in the code):

- For COSMOS candidates without a hit, the limits above (about 1.1e43 erg/s hard, about 1.2e23 W/Hz at 1.4 GHz) are not printed next to the score. The bonus would stay at 0 there. `rank_bonus` also does not treat COSMOS differently from the other fields.
- The weight is still a prior from one calibration object, as described above.

- `cosmos_limit_text(ra, dec, z=1.14)` in `xmatch_all.py` now exists. It makes the one-line COSMOS limit text (the limits above) for a candidate with no hit. It is only text and never changes the bonus. Nothing calls it yet, so printing it next to the score is still to do. I ignore the k-correction for the X-ray limits, but the radio limit includes it.

Open items are listed in R12.5 of `docs/LITERATURE.md`.

## Radio fluxes of the Infinity galaxy (18 Dec)

From the papers (read in the PDFs):
- The 1.66 ± 0.17 mJy at 1.4 GHz is from the Cosmic Owl paper (arXiv:2506.10058, Sect. 3.4): total VLA flux in a 5″ aperture.
- Infinity paper I (arXiv:2506.15618, Sect. 2.3.2) gives VLA 1.5 mJy at 1.4 GHz, 0.43 mJy at 3 GHz and LOFAR 23.4 mJy at 144 MHz. It quotes L(144 MHz) = 2e26 W/Hz for a spectral index of 1.3 fitted to the three bands. Paper II only repeats the luminosity.
- The Owl paper describes an east-west jet about 6″ (50 kpc) across with two hotspots. Its 3 GHz east hotspot alone is 0.430 mJy.
- None of the three papers gives a VLASS, MeerKAT or RACS value.

My arithmetic: 23.4 mJy at 7.98 Gpc gives about 2.2e26 W/Hz, so the two luminosities agree. The factor 15 to 20 between 144 MHz and 1.4 GHz is a steep spectrum, not a misquote. Whether RACS, VLASS, LoTSS-DR3 or EMU would detect it is my estimate from that spectrum, not a published result.
