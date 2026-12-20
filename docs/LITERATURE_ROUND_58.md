# Literature round 58 (2026-12-19): how often are z 0.8-1.5 mergers and close pairs X-ray or radio detected, and what should I expect from the cross-match

Question: what fraction of major mergers and close pairs at z about 0.8-1.5 are X-ray detected at L(2-10 keV) >= 1e43 erg/s, and what fraction have a radio core above a few microJy (LOFAR deep fields, VLA-COSMOS)? I want this to set expectations for the X-ray and radio cross-match of a figure-eight candidate (docs/XRAY_LUMINOSITY_CHECK.md, docs/XRAY_RADIO.md).

Method and limits. Web searches, then the arXiv abstract page for each item below. The fetch tool summarises pages, so "abstract page opened" means I saw the abstract through that summary and nothing more. I read no full text and no PDF. I ran no code and edited no existing file. I grepped every arXiv id against docs/*.md first. I did not find a paper that gives "fraction of z 0.8-1.5 pairs with L(2-10 keV) >= 1e43". Every number I use for that is either a ratio against a control sample or my own arithmetic, and I say which.

## Result in one line

The literature gives enhancement factors, not absolute detection rates. X-ray AGN in pairs and mergers are more common by a factor of about 2 in the zCOSMOS and COSMOS late-merger samples, and not enhanced at all in CANDELS at z about 2 and in the cosmic-noon pair study. At L >= 1e43 the base rate in a massive galaxy is low, so I expect a random pair or merger in our list to be X-ray detected only a few percent of the time (my estimate, not a published number). For radio, a few microJy is below what any of these surveys detect as a source at z about 1, and the LOFAR deep fields reach only radio luminosities that are already merger-biased. A radio or X-ray hit on a figure-eight candidate is therefore informative, a non-detection is not.

## References

1. Silverman, Kampczyk, Jahnke et al. 2011, "The impact of galaxy interactions on AGN activity in zCOSMOS", arXiv:1109.1292 (abstract page opened).
   562 galaxies in close kinematic pairs against 2,726 controls, all above 2.5e10 Msun, 0.25 < z < 1.05, projected separation below 75 kpc, velocity offset below 500 km/s. Chandra X-ray AGN with L_X above 2e42 erg/s are enhanced by a factor 1.9 (observed) and 2.6 (intrinsic). About 17.8 (+8.4, -7.4)% of moderate-luminosity AGN activity sits in early-stage interactions.
   Use for us: the best published pair enhancement in the redshift range closest to ours, but the threshold is 2e42, a factor 5 below mine, and z stops near 1. It gives a factor, not a detection fraction.

2. Lackner, Silverman, Salvato et al. 2014, "Late-stage galaxy mergers in COSMOS to z~1", arXiv:1406.2327 (abstract page opened; already in docs/LITERATURE.md and docs/XRAY_RADIO.md).
   About 5% of mass-complete (log M* > 10.6) galaxies at 0.25 < z <= 1 are late-stage mergers at 2.2-8 kpc separation, rising as (1+z)^3.8. Late-stage mergers have X-ray AGN activity about twice a control sample. Including wider pairs, 20 +/- 8% of AGN activity is tied to close encounters or mergers.
   Use for us: already cited. I add only that the 2.2-8 kpc range is the same scale as our 1.2 arcsec (about 10 kpc) pairs.

3. Kocevski, Faber, Mozena et al. 2012, "CANDELS: Constraining the AGN-Merger Connection with Host Morphologies at z~2", arXiv:1109.2588 (abstract page opened).
   72 X-ray AGN with L_X about 1e42-1e44 erg/s in the 4 Msec CDF-S at 1.5 < z < 2.5, against 216 mass-matched inactive galaxies. 16.7% of AGN hosts are highly disturbed, which is consistent with the controls. The abstract text I saw has category percentages that overlap, so I would not quote more than the disturbed fraction.
   Use for us: it is the reverse direction (what fraction of X-ray AGN are mergers), and it says about 1 in 6. It tells me an X-ray source does not need a merger, so an X-ray hit alone cannot confirm a figure-eight.

4. Dougherty, Harrison, Kocevski, Rosario 2023, "Obscured AGN enhancement in galaxy pairs at cosmic noon", arXiv:2305.05692 (abstract page opened).
   0.5 < z < 3, projected separation 5-100 kpc, velocity window plus or minus 1000 km/s (photometric redshifts handled probabilistically), major pairs up to 4:1. No enhancement for X-ray (L_X > 1e42) or infrared-selected AGN in major or minor pairs. Obscured AGN (infrared-detected, X-ray-undetected) are enhanced by a factor 2.08 +/- 0.61 at separations below 25 kpc.
   Use for us: the closest match to my redshift range and separation, and it says X-ray selection misses the merger-triggered AGN. This is the main reason I would not read an X-ray non-detection as evidence against a candidate. The same point is in docs/XRAY_LUMINOSITY_CHECK.md for column density, which I have not corrected.

5. Smolcic, Novak, Delvecchio et al. 2017, "The VLA-COSMOS 3 GHz Large Project: Multiwavelength counterparts and the composition of the faint radio population", arXiv:1703.09719 (abstract page opened).
   Median rms about 2.3 microJy/beam at 3 GHz, 10,830 sources above 5 sigma, about 93% with counterparts. Above about 200 microJy (1.4 GHz equivalent) low-to-moderate-luminosity AGN dominate; below about 100 microJy star-forming galaxies rise to about 60%.
   Use for us: "a few microJy" is the rms, not the detection limit. A source needs about 12 microJy (5 sigma, my arithmetic), and at that level more than half of the sources are star formation, not an AGN core. A radio hit near a figure-eight at that depth does not mean an active nucleus.

6. Smolcic, Novak, Delvecchio et al. 2017, "Cosmic evolution of radio AGN and implications for radio-mode feedback since z~5", arXiv:1705.07090 (abstract page opened; not about mergers).
   Over 1,800 radio AGN in COSMOS from the 3 GHz data, luminosity functions at 1e22-1e27 W/Hz with a turnover in density near z about 1.5.
   Use for us: base rate only. It tells me the radio-AGN population is at its peak around my redshift, so chance radio matches are not rare in a deep field. It gives no pair or merger fraction.

7. Kondapally, Best, Hardcastle et al. 2021, "LoTSS Deep Fields DR1 III. Host-galaxy identifications and value added catalogues", arXiv:2011.08201 (abstract page opened).
   150 MHz, 6 arcsec resolution, rms about 20 (ELAIS-N1), 22 (Lockman Hole) and 32 (Bootes) microJy/beam, about 26 deg2 with multi-wavelength photometry, 81,951 radio sources, 79,820 (over 97%) with counterparts. A later final ELAIS-N1 release reports 10.7 microJy/beam at 144 MHz (from a search snippet, UNVERIFIED).
   Use for us: the LOFAR depth. My own arithmetic: 5 sigma at 20 microJy is 100 microJy; at z = 1.14 (d_L about 8 Gpc, spectral index -0.7, both mine) that is L(144 MHz) about 6e23 W/Hz. That is just below the 1e24 W/Hz threshold above which Magliocchetti et al. (arXiv:2511.02970, already cited) find 56-60% of radio sources in mergers. So a LOFAR detection at the pair is already in the merger-biased regime, and the beam (6 arcsec) cannot separate our two nuclei.

8. Kondapally, Best, Duncan et al. 2025, "Radio-AGN activity across the galaxy population: dependence on stellar mass, star-formation rate, and redshift", arXiv:2411.08104 (abstract page opened).
   Deep LOFAR out to z about 1.5. Low-excitation radio AGN rise steeply with stellar mass in quiescent galaxies; above log M about 11 their incidence is flat across star-formation rate; at lower mass it is up to about 10 times higher in star-forming galaxies. The abstract gives no merger statement. The abstract gives no explicit fraction.
   Use for us: the radio-AGN fraction is set mostly by stellar mass. Our nuclei are about 1e11 Msun (docs/LITERATURE.md), so at the high-mass end the incidence of a LOFAR-detectable radio AGN is high and nearly independent of star formation. I expect a chance radio source at a massive pair, merger or not. UNVERIFIED which fields beyond "deep LOFAR" it uses.

9. McAlpine, Harrison, Rosario et al. 2020, "Galaxy mergers in EAGLE do not induce a significant amount of black hole growth yet do increase the rate of luminous AGN", arXiv:2002.00959 (abstract page opened; simulation).
   AGN up to about 3 times more abundant in mergers than in controls; the excess peaks in low-mass (about 1e10 Msun) gas-rich galaxies and is absent above about 1e11 Msun; it peaks about 300 Myr after coalescence at z = 0.5.
   Use for us: a simulation caution, not data. At 1e11 Msun a merger-driven excess is not expected, and a pre-coalescence pair would sit before the peak. This pulls my expectation for our nuclei toward the "no enhancement" side.

Side notes, not opened: arXiv:2401.17277 (eROSITA pairs, closest pairs below 20 kpc show no excess; the result is from a search summary, and the id is already in docs/LITERATURE.md); Ellison et al. 2019 and Gao et al. 2020 on pairs and AGN, which I could not find at the source (UNVERIFIED, no arXiv id given here).

## Grep results, which ids are new

Checked against docs/*.md:

- Already in docs: arXiv:1406.2327 (LITERATURE.md, XRAY_RADIO.md), arXiv:2309.03252 (LITERATURE_ROUND_39.md, LITERATURE.md), arXiv:2511.02970 (LITERATURE_ROUND_39.md, LITERATURE.md), arXiv:2405.14980, arXiv:2312.02311, arXiv:2401.17277.
- New this round, abstract page opened: arXiv:1109.1292, arXiv:1109.2588, arXiv:2305.05692, arXiv:1703.09719, arXiv:1705.07090, arXiv:2011.08201, arXiv:2411.08104, arXiv:2002.00959.
- 2309.03252 (Walsh and Burke-Spolaor, 10 GHz VLA of post-mergers; 16 of 18 radio-quiet) is not added again; it is the only compact-core radio number for mergers I have, and it is not at z 0.8-1.5.

## Not found

- Any published fraction of z 0.8-1.5 pairs or mergers with L(2-10 keV) >= 1e43 erg/s. The papers give enhancement against controls, usually with thresholds of 1e42 or 2e42.
- Any pair or merger fraction measured directly from VLA-COSMOS 3 GHz or from the LOFAR deep fields. The merger-radio link I have is the Euclid Q1 plus LOFAR-wide result in arXiv:2511.02970, with its luminosity cut.
- A measured fraction of merging systems with a compact radio core of a few microJy. That is below the 5 sigma limits of every survey above.

## Expectations for my cross-match

- X-ray at or above 1e43 rest-frame 2-10 keV: the base rate in a massive galaxy is low (my estimate, order of one percent or a few percent; not from a paper). With an enhancement of 1 to 2 (Dougherty and Kocevski say 1, Silverman and Lackner say about 2) a random pair is detected a few percent of the time. A detection on a figure-eight is rare, which makes the Cosmic Owl case (about 1.5e43 to 4e43) an unusual object, as docs/XRAY_LUMINOSITY_CHECK.md already shows. A non-detection costs the candidate nothing: obscured AGN are the enhanced population.
- Radio: use the survey detection limit, not "a few microJy". For VLA-COSMOS about 12 microJy at 3 GHz; for LOFAR deep about 100 microJy at 150 MHz, or about 6e23 W/Hz at z 1.14. At 12 microJy the source is more likely star formation than an AGN core. A LOFAR source is more likely to be a radio AGN and the host more likely a merger, but the 6 arcsec beam places it on the pair, not on one nucleus.
- Decision rule I will use: an X-ray or radio match raises a candidate's rank by a small amount, never lowers it, and I report the number of chance matches in a control list of the same size with the same radius.

## Index lines

## Round 58 (2026-12-19): X-ray and radio detection rates for z 0.8-1.5 mergers and close pairs

Nine entries, abstract pages only, no full texts. New ids opened: arXiv:1109.1292, arXiv:1109.2588, arXiv:2305.05692, arXiv:1703.09719, arXiv:1705.07090, arXiv:2011.08201, arXiv:2411.08104, arXiv:2002.00959; already in docs: arXiv:1406.2327, arXiv:2309.03252, arXiv:2511.02970, arXiv:2401.17277. No paper gives a fraction of z 0.8-1.5 pairs with L(2-10 keV) >= 1e43; only enhancement factors against controls (about 2 in zCOSMOS and COSMOS late mergers, about 1 in CANDELS z about 2 and at cosmic noon, obscured AGN 2.1 +/- 0.6 below 25 kpc). VLA-COSMOS 3 GHz rms 2.3 microJy (5 sigma about 12 microJy); LoTSS Deep DR1 rms 20/22/32 microJy at 150 MHz, which is about 6e23 W/Hz at z 1.14 by my arithmetic. Ellison 2019, Gao 2020 not found at source (UNVERIFIED).
