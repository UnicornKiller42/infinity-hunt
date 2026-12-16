# X-ray and radio catalogues for the Euclid Deep Fields

IRSA only has X-ray and radio tables for COSMOS, so for the three Q1 fields the lookup goes through VizieR (the CfA mirror `vizier.cfa.harvard.edu`, the Strasbourg server did not answer from here). `src/infinity_hunt/vizier.py` does the cone searches. Collected by a research worker and tested by cone search on 2026-12-16; footprints are approximate, so check each candidate against them.

| Field | Centre | X-ray (best first) | Radio (best first) |
| --- | --- | --- | --- |
| EDF-Fornax | 53.1, -28.1 (CDFS about 0.3 deg north) | Luo+2017 CDFS 7 Ms `J/ApJS/228/2/sources` (0.135 deg2, 0.1 to 1.8" positions), Chandra Source Catalog 2.1 `IX/70/csc21mas`, 4XMM `IX/69/xmm4d13s`, eRASS1 `J/A+A/682/A34/erass1-m` (coarse, 1 to 15") | Miller+2013 VLA `J/ApJS/205/13/table3` (0.28 deg2, sexagesimal positions), ATLAS DR3 `J/MNRAS/453/4020/atlasdr3`, VLASS `J/ApJS/255/30/comp`, RACS `J/other/PASA/41.3/sourcesm` |
| EDF-South | 61.2, -48.4 | CSC 2.1, 4XMM-DR14 through HEASARC TAP (`xmmssc`), eRASS1 (4 to 5" errors, flag only) | RACS-mid `J/other/PASA/41.3/sourcesm`, RACS-low `J/other/PASA/38.58` (11 to 25" beams, use 3 to 5" and mark hits weak) |
| EDF-North | 267.0, +66.4 | Krumpe+2015 Chandra `J/MNRAS/446/911/mainscat` (only within about 0.3 deg of 268.85, +66.63), CSC 2.1, 4XMM-DR14 through HEASARC | VLASS `J/ApJS/255/30/comp` (the only radio table checked here); LOFAR EDFN (Bondi+2024) has no cone-search table that we found |

Notes:
- eRASS1 does not cover EDF-North (eastern Galactic half) and VLASS does not cover EDF-South.
- MIGHTEE E-CDFS and the LOFAR EDFN catalogue are not on VizieR; they would have to come from the survey teams.
- The 7 Ms Luo+2017 flux column FFB showed one negative value (-2.9e-17), check the sign convention before using fluxes.
- In the Infinity galaxy each nucleus is an AGN, so do not require the X-ray or radio source to sit exactly between the cores.
- A catalogue hit with a 5 to 25" beam says little at 1": treat anything but Chandra/VLA positions as a weak flag.
