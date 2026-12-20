# Literature round 71 (2026-12-20): how real are the planted objects in the GalSim injection test

Question: scripts/inject_galsim.py plants two Sersic cores (n from 1, 2, 4; half-light radius 0.1 to 0.5 arcsec; flux ratio 1 to 3; separation 0.2 to 4 arcsec, the pair window 0.3 to 2 arcsec), optionally a thin Gaussian ring around each core (radius 2 to 6 half-light radii and at least 3 px, so 0.3 arcsec and up; ring flux 0.1 to 0.6 of the core flux; sigma 1 px = 0.1 arcsec), convolved with a 0.14 arcsec Gaussian PSF that round 55 found unsourced. What do measured collisional-ring and head-on-collision galaxies look like, and which of my parameters fall outside that?

Method and limits. I grepped docs/LITERATURE.md, docs/OWL_VS_INFINITY.md, docs/OWL_INFINITY_PAPERS.md, docs/INJECTION_PLAN.md and rounds 50 to 58 first. The Infinity galaxy and the Cosmic Owl are one object (docs/OWL_VS_INFINITY.md), so I treat them as one system measured twice. I read arXiv HTML or abstract pages through the fetch tool, which summarises the page, and one PDF (Elmegreen and Elmegreen) as text. The Owl HTML was read only to character 100,000 of 146,248. I ran no code on data and edited no existing file. Anything I did not open is marked UNVERIFIED. The short version: I found measured numbers for the nuclei of the Infinity galaxy, for ring sizes and for ring thickness in one z = 2.2 system, but no measured nucleus-to-ring flux ratio and no bridge surface brightness for any system.

## Result in one line

The Infinity galaxy nuclei are small and close to exponential (Sersic n = 1.2, half-light radius 0.11 and 0.05 arcsec), the rings are 1 arcsec across, and I found no measured ring-to-core flux ratio anywhere; so my n = 4 cores, my half-light radii above about 0.2 arcsec, my flux ratio above about 1.2 to 1.5 and my 1 px ring width are the parameters that sit outside what I could measure, while ring radii and separations are inside it.

## Scale used

Flat LambdaCDM, H0 = 70, Omega_m = 0.3. The Owl paper uses the same and gives 8.225 kpc per arcsec at z = 1.14 (arXiv:2506.10058, Sec. I). My own integration gives 8.01 kpc per arcsec at z = 1.0 and 8.23 kpc per arcsec at z = 1.14. So 1 arcsec is about 8 kpc, and 1 kpc is about 0.125 arcsec. Papers that use other cosmologies (Yuan: 0.307, 67.7) differ by a few percent at most, which I ignore.

## References

1. van Dokkum and others 2025, "The Infinity Galaxy: a Candidate Direct-Collapse SMBH Between Two Massive, Ringed Nuclei", arXiv:2506.15618 (HTML opened; already in docs, new content below is the structure).
   Sec. III.1, Fig. 4, JWST F444W: the NW nucleus has Sersic n = 1.2, circularised effective radius 0.11 arcsec (0.9 kpc), axis ratio 0.8, m(F444W) = 20.7. The SE nucleus is only just resolved: effective radius 0.052 arcsec, circularised 0.4 kpc, axis ratio 0.9, m(F444W) = 20.5, no Sersic index given. Systematic error on the radii 0.1 to 0.2 kpc. The 0.2 mag difference gives a flux ratio of about 1.2 (my arithmetic, not in the paper). Stellar masses 8e10 (NW) and 1.8e11 (SE) Msun, a ratio of 2.3 in mass although the F444W flux ratio is 1.2. Sec. IV.3: projected separation 10 kpc, deprojected about 15 kpc, ring axis ratio about 0.77, inclination about 40 deg, time since collision about 50 Myr. The extended ionised gas between the nuclei is about 10 kpc long with rest-frame EW about 400 A; the compact region at the black hole is about 2 kpc.
   Not in the text I got: ring radius or diameter, ring width, ring-to-nucleus flux ratio, bridge surface brightness, the cosmology. The page may have these in figure captions I did not see (UNVERIFIED).
   In arcsec: nuclei half-light radius 0.05 to 0.11 arcsec; separation 10 kpc is 1.2 arcsec at z = 1.14 and 1.25 arcsec at z = 1.0.

2. Li and others 2025 (v2 2026), "The Cosmic Owl", arXiv:2506.10058 (HTML opened to character 100,000 of 146,248; already in docs).
   Sec. III.1 and Sec. V: each ring has a diameter of about 1 arcsec, about 8 kpc, "comparable to the separation of the two eyes". Sec. IV.1 uses "a ring radius of about 8 kpc", which contradicts that; 8 kpc fits a diameter at 8.2 kpc per arcsec, so I take diameter. Sec. III.2: the two AGN are 1.17 arcsec (9.62 kpc) apart. That makes the core separation about 1.2 times the ring diameter, so each ring is a little smaller than the gap, and the two rings touch or just overlap. Sec. III.3: the merging front (the "beak" between the nuclei) has Pa-alpha flux 2.5e-16 erg/s/cm2, SFR about 84 Msun/yr uncorrected, contours 4, 8, 12 e-16 erg/s/cm2/arcsec2. That is a line surface brightness, not a broadband brightness ratio to the nuclei. Radio bipolar structure 3.8 arcsec (31 kpc) between peaks, which is radio, not stellar.
   Not in the text I got: Sersic indices, effective radii, ring thickness, ring flux ratio. The last 46,000 characters were not read (UNVERIFIED for those).
   In arcsec: ring radius 0.5 arcsec (4 kpc), ring diameter 1 arcsec, separation 1.17 arcsec.

3. Barway, Mayya, Robleto-Orus 2020, "Discovery of a near-infrared bar and a pseudobulge in the collisional ring galaxy Cartwheel", arXiv:2006.14314 (abstract page opened; the other numbers are from a search summary of the paper).
   Ks band: pseudobulge Sersic n = 0.99, effective radius 1.62 arcsec (about 1.05 kpc at the Cartwheel distance), bar semi-major axis 3.2 arcsec (2.1 kpc). The summary says the outer ring has a semi-major axis of 23 kpc, axis ratio 0.75, centre shifted from the nucleus by 6.5 kpc (UNVERIFIED, search summary only). The distance and cosmology they use were not on the page.
   Scaled to z = 1.1 (my arithmetic, 8.1 kpc per arcsec, no evolution, no PSF): ring semi-major axis 23 kpc is about 2.8 arcsec; pseudobulge 1.05 kpc is about 0.13 arcsec half-light radius; ring offset from the nucleus 6.5 kpc is about 0.8 arcsec. Cartwheel inner ring radius about 7 kpc (h50, search summary only, UNVERIFIED), about 0.9 arcsec scaled.

4. Yuan and others 2020, "A giant galaxy in the young Universe with a massive ring", Nature Astronomy, arXiv:2005.11880 (ar5iv text opened). New to my docs. Redshift 2.19 (outside my z range, but the only ring with a measured thickness I found).
   Mean ring radius 5.1 +/- 0.4 kpc (0.6 arcsec at 8.49 kpc per arcsec), inner and outer radius 2.7 and 6.5 kpc, thickness 3.7 +/- 0.3 kpc (0.44 arcsec), so thickness over radius about 0.7. 3D-HST Sersic n = 0.42 and R_e = 7.6 kpc for the whole galaxy. The nucleus is 0.29 mag redder than the ring in F160W-Ks, so it is not much brighter than the ring; no ring-to-nucleus flux ratio is stated (my reading: nucleus and ring are of comparable brightness, but the paper gives no number, UNVERIFIED). Ring surface brightness 0.6 to 0.7 uJy/arcsec2. Candidate intruder G5593 about 30 kpc (3.5 arcsec) away, HST resolution about 1.7 to 2.2 kpc FWHM.

5. Elmegreen and Elmegreen 2006, "Rings and Bent Chain Galaxies in the GEMS and GOODS Fields", arXiv:astro-ph/0607579 (abstract opened, PDF read as text, Table 1 and Sec. 3.3). New to my docs. 24 ring and partial-ring galaxies out to z = 1.4, ring-galaxy mean redshift about 0.78, "most resemble local collisional ring galaxies in morphology, size and clumpy star formation".
   Table 1 galaxy diameters, rings: 7.6 to 20.9 kpc (nine objects, z 0.66 to 1.40); partial rings 7.5 to 23.1 kpc (z up to 1.145). The ten objects at z 0.8 to 1.2 range from 7.5 to 23.1 kpc, a median of about 14 kpc, which is about 1.7 arcsec diameter and 0.85 arcsec radius; the full range is 0.45 to 1.4 arcsec in radius. The diameter column is the galaxy diameter, and I assume it is the ring outer diameter (UNVERIFIED). Clump diameters about 1 kpc (0.12 arcsec), peak at 0.08 to 0.1 of the ring diameter. Clump separations about 0.1 to 0.2 ring diameters. Many have an off-centre nucleus or none; some have spoke-like features joining cores to the ring (Sec. 3.3.1). Small companions within 1 to 3 galaxy diameters for a few (e.g. at z = 1.40).
   Not in the text: Sersic indices, nucleus-to-ring flux ratios.

6. Khoram and others 2025, "Death by Impact", arXiv:2509.12308 (abstract page opened; already cited). Collisional ring at z = 1.61, ring about 20 kpc across, companion (the Bullet) 8 kpc away in projection, ring expansion 127 km/s, collision 47 to 96 Myr ago, stellar masses 10^11.4 and 10^11.2 Msun, so mass ratio about 1.6. At 8.6 kpc per arcsec (my estimate for z = 1.61) the ring radius is about 1.2 arcsec and the separation about 0.9 arcsec. No Sersic numbers or flux ratio seen (not in the abstract; the full text not opened, UNVERIFIED).

7. Vizgan and others 2026, "JWST's PEARLS: a clumpy ring galaxy at z = 4.0148", arXiv:2603.11575 (abstract opened; already cited). Ring radius 0.25 arcsec, 1.8 kpc, three clumps. Outside my redshift range, and it may be a lens. It sets the lower end of ring radius I have seen, 0.25 arcsec.

8. Perna and others 2025, GA-NIFS, arXiv:2512.14874 (abstract opened; already cited). z = 3.08, no ring radius or structure numbers in the abstract. Not used.

## Table in arcsec

| Quantity | Measured | kpc | arcsec at z = 1.0 to 1.14 | Source |
|---|---|---|---|---|
| Ring radius | Infinity / Owl, diameter 1 arcsec | 4 | 0.5 | items 1, 2 |
| Ring radius | GEMS and GOODS rings, z 0.7 to 1.4 | 3.8 to 11.6 (diameter 7.6 to 23) | 0.5 to 1.4 | item 5 |
| Ring radius | Khoram z = 1.61 | 10 | 1.2 (at that z) | item 6 |
| Ring radius | Cartwheel scaled | 23 (semi-major) | 2.8 | item 3 |
| Ring radius | Yuan z = 2.19 | 5.1 | 0.6 (at that z) | item 4 |
| Nucleus Sersic n | Infinity NW 1.2; Cartwheel bulge 0.99 | | | items 1, 3 |
| Nucleus half-light radius | Infinity NW 0.9 kpc, SE 0.4 kpc; Cartwheel bulge 1.05 kpc | 0.4 to 1.05 | 0.05 to 0.13 | items 1, 3 |
| Flux ratio of the two nuclei | Infinity 1.2 (F444W), mass ratio 2.3 | | | item 1 |
| Core separation | Infinity 10 kpc; Khoram 8 kpc | 8 to 10 | 1.0 to 1.25 | items 1, 6 |
| Separation over ring radius | Infinity about 2.4 (1.17 over 0.5) | | | items 1, 2, my arithmetic |
| Ring width | Yuan thickness 3.7 kpc, sigma about 1.6 kpc | 3.7 | 0.44 (FWHM-like) | item 4 |
| Ring to nucleus flux ratio | not found | | | |
| Bridge or tail brightness | Owl beak Pa-alpha only, no broadband ratio | | | item 2 |

## Which of my injected parameters fall outside

Compared with the numbers above, with the caveat that the measured core sample is one system plus one Cartwheel bulge.

- Sersic index. I draw n = 1, 2, 4. The two measured nuclei have n = 1.2 and 0.99 (Yuan's whole-galaxy value is 0.42). n = 4 is outside what I found. n = 2 is a stretch. I found no n for a nucleus in a ring system that is above about 1.2.
- Half-light radius. I draw 0.1 to 0.5 arcsec, which is 0.8 to 4 kpc. Measured nuclei are 0.05 to 0.13 arcsec. Only the low end of my range (0.1 to 0.15) is inside. About three quarters of my draws (0.15 to 0.5 arcsec) are larger than any nucleus I found, and none goes down to the SE nucleus at 0.05. Large cores make a pair harder to split at a given separation, so this probably biases the recovery low (my reasoning, not tested).
- Flux ratio. I run 1 to 3. The one measured pair has 1.2 in F444W, a rest-frame near-infrared band. The mass ratio is 2.3 and the Khoram mass ratio about 1.6, so a flux ratio up to 2 to 3 is possible in the optical, but I have one pair and a ratio of 3 is not backed by a measurement. Mark ratios above 1.5 as untested against data.
- Ring radius. 0.3 arcsec up to 3 arcsec (2 to 6 half-light radii). Measured radii are 0.25 (PEARLS, z = 4) and 0.5 to 1.4 arcsec at z 0.7 to 1.4, with the Cartwheel scaled at 2.8. So my range covers the data. The coupling is the problem: ring radius is tied to the core's half-light radius, so a core with hlr 0.5 arcsec gets a ring of 1 to 3 arcsec, while the Infinity cores have hlr 0.05 to 0.11 and a ring radius of 0.5 arcsec, a ratio of 5 to 10 half-light radii. Most of my ring-to-hlr ratios (2 to 6) are lower than that.
- Ring width. Sigma 1 px is 0.1 arcsec, FWHM 0.24 arcsec, or 1.9 kpc. Yuan's thickness is 3.7 kpc, about twice mine, at z = 2.2. A thin ring is the easy-to-detect case. No width for the Infinity rings in the text I read. UNVERIFIED for z about 1.
- Ring flux fraction. 0.1 to 0.6 of the core flux. No measured ratio anywhere in my sources, so this is neither supported nor contradicted. The Infinity rings are described as faint in the near-infrared (docs/LITERATURE.md), still without a number.
- Separation. 0.3 to 2 arcsec is 2.4 to 16 kpc, and the measured separations are 8 to 10 kpc (1.0 to 1.25 arcsec). Inside the range. But I draw the separation independently of the ring radius, while the Infinity galaxy has the separation at about 2.4 ring radii (and the Owl text says the rings are about as wide as the gap). In my test a ring of 3 arcsec around a core 0.3 arcsec from its partner swamps both cores. That combination has no measured counterpart.
- PSF. The 0.14 arcsec Gaussian has no source (round 55; Q1 VIS gives 0.16 arcsec single frame, and the MER mosaic 0.20 arcsec). The measured nuclei (half-light 0.05 to 0.11 arcsec) are smaller than the VIS PSF FWHM, so at VIS resolution the nuclei would look nearly unresolved and the ring (0.5 arcsec radius) would be resolved. That is a different picture from my large cores.
- Bridge or tail. My script plants none. The only bridge number is the Owl beak in Pa-alpha, and I cannot convert it to a broadband ratio. Without it, "no bridge" is not shown to be wrong.

## Grep results, which ids are new

- Already in docs: arXiv:2506.15618, 2506.10058, 2506.15619, 2509.12308, 2603.11575, 2512.14874, 2503.15303, 2503.15305. This round adds structure numbers from the first two.
- New and opened: arXiv:2006.14314 (abstract), arXiv:2005.11880 (ar5iv text), arXiv:astro-ph/0607579 (abstract and PDF text).
- Search snippets only, not opened: arXiv:0902.4629 (Madore and others, Atlas and Catalog of Collisional Ring Galaxies; the snippet says ring diameters peak at 30 to 40 kpc locally; UNVERIFIED), arXiv:astro-ph/0301525 (ring propagation velocities, not used), Lavery and others 2004 (cited by Elmegreen for comoving densities; I did not find or open the paper, no arXiv id, UNVERIFIED).

## Not found

- A measured nucleus-to-ring flux ratio for any collisional ring galaxy at z 0.5 to 1.5.
- Ring width for the Infinity galaxy or for any ring at z about 1.
- A broadband surface brightness for the bridge or the merging front, in the Infinity galaxy or the Owl.
- Sersic indices for rings systems other than the Infinity NW nucleus and the Cartwheel pseudobulge.
- The Cartwheel ring numbers from a primary page (they are from a search summary).
- The cosmology used in arXiv:2506.15618.

## What I would change (not applied, no code touched)

- Draw n from 1 and 2 (plus a small share of 4 as a stress case), and the half-light radius from 0.05 to 0.15 arcsec as the main run, with the present 0.1 to 0.5 as the wide run.
- Set the ring radius from a physical range (0.5 to 1.4 arcsec, with 0.25 and 2.8 as the edges) and tie it to the separation (about 0.4 of the core separation, from Infinity), not to the half-light radius.
- Run ring width at sigma 1 px and at sigma 2 to 3 px.
- Keep flux ratio 1 to 1.5 as the main range and 3 as a stress case, and say so.
- Replace the 0.14 PSF with 0.16 (single frame) or 0.20 (mosaic) from round 50.

## Index lines

## Round 71 (2026-12-20): realism of planted objects in the GalSim injection test

Seven entries, abstract or HTML level, one PDF read as text. New ids opened: arXiv:2006.14314, arXiv:2005.11880, arXiv:astro-ph/0607579; structure numbers added for arXiv:2506.15618 (nuclei n = 1.2, r_e 0.11 and 0.05 arcsec, separation 10 kpc) and arXiv:2506.10058 (ring diameter about 1 arcsec, 8 kpc; separation 1.17 arcsec); already in docs: arXiv:2509.12308, 2603.11575, 2512.14874. Scale: flat LambdaCDM H0 = 70, Omega_m = 0.3, 8.01 kpc per arcsec at z = 1.0 and 8.23 at z = 1.14. Outside the observed range: n = 4, half-light radius above about 0.15 arcsec, flux ratio above about 1.5 (one measured pair, 1.2), ring radius tied to core size, ring width 1 px; inside: ring radius 0.3 to 3 arcsec, separation 0.3 to 2 arcsec. No measured ring-to-core flux ratio or bridge brightness found. Snippet only: arXiv:0902.4629; Lavery 2004 not found. UNVERIFIED: Cartwheel ring 23 kpc, last 46,000 characters of the Owl HTML.

**Correction (20 Dec).** The remark that the PSF of 0.14 arcsec has no source is wrong. Round 50 reads 0.140 arcsec as the DR1 VIS median FWHM_IMAGE (arXiv:2611.15890). Only its label, single frame or stack, is open.
