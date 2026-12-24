# Literature notes, The Infinity Hunt

Round 1, 2026-12-16. Read via arXiv abstract pages and web search snippets; only abstracts and the parts of full texts named in an entry were read. Anything marked UNVERIFIED was not checked at the source. A&A volume numbers for Euclid Q1 papers came back inconsistent between sources, so cite by arXiv id.

## Key findings of round 1

- Nobody has published a search for Infinity-like (twin-ring) systems in Euclid or elsewhere; no rate or abundance estimate exists in either discovery paper. Both state it is a one-off; our upper limit would be the first.
- Euclid DR1 now exists (about 2,000 deg2, ECLIPSE lens paper arXiv:2611.15883, Nov 2026). Our Q1 area (63 deg2 total, about 8 deg2 effective at the time of this note) is about 3% of what is now available; with the 105 deg2 of DR1 I have scored, the effective area is now about 120 deg2 (the Q1 part of that, about 15 deg2 in my own count, could not be reproduced, see decision 3 in docs/DECISIONS_NEEDED.md). Worth confirming whether the MER catalogue and cutouts for DR1 are public to us.
- Strongest benchmark prior: collisional rings are about 0.01% of local galaxies (Cosmic Owl paper, Perna 2025, arXiv 2506.10058 Sec. IV.1, which cites Madore, Nelson and Petrillo 2009, ApJS 181, 572); twin-ring is rarer still, and ring phase lasts only a few x 10^8 yr (Appleton and Struck-Marcell via NED review). UNVERIFIED, from machine summaries of the HTML pages: Madore repeats 0.01% in its Sec. 2 without a citation, but its Sec. 4 gives only a lower limit of at least 1 in 1000 (0.1%), from 104 rings among about 100,000 galaxies, and assumes a ring lifetime of one dynamical time (1e8 yr, "say").

---

## 1. Infinity galaxy and Cosmic Owl

**van Dokkum, Brammer, Baggen, Keim, Natarajan, Pasha 2025, "The Infinity Galaxy: a Candidate Direct-Collapse SMBH Between Two Massive, Ringed Nuclei", ApJL, arXiv:2506.15618**
Found by two authors visually inspecting the COSMOS-Web NIRCam mosaic (first mistaken for one galaxy plus an astrometry artefact). z = 1.14; two compact nuclei of about 1e11 Msun each, projected separation about 10 kpc (about 15 kpc deprojected assuming round rings inclined about 40 deg); each nucleus has a ring or shell. Chandra L_X(2-10 keV) about 1.5e44 erg/s as I first noted it (corrected to about 1.5e43 erg/s after an exposure error, 16 ks versus 162 ks; see XRAY_LUMINOSITY_CHECK.md; the threshold I use is 1e43), LOFAR L_144MHz about 2e26 W/Hz (23.4 mJy, spectral index about 1.3). SMBH between the nuclei in position and velocity, mass about 1e6 Msun (could be lower) from broad Hgamma (FWHM 940 km/s); embedded in extended Halpha gas (EW 400-2000 A). Compared with II Hz 4 (z = 0.043, about 40 kpc across, Lynds and Toomre N-body model); ring phase about 50 Myr after collision (Struck 2010). No rarity or abundance estimate, no ring radii, no plan to search for more.
Use for us: the target template. Concrete numbers for planted systems: nucleus separation 1.2 arcsec at z = 1.14 (about 10 kpc), ring diameter about 1 arcsec, nuclei about 1e11 Msun red and compact, rings are faint relative to nuclei in NIR but strong in rest-UV/optical. X-ray and radio levels (about 1.5e43 erg/s, corrected from 1.5e44; about 2e26 W/Hz) set what a follow-up check should see for a true analogue; a 50 Myr window sets the lifetime for rate arguments.

**van Dokkum, Brammer, Jennings, Pasha, Baggen 2025, "Further Evidence for a Direct-Collapse Origin of the SMBH at the Centre of the Infinity Galaxy", ApJL, arXiv:2506.15619**
NIRSpec IFU follow-up: confirms a photoionised gas cloud between the nuclei; central SMBH radial velocity within about 50 km/s of the surrounding gas; both nuclei also host AGN (broad Halpha FWHM about 3000 km/s). Interpreted as nearly face-on collision of two disks with massive bulges.
Use for us: nothing for detection; confirms each nucleus can be an AGN, so X-ray or radio emission could sit on nuclei, not only between them. Do not require a central source in the vetting criteria.

**Li, Emonts, Cai, Tanaka, Mercier, Wu, Yu, Sun, Bian, Daddi, Fan, Lin, Lyu, Kartaltepe, Valentino 2025 (v2 Feb 2026), "The Cosmic Owl: Twin Active Collisional Ring Galaxies with Starburst Merging Front at z=1.14", ApJ, arXiv:2506.10058**
Same object, found serendipitously as Chandra source cid_1139 (previously proposed kpc-scale dual AGN). Rings about 1 arcsec across (about 8 kpc; text is inconsistent between diameter and radius); AGN separation 1.17 arcsec = 9.62 kpc; Chandra L_X(0.5-10 keV) = 6.7e43 erg/s, flux 9.3e-15 cgs, Chandra does not resolve the pair; FIRST detection, 1.4 GHz total 1.66 mJy, alpha = -1.41; VLA 3 GHz hotspots 3.8 arcsec apart (31 kpc). Collision about 38 Myr ago. Statements: ring galaxies are about 0.01% of local galaxies, a few hundred known locally, twin-ring morphology unique. No number density or rate.
Use for us: independent numbers for the template (ring diameter 8 kpc, dual AGN at 1.2 arcsec) and the rarity benchmark (0.01%). Catalogue route they used: X-ray source in COSMOS-Legacy Chandra, matched to FIRST and VLA-COSMOS, so an X-ray or radio-first selection is one that found it. We could invert: look for Euclid pairs at Chandra or LOFAR positions.

**Wikipedia-level and press follow-ups (UNVERIFIED as scientific papers)**: search found no other 2025-2026 arXiv paper on either object (no simulation of the collision, no search for analogues). A phys.org/AAS Nova account says van Dokkum's team got JWST DDT time; the NIRSpec paper above is that result.
Use for us: nothing; state in our paper that no analogue search is known to us (as of 2026-12, a quick search only; repeat before submission with an ADS citation search of 2506.15618).

## 2. Collisional ring theory and number densities

**Perna et al. 2025, "GA-NIFS: the highest-redshift ring galaxy candidate from a head-on collision", arXiv:2512.14874**
GS18660 at z = 3.08, JWST NIRSpec IFS; rotating disk plus about 200 km/s radial expansion, SFR about 100 Msun/yr mostly in the ring; intruder receding at about 425 km/s. States collisional rings are about 0.01% of local galaxies.
Use for us: recent citable rarity number (0.01%) and a z about 3 ring comparator; shows rings at high z are being found with JWST, not Euclid.

**Vizgan et al. 2026, "JWST's PEARLS: A clumpy ring galaxy at z = 4.0148", ApJ 1004, 114, arXiv:2603.11575**
Ring radius 0.25 arcsec (1.8 kpc), SFR 140 Msun/yr, log M* = 10.41; collisional ring favoured but a lensing origin (z about 1.7 lens) cannot be excluded. Warns high-z ring galaxies contaminate lens searches.
Use for us: ring and lens confusion runs both ways; our hard-negative set should include Einstein-ring lenses from the Euclid Q1 lens catalogue.

**Guerrette, Mosenkov et al. 2026, "Polar-structure galaxies beyond the local Universe: first results from Euclid", A&A 715 L22, arXiv:2610.34049**
Visual search of about 10% of the Q1 footprint in VIS: about 100 high-confidence polar-structure galaxies (over 50 at z >= 0.3, out to z about 1), plus a separate set of face-on rings and polar tidal structures. A search summary gave 170 face-on ring systems and 273 polar tidal candidates (UNVERIFIED, from a search snippet, not the abstract). States sample too small for occurrence rates.
Use for us: the only published visual ring census in Euclid Q1. Ask the authors or fetch their table of face-on rings: a free, real, Euclid-resolution set of ring galaxies for hard negatives and for a sanity check that the CNN scores single rings low and double rings high.

**Euclid Collaboration (Lines et al.) 2026, DR1 ECLIPSE A, arXiv:2611.15883**
Appendix notes about 20 ring-like objects with empty centres that were flagged in lens grading; all had a nearby companion, favouring collisional rings (from a search summary; UNVERIFIED detail). See also topic 3.
Use for us: a small ring-galaxy sample sitting in the lens candidate lists; check the Q1 lens lists (grades C and rejected) for ring-like objects.

**Fischer, Pearson et al. 2019, "Automatic detection of full ring galaxy candidates in SDSS", arXiv:1911.11730**
Automatic detection: 443 ring candidates among about 2.6 million SDSS DR14 galaxy spectra; 104 already in Buta 2017. Method not a CNN in the abstract; precision not reported; says false positives make fully automatic analysis impractical.
Use for us: confirms single-ring finding by automation has not been precise; expect our CNN to need human vetting.

**Timmis and Shamir 2017, "A catalog of automatically detected ring galaxy candidates in PanSTARRS", arXiv:1706.03873**
Rule-based pipeline (low-pass filter, dynamic threshold, closed-region search): 185 candidates in about 3e6 PanSTARRS images; no purity; no training set.
Use for us: nothing beyond a baseline; a non-ML classical ring detector could be a cheap second opinion.

**Buta 2017, "Galactic Rings Revisited I: CVRHS classifications of 3962 ringed galaxies from Galaxy Zoo 2", arXiv:1707.06589**
3962 ringed galaxies; ring and polar-ring (encounter-driven) systems under 1% of the sample. Mostly inner and outer disc rings, not collisional.
Use for us: warns that the bulk of "rings" are secular; our target (collisional, twin) is a sub-percent subset of a sub-percent subset. Double-ring fraction not read (UNVERIFIED).

**Lavery et al. 2004, "Probing the Evolution of the Galaxy Interaction/Merger Rate Using Collisional Ring Galaxies", astro-ph/0405128**
25 collisional ring candidates in 162 HST WFPC2 deep images, 0.1 < z < 1; merger rate (1+z)^m with m >= 5.2 +/- 0.7. m = 0 and m = 1-2 excluded at over 4 sigma.
Use for us: the only measured evolution of ring numbers with z; at z about 1 the head-on collision rate is far higher than locally, which is why a z about 1 object like the Infinity galaxy is not surprising. Could scale the local rate by (1+z)^5 = 2.14^5 about 45 at z = 1.14. Check Struck/Mapelli caveats before using.

**Ring luminosity function paper, arXiv:2209.06875 (authors not recorded, UNVERIFIED)**
Abstract: space density of ringed (polar and collisional) galaxies in deep fields grows as (1+z)^m with m >= 5 up to z about 1; collisional ring LF shifted brighter than polar-ring LF.
Use for us: second independent confirmation of strong ring evolution to z = 1.

**Struck 2010, "Applying the Analytic Theory of Colliding Ring Galaxies", arXiv:0912.4474**
Extends the analytic ring theory; ratio of outward velocities of successive rings is about the ratio of ring sizes in a flat rotation curve; double rings give the strongest constraints; fits Arp 10, Cartwheel, AM 2136-492.
Use for us: ring lifetime and radii expressions for choosing the plausible range of ring sizes vs nucleus separation in the planted systems (ring radius grows with time; inner ring lags outer).

**Madore, Nelson and Petrillo 2009, "Atlas and Catalog of Collisional Ring Galaxies", ApJS 181, 572, arXiv:0902.4629**
127 collisional ring systems from the Arp-Madore southern atlas plus literature, each with an identified plausible collider; highlights double/concentric rings (AM 2136-492) as rare and/or short-lived. A secondary source quotes a frequency of at least 1 in 1000 galaxies (100 rings in about 100,000 inspected) and that if rings last 1e8 yr roughly one in ten galaxies would have had such a collision (not checked in the paper; PDF could not be read as text).
Use for us: the local double-ring count is a handful (AM 2136-492, II Hz 4, Lindsay-Shapley AM 0644-741, Cartwheel-like); use as the anchor for a local abundance, about 1e-3 or fewer, and for ring-with-companion morphology templates.

**Appleton and Struck-Marcell 1996, "Collisional ring galaxies", Fund. Cosmic Phys. 16, 111, via NED review (Appleton, level5 Sept 2001) and Few and Madore 1986**
From the NED review text: ring space density 5.4e-6 h^3 Mpc^-3 (about 1e4 below normal disk galaxies); only about 1 in 5000 collisions gives a ring (near bulls-eye impact needed); lifetime a few x 1e8 yr; "very few" rings have more than one ring (Cartwheel two, Vela at least two, Arp 10 two); Few and Madore: 69 O-/P-type rings; CPGA lists 214 rings. The 1996 review itself and Lynds and Toomre 1976 were not read in full (UNVERIFIED beyond this).
Use for us: a head-on-collision efficiency of 1 in 5000 per collision and ring density 5.4e-6 h^3 Mpc^-3 give a back-of-envelope local rate; with (1+z)^5 evolution one can predict, order of magnitude, a density at z about 1 and compare with our limit. Double-ring fraction: no number found anywhere, so our own search is the first constraint.

**Lynds and Toomre 1976, ApJ 209, 382** and **Toomre 1978** (not read, UNVERIFIED): original ring formation model, II Hz 4 simulation cited in the Infinity paper's appendix.
Use for us: cite only.

## 3. ML searches for rare morphologies

**Euclid Collaboration, "Euclid Q1: From simulations to sky: advancing ML lens detection with real Euclid data" (Q1 XXXII), arXiv:2512.05899**
CNN trained only on simulated lenses recovers up to 92% of simulated lenses at 100% purity but on real Euclid data only 50% completeness at 24% purity. Adding real Euclid lenses and non-lenses to training raises completeness 25-30% in expected DR1 / full-survey yield (about 20% from real lenses, 5-10% from more diverse non-lenses and Q1 false positives).
Use for us: the closest published analogue of our concern. Directly confirms that sim-only (planted) training fails on real data and that real hard negatives close part of the gap. Cite it for the design (planted positives plus mined real negatives) and as the expectation that our purity on real data will be much lower than on the planted validation set. Report completeness separately for planted and for real.

**Lines, Collett, Walmsley et al. 2026, Q1 Strong Lensing Discovery Engine C: finding lenses with ML, arXiv:2503.15326**
Five ML models on Q1 (63 deg2); Zoobot top 1000 of 1 million objects contain 122 grade A and 41 grade B lenses; combined deep search gives 250 grade A and 247 grade B; extrapolates 75,000 A+B lenses in the top million of the full survey.
Use for us: workflow template (rank by network score, inspect top N, compare with a combined expert-vetted truth set) and the Zoobot fine-tuning baseline; their ranking metric (how many of the final sample are in the top N) is a way to report recall without full completeness.

**Euclid Collaboration, Q1 XXVI Strong Lensing Discovery Engine A (arXiv:2503.15324)**
497 galaxy-galaxy lens candidates in 63 deg2 (250 grade A, 247 grade B; 243 of grade A previously unpublished) via ML plus Space Warps citizen scientists and expert vetting.
Use for us: citizen-science plus expert vetting pipeline as model for our eyeball stage; also a source of Euclid-resolution Einstein ring lens cutouts as negatives.

**Walmsley et al. 2025, Euclid Q1 IX: first visual morphology catalogue, arXiv:2503.15310**
Zoobot fine-tuned on Galaxy Zoo volunteer labels; 378,000 Q1 galaxies with I_E < 20.5 or area >= 700 pixels; bars, spirals, mergers among labels. Ring flag not confirmed (UNVERIFIED); DOI 10.5281/zenodo.15002907.
Use for us: free embeddings or pretrained Zoobot for transfer learning; catalogue for sampling merger and disturbed-galaxy hard negatives. Note the area >= 700 px cut excludes compact pairs; our sources are mostly smaller.

**La Marca et al. 2025, Euclid Q1: mergers and AGN, arXiv:2503.15317**
CNN trained on IllustrisTNG mock Euclid I_E images with AGN point-source light injected in 20% of the sample; applied to stellar-mass-complete (M* > 10^9.8) sample at 0.5 <= z <= 2.0: 113,155 mergers, 269,933 non-mergers. AGN excess factor 2-6; at z < 0.9 mergers exceed 50% for L_PSF > 2e43 erg/s.
Use for us: Q1 precedent for training on simulations with injected AGN light (we should vary nuclear point-source fraction in planted figure-eights), and a merger classifier already applied to our redshift range. Their merger catalogue could be cross-matched to our candidates.

**O'Ryan and Gomez 2025, "Identifying Astrophysical Anomalies in 99.6 Million Source Cutouts from the Hubble Legacy Archive Using AnomalyMatch", arXiv:2505.03508**
FixMatch-based semi-supervised learning plus active learning with EfficientNet backbone; about 100 million cutouts searched in 2-3 days; 1,176 new anomalies in 19 classes including 417 mergers or interacting galaxies, 138 lens candidates, 18 jellyfish galaxies. Companion method paper arXiv:2505.03509. Precision not read.
Use for us: a way to find ring and double-ring systems with a few dozen labels and active learning, as an alternative or check to the planted-injection CNN; also a search tool run over all HLA, which means an HST COSMOS check of the Infinity galaxy itself (recovery test).

**Euclid Collaboration, Q1: exploring galaxy properties with a multimodal foundation model (AstroPT), arXiv:2503.15312**
About 300,000 Q1 images and spectra; anomaly search with isolation forest and local outlier factor on embeddings.
Use for us: unsupervised cross-check; if the Infinity galaxy rendered at Euclid resolution scores as an outlier, a cheap independent selector exists.

**Pearson et al. 2019, "Identifying galaxy mergers in observations and simulations with deep learning", arXiv:1902.10626** and **Galaxy merger challenge, arXiv:2403.15118** (abstract not read, UNVERIFIED)
Deep learning trained on simulation mergers transfers to real SDSS images; merger challenge compares ML detectors.
Use for us: general justification and benchmarks for the sim-to-real step.

## 4. Dual and offset AGN, X-ray and radio cross-matching

**Mezcua et al. 2026, "Euclid Q1: dual AGN in low-mass galaxies", A&A 712 A83, arXiv:2604.13170**
Q1 photometry and spectra with X-ray and mid-IR catalogues, z <= 1: 9 dual AGN candidates in galaxies below 1e10 Msun (separations about 20-51 kpc) and 49 more in massive hosts; dual fraction 0.1% for low-mass.
Use for us: Q1-specific dual-AGN rate comparator and a ready catalogue of Q1 dual AGN to overlap-check. Their separations (20-51 kpc) are much wider than ours (about 10 kpc).

**Euclid Q1: Secondary nuclei in early-type galaxies, arXiv:2511.02988**
666 candidate secondary nuclei in 504 Q1 early-type hosts via VIS cutouts; most at 3-15 kpc projected; 44 below 2 kpc; shows CNNs could find multiple nuclei in DR1 (about 30 times larger area).
Use for us: published Q1 candidate list of multiple nuclei at about our separation scale (10 kpc at z about 1 is about 1.2 arcsec): cross-match our pairs against it. A rate comparator: about 1 secondary nucleus per 750 early-types.

**Li et al. 2024, "AGN and host galaxies in COSMOS-Web II: kpc-scale dual and offset AGN", arXiv:2405.14980**
571 X-ray AGN; 59 dual and 30 offset candidates (about 28 and about 10 after chance-pair correction) at projected separations below 15 kpc via resolved SED analysis; pair fraction 4.5% at z about 0.5 rising to about 23% (+27/-18) at z about 4.5; agrees with ASTRID and Horizon-AGN.
Use for us: the chance-superposition correction ("probabilistic pair counting") is directly relevant to our close-pair catalogue; and the first sample of dual AGN at our separation in COSMOS-Web where the Infinity galaxy lives.

**Perna et al. 2023, "GA-NIFS: High number of dual AGN at z about 3", arXiv:2310.03067**
16 JWST NIRSpec IFU AGN at 2 < z < 6: 1 triple, 4 dual candidates, separations 3-28 kpc.
Use for us: only an illustration of dual-AGN fractions as measured with high resolution at high z; its high fraction (small sample) is in tension with the Chandra limit below.

**Sandoval et al. 2024, "Searching for the highest-z dual AGN in the deepest Chandra surveys", ApJ 974, 121, arXiv:2312.02311**
62 X-ray sources at 2.5 < z < 3.5 from X-UDS, AEGIS-XD, CDF-S, COSMOS-Legacy; no evidence for duals; 95% upper limit of 4.8% on the dual fraction.
Use for us: a model for reporting a null result from X-ray sub-arcsec decomposition; and the point that Chandra only resolves pairs well on-axis (about 0.5 arcsec), which is why the Cosmic Owl was unresolved in X-ray.

**Roster et al. (Euclid Q1 XVI, A&A 711 A16) X-ray counterparts, via search summary (UNVERIFIED which arXiv id: 2503.15316 is the likely one)**
Q1 counterparts to 4XMM-DR14, Chandra CSC2, eROSITA DR1 with NWAY (Bayesian, separation, positional errors, source density, SED); 10,194 sources, 6% in more than one X-ray survey.
Use for us: NWAY is the tool to reuse for our X-ray cross-match; but note this is single-counterpart matching and Chandra/eROSITA positional errors (eROSITA about 5 arcsec) cannot resolve a 1.2 arcsec pair, so only a detection at the position, not a pairing, is possible.

**Euclid Q1 radio-loud AGN fraction in EDF-N, arXiv:2611.22887, and radio-selected Euclid-dark galaxies, arXiv:2607.07296 (abstracts via snippets, UNVERIFIED in detail)**
LOFAR matching by likelihood ratio; total positional error is the quadrature sum of radio, optical and astrometric terms; median radio-optical offset 0.47 arcsec; a 0.9 arcsec fixed radius is about 3x the average LOFAR error; LOFAR-eFEDS paper (arXiv:2402.16943) applies a factor of sqrt(2) and 0.6 arcsec in quadrature because PyBDSF errors are underestimated.
Use for us: concrete matching recipe and radii for the LOFAR step; our 1.2 arcsec pairs will lie inside one LOFAR (6 arcsec) beam, so the radio check is "is there a bright source at the pair" only.

**Magliocchetti et al. 2025, Euclid Q1: close encounters and radio activity, arXiv:2511.02970**
LOFAR plus Euclid to z = 2: about half of extended radio AGN are in mergers vs about 15% in isolated galaxies; for P144 > 1e24 W/Hz/sr at z < 1, 60% merger vs 10% isolated.
Use for us: radio-luminous hosts are heavily merger-biased, which supports radio as a prefilter, and gives a base rate for chance radio matches.

## 5. Upper limits from zero detections

**Gehrels 1986, "Confidence limits for small numbers of events in astrophysical data", ApJ 303, 336**
Tables and approximations for Poisson and binomial limits; for n = 0 the lower limit is 0 at every confidence level. Implemented in astropy (poisson_conf_interval, interval "frequentist-confidence").
Use for us: for 0 detections the single-sided 95% upper limit on the expected count is 3.0 events (-ln 0.05 = 2.996), the 90% limit 2.3, so rate < 3.0 / (area x completeness). With 8 deg2 effective area that is 0.37 per deg2; the stated 0.5-0.8 per deg2 must therefore already include completeness below 1 (completeness of about 0.5-0.75). Report the limit and the completeness separately. At the time I had not quoted the n = 0 table values from the paper; FC_TABLE_CHECK.md has since read them (Table IV 2.44 at 90%, Table VI 3.09 at 95%).

**Kraft, Burrows and Nousek 1991, ApJ 374, 344 (Bayesian vs classical, low counts)** (abstract only, UNVERIFIED)
Bayesian intervals preferred for very low counts.
Use for us: with a flat prior in the rate the Bayesian 95% limit for n = 0 is also 3.0, so frequentist and Bayesian agree; mention once and move on.

**Sandoval et al. 2024** (see topic 4) shows the form of reporting: 95% upper limit on a fraction (4.8%) from nondetection with sample size 62 and survey names.

**Feldman and Cousins 1998** and **Euclid lens-forecast papers**: not found in this round; add Feldman-Cousins only if backgrounds (false positives) matter, which they do not for a zero-count limit.

## 6. Euclid Q1 data facts

**Romelli et al. 2025, "Euclid Q1: From images to multiwavelength catalogues: the Euclid MERge Processing Function", arXiv:2503.15305**
Q1 area 63.1 deg2, about 30 million objects, 0.1 arcsec pixels (common grid). VIS and NIR (stack of Y, J, H) detected independently, then merged. Median VIS PSF FWHM 0.203 arcsec (0.197-0.212 across tiles; varies by more than 20% within a tile). Deblending uses a modified DENCLUE density-based algorithm (ASTErIsM framework) on a downsampled segmentation cluster, tuned on the True Universe simulation; no minimum separation is quoted. PSF-stamp extraction notes separations below 3 arcsec are common. Columns: DEBLENDED_FLAG (source from blended parent), PARENT_VISNIR (artificial VIS-NIR blends), POINT_LIKE_PROB/FLAG, SPURIOUS_PROB (Random Forest: at 50% threshold flags up to 90% of spurious sources, loses 0.13% of real ones), DET_QUALITY_FLAG. Known issue: over-deblending of spiral arms and spike-distorted segmentation near bright stars. No completeness-versus-magnitude for close pairs was found in the parts read (sections 4.2-4.4 and 9 not fully read; UNVERIFIED).
Use for us: (1) at FWHM 0.2 arcsec a 1.2 arcsec pair is cleanly separated in VIS, but a ring around each nucleus will lead DENCLUE to either merge the system into one parent or shred the rings into many sources, so a 0.3-2 arcsec pair selection is not the same as a figure-eight selection: select on the DEBLENDED_FLAG parent as well, and test recovery of planted systems through the actual MER detection, not only the CNN. (2) Use SPURIOUS_PROB to remove artefacts. (3) Over-deblending of arms is a direct source of false pairs; the false-pair rate can be measured on real fields. (4) Matching completeness of the MER catalogue for compact close pairs is not published in what I read; plan to measure it ourselves with planted sources (a figure for the completeness correction in the final limit).

**Euclid Q1 data release overview, arXiv:2503.15302** (abstract level only)
Gives survey area (63 deg2 over the three Euclid Deep Fields, nominal wide depth I_E about 24.5, 10 sigma) and 378,000-galaxy morphology catalogue context.
Use for us: cite for area and depth in the effective-area calculation; effective area (8 deg2) is our own measure, document how it was derived.

**Euclid Q1 census of dwarf galaxies, arXiv:2503.15335** (via snippet, UNVERIFIED)
Compared SourceExtractor on a tile with MER and found MER "very complete" for extended dwarfs; all six test dwarfs detected.
Use for us: only weak evidence of MER completeness for extended low-surface-brightness objects; not a close-pair test.

**Euclid Collaboration (Lines et al.) 2026, DR1 ECLIPSE A, arXiv:2611.15883**
DR1: 2,000 deg2, about 900 million sources, 68 million searched; 15,072 high-confidence lens candidates (6,073 A, 8,999 B), 9,010 grade C; five ML models plus about 7,000 citizen scientists and 67 experts; 84 double-source-plane candidates.
Use for us: DR1 exists and our pipeline could scale: at 2,000 deg2 and an unchanged limit of about 3 / (A x C), the limit would drop to about 1e-3 per deg2 if still zero found. Confirm whether DR1 catalogues and cutouts are public.

## Round 2 (2026-12-16): verification, new finds, code

### R2.1 Verification of the claims we rely on

Legend: VERIFIED = read at the arXiv or archive page; PARTIAL = read part; UNVERIFIED = not confirmed.

**arXiv:2611.15883 (Euclid DR1 ECLIPSE A lens catalogue): VERIFIED real.**
arXiv page: v1 11 Nov 2026, v2 23 Nov 2026, 28 pages, "submitted to A&A as part of the Special Issue Euclid First Data Release", astro-ph.GA. 15,072 A+B lens candidates (6,073 A, 8,999 B), 9,010 grade C, about 2,000 deg2, 68 million of about 900 million sources searched.
The release itself, VERIFIED at https://www.cosmos.esa.int/web/euclid/euclid-dr1: DR1-Foundation released 12 November 2026; Wide Survey about 1,900 deg2 (14% of the final survey area), observations spring 2024 to spring 2025; over 900 million galaxies, about 15,000 lens candidates, over 60 million quasar candidates, spectra of over 160 million sources. (Paper says 2,000 deg2, ESA says 1,900 deg2; use 1,900 for the public release.) A second stage, DR1 Complete, is listed for mid-2027 (Caltech/IPAC Euclid page and ESA memo, via search snippet; PARTIAL).
Access routes, VERIFIED at the ESA DR1 data page: ESA Euclid Science Archive (web interface plus IVOA APIs; the page does not name TAP or ADQL tables, but says ESA Cosmos login gives extended ADQL query time-outs, so ADQL via TAP is implied, PARTIAL); the `astroquery.esa.euclid` Python package; ESASky (catalogues, mosaics, HiPS); ESA Datalabs (cloud analysis, "Public Moderated Beta", access by request); IRSA at IPAC as a mirror. Anonymous access is allowed for discovery and visualisation.
UNVERIFIED: whether any DR1 data are proprietary or under a licence limiting reuse (the data page does not say; check "DR1 Data License and Credits" and the Known Issues pages); which MER catalogue and cutout tables are in DR1-Foundation; which fields (the page names none beyond "Wide Survey"; the lens paper does not list tiles); catalogue table names.
Use for us: the DR1 Wide Survey is about 30 times the Q1 area (a figure also used in the Fabricius paper). The pipeline (MER catalogue, 0.3-2 arcsec pairs, CNN) can be rerun on DR1 if the MER catalogue is queryable through the archive; the zero-count limit would scale from about 0.4 per deg2 (3 / 8) to about 1.6e-3 per deg2 (3 / 1,900) before completeness.

**arXiv:2610.34049 (Guerrette et al., polar-structure galaxies in Euclid Q1): VERIFIED (arXiv HTML read).**
Visual search, not ML: 26 randomly chosen VIS MER tiles from the ESA archive, 6.86 deg2 (about 11% of the Q1 area, not "10% of footprint" only), each tile split into 3.2 x 1.7 arcmin sub-tiles, each tile inspected by at least two people. Counts: 94 "Best" PSGs (abstract says roughly 100, over 50 at z >= 0.3), 170 face-on rings, 273 polar tidal structures. No polar-ring count. No mention of double rings or two nuclei. The six coordinates visible in Figure 1 file names are the only ones in the text (rings: J032459.144-284420.36, J033826.955-290503.13). The full Table 1 is "available electronically" only; its columns include class, internal ID, Euclid tile ID, J2000 coordinates, semi-axes, position angle, matched Euclid (MER) source ID, magnitudes and median photo-z. Candidate images and code are not stated to be released. The fields at the figure coordinates are around RA 03h24-03h46, Dec -28 to -29 (EDF-Fornax) and Dec -48 to -50 (EDF-South).
Correction to round 1: the 170 rings and 273 PTS counts are now verified from the text, not a snippet.
Use for us: coordinates for 170 face-on ring negatives in 6.86 deg2 exist only in the electronic Table 1: ask the authors (Guerrette, Mosenkov) or fetch the A&A journal table; do not assume it is on CDS. Matched MER IDs make the cross-match trivial.

**arXiv:2511.02988 (Fabricius et al., Q1 secondary nuclei in early-type galaxies): PARTIAL (first 100,000 characters of the HTML read; the end of the paper, where a data-availability statement would be, was not fully seen).**
666 candidates in 504 hosts, plus 129 hosts with multiple secondary nuclei. Hosts selected from MER: segmentation area above 5,500 pixels, flux in a 1xFWHM aperture above 20 microJy (about 20.5 AB), no Gaia G < 20 source within 5 arcsec, Kron radius available: 15,172 sources of which 4,420 visually early-type. Detection by multi-Gaussian-expansion plus a single-Sersic imfit residual search, then visual inspection by a small number of experts. Cutouts are 1.2-1.23 times the Kron diameter, apertures at least 2.0 arcsec. A 0.36 arcsec separation is about 2 kpc and 2 arcsec about 11 kpc at z <= 0.4; distribution peaks near 10 kpc. The authors "cannot claim completeness". Chance-alignment tests on random sky: below 1% within 1 arcsec (faintest bin) and about 3% within 2 arcsec. Contaminant labels include merger pairs, strong lenses, globular clusters. No ring discussion in the text read. Over 120 lensing-arc candidates deferred to a companion paper. Only the 20-row example Table 1 is visible; the full catalogue "will be made available in electronic form" with no repository named. Data: Q1 (DOI 10.57780/esa-2853f3b) via ESA Datalabs.
Cross-match: no public candidate table found yet. These are hosts at z <= 0.4 early-type, so a z about 1 twin-ring system is unlikely to be in the list; the useful part is the chance-alignment numbers.
Use for us: their random-sky chance-alignment fractions (1% within 1 arcsec, 3% within 2 arcsec for bright hosts) are a ready estimate of how many of our 0.3-2 arcsec catalogue pairs are projections; a good model for our pair-purity measurement. Ask the authors for the table.

**arXiv:2604.13170 (Mezcua et al., Q1 dual AGN in low-mass galaxies): PARTIAL (abstract page only).**
v1 14 April 2026, accepted A&A, lead author M. Mezcua, 732 authors. Q1 photometry and spectroscopy with DESI, LOFAR high band, X-ray and mid-IR counterparts; z <= 1; 9 dual AGN candidates in galaxies below 1e10 Msun (about 20-51 kpc separation), 49 in more massive galaxies; 0.1% dual fraction for low mass. UNVERIFIED: area, arcsec separation limits, X-ray catalogues and matching radius, candidate table release.
Use for us: wide (20-51 kpc) pairs, so no overlap with our 10 kpc targets; only a rate comparator.

**arXiv:2503.15317 (La Marca et al., Q1 mergers and AGN): PARTIAL (first 100,000 characters of the HTML, ended in Section 2).**
Q1 (EDF-North, -South, -Fornax, about 63 deg2); MER sample with VIS detection, quality and spurious flags, photo-z 0.5-2.0, M* > 10^9.8 Msun; CNN trained on mock Euclid VIS observations from cosmological hydrodynamical simulations (IllustrisTNG, from the abstract summary, not confirmed in the text read); data obtained via ESA Datalabs. UNVERIFIED: training-set size, architecture, accuracy, completeness or purity, AGN-injection details, whether the merger catalogue is public.
Use for us: only as a design precedent (simulation-trained CNN with AGN injection).

### R2.2 New finds: rings and twin-ring systems in Euclid and JWST

**Sreejith and Nichol 2026, "Comparing Active Anomaly Detection Frameworks: From Light Curves to Images", arXiv:2609.36096 (submitted 28 Sep 2026, Astronomy and Computing; full text read via pdftotext of the downloaded PDF).**
Compares Astronomaly, Protege and PineForest. On Euclid Q1 images (D2) PineForest recovered 70 merger or disturbed galaxies in the first 100 inspected, versus 29 (Astronomaly) and 19 (Protege). Hybrid Protege then PineForest search: 10,000 Euclid Q1 cutouts inspected by one author (1,800 with Protege, 8,200 with PineForest with the labelled prior), 799 morphologically unusual objects, then a second inspection by two authors. Counts: 214 initial ring-galaxy candidates, 202 retained as rings (197 convincing plus 5 reclassified from lens candidates; 4 rings were reclassified to lenses; 13 rejected); 12 initial collisional ring candidates, 7 retained (5 reclassified as mergers or disturbed spirals; the 7 are described as asymmetric single rings with star-forming knots, shown in their Fig. 15; no mention of twin rings or two nuclei in the text); 29 strong lenses (12 convincing, 17 candidates; 9 not in any published Q1 lens catalogue); 52 one-sided asymmetric (jellyfish-like) candidates. They state they know of no dedicated Euclid Q1 ring catalogue, and cite Shimakawa et al. 2024 (33,993 ring candidates in HSC via deep learning) and Buta 2017. The 10,000 images were selected with VIS_DET=1 and a segmentation-area cut (cutout code: github.com/mwalmsley/bulk-euclid-cutouts); the area covered is not stated in the text I read. A simple area scaling from Q1 (63.1 deg2) to DR1 (about 1,900 deg2) is made in their discussion. The catalogue is not stated to be public (UNVERIFIED).
Correction: an earlier search summary said "52 collisional ring candidates"; that is wrong: 52 is jellyfish-like, 7 are collisional rings.
Use for us: (1) A Euclid-resolution set of 202 rings (and 7 collisional) from 10,000 visually inspected cutouts: ring prevalence about 2% of the selected (bright or extended) sample; collisional about 7e-4 of that sample. Contact the authors for object IDs; use them as ring hard negatives and as a test that the CNN does not light up on single rings. (2) The anomaly-detection route found 0 twin-ring systems in 10,000 images (not stated explicitly; this is an inference from the text, which lists none). (3) Ring/lens confusion is quantified: 4 of 35 lens-flagged objects were rings and 5 of 10 rejected lenses were rings.

**Shimakawa et al. 2024 (HSC ring galaxies by deep learning, 33,993 candidates)**: cited only; not read (UNVERIFIED).
Use for us: a large ring catalogue at lower resolution, a candidate source of ring training images if a ring classifier is needed.

**Elagali et al. 2018, "Ring galaxies in the EAGLE hydrodynamical simulations", arXiv:1807.08251**
In the 100 Mpc EAGLE box about 83% of ring galaxies form by interactions (a companion passing through a disc); the other 17% are long-lived (over 2 Gyr) strongly barred rings; rings tend to be green-valley galaxies, particularly at z > 0.5. The abstract gives no number density, no collision rate and no double-ring count.
Use for us: a cosmological-simulation abundance exists in the paper body (not read); could provide a model rate at z about 1. Read the full paper for number density of rings per Mpc^3 and whether double rings are tracked.

**Other JWST rings (unread)**: Nestor Shachar et al. 2025; Li et al. 2026; Khoram et al. 2026 are cited by Vizgan et al. as JWST collisional-ring candidates; titles, arXiv ids and abstracts not found (UNVERIFIED). A COSMOS-Web ring-galaxy catalogue was not found in searches. Galaxy Zoo: Tidal Tales (Zooniverse, uses Euclid imagery, Merger Refinement and Tidal Tagging workflows) and Galaxy Zoo Euclid have no ring or "collisional ring" tag that I could find (UNVERIFIED; talk boards not read).
Use for us: ask the Zooniverse team whether Talk hashtags such as #ring or #collisionalring exist; this is a cheap way to collect extra negatives.

**Q1 lens papers with ring information**: the Q1 ML lens paper lists 61 expert-provided ring galaxies among its labelled non-lenses (search summary, UNVERIFIED which paper); Space Warps refinement of Q1 lens sample (arXiv:2611.06667) notes faint ring galaxies mimic Einstein rings and motivates a confidence-based grading scheme (search summary, UNVERIFIED in detail); the DR1 "Learning machine learning" paper (arXiv:2611.31231) compares lens-finder networks on Euclid data (abstract not read).
Use for us: the Q1 lens papers' labelled non-lens set is the best published source of Euclid ring and merger hard negatives; request it.

No Euclid Q1 or JWST/HST paper that I could read lists a system with two ringed nuclei other than the Infinity galaxy, which is the same object as the Cosmic Owl; the ring lists above do not describe twin-ring members (the objects themselves were not inspected).

### R2.3 MER completeness for close pairs: what exists

I found no published measurement of MER catalogue completeness as a function of pair separation at about 1 arcsec, in the MER paper (Romelli et al., arXiv:2503.15305) parts read (about 200,000 of 207,000 characters of the HTML, but the completeness section was not located), the Q1 overview, or the Q1 papers I searched. What is published:
- MER: VIS median FWHM 0.203 arcsec; deblending by a DENCLUE variant tuned on True Universe simulations (no minimum separation quoted); DET_QUALITY_FLAG bit values: 1 = bad pixels or contamination by close neighbours, 2 = blended sources, 512 = within an extended object (a search summary said DET_QUALITY_FLAG < 3 keeps flags 1 and 2; UNVERIFIED); stated trade-off of low contamination at the cost of completeness for the clean sample.
- Fabricius et al. (arXiv:2511.02988): point-source flux recovery in a 2.0 arcsec aperture is about 84%; chance-alignment test only; no completeness.
- JAISP (Rubin-Euclid foundation model for detection and astrometry, arXiv:2611.31204): recovers "nearly all" VIS-selected Q1 catalogue sources on held-out sky and measures depth by source injection (all ten bands extend the point-source limit by about 0.3 mag over VIS alone); no pair-separation completeness; the abstract does not mention MER separation tests (PARTIAL).
- The Euclid MER paper discusses over-deblending of spiral arms; so false pairs, rather than missed pairs, are the documented problem at 0.3-2 arcsec.
Use for us: no number can be borrowed; we must measure it with our own injections through the same MER detection step, or by comparing MER pairs against HST ACS or JWST COSMOS-Web positions of known 0.3-2 arcsec pairs in the Euclid Deep Field North overlap (HST or JWST coverage exists in some Q1 fields). Report the completeness curve versus separation and magnitude in the paper.

### R2.4 Code (read from GitHub API and raw README pages only; nothing cloned, installed or run)

Last commit date is taken from GitHub `pushed_at`, a proxy for the last push.

| Repo | Licence | Last push | Stars | Language | Maintainer |
|---|---|---|---|---|---|
| github.com/esa/AnomalyMatch | ESA-PL Permissive Type 3 v2.4 (GitHub shows "Other") | 2026-11-25 | 23 | Python | esa (organisation) |
| github.com/mwalmsley/zoobot | GPL-3.0 (API); README states none | 2025-10-26 | 135 | Jupyter Notebook | mwalmsley (user; Galaxy Zoo and Euclid author) |
| github.com/mwalmsley/bulk-euclid-cutouts | none (licence field null) | 2025-09-22 | 16 | Jupyter Notebook | mwalmsley |
| github.com/JohannesBuchner/nway | AGPL-3.0 or later (GitHub shows NOASSERTION) | 2026-12-04 | 79 | Python | J. Buchner (MPE, well-known) |
| github.com/snad-space/coniferest (PineForest) | MIT | 2026-12-16 | 18 | Python | snad-space (organisation) |
| github.com/MichelleLochner/astronomaly | BSD-3-Clause | 2026-05-12 | 114 | Python | M. Lochner (user) |
| github.com/astropy/astroquery | BSD-3-Clause | 2026-12-16 | 805 | Python | astropy organisation |
| github.com/deepskies/deeplenstronomy | MIT | 2024-07-16 | 38 | HTML (Python package) | deepskies (organisation) |
| astropy.stats.funcs.poisson_conf_interval (in astropy/astropy) | BSD-3-Clause (astropy) | file exists (62 kB) | n/a | Python | astropy |

Details:

- **AnomalyMatch** (paper arXiv:2505.03509, link taken from its data availability statement). FixMatch semi-supervised learning with EfficientNet models (via timm) plus an active-learning GUI (anomaly_match_ui), runs on ESA Datalabs, Euclid catalogue demo in README; labels as CSV id,label (normal, anomaly); Cutana catalogues (SourceID, fits_file_paths for bands) or image folders. Derived from the PyTorch FixMatch code LeeDoYup/FixMatch-pytorch. Root files: environment.yml, pyproject.toml, StarterNotebook.ipynb, folders anomaly_match, anomaly_match_ui, docs, paper_scripts, resources, scripts, subprocess_scripts, tests; no binaries or shell scripts at the root (the contents of scripts, subprocess_scripts and .github were not listed). Paper reproduction scripts only work with release v1.3.2. README warns that reordering the `fits_file_paths` silently runs predictions on the wrong bands. Nothing suspicious found; the ESA-PL licence requires keeping licence notices and a CHANGELOG of modifications, and allows commercial reuse without copyleft. Adaptable for: a semi-supervised cross-check of our CNN (few labels, active learning) and for finding twin-ring systems in cutouts; training on real Euclid images; not an injection tool. Pretrained weights are not distributed (ImageNet backbone only).
- **Zoobot**. Pretrained galaxy-morphology encoders (ConvNeXt, EfficientNetV2, MaxViT, greyscale encoders from v2.0.1) on HuggingFace, PyTorch (TensorFlow deprecated); fine-tuning workflow: CSV with labels plus file paths, CatalogDataModule, FinetuneableZoobotClassifier, finetune.get_trainer, predict_on_catalog. Install: clone then `pip install -e "zoobot[pytorch]"`. It is used inside the Euclid pipeline (OU-MER morphology catalogue) but the Euclid-specific weights are described as internal. Licence conflict: the GitHub API says GPL-3.0, the README text fetched states no licence; verify the LICENSE file before reuse (GPL-3.0 would apply to derivatives we distribute). Adaptable for: fine-tuning a CNN for twin-ring versus hard negatives with planted positives; strongest candidate for CNN training.
- **bulk-euclid-cutouts**. Two pipelines on ESA Datalabs ("Euclid-EC" environment): mer_catalog_targets (JPG cutouts for bright or extended MER sources, made for Galaxy Zoo Euclid) and external_targets (FITS cutouts, with flux, PSF, RMS, background, for a coordinate list; made for strong lensing). Reads MER catalogues and tiles from the Datalabs /data mount, configured by YAML (base_dir, name); the README tells users to clone with a GitHub personal access token (it says the repository is private, although the API now shows it public: UNVERIFIED which). No licence. README says the author is leaving academia and invites a successor; support is promised only until DR1. Flags: no licence (do not copy code; usage terms undefined); needs a Datalabs account in the Euclid-EC environment (ESA Datalabs is "Public Moderated Beta", by request); `pip install -e .` plus an unspecified conda environment "euclid-tools". Adaptable for: making FITS cutouts of our candidate coordinates with PSF and RMS planes for injection tests (the external_targets pipeline is exactly that), subject to a licence and a Datalabs account; otherwise re-implement against astroquery.
- **nway**. Bayesian multi-catalogue cross-matching with positional uncertainties, priors (magnitude, colour) and optional HEALPix source-density maps; outputs match probabilities and no-match probability; `pip install nway` (needs numpy, scipy, matplotlib, astropy, tqdm, joblib, healpy, pandas). Used for Euclid Q1 X-ray counterparts (Roster et al.). Licence is AGPL-3.0-or-later per the licence file notice; copyleft, including for network use, so link only via the command line or keep our own code separate and credit; do not copy into a closed pipeline. Last push 2026-12-04. Adaptable for: X-ray (Chandra, eROSITA) and radio (LOFAR, VLA) counterpart matching; with the limitation that pair resolution below the catalogue's positional error cannot be done.
- **coniferest (PineForest)**. Isolation forest, plus PineForest (tree-filtering active anomaly detection), MIT, Python; used in the Sreejith and Nichol Euclid study (best merger recovery). Adaptable for: ranking candidates from embedding vectors with a few labels.
- **Astronomaly**. Anomaly-detection framework with a labelling GUI (BSD-3). Weakest performer in the Euclid test above; usable as a baseline.
- **astroquery.esa.euclid**. Documented access route to the ESA Euclid archive (ADQL and cutouts) for Q1 and DR1; BSD-3-Clause; very active (last push 2026-12-16). Adaptable for: Euclid data access without Datalabs.
- **deeplenstronomy** (Morgan et al. 2021 JOSS, arXiv:2102.02830). YAML-driven strong-lens image simulation built on lenstronomy, can use real survey images as backgrounds; MIT; last push 2024-07-16 (older). Adaptable for: injection of simulated lens-like objects into real images; not for rings, so we would need our own ring/nuclei model (as we already do).
- **astropy poisson_conf_interval** (`astropy.stats.poisson_conf_interval(0, interval="frequentist-confidence", confidence_level=0.95)` gives the Gehrels-type upper limit; the usual 95% one-sided limit for 0 events is 2.996, from -ln 0.05 for the exact Poisson case; for the Gehrels approximation the n = 0 value should be checked, UNVERIFIED). Adaptable for: the final upper limit (no new code needed).

Not found: public code for the Euclid Q1 lens finders (five networks), for La Marca et al., Fabricius et al. or Guerrette et al.; no repository named for the Mezcua dual-AGN work. Space Warps code and Sandoval et al. code: not searched successfully (UNVERIFIED).

Suspicion check: no unknown maintainers, obfuscated code or install scripts seen in the root listings of AnomalyMatch and bulk-euclid-cutouts; sub-directory contents (scripts, subprocess_scripts, .github, data/) were not inspected. The only red flags are missing or conflicting licences (bulk-euclid-cutouts none; Zoobot API versus README; nway AGPL; AnomalyMatch listed as "Other" on GitHub but ESA-PL in the licence file).

## Round 3 (2026-12-16)

### R3.1 Euclid MER catalogue: deblending, close pairs, flags, detection limits (Romelli et al., arXiv:2503.15305v5, about 200,000 of 207,000 characters of the HTML read in chunks; Explanatory Supplement pages for DR1)

VERIFIED numbers from the paper:
- Detection (Sect. 4.2, Table 1): run separately on the VIS mosaic and a NIR (Y, J, H) stack, then merged (Sect. 4.4). VIS: segmentation filter FWHM 2.4 pix, detection threshold 0.9, minimum area 10 pix, core threshold 1.3, core minimum area 10 pix. NIR: 5.0 pix filter, thresholds 0.4 and 0.55, minimum area 10. Parameters calibrated on simulations to give a false-detection rate below 1%. A higher "core" threshold is applied to stop the outskirts of large galaxies being split into false objects. In the example cutout, 141 VIS and 31 NIR-only detections (about 20% NIR-detected).
- Deblending (Sect. 4.3): ASTErIsM framework, DBSCAN to identify sources and a modified DENCLUE for separating overlapping ones; the two tuned parameters set the typical scale of blended sources and the convergence criterion for the source centres; tuned on the True Universe simulation to minimise over- and under-deblended sources against a ground-truth segmentation map. No numerical deblending completeness, no fraction of blended sources, no minimum separation is given. Known failures (Fig. 5): spiral arms over-deblended, bright-star spikes distort segmentation.
- Resolution (Sect. 4.4, Table 2): VIS 0.1 arcsec pixels (NIR 0.3 arcsec), VIS PSF FWHM about 0.2 arcsec (median 0.203); the paper says the higher VIS resolution gives "much better results for detection and deblending" than NIR. Close VIS-NIR pairs: red NIR-only sources next to VIS objects may be lost in merging (Sect. 4.4: the merging "may disfavour very interesting sources"); artificial blends are flagged in PARENT_VISNIR.
- Close pairs (Sect. 5): source separations can be under 3 arcsec, smaller than the PSF stamps, so PSF stamps are built in three passes; over 80% of sources have their own stamp; the rest use the nearest. Nothing in the paper quantifies completeness at 0.5-2 arcsec separation (UNVERIFIED that it is absent from the 7,000 unread characters at the very end; the table of contents shows the sections on depth, 9.2, and detection, 9.3, give figures only for one tile, 102021017).
- Spurious sources (Sect. 8.2): random forest with 26 input features trained on 430,000 sources matched to True Universe. Threshold 50% on SPURIOUS_PROB flags up to 90% of true spurious sources and 0.13% of real galaxies and stars; threshold 75% flags 80% of spurious sources and 0.04% of real ones. The DR1 IRSA tutorial calls 0.5 "too aggressive" and advises spurious_prob > 0.7.
- Depth (Sect. 9.2): depths are in 2 arcsec apertures and given only as a figure (Fig. 13) for tile 102021017; no numbers in the text; "other tiles very similar", "not very accurate and absolute values". Survey target I_E = 24.5 mag (10 sigma, extended source) for the Wide Survey. VIS noise per pixel: not in the paper. (UNVERIFIED from my memory, not from a source read here: the Euclid mission papers quote a 5 sigma point-source VIS depth of about 26.2 AB.)
- Quality flags: DET_QUALITY_FLAG bits 1-4 are used in the point-like flag; bright-star mask membership occupies two separate bits; bit numbers not given in the paper. From Q1 AGN and merger papers (search snippets, PARTIAL): values 0, 2 and 512 mean no problem, blended with neighbours, inside an extended object's area, and one analysis used DET_QUALITY_FLAG < 4 to remove bad pixels, saturation, border proximity, star masks, extended-object areas and "deblending omissions"; two Q1 papers use incompatible cuts, so choose and state ours.
- DEBLENDED_FLAG (source comes from a blended parent) and PARENT_VISNIR (artificial VIS-NIR blend) exist (Sect. 4.4, earlier chunk); DR1 release note 15.3.7 (VERIFIED, Explanatory Supplement) says about 1e-5 of DR1 sources are duplicates from tile borders, decided by the position of the parent cluster before deblending; the proposed fix removes duplicates with DEBLENDED_FLAG = 1 in at least one tile; duplicates with DEBLENDED_FLAG = 0 in both tiles are hard to remove.
- Photometry (Sect. 6): Kron aperture with semi-major axis 2.5 x R_Kron; mean photometric offsets in EDF-South (APHOT vs Gaia; non-saturated, I_E < 19.5): I_E -0.0688 +/- 0.0029, Y_E -0.0202, J_E -0.0306, H_E -0.0078 mag.
- Morphology (Sect. 7): CAS parameters for I_E-detected sources; visual morphology only for I_E < 20.5 or segmentation area > 1200 pixels (about 1% of the catalogue). Star/galaxy: POINT_LIKE_PROB > 0.96 for I_E < 17, biased to purity.
- Q1 validation tests of close pairs or injections by the MER team: none found in the paper or the Q1 and DR1 documentation pages reached.
Use for us: (1) the true separation limit is set by the deblender, not the PSF: a 1.2 arcsec pair with two rings may be one parent; we must count pairs from the MER catalogue after the SPURIOUS_PROB (> 0.7) and DET_QUALITY_FLAG cuts and also look at sources with DEBLENDED_FLAG = 1 and PARENT_VISNIR; (2) there is no external completeness number to quote; we measure ours with injections through the same SExtractor++ configuration (VIS threshold 0.9, min area 10, core 1.3) or against deeper HST/JWST positions. A pipeline that cannot re-run MER on injected images can at least be run on a reduced re-detection with the published parameters (Table 1).

### R3.2 Unread JWST ring papers and citations of the two discovery papers

- **Nestor Shachar et al. 2025, "A large-scale ring galaxy at z = 2.2 revealed by JWST/NIRCam: kinematic observations and analytical modelling", arXiv:2503.00839 (VERIFIED, abstract).** zC406690: clumpy ring from rest-UV to NIR, ordered rotation, on the main sequence; ring mass 2e10 Msun, radius 4.6 kpc, undetected bulge 8e10 Msun; molecular gas 7.1e10 Msun, dust 3e8 Msun; ALMA needed to confirm. A single ring, not a collision-ring study. Use for us: nothing for detection; shows that large single rings at z about 2 look like collisional rings, i.e. ring hard negatives.
- **Khoram, Belli, Nipoti et al. 2025, "Death by Impact: Evidence for Merger-Driven Quenching in a Collisional Ring Galaxy at Cosmic Noon", arXiv:2509.12308 (VERIFIED, abstract).** UDS field, z = 1.61: host with collisional ring (about 20 kpc diameter) and X-ray AGN, plus the "Bullet" galaxy about 8 kpc away in projection; masses 10^11.4 and 10^11.2 Msun; ring expansion 127 (+72/-29) km/s, collision 47-96 Myr ago. HST/JWST imaging plus Keck/MOSFIRE. No rate or density; discovery route not described. Use for us: a second z > 1 ring collision with an AGN, the same pair separation scale as the Infinity galaxy (8 kpc), ring diameter 20 kpc (larger than the Infinity rings), and the ring phase 47-96 Myr; fixes the plausible range of ring diameters for injections (8 to 20 kpc).
- **Li et al. 2026**: this is the published or v2 version of the Cosmic Owl paper (arXiv:2506.10058v2, Feb 2026), by the reading of the way the PEARLS paper cites "Li et al. 2026"; not a separate paper (UNVERIFIED).
- **Citation searches**: Semantic Scholar returned HTTP 429, NASA ADS needs a token, and an INSPIRE reference query returned unrelated high-energy papers (unusable, ignore). An arXiv API query for abstracts containing "Infinity galaxy" or "Cosmic Owl" returned only the Cosmic Owl paper and Schleicher et al. 2026 (arXiv:2603.24550, massive star clusters as birthplaces of intermediate-mass black holes; cites the Infinity galaxy as a gas-dominated direct-formation example; no search). An arXiv query for collisional rings with JWST or Euclid returned five papers: Vizgan 2026 (z = 4.01), Perna 2025 (z = 3.08), Khoram 2025 (z = 1.61), the Infinity galaxy and the Cosmic Owl. None of them searches for twin rings or reports a rate. This only covers abstract text, so a search that cites the Infinity paper without naming it in the abstract would be missed; check ADS citation lists by hand.
- **Verdict**: as far as these searches show, nobody has searched for twin rings or Infinity analogues, and nobody has published a rate. Confidence: moderate (abstract-level searches only).

### R3.3 Public tables (URLs and licences)

- **Euclid Q1 strong-lens candidates and Discovery Engine data**: https://zenodo.org/records/15025832 (DOI 10.5281/zenodo.15025832, version 0.0.3, licence CC-BY-4.0). Files: q1_discovery_engine_lens_catalog.csv (422 kB), modelling CSVs (five files), plus lens.zip (3.05 GB), unsuccess.zip (316 MB), group.zip (255 MB), recenter.zip (56 MB; image archives). The strong_lens_candidates.csv lists three subsets: discovery_engine, gz_euclid, q1_serendipitous. VERIFIED from the Zenodo API. Older record 15003117 is a placeholder.
- **Euclid Q1 visual morphology catalogue (Walmsley et al.)**: https://zenodo.org/records/15106473 (DOI 10.5281/zenodo.15106473, version 3, CC-BY-4.0): morphology_catalogue.parquet (97 MB) and CSV (601 MB), PCA representations (40 and 100 components), useful_physical_measurements.parquet, JPG cutouts (3.7-3.8 GB tar files); also an interactive visualiser at euclid.streamlit.app. VERIFIED from the Zenodo API. Note: the DOI quoted earlier by the arXiv page (10.5281/zenodo.15002907) points to an older record; use this one.
- **Q1 lens non-lens training set (about 100,000 classified non-lenses; 40,000 random Q1 objects plus 78,214 ML false positives; 1,548 Q1 lens training images; test set 110 lenses and 30,000 non-lenses)**: described in arXiv:2512.05899; no Zenodo or GitHub link found in the 200,000 characters read (last 11,577 characters not read). Pre-Q1 non-lens set of 5,000 (about 60 ring galaxies, 250 mergers, 2,300 spirals, 2,700 LRGs). Not found as a download; ask the authors. (The Q1 ML paper's text I saw says ring galaxies are a "common false-positive" class.)
- **Guerrette et al. Q1 ring table (arXiv:2610.34049)**: Table 1 is stated to be "available electronically"; I could not find it on CDS, Zenodo or the A&A page (search found nothing). The matched MER source ID and J2000 coordinates are columns. Licence: the arXiv listing metadata says CC BY-NC-SA 4.0 for the paper (from the PDF metadata; UNVERIFIED for the table). Action: email the authors or fetch the A&A electronic table.
- **Sreejith and Nichol ring list (arXiv:2609.36096)**: no data-availability statement, no repository, no URL for the 202 rings or 7 collisional rings in the full text; the only code link is github.com/mwalmsley/bulk-euclid-cutouts (cutouts). Euclid object IDs appear only in figure panels. Action: email the authors.
- **Fabricius et al. secondary nuclei (arXiv:2511.02988)**: the full catalogue "will be made available in electronic form"; no repository named on the arXiv page or in the text read. Action: ask the authors (lead author M. Fabricius).
- **Euclid Q1 data release itself**: DOI 10.57780/esa-2853f3b (ESA archive, public); the IRSA mirror carries the Q1 catalogues (MER DOI 10.26131/IRSA602, PHZ DOI 10.26131/IRSA604, from the Guerrette data-availability statement).
- **Madore et al. 2009 catalogue (127 collisional rings)**: published with ApJS 181, 572 (table in the journal and likely VizieR; URL not verified).

### R3.4 Completeness for a rare-object search with no positive training set beyond one object

The three most useful methods found, with sources:
1. **Inject simulated positives into real survey cutouts and measure the end-to-end recovery (network plus catalogue plus human vetting), as a function of the object parameters.** Euclid Q1 Discovery Engine (arXiv:2503.15324): simulated lenses painted into real images are shown to experts and volunteers; recovery is measured versus Einstein radius and signal-to-noise (down to 0.5 arcsec, the smallest simulated). The Q1 mass-to-light paper (arXiv:2611.00224, search summary, UNVERIFIED in detail) multiplies CNN and visual-selection completeness steps to get 64%. Lens-finding challenge (Metcalf et al. 2019, A&A 625, A119): simulated lenses on real KiDS images; found that rare "abnormal" classes (rings, tidal tails) were the hardest because they were poorly represented in the simulations. Caveat from "From simulations to sky" (arXiv:2512.05899): injected-only completeness (92%) overestimates real-data completeness (50%), so report it as an upper bound.
2. **Hold-out real positives and expected-yield extrapolation (rank-based recall).** Q1 ML lens papers: with real lenses (110 reserved) and 30,000 random non-lenses, they compute the true positive rate against the false positive rate and scale the Q1 false-positive rate to DR1 and the Wide Survey to forecast inspections and yield (about 25% recovery at 500,000 inspections for DR1; Q1 paper arXiv:2512.05899); Lines et al. (arXiv:2503.15326) report how many of the final expert sample land in the top N of the model ranking (224 of 250 grade A in the top 20,000 for Zoobot). With one real object, the Infinity galaxy rendered at Euclid resolution (from JWST or HST COSMOS-Web images degraded to VIS pixel scale and PSF) could serve as the single real positive for a recall check; this is our own suggestion, not found in the literature.
3. **Capture-recapture / overlap of independent selectors.** Lincoln-Petersen with Chapman correction: N = N1 x N2 / N12 (Chapman form avoids divergence at small counts), unbiased only for a closed population, independent lists and equal catchability; rough if overlap below about 10 and undefined at zero overlap; biased low when detectability is heterogeneous (Cuthbert et al., "From Blackbirds to Black Holes", arXiv:1701.03801, the time-domain application; also Estimating Omissions from Searches, arXiv:1205.1150, UNVERIFIED which authors; note it flags substantial errors in published uses). Not useful with zero detections, but useful if the CNN, an anomaly-detection method (AnomalyMatch, PineForest) and an independent catalogue-pair-and-flags selector each recover different known single rings or lenses.
Supporting: synthetic anomalies are routinely used when real ones are scarce (radio-galaxy anomaly benchmark in the search results, UNVERIFIED which arXiv id); the PTF streak-detection paper (arXiv:1609.08018) separates detector and classifier completeness using injected streaks. No literature found that converts one known example plus a recovery fraction into a rate; the standard approach is the Poisson 95% limit divided by (area x completeness).

### R3.5 Euclid DR1 data model: what we can query (IRSA tutorials, VERIFIED unless marked)

- **MER tables (IRSA names)**: `euclid_dr1_mer_catalogue_wide_survey` (Wide Survey, tile IDs starting 102), `euclid_dr1_mer_catalogue_deep_survey` (Deep Survey, tile IDs starting 101), `euclid_dr1_mer_catalogue_wide_mode` (other wide-tiled fields), `euclid_dr1_mer_catalogue_deep_mode` (COSMOS, CDFS and AEGIS) plus `euclid_dr1_mer_catalogue_deep_survey_photometry` and `..._deep_mode_photometry` joined on `object_id`. Each table has 480 columns (the Q1 catalogues had more than 3,200 columns across products per the MER paper, so the two statements are about different things). In the ESA archive the equivalent names look like `catalogue.mer_catalogue`; the ESA TAP server and astroquery use these (PARTIAL; the exact ESA DR1 schema names should be read from the TAP tables list).
- **Columns confirmed on the IRSA MER tutorial**: `object_id`, `ra`, `dec`, `tileid`, `vis_det`, `flux_detection_total`, `fwhm`, `point_like_flag`, `point_like_prob`, `spurious_prob`, `spurious_flag`, `det_quality_flag`, `flag_vis`, `flag_y`, `flag_j`, `flag_h`, template-fitting fluxes (`flux_y_templfit`, `flux_j_templfit`, `flux_h_templfit`, `flux_vis_to_y_templfit`, etc.), aperture fluxes (`flux_vis_nfwhm_aper` family; the page says aperture columns follow the pattern `flux_X_nfwhm_aper`). NOT confirmed in DR1 documentation I could read: `flux_vis_psf` (used in the Q1 IRSA tutorial as `flux_vis_psf`, per a search snippet), `flux_vis_1fwhm_aper`, `flux_vis_sersic`, `deblended_flag`, `parent_visnir`, `mu_max`, ellipticity, semi-major axis, Kron radius and segmentation area (the Q1 MER paper uses all of these concepts and the Fabricius paper uses a segmentation area and Kron radius, so they exist at least in Q1; whether they carry the same names in DR1 needs a look at the table's column metadata). Morphology is in a separate table that joins on object_id (`mer_morphology` in Q1; DR1 name UNVERIFIED).
- **PHZ tables (IRSA DR1 tutorial)**: `euclid_dr1_phz_photo_z_wide`, `euclid_dr1_phz_photo_z_deep_survey`, `euclid_dr1_phz_classification_wide`, `euclid_dr1_phz_classification_deep_survey`; no coordinates; join on `object_id`. Columns: `phz_median`, intervals `phz_70_int_1/2`, `phz_90_int_1/2`, `phz_95_int_1/2`, `phz_mode_1`, `phz_mode_2`, `phz_flags` (0 means good; 1 means no close neighbour in the reference sample), `phz_classification` (1 star, 2 galaxy, 3 both, 4 QSO, 8 globular cluster; DR1 only classifies stars and galaxies). Stellar mass: no column named on the page; refer to Enia et al. 2026 (galaxy physical properties).
- **Prefilter to z = 0.6-1.8 (tutorial-style query)**: positive unified fluxes in VIS, Y, J and H; `phz_classification = 2`; `phz_flags = 0`; `(phz_90_int_2 - phz_90_int_1) / (1 + phz_median) < 0.20`; `phz_median` between 0.6 and 1.8. The tutorial uses 0.85 to 1.85 as its range. Warning on the page: "the photometric redshift PDFs of the deep fields are too narrow in DR1"; only 63% of spectroscopic redshifts fell inside the 90% interval in the tutorial sample. For pairs, a z cut on each member is unreliable if the pair is blended (a merged parent has one photo-z); apply it to the pair as a whole and keep sources with no photo-z for visual review.
- **MER quality-cut advice on the tutorial page**: `spurious_prob > 0.7` rather than the 0.5 behind `spurious_flag`; check `flag_vis` and `det_quality_flag` for the science case, since non-zero values are not automatically unusable; require positive `flux_detection_total`; do not mix DR1 and Q1 fluxes; NIR calibration offsets of a few to about 13% against Gaia, so use colours not absolute NIR magnitudes; for deep tables search radii of about 0.05 deg because of source density.
- **Sizes**: DR1 about 1,900 deg2 for imaging and spectroscopy, about 53 deg2 Euclid Deep Survey (tutorial text; the DR1 papers give 65.2 deg2 for N, F and S and 77 in the abstract the gap is probably full footprint versus maximum-depth core, my reading, see DR1_DEEP_AREA.md); row counts of the wide table not given.
- **Where to read the full schema**: the Explanatory Supplement chapters Ch9.S2 (MER data products), Ch10.S2 (PHZ), Ch15.S3 (MER release notes), Ch16 (Science Archive) at https://euclid.esac.esa.int/dr/dr1/expsup/, and the DPDD data-product cards linked from them (not opened).

## Open items for round 4

- Read the last 7,000 characters of the MER paper and the Explanatory Supplement Ch9.S3-S4 cookbooks and Ch15.S3 release notes for any close-pair statement; read DR1 DPDD cards for exact MER and PHZ column names (flux_vis_psf, segmentation area, Kron radius, ellipticity, deblended_flag); check whether `mer_morphology` exists in DR1.
- Obtain the electronic tables by email: Guerrette (rings), Fabricius (secondary nuclei), Sreejith and Nichol (rings), Lines et al. (Q1 non-lens set); Zoobot licence file; bulk-euclid-cutouts sub-folders.
- Elagali 2018 full text (ring number densities, double rings); Appleton and Struck-Marcell 1996; Madore 2009 tables (double-ring count) via VizieR.
- ADS citation lists for 2506.15618 and 2506.10058 by hand (token or web interface).
- Metcalf et al. 2019 (lens finding challenge) read for how rare classes were scored; Cuthbert/Lincoln-Petersen paper authors confirmed.
- Hard-negative mining: nothing specific to Euclid found beyond adding ML false positives (arXiv:2512.05899); look for ring-versus-lens discrimination papers.

- Obtain the electronic tables: Guerrette Table 1 (170 rings), Fabricius full catalogue, Sreejith and Nichol ring list, the Q1 lens-paper labelled non-lens set.
- Read the MER paper's completeness section and the Q1 Explanatory Supplement for blends and DET_QUALITY_FLAG definitions; look for any injection or True Universe test of close pairs.
- DR1: confirm licence and whether MER catalogue and VIS cutouts are anonymously queryable; find table names.
- Read Elagali et al. 2018 for ring number densities and double-ring counts; read Appleton and Struck-Marcell 1996 and Few and Madore 1986 directly.
- JWST ring papers: Nestor Shachar 2025, Li 2026, Khoram 2026.
- ADS citation search of 2506.15618 and 2506.10058 for analogue searches.
- Verify Zoobot licence file; read bulk-euclid-cutouts sub-directories if we plan to reuse.

- Read MER paper sections 4.2-4.4 and 9 for close-pair behaviour; look for Euclid Q1 Explanatory Supplement notes on blends; search for MER completeness tests in the Euclid lens or merger papers (blended sources near the lens).
- Fetch the polar-structure paper's ring table (2610.34049) and the DR1 ECLIPSE appendix of ring-like objects.
- Get double-ring statistics (Buta tables; Madore table; hydrodynamic simulations of head-on collisions, Mapelli, Elagali, Smith).
- Strong-lens injection/completeness methods (Euclid Q1 lens papers); hard-negative mining papers outside astronomy for the training-trick section.
- JWST/HST COSMOS-Web morphological searches for rings and twin rings (COSMOS-Web morphology catalogues); recovery test of the Infinity galaxy.
- ADS citation search of 2506.15618 and 2506.10058 for any analogue search or rate.

## Round 4 (2026-12-16): MER completeness for close pairs, injection-recovery methods, code

Method of this round: web search snippets, arXiv abstract and HTML pages, GitHub API and raw LICENSE files. Nothing was cloned, installed or run. Entries already in rounds 1-3 (MER paper details, JAISP abstract, nway, deeplenstronomy, bulk-euclid-cutouts, AnomalyMatch) are not repeated; only new facts are added.

### R4.1 Is there a published MER completeness versus pair separation?

Short answer: no, as far as I could find. I searched for close-pair, blend and injection tests in the MER paper (already read in round 3), the Q1 and DR1 documentation pages reached, and Euclid papers that use the MER catalogue as a reference. Nothing gives completeness as a function of separation at 0.3-2 arcsec. Confidence moderate: I read abstracts, HTML excerpts and search summaries, not every section of every Euclid paper (the Explanatory Supplement Ch9.S3-S4 cookbooks were still not opened).

What does exist, all indirect:
- **Euclid preparation LXXIX, mock low-surface-brightness dwarfs (arXiv:2509.13163, A&A 2025, doi 10.1051/0004-6361/202556133; first 200,000 of about 220,000 characters of the arXiv HTML read).** The closest thing to an end-to-end Euclid injection test. Mock dwarfs (round Sersic n = 0.8, with and without a King nucleus) are made with GalSim, convolved with the VIS PSF, and added to calibrated VIS single exposures; the MER pipeline is then re-run and the injected objects are searched for in the final MER catalogue. About 800 objects over four distances (100 per distance per set, about 200 per distance with nuclei). No other dwarf is injected within a square of 9-42 effective radii. Matching uses a search radius of typically one effective radius. Completeness before correcting for contaminants: 91% for surface brightness 21-24 and 54% for 24-28 mag/arcsec2; after removing background contaminants, 86% and 38%. Blending is discussed qualitatively: a dwarf can be split into several MER sources (recoverable only if they share a parent ID), and a dwarf near a bright extended object can be masked with it. The authors say the simulations are idealised, ignore crowding, and apply mainly to isolated dwarfs. They built a Python tool called LSBSim on GalSim; whether it is public is not stated in the text read (UNVERIFIED). Whether injection positions avoid existing real sources is not stated (UNVERIFIED).
  Use for us: the template for our injection test, because it shows the MER pipeline can be re-run on single exposures with injected objects. Copy three things: inject before stacking, remove neighbours of injected objects, and run a control without injections to measure background contaminants at the match position. It also shows MER fragments objects into several sources with different parent IDs, which is the failure we should expect for a ring around a nucleus. But a single run at the Euclid collaboration level on the single-exposure stage is not available to us; whether outside users can re-run MER at all is UNVERIFIED (I expect not). So the practical version is injection into the final mosaic and re-detection with SourceXtractor++ (see R4.3), and then stating that this is not the same as MER.
- **JAISP (arXiv:2611.31204, Hemmati, Helou, Lin, Akeson, Dowell, Faisst, Greene, Shupe).** Abstract only re-read: ten-band model trained on about 0.2 deg2 of ECDFS; source injection extends the point-source limit by about 0.3 mag versus VIS alone. Another search summary says 50% point-source completeness at VIS of about 26.7 and a purity against both injection truth and the MER catalogue, but the abstract page I could read does not describe the injection or any separation-dependent recovery, and no code link was found (the 26.7 figure is UNVERIFIED). Use for us: a second example that real unresolved sources are injected into Euclid VIS data; no pair information.
- **Euclid DR1 COSMOS photometry validation (Gasparetto et al., arXiv:2611.16825).** Compares the three MER photometry methods with COSMOS2025 (JWST-based) fluxes: median offsets mostly within 10% for bright isolated sources. The abstract does not mention deblending or completeness. A search summary says it notes that a positional match does not guarantee a correct deblending, so under- and over-deblended sources survive matching (UNVERIFIED, not read in the text). Use for us: this is a route to an external check. COSMOS is the field where HST and JWST positions exist, so one could compare MER pairs against COSMOS2025 positions at 0.3-2 arcsec; the paper at least tells us which MER columns they used for the match.
- **Q1 dwarf census (arXiv:2503.15335)** and **Q1 secondary-nuclei paper (Fabricius, arXiv:2511.02988)** are already in rounds 1-2: no close-pair completeness.
- **Euclid preparation IV (arXiv:1902.00044), impact of undetected galaxies on shear.** Search summary only: compares strong and weak deblending settings in SExtractor-type detection; strong deblending recovers more faint blends but also picks up star-forming regions as galaxies, weak deblending misses faint satellites. Use for us: the same trade-off (over-deblending against missed companions) applies to rings; but this is a pre-launch simulation paper about shear, not a MER measurement. UNVERIFIED in detail.

Conclusion for the paper: the completeness for a 1.2 arcsec double-ring system in MER cannot be quoted from the literature; it must be our own number, with the caveat that our re-detection is not the official MER run.

### R4.2 Injection-recovery methods for blends that we can copy

All of these are method references; none is Euclid close-pair specific unless stated.

- **Huang et al. 2018, "Characterization and photometric performance of the HSC Software Pipeline" (SynPipe), PASJ 70, S6, arXiv:1705.01599.** Injects synthetic stars and galaxies into single-visit images, so they go through the same stacking, detection, deblending and measurement as real sources. Reports that blending (blendedness above 0.05) degrades PSF and cModel photometry, and forced PSF photometry of highly blended stars is too bright by about 0.1-0.2 mag. The HSC shear catalogue paper (arXiv:1705.06745) uses the same injected sources to class galaxies as cleanly recovered or as unrecognised blends, when the pipeline could not separate them from a real neighbour (from a search summary, UNVERIFIED in the text). Use for us: the cleanest published example of measuring the unrecognised-blend fraction as a function of blendedness, which is the quantity we need for pairs. Full paper not read for separation-binned results (UNVERIFIED that it has any).
- **GLACiAR (Carrasco et al. 2018, arXiv:1805.08985) and GLACiAR2 (Leethochawalit et al. 2022, arXiv:2111.08528).** Inject artificial galaxies into HST images, redo detection, and flag an injected object as blended if its pixels overlap an existing source in the original segmentation map; output is recovery fraction versus input magnitude and redshift. The Hubble Frontier Fields catalogue paper (arXiv:2103.01952) notes the blended fraction is overestimated when sources are placed randomly in a crowded field (search summary, UNVERIFIED in the text). Use for us: a simple operational definition of "lost to blending" (segmentation overlap before and after) that is easy to code ourselves; placement strategy must be stated.
- **VLA-COSMOS 3 GHz (Smolcic et al. 2017, arXiv:1703.09713) and the 2026 LOFAR 144 MHz COSMOS paper (arXiv:2610.18648).** Inject mock sources one at a time into the real map, recover with the same method, report completeness as recovered over injected, binned by flux. The AzTEC COSMOS survey (arXiv:0801.2779) excluded injections within 10 arcsec of a real source (search summary). Use for us: one-at-a-time injection keeps the noise and the neighbour environment of the real image intact, and is the cheap way to avoid injected objects blending with one another. Their binning is by flux, ours must be by separation and flux.
- **PHANGS-JWST mid-IR catalogue (arXiv:2509.16459)** removes fake sources closer than twice the PSF size from the fake-source test because injected sources blend with each other; the authors estimate the 50% completeness limits could be at least 30% higher if overlapping fakes were not removed (search summary, UNVERIFIED in the text). Use for us: do not inject many pairs per frame, or the blending caused by the injection itself pollutes the answer.
- **SKYSURF-IR NIRCam completeness (arXiv:2612.00734)** counts a source as recovered if SExtractor finds it within 6 pixels of the injected position, and notes a looser match can only raise completeness, so the limits are upper limits. **NIRCam Zone of Avoidance paper (arXiv:2510.12488)** injects Sersic galaxies in F444W and gets 80% at 19.5 and 50% at 21 mag in 0.5 mag bins. Use for us: state the matching radius and note that a looser one gives an optimistic completeness. For a pair we need two matches within a tolerance of both nuclei (say 0.15 arcsec, 1.5 VIS pixels; our own choice) and report one-match and two-match recovery separately.
- **Blending ToolKit (Mendoza, Torchylo, Sainrat et al. 2024, arXiv:2409.06986, accepted by the Open Journal of Astrophysics) and DB-Bench (Berres, Merz, Liu, Aubourg, Roucelle and LSST DESC, arXiv:2607.28475, CC-BY paper).** BTK builds blended scenes with GalSim and scores deblenders with precision, recall and F1, a detection efficiency matrix, segmentation IoU and reconstruction metrics (MSE, PSNR, SSIM); it also gives blendedness and SNR; surveys include Euclid VIS and HST COSMOS; wraps SEP, scikit-image peak finding and scarlet; can use real HST COSMOS galaxy profiles. DB-Bench compares SExtractor, scarlet and DeepDISC; finds scarlet best on segmentation and reconstruction, DeepDISC best recall for faint low-SNR sources, SExtractor accurate peaks but poor segmentation, and focuses on unrecognised blends, with performance shown against source separation and brightness (abstract; the specific separation numbers were not read, UNVERIFIED). The BTK paper has no separate separation metric (read via the HTML summary). Use for us: the metric set (recall by blendedness and separation, an efficiency matrix of true versus detected counts) is exactly the table to report; and the "detection efficiency matrix" is a ready way to show how often a pair is returned as 1, 2 or 3 or more sources.
- **Lens-finding challenge (Metcalf et al. 2019) and Euclid Q1 Discovery Engine (arXiv:2503.15324)** are in round 3, R3.4: injected simulated objects shown to the real selection chain. Not repeated.

Method we can copy (my synthesis, not a published recipe): (1) take real Q1 or DR1 VIS cutouts of random sky; (2) inject one planted figure-eight or plain double nucleus at a time, with centres at 0.3, 0.5, 0.8, 1.0, 1.2, 1.6 and 2.0 arcsec and a range of VIS magnitudes, with and without rings; (3) re-run detection and deblending with SourceXtractor++ using the published MER VIS parameters (round 3, R3.1) and also with our own catalogue code; (4) classify each outcome as two sources, merged, shredded into three or more, or lost; (5) report recovery versus separation and magnitude with the matching radius stated; (6) run a no-injection control for chance matches, and keep the injection one per tile area to avoid self-blending. A planted-injection completeness is an upper bound for real data, as shown by the 92% versus 50% gap in arXiv:2512.05899 (round 1).

### R4.3 Code we could adapt (read-only inspection via the GitHub API and raw LICENSE; last push is GitHub `pushed_at`)

| Repo | Licence | Stars | Created | Last push | Maintainer |
|---|---|---|---|---|---|
| github.com/LSSTDESC/BlendingToolKit | MIT | 32 | 2018-07 | 2025-07-29 | LSST DESC (collaboration organisation) |
| github.com/astrorama/SourceXtractorPlusPlus | LGPL-3.0 | 88 | 2017-09 | 2026-12-15 | astrorama (the Euclid SExtractor++ group, UNVERIFIED which institutions) |
| github.com/GalSim-developers/GalSim | BSD-style (two-clause text seen in the LICENSE file; GitHub shows "Other") | 278 | 2012-02 | 2026-12-16 | GalSim developers team |
| github.com/pmelchior/scarlet | MIT | 59 | 2017-05 | 2024-08-14 | P. Melchior, Princeton |
| github.com/pmelchior/scarlet2 | MIT | 32 | 2023-01 | 2026-12-01 | P. Melchior |
| github.com/grantmerz/deepdisc | MIT | 26 | 2022-09 | 2026-10-21 | G. Merz (the old lincc-frameworks address redirects here) |
| github.com/LSSTDESC/descwl-shear-sims | BSD-3-Clause | 14 | 2019-11 | 2026-11-21 | LSST DESC |
| github.com/danielacarrasco/GLACiAR | CC-BY-SA-4.0 | 11 | 2018-05 | 2019-02-10 | D. Carrasco |
| github.com/nleethochawalit/GLACiAR2-master | CC-BY-SA-4.0 | 6 | 2020-04 | 2022-03-21 | N. Leethochawalit |
| github.com/dr-guangtou/hsc_synpipe | GPL-3.0 | 0 | 2017-01 | 2017-09-17 | dr-guangtou (HSC member, UNVERIFIED) |

What each does and whether it fits:
- **BlendingToolKit.** Simulation of blended scenes with GalSim, standardised deblender wrappers, and metrics (see R4.2). Fit: good for the metric code and for a quick benchmark of how SEP or peak finding splits double nuclei before we build our own; it generates synthetic scenes, not injection into real mosaics, so real-image injection must be added by us. 2025-07 last push, small community (32 stars), but from an established collaboration and paper. Installation is a single pip command according to the paper (not tested).
- **SourceXtractor++.** The Euclid detection and measurement engine; MER used a SourceXtractor++-based pipeline per the JAISP summary and round 3 notes (UNVERIFIED that MER's exact configuration is released; the published Table 1 parameters in round 3 are what we can reuse). Python configuration, LGPL-3.0: we may call it and keep our code separate. Fit: re-detection of injected cutouts with the published VIS parameters is the closest public stand-in for MER. Not evaluated: build effort and whether the DENCLUE-based deblender in MER is inside this release (UNVERIFIED).
- **GalSim.** Rendering of Sersic, rings (via sums of profiles or `InterpolatedImage`), PSF convolution and noise; the tool used by LSBSim, BTK and many injection pipelines. Fit: the rendering engine for planted figure-eights with the VIS PSF. Licence is BSD-style; the exact variant (2-clause) should be confirmed from the LICENSE text before we rely on it (the file I saw begins like a BSD licence with redistribution conditions, I read only the first lines).
- **scarlet and scarlet2.** Constrained non-parametric multi-band deblending (scarlet) and the JAX rewrite (scarlet2); used as a deblender in BTK and DB-Bench, which finds scarlet best on segmentation. Fit: optional second opinion on whether a blended parent is two nuclei plus rings; scarlet's last push is 2024-08 (older); heavy to set up, not needed for completeness.
- **DeepDISC.** Detectron2-based detection, instance segmentation and classification, trained on HSC and simulated DECam; transformer models reach median box IoU 0.99 per abstract (arXiv:2307.05826). README requires building scarlet and detectron2 from source. Fit: a possible alternative detector for double-ring objects; costly to set up for what we need, so low priority.
- **descwl-shear-sims.** Simple GalSim-based simulations of shear tests with blended galaxies on LSST-like images. Fit: only as an example of placing sources on a real-like background; not for our goal.
- **GLACiAR and GLACiAR2.** Injection and recovery of galaxies into HST images with a segmentation-overlap blend flag. Both are old (GLACiAR last push 2019, GLACiAR2 2022), low star counts, CC-BY-SA-4.0 (share-alike, awkward for code), and HST-specific; use the idea, not the code. I did not find a GLACiAR maintainer organisation beyond the individual authors.
- **hsc_synpipe.** A GitHub copy of an HSC SynPipe-related tool, GPL-3.0, no stars and last push 2017. I could not confirm it is the official release of SynPipe (UNVERIFIED); the paper's own repository was not found. Use the paper, not this code.
- **LSBSim (Euclid preparation LXXIX).** Public availability not found (UNVERIFIED); no GitHub repository turned up in this round.

Suspicion check: all repos above have a named organisation or a named academic maintainer and an OSI licence, apart from GalSim (GitHub "Other", BSD-style text) and the two CC-BY-SA GLACiAR repos (a content licence, not meant for code). I did not read install scripts or sub-directories of any of them.

### R4.4 What is still unknown after this round

- Whether MER can be re-run by outsiders on single exposures (probably not); whether the exact SourceXtractor++ configuration and DENCLUE deblender settings used for the Q1 and DR1 MER catalogues are public.
- Any published MER completeness versus separation; ask on the Euclid MER contact or in the Explanatory Supplement Ch9.S3-S4 (not opened).
- Whether Huang et al. 2018 or DB-Bench give completeness versus separation figures we can cite as a rough 0.2 arcsec FWHM analogue; HSC is ground-based (about 0.6 arcsec seeing) so their numbers do not transfer.
- COSMOS2025 and its catalogue paper: no completeness or blending section was located in this round.

### R4 summary for us

1. No published MER completeness versus 0.3-2 arcsec separation exists that I could find; we have to measure it ourselves and state that our re-detection is not the official MER run.
2. The Euclid LXXIX dwarf paper (arXiv:2509.13163) is the best Euclid-specific injection template: GalSim, VIS PSF, injection into single exposures, MER re-run, a no-injection control, and a stated matching radius; it also documents MER splitting objects into several sources.
3. For the pair test: inject one planted double nucleus (with and without rings) at 0.3-2 arcsec into real cutouts, count outcomes as two, merged, shredded or lost, and report per separation and magnitude; HSC SynPipe and DB-Bench show unrecognised-blend fraction against blendedness and separation as the standard output.
4. Reusable code with clean licences: GalSim (rendering), BlendingToolKit (MIT, metrics and efficiency matrix), SourceXtractor++ (LGPL, call only) for re-detection with the published VIS parameters; skip GLACiAR (old, CC-BY-SA) and treat DeepDISC and scarlet as optional.
5. Report planted-injection completeness as an upper bound (real-data completeness was far lower in arXiv:2512.05899), keep one injection per frame, and quote the matching radius, since looser matching inflates completeness.

## Round 5 (2026-12-16): citations, simulations and rates, AGN in rings, README list

Method of this round: arXiv abstract pages, Crossref and OpenAlex API records, and web search summaries. I read abstracts and metadata, and one arXiv HTML text (Elagali 2018, first 100,000 of about 122,000 characters, through a summariser). Nothing was run or installed. Anything not read at the source is marked UNVERIFIED. Items already in rounds 1-4 are only mentioned where something new was found.

### R5.1 Who cites the Infinity galaxy and the Cosmic Owl, and is there any follow-up or analogue?

Route: OpenAlex lists 16 citing works for the Infinity paper (2506.15618) and 8 for the Cosmic Owl paper (2506.10058). NASA ADS needs a token and Semantic Scholar returned HTTP 429, so this is the OpenAlex view only. OpenAlex coverage of recent arXiv papers is incomplete, so an ADS check by hand is still needed before submission (UNVERIFIED completeness).

What I could see, 8 of the 16 for the Infinity paper plus the page of 8 more, plus all 8 for the Owl:
- Little red dot and direct-collapse theory: Zwick et al. 2026 (ApJ, doi 10.3847/1538-4357/ae4d47), two further little red dot papers (ApJ doi 10.3847/1538-4357/ae7710 and ae200e), Aggarwal et al. 2026 (JCAP, decaying dark matter seeds), Mestichelli et al. 2026 (A&A, intermediate-mass black holes in first star clusters), Rantala et al. 2026 (MNRAS, FROST-CLUSTERS III), Schleicher et al. 2026 (A&A, arXiv:2603.24550, already in round 3), and a Renaissance-simulation seed-halo paper (ApJ, doi 10.3847/1538-4357/ae64fa). None of these looks at the morphology or searches for similar systems (judged from titles only; UNVERIFIED).
- van Dokkum et al. 2026, "JWST Confirmation of a Runaway Supermassive Black Hole via Its Supersonic Bow Shock", ApJL (doi 10.3847/2041-8213/ae3d0e). It cites both Infinity and Owl papers. A different object (a runaway black hole); title only, not read.
- "Spectroscopic confirmation of dual and offset quasars from the Subaru HSC-SSP program", MNRAS 2026 (doi 10.1093/mnras/stag411). Cites both. Dual-quasar context at wider separations; not read (UNVERIFIED which separations).
- Perna et al. 2026, A&A 713, A86 (doi 10.1051/0004-6361/202659562), the published version of the z = 3.08 GA-NIFS ring paper (arXiv:2512.14874). Cites the Owl paper. The A&A title is "...highest-redshift ring galaxy possibly resulting from a head-on collision".
- Vizgan et al. 2026, ApJ (doi 10.3847/1538-4357/ae7103; round 1 has arXiv:2603.11575). Cites the Owl paper.
- Khoram et al. 2026, ApJ 998 (doi 10.3847/1538-4357/ae23d0), published version of arXiv:2509.12308 (z = 1.61). Not seen in the OpenAlex lists above; whether it cites the Owl paper is UNVERIFIED.
- O'Connor et al. 2026, "SN 2025adpq: A Type Ia supernova in a collisional ring formed during a major galaxy merger", arXiv:2603.15899, Open Journal of Astrophysics (VERIFIED at the arXiv page). z = 0.1540, ring circumference about 70 kpc, "Pika's Halo", supernova about 11.4 kpc in projection from the primary nucleus, old stellar population in the ring. It cites the Owl paper (OpenAlex). No rate, no AGN statement in the abstract. Use for us: a very different regime (low z, huge ring), but it shows rings are now a target for transient science, so a catalogue of Euclid collisional rings has a second use.
- An image-reconstruction machine learning paper (Universe 2026, doi 10.3390/universe12090285) and a few cosmology fringe papers cite the Infinity or Owl papers; not relevant.
- Both discovery papers have been published: Infinity galaxy ApJL 988, L6 (doi 10.3847/2041-8213/addcfe); NIRSpec follow-up ApJL 990, L48 (doi 10.3847/2041-8213/adfb50); Cosmic Owl ApJ 999, 40 (doi 10.3847/1538-4357/ae3c10). VERIFIED from Crossref. The round 1 arXiv-only citations can now carry these.

Follow-up observations: besides the NIRSpec IFU paper (R1), the NASA and Yale press pages say the team also has Chandra and VLA evidence that the black hole is actively growing and that both nuclei host an AGN. Press only, UNVERIFIED beyond the papers. The Owl paper says the twin-ring form needs numerical simulations; the Infinity abstract says the same (needs simulations and spectroscopy). I found no simulation paper for either object in any search this round (also none in round 3). I also found no second Infinity-like object, no Euclid or HST paper with two ringed nuclei, and no search for one.

Verdict: still no analogue, no search and no rate in the literature I could reach. Moderate confidence; abstract and title level only.

Use for us: (1) cite the published versions; (2) say in the paper that, as of December 2026, citation lists show no analogue search; (3) re-run the citation lookup in ADS (cites(arXiv:2506.15618) or cites(arXiv:2506.10058)) the day before posting.

### R5.2 Simulations of head-on collisions: figure-eight, double rings, timescales

What is known from what I read:
- **Fiacconi, Mapelli, Ripamonti, Colpi 2012, "Adaptive mesh refinement simulations of collisional ring galaxies: effects of the interaction geometry", MNRAS 425, 2255 (arXiv:1206.5813; VERIFIED abstract).** Central (axisymmetric) encounters give a circular primary ring followed by smaller secondary rings; off-centre encounters give asymmetric rings with displaced nuclei; star formation is a short burst for central hits and longer for off-centre hits; ring B-V about 0.2 mag bluer than the disc. No lifetime number and no impact-parameter cut-off in the abstract.
- **Mapelli and Mayer 2012, "Ring galaxies from off-centre collisions", MNRAS 420, 1158 (arXiv:1111.0028; VERIFIED abstract).** Empty rings form from off-centre collisions, the target nucleus ends up displaced inside the ring. Not about double rings.
- **Mapelli, Moore et al. 2008, MNRAS (arXiv:0710.5354; abstract VERIFIED; volume UNVERIFIED).** Simulated ring galaxy looks like Cartwheel-type rings about 100-200 Myr after the collision; the ring keeps expanding and fades; after 0.5-1 Gyr the disc is huge and flat.
- **Gerber, Lamb and Balsara 1996** (not read; via a NED review snippet, UNVERIFIED): 3D N-body plus hydro, ring structure versus mass ratio; for equal-mass collisions the classical Lynds and Toomre picture breaks down, and the inner ring only becomes noticeable after about 100 Myr, when the outer one has already diffused.
- **Appleton and James** (via the same NED review; not read): self-consistent models with choices that give double rings in different planes (UNVERIFIED).
- **Struck 2010** (arXiv:0912.4474, round 1) is the analytic route for ring radii.
- **Guo, Wu and Chen 2022, "Collisions of young disc galaxies in the early universe", ApJ, arXiv:2201.01430 (abstract VERIFIED).** A thick, knotty ring forms when gas-rich clumpy discs at z about 2 collide; the paper compares to R5519 at z = 2.19. No rate and no double ring in the abstract. Use for us: high-z rings look clumpier than local ones, so our planted rings should include clumps and not only smooth annuli (our suggestion).

The key gap: none of these papers simulates the Infinity configuration, which is two comparable-mass massive discs, each with a bulge, hitting nearly face-on so that both show a ring at once (the NIRSpec paper's interpretation, R1). In a standard Lynds and Toomre run only the target disc rings, the intruder is a compact companion. A figure-eight needs near-equal mass, face-on discs, and a viewing angle that shows both. I found no published simulation of that case and no statement of how long both rings are visible at once. The only numbers on timing for the Infinity pair are the observed ones: collision about 38 Myr ago (Cosmic Owl, R1) and about 50 Myr (Infinity, R1).

Lifetimes and rates available:
- **Elagali et al. 2018, MNRAS 481, 2951 (arXiv:1807.08251; page numbers from memory, UNVERIFIED; first 100,000 characters read).** In EAGLE (100 cMpc box): 55 ring galaxies, 83% interaction-driven, 17% long-lived barred rings. Lifetime of interaction rings: about 700 Myr for a single drop-through, about 800 Myr at the peak median (z about 0.75), about 1,100 Myr for multiple encounters; barred rings over 2 Gyr. It quotes the observed density from Lavery et al. 2004 as 4.3e-6 Mpc^-3. No number density from EAGLE itself, no mention of double rings or two nuclei in the text read. Evolution with redshift: broad agreement with observations but a moderate mismatch at z about 0.7-0.9, called tentative (small numbers).
- **Smirnov and Reshetnikov 2022, "The luminosity function of ringed galaxies", MNRAS (arXiv:2209.06875, VERIFIED abstract).** This is the paper that round 1 left without authors. Density of ringed galaxies grows as (1+z)^m up to z about 1 with m at least 5. Another search summary says they derive an analytic increase in the volume density of collisional rings with cosmic time, which contradicts the first claim, and that EAGLE finds a roughly constant formation rate; the mixed picture is from a snippet and UNVERIFIED. Use for us: the evolution is not settled, so a rate extrapolation from local to z = 1.14 should use a range, from (1+z)^0 to (1+z)^5 (factor 1 to about 45).
- Wolter talk (Chandra symposium 2024, snippet only, UNVERIFIED): collisional rings are 0.02-0.2% of spirals, and the Madore 2009 figure of 0.01% of all galaxies (R1). UNVERIFIED, from a machine summary: the Madore paper itself gives at least 0.1% in its Sec. 4, so 0.01% looks unsupported there.

How to turn a limit per deg2 into a rate. My own arithmetic, not from a paper; the volumes use a standard flat cosmology with Omega_m = 0.3 and H0 = 70 from memory, so UNVERIFIED, and should be recomputed with astropy before use:
1. Zero finds gives an expected count below 3.0 at 95% (R1, section 5). Divided by area and completeness, N_95 = 3.0 / (A x C) per deg2.
2. Comoving volume per deg2 for 0.9 < z < 1.4 is about 5e6 Mpc^3 (about 8e6 for 0.5 < z < 1.5). With the project limit of 0.5-0.8 per deg2, the 95% limit on the comoving density of visible figure-eights is about 1e-7 to 1.6e-7 Mpc^-3 (0.9 < z < 1.4).
3. Rate per volume = density / visible time. With the observed ring phase of 40-50 Myr (both discovery papers), the formation rate is below about 2e-6 to 4e-6 Mpc^-3 Gyr^-1. If the figure-eight is visible for only 20 Myr, double that; if 100 Myr, halve it.
4. Comparison to put it in context: the local ring density 4.3e-6 Mpc^-3 times a lifetime of 0.7 Gyr is a local formation rate of about 6e-6 Mpc^-3 Gyr^-1 for single visible rings. So a zero-count limit from the Q1 area only constrains the twin-ring share of ring formation if it is above about 40-60%, which means a Q1-sized area gives a very weak constraint on the rate and the honest claim is "no detection, consistent with a rare event". On the DR1 Wide area (about 1,900 deg2, R2) the limit would be about 240 times lower and the twin-ring fraction limit is about 0.2%, unless evolution makes rings much more common at z about 1.
5. The same formula can give the expected number: N_exp = n x V x A x C, with n from the product of the ring density, the twin-ring share and the (1+z)^m factor, which for m between 0 and 5 spans a factor of 45. State this range in the paper.

Caveat on the lifetime: the 700-800 Myr EAGLE lifetime is for any visible ring, while the figure-eight phase with both rings crisp is shorter, set by the first 40-100 Myr. Take the observed 38-50 Myr as the central value and 100 Myr as the upper end.

### R5.3 AGN fraction and X-ray and radio counterparts in ring galaxies

I found no systematic AGN fraction for collisional rings. Everything I found is a case study or an old small count.
- **Seyfert fraction in ring galaxies in small groups (arXiv:astro-ph/9910015, via a search summary; UNVERIFIED in the text):** about 4 of 30 ring galaxies have a Seyfert nucleus, roughly 13%, and the authors say it is unclear whether the collision triggers it. Small sample, old.
- **Wolter, Fruscione and Mapelli 2018, ApJ, arXiv:1806.02746 (abstract VERIFIED).** Chandra data for seven collisional rings: 63 point sources, 50 with L_X above 1e39 erg/s (ULXs); the X-ray luminosity function is not significantly different from other galaxy types, perhaps more luminous objects. The abstract does not discuss AGN. Use for us: ring starbursts bring ULX populations, so an X-ray source at a ring is not proof of AGN; at z about 1 these are far below Chandra and eROSITA limits anyway, so the Cosmic Owl's L_X of about 7e43 erg/s is really an AGN-level number, not a starburst one (my reasoning).
- **Cartwheel:** X-ray emission from the ring, hyperluminous source dominating, radio from star formation knots (summaries only, UNVERIFIED).
- **AM 0644-741** (arXiv:2505.21352, snippet only): an earlier central X-ray source brighter than ULXs, with a speculation that the collision triggered AGN activity. UNVERIFIED.
- **High-z cases with AGN (read in earlier rounds):** Infinity galaxy, also published as the Cosmic Owl (both nuclei AGN, X-ray 6.7e43 to 1.5e44 as first listed (superseded: about 1.5e43 after the correction, threshold 1e43; see XRAY_LUMINOSITY_CHECK.md), radio 1.66 mJy at 1.4 GHz (Owl paper; Infinity paper I gives 1.5), R1); Khoram et al. z = 1.61 ring host has an X-ray AGN (R3); Perna z = 3.08 ring has no AGN claim in the part read. Three high-z rings with AGN out of the few found with JWST is a selection effect: Khoram and Owl were found from X-ray or radio data, not from a morphology search.
- **Merger-radio link:** Magliocchetti et al. 2025 (arXiv:2511.02970, R4): half of extended radio AGN sit in mergers. Mezcua et al. 2026 (arXiv:2604.13170): 0.1% dual fraction in low-mass hosts.

Use for us: (1) there is no usable AGN fraction to set the expected number of X-ray or radio counterparts per figure-eight; for the cross-match we should simply report what fraction of our candidates have a counterpart, and say that for ring galaxies in general the literature gives no baseline (one old 13% optical Seyfert number). (2) Do not require an X-ray or radio source for a candidate, because ULX-only and quiet systems are expected; use it only as a ranking bonus. (3) The X-ray and radio levels of the Infinity galaxy (the Owl is the same object) remain the target values for a follow-up check on candidates (R1).

### R5.4 Euclid, HST, JWST ring and two-nuclei systems: any new ones?

Nothing new beyond R1-R3. The five JWST/HST/Euclid ring papers (Vizgan, Perna, Khoram, Nestor Shachar, the Owl/Infinity papers) all describe single rings or the one twin-ring object; O'Connor et al. is a low-z ring with a supernova. No Euclid paper in this round reports two ringed nuclei. Confidence moderate (abstract-level).

### R5.5 Citation list for the README (ADS-style; journal references checked in Crossref unless marked)

Data and objects:
- van Dokkum, P., Brammer, G., Baggen, J. F. W., Keim, M. A., Natarajan, P., Pasha, I. 2025, ApJL 988, L6, arXiv:2506.15618, doi:10.3847/2041-8213/addcfe
- van Dokkum, P., Brammer, G., Jennings, J., Pasha, I., Baggen, J. F. W. 2025, ApJL 990, L48, arXiv:2506.15619, doi:10.3847/2041-8213/adfb50
- Li, M., Emonts, B., Cai, Z., et al. 2026, ApJ 999, 40, arXiv:2506.10058, doi:10.3847/1538-4357/ae3c10
- Euclid Collaboration: Romelli, E., et al. 2025, Euclid Q1 MER paper, arXiv:2503.15305
- Euclid Collaboration 2025, Euclid Q1 overview, arXiv:2503.15302
- Euclid Collaboration: Lines, S., et al. 2026, DR1 ECLIPSE A, arXiv:2611.15883

Rings and rates:
- Madore, B. F., Nelson, E., Petrillo, K. 2009, ApJS 181, 572, arXiv:0902.4629
- Lavery, R. J., et al. 2004, ApJ 612, 679 (volume and page from memory, UNVERIFIED), astro-ph/0405128
- Smirnov, D. V., Reshetnikov, V. P. 2022, MNRAS, arXiv:2209.06875, doi:10.1093/mnras/stac2549 (volume UNVERIFIED)
- Elagali, A., Lagos, C. D. P., Wong, O. I., et al. 2018, MNRAS, arXiv:1807.08251, doi:10.1093/mnras/sty2462 (volume UNVERIFIED)
- Struck, C. 2010, arXiv:0912.4474 (journal UNVERIFIED)
- Fiacconi, D., Mapelli, M., Ripamonti, E., Colpi, M. 2012, MNRAS 425, 2255, arXiv:1206.5813
- Mapelli, M., Mayer, L. 2012, MNRAS 420, 1158, arXiv:1111.0028
- Perna, M., et al. 2026, A&A 713, A86, arXiv:2512.14874
- Khoram, A., Belli, S., Nipoti, C., et al. 2026, ApJ 998, arXiv:2509.12308, doi:10.3847/1538-4357/ae23d0
- Vizgan, D., et al. 2026, ApJ 1004, 114, arXiv:2603.11575
- Guerrette, Mosenkov, et al. 2026, A&A 715, L22, arXiv:2610.34049
- Sreejith, S., Nichol, R. 2026, arXiv:2609.36096
- Wolter, A., Fruscione, A., Mapelli, M. 2018, ApJ, arXiv:1806.02746, doi:10.3847/1538-4357/aacb34
- O'Connor, B., et al. 2026, Open J. Astrophys., arXiv:2603.15899

Methods and limits:
- Gehrels, N. 1986, ApJ 303, 336
- Euclid Collaboration 2025, "From simulations to sky", arXiv:2512.05899
- Euclid Collaboration: Lines, S., et al. 2026, arXiv:2503.15326 (note: round 1 lists this as Q1 Discovery Engine C)
- Euclid preparation LXXIX (mock dwarfs), arXiv:2509.13163, doi:10.1051/0004-6361/202556133
- Huang, S., et al. 2018, PASJ 70, S6, arXiv:1705.01599
- Mendoza, I., et al. 2024, arXiv:2409.06986 (BlendingToolKit)

Software (credit in README): astropy, GalSim (BSD-style), BlendingToolKit (MIT), SourceXtractor++ (LGPL-3.0), nway (AGPL-3.0, Buchner et al.), Zoobot (GPL-3.0 per API, check).

Not added because unverified: Appleton and Struck-Marcell 1996, Lynds and Toomre 1976, Toomre 1978, Gerber et al. 1996, and any ADS bibcode; ADS bibcodes are not listed here since I could not query ADS.

### R5.6 Open items after round 5

- All 16 OpenAlex citations of 2506.15618 and all 8 of 2506.10058 were seen (page 1 and page 2 of 8 each). An ADS check by hand remains, since OpenAlex may miss recent arXiv papers.
- Read Elagali 2018 final 20,000 characters and the full paper for ring definition and whether the 55 rings include any double rings; read Gerber et al. 1996 for the equal-mass double ring timing.
- Look for or commission a simple N-body test of an equal-mass face-on collision of two disc-plus-bulge galaxies to measure how long both rings are visible at once (this is a gap in the literature; would turn our lifetime assumption into a computed one).
- Recompute comoving volumes with astropy.

### R5 summary for us

1. Nobody has searched for twin rings or published a rate; the Infinity and Owl papers have 16 and 8 OpenAlex citations, none a follow-up search or simulation, so our limit would be the first. Re-check ADS before submitting.
2. No simulation covers the Infinity setup (near-equal-mass, face-on discs, both ringed); the only visibility windows are the observed 38 and 50 Myr, so use about 40-50 Myr (range 20-100) as the lifetime when turning a per-deg2 limit into a rate.
3. Rate recipe: 3.0 / (A x C), times 1 / (volume per deg2, about 5e6 Mpc^3 for 0.9 < z < 1.4), divided by the lifetime. With the Q1 numbers this gives a formation-rate limit of a few 1e-6 Mpc^-3 Gyr^-1, about the size of the local single-ring rate, so the Q1 limit alone constrains little; DR1 would be about 240 times tighter.
4. Ring evolution with redshift is not settled (m of at least 5 observationally, flat in EAGLE), so quote expected counts for (1+z)^0 to (1+z)^5; there is no published AGN fraction for collisional rings (one old 4-in-30 Seyfert number), so treat X-ray and radio as a ranking bonus and not a requirement.
5. The README list above has journal references for the three key papers checked in Crossref, plus gaps marked UNVERIFIED; the SN 2025adpq ring paper shows rings are also wanted for transient work.

## Round 6 (2026-12-16): DR1 and Q1 facts for the injection plan

Method of this round: I read arXiv HTML pages through a summariser, plus search summaries. The summariser only saw the first 100,000 to 200,000 characters of each long paper, and the ESA data product description pages (euclid.esac.esa.int/msp/dpdd) returned HTTP 403, as did nothing from IRSA that I could open. So the column lists and the PSF delivery question are only partly answered. Anything I did not read at the source is marked UNVERIFIED. Nothing was installed or run.

### R6.1 Does DR1 ship a VIS PSF model or PSF images, and where?

Not settled. What I could read:
- The DR1 data release overview (arXiv:2611.16510, Sect. 3.3 and Table 5) says the NIR PSF is modelled in da Silva et al. 2026 and lists the VIS PSF model only as "in prep". So a standalone VIS PSF model paper was not out when the overview was written (read through the summariser, so UNVERIFIED in the exact wording).
- The DR1 MER paper (arXiv:2611.17832, Sect. 2.4 and Sect. 5) says the input PSFs are propagated onto the mosaic grid, which gives an effective PSF per object and band, and Sect. 5 discusses a variable PSF normalisation. The text I got does not say how the user receives these. The released layer files (Sect. 2.2) hold exposure time, angles, dates and corners, not PSFs.
- A DR1 lens modelling paper (ECLIPSE C, arXiv:2611.15888, via a search summary) says it used effective PSFs that the MER pipeline produces for each object position and band, built from the position-dependent PSF models of the contributing exposures. That suggests a per-position PSF product exists somewhere in the archive. Where and in which table is UNVERIFIED.
- Q1: an IRSA FAQ (search summary) says MER takes PSF products from VIS and NIR and propagates them to the mosaic grid as the catalogue PSF. That is a description of the pipeline, not a named download. I did not find a PSF file in the IRSA directory listing.
- Numbers for a fallback PSF: the Q1 VIS paper (arXiv:2503.15303, abstract) gives a VIS PSF FWHM of 0.16 arcsec, stable over Q1. The Q1 MER paper (round 1) gives a median of 0.203 arcsec measured on the mosaics, and the DR1 overview gives a resolution of 0.18 arcsec. The three numbers measure different things (instrument, stacked, quoted resolution), so for GalSim use the published 0.16 as the single-exposure width and 0.2 as the mosaic width, and say which one was used. A Q1 AGN paper quotes 0.13 arcsec from the empirical PSFs (search summary, UNVERIFIED).
Use for us: the PSF is not a blocker, a Moffat or Gaussian of 0.16 to 0.2 arcsec FWHM on a 0.1 arcsec grid is the stated fallback. Whether an official per-position PSF can be fetched is the one thing left to ask the archive help desk or read in Appendix B of the VIS paper (A&A 711, A2) and in the Explanatory Supplement.

### R6.2 MER catalogue columns that mark blended or split sources

Read at the source (arXiv:2611.17832, DR1 MER paper):
- Deblending is done separately for VIS and NIR by a dedicated component built on ASTErIsM (Tramacere et al. 2016) that uses two topometric clustering algorithms (Sect. 2.3). This is consistent with the DENCLUE-based description in round 1 for Q1.
- Named columns in the text I saw: DET_QUALITY_FLAG (Sects. 2.6.2, 2.8, 6.1), SEGMENTATION_MAP_ID (Fig. 14 caption), VIS_DET (Sect. 4 of the COSMOS paper: 1 means detected in the VIS mosaic), SERSIC_VISNIR_FLAGS and SERSIC_EXT_FLAGS (Sect. 2.6.2, Table 2). The text I saw does not list DEBLENDED_FLAG or PARENT_VISNIR.
- Sect. 6.1 describes a test with a smaller "deblender scale factor" to split small features. It does not give the value. It says the test fixes some critical cases and may over-deblend others, so a second knob for the deblender exists and the nominal setting is known to under-split some objects.

Read in search summaries only (UNVERIFIED in the text):
- DEBLENDED_FLAG takes the value 0 or 1, as described in a DR1 validation paper that cites the MER definition (the COSMOS validation paper, arXiv:2611.16825, search summary).
- DET_QUALITY_FLAG has values 0 (no problem), 2 (blended sources) and 512 (inside an extended object area), taken from a Q1 AGN paper (arXiv:2503.15320, search summary). A DR1 ADQL example filters on det_quality_flag < 3 (a search summary), which would remove the blended ones, so that cut must not be applied for a pair search.
- Round 1 lists PARENT_VISNIR, POINT_LIKE_PROB and SPURIOUS_PROB for Q1 from the Q1 MER paper; the DR1 paper text I saw does not repeat them.
- The ESA data product card for the final catalogue says SEGMENTATION_MAP_ID is the source ID in the segmentation map (search summary; the page itself gave 403 to me).
Use for us: a close pair can be recognised by (a) two catalogue rows within 0.3 to 2 arcsec, (b) DEBLENDED_FLAG = 1 or DET_QUALITY_FLAG bit 2 set, which on my 35,302 pairs is one piece of information, and (c) a shared segmentation or parent identifier if the table has one. The exact DR1 column names and the parent column need a read of the DR1 data model before any query is written. The COSMOS validation paper has Sect. 5.3 (blending) and Sect. 6.4 (deblending accuracy) that I did not see, and its abstract says fluxes show larger offsets for systems that were not correctly deblended. That is the best place in DR1 for evidence on how MER fails on real blends, and I recommend reading it before the plan runs.

### R6.3 Does the Infinity galaxy fall in released Euclid area?

Position, read in the discovery paper (arXiv:2506.15618, HTML): RA 10h00m14.189s, Dec +2d13m11.67s, J2000. That is RA 150.0591 deg, Dec +2.2199 deg (my conversion). The paper says it was found in JWST COSMOS-Web and PRIMER imaging in the COSMOS field, in the CANDELS and 3D-HST area; the nuclei are 10 kpc apart in projection, so about 1.2 arcsec at z = 1.14 (matches the earlier figure). The paper does not mention Euclid.
Q1: no. The four Q1 fields are EDF-North, EDF-Fornax, EDF-South and LDN1641, and COSMOS is not one of them. A Q1 fields document (EUCL-EST-ME-8-018, search summary) says the full COSMOS field is saved for DR1. So no Q1 catalogue query exists for this object.
DR1: very likely yes, tile not confirmed. The DR1 COSMOS photometry paper (arXiv:2611.16825, Sects. 1 and 2.1) gives the COSMOS field as centred at RA 150.119, Dec +2.21 and covering about 2.0 deg2; the object lies about 0.06 deg from that centre in RA (about 3.6 arcmin), so it is inside. The DR1 surveys paper (arXiv:2611.17040, Sects. 3.2 and 3.3) says COSMOS is covered by 27 of 75 planned deep visits (36% of the final depth), over 2.6 deg2 covered at least once. The overview (arXiv:2611.16510) calls it EAF-COSMOS with processing "MER Deep + Wide" (Table 4), and DR1 documents say all of COSMOS is released (Q1 fields document, summary). The COSMOS paper lists 60 deep tiles (prefix 10154, 17 x 17 arcmin) with 19 inside the COSMOS2025 footprint, and 8 wide tiles (prefix 1020) in that footprint, taken from a single wide-like observation. The surveys paper says 46 deep tiles for COSMOS with median I_E exposure about 51,853 s (from the MER paper, Table 5; it differs from the 60 above, probably because 60 includes partial tiles or the C25 sub-area, UNVERIFIED). I did not locate the tile that contains 150.0591, +2.2199, and the ESA DR1 expected-coverage page says inclusion of every blue area is not guaranteed.
Important consequence: COSMOS in DR1 has both deep and wide MER catalogues. A catalogue query at this position may return a deep-tile row (about 1 to 2 mag deeper) and a wide-tile row. Our completeness test uses wide-depth tiles, so the Infinity query gives a deep-depth answer unless we pick the wide catalogue; say which in the paper. Also note COSMOS is one of the few places where JWST truth exists, which makes it the best field for the external check in the plan.

### R6.4 SourceXtractor++ in the MER pipeline: configuration and public status

Read at the source (arXiv:2611.17832): source detection in VIS and NIR is done with SourceXtractor++ (cited as Bertin et al. 2020 and Kümmel et al. 2022a), in Sect. 2.3 and Table 1. The values are the same for Wide and Deep:
- VIS: segmentation filter Gaussian FWHM 2.4 pix, detection threshold 0.9 (S/N per pixel), minimum area 10 pix, core threshold 1.3, core minimum area 10 pix.
- NIR: filter FWHM 5.0 pix, threshold 0.4, minimum area 10, core threshold 0.55, core minimum area 10.
SourceXtractor++ 1.0.2 in no-detection mode is also used for the Sersic fits (Sect. 2.6.2, Table 2). The deblending component is separate, ASTErIsM-based, with topometric clustering and a scale factor (R6.2).
Public status: the paper text I read does not say that the full configuration or the deblender component is released. The detection parameters in Table 1 are public in the paper. The software SourceXtractor++ is public (astrorama, LGPL-3.0, round 4). The ASTErIsM method has a 2016 paper; whether the Euclid-adapted deblender is in the public repository is UNVERIFIED and is still the open item from round 4. So the plan's stand-in stays: SourceXtractor++ with the Table 1 VIS values plus our own deblending, labelled as a guess. Note the VIS values are in S/N per pixel on the MER mosaic, so on our own cutouts we would need a matching noise map (weight image) to reproduce them; the cutouts from fastcut may not carry one (UNVERIFIED).

### R6.5 VIS depth and pixel scale for DR1 Wide

- Pixel scale: MER mosaics use 0.1 arcsec per pixel, "close to the VIS pixel scale" (DR1 MER paper, Sect. 2.2); Q1 VIS paper Sect. 2.1 says about 0.1 arcsec at the focal plane centre with under 1% variation. Verified.
- Depth: I could not read a number for the 5-sigma point-source VIS depth in the DR1 papers I reached. The DR1 MER paper (Sect. 3.5) measures the 5-sigma depth in empty 2 arcsec apertures and plots it against exposure time in Fig. 9 for EDF-North, but gives no wide number in the text I saw. Round 1 already records the nominal wide depth I_E about 24.5 (10 sigma, extended source) from the Q1 overview; the Q1 VIS paper abstract gives I_E = 25.6 at 10 sigma in 1.3 arcsec apertures for stacks of four nominal and two short exposures, without saying which survey tier (summariser, UNVERIFIED). The mission paper's 5-sigma point-source value for the Wide Survey (I recall about 26.2) I could not find in the text and it is UNVERIFIED; the JAISP summary in round 4 quotes a VIS 50% point-source completeness of about 26.7, which is also UNVERIFIED. For the plan, the planted magnitudes of 21 to 25 stay well inside any of these limits.
- Per-position depth varies with tile overlap and exposure, and lower at low-filling-factor tile borders (MER paper, Sect. 3.5), so a fixed depth for all cutouts is only a rough guide.

### R6.6 Still open after round 6

- Which table and file give the effective VIS PSF in DR1, and the DR1 data model entries for DEBLENDED_FLAG and the parent or segmentation columns (ESA pages gave 403; the Explanatory Supplement and IRSA pages were not reached).
- Whether the exact deblender configuration is public.
- The tile that contains the Infinity galaxy and its depth class (deep or wide).
- A published 5-sigma point-source VIS wide number.
- Sects. 5.3 and 6.4 of the COSMOS validation paper (blending and deblending accuracy), not seen.

### R6 summary for us

1. VIS PSF: DR1 overview lists the VIS PSF model as "in prep"; MER propagates PSFs onto the mosaic as effective PSFs, but I could not confirm where users fetch them. Fallback: 0.16 arcsec (instrument) to 0.2 arcsec (mosaic) Gaussian or Moffat on 0.1 arcsec pixels.
2. Pair flags: DET_QUALITY_FLAG (value 2 is blended), DEBLENDED_FLAG (0 or 1), SEGMENTATION_MAP_ID, VIS_DET were named; the DR1 column list itself was not reached, and the MER deblender (ASTErIsM based) is known to under-split in some cases.
3. Infinity galaxy at RA 150.0591, Dec +2.2199: not in Q1, inside the released DR1 COSMOS field (centre 150.119, +2.21, about 2 deg2), exact tile and wide-versus-deep catalogue not checked.
4. MER uses SourceXtractor++ with public VIS detection parameters (Table 1: filter 2.4 pix, threshold 0.9, min area 10, core 1.3), but a separate deblender whose public status is UNVERIFIED, so our run stays a labelled guess.
5. Pixel scale 0.1 arcsec verified; the wide 5-sigma point-source VIS depth was not found in the text (nominal wide 10-sigma extended 24.5 is from round 1), so quote no 5-sigma number until read.

## Round 7 (2026-12-16): faint-end recognition, Zoobot, deep-field size, spurious flag

Method: I read abstracts and arXiv HTML pages through a summariser, and the Zoobot GitHub page and two HuggingFace pages. The summariser saw only the first 100,000 characters of each long paper, plus a second chunk for two of them. Anything from a search summary or an unread chunk is marked UNVERIFIED. Magnitudes from uJy are my own arithmetic with the AB zero point (1 uJy is 23.9 mag).

### R7.1 How faint can double nuclei and rings be recognised, and how did other Euclid ML searches handle low S/N?

Short answer: nobody has published a recall-versus-magnitude curve that we can borrow. What exists:
- Secondary nuclei in early-type galaxies (Euclid Q1, arXiv:2511.02988, first 100,000 characters read). Hosts were cut at 20 uJy in a 1 FWHM aperture (about 20.5 mag in VIS). Candidates were found by eye on residual images, with no S/N threshold and no completeness claim ("exploratory"). Most angular separations are under 0.5 arcsec, and 72 candidates are unresolved at the 0.18 arcsec VIS resolution. Faint candidates were too dim to fit with Sersic models. Chance alignment is under 1% within 1 arcsec in the faintest bin and about 3% at 2 arcsec (higher in dense regions). Use for us: a human search can find faint secondary nuclei, but the paper gives no faintest recognisable magnitude. Its host cut of 20 uJy is far above our 0.2 to 0.5 uJy cores.
- Q1 strong lens ML (arXiv:2503.15326, two chunks read; arXiv:2512.05899, abstract only). The paper gives no recall by brightness. It says that analysis belongs to a separate paper (Walmsley et al. 2025a, not read) and that a per-model analysis must wait for more real lenses. It notes that the top-ranked lenses tend to be the obvious ones, with high S/N or large Einstein radii, and that the lowest-ranked double-source candidates had fainter arcs. The abstract of 2512.05899 gives 50% completeness at 24% purity on real data for a simulation-only network. Use for us: the faint end is where ML rankings fail first, and the literature says so only qualitatively. We must measure our own curve.
- Galaxy Zoo Euclid (arXiv:2503.15310, first 150,000 characters read). The deep learning catalogue only covers I_E below 20.5 or an area of at least 700 to 1200 pixels. The paper says smaller galaxies are insufficiently resolved to show detailed features and defers them to future work. Outside the labelled selection it makes no performance claim. It gives no accuracy by magnitude or size.
- Q1 merger CNN (La Marca et al., arXiv:2503.15317): stellar-mass-complete sample above 10^9.8 solar masses, and a Zenodo note that faint sources and artefacts were excluded (search summary, UNVERIFIED). The exact magnitude limit and the completeness and purity numbers were not reached.
- Depth scale for our objects: the Q1 wide-depth tiles have a median I_E of about 24.7 (a search summary of two Q1 papers, UNVERIFIED, definition of the limit not confirmed). The three Infinity sources at 0.16 to 0.5 uJy are 25.7 to 24.4 mag, so two of them are at or below the wide-depth limit. This agrees with FAINT_END.md.
Use for us: there is no published S/N floor for recognising a ring or a double nucleus in VIS. The only honest answer is our own recall curve against flux on deep noise. The Euclid ML papers themselves limit to bright or large objects, which supports restating our limit in two brightness bins.

### R7.2 Zoobot and Galaxy Zoo Euclid: licence, weights, fine-tuning, credit

Read at the source:
- Zoobot code (github.com/mwalmsley/zoobot): GPL-3.0. Pretrained weights are on HuggingFace in several architectures (ConvNeXt, EfficientNetV2, MaxViT) and sizes, including a greyscale ConvNeXt-nano encoder added in version 2.0.1. The quickstart shows fine-tuning for binary, multi-class and regression tasks from a CSV with image paths and labels, using FinetuneableZoobotClassifier. The page asks users to cite the JOSS paper (doi 10.21105/joss.05312).
- The model zoobot-encoder-euclid on HuggingFace is listed as Apache-2.0 and is a fine-tune of the ConvNeXt-nano encoder. Its model card is empty, so training data and any citation request are not stated.
- The Euclid collection also holds the datasets gz_euclid and euclid_strong_lens_expert_judges and two MAE models (names only). Licences of those were not shown. I did not open them.
- The Galaxy Zoo Euclid paper says the catalogue, cutouts, embeddings, data and models are on Zenodo (10.5281/zenodo.15002907) and HuggingFace, and it thanks the Galaxy Zoo volunteers, Zooniverse, the Euclid Consortium and ESA Datalabs. It does not state a data licence in the text I read.
- The Q1 lens paper fine-tuned the last three layers of ConvNeXt-nano (15.6 million trainable parameters) with batch 64, learning rate 1e-4, greyscale I_E, arcsinh scaling, simulated positives and real non-lenses, early stopping at epoch 13, under an hour on one A100 80 GB. Negatives that were labelled real non-lenses beat random cutouts.

Is fine-tuning on our planted systems a sensible alternative to our small CNN? My view, and it is a judgement and not a result:
- For: a pretrained galaxy encoder already knows rings, mergers and double cores, so it may need fewer planted images, and the Q1 lens work shows the recipe works with simulated positives. It would give us a stronger baseline to compare against.
- Against: the encoder was pretrained on bright, resolved galaxies (labelled galaxies are at I_E below 20.5 or large). Our cutouts are small and faint, where the paper itself says features are not resolved, so the pretraining may help little. Fine-tuning needs PyTorch, timm and a GPU or a long CPU run on the Intel-class Macs we have, which is a heavy job under the work rules. The planted-versus-real gap (50% completeness at 24% purity in R3 round 1 for sim-only lens training) applies to Zoobot just as much, so mined real negatives stay the key.
- A cheap middle route: freeze the encoder, take embeddings, and train a small head. That is light, and it tests whether the encoder separates planted figure-eights at 10 to 100 noise units. Do this as a comparison and not as a replacement, and only after the new dependencies are approved.
- Credit: cite the JOSS paper for the code and weights, the Galaxy Zoo Euclid paper (Walmsley et al. 2025, arXiv:2503.15310) for any Euclid weights or embeddings, and acknowledge the volunteers if we use the Euclid-trained encoder. GPL-3.0 applies only if we copy or link Zoobot code into our repository and distribute it. Check our repository licence before that. Importing it as an installed package is the lower-risk route, but I did not verify this reading of the GPL, so ask before relying on it.

### R7.3 Euclid deep fields: depth and area, so we know the faint test set size

- DR1 overview abstract (arXiv:2611.16510, read): the Euclid Wide Survey part is 1975 deg2 (about 1900 deg2 is what I plan with for the full run) and the Euclid Deep Fields are 77 deg2 combined. No separate field areas or VIS depths are in the abstract.
- Search summaries (UNVERIFIED, from the Q1 fields memo and the DR1 papers): the three deep fields are about 53 deg2 in total with EDF-North about 20, EDF-Fornax about 10 and EDF-South 20 to 23 deg2 (sources disagree). The Q1 overview gave 22, 12 and 28 deg2 for the same fields as released (63 deg2 in all), which are the footprints including margins. Later reading of the DR1 papers: 65.2 deg2 for N, F and S together, 77 in the abstract (the gap of about 12 deg2 is probably full footprint versus maximum-depth core, my reading, see DR1_DEEP_AREA.md for the later result), about 63 for the EDS in the MER paper (DR1_DEEP_AREA.md); the 53 is not in them. They may be different definitions (single-visit footprint, released area, DR1 area including COSMOS and others).
- Depth: the deep fields are planned for about 2 mag deeper than the wide survey, a six-fold gain in S/N. In DR1 they are not at full depth. EDF-North was visited 11 times, EDF-South 10 and EDF-Fornax 2, each visit being wide depth (search summary, UNVERIFIED). That is roughly 1.0 to 1.4 mag deeper than one visit in the best fields by my arithmetic (2.5 log10 of sqrt of N), and almost no gain for Fornax. This matters because the faint noise factor in FAINT_END.md step 2 should be read from the tiles.
- COSMOS: an auxiliary field of about 2.0 deg2 at about 5 times the wide depth (search summary, UNVERIFIED), released in full in DR1. This matches the COSMOS paper in round 6 (centre 150.119, +2.21, about 2 deg2).
- Test set size: so the faint scan has about 77 deg2 of deep field at most plus 2 deg2 of COSMOS, and a realistic 30 to 50 deg2 of better-than-wide depth. At the 56 to 64 valid pairs per deg2 measured for 3 uJy, and a factor of a few more at 1 uJy (the STATUS notes), that is some thousands to tens of thousands of pairs, within reach of cutout scoring. These are my estimates, not measurements, and the pair counts must be redone on the deep-mode tables.
- One more fact: an Euclid Ultra-Deep Field combined dataset is announced for early 2027 (search summary, UNVERIFIED), which would be the next faint test set.

### R7.4 Published false-positive rates for close-pair selection with the MER spurious flag

Nothing published directly gives a false-positive rate for close pairs. What does exist:
- Definition (Q1 MER paper arXiv:2503.15305 and DR1 MER paper arXiv:2611.17832, via a search summary of the text, UNVERIFIED in the sections themselves, 8.2 and 2.7): SPURIOUS_FLAG is 1 for spurious sources, from a Random Forest trained on about 430,000 simulated sources. Real means a True Universe match within 0.2 arcsec, spurious means no match within 0.8 arcsec. At a probability of 0.5 it removes up to 90% of the true spurious sources in the test sample and wrongly flags 0.13% of real sources. A stricter 0.75 trades completeness for purity.
- DR1 caveat (same source): the model is tuned for the Wide survey, and the Euclid science groups found that a threshold of 0.5 for the flag seems too aggressive. So on Deep and COSMOS tiles, a SPURIOUS_FLAG == 0 cut may remove real faint sources. For us this is relevant because the Infinity sources have flag 0 (STATUS), but a faint real ring knot might not.
- Usage: Q1 papers use VIS_DET = 1 and spurious flag 0 (for example the secondary nuclei and AGN papers). A spectroscopy paper states qualitatively that at low flux the share of false detections in MER grows, without a number.
- No paper that I reached tests the flag on pairs. Our own outlier field (52% flagged, 150 of 201 pairs both spurious, STATUS) is a data point that the flag does work for clearing artefact pairs, though it is a single field and the simulated test set was Wide.
- The Q1 secondary-nuclei paper gives an astrophysical false-positive rate of its own: chance alignment under 1% within 1 arcsec and about 3% at 2 arcsec, in the faintest bin. This is the closest published number for close-pair contamination by chance and we can cite it next to ours.

### R7.5 Still open after round 7

- Recall of any Euclid ML search by magnitude: the strong lens completeness paper (Walmsley et al. 2025a) and Sect. 5.3 and 6.4 of the COSMOS validation paper (arXiv:2611.16825) were not read.
- The exact deep-field areas and how many passes of the EDFs are in DR1 Deep: needs the DR1 overview body, not the abstract.
- Whether the DR1 SPURIOUS_FLAG threshold differs between the wide and deep tables, and the actual spurious share by magnitude (the DR1 MER paper Sect. 2.7 was not read, the summariser got only the first chunk).
- Licences of the gz_euclid dataset and the MAE models.

### R7 summary for us

1. No published S/N or magnitude floor exists for recognising double nuclei or rings in VIS: the Euclid ML papers (Zoobot morphology, mergers, lenses) either cut to bright or large objects or give no recall by magnitude, so our own recall curve versus flux is the only way to state a faint limit.
2. Zoobot code is GPL-3.0, weights are on HuggingFace (the Euclid encoder is Apache-2.0), cite the JOSS paper and the Galaxy Zoo Euclid paper; a frozen-embedding comparison is cheap, a full fine-tune is heavy and its benefit at 10 to 100 noise units is doubtful.
3. DR1 has 77 deg2 of deep fields (abstract), of which N, F and S are 65.2 deg2 and the gap is probably full footprint versus maximum-depth core (my reading, DR1_DEEP_AREA.md), with EDF-North and South at 11 and 10 passes, about 1.2 mag deeper than Wide (by my arithmetic), and Fornax at 2, plus COSMOS about 2 deg2 at about 22.8 times the Wide exposure (the VIS 5-sigma depth is unverified), so the faint test set is tens of deg2.
4. SPURIOUS_FLAG: 90% of true spurious caught and 0.13% of real wrongly flagged on Wide simulations, but the DR1 team says 0.5 is too aggressive for the flag, so the cut may hurt faint real pairs on deep tiles.
5. No published close-pair false-positive rate with the flag exists; the nearest numbers are chance alignment under 1% within 1 arcsec and about 3% at 2 arcsec (Q1 secondary nuclei) and our own outlier-field finding.

## Round 8 (2026-12-17): X-ray and radio coverage of our fields, and what an AGN in a ring must emit

Scope: which public X-ray and radio surveys cover the fields we scan, how deep they are, and the luminosity an AGN needs at z = 1.1 to show up. This adds to `docs/XRAY_RADIO.md` (which has the VizieR names for the three Q1 fields) and does not repeat rounds 1 to 7. Rule used here: a number is VERIFIED only if a search result this round showed it from the paper, catalogue page or abstract; everything else is from memory and marked UNVERIFIED. I did not open any paper body, only abstracts and snippets.

### First, a field check

The pilot box RA 40 to 55, Dec -45 to -55 is not EDF-Fornax (centre 53.1, -28.1, about 20 degrees further north) and it is not EDF-South either (61.2, -48.4). It sits about 6 to 20 degrees west of EDF-South, so it is most likely Wide-survey sky, not a deep field. That matters for everything below: no deep X-ray or radio survey sits on the pilot box, only the all-sky ones. The deep-field surveys cover Fornax (E-CDFS area), COSMOS and, partly, EDF-North. Please confirm what the pilot box is meant to be before any footprint claim goes into a README.

### Survey by survey

| Survey | Footprint vs our fields | Depth (one number) | Table | Public |
| --- | --- | --- | --- | --- |
| eRASS1 (German half, Merloni+2024, A&A 682 A34) | Western Galactic hemisphere (the German consortium half). By geometry the pilot box (l about 260 to 275), EDF-South, Fornax and COSMOS are inside, EDF-North (l about 96) is not. Footprint test by coordinates only, UNVERIFIED at the source | 5e-14 erg/s/cm2 in 0.5-2 keV at 50% completeness (VERIFIED from the abstract via search; the abstract wording was seen as a snippet) | VizieR `J/A+A/682/A34` (name from XRAY_RADIO.md, tested earlier); HEASARC table name UNVERIFIED | Yes, released 31 Jan 2024; nearly 930,000 entries in the 0.2-2.3 keV band, over 900,000 sources in the press text (VERIFIED) |
| 4XMM-DR14 (XMM-Newton) | Serendipitous pointings only, about 1,383 deg2 unique sky over the whole sky (VERIFIED), so a random patch in the pilot box is mostly empty. Patchy over Fornax and COSMOS (many pointings), thin over EDF-South and EDF-North | Median flux 2.2e-14 in 0.2-12 keV; the stacked 4XMM-DR14s reaches about 2.5e-15 soft (0.2-2 keV) and 6.8e-15 hard (2-12 keV), but only over about 685 deg2 (all VERIFIED from the HEASARC and AIP catalogue pages via search) | HEASARC `xmmssc` (main) and `xmmstack` (stacked) (VERIFIED as page names); VizieR `IX/69/xmm4d13s` is DR13 per XRAY_RADIO.md, a DR14 VizieR name I have not confirmed | Yes |
| Chandra COSMOS Legacy (Civano+2016) | COSMOS only, 2.2 deg2, 4.6 Ms, 160 ks effective over the central 1.5 deg2 and about 80 ks outside | 2.2e-16 in 0.5-2 keV (VERIFIED, but one search snippet gave 2.8e-16, so quote it as "about 2e-16"); 4,016 sources | HEASARC `clscat` (page name VERIFIED), IRSA table `cosmos_chandra_2016` (page seen) | Yes |
| XMM-SERVS (Chen+2018, Ni+2021) | Three fields: XMM-LSS, W-CDF-S and ELAIS-S1, about 13 deg2 in total. W-CDF-S is the one that overlaps EDF-Fornax. Nothing on COSMOS, EDF-N or EDF-S. All of this is UNVERIFIED, my searches returned nothing on it | Not confirmed. I will not give a number | Not confirmed | Believed public, UNVERIFIED |
| MIGHTEE (MeerKAT, 1284 MHz) | COSMOS (1.6 deg2 early-science pointing) and XMM-LSS (3.5 deg2); full survey is about 20 deg2 over COSMOS, E-CDFS, ELAIS-S1 and XMM-LSS (VERIFIED from the Heywood+2022 abstract). So it touches COSMOS and the Fornax area (E-CDFS) | Thermal noise below 2 uJy/beam in both early-science fields (VERIFIED, abstract). 9,896 components in COSMOS | Not on VizieR as far as XRAY_RADIO.md found; the paper says a public release of the early-science products accompanies it, location UNVERIFIED | Early science yes (VERIFIED); the full release UNVERIFIED |
| EMU (ASKAP) | Southern sky to about Dec -10 in the current plan, +30 only as a future goal (EMU_DEC_RANGE.md). The pilot covers 270 deg2 inside DES, which is not our pilot box as far as I know, UNVERIFIED. EDF-South is probably covered by released tiles and Fornax has none centred on it (EMU_TILES_CHECK.md) | Pilot 25 to 30 uJy/beam rms at 11 to 18 arcsec, about 220,000 sources; the full survey aims at 10 to 20 uJy/beam (VERIFIED) | Not checked | Pilot yes; full survey UNVERIFIED |
| RACS (ASKAP) | Whole southern sky, so the pilot box, EDF-South and Fornax, and COSMOS for RACS-mid (28,900 deg2). RACS-low is 23,300 deg2, with the Dec limits UNVERIFIED | RACS-low about 0.3 mJy/beam rms at 888 MHz and 25 arcsec; RACS-mid about 0.2 mJy/beam at 1368 MHz and 10 arcsec (VERIFIED from a survey comparison table; RACS-high not checked) | VizieR `J/other/PASA/41.3/sourcesm` (mid) and `J/other/PASA/38.58` (low), from XRAY_RADIO.md | Yes |
| LoTSS-DR2 (LOFAR, 144 MHz) | 5,634 deg2 in the north, 841 pointings (VERIFIED). None of our fields, I believe: EDF-N at Dec +66 has its own deep LOFAR data (Bondi+2024, see XRAY_RADIO.md), the rest is south. EDF-N is outside DR2 (LOTSS_EDFN_CHECK.md) and probably inside DR3 (LOTSS_DR3_CHECK.md) | Median 83 uJy/beam, mean 95 at 6 arcsec (VERIFIED) | VizieR table not checked | Yes |
| VLASS (VLA, 3 GHz) | North of about Dec -40 (UNVERIFIED, my search did not return the limit). So COSMOS, EDF-N and Fornax in, EDF-South and the pilot box out, as XRAY_RADIO.md already says | About 120 uJy rms per epoch at 2.5 arcsec (VERIFIED from a snippet; another table gave 0.14 mJy) | `J/ApJS/255/30/comp` from XRAY_RADIO.md | Yes |
| VLA-COSMOS | COSMOS only. 1.4 GHz Schinnerer+2007 and the 3 GHz Smolcic+2017 survey (about 2.6 deg2, about 2.3 uJy rms at 0.75 arcsec, from memory) | UNVERIFIED | VizieR `J/A+A/602/A1` for the 3 GHz catalogue, from memory, UNVERIFIED | Yes, believed |

### What an AGN has to emit at z = 1.1

With a flat cosmology (H0 about 68, Omega_m about 0.31) the luminosity distance at z = 1.1 is about 7.6 Gpc, so 4 pi D_L^2 is about 6.9e57 cm2. This is my own arithmetic, not from a paper. For a power-law spectrum with photon index near 2 the K-correction is close to 1 in the soft band, so L is roughly flux times 6.9e57:

| Flux limit | What it is | L_X at z = 1.1 |
| --- | --- | --- |
| 5e-14 (0.5-2 keV) | eRASS1 at 50% completeness | about 3.5e44 erg/s |
| 2.5e-15 (0.2-2 keV) | 4XMM-DR14s stacked | about 1.7e43 erg/s |
| 2.2e-16 (0.5-2 keV) | Chandra COSMOS Legacy | about 1.5e42 erg/s |

Reading it: eRASS1 sees only the luminous quasars at this redshift. A "normal" Seyfert-level AGN of 1e42 to 1e43 erg/s is invisible in eRASS1 and in almost all 4XMM, and only shows in the deepest 4XMM stacks and in Chandra COSMOS. Absorbed AGN lose more in the soft band, so a Compton-thick nucleus is worse again.

Check against the Infinity galaxy (round 1, line about cid_1139): Chandra L_X 6.7e43 erg/s at flux 9.3e-15. My conversion of 9.3e-15 gives about 6e43, so my distance factor is fine. That source would be under the eRASS1 limit by a factor of five, and would be seen by 4XMM stacks and by Chandra. So even the real template object would not appear in eRASS1. The only reason it is known as an X-ray source is that it sits in COSMOS with Chandra depth.

The starburst route is far weaker still: the ULX populations of rings (Wolter+2018, round 5) sum to well below 1e42 erg/s, so an X-ray detection above 1e43 at z = 1.1 points at an AGN, and no detection tells us nothing.

### What this means for the pipeline

- For the pilot box and EDF-South, the only usable X-ray data is eRASS1 plus scattered 4XMM pointings. A non-detection is uninformative below about 3.5e44 erg/s, so do not use X-ray as a veto or as a score term there.
- For COSMOS, Chandra at about 1.5e42 erg/s is deep enough that a detection is a good AGN flag and a non-detection is a real limit. This is the one field where an X-ray cross-match tests the idea.
- Radio: RACS (0.2 to 0.3 mJy rms) and EMU (25 to 30 uJy in the pilot) give a 5 sigma limit near 1 mJy and 0.15 mJy. At z = 1.1 a source of 1 mJy at 1.4 GHz is about 1e25 W/Hz (my arithmetic, spectral index -0.7, UNVERIFIED), which is radio-loud territory. The Infinity galaxy (Cosmic Owl) at 1.66 mJy would be just seen in RACS-mid. MIGHTEE at 2 uJy is the only survey that reaches radio-quiet AGN, and only in COSMOS and E-CDFS.
- Every one of these surveys has beams of 2.5 to 25 arcsec, so none of them resolves a 1.2 arcsec nucleus pair. Same caveat as round 5: any hit is "something at this position", not a pair.

### Open items

- Open the eRASS1 paper body for the footprint boundary (l = 180 line) and the 0.2-2.3 keV flux limit.
- XMM-SERVS depth and footprint over W-CDF-S, plus its VizieR or HEASARC name.
- VLASS declination limit, VLA-COSMOS 3 GHz depth and table name, MIGHTEE data release location.
- Whether EMU final-survey tiles over EDF-South, Fornax and the pilot box are public yet.
- The 4XMM-DR14 VizieR name, and the HEASARC name of eRASS1.

### R8 summary for us

1. The pilot box (RA 40 to 55, Dec -45 to -55) is Wide-survey sky 6 to 20 degrees west of EDF-South, not Fornax, so no deep X-ray or radio survey is there: only eRASS1, scattered 4XMM and RACS/EMU. Confirm this before writing it in the README.
2. eRASS1 limit 5e-14 (0.5-2 keV, VERIFIED) is about 3.5e44 erg/s at z = 1.1, so it finds only quasars; 4XMM stacks give about 1.7e43 and Chandra COSMOS about 1.5e42 (my arithmetic).
3. Even the Infinity galaxy (6.7e43 erg/s) would be below eRASS1, so a missing eRASS1 source must never count against a candidate.
4. Only COSMOS (Chandra, MIGHTEE at 2 uJy, VLA-COSMOS) gives a real X-ray and radio test; EDF-South and the pilot box have RACS and EMU at best (0.15 to 1 mJy), and VLASS does not reach south of about Dec -40 (UNVERIFIED).
5. VERIFIED this round: eRASS1 flux limit, 4XMM-DR14 numbers, Chandra COSMOS Legacy, MIGHTEE noise, EMU pilot and RACS rms, LoTSS-DR2 area; UNVERIFIED: XMM-SERVS, VLASS Dec limit, VLA-COSMOS, HEASARC eRASS1 name, all footprints by geometry.

## Round 9 (2026-12-17): ML detection of rings and rare morphologies, and how rates and limits were stated

Method: I read rounds 1 to 8 first and do not repeat them (Q1 lens papers, 2512.05899, AnomalyMatch, Zoobot, Sandoval 2024 as a reporting example, injection-recovery methods are all already in). This round used web search summaries and one abstract page. I opened no paper body. Everything below is therefore from abstracts or snippets, and numbers not shown there are marked UNVERIFIED. Short on purpose: the search tool is thin on this topic, and several things I hoped to find are not there.

### R9.1 Ring-galaxy detectors in wide surveys: the trained-on-real route

- **Chen et al. 2025, semi-supervised GC-SWGAN on DESI Legacy Surveys (arXiv:2507.07552, abstract and snippet only).** Trained on more than 5,000 confirmed rings from the Catalog of Southern Ringed Galaxies and a northern ring sample, with Galaxy Zoo 2 non-rings as negatives. Held-out test: accuracy 97%, precision 94%, recall 93% for rings. Applied to 750,000 images (r < 17, 0.0005 < z < 0.25) and gave 62,962 ring galaxies. No purity check on the full output was seen in the snippet.
- **Swin Transformer ring search on Legacy Surveys DR9 (arXiv:2506.16090, snippet only; authors not recorded, UNVERIFIED).** The network flagged 18,802 images, visual inspection confirmed 12,196, which is precision 64.87% on the real search. After removing 4,144 already known, 8,052 are new.
- Also seen in the snippet, not opened: a GAN-augmented CNN with 1,967 rings (arXiv:2210.11428) and an SDSS DR18 catalogue of 29,420 galaxies with 9,805 ring-like at over 90% confidence (arXiv:2404.04484).
Use for us: this is the same pattern as 2512.05899 in another survey. A test precision of 94% fell to about 65% in a blind search after human inspection of the output, and the 65% is the number to expect, not the 94%. For our paper: report purity on the real inspected output next to the held-out number, and treat the first as the headline. Note also that all of these are single, mostly secular rings at r < 17 and low z; none targets twin collisional rings at z about 1, so they give no recall for our object. Fischer 2019 and Timmis 2017 in round 1 are the older versions of the same story.

### R9.2 Anomaly detection in wide imaging

- **Storey-Fisher et al. 2021, "Anomaly detection in Hyper Suprime-Cam galaxy images with generative adversarial networks", MNRAS 508, 2946, arXiv:2105.02434 (snippets only).** Unsupervised Wasserstein GAN on nearly 1 million HSC galaxy images. Anomaly score is poor reconstruction by the generator plus a discriminator score. A high-anomaly sample of about 13,000 images was built; interesting types were mergers, tidal features and extreme star-forming galaxies; one object got spectroscopic follow-up (a metal-poor dwarf). Catalogue is on GitHub (kstoreyf/anomalies-GAN-HSC, UNVERIFIED licence). The snippet gave no count of real versus artefact among the 13,000, so no false-positive rate is known to me.
Use for us: a third unsupervised route beside AnomalyMatch and AstroPT (round 1). It reports no measured purity and no recovery of planted objects, which is the gap our injection test fills. It is also a hint that artefacts will dominate the top of any anomaly list, so our SPURIOUS_FLAG and visual gate are not optional. We could test whether a rendered Infinity-like system scores high in such a scheme, but that needs code and heavy training, so only a note.

### R9.3 Citizen science: how completeness was measured with training images

- **Space Warps I and II (Marshall et al. 2016, arXiv:1504.06148; More et al. 2016, arXiv:1504.05587; snippets only).** About 37,000 volunteers, 11 million classifications over 8 months of CFHTLS imaging. Simulated lenses were inserted into the image stream as training images, so each volunteer's skill is measured on known positives and known empties, and the sample was expected to be over 90% complete and about 30% pure. A separate check against known lenses gave about 65% recovery, and completeness showed no strong dependence on position. Using only high-skill volunteers' classifications recovered 40% of the missed lenses.
Use for us: three transferable ideas. (1) Mix planted positives into whatever a human reviewer sees, blind, and score the reviewer on them; this gives a human-stage completeness for free. (2) Report the completeness estimated from simulated training images and the one from known real objects separately, since they differed (over 90% against about 65%). (3) Hide the planting rate from the reviewer; a high rate teaches them to say yes. For this project the reviewer is a human or an LLM pass, and the same logic holds.

### R9.4 Strong-lens CNN false-positive rates in HSC

- **SuGOHI-X and HOLISMOKES on HSC (arXiv:2312.07333 and 2411.07492 among the hits; which is which not confirmed, UNVERIFIED).** SuGOHI-X: parent sample 2,350,061 galaxies in HSC-SSP PDR2 Wide, 20,241 above score 0.9, cut to 1,522 for visual inspection, giving 43 grade A and 269 grade B. A HOLISMOKES study on 62.5 million HSC stamps reports a false-positive rate of about 0.01%, and a later one runs an ensemble on about 110 million cutouts.
Use for us: the way these papers state it is a chain of counts (parent, above threshold, inspected, grade A and B), which is easy to copy for our table. A 0.01% false-positive rate on 62.5 million stamps still means thousands of false positives, so the false-positive rate must be quoted together with the parent size. I did not find how they converted counts to a number density.

### R9.5 What I looked for and did not find

- No ring or merger paper in HSC, DES, KiDS or JWST that gives a Poisson upper limit with completeness correction for a rare morphology. My searches for HSC lens papers and for rare-object limits returned nothing on it; the nearest remains Sandoval et al. 2024 (round 1), whose abstract (re-read this round) says the 4.8% upper limit on the dual fraction comes from comparing Bayes factors of 62 sources with the single-source expectation, and does not mention a completeness correction. So a limit with an explicit completeness division would be, as far as I can tell, not standard practice in these papers; I could not read their methods sections to be sure (UNVERIFIED).
- No HST COSMOS or JWST ring-detection ML paper reached this round. Not searched deeply; the search tool returned nothing for Galaxy Zoo ring or Euclid ring, and I will not invent entries.
- No paper that measured recall for twin rings or for any ring at z about 1 with a CNN.

### R9.6 What we can reuse for the injection completeness and the 95% statement

1. State the limit as N_up / (A x C) with N_up = 2.996 for zero detections (round 1, Gehrels), and give A, C and N_up as three separate numbers. If the true completeness is uncertain, quote the limit for the planted completeness (an upper bound on C, so this is the optimistic, smallest limit) and for a pessimistic C taken from the real-versus-sim gap seen in 2512.05899 (92% to 50%) and in the ring searches here (94% test precision to about 65% inspected purity). That bracket is a defensible way to say the limit is not stronger than X and not weaker than Y. This is my suggestion; no paper I read does it.
2. Propagate the uncertainty on C: if C is measured from n_rec out of n_inj injections, a binomial interval on C (Clopper-Pearson, for example) gives a conservative C_low; use the 95% limit with C_low. Not from any of these papers; standard statistics, UNVERIFIED as used in this field.
3. Report recovery by stages and multiply: injected, detected by catalogue, above network threshold, passes human gate. Euclid Q1 papers do this (round 3, R3.4); Space Warps adds the human stage measured on planted images.
4. Planted-only completeness is an upper bound on real completeness, with two independent data points of how large the gap can be (lenses 92% to 50%; rings 94% to 65% precision, which is a purity and not a recall, so treat the comparison as loose).
5. Give the parent sample size with every false-positive rate (HOLISMOKES 0.01% of 62.5 million), and use the chain-of-counts table.
6. Blind reviewer scoring on planted objects (Space Warps) for the human stage.

### R9 summary for us

1. Ring CNNs in Legacy Surveys reach 93 to 94% recall on held-out data but only about 65% precision in a blind search after human inspection; plan on the lower figure and report both.
2. No published ring, merger or rare-morphology search that I could reach gives a Poisson upper limit with a completeness correction; Sandoval 2024 gives a Bayes-factor 95% limit with no completeness term in its abstract, so our limit would be more careful than the field norm.
3. Space Warps is the model for the human stage: plant known positives in the review stream, score the reviewer on them, and quote simulated-training completeness (over 90%) separately from known-object recovery (about 65%).
4. Unsupervised HSC anomaly detection (Storey-Fisher 2021) gives about 13,000 anomalies with no stated purity and no planted-object recovery; artefacts are the likely contamination.
5. VERIFIED only at abstract or snippet level; UNVERIFIED: all method sections, the SuGOHI-X versus HOLISMOKES arXiv ids, the Swin paper authors, any HST COSMOS or JWST ML ring search (not found).

## Round 10 (2026-12-17): how MER detects and deblends close sources, and a model for close-pair completeness

Method: arXiv HTML pages read through a summariser (it sees about 100,000 characters per call, so I read the DR1 MER paper in three chunks, characters 0 to about 217,000 in total, but the summariser is not a literal read and its section numbers should be checked), the ASTErIsM paper on ar5iv (first 100,000 of about 116,000 characters), the SourceXtractor++ use-case paper, and the ESA data-product pages. Nothing was installed or run. Things already in rounds 1 to 9 (Table 1 VIS values, SPURIOUS_PROB numbers, round 4 injection tests, the Q1 dwarf injection) are not repeated. Anything not read at the source is marked UNVERIFIED.

### R10.1 Which papers describe the pipeline, and what each one gives us

- **Q1 MER paper, Romelli et al., arXiv:2503.15305.** Read in round 3. Detection plus deblending, tuned on True Universe. Gives no separation limit.
- **DR1 MER paper, arXiv:2611.17832 (about 217,000 characters; I got through all of it in three chunks, via the summariser).** The authoritative text for what DR1 did. What it says about our topic: deblending is done separately in VIS and NIR by a dedicated component "based on ASTErIsM" with two topometric clustering algorithms (Sect. 2.3); VIS and NIR results are then merged into one list and one segmentation map. Sect. 6.1 compares tile 102020534 (wide) with nine overlapping EDF-South deep tiles at a 0.3 arcsec match radius: 96,704 of 114,810 wide objects have a deep counterpart, so 18,106 (about 16%, my division) do not. The authors conclude the matching points to over-deblending in the wide and under-deblending in the deep data, blame diffraction spikes, different S/N, diffuse NIR features and unmasked bad pixels, and say a smaller "deblender scale factor" fixes some critical cases but over-deblends others. They call tuning wide and deep settings separately "an active research area" for DR2. This is the only place I found where the MER team itself admits both failure directions, and it is a field-level statement, not a pair-level one.
- **ASTErIsM paper, Tramacere, Paraficz, Dubath, Kneib and Courbin 2016, MNRAS 463, 2939, arXiv:1609.06728 (VERIFIED, ar5iv text, first 100,000 characters).** See R10.2. Note: my first guess at the arXiv id (1511.02761) was wrong; it is a black-hole paper. Use 1609.06728. The code was announced at github.com/andreatramacere/asterism; I did not open it and whether the Euclid-adapted deblender equals it is UNVERIFIED.
- **SourceXtractor++.** The two papers people cite are proceedings in ASP Conference Series 527 (ADASS XXIX, 2020): Bertin et al., p. 461, "The SourceXtractor++ Software", and Kümmel et al., p. 29. I found no arXiv version and read only the ADS abstract of the first (a ground-up redesign of SExtractor with multi-object, multi-epoch model fitting configured in Python). The companion paper I did read is Kümmel et al. 2022, arXiv:2212.02428 ("Using the SourceXtractor++ package for data reduction"): it says SourceXtractor++ is used for Euclid object detection and was chosen for Sersic and Disk+Sersic fitting, but it does not state thresholds, a deblending recipe, a minimum separation or a flux ratio. A Euclid Morphology Challenge paper (arXiv:2209.12906, search summary only, UNVERIFIED) says its detection stage follows the same procedure as SExtractor 2. So the detection and deblending physics in SE++ itself is not documented in any paper I could read; the documentation site would be next.
- **MER morphology cookbook (Q1 DPDD page, VERIFIED text).** Objects descended from one parent by deblending form a single Sersic fitting group (capped at 150 objects), and bright stars make huge groups because deblending creates objects along spikes and in saturated cores. Useful as proof that the parent ID is kept and that over-deblending along spikes is routine.

### R10.2 What ASTErIsM actually does (and does not say)

VERIFIED from the ar5iv text:
- Two stages. DBSCAN finds source clusters on the image with a box of half-width 1 pixel and the summed flux in the box as density. Then DENCLUE deblends confused sources: the image is convolved with a Gaussian kernel, each pixel is hill-climbed to a local density attractor, attractors are grouped (again with DBSCAN), and pixels sharing a group form one sub-source.
- Parameters: kernel bandwidth h is about 0.1 times r_max in the text and 0.15 times r_max in the deblending example (Table 3), and the hill-climbing threshold is 0.01 there. r_max is the extent of the cluster being deblended. Sub-sources are accepted by a minimum pixel count, a maximum pixel count and a minimum sub-cluster flux relative to the parent; no numeric values are given in the text I saw.
- Data: SDSS g, r, i stamps of 100 by 100 pixels from Galaxy Zoo 2, for elliptical versus spiral classification (about 93% accuracy). No simulated data, no HST images.
- Blend test: only one qualitative figure (two sources "separated by a few pixels"). No minimum separation, no flux-ratio limit, no completeness or contamination for blends, and SExtractor is not compared.

What this means: the method paper gives no separation or flux-ratio limit, so no one can read a limit off the literature. One inference of mine, not a statement in any paper: because h scales with r_max, the smoothing scale grows with the size of the parent. A faint compact secondary inside the parent of a large bright galaxy is smoothed with a wide kernel and is more likely to be absorbed into the primary than the same pair isolated on blank sky. Euclid may have changed the scaling when it adapted the code (UNVERIFIED).

### R10.3 Close-pair behaviour: what is known and what is not

Published, VERIFIED unless marked:
- Detection step: VIS segmentation filter FWHM 2.4 pix (0.24 arcsec), threshold 0.9, min area 10 pix, core threshold 1.3 (rounds 3 and 6). My arithmetic: a Gaussian PSF of FWHM 0.20 arcsec smoothed by a 0.24 arcsec Gaussian has FWHM about 0.31 arcsec, and two equal Gaussians show a dip between them only when separated by more than about 0.85 of that FWHM (the 2 sigma rule), so about 0.26 arcsec in the filtered detection image. Below roughly 0.3 arcsec two equal compact sources are one blob in detection. The deblender may see the unfiltered image (UNVERIFIED), so this is an upper bound on what is lost, not a measured limit. The minimum area of 10 pixels (0.1 square arcsec) is small, so a secondary needs only a small core above the thresholds.
- Resolution claim: a Euclid-LSST synergy paper (arXiv:1710.08489, search summary, UNVERIFIED) says VIS can resolve peaks about 0.3 arcsec apart. That is a statement about optics, not about MER.
- Failure direction documented by MER: spiral arms and clumps are over-deblended (Q1 paper Fig. 5), spikes make false objects, and wide tiles are over-deblended against deep tiles (DR1 Sect. 6.1). The one stated risk for faint companions is under-deblending in the deep data. So for our pairs, the documented risk at 0.3 to 2 arcsec is false pairs from clumps in a ring, not lost pairs; lost pairs are the undocumented direction.
- The only MER injection test that I found named is in DR1 Sect. 3.7.2 (a tool called Cornifer, injecting synthetic galaxies and stars into VIS, NIR and EXT data). The summariser reports only that recovered photometry shows "no major issues" below the 5% level, with no numbers on counts, magnitudes, crowding or blends, and the full description deferred to Kong et al., in prep. So there is no published detection completeness from that test. Whether it injected close pairs is not stated.
- Euclid simulation-based blend work I found is about shear, not MER detection: Voigt 2026 (MNRAS 545, staf2136, VERIFIED abstract) shows undetected faint galaxies (fainter than the VIS limit of 24.5, down to about 27) within about 1 arcsec (0.79 to 1.25, 68% range) of a bright galaxy bias shear by a multiplicative -0.008 in the baseline. It says nothing about whether a detected secondary is split. The earlier Euclid preparation IV (arXiv:1902.00044) shows weak versus strong deblending trade-offs (search summary, UNVERIFIED). The Flagship catalogue paper (arXiv:2405.13495) is a catalogue description; I did not find a Flagship-based test of MER pair recovery. The True Universe tuning of the deblender is described in the Q1 paper only as minimising over- and under-deblending against a truth segmentation map, no numbers. The Scientific Challenge 8 is named in DR1 Sect. 2.6.3 only for the star-galaxy classifier (VERIFIED via summariser), and the spurious-source model is trained on pre-launch simulations (Sect. 2.7).
- Fabricius et al. (round 2, arXiv:2511.02988): most secondary nuclei are under 0.5 arcsec and 72 are unresolved at 0.18 arcsec, found by residual fitting on top of MER hosts, not by MER catalogue rows. This shows the human-visible companion population at 0.2 to 0.5 arcsec is in the image but not in MER as separate rows. UNVERIFIED how many of them have two MER rows.
- Flux ratio: no paper gives a limit. The core threshold of 1.3 sigma against a detection threshold of 0.9 is described as a guard against splitting galaxy outskirts, so a secondary must have a peak above the core threshold on top of the primary's wings to become its own source. That is my reading of the purpose stated in round 3, not a quoted rule.

### R10.4 DET_QUALITY_FLAG: what is known exactly

Only partly verifiable; I could not open the bit table.
- VERIFIED value meanings, from the Q1 AGN paper (arXiv:2503.15320, Sect. 2.1.1, via the summariser): 0 means no problem, 2 means sources blended together, 512 means inside an extended-object area. It keeps 0, 2 and 512 as "good flags" together with the spurious and band flags and says that cut removed about 32% of the data (search summary, UNVERIFIED in the text). The paper calls the column binary and lists close neighbours, bad pixels, blending and saturation among what it can mark, without a bit-by-bit list. So the earlier note "1 = bad pixels or contamination by close neighbours" (round 2) is not confirmed by this source and stays UNVERIFIED.
- VERIFIED: POINT_LIKE_FLAG is defined as POINT_LIKE_PROB above 0.96 and DET_QUALITY_FLAG equal to 0 (Q1 morphology cookbook). So a clean point-like selection drops every blended object (value 2 included).
- VERIFIED via the summariser, DR1 MER paper: objects in saturated centres and along diffraction spikes are marked in DET_QUALITY_FLAG (Sects. 2.6.2, 2.8, 6.1); the flag chooses the Sersic fitting area (bright saturated stars get a limited area). So the flag mixes blend, saturation and spike information in one integer.
- Cut that matters for us: the DR1 white-dwarf paper uses det_quality_flag < 3 (search summary, UNVERIFIED). Read as bits, that keeps 0, 1 and 2 and so keeps blended sources but removes 512. A cut of equal to 0 removes the blended ones we want. So for the pair search do not use equal to 0; also do not drop value 2 (blended), because that is the flag most likely to sit on a pair that MER did detect as blended but still split.
- Not found: any ESA page that spells out the bits. The DPDD card for the final catalogue (euclid.esac.esa.int/msp/dpdd/live/merdpd/dpcards/mer_finalcatalog.html) renders only a placeholder in my fetch, so the column text is in the schema file (mer/euc-mer-FinalCatalog.xsd) or the page source (_sources/merdpd/dpcards/mer_finalcatalog.rst.txt, not opened). The DR1 photometric masks paper (arXiv:2611.16602) says the MER mask bits are in the MER data model by Kümmel et al. 2026 and names only bit 13 of the background-subtracted mosaic mask (persistence), which is a different flag. The DR1 MER paper does not give DEBLENDED_FLAG or PARENT_VISNIR in the text seen (round 6), and the DPDD card did not show them either.

### R10.5 A defensible model for MER close-pair completeness (for our injection test)

There is no published curve, so the model below is a structured guess with the inputs that are known. It is my synthesis and every number in it is a prior to be checked by our injections or by comparing with HST or JWST positions in COSMOS.

Separation regimes, with the argument for each:
1. Under about 0.3 arcsec (roughly the PSF width): treat as one source. Detection smoothing (my arithmetic in R10.3) merges equal peaks below about 0.26 to 0.3 arcsec. Expected MER outcome: one row, probably with DET_QUALITY_FLAG not set, because it is not recognised as a blend. Pair completeness near zero. Fabricius found these with residual fitting, not with MER.
2. About 0.3 to 0.6 arcsec: transition. Two equal compact peaks can be split by the deblender, but the outcome depends on the parent size scale (h scales with r_max, R10.2), the flux ratio and S/N. Model as a logistic in separation with a 50% point near 0.4 to 0.5 arcsec for equal-flux point-like pairs at high S/N, shifting to 0.6 to 0.8 arcsec for large parents or flux ratios above 3 to 1. These two numbers are my guess, not from a source.
3. About 0.6 to 2 arcsec: normally split when both components are above the detection and core thresholds. Failure modes: (a) faint secondary below core threshold on the wing of the primary is merged into the primary, more likely for flux ratios above about 5 to 10 (unquantified, no paper); (b) a ring or clumpy secondary is shredded into three or more sources, producing false extra rows; (c) a secondary in a bright galaxy's extended-object area gets 512 and may be dropped by a cut. Completeness for equal-flux pairs of S/N above 10 should be high, but a number cannot be quoted; use the injection result.
4. Faint end: with the VIS detection threshold of 0.9 sigma per pixel after smoothing and a 10-pixel minimum area, the completeness at the faint end is set by flux and not by separation; the wide-survey VIS limit of I_E = 24.5 (10 sigma, extended) is the nominal point (round 1), and the DR1 team says the 0.5 SPURIOUS_PROB cut is too aggressive (R7.4), so use 0.7 and report 0.5 as a sensitivity.

What the injection test should therefore report, so it can be compared with this model:
- Outcome classes per injected system: two matched rows, one merged row, three or more rows (shredded), none; plus DET_QUALITY_FLAG and DEBLENDED_FLAG values on the returned rows (so the flag meanings in R10.4 get measured, not assumed).
- Axes: separation at 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.6 and 2.0 arcsec (finer steps between 0.3 and 0.8 where the model puts the transition), flux ratio 1, 2, 5 and 10, secondary magnitude across the 21 to 25 range, and primary size (compact versus a 2 arcsec Kron-radius galaxy), because R10.2 predicts a size dependence.
- Control: a re-detection of the real tile at the same positions, to compare with the MER catalogue rows we already have; if our SE++ stand-in does not reproduce the existing MER pair counts at 1 to 2 arcsec, it is not a valid stand-in (my suggestion).
- Statement for the paper: our number is completeness of a re-detection with the published VIS parameters and our deblending, not of the official MER deblender, whose scale factor and settings are not public (R6.4). Treat it as an upper bound at the transition, because real compact companions in galaxy discs are fainter, extended, and more often merged than planted point-like cores.
- External check: COSMOS, where HST ACS and JWST positions exist, using MER pairs in the deep and wide catalogues; the DR1 COSMOS validation paper (arXiv:2611.16825) has Sect. 5.3 (blending) and 6.4 (deblending accuracy) that I still did not see; this remains the best published place for real failure evidence.

### R10.6 Still open after round 10

- The bit-by-bit DET_QUALITY_FLAG table (read the schema xsd or the Segmentation Map card, or the MER data model, Kümmel et al. 2026).
- Cornifer injection details (Kong et al., in prep) and whether pairs were injected.
- The DR1 value of the deblender scale factor, whether ASTErIsM in Euclid is the public github code, and any Euclid MER True Universe pair test.
- SourceXtractor++ documentation for its own deblending, since no paper states it.
- DR1 COSMOS validation Sects. 5.3 and 6.4.

### R10 summary for us

1. Pipeline papers: MER Q1 (2503.15305) and DR1 (2611.17832) for what runs; ASTErIsM (arXiv:1609.06728) for the deblender; SE++ only as ADASS proceedings (Bertin et al. and Kümmel et al. 2020) plus Kümmel et al. 2022 (2212.02428). None gives a minimum separation or flux-ratio limit.
2. ASTErIsM is DBSCAN plus DENCLUE with a kernel that scales with parent size (0.1 to 0.15 r_max); no blend completeness was tested on simulations there, so a faint secondary in a big bright galaxy is more likely merged (my inference).
3. MER admits over-deblending in wide data and under-deblending in deep data (DR1 Sect. 6.1); the Cornifer injection test (Sect. 3.7.2) reports photometry only; no Flagship or True Universe pair-recovery numbers were found.
4. DET_QUALITY_FLAG: 0 clean, 2 blended, 512 extended-object area are verified values; the bit table and the meaning of 1 are not; do not use equal to 0 for pair work, and POINT_LIKE_FLAG already requires 0.
5. Working model: one source under about 0.3 arcsec, transition 0.3 to 0.8 arcsec with size and flux ratio dependence, normally split above that unless the secondary is faint or a ring is shredded; all numbers are priors to be replaced by our injection outcomes.

## Round 11 (2026-12-17): MER close-pair completeness, ring rates at z about 1, and ML completeness for rare Euclid morphologies

Method: I read rounds 1 to 10 first and do not repeat them. This round used web search summaries and arXiv abstract pages (title, authors, date and journal reference checked on the abstract page for every entry below), plus one HTML read of the first 100,000 of about 188,000 characters of the DeepDISC-Euclid paper through a summariser. I read no other paper body. Anything not seen at the source is marked UNVERIFIED. A follow-up pass the same day read the HTML text of Gasparetto and DeepDISC-Euclid (first 100,000 characters of DeepDISC, most of Gasparetto) and the abstract pages of Nestor Shachar and Elagali 2018, and took the Smirnov volume and pages from Crossref. The honest headline is that two of the three questions still have no direct published answer, and I say so under each.

### R11.1 (a) MER deblending completeness for close pairs

Still no published completeness curve against separation at 0.3 to 2 arcsec. One new paper gives indirect numbers, and one open item from round 10 did not close.

**Jiang, Shen, Merz, Lin, Liu, Pan, Zhuang, Roster, Salvato, Siudek and Stevens 2026, "DeepDISC-Euclid: Source Classification and Photometric Redshifts in Euclid Deep Field North With a Pixel-Level Deep Learning Approach", arXiv:2604.03182 (v1 3 April 2026, v2 13 April 2026; no journal reference on the arXiv page).**
A pixel-level detector (DeepDISC) run on nine-band Euclid Deep Field North images. Measured against the MER catalogue as truth, 93.1% of MER sources with SPURIOUS_FLAG = 0 (9,713,747 of 10,430,497) are recovered within 0.5 arcsec. Recall is above 95% for 19 < I_E < 26 and precision above 85% for 17.5 < I_E < 25.5, and both fall at the bright and faint ends. At I_E > 24 about 20% of one class of detections and 8% of another are artefacts, and 9.2% (279 of 3,017) of the DeepDISC-only faint detections are multiple detections at nearly the same position. Against a JWST catalogue over about 400 arcmin2 the purity is about 90% (54,413 of 60,146 matched within 0.5 arcsec). The DeepDISC catalogue has about 30% more sources than MER, which the authors attribute at least partly to better deblending of close companions, because it uses all bands at once. They say deblending is "somewhat randomly" successful in both pipelines, and they do not state a minimum separation. The 93.1% (Sect. 3.4, 0.5 arcsec matching radius) and the roughly 30% more sources (13,355,031 against MER, Sect. 3.4, attributed at least partly to better deblending of close companions) are confirmed in the text. Sect. 3.1 adds that MER deblending was not refined, so DeepDISC may deblend well or badly, and that it deblends blended sources of different colours more readily because it uses all bands. The rest after the first 100,000 characters I did not read.
What this changes for us: it is the first published, large-sample statement that MER misses close companions that a multi-band detector can find, so the undocumented direction in round 10 (lost pairs) is real and is of order tens of percent of sources overall, not a rounding error. It is a source-level number, not a pair number, and it counts MER as truth for recall, so it cannot give MER's own completeness. I will treat it as a reason not to assume MER pair completeness near 100% at 0.6 to 2 arcsec, and as a second reference detector for the injection test (a pair recovered by DeepDISC but not by MER is a MER loss). The 0.5 arcsec matching radius they use is wider than the 0.15 arcsec I planned for nucleus matching, so a pair match must be defined by my own tolerance.

**Gasparetto et al. 2026, "Euclid Data Release 1 (DR1). Multi-band photometry validation on COSMOS extragalactic sources", arXiv:2611.16825 (v1 12 November 2026, intended for the A&A DR1 special issue, no journal reference).**
It compares DR1 photometry against COSMOS2025 (JWST-based) fluxes, medians mostly within 10%, best for bright, isolated sources. I have now read the HTML text. Sections 5.3 ("Effect of blending") and 6.4 ("Deblending accuracy") exist as numbered in round 10. Section 5.3 uses DEBLENDED_FLAG (1 means the source was contaminated by neighbours in the detection image and then separated) with a 0.1 arcsec cross-match radius. About 40% of the matched spec-z galaxies in the deep catalogue have the flag set, against about 20% for photo-z. The authors call the deep DR1 deblending configuration suboptimal, a known OU-MER issue, and show an isolated galaxy that was not deblended in deep data because of extended halos. Deblended objects have larger flux offsets, most for aperture photometry and little for Sersic and template fitting. Section 6.4 repeats this and says the deep tiles were reprocessed with a retuned configuration, with a deeper analysis still under way. Neither section gives separations in arcsec or a pair completeness.
What this changes for us: it is real evidence that MER deblending in deep data was not tuned in DR1 and fails on extended halos, which matters for rings, but it is a photometry study with no separation-binned recovery. I should still not use it as a completeness number. I read these sections through a summariser, so I quote nothing from them without a direct read.

I also ran a search for Euclid close-pair or lensed-quasar completeness. It returned only the Q1 MER paper, the overview paper and the lens papers already cited, so I record that as a negative result.

### R11.2 (b) Ring galaxy rates and number densities at z about 1 and beyond

No observed volume density of collisional rings at z about 1 from HST, JWST or Euclid turned up beyond Lavery 2004 (round 1). I searched for COSMOS-Web and CANDELS ring catalogues and found none. What I can add is a corrected attribution and two constraints on how the rate evolves.

**Smirnov and Reshetnikov 2022, "The luminosity function of ringed galaxies", MNRAS (DOI 10.1093/mnras/stac2549), arXiv:2209.06875 (VERIFIED: arXiv abstract page, submitted 14 September 2022; MNRAS 516, issue 3, pages 3692 to 3700 from Crossref).**
This resolves the unrecorded authors in round 1. SDSS luminosity functions of polar-ring and collisional-ring galaxies (Schechter fits); collisional rings peak at brighter luminosities. From published deep-field data, the density of ringed galaxies rises up to z about 1 roughly as (1+z)^m with m of at least 5.
What this changes for us: it is a re-analysis of the same deep-field ring counts that underlie Lavery et al., so it is not an independent second measurement. I should not count Lavery 2004 and this paper as two data points for the (1+z)^5 scaling, which round 1 did. The factor of about 45 at z = 1.14 stays an upper-end prior.

**Yuan, Elagali, Labbe, Kacprzak, Lagos, Alcorn, Cohn, Tran, Glazebrook, Groves, Freeman, Spitler, Straatman, Fisher and Sweet 2020, "A giant galaxy in the young Universe with a massive ring", Nature Astronomy (DOI 10.1038/s41550-020-1102-7), arXiv:2005.11880 (VERIFIED on the arXiv abstract page).**
A massive collisional ring candidate at z = 2.19, with an intruder galaxy nearby. The authors conclude that massive collisional rings were as rare 11 Gyr ago as they are today.
What this changes for us: this pulls against the steep (1+z)^5 growth. Elagali et al. 2018 (round 2, arXiv:1807.08251) is an EAGLE study: about 83% of its rings come from interactions and 17% are long-lived barred rings. Its abstract says only that the EAGLE ring number density is in broad agreement with observations and gives no value. A search summary also claimed a roughly constant formation rate and a ZFOURGE-COSMOS number density at 1.8 < z < 2.8 in its Figure 4; I read the paper's text on 2026-12-17: the Figure 4 caption confirms a new visual measurement in ZFOURGE-COSMOS at 1.8 < z < 2.8 (to be reported in Yuan et al., in prep.), but gives no number in the text, so the value itself stays UNVERIFIED. For the rate argument I now have two incompatible priors: growth by a factor of tens to z = 1.14 (Lavery, Smirnov and Reshetnikov, volume density of all rings) and roughly constant (Yuan, Elagali, for massive collisional rings). The expected number of twin-ring systems in our area spans more than an order of magnitude, so I will present the expected count as a range and not as a single prediction.

**Nestor Shachar et al. 2025, "A large-scale ring galaxy at z = 2.2 revealed by JWST/NIRCam: kinematic observations and analytical modelling", arXiv:2503.00839 (VERIFIED on the arXiv abstract page: 27 authors, first author A. Nestor Shachar, v1 2 March 2025, v2 8 June 2025; no journal reference on the page, so I cannot confirm ApJ).**
The galaxy is zC406690. A clumpy ring of about 2e10 Msun and radius 4.6 kpc with ordered rotation, plus an undetected central component of about 8e10 Msun; the abstract gives no formation mechanism and does not call it collisional. The main claim is structural: kinematics prefer a massive ring over a flux-only ring on a faint disc. The z = 2.196 value is from the search summary, the abstract says z = 2.2. Perna et al. (round 2, arXiv:2512.14874) cite it for exactly that ambiguity.
What this changes for us: it fills one of the unread JWST items from round 2 and shows that ring-like clumpy discs at z about 2 can be secular. For us a ring alone does not prove a collision; the nucleus pair and the companion matter.

**Fernandez, Sillero, Alonso and Tissera 2024, "A catalog of ringed galaxies in the TNG50 simulation: Analysis of their properties and structure", arXiv:2411.15682 (v1 24 November 2024, to be published in A&A per the arXiv page, so no journal reference yet).**
807 ringed galaxies at 0.01 < z < 0.1 with M* above 1e9 Msun: about 59% inner ring, 22% partial, 12% outer, 7% both inner and outer.
What this changes for us: nothing for collisions. It is a low-redshift secular-ring statistic; the 7% "both rings" are inner plus outer rings of one disc, not twin rings around two nuclei, and I must not read it as a double-ring fraction.

### R11.3 (c) CNN and anomaly searches in Euclid Q1 that report completeness against flux or brightness

I found no Euclid Q1 CNN or anomaly search for rings, collisional rings or double nuclei that reports completeness against flux. The nearest numbers come from lens, arc and detection papers.

**Bazzanini et al. (Euclid Collaboration) 2025, "Euclid Quick Data Release (Q1). Searching for giant gravitational arcs in galaxy clusters with mask region-based convolutional neural networks", arXiv:2511.03064 (v1 4 November 2025, v2 3 March 2026, accepted by A&A, manuscript aa57590-25; VERIFIED on the arXiv abstract page).**
A Mask R-CNN trained on over 4,500 simulated cluster images and tested on 500 more: precision 76% and recall 58% on the simulated test set. On real Q1 clusters it recovers 66% of visually confirmed arcs above the training area threshold, with some false positives and difficulty with smaller, fainter arcs.
What this changes for us: a simulation-trained segmentation CNN on Euclid data where recall on real objects (66%) is not far from simulated recall (58%), but only above an area threshold. Two lessons. First, the real-versus-simulated gap is not always in the same direction as in the lens-finder paper (2512.05899, 92% falling to 50%); so my pessimistic bracket for C should not be assumed to be one-sided. Second, recall is stated above a size cut, and for us the equivalent is a ring-size and nucleus-brightness cut that I must state with the completeness number.

**Lines, Li, Collett, Holloway, Nightingale, Rojas, Verma and Walmsley 2025, "The revolution in strong lensing discoveries from Euclid", Nature Astronomy (DOI 10.1038/s41550-025-02616-5), arXiv:2508.14624 (submitted 20 August 2025; VERIFIED on the arXiv abstract page; the arXiv version is the accepted manuscript).**
Review-style summary: about 500 high-quality lens candidates in Q1 (0.45% of the survey area) through ML, citizen science and expert inspection; lenses are about 1 in 10,000 massive galaxies; over 100,000 expected over the mission. The abstract gives no completeness figure.
What this changes for us: a comparable rarity (1 in 10,000), which is the same order as the 0.01% ring fraction in the Cosmic Owl paper. It shows that a search for a 1e-4 population in Euclid is routine when ML, citizen vetting and experts are combined. It adds no completeness number.

**Bickley, Wilkinson, Ferreira, Ellison, Bottrell and Jyoti 2024, "The effect of image quality on galaxy merger identification with deep learning", MNRAS (accepted), arXiv:2409.17081 (submitted 25 September 2024; VERIFIED on the arXiv abstract page).**
CNNs trained to find simulated post-mergers at the image quality of SDSS, DECaLS, CFIS, HSC-SSP and LSST. Success depends on depth and resolution; recovery generally rises with depth, with only marginal gain beyond point-source depths of about 25 mag; a network trained on one image quality can sometimes work on another. A search summary says Euclid was not tested because the simulation's softening length dominates over the Euclid PSF at most redshifts (UNVERIFIED in the text).
What this changes for us: the one study I found that measures recovery against depth for a merger-class CNN, and it says that gain flattens near 25 mag. It supports reporting our completeness as a curve against secondary magnitude and flagging that simulations with coarse softening cannot represent Euclid resolution, so a planted-image approach with real VIS PSFs is the correct choice and not a shortcut.

**Euclid Q1 merger classifier, La Marca et al. (round 1, arXiv:2503.15317), catalogue note (search summary, UNVERIFIED).**
A Zenodo catalogue entry (https://zenodo.org/records/17087034, not opened) says completeness and purity depend on redshift, stellar mass and the probability threshold, with no single value.
What this changes for us: no number to borrow; it confirms that no Q1 merger-CNN completeness against flux is published in a form I can reach.

**Checked and found not relevant.** EuclidFM, arXiv:2611.25080 (Vojoudi Salmani et al., submitted 18 November 2026): a masked-autoencoder embedding of 90,258 Deep Field sources; the abstract has no anomaly or rare-morphology test. Mas-Buitrago et al., arXiv:2609.08962: cluster morphology with Zoobot vote fractions, no rings and no rare classes in the abstract. Neither changes anything.

### R11.4 What changes in my completeness estimate

1. For the MER step I should not use a prior of near 1.0 above 0.6 arcsec. DeepDISC finds about 30% more sources than MER and credits better deblending, so I will carry a MER pair completeness range (for example 0.6 to 0.95 for equal-flux pairs at 0.6 to 2 arcsec) until my injections replace it. These numbers are my own bracket, not from any paper.
2. For the ML step the published real-versus-simulated gap goes both ways (lenses 92% to 50%; arcs 58% simulated to 66% real above a size cut). I will bracket C by running my planted test and an independent real-object check, and not assume the planted value is an upper bound.
3. For the rate comparison I will give the expected twin-ring count as a range, because the redshift evolution is disputed (steep growth versus constant).
4. The pair-match tolerance has to be stated with every completeness number, since DeepDISC matches at 0.5 arcsec and my planned tolerance is 0.15 arcsec.

### R11.5 Still open after round 11

- Gasparetto et al. 2611.16825, a direct read of Sections 5.3 and 6.4 (they exist; I only have summarised chunks) and its appendices for any separation statement.
- DeepDISC-Euclid, the text after the first 100,000 characters (parts of Sects. 4 to 5) for any separation-binned statement.
- Elagali et al. 2018 Figure 4 and the ZFOURGE number density (the abstract has no value).
- The ApJ reference for Nestor Shachar et al. 2025 (none on arXiv).
- A direct measurement of ring or twin-ring density at z about 1 in COSMOS, HST or JWST (not found).

### R11 summary for us

1. No published MER completeness against pair separation exists yet; DeepDISC-Euclid (arXiv:2604.03182) shows a multi-band detector finds about 30% more sources than MER (93.1% of MER sources recovered at 0.5 arcsec), so MER loses companions.
2. Smirnov and Reshetnikov (arXiv:2209.06875) re-analyse the same deep-field counts as Lavery 2004, so the (1+z)^5 growth is one result and not two; Yuan et al. 2020 (arXiv:2005.11880) argue massive collisional rings were as rare at z = 2.2 as today.
3. No HST, JWST or Euclid paper gives a collisional or twin-ring number density at z about 1; the expected count must be given as a range.
4. No Euclid Q1 ring or merger CNN reports completeness against flux; the closest numbers are a Q1 arc Mask R-CNN (arXiv:2511.03064, recall 58% simulated and 66% real above a size cut) and a merger-CNN depth study (arXiv:2409.17081, gain flattens beyond about 25 mag).
5. Verified on arXiv abstract pages: 2604.03182, 2611.16825, 2511.03064, 2508.14624, 2409.17081, 2209.06875, 2005.11880, 2411.15682, 2611.25080, 2609.08962. UNVERIFIED: the Elagali ZFOURGE value, the Zenodo merger catalogue note, the Nestor Shachar ApJ reference, and everything beyond the first 100,000 characters of DeepDISC-Euclid. Newly verified in the follow-up: 2503.00839 title, authors and dates, Smirnov MNRAS 516, 3692, Gasparetto Sects. 5.3 and 6.4, DeepDISC 93.1% and 30%.

## Round 12 (2026-12-17): what a confirmed candidate looks like in X-ray and radio, and what activity rate to expect

Scope: (a) X-ray luminosity and AGN fraction of rings and of the Infinity galaxy, (b) radio detection fractions of ring and merger systems at z about 1 and the VLA-COSMOS 3 GHz depth in luminosity terms, (c) whether anyone else has listed Infinity-like or Owl-like candidates since the Infinity paper. This is meant to feed the ranking bonus in `docs/XRAY_RADIO.md`. I did not repeat rounds 1 to 11. VERIFIED means I saw authors, date and identifier on the arXiv abstract page or arXiv API record this round. A number marked "my arithmetic" is not from a paper. No paper body was opened this round; everything below is abstract level unless I say otherwise.

### R12.1 (a) X-ray and AGN activity in rings and in the Infinity galaxy

**Infinity galaxy follow-ups, searched again.** An arXiv API query for "Infinity galaxy" or "Cosmic Owl" anywhere in the record returns four papers: the two van Dokkum et al. papers (2506.15618, 2506.15619), the Cosmic Owl paper (2506.10058) and Schleicher et al. 2026 (2603.24550, already in round 3). A web search for a Chandra or JWST follow-up with a new X-ray number found nothing newer than the two 2025 papers and the Chandra press release (chandra.si.edu/photo/2025/infinity, seen as a search hit only, UNVERIFIED). So the X-ray numbers for the template remain the round 1 ones: 6.7e43 erg/s (0.5 to 10 keV), flux 9.3e-15, unresolved pair. I found no second Chandra paper and no resolved X-ray image of the two nuclei.

**Li, Emonts, Cai et al. 2025, "The Cosmic Owl: Twin Active Collisional Ring Galaxies with Starburst Merging Front at z=1.14", ApJ (doi 10.3847/1538-4357/ae3c10), arXiv:2506.10058 (v1 11 June 2025, v2 19 February 2026; VERIFIED on the arXiv page, 15 authors).**
The abstract says JWST grism spectra show both galaxies host an AGN and a bipolar radio jet from one AGN reaches the merging front. The abstract gives no X-ray luminosity and does not mention Chandra, and it gives no radio luminosity. So the "AGN in both rings" claim is spectroscopic, not an X-ray result. The X-ray and radio numbers I carry for this object come from the van Dokkum papers (round 1).
What this changes for the ranking bonus: the two papers describing the same object disagree in kind about the evidence. One source of AGN evidence is an optical or near-IR broad or high-ionisation line, the other is X-ray plus radio. A candidate with an X-ray or radio source is therefore one route to an AGN flag, not the only one. In `XRAY_RADIO.md` I would state that the bonus is for "an AGN-like counterpart at the position" and does not require both channels.

**La Marca, Margalef-Bentabol, Wang et al. 2026, "The major merger-active galactic nucleus connection up to the cosmic noon", A&A 708, A373, arXiv:2602.19997 (submitted 23 February 2026; VERIFIED on the arXiv page). Note this is a different paper from the Q1 classifier paper, 2503.15317, from round 1.**
COSMOS with JWST imaging, z = 0.5 to 2, stellar-mass-limited sample, mergers found with CNNs, AGN by X-ray, mid-IR colours and SED fitting. AGN are more common in mergers than in matched non-merger controls: excess factor about 2.5 for X-ray AGN, about 1.3 for mid-IR AGN and about 1.1 to 1.2 for SED AGN. The merger fraction rises with AGN luminosity and exceeds 50% above about 1e46 erg/s.
What this changes for us: this is the best number I have for how much an X-ray source should raise a merger candidate. A factor of 2.5 in the X-ray AGN rate is a modest likelihood ratio, not a discriminator. At the Infinity galaxy's 6.7e43 erg/s the merger fraction is well below the 50% reached at 1e46 (my reading of the abstract; the curve itself I did not see). So X-ray should be a small bonus. A large bonus would only be justified for L_X above about 1e45, which Chandra COSMOS would see but our candidates will rarely have.

**Lackner, Silverman, Salvato et al. 2014, "Late-stage galaxy mergers in COSMOS to z~1", AJ 148, 137 (DOI 10.1088/0004-6256/148/6/137, volume and page inferred from the DOI), arXiv:1406.2327 (submitted 9 June 2014; VERIFIED on the arXiv page).**
About 5% of mass-complete galaxies (log M above 10.6, 0.25 < z <= 1) are late-stage mergers; the merger fraction grows as (1+z)^3.8 (plus or minus 0.9). In zCOSMOS-matched systems, late-stage mergers have X-ray AGN activity about twice that of controls. Including wider pairs, about 20 plus or minus 8% of AGN activity is linked to close encounters or mergers.
What this changes for us: an independent factor of about 2 for X-ray AGN in late-stage mergers, consistent with La Marca's 2.5. Both say that about 80% of X-ray AGN are not in mergers, so a missing X-ray source cannot be evidence against a merger, which fits the rule in `XRAY_RADIO.md`.

**Wolter, Fruscione and Mapelli 2018 (arXiv:1806.02746) and Salvaggio, Wolter, Belfiore et al. 2023 (arXiv:2303.15502; VERIFIED in the arXiv API listing, title and authors only).**
Wolter was in round 5. The Cartwheel paper reports the largest bright ULX population known in one galaxy, with about a third of the ULXs variable. Both are local objects with many point sources at 1e39 to 1e40 erg/s.
What this changes for us: nothing at z = 1, where those sources are 3 to 4 orders of magnitude below Chandra COSMOS. It confirms that a ring starburst cannot produce an X-ray detection at our distance, so a detection means an AGN. That strengthens the argument for a bonus but does not change its size.

**AGN rate among rings, direct measurement.** Only polar-ring studies give a fraction. Smirnov and Reshetnikov 2020, "Active galactic nuclei among polar-ring galaxies", Astronomy Letters 46, 501 (arXiv:2010.03349; VERIFIED on the arXiv page), report an excess of Seyferts and LINERs among SDSS polar-ring galaxies; the abstract has no number. A search snippet attributes about 5 of 8 and 7 of 10 AGN to two older small polar-ring samples (astro-ph/0011350 and 1312.5275; titles seen in the API listing only, UNVERIFIED numbers). A 2026 SDSS paper (arXiv:2604.24471, Dobrycheva, Vavilova and Kompaniiets; title and authors from the API listing only) says most LINER-like ringed galaxies have line widths that point to evolved stars, not an AGN. Polar rings are not collisional rings, and these are low-z. I found no paper that gives an AGN fraction for collisional rings, local or at z = 1.
What this changes for us: there is no rate for the activity of ring galaxies themselves, and I should not invent one. The expected activity has to come from the merger literature above.

**Chandra COSMOS Legacy, Civano et al. 2016, "The Chandra COSMOS Legacy survey: overview and point source catalog", ApJ 819, 62 (DOI 10.3847/0004-637X/819/1/62), arXiv:1601.00941 (submitted 5 January 2016; VERIFIED on the API record).**
4.6 Ms, 2.2 deg2, 4,016 sources. Flux limits 2.2e-16 (0.5 to 2 keV), 1.5e-15 (2 to 10 keV) and 8.9e-16 (0.5 to 10 keV). About 160 ks over 1.5 deg2 and 80 ks elsewhere. Obscured fraction (N_H above 1e22) about 50% (+17/-16).
What this changes for us: this verifies the flux limit I called "about 2e-16" in round 8 and gives the hard-band limit that matters for obscured nuclei. My arithmetic with the round 8 distance factor (4 pi D_L^2 about 7.5e57 cm2, between 7.22e57 for H0 = 70, Om = 0.3 and 7.62e57 for Planck18 at z = 1.14): 2.2e-16 gives about 1.7e42 erg/s in the soft band and 1.5e-15 gives about 1.1e43 erg/s in the hard band. The half-obscured fraction means that for half of the AGN the soft-band limit is too optimistic, so the hard-band 1e43 is the safer number. The Infinity galaxy (6.7e43) is 6 times above it.

### R12.2 (b) Radio detection fractions and VLA-COSMOS depth

**Smolcic, Novak, Bondi et al. 2017, "The VLA-COSMOS 3 GHz Large Project: Continuum data and source catalog release", A&A (DOI 10.1051/0004-6361/201628704), arXiv:1703.09713 (submitted 28 March 2017; VERIFIED on the arXiv page).**
384 hours, median rms 2.3 uJy/beam, 0.75 arcsec resolution, 2 deg2, 10,830 sources at 5 sigma. Expected median spectral index -0.7. This closes the round 8 "UNVERIFIED" for the depth. My arithmetic (flat cosmology H0 = 68, Omega_m = 0.31, D_L = 7.95 Gpc at z = 1.14, alpha = -0.7): a 5 sigma source is 11.5 uJy, which is L_3GHz about 7e22 W/Hz or about 1.2e23 W/Hz at 1.4 GHz rest-frame-scaled. The Infinity galaxy's 1.66 mJy at 1.4 GHz is about 1e25 W/Hz by the same arithmetic, so it sits about 100 times above the limit. A 1 mJy source at 1.4 GHz is also about 6e24 W/Hz here (round 8 said about 1e25 for z = 1.1; same order).
What this changes for us: for COSMOS the 0.75 arcsec beam is the first radio data in this project that nearly resolves the pair (the VLA 3 GHz hotspots in the van Dokkum paper are 3.8 arcsec apart, well resolved). At 1.2 arcsec nucleus separation the beam is only about 1.6 times smaller than the separation, so resolving needs care; I would not require it. Depth is no issue: only radio-quiet AGN at L_1.4 below about 1e23 are missed. In COSMOS a radio non-detection is therefore a real constraint on radio power, and I would say so in the ranking note, but still not as a veto because the radio-quiet fraction of AGN is large.

**Delvecchio, Smolcic, Zamorani et al. 2017, "The VLA-COSMOS 3 GHz Large Project: AGN and host-galaxy properties out to z<~6", arXiv:1703.09720 (published 28 March 2017; VERIFIED in the arXiv API listing, journal not checked).**
About 7,700 radio sources with host classification; the abstract gives no fraction. I list it as the catalogue to use for the radio-excess AGN flag, not as a number. A companion, Delvecchio et al. 2018, arXiv:1809.06363, has about 1,800 radio-excess AGN with over 1,200 complete in radio luminosity to z about 4 (API listing).
What this changes for us: the COSMOS radio table already tags radio-excess AGN, so a hit can be graded (star-forming radio versus AGN radio), which is a better bonus input than a bare detection. This needs the catalogue columns checked; I did not open them.

**Chiaberge, Gilli, Lotz and Norman 2015, "Radio Loud AGNs are Mergers", ApJ 806, 147, arXiv:1505.07419 (submitted 27 May 2015; VERIFIED on the arXiv page).**
HST WFC3 imaging at z > 1: 92% of radio-loud type 2 AGN show recent or ongoing mergers, versus 38% of matched radio-quiet AGN; non-active galaxies match the radio-quiet rate. The merger fraction of the radio-loud sample does not depend on redshift or AGN power. The sample is 3CR-like and visually classified.
What this changes for us: this is the direction I need. At z > 1, a radio-loud AGN is more likely to be in a merger than the reverse: a merger is not nearly always radio-loud. Nothing here gives the radio-loud fraction among mergers. The 92% and 38% numbers are likelihoods of merging given radio class, which is the wrong direction for a prior on radio detection of a ring candidate (my reading; a merger fraction of 92% among rare radio-loud objects says little about the radio-loud fraction among all mergers).

**Magliocchetti, La Marca, Bisigello et al. (Euclid Collaboration) 2025, "Euclid: Quick Data Release (Q1). The connection between galaxy close encounters and radio activity", A&A 711, A40 (2026; the A&A volume and page are from a search hit, UNVERIFIED), arXiv:2511.02970 (submitted 4 November 2025; 168 authors; VERIFIED on the arXiv page; round 1 and round 5 cited it).**
New detail from the abstract this round: radio AGN with extended or complex radio structure are about half in mergers versus 15% in isolated hosts. The effect is driven by z < 1 and by P_144MHz above 1e24 W/Hz/sr, where 60% are in mergers and 10% isolated. At lower radio power star-forming radio galaxies prefer isolated systems (40% isolated versus 20% mergers below 1e23 W/Hz/sr). The authors say the merger preference mostly fades at higher z, where only bright AGN with extended radio emission keep it.
What this changes for us: the paper is again a likelihood in the wrong direction for our question (radio AGN in mergers, not mergers in radio AGN). Two points matter. The unit is W/Hz/sr, so 1e24 W/Hz/sr is about 1.3e25 W/Hz (my arithmetic, 4 pi sr), and the Owl at about 2e26 W/Hz (round 1) is more than ten times above that threshold. And the preference fades with redshift, which is our regime, so I should not assume the z < 1 numbers carry over to z about 1.1.

**Radio fraction among rings at z about 1.** I found no measurement. Searches for ring or major-merger radio detection fractions at z about 1 return radio-AGN-in-merger fractions (above) and not the reverse. I found nothing in COSMOS 3 GHz on mergers as a class. The best I can say is bounded by La Marca's X-ray factor of 2.5 and Lackner's factor of 2; for radio no matching number was found.

### R12.3 (c) Has anyone else listed Infinity-like or Owl-like candidates?

- arXiv API searches for abstracts and full records containing "Infinity galaxy" or "Cosmic Owl" return only the four papers named in R12.1. A further abstract search for Euclid plus ring or collisional-ring terms returned only Sreejith and Nichol (arXiv:2609.36096, 28 September 2026; VERIFIED on the arXiv page; Astronomy and Computing submission). Round 3 already records what the full text says: 202 rings and 7 collisional ring candidates in 10,000 Q1 cutouts, asymmetric single rings, no twin rings. The abstract page confirms 202 rings and a hybrid Protege plus PineForest search; I did not re-read the body this round.
- A web search for DR1 ring papers returned the ECLIPSE A lens catalogue (arXiv:2611.15883), which a search summary says flags about 20 ring-like objects, all with a companion (consistent with round 3 and round 9; UNVERIFIED this round, search summary only). A summary also mentions a Q1 study classing about a dozen objects as collisional rings; I believe that is Sreejith and Nichol's 12 initial candidates, so it is not a second source.
- No paper, in any search this round, presents an object with two ringed nuclei other than the Infinity galaxy, which is the same system as the Cosmic Owl. I found no Euclid DR1 twin-ring or Infinity-like candidate list.
- This is abstract and snippet level only. ADS citation lists and Euclid internal notes were not reachable (ADS needs a token, Semantic Scholar returned 429 in round 3), so a paper that cites the Infinity galaxy without the words in its abstract is not excluded.
What this changes for us: nobody else has published a list I can compare candidates against, so there are no external positives with X-ray or radio data to calibrate the bonus. The only calibration object is the one template. I should say that in the ranking note, since a weight tuned on one object is not a calibrated weight.

### R12.4 What this changes in `docs/XRAY_RADIO.md`

1. Keep the rule that a missing counterpart never counts against a candidate. The merger literature adds two reasons: about 80% of X-ray AGN are not in mergers (Lackner), and the X-ray excess in mergers is only a factor of 2 to 2.5 (Lackner, La Marca). A miss is exactly what most true mergers should show.
2. Keep the bonus small and sized by evidence. An X-ray detection is an AGN-level number at z about 1 (rings' ULXs reach up to about 1e41 erg/s, still about 2 orders below the 1e43 erg/s threshold). But a likelihood ratio of about 2.5 does not justify a large score. I would cap the X-ray bonus and the radio bonus at the same small size and add a second tier only for L_X above about 1e44 erg/s, where La Marca say mergers dominate at 1e46 and not before. That tier is my own suggestion, not found in a paper.
3. Add COSMOS-only depth numbers: Chandra about 1.7e42 (soft) and 1.1e43 erg/s (hard) at z = 1.14, VLA 3 GHz 5 sigma about 1.2e23 W/Hz at 1.4 GHz (my arithmetic). The template is about 6 times above the hard-band X-ray limit with the old 6.7e43 value (superseded: with the corrected 1.5e43 it is about 1.4 times, see XRAY_RADIO.md) and about 100 times above the radio limit. In COSMOS only, a non-detection is a real upper limit, and I can say so in the output without using it for ranking.
4. In COSMOS the radio beam is 0.75 arcsec and Chandra's on-axis resolution is about 0.5 arcsec, so the "none of these resolves a 1.2 arcsec pair" line in `XRAY_RADIO.md` is correct for all-sky surveys but too strong for COSMOS. I would add one sentence: in COSMOS a pair may be partly resolved by 3 GHz, but I would not require it.
5. The bonus is a prior, not a test, because no ring or twin-ring sample with X-ray or radio fractions exists. I cannot derive an expected AGN rate for ring systems at z = 1; the only direct activity number for rings is a polar-ring fraction at low z, which is not the same class.

### R12.5 Still open after round 12

- Whether VLA-COSMOS and Chandra COSMOS data resolve the Infinity pair in the published images (van Dokkum 2506.15619 body figures; not checked this round).
- The L_X-dependent merger fraction curve in La Marca 2602.19997 at 1e43 to 1e44 erg/s (abstract gives only 1e46 and the factor 2.5).
- Delvecchio 2017 columns for radio-excess AGN tags, and the VizieR column names in `J/A+A/602/A1`.
- ADS citation lists for the Infinity and Owl papers (still not reachable).
- The Euclid ECLIPSE A ring-like appendix (round 9 open item, not touched).
- Any mock-based estimate of how many ring or twin-ring systems should show AGN; I found none.

### R12 summary for us

1. No follow-up since 2025 gives new X-ray or radio numbers for the Infinity galaxy or the Cosmic Owl; the Owl abstract has no X-ray number, so its "both AGN" claim is spectroscopic and the template X-ray/radio values still come only from van Dokkum et al.
2. X-ray AGN are only 2 to 2.5 times more common in mergers than in controls (La Marca arXiv:2602.19997; Lackner arXiv:1406.2327); about 80% of X-ray AGN are not in mergers, so the ranking bonus must stay small and a miss must stay neutral.
3. Depth in luminosity at z = 1.14 (my arithmetic, flux limits verified): Chandra COSMOS Legacy about 1.7e42 (soft) and 1.1e43 erg/s (hard); VLA-COSMOS 3 GHz (2.3 uJy rms, 0.75 arcsec, arXiv:1703.09713) 5 sigma about 1.2e23 W/Hz at 1.4 GHz; the Infinity galaxy is about 6 times (superseded: about 1.4 times with the corrected 1.5e43) and about 100 times above those limits.
4. Radio papers (Chiaberge 2015, Magliocchetti 2025) give the fraction of radio AGN in mergers, not the radio fraction of mergers, and the Euclid Q1 effect fades at higher z, so no radio detection rate for rings at z about 1 exists.
5. No one else has published a twin-ring or Infinity-like candidate list (only Sreejith and Nichol's 7 single-ring collisional candidates); there is no second calibration object, so the bonus weight is untested. Verified on arXiv: 2602.19997, 2511.02970, 2506.10058, 1703.09713, 1601.00941, 1505.07419, 1406.2327, 2503.15320, 2010.03349, 2609.36096; unverified: A&A volume of 2511.02970, the old polar-ring fractions, 2604.24471 content, and the ECLIPSE ring count.


## Round 13 (2026-12-17): the four open items, VIS PSF per tile, DR1 deblending, core separations, data licence

Method: I read the arXiv HTML of the DR1 VIS paper (2611.15890), the DR1 MER paper (2611.17832) and the Q1 MER paper (2503.15305v5) as text and searched them for the terms below. The ESA pages were read through a summariser, so their wording is only as good as that summary; where it matters I say so. Journal data come from Crossref. Nothing was installed or run.

### R13.1 (a) Where DR1 publishes the VIS PSF model and the FWHM

**Euclid Collaboration, McCracken, Benson et al. 2026, "Euclid Data Release 1 (DR1): VIS processing and data products", arXiv:2611.15890 (submitted 11 November 2026, 391 authors; VERIFIED in the arXiv API listing; text read in the HTML).**
- Delivery: the paper says VIS products in the Euclid Science Archive are DpdVisCalibratedQuadFrame (calibrated frame, background map, weight map and PSF model), DpdVisCalibratedFrameCatalog, DpdVisStackedFrame and DpdVisStackedFrameCatalog. In the list of changes since Q1 it says the VIS PSF model "is now included" in DpdVisCalibratedQuadFrame. So the VIS PSF model is shipped per single exposure and quadrant, not per MER tile.
- Method: the PSF model is computed with PSFex (Bertin 2011) and enters the VIS processing block as an input product. A single PSF calibration product was used for the whole DR1 period.
- Measured width: Sect. 4.6 gives the median FWHM of stars from SExtractor FWHM_IMAGE (a Gaussian assumption) over the focal plane as 0.140 arcsec, with a 16 to 84 percentile range across quadrants of 0.135 to 0.150 arcsec and edge quadrants up to about 0.176 arcsec. The requirement quoted is below 0.18 arcsec. Red stars (G_BP - G_RP above 1.5) have a 3.3% larger FWHM than blue ones, so the width depends on source colour. This is for single exposures of the Wide Survey reference sample (EWS).
- Known caveat (Sect. 5.1): the DR1 PSF was over-fitted with a second-order polynomial per quadrant, which gives an inconsistent PSF normalisation between quadrants, so MAG_MODEL in the calibrated frame catalogues should be treated with caution. A first-order version is planned for DR2.

**DR1 MER paper, arXiv:2611.17832 (Kümmel, Romelli et al.; submitted 13 November 2026, v3; VERIFIED listing; text read).**
- Sect. 3.4 compares the median FWHM of the propagated PSF with the median FWHM of Gaia stars on the MER mosaics, tile by tile. Agreement is at the percent level for VIS; tiles above a 5% discrepancy are reported as outliers but kept. The values per tile are in the validation reports, not in the paper text. Fig. 8 shows EDF-N patch 64 only.
- Sect. 5: MER cannot digest PSF stamps larger than 5 arcsec, and DR1 no longer re-normalises them (Q1 did). The effective MER PSF therefore has a position-dependent normalisation S(x,y), and Table 4 lists it for two example tiles (102020534 and 102159192).

**DR1 data model page (euclid.esac.esa.int/dr/dr1/dpdd/).** The page text I got lists the four VIS products and three MER products (background-subtracted mosaic, final catalogue, segmentation map) and does not contain the word PSF. So no per-tile MER PSF product is listed there. I did not open the individual product cards.

What this changes for us: for the injection test I should not look for one PSF per tile. The two usable sources are (1) the PSFex model inside DpdVisCalibratedQuadFrame, evaluated at a position, which is per exposure and not the stacked PSF; (2) a stated fallback. For the fallback I will use a width of 0.14 arcsec FWHM for single exposures (DR1 measured, replacing the 0.16 from Q1 in round 6) and a mosaic width of about 0.18 to 0.2 arcsec (round 6: 0.18 DR1 overview, 0.203 Q1 median), with a variation of plus or minus 0.01 arcsec across the field. I should say in the paper that the stacked PSF is broader than the single-exposure value because of dithering and resampling (my reasoning, not stated in the papers). Whether a per-position stacked PSF can be pulled out of the archive stays UNVERIFIED and goes to the helpdesk.

### R13.2 (b) The DR1 MER deblending scale factor, and what changed since Q1

- Value: not published. The DR1 MER paper names the "deblender scale factor" (Tramacere et al. 2016) only in Sect. 6.1 and gives no number. The Q1 MER paper (2503.15305v5) says two parameters were tuned on the True Universe simulation, one for the typical scale of blended sources inside a cluster and one for the convergence criterion that picks the source centres, and again gives no number (searched the full text of both papers).
- Change since Q1: the DR1 paper says it follows the Q1 procedure and that the SourceXtractor++ detection parameters are the same for Wide and Deep (Table 1, same values as round 6). It does not say the deblender configuration was changed for DR1. So "unchanged from Q1" is the reading, but this is an inference from silence and I mark it UNVERIFIED. Checked 2026-12-17 against the DR1 MER text (Sect. 6.1): it says that for the deep detection test a smaller deblender scale factor was used, which can over-deblend some objects, and that separate Wide and Deep values are active work for DR2. So the deblender setting is not simply the same everywhere. "Romelli et al. 2026" in the DR1 paper is the Q1 MER paper (A&A 711, A4, arXiv:2503.15305); I read its Sect. 4, which gives no minimum separation, flux ratio or completeness-versus-separation figure.
- What the paper does say (Sect. 6.1, tile 102020534 in EDF-South, Wide against the nine overlapping Deep tiles): of 114,810 Wide objects, 96,704 find a Deep match within 0.3 arcsec. Different S/N gives different deblending, and the comparison "indicates an over-deblending for the wide and an under-deblending for the deep" data. Optimising the detection and deblending parameters separately for Wide and Deep is called an active research area for DR2. Fig. 14 shows a test with a smaller scale factor that enhances small features; it fixes most of the critical cases and over-deblends others.
- A new deblender exists: Lepinzan, Tomba, Romelli, arXiv:2609.24318 (submitted 21 September 2026; VERIFIED in the API listing), a redesigned Advanced Density Peak method compared with ASTErIsM on pairwise simulations over a range of separations and flux ratios, with photometric differences typically below 1% and up to 5 to 7% in the hardest cases, and on Q1 data. The abstract gives no separation threshold. I have not read the body, so I do not know whether it contains a completeness against separation.

What this changes for us: this item stays open as a number, but I now know the direction. At Wide depth the deblender splits more eagerly than at Deep, so a true 1 to 2 arcsec pair is less likely to be lost in Wide than in Deep, and the main risk for our search is the reverse one (clumps of a single ring split into false nuclei). The injection test should therefore measure both the recovery of a real pair and the number of spurious extra sources per planted ring. I should also state that the Wide and Deep catalogues in COSMOS give two different segmentations of the same sky.

### R13.3 (c) Published simulations and the expected core separation

What I found, abstract level unless stated:
- **Cosmic Owl, Li, Emonts, Cai et al., arXiv:2506.10058v2 (VERIFIED abstract).** The abstract says the twin ring structure "requires further numerical simulations" to clarify the conditions. So the discovery authors themselves say no simulation of this configuration exists. That is the most direct statement I have, and it agrees with my round 5 result.
- **Fiacconi, Mapelli, Ripamonti, Colpi 2012, MNRAS 425, 2255 (Crossref: DOI 10.1111/j.1365-2966.2012.21566.x, volume and pages VERIFIED; abstract VERIFIED).** Off-centre encounters give asymmetric rings with displaced nuclei. No nucleus separation is in the abstract.
- **Reshetnikov, Bournaud, Combes et al. 2005, "Galaxy transmutations: The double ringed galaxy ESO 474-G26", A&A 431, 503 (Crossref and arXiv astro-ph/0412013 VERIFIED).** Two nearly perpendicular rings of 60 and 40 kpc around one central body, formed in a simulated merger of two spirals. This is a double ring around one body, not two ringed nuclei side by side, so it is not our configuration.
- **Ghosh and Mapelli 2008, "UGC 7069: The largest ring galaxy", arXiv:0802.1270 (VERIFIED abstract).** The nucleus looks double-peaked. A search summary gives the two peaks about 3 kpc apart (UNVERIFIED, not in the abstract). At z = 1.14 that would be about 0.35 arcsec by my conversion below.
- **Lamb and Hearn 2003, Astrophys. Space Sci. 284, 479 (arXiv:astro-ph/0305442; Crossref and arXiv page VERIFIED).** Gas-rich discs colliding along their spin axes, SPH plus N-body. The abstract has no word on rings or nucleus separation. A search summary said the fast case left two ring-like galaxies at a roughly constant separation; I could not confirm that in the abstract, so it is UNVERIFIED.
- **Wu and Jiang 2013, arXiv:1308.2024 (VERIFIED abstract).** Head-on passages of dwarfs along the symmetry axis give more than one ring generation, each living about one dynamical time. Single target disc, so no second nucleus.
- **Ma and Wu 2024, arXiv:2401.02025 (VERIFIED abstract).** In MOND the critical intruder-to-target mass ratio for a ring is 0.5, against 0.1 in Newtonian dynamics. Not about separations.
- Already in round 5: Mapelli and Mayer 2012 (displaced target nucleus), Mapelli et al. 2008, Guo et al. 2022 (empty clumpy rings), Gerber et al. 1996. None gives a nuclear separation.
- Searches for abstracts that pair ring galaxies with "nuclear separation", "mock" or cosmological simulations returned only polar-ring catalogues in TNG50 (Smirnov et al. arXiv:2310.18597; López-Castillo et al. arXiv:2511.03127; both VERIFIED in the API listing, polar rings are a different class).

So there is no published distribution of core separations for ring-ring or figure-eight collisions at z about 1. This is a negative result from abstract searches only; a simulation that reports it in the body would be missed.

An estimate from the only two observed systems, as my own arithmetic (flat cosmology, H0 = 68, Omega_m = 0.31, 8.41 kpc per arcsec at z = 1.14; straight-line motion, no deceleration, no projection correction):
- The Infinity galaxy has 10 kpc projected separation (1.2 arcsec) at an estimated 38 to 50 Myr after the collision (round 1). That implies a projected relative speed of about 200 to 260 km/s.
- Separation grows by about 0.31 kpc per Myr at 300 km/s. After 10 Myr that is 3 kpc (0.36 arcsec); after 38 Myr 12 kpc (1.4 arcsec); after 100 Myr 31 kpc (3.7 arcsec). At 150 km/s the numbers are halved, at 500 km/s about 1.7 times larger.
- A figure-eight needs both rings visible, which the observed 38 to 50 Myr and the Owl timing suggest holds up to about 100 Myr at most (round 5, an assumption). Over 10 to 100 Myr and 150 to 500 km/s the separation spans about 0.2 to 6 arcsec, with the middle of that range (0.4 to 3.7 arcsec at 300 km/s) holding most of the time, since the separation grows linearly with time.
- In VIS pixels (0.1 arcsec) and a 0.14 to 0.2 arcsec PSF, anything below about 0.4 arcsec (3 kpc) is not resolved as two cores. That is the first quarter or so of the visible window in my arithmetic, so the unresolved fraction could be a quarter or more of all real figure-eights. This is a rough model with no empirical backing.

What this changes for us: the injection test grid for the core separation should run from 0.2 to 4 arcsec, concentrated between 0.5 and 3 arcsec, with the Infinity value 1.2 arcsec near the centre. I will describe the separation prior as a simple kinematic estimate and say clearly that no simulation gives it.

### R13.4 (d) Euclid DR1 data licence and what it means for derived catalogues and a public repository

Read on the ESA DR1 credits page (cosmos.esa.int/web/euclid/dr1-data-credits), the Q1 credits page, the ESA science archive Terms and Conditions, and a Caltech IPAC page that lists IRSA as a second archive. All through a summariser, so the exact wording is UNVERIFIED; the three pages agree with each other.
- Licence: CC BY-NC 3.0 IGO for the data, with the ESA science archive Terms and Conditions (cosmos.esa.int/web/esdc/terms-and-conditions) linked. This is the same licence as Q1.
- Credit line for non-publication uses: "ESA Euclid/Euclid Consortium/NASA/DR1-2026". For publications the page gives an acknowledgement sentence that cites the DR1 DOI (10.57780/esa-d079c51) and asks for the DR1 papers to be cited. Websites and tools should show the ESA Euclid logo. If ESA Datalabs was used, Navarro et al. 2024 is cited.
- Commercial use: the Terms and Conditions summary says any commercial use, including use that indirectly gains money, needs a prior written request to data.licences@esa.int.
- Derived products: the Terms and Conditions summary says analysed data and higher-level products fall under the same terms as the data. The DR1 credits page does not address derived products or redistribution. I found no rule that bans publishing a list of IDs, coordinates and scores, but I also found no permission; this is not legal advice and the question belongs with the helpdesk.
- IRSA: I did not find an IRSA text for DR1; the IRSA Q1 overview asks for the journal article, the DOI and an acknowledgement sentence, which I would copy in structure, with the DR1 wording from ESA.

What this changes for us: (1) a public non-commercial repo of candidate lists (MER object IDs, coordinates, scores) is the safest form; (2) I should not put Euclid pixels or cutouts in the repo, and not claim a more open licence for anything derived from them than CC BY-NC 3.0 IGO; the README should carry the credit line, the DOI and the non-commercial note; (3) the repo code can keep its own licence, but the data folder gets the Euclid terms; (4) I will ask the Euclid helpdesk whether small cutouts for figures in a paper are fine, since the pages do not say.

### R13.5 Still open after round 13

- Whether a per-position stacked VIS PSF can be fetched from the archive (the DpdVisCalibratedQuadFrame PSF is per exposure); the DR1 VIS paper's Appendix and the product card were not opened.
- The numeric deblending scale factor and whether DR1 changed it (not in either paper; would need the ASTErIsM configuration or the helpdesk).
- The body of Lepinzan et al. (2609.24318) for completeness against separation.
- Whether any simulation of two disc galaxies hitting along the spin axis reports both rings and the nucleus separation over time (Lamb and Hearn is the only candidate and is unconfirmed).
- The ESA Terms and Conditions and DR1 credits page read directly, not through a summariser.

### R13 summary for us

1. The VIS PSF model ships in DpdVisCalibratedQuadFrame per exposure and quadrant (PSFex, arXiv:2611.15890), not per MER tile; DR1 single-exposure FWHM is 0.140 arcsec (0.135 to 0.150 across quadrants, up to about 0.176 at the edge), so I use 0.14 for exposures and 0.18 to 0.2 for the mosaic.
2. The DR1 MER deblending scale factor is not published in the DR1 or Q1 MER papers; both give the same SourceXtractor++ detection settings, and DR1 reports over-deblending in Wide and under-deblending in Deep, so the injection test must count spurious splits as well as recovered pairs.
3. No simulation of two ringed nuclei exists (the Cosmic Owl authors ask for one); my own kinematic estimate puts the core separation at about 0.4 to 3.7 arcsec for 10 to 100 Myr at 300 km/s (8.41 kpc per arcsec at z = 1.14), so the test grid should span 0.2 to 4 arcsec.
4. DR1 data are CC BY-NC 3.0 IGO with the credit line "ESA Euclid/Euclid Consortium/NASA/DR1-2026" and DOI 10.57780/esa-d079c51; a public non-commercial repo of IDs, coordinates and scores fits, but redistribution of derived products is not addressed, so no pixels in the repo and a helpdesk question about cutouts.
5. Verified in the arXiv API: 2611.15890, 2611.17832, 2609.24318, 2506.10058, 1206.5813, 0802.1270, 1308.2024, 2401.02025; Crossref: Fiacconi 2012, Reshetnikov 2005, Lamb and Hearn 2003; unverified: ESA page wording (summariser), the 3 kpc UGC 7069 peaks, Lamb and Hearn's "constant separation", and DR1 deblender unchanged since Q1.

## Round 14 (2026-12-17): how other surveys measure close-pair and blend completeness by injection, and what that means for the GalSim test

Method: I read the arXiv HTML or PDF text of the papers below and searched them for injection, matching, blend and separation wording. On 2026-12-17 I made one arXiv API request for every arXiv id cited in Rounds 14 and 15 and compared title, first author, year and journal reference. I did not open the arxiv.org/abs pages themselves, so no entry says 'abstract page opened'; 'API checked' means exactly that request. Journal data not in the API come from Crossref in round 14 and are otherwise not checked. Where I only saw a listing line or a search hit, I say so in the entry and mark it UNVERIFIED. I read scripts/inject_galsim.py without changing it. I did not re-read the classifier in inject_completeness.py, so the points about it come from the docstring of inject_galsim.py. Nothing was installed or run.

### R14.1 (a) Ground and space surveys: injection exists, controlled pairs do not

I found no paper from HSC-SSP, LSST/DESC, DES, COSMOS2020, COSMOS-Web, JADES or CEERS that injects two galaxies at a stepped separation and flux ratio and publishes recovery against both. What exists is either random injection into real images, where blends occur by chance, or a catalogue-level blend rate. COSMOS2020 (Weaver et al.) and the COSMOS-Web and JADES catalogue papers were not read, so this is a statement about what I found, not a proof that nothing exists.

**Huang et al. 2018, "Characterization and photometric performance of the Hyper Suprime-Cam Software Pipeline" (SynPipe), PASJ 70, S6, arXiv:1705.01599 (arXiv API checked 2026-12-17 for title, first author and year; journal reference from Crossref, not in the API; text read).**
- Method: synthetic stars and galaxies are injected into real coadd images so that detection, deblending and measurement run exactly as for real objects. Positions can come from a catalogue or be random. I read this as the standard for "accepted practice": run the production pipeline on injected sources.
- Matching: the output is matched to the input with a 2 pixel radius (HSC pixels are 0.168 arcsec, so about 0.34 arcsec; the pixel scale is from my memory, not from the text I read). Injected stars within 2 pixels of a real object centroid (3 to 4 percent) are removed from the sample, because these "ambiguously blended" cases are extreme blends that are not useful for photometry. The paper reports photometric bias for highly blended against isolated objects, not recovery against separation.
- Caveat for us: SynPipe removes exactly the cases we care about (injected source on top of a real one). It tests photometry, not whether a pair is recovered as two.

**Mandelbaum et al. 2018, "The first-year shear catalog of the Subaru Hyper Suprime-Cam SSP Survey", PASJ 70, S25, arXiv:1705.06745 (arXiv API checked 2026-12-17; journal reference from Crossref; relevant paragraphs read).**
- Method: GalSim-based synthetic galaxies (SynPipe uses GalSim v1.4) placed on parent samples taken from the HSC data and the COSMOS HST images, so that a realistic blend level is included.
- Classes: injected galaxies are split into "cleanly" recovered and those subject to unrecognised blending, meaning hscPipe did not deblend the synthetic galaxy from a neighbouring real galaxy because it did not recognise several peaks. The unrecognised-blend rate goes up after the weak-lensing cuts, since blends look brighter and larger. I did not extract a rate against separation.

**Everett et al. 2022, "Dark Energy Survey Year 3 Results: Measuring the Survey Transfer Function with Balrog", ApJS 258, 15, arXiv:2012.12825 (arXiv API checked 2026-12-17, including the journal reference; Sect. III.4 and III.5 read).**
- Method: injections on a hexagonal lattice with 20 arcsec spacing, about 40 percent of the Y3 galaxy density, remeasured with the survey pipeline. Ambiguous matches are under 1.5 percent at that density.
- Matching rule: the authors state that any matched catalogue from an injection pipeline "has made assumptions about ambiguous matches and blending". They define the antecedent of a blend as the brightest contributing object, so a blend counts as a noisy detection of the brightest one and a non-detection of the others. They save the full remeasured catalogues so that other matching rules can be applied later. They also say deblenders can add spurious detections and split objects.

**Sanchez et al. 2021, "Effects of overlapping sources on cosmic shear estimation: statistical sensitivity and pixel-noise bias", JCAP 2021, 043, arXiv:2103.02078 (arXiv API checked 2026-12-17 for title, first author and year, the API has no journal reference; JCAP volume and page from Crossref; Sect. 11.4 read).**
- Not an injection test of pairs, but it gives a usable definition. A galaxy has a "close overlap" if the true centroid of another object lies within one unit of the detected centroid, with the unit equal to the PSF-convolved size of that other object plus the SExtractor size of the detection. They use this as a proxy for overlaps a detection algorithm cannot separate.
- Number: of the lensing-sample galaxies in their LSST-like simulation, 93.2 percent are detected, 77.9 percent with no close overlap and 15.4 percent with one.

**Liang, Adari and von der Linden 2025, "Catalog-based detection of unrecognized blends in deep optical ground based imaging", arXiv:2503.16680v2 (arXiv API checked 2026-12-17; first submitted 20 March 2025, so the year is 2025, and the earlier "2026" was wrong; the API comment says it was published in the Open Journal of Astrophysics, volume and page not checked; abstract page not opened).** About 15 to 30 percent of detections in deep ground-based data are expected to hold two or more true objects. The labels come from matching to HST in COSMOS, not from injection. Useful only as a scale for how common unrecognised blends are.

**Robotham et al. 2014, "Galaxy And Mass Assembly (GAMA): Galaxy close-pairs, mergers, and the future fate of stellar mass", MNRAS 444, 3986, arXiv:1408.1476 (arXiv API checked 2026-12-17 for title, first author and year; journal reference from Crossref; relevant paragraphs read).**
- Closest precedent for a separation-dependent completeness that is then used as a weight. Pairs that are closer in angle are harder for the automated deblender to split, and they quantify this as a correction. Within 20 h^-1 kpc the lost fraction of the pair-separation area reaches about 20 percent by z = 0.3, and the pair counts get a weight of 1.25 on that scale. Beyond 50 and 100 h^-1 kpc the correction is about 3 percent.
- The method is geometric, not injection: they use the 3 arcsec deblending window of SDSS. It still shows how a pair paper states the result.

**JWST and deep fields.**
- Lai and Li 2026, "Pushing HST to the limit: detection completeness and morphology robustness of faint galaxies in the EGS field", arXiv:2609.16982, A&A 715, A200 (2026) (arXiv API checked 2026-12-17: first author Limin Lai, second author Zhao-Yu Li, and the API journal reference gives A&A 715, A200; Sect. 4.1 and 6.2 read). They inject single Sersic mocks (EGG catalogue, GALFIT images) at random positions and compare completeness for isolated mocks against the full mock catalogue. Completeness is lower with companions at all magnitudes, clearly so even brighter than 26 mag. Close companions at about 0.3 arcsec bias the recovered Sersic magnitudes and shapes, and the bias fades at larger separation. No stepped pair grid, and I did not find a matching radius in the parts I read.
- Oskouie, Cohen and Carleton 2026, "Modeling JWST NIRCam Imaging Completeness for SKYSURF-IR", arXiv:2612.00734 (arXiv API checked 2026-12-17 for title and authors; the API comment says submitted to PASP). A secondary summary said a source counts as recovered if SExtractor finds it within 6 pixels of the injection; I did not find this in the text I searched, so UNVERIFIED. The text I read gives only SExtractor deblending settings (32 sub-thresholds, minimum contrast 0.06).
- arXiv:2210.14994 (Li, Greene, Greco et al., "Beyond Ultra-diffuse Galaxies. I. Mass-Size Outliers among the Satellites of Milky Way Analogs", 2022; arXiv API checked 2026-12-17 for title, first author and year, abstract page not opened). I had cited this for a scarlet deblending-completeness test, but the title does not suggest that, so the claim is not supported and I drop it.

What this changes for inject_galsim.py:
1. The shape of the test is right (inject into real cutouts, run a detector, keep the failures), but our grid is unusual in the literature because it is a controlled pair grid, not random injection. I should say in the write-up that no survey publishes this for pairs and that I built it from the pieces above.
2. SynPipe drops injected sources within 2 pixels of a real object. I do the opposite on purpose. The no-injection control in ic.run_control already shows what the real neighbours do, and I should report that control next to every table, as Balrog reports its ambiguous-match fraction.
3. Sanchez et al. give a size-based resolved criterion. I can add a second axis to the output, separation divided by (hlr1 + hlr2 + PSF FWHM). With hlr 0.1 to 0.5 arcsec and FWHM 0.14 this runs from about 0.35 to 1.14 arcsec, which says where I should expect the recovery curve to turn on, independent of the arcsec grid.
4. Following Robotham et al., I can turn the table into weights per separation bin for the upper limit, not only a plot.

### R14.2 (b) Euclid: what has been done, and what has not been published

**Euclid Collaboration: Kümmel et al. 2026, "Euclid Data Release 1 (DR1): The MERge processing", arXiv:2611.17832v3 (arXiv API checked 2026-12-17; first named author after the collaboration entry is Kümmel; Sect. 3.7.2 read).**
- A source-injection pipeline called Cornifer, described in a paper by Kong et al. that is still in preparation, injects synthetic galaxies and stars into observed VIS, NIR and EXT data and runs the standard MER processing function on them. The paragraph reports photometry only: the injected and measured brightness agree below the 5 percent level, and the offset is smaller than in comparisons to Gaia or external catalogues. It says nothing about blends, deblending or completeness against separation. I found no Kong et al. paper on arXiv (API search for Cornifer returned nothing), so no number from it is available.
- The DR1 photometry validation paper (arXiv:2611.16825, Euclid Collaboration, arXiv API checked 2026-12-17 for title and year) cites the same Kong et al. work and agrees with it on flux bias.

**Euclid Collaboration: Romelli et al. 2025, Q1 "From images to multiwavelength catalogues: the Euclid MERge Processing Function", arXiv:2503.15305v5 (arXiv API checked 2026-12-17; deblending paragraph read).** The MER deblending parameters were chosen on the True Universe simulation. The two parameters (blend scale and convergence criterion) were scanned to minimise the number of over- and under-deblended sources against a ground-truth segmentation map built from the simulation catalogue. This is a simulation comparison with ground truth, not injection into real images, and it gives no separation-dependent completeness. The True Universe reference (Serrano et al. 2024) I did not locate on arXiv, so UNVERIFIED.

**Euclid Collaboration: Urbano et al. 2025, "Euclid preparation LXXIX. Using mock low surface brightness dwarf galaxies to probe Euclid Wide Survey detection capabilities", arXiv:2509.13163v2 (arXiv API checked 2026-12-17: first named author after the collaboration entry is Urbano, accepted by A&A on 30 October 2025 per the API comment; Sect. 3.1, 4.1, 4.2 and Appendix B read).**
This is the one Euclid paper that injects into real VIS data and runs MER, and its bookkeeping is directly relevant to shredding.
- Matching: a search radius that depends on the injected galaxy, namely R_e of the input (R_e/2 if R_e would exceed 10 arcsec, where MER background subtraction interferes), not a fixed radius. They also tried the 25 mag arcsec^-2 isophotal radius and report that the results did not change with the choice.
- Classes: an injected dwarf is recovered as a single MER source, or as several MER sources inside the search radius. The second case is split in two. If all fragments share the same PARENT_ID in the MER catalogue, the object was segmented correctly and split during deblending, and it can be re-merged afterwards. Otherwise the fragments have different parents.
- Numbers: 91 percent completeness for SB_e between 21 and 24 mag arcsec^-2 and 54 percent for 24 to 28, counting any match. About 30 percent of injected dwarfs in the faint regime are recovered as a single source, and 44 percent including fragments with one parent ID (read from the text; the bins differ, so I do not compare them further). They say that merging fragments sharing a parent ID is a step that the MER pipeline itself does not do. They also state that each mock is isolated from neighbours, and that injection in clusters is left for a later paper.

**Zhang et al. 2025, "Blending effects on shear measurement synergy between Euclid-like and LSST-like surveys", A&A 702, A166, arXiv:2506.22658 (arXiv API checked 2026-12-17, including the journal reference A&A 702, A166 (2025); Sect. 2 and 3 read).**
- Simulated Euclid-like (Airy PSF, 0.16 arcsec FWHM) and LSST-like images, once with galaxies on an 18 arcsec grid (blending-free) and once at random positions. Detection with SExtractor. Each input galaxy is matched to the catalogue within 3 arcsec, and if several inputs fall inside that radius, the detection goes to the input whose MAG_AUTO is closest to the input magnitude.
- Result: the effective density with random placement is lower for Euclid-like data (30.31 arcmin^-2) than for LSST-like (39.17), and the combination gives 44.08. These are shear-sample numbers, not pair completeness.

**Euclid Collaboration: Castander et al. 2025, "Euclid V. The Flagship galaxy mock catalogue", arXiv:2405.13495, A&A 697, A5 (2025) (arXiv API checked 2026-12-17 for title, first named author Castander, year and the journal reference; I did not read the abstract for this purpose).** The Flagship catalogue is the mock galaxy catalogue behind the Euclid simulations. I did not find a Flagship-based blend completeness measurement against separation; I only list it as the place such a test would come from.

What this changes for inject_galsim.py:
1. The accepted Euclid practice (Cornifer, Urbano et al.) runs the real MER chain on the injected images. My script uses its own peak finder, so it measures what a simple detector does and not what MER does. I should say this in the first line of any result, and treat the table as an estimate until Kong et al. appears or the helpdesk gives a MER number.
2. Urbano et al. separate "single source" from "fragments with one parent ID" from "fragments with different parents". My four classes (two, merged, shredded, lost) map onto this, but I do not know whether my "shredded" lumps the two fragment cases. Real MER output has PARENT_ID, so for a real-data follow-up I should split shredded into same-parent and different-parent and report the recovery both ways: clean (one source per core) and including re-mergeable fragments.
3. The matching radius should scale with the object. My rule (1.5 px, shrunk to sep/3) is tied to separation, not to size. A size-scaled radius, for example max(1.5 px, hlr of the core), is closer to Urbano et al. I can run both and report how much the answer moves; they say the choice did not matter for their dwarfs, which I should test and not assume.
4. Keep every detection (position, flux) per trial in the npz so that other matching rules can be applied later, as the Balrog authors do.

### R14.3 (c) What "recovered" usually means, and shredding

Collected from the sources above (not a survey of all papers):
- Match radius: 2 pixels (SynPipe, about 0.34 arcsec at HSC scale); 3 arcsec with magnitude tie-break (Zhang et al.); R_e of the input (Urbano et al.); 6 pixels (SKYSURF-IR, UNVERIFIED). Mine: 1.5 pixels (0.15 arcsec), shrunk to a third of the separation. That is tighter than all of these.
- Flux tolerance: none of the sources I read uses a flux cut as part of "recovered" for detection. Flux enters afterwards, as a bias (SynPipe, Cornifer within 5 percent) or as a tie-break (Zhang et al.). A magnitude window is mentioned in the SKYSURF-IR summary only (UNVERIFIED).
- Multiple matches: SynPipe lets the user return the closest or all matches. Balrog assigns a blend to the brightest contributor and treats the rest as non-detections. Urbano et al. keep all fragments and classify them. Zhang et al. take the magnitude-closest. There is no common rule, so the rule must be stated in the paper.
- Shredding: only Urbano et al. report it as a number, through the parent ID. The Balrog authors mention it as a risk ("splitting of objects") without a rate. Q1 MER tuned against over- and under-deblending counts but gave no value.
- Ambiguous fraction: Balrog quotes under 1.5 percent for its density; SynPipe quotes 3 to 4 percent of stars within 2 pixels of a real object. I should quote my control fraction the same way.

What this changes for inject_galsim.py:
1. State the rule in the output header, which the script already partly does (matching radius and rings). I should add the matching rule text and the peak-finder settings to the printed header.
2. Report two numbers per bin: pairs recovered as two (class 0) and pairs recovered as two or as shredded fragments (class 0 plus shredded), since fragments from a re-mergeable parent are what Urbano et al. count as a detection.
3. Keep the flux out of the recovery definition, as the literature does, and add a separate check: the flux of each matched detection against the planted core flux, to see the bias when merged.
4. The control table should give the fraction of trials where a real source sits within the matching radius of a planted core.

### R14.4 Still open after round 14

- Kong et al. (Cornifer) is not on arXiv as of today (API search by name returned nothing), so no Euclid injection result on blends exists to compare with.
- Whether the numeric MER deblending parameters are published (still no).
- COSMOS2020 (Weaver et al.), COSMOS-Web and JADES catalogue papers: not read for blend completeness; a read of their injection sections is outstanding.
- Lepinzan, Tomba, Romelli et al. 2026, "Fast and accurate astronomical source deblending with Density-Peak Clustering" (arXiv:2609.24318; arXiv API checked 2026-12-17: title, first author Lepinzan, then Tomba and Romelli, 2026; abstract page not opened, body not read): pairwise simulations at several separations and flux ratios; not read, may contain the closest published pair-recovery curve for a Euclid-style deblender.
- The SKYSURF-IR 6 pixel rule and the True Universe reference stay UNVERIFIED, and the scarlet claim is dropped (see above).

### R14 summary for us

1. No survey publishes pair recovery against separation and flux ratio from injection; the accepted practice is to inject into real images and run the production pipeline (SynPipe, Balrog, Euclid Cornifer), so my GalSim test with its own peak finder is an estimate of a detector, not of MER.
2. Matching radii in use are 2 pixels (SynPipe), 3 arcsec with a magnitude tie-break (Zhang et al.) and R_e of the input (Urbano et al.); my 1.5 pixels shrunk to separation/3 is tighter than all of them, so I will also run a size-scaled radius and report both.
3. Shredding is counted only by Urbano et al. (Euclid preparation LXXIX): single source, fragments sharing a PARENT_ID, fragments with different parents; I will report recovery both clean and including re-mergeable fragments, and keep all detections per trial as Balrog does.
4. Sanchez et al. give a size-based resolved criterion (separation against summed PSF-convolved and detection sizes), which I will add as a second axis, and Robotham et al. show how to turn the result into per-bin weights.
5. Checked in the arXiv API on 2026-12-17 (title, first author, year; journal reference where the API gives one): 1705.01599, 1705.06745, 2012.12825, 2103.02078, 2506.22658, 2509.13163, 2609.16982, 2612.00734, 2210.14994, 2611.17832, 2611.16825, 2503.15305, 1408.1476, 2503.16680, 2405.13495, 2609.24318. I opened no abstract pages. Journal volumes still from Crossref only: 1705.01599, 1705.06745, 2103.02078, 1408.1476. Unverified: the SKYSURF-IR 6 pixel rule, the True Universe reference, and Kong et al. The scarlet claim is dropped.


## Round 15 (2026-12-17): the faint end below 3 uJy, pixel-based searches in Euclid, existing catalogues to cross-match, and VIS depth in AB

Method: titles, first authors, years and journal references for the arXiv ids below were checked in one arXiv API request on 2026-12-17; I did not open the arxiv.org/abs pages, so 'API checked' is all I claim for the abstract-level data. The Walmsley et al. paper I read as full text (PDF converted to text), the Scaramella and Romelli papers through their arXiv HTML. Zenodo records were read from the record pages. Crossref was not usable this round (a bibliographic query returned unrelated items), so journal volumes and pages are not checked. Where I only saw a listing line or an abstract, I say so, and an abstract page I did not open is marked as such. Conversion used throughout: AB = 23.9 - 2.5 log10(f / uJy).

### R15.0 The numbers in AB, first

| Flux | AB mag |
|---|---|
| 3 uJy (the catalogue-pair limit) | 22.71 |
| 1 uJy | 23.90 |
| 0.9 uJy (the three Infinity sources together) | 24.01 |
| 0.50 uJy (brightest single source) | 24.65 |
| 0.26 uJy | 25.36 |
| 0.16 uJy | 25.89 |
| 0.3 uJy | 25.21 |

The Infinity galaxy is three deep-mode sources of 0.26, 0.50 and 0.16 uJy. Together (about 0.9 uJy) they sit at I_E about 24.0, and the individual sources at about 25.4, 24.7 and 25.9. This is my own arithmetic. The flux is flux_vis_psf, a VIS-band PSF flux, so the I_E reading is a reasonable assumption, but its aperture need not match the aperture behind the depth figures below, so the comparison is rough.

### R15.1 (c) VIS depth, Wide against Deep

**Euclid Collaboration: Scaramella et al. 2022, "Euclid preparation. I. The Euclid Wide Survey", arXiv:2108.01201, A&A 662, A112 (2022) (arXiv API checked 2026-12-17 for title, first author Scaramella, year and the journal reference; abstract and Sect. 3.1, 5.2.2, 5.3 read from the arXiv HTML).**
- Requirement: VIS reaches m_AB = 24.5 at S/N 10 for extended sources (galaxy FWHM above 1.25 times the PSF FWHM), measured in a 1.3 arcsec diameter aperture that holds 94 percent of the flux. The paper also states an average S/N of 15.8 at that magnitude.
- Achieved median depth (Table 7): 26.2 AB for a 5 sigma point-like source. The aperture for this point-source number is not stated in the text I read, so I cannot say how much of the PSF flux it assumes.
- Surface brightness: 29.8 mag arcsec^-2 is a 1 sigma limit, as an asinh magnitude (which the paper says is 0.5 mag fainter than the standard magnitude at 1 sigma), normalised to a 10 by 10 arcsec box. It is the median over the region studied. This is not a detection threshold. If I want a 3 sigma figure I would add about 1.2 mag in the other direction (29.8 becomes about 28.6), which is my own Gaussian arithmetic and not in the paper.
- Deep: the Euclid Deep Fields are designed to be 2 mag deeper than the Wide Survey for compact sources. EDF-North is visited 40 times to reach this. The paper gives no absolute Deep value in the part I read; I take 26.2 + 2 = 28.2 as a design figure, not as a published number.

**Euclid Collaboration: Aussel et al. 2025, "Euclid Quick Data Release (Q1): Data release overview", arXiv:2503.15302 (arXiv API checked 2026-12-17; Sect. 1, 2.1, 4.2, 6.3 read from the HTML).**
- Q1 covers 63.1 deg^2 of the Euclid Deep Fields at the single-visit depth of the Wide Survey. This is the point that matters for us: Q1 is Wide depth, not Deep. By DR3 the Deep Fields are to reach 2 mag deeper over 53 deg^2.
- The paper defines depth as 5 sigma in a 2 arcsec diameter aperture from the RMS maps. It does not give the VIS value in the text I read.
- Each VIS observation gives four 560 s exposures and two short 90 s ones.

**Euclid Collaboration: Romelli et al. 2025, MER paper, arXiv:2503.15305 (arXiv API checked 2026-12-17; abstract and Sect. 9.2 read).**
- The abstract gives I_E = 24.5 (10 sigma) for the Wide Survey. Sect. 9.2 measures depth in several thousand random 2 arcsec apertures but gives the numbers only in a figure for one tile (102021017). The authors say they do not see these as accurate absolute values. There is no completeness against I_E curve in this paper.

**Weisz et al. 2026, "A DOLPHOT/Euclid Study of the Resolved, Faint Outer Milky Way Globular Cluster AM-1", arXiv:2611.10127 (arXiv API checked 2026-12-17: first author Weisz, 2026; abstract only).** PSF-fitting photometry on Q1 images reaches 5 sigma point-source depths of 27.1 in I_E. They call this 1 to 1.5 mag deeper than the public Q1 catalogue. This is a crowded-field PSF fit, so it is an upper bound for what a better measurement can do, not a catalogue limit.

Conversion to flux:

| Limit | AB | Flux |
|---|---|---|
| Wide 10 sigma extended | 24.5 | 0.58 uJy |
| Wide 5 sigma point | 26.2 | 0.12 uJy |
| Deep (design, +2 mag) | 28.2 | 0.019 uJy |
| PSF-fit depth in AM-1 | 27.1 | 0.053 uJy |

What this changes for docs/FAINT_END.md:
1. The three Infinity sources together (0.9 uJy, I_E 24.0) are 0.5 mag brighter than the Wide 10 sigma extended limit (24.5) and about 2.2 mag brighter than the 5 sigma point limit (26.2). The brightest single source (0.50 uJy, 24.65) sits just below the 10 sigma extended limit, and the other two (25.4 and 25.9) fall below it by 0.9 and 1.4 mag, though they stay above the 5 sigma point limit. So the sum is detectable, the individual sources are near or below the 10 sigma extended limit, and depth is part of the problem for them. The 3 uJy cut is a limit of my net and the catalogue-pair route, and completeness and deblending (rounds 10 to 14) matter as well. The aperture of the 26.2 figure and the one behind flux_vis_psf are not known to match.
2. Since Q1 is Wide depth, a Deep value must not be used for Q1. If the hunt moves to DR1 Deep Fields, the 2 mag gain is a design figure and has to be marked that way.
3. The 29.8 surface brightness number is 1 sigma in 100 arcsec^2, so it cannot be used directly as a ring-detection limit. A ring needs its own limit from the per-tile RMS maps.

### R15.2 (a) Pixel-based searches in Euclid

**Euclid Collaboration: Walmsley et al. 2025, "Euclid Quick Data Release (Q1): First visual morphology catalogue", arXiv:2503.15310 (arXiv API checked 2026-12-17: first named author after the collaboration entry is Walmsley, the API gives no journal reference; full text read).**
- Zoobot foundation models, fine-tuned on a one-month Galaxy Zoo volunteer campaign, applied to 378,000 galaxies with I_E < 20.5 or SEGMENTATION_AREA of at least 700 pixels (about 1.5 percent of Q1 sources). Additional cuts: vis_det = 1, spurious_prob < 0.2, no Gaia match.
- The selection is a hard limit for me. The magnitude cut is I_E 20.5, which is 3.5 mag brighter than the Infinity core. The area cut (700 pixels at 0.1 arcsec per pixel, roughly a 1.5 arcsec radius) depends on the whole galaxy, not on the core. Whole galaxies below that size are not measured at all.
- Performance was measured on 3,500 galaxies with 25 volunteer votes each. For the Merging question the accuracy is 0.909 on all 3,463 galaxies and 1.000 on the 1,090 with vote fraction above 0.8 (Table A.1 and A.2). Accuracy, precision, recall and F1 are identical in these tables, so they are accuracy in disguise and give no false-positive rate for a rare class. There is no breakdown by magnitude. The authors say they cannot claim performance for the 184,395 galaxies in the extrapolated area range (700 to 1200 pixels).
- There is no ring question in the decision tree. Mergers are measured as none, minor disturbance, major disturbance and merger. The paper notes that models also pick up multi-merger systems that volunteers were never asked about, which suggests rare shapes can be found by inverting a common question, but it gives no recall for that.

**Sreejith and Nichol 2026, "Comparing Active Anomaly Detection Frameworks: From Light Curves to Images", arXiv:2609.36096 (arXiv API checked 2026-12-17: Sreejith and Nichol, the only two authors, 2026; abstract page not opened; submitted to Astronomy and Computing per the comments field).**
- On Euclid images, in the first 100 inspected, PineForest found 70 merging or disturbed galaxies, Astronomaly 29, Protege 19. A hybrid Protege plus PineForest search of 10,000 Euclid images returned 799 unusual objects, among them 29 strong lenses or candidates and 202 ring galaxies.
- That is the only ring count from a pixel search of Euclid data that I found. It gives no recall, precision or magnitude range in the abstract. The abstract says the lens candidates were checked against Q1 lens catalogues, which suggests Q1 images, but it does not say so for the sample itself (UNVERIFIED). I found no data or code link. So 202 rings out of 10,000 is a count of what was inspected, not a rate for the sky.

**Xie et al. 2026, "Making Euclid VIS Imaging AI-Ready: A Scalable Pipeline for Morphology, Anomaly Detection, and Similarity Search", arXiv:2609.32753 (arXiv API checked 2026-12-17: first author Jinhui Xie, 2026; abstract page not opened; accepted at ApJS per the API comment).**
- DINOv2 ViT-S/14 embeddings (384 dimensions) for 365,513 VIS cutouts taken from the Galaxy Zoo Euclid Q1 catalogue, 48 hours of production. The anomaly workflow gives 1,681 candidates that change with configuration. The abstract reports no recall and no false-positive rate, and no data release statement is on the page. The sample inherits the Walmsley et al. cuts.

**Euclid Collaboration: Cunha et al. 2026, "Euclid: Anomalus, a deep learning framework for anomaly detection in Euclid's spectroscopic and photometric data", arXiv:2612.25535 (arXiv API checked 2026-12-17 for title and date, submitted 15 December 2026, first named author Cunha; abstract page not opened).** Works on 2.86 million 1D spectra from EDF-North in DR1, not on images. Top 1 percent is enriched 7.4 times in quasars and 3.0 times in VIS drop-outs. I note it only because it shows DR1 anomaly work exists; it does not help with morphology.

**Euclid Collaboration: Siudek et al. 2025, "Euclid Quick Data Release (Q1) Exploring galaxy properties with a multi-modal foundation model" (AstroPT), arXiv:2503.15312, and Wu and Walmsley 2025, "Re-envisioning Euclid Galaxy Morphology: Identifying and Interpreting Features with Sparse Autoencoders", arXiv:2510.23749 (title, first authors and year arXiv API checked 2026-12-17: Siudek for the first, Wu and Walmsley for the second; abstract pages not opened, so the content lines below are UNVERIFIED).** AstroPT is trained on about 300,000 Q1 images with SEDs; the sparse autoencoder paper looks for interpretable features beyond the Galaxy Zoo tree. Neither reports recall for a rare morphology in the summary I saw.

What this changes for docs/FAINT_END.md:
1. Every pixel-based Euclid search I found is trained on, or inherits, the bright and extended sample (I_E < 20.5 or at least 700 pixels). None reports recall against magnitude, and none reports a false-positive rate for a rare class. So there is no published number I can use to say what the pixel route recovers at I_E 24.
2. The faint-end claim for a pixel route must therefore be marked as untested. The honest statement is that the published Euclid searches say nothing below about I_E 20.5 for whole galaxies.
3. Zoobot on our own cutouts is possible without retraining (the models are public, round 7), but any result at the faint end would need its own injection test. I should not quote 0.909 or 1.000 as recall for our case.
4. The 202 rings in 10,000 images is a useful size check: if a ring-galaxy detector sees about 2 percent of a random sample, the count is not tiny compared with the pairs I am searching, and the collisional subset would be far smaller. That is my inference, not a statement in the paper.

### R15.3 (b) Catalogues I can cross-match by position

| Catalogue | Content | Size | Licence | Limits |
|---|---|---|---|---|
| Walmsley et al. 2025, Zenodo doi 10.5281/zenodo.15002907 (record page read) | Zoobot answer fractions for Q1 bright or extended galaxies, including merging; cutouts; embeddings | 378,000 rows; morphology_catalogue.parquet 97.3 MB (csv 601 MB); cutout tars 3.7 and 3.8 GB; PCA representations 138.6 and 337.8 MB | CC BY 4.0 (from the Zenodo API) | I_E < 20.5 or area at least 700 px; no ring question; no I_E 24 sources |
| La Marca et al. 2025, Zenodo doi 10.5281/zenodo.17087033 (record page read), arXiv:2503.15317 (arXiv API checked 2026-12-17: Euclid Collaboration with La Marca as first named author) | CNN merger probability and class (0, 1, or -99 unclassified) | Q1_merger_classification.csv 39.7 MB and .fits 22.6 MB, 62.3 MB total | CC BY 4.0 | z 0.5 to 2.0 and log(M*/Msun) above 9.8; point sources, faint sources and artefacts removed; the authors state that completeness and purity depend on redshift, mass and threshold |

- Both catalogues are small enough to download in one step and match by position, with no new heavy run. The Walmsley table has coordinates only through the MER object ID cross-match columns listed on the record; I should check the column names before writing the matching code (UNVERIFIED which columns hold RA and Dec).
- La Marca et al. is the closest to a major-merger catalogue, but it was built for the AGN-merger link, not for rings. Its CNN was trained on simulations (abstract page summary, UNVERIFIED in detail). The sample size is not given in what I read.
- Ring catalogue: I found none for Euclid Q1 or DR1. The only ring count is the 202 in Sreejith and Nichol, which is not released as far as I can see. Searches for "ring galaxies" and for DR1 morphology catalogues did not complete (the arXiv API timed out or returned 429), so I cannot exclude a DR1 morphology release. This stays open.

What this changes for docs/FAINT_END.md:
1. The cross-match is cheap and worth doing as a sanity check at the bright end: how many of our catalogue pairs and candidate rings are also flagged by Zoobot Merging or by La Marca's class 1. It cannot test the faint end, because both catalogues exclude faint sources by design.
2. For a faint-end candidate, a position match that returns "no row" is expected and is not evidence against it. I should write this next to any table that uses these catalogues, so that nobody reads a missing match as a rejection.
3. A match in La Marca et al. restricts to z 0.5 to 2 and a mass cut, which also needs a photo-z. That is another reason it will not cover the faint core.
4. Licence is CC BY 4.0 for both, so reuse in the repository is fine with attribution.

### R15.4 Still open after round 15

- The A&A volume and page of Walmsley et al. (the API gives none; Crossref was not usable).
- Whether a DR1 morphology or ring catalogue exists (the searches failed on timeouts; retry later).
- The achieved Q1 VIS 5 sigma value per tile: it is only in a figure of the MER paper, and the 26.2 value is the survey design median, not a Q1 measurement.
- The aperture behind the 26.2 point-source depth.
- Whether flux_vis_psf of the three Infinity sources has the same aperture as the depth figures (it is a VIS-band PSF flux; the match is assumed, not shown).
- The data and code behind Sreejith and Nichol, and the sample size and CNN details of La Marca et al. (the full texts were not read).

### R15 summary for us

1. The three Infinity sources together (0.9 uJy) are I_E about 24.0, 0.5 mag above the Wide 10 sigma extended limit (24.5) and 2.2 mag above the 5 sigma point limit (26.2). The single sources are at about 24.65, 25.4 and 25.9, near or below the 10 sigma extended limit, so depth is part of the problem for them, and the 3 uJy cut is also a limit of my net and pair route.
2. Q1 is Wide depth (63.1 deg^2); the Deep gain of 2 mag is a design figure for later releases and the 29.8 mag arcsec^-2 limit is a 1 sigma value in a 10 by 10 arcsec box.
3. No published pixel-based Euclid search covers the faint end: Zoobot (378,000 galaxies) needs I_E < 20.5 or at least 700 pixels, and none of the anomaly papers gives recall against magnitude or a false-positive rate.
4. Two catalogues can be cross-matched by position for free (Walmsley et al., 97 MB parquet; La Marca et al., 62 MB, both CC BY 4.0), but they only test the bright end, and no Euclid ring catalogue exists that I could find (Sreejith and Nichol count 202 rings in 10,000 images, not released).
5. Unverified: journal data for these except where the API gave a journal reference (Scaramella, A&A 662, A112; Lai and Li, A&A 715, A200; Zhang et al., A&A 702, A166; Castander, A&A 697, A5) (Crossref not usable), the RA/Dec columns of the Walmsley table, any DR1 morphology catalogue, and the aperture of the 26.2 depth.

---

## Round 16 (2026-12-17): turning the null result into a rate, and checking the lifetime, the Poisson convention and the merger-rate comparison

Method: titles, first authors, years and journal references for every arXiv id below were checked against the arXiv API on 2026-12-17, and the abstract text came from the same API response. I did not open any arxiv.org/abs page, so I write 'abstract page not opened' for all of them. I did not read any full text this round. Where the API returned no journal reference I say so and do not fill it in from memory. A search for Lamb and Hearn ring simulations returned no ring-galaxy paper by that pair; the closest were Lamb 1998 (Arp 118), Hearn et al. 2000 (Arp 119) and Lamb 2003, which are about star formation in colliding pairs and not about ring lifetimes, so I do not use them. A full-text search for rare-object limit papers that quote the zero-event number did not work, because the API only searches titles and abstracts.

### R16.0 What the pipeline does now

rate_conversion.py divides the limit per deg2 by the comoving volume per deg2 (z 0.9 to 1.4, Planck18) and then by the lifetime. RESULTS.md Sect. 3 quotes a density limit of 1.0e-8 per Mpc3 and a formation-rate limit of 2.3e-7 per Mpc3 per Gyr for a lifetime of 45 Myr (38 to 50 observed, range 20 to 100). With the density fixed, the rate limit scales as 1/lifetime (my arithmetic):

| Lifetime | Formation-rate limit (Mpc^-3 Gyr^-1) |
|---|---|
| 20 Myr | 5.2e-7 |
| 45 Myr | 2.3e-7 |
| 100 Myr | 1.0e-7 |
| 200 Myr | 5.2e-8 |

### R16.1 (a) How long the ring and the two-ring phase last

I found no simulation that reports how long two rings around two nuclei are visible at the same time. What exists is single-ring lifetimes and ring-expansion timescales, and they point to a longer window than 45 Myr for a single ring, not a shorter one.

**Renaud, Athanassoula, Amram, Bosma 2017, "Morphology and enhanced star formation in a Cartwheel-like ring galaxy", arXiv:1709.02826 (arXiv API checked: first author Renaud, 2017; the API gives only "Accepted for publication in MNRAS", no volume; abstract page not opened).** Hydrodynamic simulation of a nearly head-on collision of a small companion with a larger disc. The ring radially extends and finally dissolves 200 Myr after the collision. Star formation is first in the ring, then in the spokes and then in the nucleus, so the colour and star-formation pattern changes within that window. This is a small intruder on a big disc, not two equal discs.
- rate_conversion.py: it is a published upper end for a single ring (200 Myr), twice our upper bound of 100 Myr. The comparison column of the table above shows what it would do (5.0e-8). I would not change the default of 45 Myr on this alone, because the ring stays visible only while it is bright enough for the net, and the planted rings in our test are bright by construction.
- RESULTS.md: say that 45 Myr is a visibility estimate set by the Infinity galaxy's own age, and that one simulation gives a ring life of up to 200 Myr for a different mass ratio.

**Elagali et al. 2018, "Ring Galaxies in the EAGLE Hydrodynamical Simulations", arXiv:1807.08251 (arXiv API checked: first author Elagali, 2018; the API gives no journal reference; abstract page not opened. Earlier rounds read 100,000 characters of the text).** Interaction rings live about 700 to 800 Myr in EAGLE, 1,100 Myr for multiple encounters. This is any visible ring in a cosmological box and is not a two-crisp-rings window.
- rate_conversion.py: use as the upper bound for 'a ring of any kind', not for the figure eight. No change to the default.

**Chow-Martinez et al. 2026, "Integral Field Spectroscopy of Collisional Ring Galaxies I: Stellar Populations Analysis", arXiv:2603.12429 (arXiv API checked: first author Chow-Martinez, 2026; no journal reference in the API, comment says accepted to MNRAS; abstract page not opened).** From age gradients, the collisions in Arp 143 and VII Zw 466 happened about 300 Myr and about 100 Myr before the density waves reached the observed ring radii (expansion velocities 33 and 108 km/s). Three real rings, all with a single ring.
- rate_conversion.py: real rings are observed at ages of 100 to 300 Myr after the hit, so 100 Myr as the upper end of the range is low for single rings. For the figure eight the 38 to 50 Myr of the Infinity galaxy is the only age I have for a double ring.

**Perna et al. 2025, "GA-NIFS: the highest-redshift ring galaxy candidate from a head-on collision", arXiv:2512.14874 (arXiv API checked: first author Perna, submitted 2025-12-16; abstract page not opened; submitted, no journal reference).** Ring galaxy GS18660 at z = 3.08. The most recent star formation, within the last 50 Myr, sits mainly in the ring, and the paper uses the geometry to constrain the collision timescale (the number is not in the abstract). The intruder is moving away at about 425 km/s, and ring expansion is about 200 km/s. It repeats the 0.01% local abundance.
- RESULTS.md: it shows that a ring with a star-forming age of about 50 Myr is the normal case at high redshift too, so 45 Myr is not out of line. It gives no rate.

**Chen, Wu, Kong, Liu 2018, "Ring Galaxies Through Off-center Minor Collisions by Tuning Bulge-to-disk Mass Ratio of Progenitors", arXiv:1807.06598 (arXiv API checked: first author Guangwen Chen, 2018; comment says accepted for ApJ, no volume; abstract page not opened).** The ring lifetime correlates with the initial impact velocity perpendicular to the disc. Ring strength is highest for small bulge-to-disc ratios.
- rate_conversion.py: the Infinity galaxy has massive bulges (van Dokkum et al., round 1), and Chen et al. find that rings are weaker for large B/D. This suggests the ring-visibility window for a bulge-dominated figure eight is at the short end. It is a qualitative statement from the abstract; no lifetime number there.

**Struck 2009 (arXiv:0912.4474), "Applying the Analytic Theory of Colliding Ring Galaxies" (arXiv API checked: first author Struck, submitted December 2009, no journal reference in the API, so 'Struck 2010' in round 1 stays as I wrote it without a checked year; abstract page not opened).** Systems with two rings are especially useful for constraints. For nearly flat rotation curves the ratio of the outward velocities of successive rings equals the ratio of ring sizes. This is the analytic reason why a second ring appears later and stays inside the first, so both can be seen together for as long as the outer one is still there.
- rate_conversion.py: the two-ring phase is bounded by the outer ring's life and not by a separate clock. I cannot turn that into a number from the abstract.

**Fiacconi, Mapelli, Ripamonti, Colpi 2012 (arXiv:1206.5813), Mapelli and Mayer 2012 (arXiv:1111.0028), Ma and Wu 2024 (arXiv:2401.02025), Vorobyov and Bizyaev 2003 (arXiv:astro-ph/0301525), and Mapelli et al. on Cartwheel (arXiv:0710.0780).** API checked for title, first author and year; the API gives no journal reference for the first three (Fiacconi appears as MNRAS 425, 2255 in round 5, which I did not re-check); Vorobyov and Bizyaev has A&A 400, 81 (2003) in the API; abstract pages not opened. None of their abstracts gives a ring lifetime or a two-ring duration. Ma and Wu 2024 find the minimum intruder-to-target mass ratio for a ring is about 0.5 in MOND against about 0.1 in Newtonian dynamics, which is not relevant for equal-mass discs. Vorobyov and Bizyaev measure ring propagation speeds of about 100 km/s in the Cartwheel.

What I conclude for (a). I could not find a published number for how long both rings are visible in an equal-mass face-on collision. The sourced range is one ring: up to about 200 Myr in a hydro run (Renaud), 100 to 300 Myr for three real rings (Chow-Martinez), 700 to 800 Myr for any ring in EAGLE. The 38 to 50 Myr of the Infinity galaxy is the age of this one object at the time of observation, not its total visible window. So 45 Myr is a conservative default that gives the weakest rate limit, and the sourced range for single rings pushes it to 100 to 200 Myr. I suggest quoting the rate limit for 45 Myr as the headline and showing the 20 to 200 Myr column next to it.

### R16.2 (b) The Poisson convention for zero events

The number 2.9957 is the one-sided 95% upper limit from the exact Poisson distribution, -ln(0.05) (checked by computation: 0.5 x chi-squared quantile at 0.95 with 2 degrees of freedom gives 2.99573). The chi-squared form, upper limit = 0.5 chi2(CL; 2(n+1)), is the exact solution for any n, and n = 0 gives this. Other values by the same formula: 2.303 at 90% one-sided, 3.689 at 97.5%, which is the upper end of a two-sided 95% interval. So 3.0 is a one-sided 95% limit, and it equals the upper edge of a two-sided 90% interval.

**Gehrels 1986, ApJ 303, 336 (not on arXiv; I could not verify it in the API and I did not open it).** From earlier rounds: tables and approximations for Poisson limits. The approximation I know, upper = (n+1) [1 - 1/(9(n+1)) + S/(3 sqrt(n+1))]^3 with S the Gaussian-equivalent significance, gives 2.97 for n = 0 and S = 1.645 and 1.83 for S = 1. This formula is from memory and not checked against the paper. The exact value, 2.996, is the number to quote, the approximation is 1% low.
- rate_conversion.py and RESULTS.md: use the exact 2.996 or the rounded 3.0, and write 'one-sided 95% Poisson upper limit (Gehrels 1986 convention, exact chi-squared form)'. The 3.0 in RESULTS.md Sect. 3 needs that label so that nobody reads it as a two-sided 95% (3.69).

**Feldman and Cousins 1998, "A Unified Approach to the Classical Statistical Analysis of Small Signals", arXiv:physics/9711021, Phys. Rev. D 57, 3873 (arXiv API checked: first author Feldman, 1997 submission, journal reference as stated; abstract page not opened).** The paper unifies upper limits and two-sided intervals so that the choice between them does not depend on the data, and it treats Poisson with background. For zero observed events and zero expected background, the Feldman-Cousins upper limit at 90% is 2.44 and at 95% is 3.09, slightly above the plain Poisson numbers (2.30 and 3.00). I read those two values in the paper tables later (Table IV 2.44, Table VI 3.09, see FC_TABLE_CHECK.md). With a known background above zero, the Feldman-Cousins limit for n = 0 gets lower, not higher, than the plain limit, which is why astronomers prefer it when a background exists.
- rate_conversion.py and RESULTS.md: we have no background in the sense of Feldman and Cousins, since a candidate is either confirmed or not, so the plain Poisson number is the right one, and the difference to Feldman-Cousins would be at most about 3% at 95%. I would mention Feldman-Cousins in one sentence and not use it.

**Which convention comparable searches use.** I could not find a rare-object search that says in its abstract which convention it used. The earlier round cited Sandoval et al. 2024, which reports a 95% upper limit from non-detection. Searches limited to abstracts did not return anything more. So I cannot claim that the one-sided 2.996 is 'the' convention in comparable searches; I can only say it is the standard exact Poisson limit, it is what astropy's frequentist-confidence interval gives for the one-sided case, and it matches Gehrels' tables to the digits given. This is a gap.

### R16.3 (c) The global major-merger rate to compare with

All numbers below are from abstracts; abstract pages not opened.

**Duncan, Conselice, Mundy, Bell 2019, "Observational constraints on the merger history of galaxies since z about 6: Probabilistic galaxy pair counts in the CANDELS fields", arXiv:1903.12188 (arXiv API checked: first author Duncan, 2019; comment says accepted for ApJ, no volume).** Major mergers (mass ratio above 1:4) in HST CANDELS, M* above 10^10.3 Msun: pair fraction grows as (1+z)^0.8, the rate per galaxy is 0.07 per Gyr at z below 1, and the comoving major merger rate density stays roughly constant at about 1e-4 per Gyr per Mpc^3 up to z about 6.
- rate_conversion.py and RESULTS.md: this is the number to put next to our limit. Our formation-rate limit of 2.3e-7 per Mpc^3 per Gyr is about 0.2% of 1e-4 (my arithmetic: 2.3e-7 / 1e-4 = 2.3e-3). In words: if every one of these mergers made a figure eight, we would have found about 400 times more than our limit allows. Obviously not every merger makes one, and the limit is no strong test. The ring route needs a nearly face-on hit with both discs and massive bulges, and the NED review says only about 1 in 5000 collisions gives a ring (round 1; I did not read that review in full).

**Mundy, Conselice, Duncan, Almaini et al. 2017, "A consistent measure of the merger histories of massive galaxies using close-pair statistics I: Major mergers at z < 3.5", arXiv:1705.07986 (arXiv API checked: first author Mundy, 2017; the API's journal reference field reads "MNRAS (2015) 450 (4): 3696-3707", which is a different year than the arXiv date and cannot be this paper, so I leave the journal data open; abstract page not opened).** About 350,000 galaxies in UDS, VIDEO, UltraVISTA and GAMA; pair fraction scales as (1+z)^0.8; major merger rates are 2 to 3 times lower than earlier works and depend strongly on the assumed merger timescale; about 0.5 major mergers per massive galaxy at z below 3.5. Galaxies with n above 1e-4 per Mpc^3 give a number-density-selected sample, which is closer to the 1e11 Msun nuclei of the Infinity galaxy.
- RESULTS.md: it supports using a per-galaxy rate of about 0.05 to 0.1 per Gyr for massive galaxies near z of 1. Multiplied by a comoving density of 1e-4 per Mpc^3 (the paper's selection density, not a density I measured for 1e11 Msun galaxies) that gives about 5e-6 to 1e-5 per Mpc^3 per Gyr (my arithmetic). Our limit is then about 2 to 5% of the massive-galaxy major-merger rate.

**Mantha et al. 2018, "Major Merging History in CANDELS. I. Evolution of the Incidence of Massive Galaxy-Galaxy Pairs from z=3 to z~0", arXiv:1712.06611 (arXiv API checked: first author Mantha, arXiv submission 2017-12-18; comment says accepted for MNRAS, no volume; abstract page not opened).** For M* above 2e10 Msun, the major companion fraction rises from 6% at z about 0 to 16% at z about 0.8 and falls to 7% at z about 3, and it changes with the selection (mass ratio or flux ratio). With a constant conversion (merger fraction 0.6, observability time 0.65 Gyr) it gives a rate. The paper says published merger rates disagree mostly because of selection and timescale choices.
- RESULTS.md: it tells me the global merger rate has an uncertainty of a factor 2 to 3 from timescales alone, so the 0.2% and 2 to 5% comparisons are order-of-magnitude statements.

**Conselice, Mundy, Ferreira, Duncan 2022, "A direct measurement of galaxy major and minor merger rates and stellar mass accretion histories at z < 3 using galaxy pairs in the REFINE survey", arXiv:2207.03984 (arXiv API checked: first author Conselice, 2022; comment says submitted to AAS Journals, no journal reference; abstract page not opened).** Over 0 < z < 3, a massive galaxy has on average 0.85 major mergers (above 1:4) and 1.43 minor ones. This shows that major mergers are common over the history of massive galaxies, and the figure eight is a rare outcome, not a rare merger.

**Rodriguez-Gomez et al. 2015, "The merger rate of galaxies in the Illustris Simulation: a comparison with observations and semi-empirical models", arXiv:1502.01339, MNRAS 449, 49 (API checked: first author Rodriguez-Gomez, journal reference as stated; abstract page not opened).** The simulated merger rate grows as (1+z)^2.4 to 2.8 and rises steeply above 2e11 Msun descendant mass; it is in tension with close-pair data for the most massive galaxies, where pair fractions are flat or falling. They provide a fitting function.
- rate_conversion.py: the (1+z)^m with m up to 5 in expected_count is for rings (Smirnov and Reshetnikov, Lavery). The merger rate itself evolves with m of about 0.8 (the pair fraction above 10^10.3 Msun per Duncan, Round 26, and Mundy) to 2.4 to 2.8 (the per-galaxy major-merger rate exponent per Rodriguez-Gomez, Round 28; the two are different quantities), so a figure eight that follows its parent mergers should use m below 3, and m of 5 is an extreme that only the ring counts support.

**D'Onghia, Mapelli, Moore 2008, "Merger and Ring Galaxy Formation Rates at z <= 2", arXiv:0803.0545 (arXiv API checked: first author D'Onghia, 2008; comment says accepted for MNRAS, no volume; abstract page not opened).** In LCDM the cosmic merger fraction does not evolve strongly between z = 0.2 and 2, the merger rate falls by a factor of 10 from z = 2 to now, and the collisional-ring formation rate follows the merger rate and does not scale as (1+z)^m.
- rate_conversion.py: this is a published reason to run the expected-count function with a low m (0 to 2) as well as with m of 5. The two ring-evolution priors in RESULTS.md Sect. 4 already differ by more than an order of magnitude, and this paper adds a model-based argument for the low end.

**Euclid Collaboration, La Marca et al. 2025, "Euclid Quick Data Release (Q1). First Euclid statistical study of galaxy mergers and their connection to active galactic nuclei", arXiv:2503.15317 (arXiv API checked: first author in the author list La Marca after the collaboration entry, 2025; comment says accepted for A&A, merger catalogue at Zenodo 10.5281/zenodo.17087033; abstract page not opened).** The abstract gives merger fractions of AGN and controls, and no overall merger fraction or comoving merger rate. I found no Euclid paper that states a major-merger rate density, and no JWST study of z about 1 beyond the Duan et al. 2024 (arXiv:2407.09472, MNRAS 540, 774 (2025) per the API) study of z 4.5 to 11, which is too distant to use. So there is no Euclid or JWST number to compare with at z about 1; the HST and ground-based papers above are the best available.

### R16.4 What this changes for rate_conversion.py and docs/RESULTS.md

1. Lifetime: keep 45 Myr as the headline, but cite it as the age of the Infinity galaxy and not as a measured window. Add the 20, 100 and 200 Myr columns (5.2e-7, 1.0e-7, 5.2e-8). Sources for the upper end: Renaud et al. (200 Myr, one ring), Chow-Martinez et al. (100 to 300 Myr, three rings).
2. Convention: label the 3.0 as a one-sided 95% Poisson limit (exact 2.996). A two-sided 95% would be 3.69, a 90% one-sided limit 2.30. Feldman-Cousins would change it by only a few percent at zero background (2.44 and 3.09, verified in FC_TABLE_CHECK.md).
3. Comparison to the global rate: 2.3e-7 per Mpc^3 per Gyr is about 0.2% of the comoving major-merger rate density of about 1e-4 (Duncan et al.), and 2 to 5% of a massive-galaxy rate of 5e-6 to 1e-5 (my product of per-galaxy rates and a 1e-4 density). It is therefore a weak statement: figure eights could be a few percent of massive major mergers and we would still not have seen one.
4. Evolution in expected_count: add the note that merger rates grow as (1+z)^0.8 (pair fraction above 10^10.3 Msun, Duncan, Round 26) to (1+z)^2.8 (per-galaxy major-merger rate, Rodriguez-Gomez, Round 28), and that rings alone are claimed at (1+z)^5.
5. Open: no ring-pair lifetime from a simulation of two equal discs; no stated Poisson convention in comparable searches; no Euclid or JWST merger rate density at z about 1; Gehrels 1986 not opened.

### R16 summary for us

1. No paper gives how long both rings are visible; single rings last up to about 200 Myr in a hydro run (Renaud 2017), 100 to 300 Myr in three real rings (Chow-Martinez 2026), 700 to 800 Myr in EAGLE, so 45 Myr is a conservative age-based default and the rate limit would be 1.0e-7 at 100 Myr and 5.2e-8 at 200 Myr.
2. 2.9957 is the exact one-sided 95% Poisson upper limit for zero events (two-sided 95% would be 3.69); Feldman-Cousins differs by a few percent at zero background (2.44 and 3.09, read in the paper, FC_TABLE_CHECK.md) and I found no comparable search that states its convention.
3. The comoving major-merger rate density is about 1e-4 per Mpc^3 per Gyr (Duncan et al. 2019), so our 2.3e-7 is about 0.2% of it, and 2 to 5% of a massive-galaxy-only rate (my arithmetic).
4. Merger rates grow as (1+z)^0.8 to 2.8 and ring-formation models do not scale as (1+z)^m (D'Onghia et al.), so expected_count should be shown for low m as well as m of 5.
5. Not verified: abstract pages (none opened), journal volumes where the API gave none, the Mundy 2017 journal field (inconsistent), Gehrels 1986, and any Euclid or JWST merger-rate density at z about 1.

## Round 17 (2026-12-17): the Euclid MER deblender ASTErIsM, what is published, its parameters, and whether anyone outside Euclid can run it

Method: arXiv API for title, first author, year and journal reference; the Q1 MER paper and the DR1 MER paper through arxiv.org/html with a summariser (it sees about 100,000 characters per call, so it is not a literal read, and I read each paper in the chunks that held the sections I wanted); the Lepinzan et al. paper through arxiv.org/html in its first 100,000 of about 104,850 characters; GitHub's public API for repository facts (file lists, licence field, commit dates). I installed and ran nothing. Abstract pages not opened for any paper.

### R17.1 (a) What is published about ASTErIsM and the MER deblender

**Euclid Collaboration, Romelli et al., "Euclid Quick Data Release (Q1): From images to multiwavelength catalogues: the Euclid MERge Processing Function", arXiv:2503.15305 (arXiv API checked: first named author E. Romelli after the collaboration entry, first submitted 2025-03-19, latest version v5; no journal reference in the API, comment says submitted to the A&A Q1 special issue, 23 pages; abstract page not opened).** HTML read through the summariser, characters 0 to about 200,000 of 206,971.
- Sect. 4.2, detection: SourceXtractor++ convolves with a Gaussian segmentation filter, thresholds in S/N, and keeps connected groups above a minimum area. A second, higher pair (core threshold and core minimum area) removes spurious detections around bright extended galaxies. Table 1 values: VIS filter FWHM 2.4 px, threshold 0.9, minimum area 10, core threshold 1.3, core minimum area 10; NIR 5.0, 0.4, 10, 0.55, 10. The non-filter parameters were tuned on simulated images for a false-detection rate below 1%.
- Sect. 4.3, deblending: done separately on the VIS mosaic and on the NIR stack by a component built on the ASTErIsM Python package. DBSCAN finds the sources and DENCLUE deblends overlapping ones and finds features such as spiral arms. The modification is that the kernel density estimate in DENCLUE is replaced by a convolution of the image with a kernel, run on a downsampled version of each segmentation cluster at a chosen spatial scale. Two parameters were tuned by scanning a grid on the True Universe simulation against a ground-truth segmentation map, to minimise over- and under-deblended sources: one sets the typical scale of blended sources, the other the convergence criterion for finding each source's local maximum. Known limits (Fig. 5): spiral arms can be partly over-deblended, bright-star spikes distort the segmentation of nearby galaxies.
- The text says nothing on close-pair separation, flux ratios, a faint companion near a bright source, or code availability and licence for the deblender.
- What this changes for scripts/inject_galsim.py and docs/INJECTION_PLAN.md: nothing new on the numbers, but it confirms the plan's wording. The Table 1 values set detection only. One more point for the plan: the deblender runs on a downsampled version of each segmentation cluster, so the deblender sees a coarser image than the 0.1 arcsec pixels. My inference is that a pair closer than a few pixels is more likely to merge than a full-resolution peak finder would suggest, which supports keeping our own peak finder as an upper bound.

**Euclid Collaboration, Kümmel et al., "Euclid Data Release 1 (DR1): The MERge processing", arXiv:2611.17832 (arXiv API checked: first named author M. Kümmel, first submitted 2026-11-13, latest version v3; no journal reference, comment 21 pages 20 figures; abstract page not opened).** HTML read through the summariser in three windows (about 10,000 to 210,000 characters); the first 10,000 characters I did not read separately, and the section numbers below come from the summariser.
- Sect. 2.3, "Assembly of the source list": detection with SourceXtractor++, deblending separately in VIS and NIR by "a dedicated software component based on ASTErIsM" with two topometric clustering algorithms (not named in this section), then merging into one list and one segmentation map. Detection and merging follow the Q1 paper. The same Table 1 detection values as in Q1 are used for Wide and Deep. No change to the deblender is listed and DBSCAN and DENCLUE are not named here.
- Sect. 6.1: tile 102020534 in EDF-South, Wide against nine overlapping Deep tiles at 0.3 arcsec: 96,704 of 114,810 Wide objects have a Deep match. Unmatched Wide objects are 54% VIS-detected and 46% NIR-detected, while NIR-detected objects are only about 20% of the sample. The authors read this as over-deblending in the Wide and under-deblending in the Deep data, and give four causes (Fig. 13): diffraction spikes, different S/N giving different deblending, diffuse NIR features, and unrecognised cosmics and bad pixels in NIR. Fig. 14: a lowered "deblender scale factor" enhances smaller features, fixes many critical cases and over-deblends elsewhere; no value is given. Optimising detection and deblending separately for Wide and Deep is called an active research area for DR2, and deblending is among the DR2 targets in the conclusions; no new deblender is named there. Close pairs are not discussed as a category.
- What this changes for us: it fixes the direction of the knob. A lower scale factor splits more. A pair that MER loses in the nominal setting would need the smaller factor to separate, and the paper says the nominal setting is the one that under-splits. I should not claim DR1 values for COSMOS Wide differ from Deep without saying that the two catalogues in COSMOS come from different deblender settings in practice, since S/N differs.

**Tramacere, Paraficz, Dubath, Kneib, Courbin 2016, "ASTErIsM - Application of topometric clustering algorithms in automatic galaxy detection and classification", arXiv:1609.06728 (arXiv API checked: first author A. Tramacere, 2016-09-21; the comment says accepted for MNRAS; the journal reference field is empty, MNRAS 463, 2939 is from round 10 and I did not re-check it; abstract page not opened).** I read this in round 10 (R10.2). Nothing new this round except a check of the code (R17.4). It is the only dedicated ASTErIsM paper. I found no DENCLUE-for-astronomy paper besides it: an API search for "DENCLUE" returned this paper, a statistics paper on bandwidth selection for DENCLUE (Wang 2023, arXiv:2307.03206, not astronomy), a survey of density-based clustering (Bhuyan 2023, arXiv:2306.09256), and a gamma-ray cluster analysis by the same first author (arXiv:2503.20351, A&A 697, A200 (2025) per the API; I did not read its abstract and I do not know whether it uses DENCLUE). An API search for "ASTErIsM" returned only unrelated papers.
- What this changes for us: nothing for the injection. The paper has no pair test, so it cannot give a separation.

**Lepinzan, Tomba, Romelli, Rodriguez, Tornatore, "Fast and accurate astronomical source deblending with Density-Peak Clustering", arXiv:2609.24318 (arXiv API checked: first author M. D. Lepinzan, 2026-09-21, no journal reference, comment 19 pages 25 figures; abstract page not opened).** First 100,000 of about 104,850 characters read through the summariser. This is the only paper I found that runs ASTErIsM on pairwise simulations next to another method, and Romelli is also an author of the Q1 MER paper.
- ASTErIsM is described as DBSCAN plus DENCLUE and as the deblender now used in the Euclid pipeline; the paper says DENCLUE is costly because it is iterative. No ASTErIsM parameter values or their source are given, and the paper does not say that its ASTErIsM settings equal the MER settings.
- Pairwise simulations (Sects. 3.1.1, 4.1): separation and flux ratio are "systematically varied" with no ranges in the text; separations are given in units of the PSF FWHM, taken as 2 pixels, with a Moffat PSF (FWHM 2 px, alpha 3.5), Sersic galaxies and Gaussian stars, with other shape parameters set to mean values from Q1 catalogues, no magnitudes stated. The metrics are pixel-pair precision and recall (Sect. 3.2): under-deblending lowers precision and over-deblending lowers recall. The paper's own pixel-scale sentence (0.1 arcsec FWHM equal to one pixel) does not agree with the 2-pixel FWHM; I take the 2 px as the simulation setting and I cannot resolve it from the text.
- Sect. 4.1: ASTErIsM reaches "marginally higher" precision and recall than the new method in some regions, with differences appreciable mainly below about 5 to 10 pixels of separation. This is a comparison, not a statement that ASTErIsM fails below a given separation, and I cannot tell from the text which method is better at which separation. Photometry (FLUX_ISOAREA) differs typically by under 1% and by 5 to 7% in the hardest cases.
- Faint companion (Sect. 3.2, Fig. 4): one example in which the new method partially detects a faint companion and ASTErIsM misses it. Magnitudes and separation are not stated. It is a single case and says nothing general.
- Multi-source tests (Sects. 3.1.2, 4.2): 400 images of 1500 by 1500 pixels with about 30 sources each; the new method recovers 5,515 ground-truth sources against 5,101 for ASTErIsM, about 8% more, with 5,062 common to both. On Q1 data the two agree on isophotal area, ellipticity and position angle with growing scatter for small and elongated sources.
- Runtime (Sect. 4.5.1): ASTErIsM takes several tens of minutes to over an hour per Q1 image; the new method 15 to 200 s on 12 threads.
- What this changes for us: this is the nearest to a published statement that ASTErIsM misses a faint companion, but it is one example. I should cite it as evidence that the nominal MER deblender can lose a faint source near a bright one, and not as a limit. For the injection I would fix the pair FWHM scaling the same way, expressing separation in FWHM units, which `scaled_separation` in scripts/inject_galsim.py already does. The paper's 5 to 10 pixel scale equals 0.5 to 1 arcsec at the MER pixel size; my own conversion, and it falls inside our 0.3 to 2 arcsec window, so the window is where the paper says methods differ.

### R17.2 (b) Parameters and the values used in Q1 and DR1

- Scale factor: Q1 Sect. 4.3 calls it the parameter that "sets the typical scale of blended sources"; DR1 Sect. 6.1 calls it the "deblender scale factor". No number in either paper (searched the sections named; in round 13 I searched the full text of both). The Q1 text does not state whether the scale is in pixels, in units of a size or a ratio.
- Convergence criterion: the second tuned parameter, no value anywhere.
- Minimum contrast: none exists in this deblender as published. The Q1 paper uses no contrast parameter for ASTErIsM. SourceXtractor++ has its own multi-threshold contrast setting, but the MER papers do not list it, and its use for MER deblending is not stated.
- Minimum area: only the detection minimum area of 10 pixels (VIS and NIR) and the core minimum area of 10 pixels. There is no separate deblending area in Q1 or DR1.
- Detection values, identical in Q1 and DR1 (Wide and Deep): VIS 2.4, 0.9, 10, 1.3, 10; NIR 5.0, 0.4, 10, 0.55, 10.
- The 2016 paper's values (R10.2): kernel bandwidth h about 0.1 to 0.15 times the cluster's maximum extent, hill-climbing threshold 0.01 in the example, sub-source acceptance by minimum pixel count, maximum pixel count and flux fraction, no numbers in the text I read. These are for SDSS stamps and are not the Euclid values.
- A later pipeline from the ASTErIsM author (R17.4) has command-line defaults h_min 0.05, h_max 0.20, K_denclue 8, validation significance 1.5, minimum validated size 1 pixel. These are my reading of the argument defaults in a 2019 to 2020 research script, which was run on SkyMaker and CANDELS-based pairs; they are not MER values and I should not quote them as such.
- What this changes for us: INJECTION_PLAN.md already says the DENCLUE parameters were not found; that stays true. I would keep the sentence that a SourceXtractor++ run varies its own deblending settings, and I would add that no published number exists to anchor a "MER setting" for ASTErIsM.

### R17.3 (c) Published statements on the splitting limit and on faint companions

- A minimum separation or flux ratio: none in the Q1 paper, the DR1 paper, the 2016 paper, or Lepinzan et al. The closest are Lepinzan's 5 to 10 pixel scale (where the two methods differ most, not a limit) and the faint-companion example (ASTErIsM misses it).
- Faint companion near a bright core: one case (Lepinzan Fig. 4) and the 2016 paper's scaling of the kernel with parent size (my inference from R10.2, not a statement in any paper, that a compact faint secondary inside a large bright parent is more likely absorbed).
- Failure directions: Q1 Fig. 5 (spiral arms and spikes over-deblended) and DR1 Sect. 6.1 (over-deblending in Wide, under-deblending in Deep). So over-splitting of a ring into clumps is documented, and losing a faint nucleus is documented only in the single example.
- What this changes for us: our recovery table should report both outcomes next to each other (lost companion and extra sources around a ring), which `classify_outcome_two_reach` and `recovery_including_fragments` in scripts/inject_galsim.py already support. I should say in the plan that no published limit exists, so any threshold we quote comes from our own injection and not from MER documentation.

### R17.4 (d) Can an open implementation be run on our cutouts without a SourceXtractor++ build?

Short answer: no. I found no public, licensed, runnable implementation of ASTErIsM or of the Euclid-adapted deblender. GitHub facts below are from the public API; I did not clone, install or run anything.
- **github.com/andreatramacere/asterism**: description "python AStronomical Tools for clustering-based dEtectIon and Morphometry"; the repository holds only a README (no source code). The README says the code will be available when the documentation is finished and tells people to request it by email. No licence field; last push 2016-10-21; created 2016-07-20; 0 stars; language not detected. The README says the code is Python with the DENCLUE kernel in Cython.
- **github.com/andreatramacere/asterism_doc**: Sphinx documentation sources and build files (HTML language tag), no licence, last push 2016-12-12. It is documentation, not the package. I did not read it.
- **github.com/andreatramacere/deblending_pipeline**: Python (about 113 kB), no licence file or licence field, setup.py has an empty licence string and version 0.0.0, last commit 2020-01-08 (last push 2020-01-24). It is a driver that imports `asterism.analysis_pipelines.source_detection`, which is not in any public repository I found, and it expects SExtractor segmentation maps as input ("sextractor_detection/segmap_detthr_1.2_minarea_10"). So it needs SExtractor output and the missing asterism package, and it is not runnable on its own.
- **PyPI "asterism"**: a different package (author Samuel Mathias, MIT licence per the PyPI record). It is not the astronomy code and I should not mix them up.
- **Euclid-adapted deblender**: no repository, licence or availability statement in the Q1 paper, the DR1 paper, or Lepinzan et al. A GitHub repository search for the Euclid deblender found nothing.
- **Lepinzan et al. Advanced Density Peak method**: C with OpenMP and an optional Python module per the paper, but the text I read gives no repository URL or code licence (the CC BY-NC-ND 4.0 on the arXiv page is the paper's licence); my GitHub search for a repository by the authors found nothing. Not available as far as I can tell.
- Licence consequence: code with no licence is all rights reserved by default, so even the 2020 pipeline could not be copied into our repo without the author's permission. Asking Andrea Tramacere by email is the route the README itself names.
- What this changes for scripts/inject_galsim.py and docs/INJECTION_PLAN.md: the ASTErIsM route stays closed. The three options in the plan (our peak finder, SourceXtractor++ as a stand-in, real pairs as anchor) are still the full list. One addition to consider: a small DENCLUE-like stand-in of our own (Gaussian smoothing at 0.1 to 0.15 times the parent size, hill climbing to attractors, merging attractors) would follow the 2016 paper's description. It would be our implementation of the published idea, labelled as such, and not MER. It does not need SourceXtractor++, but it adds code to write and test, and it has no way to be checked against the real tuning, so I would build it only if the SourceXtractor++ route fails.

### R17 summary for us

1. The MER deblender is ASTErIsM (DBSCAN to find sources, a modified DENCLUE with a convolution kernel on a downsampled cluster to split them), described in Q1 Sect. 4.3 and DR1 Sect. 2.3; the only dedicated paper is Tramacere et al. 2016, and no separate DENCLUE-for-astronomy paper exists.
2. Two parameters were tuned on the True Universe simulation (a blend-scale factor and a convergence criterion) and neither value is published for Q1 or DR1; the only numbers are the SourceXtractor++ detection values (VIS 2.4, 0.9, 10, 1.3, 10), the same in both releases.
3. No paper gives a minimum separation or flux ratio; Lepinzan et al. 2026 show one example where ASTErIsM misses a faint companion and say the methods differ mostly below 5 to 10 pixels (0.5 to 1 arcsec), and DR1 says the nominal setting under-splits in Deep and over-splits in Wide.
4. No runnable ASTErIsM exists in public: the asterism repository has a README only and no licence, the 2020 pipeline needs the missing package and has no licence, and the new density-peak code has no repository I could find, so the plan keeps its three options and the ASTErIsM route stays closed unless the author is asked.
5. Not verified: abstract pages (none opened), the summariser-read section numbers, the first 10,000 characters of the DR1 paper, the MNRAS volume of the 2016 paper, the Lepinzan pixel-scale inconsistency, and whether the Euclid deblender code is available on request.


## Round 18 (2026-12-17): what the deblender papers say about close pairs

I opened both papers as PDFs and extracted the text. I did not read either one end to end.

- ASTErIsM (Tramacere et al. 2016, arXiv:1609.06728): it gives no minimum separation in FWHM or pixels, no flux-ratio limit and no efficiency curve against separation. It only says in words that the density step can split close sources even when their fluxes differ a lot (Sect. 2.2), and Fig. 4 shows one pair a few pixels apart that the clustering step alone merges. So it cannot be cited for a resolution limit.
- Lepinzan, Tomba and Romelli (arXiv:2609.24318v1): simulated Euclid VIS-like pairs with a Moffat PSF of FWHM 2 pixels, star-star, star-galaxy and galaxy-galaxy. The heat maps (Figs. 5 and 6) cover separations from 2.5 to 40 in steps of 2.5 and flux ratios from 0.01 to 1.00, with a matching radius of 15 pixels. The axis unit is ambiguous (labelled in PSF FWHM, but the text talks about 5 to 10 pixels); if it is pixels, 2.5 pixels is about 1.25 FWHM. There is no table of recovery fractions, so any numbers below are read off the figures by eye.
- Read off by eye: at the smallest separations (2.5 to 10) both methods lose precision (about 0.4 to 0.8 in places), ASTErIsM is somewhat worse at 7.5 to 10 for flux ratios below about 0.15, and both are close to 1.0 beyond about 15 to 20. On 400 multi-source images the new method recovers 5515 sources against 5101 for ASTErIsM (about 8% more). I did not read the appendices.

What this changes for me: there is still no published number for ASTErIsM completeness against separation for galaxy pairs at Euclid depth, so the GalSim injection test stays the only way to measure it. The Lepinzan figures are the closest published check, and I can compare my own recovery curve against their heat maps once I have one.


## Round 19 (2026-12-18): published close-pair completeness in deep surveys

I downloaded the PDFs and searched the extracted text. I did not open any figure images, so values that exist only in figures are unread. I did not read COSMOS2020, 3D-HST, KiDS, the Euclid Q1 MER paper or Bosch et al. 2018 for this round.

I found no paper that injects controlled pairs at stepped separation and flux ratio, which confirms round 14.

- Yadav et al., arXiv:2610.10986 (DeepDISC on LSST Data Preview 1): completeness is about 88% for neighbours 2 to 4 arcsec away and about 53% below 1.5 arcsec (about 2 PSF FWHM at 0.7 arcsec), from Fig. 6. This is a deep-learning detector on real data against HST-derived truth, with no flux-ratio axis, so it is not an injection test and does not transfer to MER.
- Hoekstra, Kannawadi and Kitching 2020, arXiv:2010.04178: Euclid VIS-like simulation, SExtractor, 3 pixel match radius. Fig. 1 shows that galaxies with a neighbour within 2 arcsec are detected "considerably" less often than isolated ones, with no number in the text; Fig. 3 shows detection bias against distance to the nearest object. Nothing is quantified below 2 arcsec.
- arXiv:2506.22658 (Euclid-like and LSST-like blending, shear): blending costs the Euclid-like catalogue only a few percent of its total number (joint detections 32.25 against 33.95 per arcmin^2, random against grid placement). No separation curve.
- Blending Toolkit (arXiv:2409.06986) and DB-Bench (arXiv:2607.28475): recall is plotted against SNR and blendedness, not separation. The toolkit could produce a stepped-separation test, but I found no published one, and a VIS survey definition would have to be written by hand.
- Ramel et al. (arXiv:2412.02587, 2310.02079) and the Euclid Abell 2390 injections (arXiv:2507.07629) give blend fractions or recovery against magnitude and cluster radius only.

What this changes for me: pairs at 0.2 to 1.5 arcsec in VIS are about 1 to 10 PSF FWHM. The only comparable number is the Yadav loss below about 2 FWHM, which is a different detector. Nothing published constrains 0.2 to 0.5 arcsec, so the GalSim injection test stays necessary.


## Round 20 (2026-12-18): follow-ups to the Infinity galaxy

I searched the arXiv API for titles and abstracts only and opened no PDFs. A paper that cites the Infinity galaxy without the name in its abstract could be missing.

I found no paper that follows up the Infinity galaxy itself, and none that reports a second figure-eight or twin-ring system. The only hits are Schleicher (2603.24550, already recorded) and the two discovery papers.

- Ulivi, Mannucci et al. (Euclid), arXiv:2508.19494, abstract only: a CNN on about 6000 Q1 quasars finds about 0.25% dual candidates at about 0.4 arcsec (about 3 kpc at z = 1), with contamination under 20% below 0.5 arcsec and high above it. This is the only number I found on how common sub-arcsec nucleus pairs are in Euclid, so it is a usable prior and a template for recall at these separations. It is a quasar search, not a collision search, so it does not give a rate for what I am looking for.
- Randriamanakoto et al., arXiv:2604.13655, abstract only: HST data on the collisional ring galaxy Arp 147, 211 knots, about 60% younger than 10 Myr. A local ring template with no rate. Low value for the rate.
- Mezcua et al. (arXiv:2604.13170), Perna et al. (2512.14874) and Vizgan et al. (2603.11575) were already recorded. None changes the rate argument: the first has separations of 20 to 51 kpc, the other two are single rings at z = 3.08 and z = 4.01.
- Bullseye (Pasha and van Dokkum, arXiv:2502.09722), a nine-ringed galaxy, appeared in the search. I did not open it.


## Round 21 (2026-12-18): Ulivi et al., what MER does with sub-arcsec pairs

Ulivi, Mannucci et al., arXiv:2508.19494v2, a CNN search for dual and lensed AGN in Euclid Q1. I opened the PDF and read Sects. 2.3 to 2.5, 3.1 to 3.5, 4.1 to 4.5, the start of 5.1 and Tables 2 and 3. I did not read Sect. 5.2 onward, the appendices, the figures (captions only) or the colour and PSF-subtraction details of Sects. 4.2.1 and 4.2.2.

- Mock pairs (Sect. 2.4): 100,000 stamps, half single and half dual, with point-source AGN. The PSFs come from the Q1 pipeline PSF grid. The primary has I_E around 21; the secondary has a separation uniform over 0.1 to 0.8 arcsec and a magnitude between the primary's and 25. Hosts are real Q1 galaxies at 0 to 10 times the point-source flux, injected into real Q1 background, 3 x 3 arcsec stamps.
- Recall (Sects. 3.2 to 3.5): overall completeness about 78% with about 2% false positives. At 0.2 to 0.3 arcsec the average completeness is about 60% for contrast up to a factor of 10. Visual inspection of the mocks gets only 4% right at 0.15 to 0.2 arcsec and 60% at 0.25 to 0.3 arcsec. Above 0.5 to 0.6 arcsec a plain star finder does better than the CNN at the adopted threshold.
- Sample (Sect. 4, Table 3): 15,317 quasars cut to 5993; 49 pass the cuts, of which 32 are accepted as dual after visual inspection. That is about 0.25% dual candidates, about 12 of them below 0.45 arcsec.
- MER (Sect. 4.4): the paper says MER is not effective for pairs under 0.8 arcsec with a flux ratio above 2, and only about one third of the 32 accepted candidates have two MER entries. SExtractor cannot split components that have no saddle (Sect. 3.1).

What this changes for me: this is the first statement I found from Euclid authors that MER is not effective for pairs below 0.8 arcsec at flux ratio above 2. It supports doing the pair search on pixels and not on the catalogue, and it suggests that a catalogue-based route could lose many of the closest pairs. It is a quasar sample with point-source companions, so the fraction one third is not a completeness for galaxy cores. The injection test still has to measure that.


## Round 22 (2026-12-18): Euclid merger and morphology catalogues to cross-match against

Most of what I found here is already in earlier rounds (La Marca et al., the Q1 visual morphology catalogue, the polar-structure paper). I read abstracts and parts of the PDF text, not the full papers.

- La Marca et al., arXiv:2503.15317 (already logged): stellar-mass-complete galaxies at z = 0.5 to 2, 563,683 in total, of which 105,037 (18.6%) are classified as mergers, 254,564 (45.2%) as non-mergers and 204,082 (36.2%) are unclassified. The CNNs are trained on TNG simulations with a late-stage merger definition that excludes wide pairs. The catalogue is on Zenodo (DOI 10.5281/zenodo.17087033). This is the most direct merger list to cross-match against at 0.5 < z < 1.5. I did not extract a separation or surface-brightness cut.
- Walmsley et al., arXiv:2503.15310 (already logged): 378,000 bright or extended galaxies (I_E < 20.5 or segmentation area of at least 700 pixels). The abstract names ongoing mergers as a feature but gives no count, and I saw no ring flag. The area cut excludes compact pairs. Catalogue on Zenodo (DOI 10.5281/zenodo.15002907).
- Polar-structure galaxies in Euclid, arXiv:2610.34049 (already logged, abstract only): about 100 high-confidence polar-structure galaxies in about 10% of the Q1 footprint, plus separate face-on rings. No ring count, no rate, and I did not find a public table.
- arXiv:2511.15006 and arXiv:2510.12173 (new, abstracts only): deep-learning merger classifiers on mock CANDELS images from TNG50 at z of about 1, with about 65 to 73% accuracy. Simulation only, no real-sky catalogue. They are a reminder that classifier completeness for mergers is limited by viewing angle.

What this changes for me: I found no Euclid list of rings or figure-eight systems to cross-match against. The merger catalogue of La Marca et al. is the one to use for a check of how a candidate is classified, and its unclassified band (about 36%) means a missing flag proves nothing.


## Round 23 (2026-12-18): the Bullseye ring galaxy

Pasha and van Dokkum, arXiv:2502.09722, "The Bullseye: HST, Keck/KCWI, and Dragonfly Characterization of a Giant Nine-Ringed Galaxy". I opened the abstract page and the PDF and read the abstract, the introduction and a keyword-guided sample of the body, not the full text.

- Object: LEDA 1313424, a collisional ring galaxy at z = 0.039, with nine detected rings and a tenth inferred. It was found by chance in Legacy Surveys DR9 images by eye, not by a search.
- Geometry: a near head-on impactor, probably a nearby dwarf, dropping through the disk centre at roughly 700 km/s if the collision was head-on. The ring radii are compared with an analytic ring-ratio prediction.
- Rarity: the ring phase is described as very short, and no earlier collisional ring galaxy had more than three rings. The paper gives no number density and says nothing about searches with HST, JWST or Euclid. A keyword search found no mention of the Infinity galaxy or the Cosmic Owl.

What this changes for me: nothing for the rate. It confirms that ring systems of this kind have so far been found by eye and by chance, which is why a systematic search has no published rate to compare against.


## Round 24 (2026-12-18): COSMOS-Web catalogue, blending and data access

I read abstracts through the arXiv API and downloaded the PDFs of the two data papers and searched their text. I did not read them in full.

- Shuntov et al., arXiv:2506.03243 (COSMOS2025): 784,016 sources over 0.54 deg2 in four NIRCam bands. Detection runs SEP in a cold and a hot mode on a chi2 image (the cold mode finds 72.3%, the hot mode adds 27.7%), and the photometry uses SourceXtractor++ profile fitting that groups neighbours and fits them together. Completeness is given only against PRIMER-COSMOS sources by magnitude. A text search found no close-pair completeness, injection test or minimum separation, so this is a gap for the faint-end plan.
- Franco et al., arXiv:2506.03256 (COSMOS-Web data reduction): mosaics at 0.03 and 0.06 arcsec per pixel, 5 sigma depths of 26.7 to 28.3 AB in 0.15 arcsec apertures. I did not check the PSF width.
- Casey et al., arXiv:2211.07865 (overview, abstract only): 255 hours, 0.54 deg2.
- A COSMOS-Web morphology catalogue of about 780,000 galaxies (arXiv:2606.14869, abstract only) uses single and double Sersic fits, with no merger sample or close-pair numbers in the abstract.
- Data access: the catalogue is browsable at cosmos2025.iap.fr, and the mosaics are on the COSMOS-Web public data page (exchg.calet.org/cosmosweb-public/DR1/). I found no licence text for either, so I would check it before using any pixels in this repository.
- I found no COSMOS-Web ring-galaxy or close-pair merger catalogue in four keyword searches, which is not exhaustive.

What this changes for me: the faint-end plan has public images but no published completeness for close pairs, so it would need its own injection test there as well.


## Round 25 (2026-12-18): X-ray luminosity of the Infinity galaxy corrected

I opened both van Dokkum et al. PDFs as text: paper I (arXiv:2506.15618) and paper II (arXiv:2506.15619 v2). I read footnote 1 on the first page of paper II.

- Footnote 1 says paper I wrongly gave L_X = 1.5e44 erg/s. It used the 16 ks wide-survey Chandra exposure instead of the roughly 162 ks that applies to the central COSMOS region. The corrected value is about 1.5e43 erg/s.
- Paper II also gives L([OIII]) = 8e42 erg/s and radio about 2e26 W/Hz at 144 MHz, unchanged.
- My docs also carry 6.7e43 erg/s (flux 9.3e-15, from the Cosmic Owl paper, Li et al. 2025, arXiv:2506.10058). That is about 4.5 times the corrected value; on one footing the two papers differ by about 2 to 2.5 (XRAY_LUMINOSITY_CHECK.md). They are two measurements of the same source.

What this changes for me: the extra point in the ranking bonus had a threshold of 1e44 erg/s, above the corrected luminosity of the template itself. The threshold is now 1e43 erg/s. It is still my own choice and not from a paper.

Addendum to round 25 (2026-12-18), the two luminosities. The 6.7e43 erg/s and the flux of 9.3e-15 erg/s/cm2 come from the Cosmic Owl paper (Li et al. 2025, arXiv:2506.10058, round 1), not from Li et al. 2024 (arXiv:2405.14980, a COSMOS-Web dual-AGN paper that only lists the source as a weak dual candidate). With Planck18 at z = 1.14, a photon index of 1.8 and no absorption, I get 7.1e43 erg/s in the observed 0.5 to 10 keV band and 3.7e43 erg/s rest-frame 2 to 10 keV from that flux, so the 6.7e43 reads as an observed-band value. The corrected 1.5e43 erg/s of van Dokkum et al. paper II is still a factor of about 2.5 below the rest-frame 2 to 10 keV value, and the paper I flux of 4.1e-14 would give about 1.9e44 erg/s. Band and K-correction explain the first pair only. The rest needs a different flux or exposure, which I have not found. I did not read the Cosmic Owl paper again for this check.

Second addendum to round 25 (2026-12-18), the Cosmic Owl numbers. I opened the Cosmic Owl paper (Li et al. 2025, arXiv:2506.10058v2) and read its X-ray passages, not the rest. It takes cid_1139 from the Chandra COSMOS Legacy catalogue (Civano et al. 2016) with an exposure of 182.63 ks, a count rate of 5.9e-4 counts/s in 0.5 to 7 keV, a flux of 9.33e-15 erg/s/cm2 in 0.5 to 10 keV and a luminosity of 6.74e43 erg/s in the same band, with a flat cosmology of Omega_m = 0.3 and H0 = 70. That luminosity equals 4 pi d_L^2 times the flux at z = 1.14, so it is an observed-band value without a K-correction, and the paper gives no photon index and no 2 to 10 keV flux. The long exposure supports the correction in paper II, which says the 16 ks exposure used in paper I was wrong. It does not explain the 1.5e43 erg/s of paper II, which is about 4.5 times below the Owl value and would need a rest-frame 2 to 10 keV fraction of about 0.3 of the 0.5 to 10 keV luminosity. I have not checked that fraction. So the X-ray luminosity of the Infinity galaxy is somewhere between about 1.5e43 and 7e43 erg/s depending on the paper and the band, and my threshold of 1e43 sits below all of these values.


## Round 26 (2026-12-18): the evolution exponent and the global merger rate, read in the papers

I opened both PDFs, extracted the text and read the results sections. I did not read the rest of either paper or any paper they cite.

- Smirnov and Reshetnikov, arXiv:2209.06875. The fit is for a number density, n(z) = n0 (1+z)^m, with n0 the local density from their SDSS luminosity function. Collisional ring galaxies: 56 objects at 0 < z <= 1.4 taken from Lavery 1996 and 2004 and Elmegreen 2006 over 1.39e-4 sr, giving m = 5.2 +/- 0.2. Polar-ring galaxies: 3 candidates at z = 0.71, 1.24 and 1.30 in the HDF-N and HUDF (1.89e-6 sr), giving m = 7.0 (+0.6, -1.2). The errors are formal and Poisson-only; there is no completeness correction and the samples are small, so the real uncertainty on m is much larger. The paper also says the growth is probably not monotonic. So "m of 5 or more" is right as a statement of what the paper fits, and it rests on 56 collisional rings and 3 polar rings.
- Duncan et al. 2019, arXiv:1903.12188. A major merger is a mass ratio above 1:4 at a projected separation of 5 to 30 kpc, in two mass bins (log M* of 9.7 to 10.3, and above 10.3). The pair fraction scales as (1+z)^m with m = 0.8 +/- 0.2 above 10^10.3 Msun and m = 1.8 +/- 0.2 in the lower bin. The merger rate per galaxy is 0.07 +/- 0.01 per Gyr at z < 1 above 10^10.3. The comoving merger rate density (Table 6, in units of 1e-4 per Gyr per Mpc^3) is 1.80 for 0.5 <= z < 1 and 1.24 for 1 <= z < 1.5 above 10^10.3, and 4.72 and 3.61 in the lower bin.

What this changes for me: the global rate of about 1e-4 per Mpc^3 per Gyr is right as an order of magnitude, but it applies to galaxies above 10^10.3 Msun (1.2 to 1.8e-4 at z of about 1), and the lower mass bin is 3 to 5 times higher. The exponent m = 0.8 belongs to the pair fraction above 10^10.3 and not to a rate; the 2.8 I quote for mergers comes from Illustris (Rodriguez-Gomez et al.), which I have not checked in this round.


## Round 27 (2026-12-18): how long a ring stays visible

I downloaded the PDFs, extracted the text, searched for timing terms and read the key passages. I did not read any of them in full. The arXiv API timed out often, so the search was not exhaustive.

I found no paper that gives a visibility time for two rings at once. The simulations all model one ring on a primary disc.

- Renaud et al., arXiv:1709.02826: a Cartwheel-like run with a 1:2 mass ratio and a near head-on hit. The ring expands at about 120 km/s and dissolves about 200 Myr after the collision. There is no surface-brightness limit or orientation criterion for "dissolves". A faint inner ring is described as hard to identify.
- Mapelli et al., arXiv:0710.5354: the ring appears about 100 Myr after the collision, stays dense for the first 300 Myr or so and is barely visible at 0.5 Gyr.
- Elagali et al., arXiv:1807.08251 (EAGLE): ring lifetime is counted from closest approach until the ring holds less than half of new stars younger than 30 Myr. The median is 700 Myr for one pass. This is a star-formation ring, not a surface-brightness limit, and I found no double-ring statistics.
- Chow-Martinez et al., arXiv:2603.12429: observations of Arp 143 and VII Zw 466 hit about 300 and 100 Myr ago. It quotes model ring lifetimes of about 1e8 yr and, elsewhere, about 1e7 yr, which are inconsistent. It does not derive a visibility time.
- Infinity galaxy (arXiv:2506.15618) and Cosmic Owl (arXiv:2506.10058), the same object in two papers: collisions about 50 Myr and 38 Myr ago, from velocity differences of 250 to 260 km/s and projected separations of 15 kpc (deprojected) and 9.62 kpc. These are ages of the systems, not visibility limits. The Owl paper says twin-ring formation needs simulations.
- Not read: Struck 2010 on II Hz 4, Gerber, Lamb and Balsara 1996, Fiacconi 2012 (arXiv:1206.5813), Appleton and Struck-Marcell 1996, and the Infinity companion paper (arXiv:2506.15619).

What this changes for me: 45 Myr matches the observed ages of 38 to 50 Myr, but single-ring simulations give 200 to 500 Myr of visibility. The two-ring window has not been simulated, so my table from 20 to 200 Myr is an assumption and not a published constraint. A longer lifetime would lower the rate limit, so 45 Myr is the conservative choice.


## Round 28 (2026-12-18): the Illustris merger-rate exponent, read in the paper

Rodriguez-Gomez et al. 2015 (arXiv:1502.01339). I opened the PDF and read the abstract, Sects. 5.3 to 5.5 and Table 1. I did not read Sects. 1 to 3, the discussion or the figures themselves.

- The exponent of 2.4 to 2.8 in (1+z)^m that I quote is for the merger rate per galaxy, not for a rate density per comoving volume. It applies to major mergers (stellar mass ratio of at least 1/4), with the exponent about 2.87 for galaxies of about 1e9 solar masses and about 2.43 for about 1e11 solar masses. The fit has an overall (1+z)^2.46 term, and the slope hardly depends on the mass ratio.
- The paper has no fit for a merger rate density, so a volume density would need the galaxy number density folded in.
- The comparison with observations in the paper quotes an observed slope of (1+z)^2.2 to 2.5 for galaxies above about 1e10 solar masses.

What this changes for me: the "2.4 to 2.8 for mergers" in my notes is right as a per-galaxy rate exponent and should not be set next to a number-density exponent without saying so. Duncan et al. (round 26) give 0.8 for the pair fraction and a nearly constant rate density, so the merger-side exponent for a density depends on the definition and ranges from about 0 to about 2.8.


## Round 29 (2026-12-18): sky coverage of the cross-match surveys

I read arXiv abstract pages and API summaries only, and no full text. Several arXiv ids I guessed first were wrong and were discarded.

Galactic coordinates of the three Euclid fields, computed with astropy: EDF-N l = 95.7, b = +29.9; EDF-F l = 224.1, b = -54.5; EDF-S l = 256.0, b = -47.2.

- eRASS1 (arXiv:2401.17274): the abstract says the catalogues cover the half sky with German consortium data rights, but gives no numeric longitude range, and the clusters paper (arXiv:2402.08452) says only "western Galactic hemisphere". I could not confirm l > 180 from the text (confirmed in the addendum below). If it is l > 180, EDF-F and EDF-S are covered and EDF-N is not (confirmed in the addendum below).
- VLASS (arXiv:1907.01981, API summary only): Dec above -40, 33,885 deg2. EDF-N and EDF-F are inside; EDF-S (Dec -48.4) is outside. I did not check the upper declination limit.
- EMU: the 2011 design papers (arXiv:1106.3219 and others, API summaries) say the Southern Sky up to Dec +30, so EDF-N is outside. EDF-F and EDF-S are inside the nominal range. Whether EMU has observed or released tiles there is not verified; the pilot (arXiv:2108.00569) is 270 deg2 in the DES area. Later check: the current plan ends near Dec -10 (EMU_DEC_RANGE.md), and EDF-South is probably covered by released tiles while Fornax has none centred on it (EMU_TILES_CHECK.md).
- RACS (arXiv:2012.00747): first release covers Dec below +41, so EDF-N is outside and EDF-F and EDF-S are inside.
- LoTSS-DR2 (arXiv:2301.07697 and 2310.07627): about 5,600 to 5,700 deg2. I did not read the footprint here; later checks put EDF-N outside DR2 (LOTSS_EDFN_CHECK.md) and probably inside DR3 (LOTSS_DR3_CHECK.md).

What this changes for me: for the three Q1 fields the radio cross-match is possible at EDF-F (VLASS, RACS, nominally EMU) and partly at EDF-N (VLASS, maybe LoTSS) and EDF-S (RACS, nominally EMU), and eRASS1 only reaches the southern fields if the l > 180 assumption holds (confirmed in the addendum below). The release status of EMU tiles is the open point.

Addendum to round 29 (2026-12-18), from the papers and pages themselves. I opened the eRASS1 data release paper (Merloni et al. 2024, arXiv:2401.17274, text extracted), the eROSITA-DE DR1 page, the EMU pilot paper (arXiv:2108.00569), the EMU survey page and the LoTSS-DR2 paper (Shimwell et al. 2022, arXiv:2202.11733).

- eRASS1: the German half is defined as the western Galactic hemisphere, 359.94 > l > 179.94 deg, and the DR1 page gives 20626.5 deg2. So EDF-F (l = 224.1) and EDF-S (l = 256.0) are inside and EDF-N (l = 95.7) is outside. I did not check the exposure at each field.
- EMU: the pilot is 270 deg2 in ten tiles at RA 20:27 to 22:05 and Dec -51 to -60, so it does not cover EDF-F or EDF-S. The old plan had 1280 tiles south of Dec +30; the current plan has 1014 tile observations up to about Dec -10 (EMU_DEC_RANGE.md), so EDF-N is outside the survey. The EMU survey page says observing is under way and shows a footprint map of completed and released tiles, but the map is an image and I could not read which tiles are released. EMU_TILES_CHECK.md later read the progress table: EDF-S is probably covered, Fornax has no released tile centred on it.
- LoTSS-DR2: 5634 deg2 in two regions, one centred at 12h45m +44.5 deg (4178 deg2) and one at 1h +28 deg (1457 deg2). EDF-N (RA 17h59m, Dec +66) is probably outside both, which the later coverage-file check confirmed for DR2 (LOTSS_EDFN_CHECK.md); DR3 probably covers it (LOTSS_DR3_CHECK.md).


## Round 30 (2026-12-18): VIS depth of the Q1 fields and the 3 uJy floor

I downloaded the Q1 overview paper (arXiv:2503.15302), the Q1 VIS paper (arXiv:2503.15304) and the Q1 MER paper (arXiv:2503.15305), extracted the text and read the relevant passages, not the full papers.

- Arithmetic: m_AB = 23.9 - 2.5 log10(flux in uJy) gives 23.9 for 1 uJy and 22.7 for 3 uJy. This is the AB zero point and holds in any band.
- The Wide Survey target in the MER abstract is I_E = 24.5 at 10 sigma. I found no 5 sigma Wide value stated in the paper; about 25.3 at 5 sigma is my own arithmetic.
- MER Sect. 9.2 and Fig. 13: the Q1 5 sigma depths use 2 arcsec diameter apertures on the sky background, and the paper calls them relative, not absolute. Fig. 13 shows I_E near 24.5 for one EDF-S tile, read off the plot axis.
- Overview paper: the three Q1 deep fields (EDF-N 22.9, EDF-S 28.1, EDF-F 12.1 deg2, Table 1) are observed to single-visit Wide Survey depth in Q1. The final deep-field depth is about 2 mag deeper (about 40, 45 and 52 visits in DR3). The depths in its Table 2 and Fig. 8 are for the external ground bands at 10 sigma and say nothing about VIS.
- I did not find the pass count that defines the depth, and I did not read the Euclid survey paper (Mellier et al. 2024).

What this changes for me: in Q1 the deep fields are not deeper than the Wide Survey in VIS, so a Q1 deep-field scan gains area and not depth. A real gain in depth needs DR1 deep-mode data or the HST and JWST COSMOS imaging.

## Round 35 (2026-12-18): close pairs, ring analogues, deblending completeness

Seven new papers, all read as abstracts only; no paper gives MER deblending completeness against separation, so my own injection test is still needed. See LITERATURE_ROUND_35.md.

## Round 36 (2026-12-18): double-ring lifetime and dual-AGN fractions

Seven new dual-AGN papers, all read as abstracts only; the sweep for ring and head-on papers found nothing new, and no paper constrains the 45 Myr assumption. See LITERATURE_ROUND_36.md.

## Round 37 (2026-12-19): close-pair completeness in deep imaging, ring rates at z around 1

Eight papers re-read at abstract level (one new id, arXiv:1705.06766, snippet only); none gives completeness versus separation at 0.3 to 2 arcsec, and the only ring rate at z up to 1 is still Lavery+ 2004 (m of about 5 or more). See LITERATURE_ROUND_37.md.

## Round 38 (2026-12-19): ring-phase lifetime in collision simulations, Euclid, JWST and ML ring catalogues

Nine papers read at abstract-page level; two are new ids (arXiv:2103.09873, ring fragmentation; arXiv:astro-ph/9806008, plumes in head-on collisions). Simulations give a visible ring of about 100 to 200 Myr and dissolution about 200 Myr after impact, but no core separation against time; no catalogue gives a ring density per deg2. Nothing changes the 45 Myr age or the limit. See LITERATURE_ROUND_38.md.

## Round 39 (2026-12-19): radio and X-ray properties of colliding pairs and rings, 2026 Infinity follow-up

Eight papers read at abstract-page level plus two extras; five new ids in the list (arXiv:2401.17277, arXiv:1209.5393, arXiv:2301.06186, arXiv:1407.7369, arXiv:astro-ph/0309253) and two new extras (arXiv:2309.03252, arXiv:2601.14913). None gives a radio or X-ray detection rate for rings or pairs at z 0.5 to 1.5; they give only merger excesses of about 2 among AGN. eRASS1 sees only L_X above about 3.5e44 erg/s, so the fraction there is near zero; EMU and LoTSS would flag an Infinity twin as one blended source. No 2026 Infinity follow-up found (UNVERIFIED). Nothing changes the 45 Myr age or the limit. See LITERATURE_ROUND_39.md.

## Round 40 (2026-12-19): upper limits with an uncertain completeness

Eight papers read at abstract-page level plus one extra, all new ids (arXiv:hep-ex/0202013, arXiv:physics/0302057, arXiv:physics/0403059, arXiv:physics/0511055, arXiv:2404.17180, arXiv:1007.1727, arXiv:2110.13117, arXiv:2203.07642; extra arXiv:1611.06050). Cousins-Highland style averaging over a prior on the completeness is the standard fix; profile likelihood does not suit n = 0. My arithmetic for zero events and a flat completeness prior on 0.3 to 0.8: 0.051 to 0.055 per deg2 at 120 deg2 (fixed values 0.083, 0.050, 0.031), so the quoted 0.05 holds and the worst case is 0.083. No astronomy paper found that marginalises over the efficiency in a zero-event limit (UNVERIFIED for Euclid lens searches). See LITERATURE_ROUND_40.md.

## Round 41 (2026-12-19): Euclid machine-learning searches for rare morphologies and the inspection load

Eight papers read at abstract-page level plus one extra; one new id (arXiv:2604.06648), seven already in LITERATURE.md (arXiv:2508.19494, arXiv:2511.02988, arXiv:2503.15317, arXiv:2503.15310, arXiv:2512.05899, arXiv:2611.15883, arXiv:2503.15312; extra arXiv:2609.36096). Closest to my case: the dual-AGN CNN and the secondary-nuclei search; no published pair or ring false-positive rate. Lens searches give the workload: about 7.5 to 7.9 A/B per deg2 (my division), a first-look load of 12 to 64 objects per deg2, a sim-to-sky purity drop to 24% at 50% completeness. Planning range 1,400 to 7,700 objects over 120 deg2, to be measured by injection with real impostors. The limit 3 / (A x C) is unchanged. See LITERATURE_ROUND_41.md.

## Round 42 (2026-12-19): merger rate and merger fraction of massive galaxies at z 0.9 to 1.4

Eight papers read at abstract-page level; four new ids (arXiv:1109.3693, arXiv:2106.04266, arXiv:1610.01156, arXiv:2504.06613), four already in LITERATURE.md (arXiv:1712.06611, arXiv:1903.12188, arXiv:1705.07986, arXiv:1502.01339); four more seen only in snippets and UNVERIFIED (arXiv:2606.31140, arXiv:2105.01675, arXiv:2309.13228, arXiv:2612.03013). Major-merger rate per massive galaxy about 0.05 to 0.1 per Gyr near z = 1, density 1e-5 to 1e-4 per Mpc3 per Gyr, timescale uncertainty a factor of 2 to 3, morphological fractions higher than pair fractions. No published share of near head-on collisions. The conversion (0.05 per deg2, 1.0e-8 per Mpc3, 2.3e-7 per Mpc3 per Gyr) rechecked by hand and unchanged. My arithmetic for 120 deg2: about 0.01 to 1 detectable systems, so a null result is expected. See LITERATURE_ROUND_42.md.

## Round 43 (2026-12-19): direct-collapse and off-nuclear black hole formation in ring collisions

Eight papers at abstract-page level plus one extra (arXiv:2506.15619, arXiv:0912.4262, arXiv:1411.5683, arXiv:2304.02066, arXiv:1206.5813, arXiv:1806.02746, arXiv:1007.3271, arXiv:2506.15618 via snippet only; extra arXiv:astro-ph/0309253); six new ids (arXiv:0912.4262, arXiv:1411.5683, arXiv:2304.02066, arXiv:1007.3271, plus off-topic arXiv:2606.10000 and arXiv:2611.26885). Merger-driven direct-collapse theory is nuclear and at z of 8 to 10; no simulation of ring-collision seeds and no independent critique of the Infinity claim found (UNVERIFIED as a gap in the literature); ring X-ray sources are 1e39 to 1e41 erg/s ULXs, unreachable at z of 1. No change to the target or the limit; optional ranking feature: a compact midpoint source between two ringed nuclei. Three further ids seen in snippets only, UNVERIFIED (arXiv:astro-ph/0407446, arXiv:1202.5380, arXiv:1401.5803). Details in docs/LITERATURE_ROUND_43.md.

## Round 44 (2026-12-19): JWST and HST dual AGN and double nuclei at z of 1 to 2, and VIS resolvability at 2 to 10 kpc

Eight entries at abstract-page level (arXiv:2405.14980 also mostly full text; arXiv:2512.16844, arXiv:2510.09059, arXiv:2208.04970, arXiv:2310.03067, arXiv:2412.14246, arXiv:2611.16825, and the two MER papers arXiv:2503.15305 and arXiv:2611.17832); three new ids opened (arXiv:2510.09059, arXiv:2208.04970, arXiv:2412.14246); four more new ids from snippets only, UNVERIFIED (arXiv:2503.15323, arXiv:2308.00851, arXiv:2308.01230, arXiv:0906.3517). COSMOS-Web finds a flat separation distribution from 2 to 15 kpc and no pairs below about 2 kpc (1 arcsec is 8.0 to 8.6 kpc at z of 1 to 2, so 2 to 10 kpc is 0.23 to 1.2 arcsec). My arithmetic: with a flat shape and a MER floor of 0.3, 0.5 or 0.8 arcsec, VIS keeps about 94%, 73% or 41% of 2 to 10 kpc pairs (UNVERIFIED, both inputs assumed). No JADES, CEERS or PRIMER pair fraction and no Euclid versus JWST pair-count comparison found. Completeness bracket 0.3 to 0.8 unchanged; for a 1.2 arcsec Infinity-like pair separation is not the limiting term. Details in docs/LITERATURE_ROUND_44.md.

## Round 45 (2026-12-19): reproducibility and public-release practice for a null-result survey paper

Eight entries at abstract or journal-page level, no full texts; new ids opened: arXiv:2611.15886, arXiv:2603.28580, arXiv:2610.42009, arXiv:2502.08222; already in docs: arXiv:2503.15324, arXiv:2512.05899, arXiv:2611.15883. Euclid DR1 lens search reports completeness 0.73 (+0.08, -0.15) for grade A and 0.34 for grade A+B, and Q1 shows simulation-trained recovery of 92% falling to 50% completeness at 24% purity on real data. A 2026 TESS paper shows AUC falling from 0.97 to 0.50 when negatives are real false positives. No 2026 false-positive reporting guideline found (UNVERIFIED, may be a search gap); no Euclid empty-list null-result paper found. RNAAS names null results explicitly (1,500 words or fewer, not peer reviewed); OJAp and MNRAS show no null-result rule I could read; MNRAS Letters is now an article type within MNRAS. Short write-up checklist at the end. Details in docs/LITERATURE_ROUND_45.md.

## Round 46 (2026-12-19): tile overlaps, duplicate sources and flat-sky separations in catalogue-based pair counts

Eight entries at page-summary or snippet level, no full texts; new: 2MASS duplicate-handling page (opened), arXiv:1311.1227 and arXiv:1705.05434 (abstracts opened, no duplicate content), arXiv:1101.1084 and arXiv:2311.12369 (snippets only); already in docs: arXiv:2503.15305, arXiv:2611.17832, arXiv:2503.15335. MER processes extended tiles with a 2 arcmin overlap but delivers core areas only, so duplicates should be rare (about 1e-5 per the DR1 release note, already in docs); no statement found that OBJECT_ID is unique across tiles and no per-source edge flag (UNVERIFIED either way). The 918 repeat rows in the pilot (6929 against 6011) are probably from my own overlapping scans and not from MER, to be checked. Flat-sky error with cos(dec) is under 1e-4 arcsec at 1.2 arcsec up to dec 89 (my arithmetic); the real risk is a missing cos(dec). Dedup (0.2 arcsec midpoint, same separation and fluxes) and 57 pairs per deg2 unchanged. Details in docs/LITERATURE_ROUND_46.md.

## Round 47 (2026-12-19): truth sets for close-pair recovery, COSMOS2025 access, Gaia DR3 pair completeness, injection-recovery in DES, HSC, KiDS and LSST

Eight entries at abstract, HTML-summary or snippet level, no full texts; new ids opened: arXiv:2012.06242, arXiv:2208.04979, arXiv:2504.06415, arXiv:2206.11909; already in docs: arXiv:2506.03243, arXiv:2609.16982, arXiv:1705.01599, arXiv:2012.12825, arXiv:2010.15142, arXiv:2504.06613. Gaia EDR3 completeness falls fast below about 1.5 arcsec and especially below 0.7 arcsec, only a few pairs resolved at 0.18 to 0.4 arcsec, and 40 to 74% of pairs under 0.5 arcsec are two-parameter solutions; Shen and others (ApJ 943, 38) give pair completeness against separation, magnitude and contrast as a FITS table (not opened; my arithmetic from Jiang and others gives about 42% at 0.6 arcsec and about 70% at 0.8 arcsec, averaged). COSMOS2025 (0.54 deg2, about 780k galaxies) is downloadable at cosmos2025.iap.fr with no licence or registration stated (UNVERIFIED). No KiDS or LSST pair injection and no HSC or DES recovery fraction at 0.3 to 1 arcsec found. Completeness bracket 0.3 to 0.8 unchanged; Gaia plan: weight the 1.0 to 2.0 arcsec bins and treat 0.5 to 1.0 as an upper bound.

Round 48 (2026-12-19): Euclid Wide Survey area, depth and schedule per release, and follow-up coverage (DESI, NISP spectra, JWST/HST, eROSITA DR1, EMU, LoTSS, VLASS). Eight entries at abstract, summariser or snippet level, no full texts; new ids: arXiv:2611.17960 (opened), arXiv:2208.10503, arXiv:2607.06891 (snippets only); already in docs: arXiv:2611.17040, arXiv:2611.16510, arXiv:2108.01201, arXiv:2511.22732, arXiv:2401.17274, arXiv:2402.08452. DR1 Wide Survey about 2,100 deg2 (2,099.3 valid and complete: 560.7 north, 1,538.6 south; about 1,900 validated; 302.3 deg2 excluded for missing ground data), nominal end 31 December 2029, ESA DR2 March 2029 and DR3 October 2031 (tentative, UNVERIFIED), design VIS depth 26.2 at 5 sigma, DESI overlap forecast 9,015 deg2 over the full footprint. No DR1 overlap numbers found for DESI, eROSITA, EMU, LoTSS, VLASS or JWST/HST. A = 120 deg2 unchanged; the overlap fractions have to be computed by footprint intersection.

Round 49 (2026-12-19): source-extraction and deblending codes as a second check of MER close-pair completeness (SE++, ProFound, scarlet and scarlet2, ML deblenders, Tractor). Eight entries at abstract, README or snippet level, no full texts, nothing installed; new ids: arXiv:2611.21896, arXiv:2409.15427, arXiv:1905.01324 (opened), arXiv:1802.10157, arXiv:1802.00937, arXiv:1410.7397, arXiv:2005.12039, arXiv:2408.15236, arXiv:2009.07586 (snippets only); already in docs: arXiv:2212.02428, arXiv:2209.12906, arXiv:2610.10986. No published recovery against separation at 1 to 3 VIS pixels found for any of them; a snippet of arXiv:2611.21896 says a local-maximum pair search loses pairs under about 0.75 arcsec (UNVERIFIED, Appendix E not reached). Licences: SE++ LGPL-3.0, scarlet2 MIT, ProFound LGPL-3+, Tractor GPLv2. Cheapest laptop trial scarlet2 (pip after jax), dearest Tractor (astrometry.net build). SE++ block in DECISIONS_NEEDED.md unchanged (stand-in for MER detection, not its ASTErIsM deblender); a scarlet2 or two-PSF fit would add a physical-limit check, not a MER check. Minimal test: real source-free VIS cutout, PSF, GalSim pairs at 0.1 to 1.2 arcsec, recovered fraction in two, one, zero detections.

Round 50 (2026-12-19): Euclid VIS image properties for close-pair injection tests (PSF FWHM, undersampling, colour, stability, pixel scale, resampling and noise). Seven entries; PDFs read as text for Q1 VIS (arXiv:2503.15303), summariser or snippet level for the rest; nothing run. New ids: arXiv:2411.02487 (abstract opened), arXiv:2405.13491, arXiv:2502.15581, arXiv:2405.00669 (snippets only); already in docs: arXiv:2611.15890, arXiv:2503.15303, arXiv:2503.15305. Numbers: pixel scale 0.100 arcsec (1.5% variation across the field); single-frame FWHM 0.158 arcsec for the Q1 PSF model (0.157 to 0.164 by quadrant, stable April to September 2024) and 0.140 median FWHM_IMAGE in DR1; MER mosaic median FWHM 0.203 arcsec after bilinear resampling (30 to 35% broadening of the input PSF); red stars 3.3% broader than blue. The PSF is undersampled and has more extended light than a Gaussian of equal FWHM. My injection setup stands: Gaussian 0.19 arcsec with GalSim pixel convolution is about 0.20 arcsec effective and matches the mosaic; colour and field variation (about 3 to 4%) are far below the 0.1 arcsec separation grid; 0.15 arcsec match radius kept as the strict case. Suggested cheap check: a Moffat-wing PSF variant. No published noise correlation length for VIS mosaics found (bilinear resampling makes neighbouring pixels correlated, so use real source-free cutouts for noise).

Round 51 (2026-12-19): look-alikes for a close-pair-plus-ring search in Euclid (lens doubles and Einstein rings, lensed quasars, polar rings, bar and resonance rings, tidal tails, clump chains). Eight entries; PDFs read as text in the relevant passages for arXiv:2503.15324 and arXiv:2512.05899, abstract pages for most others, snippets for arXiv:2408.06217 and arXiv:2502.09802. New ids: arXiv:2206.07714, arXiv:2505.05890 (abstracts opened), arXiv:2408.06217 (snippet), plus arXiv:1704.01585, arXiv:2609.24891, arXiv:1605.04309, arXiv:2503.15327 (seen). Numbers: Q1 has 497 A/B lenses in 63 deg2 (about 7.9 per deg2, my division), found among 1,086,556 sources with I_E <= 22.5 (about 17,000 to 20,000 per deg2); base rate 0.79 lenses per thousand random sources; ML lens networks flag about 1,000 objects per deg2 and reach 24% purity at 50% completeness on real Q1 data; volunteers' A+B reach 41% purity at 79% completeness; ring galaxies, mergers, faint spiral arms and tidal tails are the named false positives; Gaia lensed-quasar follow-up finds 11 projected and 36 physical or unclassified pairs next to 103 lenses; the dual-AGN CNN puts contamination below 20% under 0.5 arcsec. No published Euclid density for ring, polar-ring or clump-chain look-alikes or for lensed quasars. My impostor guess of 0.1 to 1 lens-type object per deg2 is UNVERIFIED. Vetting gains three checks (single red lens galaxy versus rings on each nucleus, Gaia and colour check for compact pairs, DESI redshift where available); match radius and 3 / (A x C) unchanged.

Round 52 (2026-12-19): head-on share f of major mergers from simulated merger-orbit distributions. Eight entries plus four side notes, all at abstract-page level (Wetzel's PDF also read as text for the pericentre lines), one snippet (arXiv:2501.14031). New ids: arXiv:1001.4792, arXiv:1409.1179, arXiv:astro-ph/0309611, arXiv:astro-ph/0407428, arXiv:2402.17889, arXiv:2105.09722, arXiv:2511.17060, arXiv:1502.07747, arXiv:2605.12599; already in docs: arXiv:1807.08251, arXiv:1111.0028. Numbers: halo-infall pericentre median 0.21 Rvir (Wetzel), nearly half of major-merger encounters parabolic and median pericentre above 0.5 Rvir (Khochfar and Burkert, early version caveat), TNG pairs: about 90% of pairs under 25 kpc had a pericentre within 1 Gyr, 85% merge within 1 Gyr. No paper gives a head-on share or rings per merger. My arithmetic: b below 0.2 disc radii is 2 to 5% of orbits; with both spin axes within 30 to 45 degrees of the orbit and a gas-rich pair factor of 0.3, twin-ring f is 1e-4 to 1e-3 (single ring 8e-4 to 1.8e-3). Does not change f; the guess stands, UNVERIFIED as a measured number.

## Round 53 (2026-12-19): release templates and Euclid/IRSA data-use terms for a small null-result project

Eight entries plus two side notes, all at page or abstract level, no full texts; Zenodo statements are from third-party snippets (help.zenodo.org gave 404). New ids opened: arXiv:2610.00528, arXiv:2406.04405, arXiv:2111.12574, arXiv:1609.00037; snippet only: arXiv:2611.17519, arXiv:2611.15891, arXiv:1905.05116; already in docs: arXiv:2611.15890, arXiv:2611.16510, arXiv:2503.15302. ESA DR1 credits page: CC BY-NC 3.0 IGO, credit line "ESA Euclid/Euclid Consortium/NASA/DR1-2026", sentence "This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026," plus DOI 10.57780/esa-d079c51, logo for websites, DR1 papers to be cited, nothing on derived products. DR1 papers cite a second DOI (10.57780/esa-ab289b7, snippet, UNVERIFIED) and the DR1 date is given as 21 Oct 2026, 12 Nov 2026 (Foundation) and 16 Jun 2027 (full) in different places. IRSA Q1: shorter sentence plus one 10.26131/IRSA DOI per product (28 listed). AAS policy: Zenodo version DOI plus paper citation, recommended not mandatory. No astronomy source on conda lock or containers found. Checklist additions for WRITEUP_OUTLINE section 9 at the end of the file. Details in docs/LITERATURE_ROUND_53.md.

## Round 54 (2026-12-19): close-pair completeness and false pairs in published pair and merger counts at 0.2-1 arcsec

Five papers read as text (arXiv PDF converted locally), the rest abstract or snippet. No published pair or merger count reports pair recovery at 0.2 to 1 arcsec; pair-fraction papers cut at 5 kpc (Duncan 2019, Mantha 2018, 5 kpc as about 4 times the resolution) or 20 kpc (Duan 2024, NIRCam 0.031 arcsec pixels called insufficient below that) and handle chance pairs with randomised positions: 17% of companions in one CANDELS bin (Mantha, arXiv:1712.06611), 29% in EGS (Duncan, arXiv:1903.12188), about half in COSMOS (Man 2012, arXiv:1109.2895, NEW). Completeness is single-source injection in Duncan 2019 (3000 mocks at a time, 75 repeats, about 70,000 recovered per field, zero-injection check against the official catalogue) and a magnitude and mass model in Duan 2024 (arXiv:2407.09472; less than 5% visual rejection). The one separation-dependent treatment is GAMA (arXiv:1408.1476): area weight for the 3 arcsec deblending window, and mock weights W = FP/PP of 0.961, 0.891 and 0.646. Euclid Q1 XVII (arXiv:2503.15317) counts no pairs; it quotes precision 0.80 and recall 0.68 for mergers and corrects by Monte Carlo and 1/recall weights. Unopened: arXiv:1902.07225 (snippet), COSMOS-Web dual AGN visual deblending checks (arXiv:2405.14980, snippet), a DEVILS 2 arcsec deblending claim (arXiv:2504.06613, not confirmed). Conclusion: measure pair recovery by injection myself and report recovery and false-pair fraction together; no published number to compare. Details in docs/LITERATURE_ROUND_54.md.

## Round 55 (2026-12-19): VIS PSF FWHM and Cartwheel X-ray luminosity check

Ten entries, page or abstract level; arXiv:2405.13492, 2503.15302, 2503.15303, 2503.15305 only partly read, arXiv:astro-ph/0309253, astro-ph/0407446 and arXiv:1806.02746 abstracts opened; arXiv:0905.1230 and arXiv:2405.13500 snippet only, UNVERIFIED. The 0.14 arcsec "DR1 single-exposure" PSF label in INJECTION_PLAN.md (lines 21, 59) and scripts/inject_galsim.py (lines 9, 41, 252) has no source; the Q1 VIS paper gives 0.16 arcsec (arXiv:2503.15303 abstract), the VIS instrument abstract 0.18 arcsec resolution without calling it a FWHM, and no DR1 paper was found or opened. Mosaic: about 0.19 from an ERO snippet, 0.21 to 0.22 if the unconfirmed 30 to 35 percent figure in the MER Table 2 is right. Cartwheel: brightest source about 1e41 erg/s (Gao 2003, Wolter and Trinchieri 2004), so "1e39 to 1e40" in XRAY_RADIO.md line 120 and LITERATURE.md line 1010 should read "up to 1e41"; conclusion unchanged. Suggested wording in docs/LITERATURE_ROUND_55.md.

## Round 56 (2026-12-19): the effective sky area of Euclid Q1 and DR1, and how Euclid papers compute area

Seven entries, HTML level, no PDF read in full. Opened: arXiv:2503.15302 (Table 1 split 22.9, 28.1, 12.1 = 63.1 deg2; MER tiles 32 x 32 arcmin with 2 arcmin overlap; HEALPix Nside 16384 footprint and coverage masks), arXiv:2503.15323 (Sect. 4.3.1, Table 5: area after masking in all four bands 11.85, 19.76, 26.16 = 57.77 deg2). Snippet only: arXiv:2503.15305 tile and core details, arXiv:2503.15335 tile counts (351, 344, 203), arXiv:2511.02989. Not opened: Appendix A of arXiv:2503.15302, Q1 explanatory supplement mask chapters. Finding: 26.1 is a geometric circle union and 15 is a judged-pair-weighted area that depends on my cuts; papers fix a masked footprint first and put selection into completeness.

## Round 57 (2026-12-19): follow-ups to the Infinity galaxy and the Cosmic Owl, new collision candidates, ring counts and rates

Six entries, all at page or abstract level, no full texts. Nothing new on a second figure-eight system, a Euclid or JWST collisional-ring count per deg2, or a rate or upper limit. Opened: arXiv:2508.19421 (dissent on collisional-ring theory for LEDA 1313424), arXiv:2601.02506 (head-on collision simulations, no rings), arXiv:2606.27057 (head-on simulation of Arp 143, already in rounds 35 and 36), Zenodo 22284666 (JHMW catalogue, 1,735 ring objects, 698 collisional candidates, no data source stated, no arXiv id). Listing only, UNVERIFIED: arXiv:2601.16439, arXiv:2507.10439.

## Round 58 (2026-12-19): X-ray and radio detection rates for z 0.8-1.5 mergers and close pairs

Nine entries, abstract pages only, no full texts. New ids opened: arXiv:1109.1292, arXiv:1109.2588, arXiv:2305.05692, arXiv:1703.09719, arXiv:1705.07090, arXiv:2011.08201, arXiv:2411.08104, arXiv:2002.00959; already in docs: arXiv:1406.2327, arXiv:2309.03252, arXiv:2511.02970, arXiv:2401.17277. No paper gives a fraction of z 0.8-1.5 pairs with L(2-10 keV) >= 1e43; only enhancement factors against controls (about 2 in zCOSMOS and COSMOS late mergers, about 1 in CANDELS z about 2 and at cosmic noon, obscured AGN 2.1 +/- 0.6 below 25 kpc). VLA-COSMOS 3 GHz rms 2.3 microJy (5 sigma about 12 microJy); LoTSS Deep DR1 rms 20/22/32 microJy at 150 MHz, which is about 6e23 W/Hz at z 1.14 by my arithmetic. Ellison 2019, Gao 2020 not found at source (UNVERIFIED).

## Round 59 (2026-12-19): published Euclid VIS number counts against my source density of 1.0e4 per deg2 above 3 uJy

Six entries, one read in the relevant passage (arXiv:2503.15303), three abstract-level, two unread (arXiv:2405.13491, arXiv:2503.15305 PDF; arXiv:2502.09802 undecodable). arXiv:2503.15303 states that the cumulative galaxy counts at I_E = 24.5 are around 30 per arcmin2 (1.08e5 per deg2) in the Q1 deep-field stacks, with a 10 sigma stack depth of I_E = 25.6 and mask area not corrected. 3 uJy is I_E = 22.70, not 24.5 (0.575 uJy). Scaling 1.08e5 to 22.7 with an assumed cumulative slope of 0.25 to 0.40 gives 2.1e4 to 3.8e4 per deg2 (2.75e4 at 0.33, from an HST slope, snippet only); 1.0e4 needs a slope of 0.57. So 2.75e4 is closer on this check, as my scaling not as a published count. Random pairs at 0.3 to 2 arcsec (area 9.48e-7 deg2, Poisson): mu = 0.0095 and 0.026, unique pairs 47 and 358 per deg2, with the 0.56 flux-ratio factor 27 and 201; 57 found is 2.1 times above or 3.5 times below. Snippet-only ids: arXiv:2503.15309, arXiv:2503.15312, arXiv:2503.22497, arXiv:2503.15335, arXiv:2611.05484. Details in docs/LITERATURE_ROUND_59.md.

## Round 60 (2026-12-19): clustering excess over random at 0.3 to 2 arcsec, and how others subtract chance pairs

Eight entries, all at abstract or snippet level, no full text read. New ids opened at the abstract: arXiv:astro-ph/0504535 (quasar excess about 10 below 40 kpc/h, about 30 near 10 kpc/h), arXiv:2507.02515 (excess below 20 kpc in COSMOS LBG w(theta)), arXiv:0705.2266 (pair fraction 5 to 20 kpc, statistical chance correction), arXiv:1409.1142, arXiv:0910.2704; already in docs: arXiv:0704.2545 (w(1 arcmin) = 0.014 at I_AB about 24), arXiv:astro-ph/0512166. Landy and Szalay 1993 (ApJ 412, 64) from a summary only, no arXiv id. No published w(theta) at 0.3 to 2 arcsec for I_E about 22.7 found. My power-law extrapolation of the COSMOS anchor gives mean w 0.33 (slope 0.8), 0.73 (1.0), 1.7 (1.2) over the annulus; I plan for 1 + w of 1.2 to 2, so 56 to 94 expected unique pairs at n = 1e4 against 57 found, and 430 to 720 at n = 2.75e4. Chance-pair methods: random catalogue with Landy-Szalay, shuffled positions, background annulus, redshift-weighted pairs. Test: measure n and w(theta) in my own tiles, fit 3 to 30 arcsec, extrapolate, compare per bin. Details in docs/LITERATURE_ROUND_60.md.

## Round 61 (2026-12-19): venues, arXiv endorsement and Euclid data-use approval for a small single-author null-result paper

Seven entries opened, four pages unopened (A&A twice 403, OJAp unresolved or 403, Euclid publication policy 404). RNAAS (journals.aas.org/research-notes/ and the preparation guidelines): not peer reviewed, 1,500 words including the 150-word abstract, references and captions, one figure or one table, first person singular for single authors, no author charge, null results in scope, accepted Notes typically online within 72 hours, large tables to Zenodo, new submissions paused until January. MNRAS: Letters 5 pages, "clearly novel and significant" required, null results not mentioned, Letter APC 1,122 pounds waived for submissions in 2027, Paper APC 2,356 pounds, arXiv preprints allowed. arXiv endorsement: needed for the first submission, per category, institutional email helps, otherwise a personal endorser; no astro-ph.GA rule on the page. Euclid: no page found that requires Consortium approval from outside users, and none that says it is not required (UNVERIFIED); plan is a written helpdesk question. A&A and OJAp details UNVERIFIED. Details in docs/LITERATURE_ROUND_61.md.

## Round 62 (2026-12-19): artefacts that fake close pairs or figure-eight shapes in Euclid VIS/MER data

Four entries read at passage level from PDF text (arXiv:2503.15303, arXiv:2503.15305, arXiv:2611.17832) or abstract level (arXiv:2405.13492), plus four search-summary items marked UNVERIFIED (arXiv:2612.13845, arXiv:2611.16766, arXiv:2611.16119, arXiv:2610.29682). New numbers: about 1.6% of VIS pixels flagged as cosmic rays in nominal images; VIS dichroic ghosts for stars with I_E below 14, attenuation about 1e-6, offset a few hundred pixels, not subtracted; bright-star masks cover 1 to 5% of a wide tile and up to 10% (EDF-S) or 15% (EDF-N) in the deep fields; MER detection tuned to under 1% false detections on simulations; in one wide tile 18,106 of 114,810 objects (15.8%, my arithmetic) have no deep counterpart within 0.3 arcsec, 54% of them VIS-detected, caused by spikes, deblending differences, diffuse NIR features and unflagged cosmic rays or bad pixels. Not found: any published rate of fake pairs or over-deblended sources at 0.3 to 2 arcsec, any count of split H II regions, any VIS persistence statement I could read.

## Round 63 (2026-12-19): rate per deg2 from the one known figure eight

Four abstract pages opened (arXiv:2506.15618, arXiv:2506.10058, arXiv:2211.07865, arXiv:2503.15302), no full texts. Both named objects are at z = 1.14 (not 0.97) in COSMOS and my earlier notes treat them as one system, so n = 1 in the 0.54 deg2 COSMOS-Web NIRCam area: 1.85 per deg2, Garwood 68 % 0.32 to 6.1, 95 % 0.047 to 10.3; Feldman-Cousins 68 % 0.68 to 5.1. For n = 2 the Garwood 68 % interval of mu is 0.71 to 4.64 and the 95 % interval is 0.24 to 7.22. Euclid Q1 (63.1 deg2) contains neither object. Neither discovery was a search for figure eights; selection bias and cosmic variance are not in the intervals. Gehrels 1986 and Feldman-Cousins 1998 not reopened (numbers are my calculation, FC 95 % unchecked).

## Round 64 (2026-12-20): reproducible visual grading of rare-object candidates

Nine entries, seven read in parts from the PDF (arXiv:2301.03670, arXiv:2503.15324, arXiv:2503.15325, arXiv:1704.01585, arXiv:2110.01905, arXiv:2503.08785, arXiv:2102.08414), others from search summaries (arXiv:2503.08777, arXiv:2110.11972, arXiv:0910.5718, arXiv:2407.21279, arXiv:2403.06437). Result: no kappa reported in any paper I opened; the standard is 6 or more independent graders (Rojas 2023: within 0.1 of the ensemble), mean score with A above 2 and B above 1.5 (Euclid Engine A, 10 experts per image, optimism correction), a hidden labelled test set with purity above 95% and completeness above 70% (Engine B removed 4 of 28 graders), trimmed mean (KiDS) or unanimity for A (SuGOHI, 9 graders). Includes a six-line A/B/C/reject rubric for the 13 pairs with an over-deblending check.

## Round 65 (2026-12-20): MER flux columns, total flux against PSF flux, for the 3 uJy density and pair cuts

Four entries, the two MER papers (arXiv:2503.15305 characters 0 to 200,000; arXiv:2611.17832 partly) and the MER Photometry Cookbook Q1 and DR1 pages, all through the fetch summariser; arXiv:2612.10219 snippet only. flux_detection_total is the Kron total flux on the detection mosaic ("best estimate of the total flux", FLUX_AUTO equivalent, independent of the PSF model per DR1 Sect. 5); flux_vis_psf is a T-PHOT PSF-fitting flux on VIS only, and DR1 Sect. 3.6 reports a -0.13 mag PSF-fitting offset, mostly from a bug found after processing, and advises using the PSF photometry with caution; flux_segmentation is the isophotal flux; flux_vis_sersic is the model total; flux_vis_1fwhm_aper is a fixed aperture. No source says how PSF flux behaves for extended galaxies (my reasoning: it underestimates, so my 1.0e4 is a lower bound) and none gives the number of sources a total-flux cut adds at 3 uJy; the re-query in docs/DECISIONS_NEEDED.md has to measure it. The density and pair cuts should use flux_detection_total, with flux_vis_psf as a comparison.

## Round 66 (2026-12-20): noise and blending bias on the flux ratio of a close pair near the 3 uJy floor

Twelve entries, abstract or snippet level, no full texts. Opened: arXiv:astro-ph/9711154, arXiv:1001.0566, arXiv:1108.2508, arXiv:2502.01721, arXiv:2407.09472 (first 100,000 characters). Snippet only: arXiv:1803.00157, arXiv:1403.5307, arXiv:2011.08829, arXiv:1409.2885, arXiv:2212.02667, arXiv:1711.00423, arXiv:1712.06611 (already in docs). Pair studies mostly cut on stellar-mass ratio and none propagates flux scatter into the ratio cut. Estimate with sigma 0.05 uJy (my assumption): about 1% of true pairs lost at the ratio edge; at 0.3 uJy about 6%; a 5% flux leak between cores moves the effective ratio cut from 3 to about 3.75.

## Round 67 (2026-12-20): anomaly-detection and weird-object searches in Euclid and other deep surveys

Six entries, abstract or HTML level, no PDFs. No search found a figure-eight, double-ring or head-on collision class; HLA AnomalyMatch (arXiv:2505.03508) has 2 collisional rings among 1,338 objects out of 99.6 million cutouts, with a Zenodo table (two DOIs given, UNVERIFIED which). Euclid Q1 DINOv2 plus LOF (arXiv:2609.32753): 1,681 of 365,513 flagged, no validation, cutouts public, anomaly list not stated. New ids: arXiv:2605.03442 (opened), arXiv:2509.22311 (snippet). No public Euclid anomaly list found for cross-matching.

## Round 68 (2026-12-20): public higher-resolution and spectroscopic data to confirm a close figure-eight candidate in Euclid DR1

Thirteen entries at page or abstract level, no full texts, two PDFs unreadable. New ids opened: arXiv:2306.02465, arXiv:2211.05792, arXiv:2503.14745, arXiv:2605.11099, arXiv:2603.04586; snippet only: arXiv:2408.12713, arXiv:2411.06372, arXiv:2602.18761, arXiv:2503.15308. Result: JWST areas COSMOS-Web 0.54, JADES about 0.012 deep, NEXUS about 0.11 wide deg2; DESI overlap known only for EDF-N (12.5 deg2, EDR); no HST or DESI footprint tool found, MAST cone search by astroquery is the practical check.

## Round 69 (2026-12-20): Gaia close-pair completeness and the Shen FCOMP table

Three sources opened (arXiv:2012.06242 and arXiv:2208.04979 as full PDFs with figures, arXiv:1806.10142 abstract only); Torra et al. on crowding, Lindegren et al. and arXiv:2504.06415 not opened (UNVERIFIED). No paper prints a completeness table; numbers read off curves: for similar-brightness pairs at G 17 to 20 about 0.85 to 0.9 at 1.0 arcsec, 0.95 at 1.5 and 1.0 at 2.0; at G 20 to 21 about 0.6, 0.85 and 0.95; about 0.4 to 0.5 at 0.5 arcsec in WDS (Shen quotes 50% at 0.5 and 20% at 0.3 arcsec). Shen et al. (ApJ 943, 38) FCOMP is an electronic FITS table with the article (columns GPRI, DG, DTHETA, FCOMP; 0.2 arcsec and 0.5 mag bins; magnitude difference = secondary minus primary); no CDS, VizieR or Zenodo id found, URL UNVERIFIED. The Ziegler id in my note (1710.xxxx) was wrong, the paper is arXiv:1806.10142 (DR2, about 1 arcsec). Details in docs/LITERATURE_ROUND_69.md.

- docs/LITERATURE_ROUND_70.md: COSMOS2025 as the truth set for MER close-pair completeness; hosted at cosmos2025.iap.fr only (form, no size, no licence); flag_blend and group_id columns; no close-pair fraction published; NIRCam 0.54 deg2 is the upper bound of the Euclid overlap; 5-step plan, nothing run.
- arXiv:2506.03243 (Shuntov 2025, COSMOS2025): 784,016 sources, 0.03 arcsec pixels, SE++ deblending, 27.7% hot-mode, ACS F814W at 27.5 mag; no pair statistics.
- arXiv:2606.14869 (Yang 2026): COSMOS-Web morphology catalogue, 780k galaxies; no deblending statement in the abstract.

## Round 71 (2026-12-20): realism of planted objects in the GalSim injection test

Seven entries, abstract or HTML level, one PDF read as text. New ids opened: arXiv:2006.14314, arXiv:2005.11880, arXiv:astro-ph/0607579; structure numbers added for arXiv:2506.15618 (nuclei n = 1.2, r_e 0.11 and 0.05 arcsec, separation 10 kpc) and arXiv:2506.10058 (ring diameter about 1 arcsec, 8 kpc; separation 1.17 arcsec); already in docs: arXiv:2509.12308, 2603.11575, 2512.14874. Scale: flat LambdaCDM H0 = 70, Omega_m = 0.3, 8.01 kpc per arcsec at z = 1.0 and 8.23 at z = 1.14. Outside the observed range: n = 4, half-light radius above about 0.15 arcsec, flux ratio above about 1.5 (one measured pair, 1.2), ring radius tied to core size, ring width 1 px; inside: ring radius 0.3 to 3 arcsec, separation 0.3 to 2 arcsec. No measured ring-to-core flux ratio or bridge brightness found. Snippet only: arXiv:0902.4629; Lavery 2004 not found. UNVERIFIED: Cartwheel ring 23 kpc, last 46,000 characters of the Owl HTML.

## Round 72 (2026-12-20): overlap and scooping risk, Euclid ring, figure-eight and close-pair searches

Ten entries at page or API level, no full texts. No new competing arXiv paper found; new ids seen and not read: arXiv:2611.16109 (title only), arXiv:2210.00498 and arXiv:2202.12776 (irrelevant keyword hits). Working group pages (euclid-ec.org certificate error) and the Euclid Q1 scope memo (binary PDF) UNVERIFIED; the "For submission" list on pubs.euclid-ec.org not scanned. Publication policy at page level: internal to the Consortium, silent on outside users; ESA credits pages require only licence, credit line, DOI and citations.

- LITERATURE_ROUND_73: delete-one jackknife over tiles is the usual error for pair statistics; Norberg and others 2009 (arXiv:0810.1885) find internal estimators off by tens of percent (bootstrap about 40% high, jackknife high at small scales), Friedrich and others 2016 (arXiv:1508.00895) find jackknife by deleting sub-volumes best, at least 85% of true parameter volume; Mohammad and Percival (arXiv:2109.07071) give the n/(n-1) correction idea; Hartlap and others (arXiv:astro-ph/0608064) matter only for multi-bin fits. Practice runs from 20 to 200 regions (snippets). Toy with 430 Poisson tiles: Poisson 0.74, jackknife 0.71, bootstrap 0.71 per deg2; one 1000 per deg2 tile raises the jackknife error to 2.30. No source on outlier tiles, so I state my own masking rule in advance and quote results with and without that tile.

## Round 74 (2026-12-20): MER deblending on very close pairs, and published completeness and purity for Euclid and COSMOS-Web close-pair or merger catalogues

Seven entries. Q1 MER paper read as HTML text (Sect. 2 and 4.3; the last 7,000 characters not read); DR1 COSMOS photometry paper read in part (Sect. 5.3 and 6.4, through a summarising reader, so wording is second hand); La Marca merger paper read in part (Table 2 and Sect. 5.3). No new id beyond those below. Outcome: I found no published separation limit or close-pair completeness for MER. Everything below is either indirect or a negative result.

- arXiv:2503.15305 (Euclid Q1, MER paper). Deblending (Sect. 4.3) is a modified ASTErIsM, which uses DBSCAN to find sources and a DENCLUE variant (kernel density replaced by an image convolution) to split overlapping ones. It runs on a downsampled segmentation cluster, separately on the VIS mosaic and the NIR stack, and the two lists are merged afterwards (Sect. 4.4). Two parameters (a blend scale and a convergence criterion for the centres) were tuned on the True Universe simulation to minimise over- plus under-deblended sources against a truth segmentation map. The text gives no separation limit in arcsec, no close-pair completeness and no blend rates. Failure examples (Fig. 5): a diffraction spike distorting a segment and swallowing a neighbour, and a spiral over-split. The last 7,000 characters of the page were not read (UNVERIFIED that nothing quantitative sits there). For us: no document supports a "pairs down to X arcsec are split" claim, so I will measure the split rate from injected pairs myself.

- arXiv:2611.16825 (Euclid DR1, multi-band photometry validation on COSMOS). Sect. 5.3 says the DR1 deep fields used a "suboptimal deblending configuration". Cross-matched spec-z counts are 9,081 (wide) against 8,631 (deep), fewer in the deeper catalogue than expected. DEBLENDED_FLAG=1 is about 40% of the spec-z matches in the deep catalogue and about 20% of the photo-z matches; the deblended fraction is higher at the bright end. Sect. 6.4: aperture photometry (APHOT) offsets are larger for deblended sources, SERSIC and TPHOT differences are very small. A reprocessing of COSMOS deep tiles with another configuration deblends the Fig. 9 example, and the detailed analysis is described as ongoing. Reading: in DR1 deep fields some real neighbours stay merged into one entry; whether this affects the wide-field tiles I use is not stated. Separation scales are not given.

- arXiv:2611.17832 (Euclid DR1, MERge processing). Seen only as a search snippet: it lists better object deblending as a DR2 target. UNVERIFIED, paper not opened.

- arXiv:2503.15317 (La Marca and others, Euclid Q1 CNN mergers and AGN). Table 2, TNG test set, balanced classes: merger precision 0.80, recall 0.68; non-merger precision 0.72, recall 0.83 (the page's own table values). Thresholds: merger score at least 0.59, non-merger below 0.35, the rest unclassified (36.2% of 563,683 sources, counts as printed: 105,037 mergers, 254,564 non-mergers, 204,082 unclassified). Stamps are 8 x 8 arcsec at 0.1 arcsec per pixel; major merger means mass ratio at most 4, window 800 Myr before to 300 Myr after coalescence. No metrics by redshift or mass, no minimum separation stated. This is a morphology classifier on stamps, not a close-pair finder, so these numbers do not transfer to a pair cut at 1 to 1.5 arcsec. Only a Zenodo description and search snippet say completeness and purity vary with redshift, mass and threshold.

- arXiv:2604.13170 (Euclid Q1 dual AGN in low-mass galaxies; snippet only). Pairs built from Euclid sources with DESI redshifts, dz below 0.005, projected separation up to 50 kpc; 619 pairs in EDF-N; DESI fibre collisions make it miss about 9 to 14% of close pairs (the paper's own estimate per the snippet). This is a spectroscopic incompleteness, not a MER one. UNVERIFIED beyond the snippet.

- arXiv:2511.02988 (Euclid Q1 secondary nuclei in early-type galaxies; snippet only). Selection completeness close to or above 60% for the highest stellar-mass bins up to z = 0.4. That describes its own selection of secondary nuclei. UNVERIFIED beyond the snippet.

- COSMOS-Web for comparison. COSMOS2025 (Shuntov and others; I recall arXiv:2506.03243, UNVERIFIED id) detects on the four NIRCam bands with a hot and cold dual extraction and calls completeness and purity high, without numbers in what I saw. The group catalogue of Toni and others 2025 (A&A, DOI 10.1051/0004-6361/202555799, from the search list, not opened) reports purity about 77% for 1,678 groups; that is groups, not pairs. I found no COSMOS-Web close-pair or merger catalogue with completeness or purity. The only older number is a statement that photo-z COSMOS pair samples are incomplete below about 2 arcsec (arXiv:1109.3693, snippet; author and wording UNVERIFIED).

Summary for the repo: no source gives a MER resolution limit or close-pair completeness for pairs under 1.5 arcsec. The two relevant facts are that deblending was tuned on simulation only, and that DR1 deep fields are known to leave neighbours merged. The Infinity template separation (1.2 arcsec) therefore needs my own injection test of the MER split rate, and I should say so in the paper.

- LITERATURE_ROUND_74: no source gives a MER separation limit or close-pair completeness below 1.5 arcsec; MER deblending was tuned on simulation only (arXiv:2503.15305) and DR1 deep fields leave some neighbours merged (arXiv:2611.16825); the split rate of the 1.2 arcsec template needs my own injection test.

## Round 75 (2026-12-20): how published injection-recovery tests set the injected population and report recovery

Six entries, abstract or HTML level, read through a summarising reader, so wording is second hand. Outcome: the Euclid Q1 lens papers do inject, but I could not read the injected parameter ranges or a recovery-versus-separation curve. HST and JWST searches give me almost nothing quantitative.

- arXiv:2512.05899 (Lines and others, Euclid Q1, simulations to sky). Simulated lenses are painted onto real Euclid images of galaxies, so the noise, PSF and neighbours are real. Set S1: 11,057 lenses (Rojas and others 2025), arcs painted onto high-velocity-dispersion LRGs, SIE lens, Einstein radius computed from the lens velocity dispersion and the two redshifts, sources drawn from an HST ACS F814W catalogue. Set S2: 37 lenses, lens galaxies matched to Flagship objects, source built from one to four Sersic profiles. A random 20% of the simulations plus non-lenses is held out as a test set (Sect. 3.2). Headline: up to 92% of simulated lenses recovered at 100% purity (Sect. 4.1, Table 2), against 50% completeness and 24% purity on real Q1 (abstract, via a repository record). The authors say simulations should cover a suitable range of Einstein radius and S/N (Sect. 4.4) and expect better recovery at high S/N, with no numbers in what I read. UNVERIFIED: the Einstein radius and magnitude ranges, and the last 11,577 characters.

- arXiv:2503.15324 (Euclid Q1, Strong Lensing Discovery Engine A). Completeness estimated from how volunteers and experts responded to painted lenses (Lines and others). Search snippet only, PDF too large to fetch: bright lenses are recovered down to the smallest simulated Einstein radius, 0.5 arcsec, and response falls sharply below S/N of about 100 (figures 8 and 9 per the snippet; read-off not done). Also a snippet: 21 of 31 strong candidates prioritised, 66%. UNVERIFIED beyond the snippet.

- arXiv:2503.15326 (Lines and others, Q1 Engine C). Abstract only: real-data search, no simulation recovery in the abstract.

- COWLS, JWST COSMOS-Web (arXiv:2503.08785 and 2503.08782, snippets). The completeness argument is a forecast: mock lens catalogue "observed" with the survey's depth and filters, then compared with the number of candidates found (107 inferred). I saw no injection into real NIRCam images.

- HST. arXiv:0806.3693 (Jackson 2008) estimates completeness loss of a rapid visual search as up to a factor of 2 and about 50% recovery for ordinary candidates (snippet, tied to candidate morphology, not to injected objects). arXiv:1206.3412 (HST archive, 49 new candidates): abstract says only "nearly pure but incomplete"; I found no injection test there.

What this gives me for the figure-eight test:
1. Accepted practice is to inject onto real cutouts from the same survey, not onto blank sky. I should do this for MER cutouts (arXiv:2512.05899 as the citation).
2. The injected population is tied to physical inputs (velocity dispersion, redshift, a real source catalogue), and the test set is held out from any tuning. For my template I should fix the grid before looking at results.
3. Reporting is a single fraction plus a trend against S/N and size. The Q1 papers state recovery against Einstein radius (0.5 arcsec floor) and S/N, but I found no table by surface brightness. I will report recovery in bins of separation (centred on 1.2 arcsec) and of total S/N, with counts per bin and binomial intervals. That is my own choice.
4. Simulated recovery overstates real recovery (92% against 50%), so I will say my number is an upper bound on the true completeness.

No source found for recovery as a function of separation for a close-pair or merger injection test in space imaging. UNVERIFIED that none exists; I only searched lens papers.

- LITERATURE_ROUND_75: Euclid Q1 lens papers inject simulated arcs onto real Euclid cutouts (arXiv:2512.05899: 11,057 plus 37 lenses, 20% held out, 92% simulated against 50% real completeness); recovery is reported against Einstein radius (floor 0.5 arcsec) and S/N (arXiv:2503.15324, snippet); I found no separation-binned recovery for close pairs, so my own test reports bins of separation and S/N with counts and intervals and calls the result an upper bound.

## Round 76 (2026-12-20): VIS source counts per deg2 versus I_E, and flux definitions, for the density gap (my 1.0e4 per deg2 against 2e4 to 3.8e4 at 3 uJy, I_E about 22.7)

Outcome: I found no published table or figure value of VIS counts per deg2 at I_E about 22.7. The gap is not resolved. What I have is context and one rough estimate of my own.

- arXiv:2503.15302 (Euclid Q1 overview). Q1 covers 63.1 deg2 and holds about 30 million objects (abstract). That is about 4.7e5 per deg2 over all magnitudes, all bands, deep-field depth (my division).
- arXiv:2503.15305 (Q1 MER paper, HTML text read up to the end; Appendix A.3 not in the text). Abstract: depth I_E = 24.5 (10 sigma) in the Wide Survey. Sect. 6 text: FLUX_AUTO is a Kron flux on the detection image; total flux in other bands is the aperture flux scaled by the detection-band total to aperture ratio (Eq. 3); the PSF-fitting flux is for VIS only and comes from T-PHOT. So flux_vis_psf is a PSF-model flux, not a total flux. For extended galaxies it is lower than the Kron total, so a cut at 3 uJy in flux_vis_psf removes more galaxies than a cut at 3 uJy total flux. My reading, not stated as such in the paper. Exact column wording UNVERIFIED (Appendix A.3 not seen).
- Same paper, Sect. 4.2 and 9: no counts per deg2 versus I_E, and no stated VIS detection limit; Table 1 only gives detection settings. No magnitude-binned counts found anywhere in the text.
- Q1 AGN paper (search snippet, arXiv id not noted, UNVERIFIED): 229,779 AGN candidates in 18 < I_E <= 24.5. Not a total count.
- Scaramella and others 2022 (A&A 662, A112; arXiv:2108.01201, id from memory, UNVERIFIED): Wide Survey depth I_E 24.5 at 10 sigma.
- arXiv:2401.17945 (snippet only): total expected density of galaxies about 1.8e5 per deg2 for the Wide Survey, quoted in an H_E context. Read-off from the snippet, UNVERIFIED which magnitude limit it refers to.

My own rough estimate (not from a paper): about 1.1e5 per deg2 at I_E < 24.5 (30 per arcmin2 is the commonly quoted Wide Survey galaxy density, UNVERIFIED here, I could not find the sentence). With an integral slope of about 0.3 dex per mag, going 1.8 mag brighter to 22.7 divides by about 3.5, giving about 3e4 per deg2. The slope is assumed, not read. That sits inside the 2e4 to 3.8e4 range and about 3 times above my 1.0e4.

What this does and does not explain:
- Flux definition can account for part of it. A PSF flux cut is stricter than a total flux cut for galaxies, so counts at flux_vis_psf >= 3 uJy should be lower than counts at I_E(total) <= 22.7. The size of the effect is unknown to me.
- NaN fluxes: I already know many wide-survey rows have NaN flux_vis_psf (78% in one field). If I drop these, I lose sources that a magnitude-based count would keep. This may be the larger effect and I can test it directly.
- Spurious flags and VIS_DET: whether the Q1 counts include spurious or NIR-only entries is not stated in what I read. About 74% of wide-tile MER sources have VIS_DET = 1 (search summary of a Q1 paper, UNVERIFIED).
- Tile edges: the catalogue only covers the inner tile region (MER paper, end of text), so area per tile matters for a per-deg2 figure.

Next step: count my sample three ways in one cone (flux_vis_psf >= 3, any VIS total-flux column >= 3 uJy, and NaN-inclusive), and read the MER data product description for the column definitions.

- LITERATURE_ROUND_76: no published VIS counts per deg2 at I_E about 22.7 found; flux_vis_psf is a T-PHOT PSF-fitting flux (arXiv:2503.15305), which is stricter than a total flux for galaxies; the 2e4 to 3.8e4 range is not explained yet; my rough estimate from 30 per arcmin2 at 24.5 gives about 3e4 (assumed slope).

## Round 77 (2026-12-20): a close-pair truth set from COSMOS-Web (COSMOS2025) to compare with Euclid MER in COSMOS

Pages read through a summarising reader, so wording is second hand. Read: arXiv abs and HTML of 2506.03243 (first 100,000 of about 195,000 characters, then data availability and effective area only), cosmos2025.iap.fr (main, catalog.html, citation.html), the COSMOS-Web release page, and the HTML of arXiv:2611.16825 (first 100,000 of about 220,000 characters). Not read: PSF homogenisation (Sect. 3.1 of 2506.03243), the matching section 4.2 of 2611.16825, the quality-flag part of catalog.html.

- Catalogue: COSMOS2025, Shuntov and others, arXiv:2506.03243, A&A 704, A339 (2025). 784,016 sources, 566,521 cold-mode and 217,495 hot-mode (Sect. 3.4.2). NIRCam area about 0.54 deg2, effective about 0.43 deg2 after masking. Mosaics at 0.03 arcsec per pixel.

- Access: https://cosmos2025.iap.fr/ has one FITS file, COSMOSWeb_mastercatalog_v1.1.fits, with seven extensions (README at catalog.html). Mosaics at 30 and 60 mas on https://cosmos.astro.caltech.edu/page/cosmosweb-dr. I downloaded nothing, so the file size is UNVERIFIED.

- Licence: no licence text found. The citation page asks to cite Shuntov and others, Casey and others 2023 (ApJ 954, 31) and Franco and others (arXiv:2506.03256), and to acknowledge the CANDIDE cluster at IAP. The CC BY-NC-ND 4.0 on the arXiv listing covers the paper text only. Data licence UNVERIFIED; I cite and acknowledge as asked.

- Detection and resolution: chi2 sum of four PSF-homogenised NIRCam bands (F115W, F150W, F277W, F444W), SEP in hot plus cold mode. Cold: deblend_nthresh 64, deblend_cont 0.001, minarea 15. Hot: 32, 0.01, 8, kept only outside an elliptical mask grown from cold sources (minimum radius 0.3 arcsec). The homogenisation target is probably F444W, which would put the effective resolution near 0.15 to 0.2 arcsec. That is my inference, the target FWHM was not read (UNVERIFIED). So pairs closer than about 0.2 to 0.3 arcsec may be merged in COSMOS2025 too, and it is not a clean truth below that.

- Completeness: above 95% at the 8 sigma depth, above 80% at 5 sigma, contamination about 2 to 4%, against PRIMER-COSMOS (Fig. 6 caption, as reported by the reader; not read off the figure). Single sources only; I found no pair completeness. 5 sigma depths in 0.15 arcsec apertures: F150W 27.4, F277W 28.1, F444W 28.0 AB.

- Useful columns: ra, dec, mode, seg_area, flag_blend (blended in F444W), group_id (fitted together), flag_star, warn_flag, snr_band. group_id and flag_blend mark pairs the catalogue itself treats as blends.

- Overlap with Euclid: COSMOS is not in Euclid Q1. In DR1, Euclid COSMOS covers about 2.0 deg2, so the 0.54 deg2 of C25 is about a quarter (my division). Per arXiv:2611.16825: 19 of 60 deep tiles and 8 wide tiles overlap C25, with 477,600 MER sources inside C25 in deep tiles and 200,201 in wide tiles. No overlap area is given. Wide-like data carry DataSetRelease == COSMOS-WIDELIKE-DR1. The deep fields EDF-N, F, S do not overlap COSMOS-Web. AEGIS with CEERS is outside this round and UNVERIFIED.

- Recipe (my plan):
  1. C25 rows with warn_flag 0 and flag_star 0, detected in F444W, inside the mask.
  2. Truth pairs at 0.3 to 2.0 arcsec, F277W brighter than about 27; keep lists with and without hot-mode members.
  3. Query the wide-like MER table; count pairs where both members have a MER row within 0.1 to 0.15 arcsec (my radius), by separation and I_E.
  4. Control chance pairs with positions shifted by a few arcsec, as in arXiv:2405.14980.
  5. Report the split fraction against separation and I_E, then repeat on deep tiles.
  The result is a lower bound on MER completeness, since C25 may itself be incomplete near 0.2 arcsec.

- Caveats: COSMOS-Web is near-IR selected while MER mixes VIS and NIR, so colour may change which member is bright (UNVERIFIED effect). DR1 deep tiles had a deblending setup noted as suboptimal (arXiv:2611.16825, Sect. 5.3, round 74).

- LITERATURE_ROUND_77: COSMOS2025 (arXiv:2506.03243, 784,016 sources, 0.54 deg2) is the usable truth set, downloadable at cosmos2025.iap.fr as one FITS file, licence not stated, cite and acknowledge IAP; overlap with Euclid COSMOS is 19 deep and 8 wide tiles with 477,600 deep and 200,201 wide MER sources inside the footprint (arXiv:2611.16825); detection runs on PSF-homogenised images, so pairs below about 0.2 to 0.3 arcsec are not a reliable truth.

## Round 78 (2026-12-21): bright-star spikes, masks and flags in Euclid MER, and advice on a pair-catalogue cut

Four papers read as HTML text through a summarising reader, so wording is second hand. Outcome: masks and flags are documented, but I found no paper that measures false close pairs near bright stars and none that recommends an exclusion radius for pairs. Any such cut will be my own rule.

- arXiv:2503.15305 (Q1 MER), Sect. 8.3. Bright Gaia stars become polygons: a central circle, rectangles for three diffraction spikes, one rectangle for VIS blooming; sizes scale with brightness. The union over the VIS and NIR images goes into a JSON file per mosaic. Objects inside a VIS mask, or a Y, J or H mask, are marked in two separate DET_QUALITY_FLAG bits. Not found: radii, magnitude brackets, spike sizes, bit values, any spurious rate near bright stars (Appendix A.3 not reached; last ~7,000 characters unread).
- Same paper, Sect. 8.2. The spurious Random Forest (26 features, about 430,000 simulated sources) takes DET_QUALITY_FLAG and DEBLENDED_FLAG as inputs; the text does not say how mask bits enter. Performance (90% of spurious caught, 0.13% of real lost at 0.5) is from Wide simulations, not bright-star fields.
- arXiv:2611.17832 (DR1 MERge), Sect. 2.8. Objects in saturated centres and along spikes are marked in DET_QUALITY_FLAG. Masked area: about 1 to 5% of EWS tiles, 2 to 10% EDF-S, 3 to 15% EDF-N; spikes often cancel, so these are upper limits. Absent: construction, radii, bit values, any recommended cut. Sect. 2.7: SWGs find a 0.5 SPURIOUS_PROB limit too aggressive and suggest 0.7; no deep-like training set.
- arXiv:2611.16602 (DR1 photometric masks), Sect. 3.1, about 100,000 of 130,000 characters read. For external data: discs around Gaia stars with G_RP < 14, radius cubic in G_RP, enlarged by 20%; bleed rectangles for G_RP < 10.3, perpendicular extent 0.488 arcmin (read-off from the summary). Every MER object gets an EFF_COV flag (1 if its position has non-zero effective coverage; size ignored). The abstract says the mask can exclude spurious objects, and the enlarged radii minimise spurious detections while keeping galaxy counts. No explicit magnitude or radius cut recommended in what I saw. Bit meanings are deferred to a MER data model reference (Kuemmel and others 2026; id not found, UNVERIFIED).
- UNVERIFIED (search summary only): a Q1 AGN paper, arXiv:2503.15320, kept SPURIOUS_FLAG = 0, band flags = 0 and DET_QUALITY_FLAG in {0, 2, 512}, dropping about 32% of the data.

For Infinity:
1. A spike knot pair at 0.3 to 2 arcsec has the same geometry as a target pair, and spikes are said to distort segmentation (Round 74). No rate is published, so I measure it.
2. Published practice is a flag cut, not a radius: remove the bright-star DET_QUALITY_FLAG bits, use SPURIOUS_PROB > 0.7, optionally EFF_COV = 1.
3. My own addition, not from the literature: also drop pairs within a magnitude-dependent radius of Gaia stars (for example G < 12), fixed before I look at results, and plot pair density against distance to the nearest bright star.

- LITERATURE_ROUND_78: MER masks Gaia stars with a disc, three spike rectangles and a blooming rectangle and flags objects in two DET_QUALITY_FLAG bits (arXiv:2503.15305); DR1 masked area is 1 to 5% of EWS tiles, upper limits (arXiv:2611.17832); no paper recommends a radius cut for pairs, so I use the flag cut plus my own pre-registered Gaia-star radius.

## Round 79 (2026-12-21): exact MER column definitions for a total VIS flux in the density cut

Sources were read as text through a summarising reader, so wording is second hand. I fetched the Q1 MER data product description (DPDD card for the final catalogue), the IRSA Euclid MER tutorial, the Q1 MER paper (arXiv:2503.15305, text up to Appendix A.3) and part of the DR1 MER paper (arXiv:2611.17832v3, characters 100000 to 200000 only). Outcome: the best total VIS flux is flux_detection_total. I found no source that says flux_vis_psf is NaN for extended sources.

Definitions found:
- flux_vis_psf: "VIS band source PSF-fitting photometry flux (TPHOT measurement)", uJy. Q1 DPDD card https://euclid.esac.esa.int/dr/q1/dpdd/merdpd/dpcards/mer_finalcatalog.html. arXiv:2503.15305 Sect. 6 says a PSF-fitting estimate is given for the VIS band only, again with T-PHOT.
- flux_detection_total: total flux in the detection band from a Kron aperture; VIS for VIS-detected objects (vis_det = 1), the NIR stack otherwise. Source: IRSA tutorial https://caltech-ipac.github.io/irsa-tutorials/euclid-intro-mer-catalog/ and arXiv:2611.17832 Sect. 2.9 and 5 (it does not depend on the PSF model or its normalisation). arXiv:2503.15305 Sect. 6 says the Kron flux corresponds to FLUX_AUTO in SExtractor 2 (second hand). Caveat: in the Q1 DPDD card the description of this field and of its error column look swapped (the text reads "total flux error"), so I treat the card text as a typo, not as a different quantity.
- flux_vis_aper: no column with this exact name on the Q1 card. The closest are flux_vis_1fwhm_aper to flux_vis_4fwhm_aper, circular apertures on PSF-matched images, with diameters of 1 to 4 times the worst PSF FWHM (card; arXiv:2611.17832 Sect. 2.5, second hand). These are not total fluxes.
- flux_vis_sersic: "VIS band source flux from the Sersic fit", uJy (card). arXiv:2503.15305 Sect. 7.2: integrated Sersic flux with errors from the covariance matrix. It is a model flux and depends on the fit converging.
- spurious_flag: "Spurious source flag" on the card, with no threshold. IRSA tutorial and arXiv:2611.17832 Sect. 2.7: set for spurious_prob > 0.5, which the working groups find too aggressive; they suggest 0.7. arXiv:2503.15305 Sect. 8.2 mentions 0.5 as the default and 0.75 as a purer choice (second hand; the 0.75 versus 0.7 difference is not resolved).
- vis_det: "Flag to indicate if the source is detected in the VIS mosaic (1) or is only detected in the NIR mosaic (0)" (card). arXiv:2611.17832 Sect. 4 selects vis_det = 1 to avoid saturation effects passed into the low-resolution bands.

Which column for a density cut:
1. Use flux_detection_total with vis_det = 1. It is the only total flux that is defined as total, it is the reference the template-fitting colours are scaled from (F_X,tot = flux_detection_total times a colour ratio, IRSA tutorial), and it does not depend on the PSF model.
2. flux_vis_sersic as a cross-check only.
3. flux_vis_aper (the FWHM apertures) would undercount extended sources, so I do not use it for the count.

Is flux_vis_psf NaN for extended sources?
- The card says nothing about NaN for this column. Not verified.
- The only documented NaN rule I saw is a note (from a search summary, not read myself) that the value is NaN for NIR-only objects; this fits the VIS-only definition. UNVERIFIED.
- A different column, point_like_flag, is NaN unless the source is a VIS detection with det_quality_flag == 0 and point_like_proba above a threshold (card). That is a flag, not a flux, and it should not be mixed up with flux_vis_psf.
- My inference, not from any source: T-PHOT PSF fitting probably returns a number for extended sources too, but it is a poor total for them. For the density cut the question does not matter if I use flux_detection_total.

Not reached: card text beyond character 100000, DR1 paper Sect. 2.5 and 2.9 in full (the summariser did not return them), any DR1 data-model page. The DR1 DPDD card could be checked for NaN notes; I did not find its URL.

- LITERATURE_ROUND_79: flux_detection_total (Kron, VIS for vis_det = 1) is the total-flux column for the density cut (IRSA tutorial, arXiv:2611.17832); flux_vis_psf is T-PHOT PSF-fit VIS flux, documented without any NaN rule for extended sources (Q1 DPDD card); spurious_flag is spurious_prob > 0.5, with 0.7 suggested.

## Round 80 (2026-12-21): papers since 2025 that cite the Infinity galaxy or the Cosmic Owl and report new figure-eight, double-ring or head-on candidates; is there a competing search?

Outcome: I found no competing search and no candidate list for figure-eight or double-ring systems in JWST, Euclid or HST data. Everything I found is single-object work or a generic morphology search. Sources were arXiv API listings and abstract pages read through a summarising reader, so wording is second hand. I did not read full texts or reference lists. The citation page on ADS redirects to scixplorer.org, which I did not open, so I could not list the papers that cite van Dokkum directly. That gap is the main limit of this round.

What exists on the two named objects:
- arXiv:2506.15618 (van Dokkum and others, Infinity galaxy, ApJL 988 L6, DOI 10.3847/2041-8213/addcfe). Discovery paper, z = 1.14, two ringed nuclei and a black hole between them.
- arXiv:2506.15619v2 (van Dokkum and others). NIRSpec IFU follow-up; black hole velocity matches the surrounding gas. Same team, same object, no new candidates.
- arXiv:2506.10058v2 (Li and others, Cosmic Owl, z = 1.14, v2 dated 2026-02-19). The authors say the twin ring structure needs numerical simulations. No Euclid content and no list of similar objects in the abstract.
- arXiv:2603.24550 (Schleicher and others, 2026-03-25). Mentions the Infinity galaxy only as one route to a direct-collapse black hole. It is about massive star clusters, not about morphology or searches.

Papers on collisional or head-on ring candidates since 2025 (single objects, not catalogues):
- arXiv:2509.12308 (Khoram and others). Collisional ring at z = 1.61 with a quenching companion. Characterises one system. Already in my docs.
- arXiv:2512.14874 (Perna and others, GA-NIFS). GS18660 at z = 3.08, expanding ring and receding intruder, head-on collision favoured. Already in my docs.
- arXiv:2603.11575 (Vizgan and others, PEARLS). Clumpy ring galaxy at z = 4.0148, collisional origin argued, lensing not excluded. Already in my docs.
None of these three is described in the listing as a figure-eight or double-ring system, and I did not check whether their texts cite the Infinity galaxy or the Cosmic Owl. UNVERIFIED.

Euclid:
- arXiv:2609.36096 (Sreejith and Nichol, 2026-09-28). Anomaly-detection comparison. A hybrid search of 10,000 Euclid galaxy images recovered 799 unusual objects, of which 202 were visually classified as ring galaxies, plus 29 strong lens systems or candidates. The abstract mentions neither the Infinity galaxy, the Cosmic Owl, figure-eight nor double rings. So this is a generic ring sample, not a targeted search. It is new to me; whether the 202 include double rings or head-on pairs, and whether a list is published, is UNVERIFIED. Worth opening before I claim novelty.
- I found no Euclid Q1 or DR1 paper on collisional rings or on figure-eight systems in the listings I searched. The listing for my broad query returned only 4 results, so this is not exhaustive.

HST: I found no HST paper since 2025 on this topic. UNVERIFIED beyond the search listings.

Searches with no hits: "Infinity galaxy" exact phrase on arXiv returned only three astronomy papers (above), the rest being an unrelated image model named Infinity. "double ring", "figure-eight" and "head-on" combined with ring galaxy returned no astronomy paper. A web search for 2026 follow-ups found only press coverage of the 2025 results.

For the repo:
1. No competing figure-eight search found as of 2026-12-21; the closest overlap is the Euclid ring sample in arXiv:2609.36096, which I should read for its list and selection before I state that no ring list exists.
2. The three single-object ring papers give no population statistics I can use for a rate.
3. I should repeat the check on ADS citations of 2025ApJ...988L...6V and 2025arXiv250610058L, and on Euclid Consortium internal papers, which are not public (Round 72).

- LITERATURE_ROUND_80: no competing figure-eight or double-ring search or candidate list found in JWST, Euclid or HST papers since 2025; only single-object ring papers (arXiv:2509.12308, 2512.14874, 2603.11575) and a generic Euclid anomaly search with 202 visually classified rings (arXiv:2609.36096, not yet read in full); the citation lists of the Infinity and Owl papers were not reached.

## Round 81 (2026-12-21): arXiv:2609.36096 (Sreejith and Nichol) read beyond the abstract

Outcome: the paper uses Euclid Q1, not DR1, and I found no ring list in it. It has a class of 7 collisional-ring candidates, but no figure-eight or double ring. I read the full PDF text (extracted locally), mainly Sect. 4.1, 5.1, 5.2 and the conclusions. "Read-off" means taken from a sentence in the text, not from a figure or table.

Data and area
- Data: Q1 Morphological Catalogue (Walmsley et al.), about 378,000 sources, VIS-J-Y cutouts (Sect. 4.1). DR1 appears only as a scaling target, Q1 63.1 deg2 against about 1900 deg2 (Sect. 5.2).
- No fields and no coordinates for the search area are named (text searched, none found).
- Cuts follow Xu et al. 2026 (VIS_DET = 1, SEGMENTATION_AREA >= 259, SPURIOUS_PROB < 0.05, point_like_prob <= 0.2, det_quality_flag bits 1, 2, 4, 8 clear), then artefact removal. 326,642 objects after the catalogue cuts, 283,354 at the end (Sect. 4.1, read-off).

Ring selection and classification
- One person (SS) inspected 10,000 images: 1800 with Protege, then 8200 with PineForest using those labels as prior. Result: 799 anomalies in eight categories made up during the inspection (Sect. 5.1, read-off).
- A second look by SS and RN: of 214 initial ring candidates, 197 kept, 4 moved to lenses, 13 rejected; 5 came in from the lens list, so 197 + 5 = 202 (Sect. 5.2, Fig. 14; the sum is my check).
- Lenses: 12 convincing and 17 candidates = 29; 7 not in the Q1 lens catalogues searched (Sect. 5.2, Figs. 10-12).
- The authors state the samples are neither complete nor unbiased (conclusions).

List or catalogue
- I found no table, data-availability statement or repository link in the text, and the arXiv page lists none. Figures 13-15 show examples with object IDs. Whether IDs for all 202 exist anywhere is UNVERIFIED; I did not read the figure panels.
- The paper says it knows of no dedicated Euclid Q1 ring catalogue (Sect. 5.2, read-off).

Collisional, double, figure-eight
- Collisional rings: 12 assigned, 7 kept (Fig. 15, Sect. 5.2, read-off). They are described as asymmetric rings with star-forming knots, some with Voorwerp-like emission. That reads as single off-centre rings, not two rings around two cores.
- No mention of figure-eight, double ring, Infinity galaxy, Cosmic Owl or Cartwheel (text searched, no hit). Whether any of the 7 or the 202 shows two ringed nuclei is UNVERIFIED.

Overlap with my scan
- My 105 deg2 of DR1 cannot overlap a Q1-only sample by release. My Q1 part (about 15 deg2 in my own count, not reproduced) lies inside Q1's 63.1 deg2, but the paper gives no sub-area, so overlap is possible and UNVERIFIED.

For the repo
1. Still no competing figure-eight search; the nearest item is the 7-object collisional class.
2. The rings could be hard negatives only if I get the IDs; I have not asked the authors.
3. One reviewer's visual sample; I should not use 202 or 7 as a rate.

- LITERATURE_ROUND_81: arXiv:2609.36096 uses Euclid Q1 only (283,354 objects after cuts, 10,000 inspected by one person), reports 202 rings including 7 collisional-ring candidates (Sect. 5.2), names no fields, and shows no ring list and no figure-eight or double ring that I found.

## Round 82 (21 Dec 2026): flux_detection_total against flux_vis_psf for faint close pairs, flags and published blend numbers

Method: pages were read through a summarising reader, so wording is second hand. "Opened" means I fetched the page and the reader returned text. "Snippet" means a search summary only. The Q1 MER paper (arXiv:2503.15305) and the DR1 MERge paper (arXiv:2611.17832) were opened as HTML in two 100,000-character chunks each, and the DR1 COSMOS paper (arXiv:2611.16825) up to character 200,000. The Q1 paper's Appendix A was cut off, and the last 17,000 characters of the DR1 MERge paper were not read.

1. Why flux_vis_psf is NaN for about 21% of rows
- I found no statement of a NaN rule. Opened: the Q1 DPDD card (https://euclid.esac.esa.int/dr/q1/dpdd/merdpd/dpcards/mer_finalcatalog.html, first 100,000 of 177,000 characters) calls it the VIS T-PHOT PSF-fitting flux in uJy and says nothing on missing values. Opened: the photometry cookbook and the Q1 release notes (Ch. 15.2.3) are silent on it too. The Q1 paper (Sect. 6) says only that the PSF estimate exists for VIS.
- Snippet only: a globular-cluster paper (arXiv:2611.10127) says the cookbook and the helpdesk do not recommend flux_vis_psf for total fluxes. UNVERIFIED, I did not open it.
- Snippet only: the DR1 MERge paper says T-PHOT can in principle give total fluxes, but this is limited by the segmentation area assigned to the source. This could matter for blended sources, but the text gives no link to NaN. UNVERIFIED.
- My reading, not a source: the 21% may be NIR-only sources (vis_det = 0) plus failed fits. I can test this directly by splitting the NaN rows on vis_det and det_quality_flag in my own cone.

2. How MER treats close neighbours
- Opened (Q1 paper, Sect. 4.3): a dedicated deblender based on ASTErIsM, with DBSCAN and a modified DENCLUE, and two parameters tuned on the True Universe simulation. The same section shows suboptimal cases, such as spiral arms split in two. No resolution limit in arcsec is given there, and none in the DR1 paper (Sect. 2.3) either. So I cannot say where 0.3 arcsec stands.
- Opened (DR1 MERge, Sect. 6.1): the authors report over-deblending in wide data and under-deblending in deep data.
- Opened (DR1 COSMOS paper, Sect. 5.3 and 6.4): DEBLENDED_FLAG = 1 means the object was first contaminated by neighbours and then separated. Opened: about 40% of spec-z matches and about 20% of photo-z matches have it in the deep catalogue; the fraction is higher for bright, large galaxies. Aperture fluxes show larger offsets for deblended sources, while Sersic and T-PHOT differ little. The DR1 deep deblending setup is called suboptimal there.
- Opened (cookbook): DET_QUALITY_FLAG bit 1 (value 1) is contamination by close neighbours or bad pixels, bit 2 (value 2) is blended with PARENT_ID != -1, bit 11 (value 1024) is skipped by the deblender because of large pixel size, bits 128 and 256 are the VIS and NIR bright-star masks, and 512 is an extended-object area. The cookbook says nothing on how photometry changes for these cases.
- Opened: the DPDD card describes DEBLENDED_FLAG as originally blended and DET_QUALITY_FLAG as a detection flag that may corrupt MAG_STARGAL_SEP. That card text is shorter than the cookbook, so I treat the cookbook as the better source. The cookbook page itself does not list DEBLENDED_FLAG.
- Consequence for my pairs: 142 flagged members among the 72 total-only pairs (TOTAL_FLUX_ONE_TILE) fit bits 1 and 2 being common for close faint pairs, but I have not decoded which bits.

3. Published pair counts or blend fractions
- I found none comparable with pairs per deg2 at 0.3 to 2 arcsec. Snippet only: a Q1 merger paper (arXiv:2503.15317 or its A&A version) uses stellar-mass-complete samples in the deep fields, with no density per deg2 in the summary. UNVERIFIED.
- Snippet only: weak-lensing simulation papers give blending fractions of about 2.5 to 4.7%, which is a different definition. UNVERIFIED.
- The only blend fraction I opened is the DEBLENDED_FLAG one above (20 to 40% of matched galaxies, deep, DR1). It is for matched COSMOS galaxies, not for pairs, so it does not check my 36 or 177.

What I take from this
- A fair comparison needs my own count, for example the share of pair members with DEBLENDED_FLAG = 1 or det_quality_flag bit 2 in each cut.
- My 177 per deg2 may contain deblender splits of single galaxies. The literature gives me no rate for this, so I treat it as open.

Open questions for the helpdesk: when flux_vis_psf is NaN, and whether a deblending separation limit exists.

- LITERATURE_ROUND_82: no document I opened says why flux_vis_psf is NaN for 21% of rows or gives a pair count to compare with 36 (psf) and 177 (total) per deg2; MER deblends with ASTErIsM and states no resolution limit in arcsec; DEBLENDED_FLAG = 1 means separated from a blended parent (arXiv:2611.16825, about 20% of photo-z matches); DET_QUALITY_FLAG bits 1 (close neighbours or bad pixels) and 2 (blended, PARENT_ID != -1) are on the MER photometry cookbook page; the DR1 COSMOS paper says deblending errors raise flux offsets.

## Round 83 (21 Dec 2026): over-deblending in Euclid MER wide data, how to flag splits, how pair studies correct for them

Method: pages were read through a summarising reader, so wording is second hand. "Opened" means I fetched the page and read the section; "snippet" means a search summary only. The two MER papers were read in the HTML versions, the DR1 paper from character 100000 to 200000 and the Q1 paper from 50000 to 150000. The last 17,000 and 57,000 characters were not read, so the appendices are not covered.

1. Is there a quoted over-deblending rate?
- No. Opened (DR1 MERge, Sect. 6.1): the wide-versus-deep comparison is said to indicate over-deblending in the wide data and under-deblending in the deep data. No rate is given. 96,704 of 114,810 wide objects (about 84%) have a deep counterpart within 0.3 arcsec. Of the unmatched wide objects, 54% are VIS-detected, although only about 20% of all wide objects are NIR-detected. That fits NIR-only wide objects being the unstable ones, but it is my reading.
- Opened (Q1 MER, Sect. 4.3): the deblender is ASTErIsM-based, and two DENCLUE parameters were tuned on the True Universe simulation. One sets the typical scale of blended sources, the other the convergence criterion for each centre. The values are not stated. There is no minimum separation. Figure 5 shows a spiral galaxy with partly over-deblended arms, qualitative only. So the paper names a scale parameter but gives me no arcsec number for it.
- Opened (DR1 Sect. 6.1): the authors tested a smaller deblender scale factor, again without a value. The DR1 detection table (Sect. 2.3, Table 1) gives a VIS segmentation filter of 2.4 pix, a detection minimum area of 10 pix and a core minimum area of 10 pix, at 0.1 arcsec per pixel. A 10 pixel area is about 0.3 arcsec across, so my 0.3 arcsec floor sits near the smallest object MER can form. This is my arithmetic, not a stated resolution limit.

2. Flags for split galaxies
- Opened (Q1 MER, Sect. 4.4): a column PARENT_VISNIR marks artificial VIS-NIR blends. I did not find it described as a split flag, and I do not know if it is in my pair files. UNVERIFIED.
- From Round 82: DET_QUALITY_FLAG bit 2 and DEBLENDED_FLAG mark every blended member, and in my data they are set on 97.7% of pairs, so they cannot separate splits from real doubles. I found no published use of them for that purpose.
- Nothing I opened proposes segmentation overlap or colour continuity as a split test for Euclid. UNVERIFIED that none exists. My own options with columns I have are a sum-flux check (pair total against a single Sersic or Kron fit), the fainter-to-brighter flux ratio, and VIS-Y-J-H colour agreement between members. These are my ideas, not sourced.

3. How other studies correct at under 2 arcsec
- Snippet only (search summary of arXiv:2504.06613, DEVILS): each pair is weighted by the fraction of its close-pair area lost to deblending.
- Snippet only (arXiv:1408.1476, GAMA): a sharp deficit of pairs within 3 arcsec, and about 20% of the area within 20 kpc lost to deblending by z near 0.3. These correct for missed pairs, the opposite direction to my problem.
- Snippet only (arXiv:2609.24987, EPOCHS-DR2, JWST): tuning SExtractor for faint compact sources shreds clumpy low-redshift galaxies. No fraction seen.
- Snippet only (arXiv:1403.3689, 3D-HST): about 5% of objects have a neighbour closer than 0.7 arcsec. That is overlap, not splits.
- Snippet only: Euclid Q1 merger paper (arXiv:2503.15317) handles splits in some way I did not see. UNVERIFIED.

What I take from this
- I have no published rate to check my thumbnail figures of about 45% (0.3-1 arcsec) and 18% (1.5-2 arcsec). They stay my own rough numbers.
- The sensible step is a split probability per pair from separation and a visual sample, and a pair count reported with and without the 0.3-1 arcsec bin.
- Questions for the helpdesk: the deblender scale value, and whether PARENT_VISNIR or another column marks splits.

- LITERATURE_ROUND_83: MER states over-deblending in wide data but gives no rate and no arcsec resolution limit (arXiv:2611.17832 Sect. 6.1, 2503.15305 Sect. 4.3, both opened); 84% of wide objects match a deep one within 0.3 arcsec; the only catalogue handle for splits is parent/blend flags, and pair studies (GAMA, DEVILS, snippet only) correct with an area-loss weight, not a flag.

## Round 84 (21 Dec 2026): stating a rate limit for a null search when the completeness is not measured

Method: "opened" means I fetched the page and a summarising reader returned text, so wording is second hand. "Snippet" means a search summary only. The two PDFs I tried (arXiv:2312.03894 and the PDF of arXiv:2610.22625) came back as unreadable binary; I used the HTML or abstract page instead.

1. The number for zero events
- Opened (arXiv:2610.22625, Oddo et al., circumbinary planets around TESS M dwarfs): they require exp(-lambda) = alpha for k = 0, so the limit is f_up = -ln(alpha)/(N* x eta), with -ln(0.05) about 3.00. That is the same form as mine, with eta the average detection efficiency. Their global 95% limit is 33.0%.
- Snippet only: a search summary says that with a flat prior on the rate and zero detections the Bayesian 95% limit is also -ln(0.05)/E, so 2.996 in both frameworks. I did not find a paper table that prints this for n = 0. The identity itself is simple (posterior is exponential), so I trust it, but I mark the sourcing as snippet.
- Opened (arXiv:2312.03894, abstract only): a study of zero-count limits with several uniform and reference priors; it gives no numbers on the abstract page, and the PDF was unreadable. UNVERIFIED which prior gives which value; a Jeffreys-type prior would give a smaller number, but I have not seen it.
- Feldman and Cousins (arXiv:physics/9711021): abstract page opened again, it gives no zero-event values. The 2.44 and 3.09 I use come from the paper itself in round 16 (FC_TABLE_CHECK), not from this round. Gehrels 1986 still not opened.

2. Examples that report a limit with a completeness range
- Opened (abstract, arXiv:2201.11123, Project Hephaistos I): limits on Dyson-sphere hosts are given for structures that absorb 1 to 90% of the starlight; the quoted headline is below about 2e-5 within 100 pc at 90% completion, and the limits weaken for less complete spheres. The abstract calls them conservative and states no confidence level. So the completeness there is a property of the object, not of the survey, but the format is the same: one limit per assumed value.
- Opened (abstract, arXiv:2608.16787, X-ray plus optical search for binary black holes): a null result with a completeness-corrected limit that depends on signal amplitude, about 3% for strong modulation and about 15% at amplitude 0.2. Completeness is a function, not one number. How it enters is UNVERIFIED (full text not read).
- Opened (arXiv:2610.22625): eta is one computed number, no prior and no range, no uncertainty carried into the limit. The paper only says the limit depends on the assumed inclination distribution.
- Snippet only: a main-belt-comet paper (arXiv:1108.3095) argues that the extrapolated incidence depends strongly on the assumed prior. UNVERIFIED, not opened.
- I found no strong-lens or rare-transient null search that marginalises over completeness. UNVERIFIED that none exists.

3. Fixed values or a marginalised limit
- Snippet only: the standard way to fold in an uncertain efficiency is Cousins and Highland 1992 (Nucl. Instrum. Meth. A320, 331): treat the sensitivity as a nuisance parameter with an assumed distribution and integrate over it. Follow-ups (Stenson, arXiv:physics/0605236) note it was built for Gaussian efficiency errors, and a coverage study reports over-coverage of 2 to 4% for efficiency errors up to 40%. Not opened.
- My reading, not a source: a marginalised limit needs a prior on C, and I have none. A prior of my own choosing would drive the number. The honest choice is the table at 0.3, 0.5 and 0.8, with the 0.8 value called a best case. Hephaistos supports the per-scenario format.

Wording I would use: "One-sided 95% Poisson limit for zero detections (2.996 events), divided by area and an assumed completeness; completeness was not measured, so I show 0.3, 0.5 and 0.8 as scenarios."

For the repo
1. Keep the three-value table; do not add a marginalised number unless an injection test gives a distribution for C.
2. State that Bayesian flat-prior and Poisson agree at 2.996.
3. Once C is measured, quote its uncertainty and consider Cousins-Highland.

- LITERATURE_ROUND_84: for zero detections the one-sided 95% limit is 2.996 events both as exact Poisson and as Bayesian with a flat prior (Oddo et al. arXiv:2610.22625 opened, uses -ln(0.05)/(N*eta)); I found no astronomy null search that marginalises over an unmeasured completeness, and Hephaistos (arXiv:2201.11123) quotes limits per assumed Dyson-sphere completeness, so quoting 0.3/0.5/0.8 side by side is defensible if labelled as scenarios.

## Round 85 (21 Dec 2026): how Euclid and JWST merger studies treat catalogue splits below about 2 arcsec

Method: "opened" means I fetched the arXiv HTML and a summarising reader answered specific questions, so the wording is second hand. "Snippet" means a search summary only. For arXiv:2503.15317 the reader saw characters 0 to 200,000 of 225,031; the last 25,000 were not read.

1. Euclid Q1 merger paper (La Marca et al., arXiv:2503.15317, opened)
- (a) Minimum pair separation: not stated. The only scales I saw are the 0.1 arcsec pixel and an 8 arcsec by 8 arcsec thumbnail. A 9 arcsec box free of detected sources is used for the sky cutouts that host the injected simulated mergers.
- (b) Splits: not addressed. Sources need VIS_DET = 1 and DET_QUALITY_FLAG < 4. Point-like sources are removed with MUMAX_MINUS_MAG > -2.6, and faint ones with a magnitude cut at 23.5 on FLUX_DETECTION_TOTAL. That last cut is the same flux column I use for the pairs, which is worth knowing. The paper says two close galaxies, if both detected, were treated individually. No visual cleaning of the Euclid sample was described.
- (c) Contamination by splits: not stated. The caveats cover classifier precision 0.80 and recall 0.68, a dominant point source, and threshold dependence. Close neighbours appear only for unclassified galaxies (Appendix B). Clumpy galaxies as false positives are not discussed.
- My reading: the classifier looks at images, so a split would be seen as a close companion and could be labelled a merger. That is my inference, not something the paper says.

2. Euclid pair or merger fraction from DR1
- I found none. A search returned only the Q1 paper and a radio-merger paper (arXiv:2511.02970, snippet only). UNVERIFIED that no DR1 pair-fraction paper exists.

3. JWST close-pair handling of clumps
- Opened (arXiv:2405.09619, COSMOS-Web interactions and disk instabilities): no minimum separation is given and no automatic merging of fragments. Interacting systems are chosen by eye from multiple nuclei, irregular structure or tidal features, using colour images and redshifts. Clumpy disks need more than three clumps at S/N above 3, found by eye and in fit residuals. The authors say they cannot identify close-pair mergers without kinematics. So the clump versus companion decision rests on visual judgment.
- Abstract only (arXiv:2506.13881, COSMOS-Web clumpiness): it is about clumps and does not mention pairs. The body was not read. UNVERIFIED how it separates clumps from companions.
- Snippet only: a COSMOS-Web AGN pair paper uses probabilistic pair counting against chance superposition, and another JWST study corrects for detection incompleteness. Neither snippet said how splits are handled. UNVERIFIED.

What I take from this
- Round 83 stands: I found no published split rate for under 2 arcsec, and none of these studies used a flag to remove splits.
- Visual inspection is the only documented remedy, so a visual sample of my pairs, graded by separation bin, is the sensible way to get my own rate.
- Next, I would read the body of arXiv:2506.13881 and the unread end of 2503.15317.

- LITERATURE_ROUND_85: the Euclid Q1 merger paper (arXiv:2503.15317, opened in three chunks, 225k characters, last 25k not read) gives no minimum pair separation and says nothing about shredded sources or split contamination; it cuts on DET_QUALITY_FLAG, MUMAX_MINUS_MAG and a flux limit and relies on a CNN with 0.80 precision; the COSMOS-Web interaction paper (arXiv:2405.09619, opened) separates clumps from companions by eye, so I found no published split rate or automatic split removal.

## Round 86 (21 Dec 2026): newest follow-ups to the Infinity galaxy and the Cosmic Owl

Method: "opened" means I fetched the arXiv abstract page or the arXiv API listing and read the returned text, so the wording is second hand. "Snippet" means a web search summary only. I could not run a citation search (no ADS or Google Scholar access), so I only see papers that name these objects in the title or abstract.

1. Infinity galaxy
- Opened (arXiv:2506.15618, abstract page): still a single version from 18 Jun 2025, comment "ApJ Letters, in press". No revision since.
- Opened (arXiv:2506.15619, API listing): the companion JWST NIRSpec paper by van Dokkum et al., "Further Evidence for a Direct-Collapse Origin...". It reports the black hole moving at nearly the same speed as the surrounding gas, and both nuclei having their own active black holes. It is from June 2025, so not new, but it is the only follow-up that names the object. I have not read the full text.
- Snippet only: a web search for Oct to Dec 2026 coverage returned only the July 2025 press releases (Yale, NASA Webb, Chandra). Nothing newer.
- Snippet only: press coverage mentions an alternative, a dense star cluster that collapses, but the item is press, not a paper. I found no independent paper arguing that this is not a head-on collision or has no black hole. UNVERIFIED that none exists.

2. Cosmic Owl
- Opened (arXiv:2506.10058, API listing): Li et al., last revised 19 Feb 2026, JWST, ALMA and VLA, twin collisional rings at z = 1.14, two obscured AGN, starburst at the collision front. No newer version. No second paper with "Cosmic Owl" in the abstract turned up.
- Snippet only: Live Science says another team found the same system independently, which would be the Infinity galaxy. I take this as the same z = 1.14 COSMOS object being seen by both teams. UNVERIFIED which object overlaps with which; check the positions before I rely on it.

3. Other ring-collision papers that came up in the same listing (opened, abstracts only)
- arXiv:2512.14874 (Perna et al., 16 Dec 2025): GA-NIFS, a ring galaxy at z = 3.08 with an expanding ring and a receding companion, read as a head-on collision.
- arXiv:2603.11575 (Vizgan et al., Mar 2026): a clumpy ring at z = 4.0148 in PEARLS; collisional origin favoured, a lens not fully excluded without kinematics.
- arXiv:2603.12429 (Chow-Martinez et al., Mar 2026): integral field study of three low-redshift collisional rings; two fit a collision, one does not.
- arXiv:2509.12308 (Khoram et al., Sep 2025): collisional ring at z = 1.61, quenching in the companion.
- These are outside the 8-week window and none is a figure eight. They show that the high-redshift ring sample is growing by about one object every few months. I did not check whether they cite the Infinity galaxy.

4. Rates and Euclid
- I found no statement of how common figure-eight double-ring systems should be, and no Euclid search for them. The only Euclid item was arXiv:2609.36096 (anomaly detection, already covered in round 81), which lists ring galaxies among its finds.
- Seed-formation simulations (for example arXiv:2606.10000, hybrid hydro/N-body, Jun 2026, snippet-level reading of the abstract) do not mention the Infinity galaxy.

What I take from this
- Nothing new to change in the repo. The two objects still stand as the only known figure eights, and nobody has published a competing explanation I can find.
- A real citation check needs ADS. Next, I would ask Erik whether he can run an ADS citation list for 2506.15618 and 2506.10058 sorted by date.

- LITERATURE_ROUND_86: I found no paper from roughly 26 Oct to 21 Dec 2026 that follows up the Infinity galaxy (arXiv:2506.15618) or the Cosmic Owl (arXiv:2506.10058) with a new interpretation, new X-ray, radio, ALMA or spectroscopic data, or a rate estimate; the search was thin (arXiv API title/abstract queries, opened; web news, snippet only), so absence is UNVERIFIED for papers that cite them only in the body.

## Round 87 (21 Dec 2026): Which public spectra, X-ray and radio data could confirm a candidate

Scope: what overlaps the DR1 wide fields at RA 40 to 60, Dec -45 to -55, and what a cross-match could show. I do not repeat the X-ray and radio table from Round 8. Rule: "opened" means I read the page; "snippet" means I only saw a search result; anything else is UNVERIFIED.

**Spectroscopy, the main finding.** The DESI Legacy Imaging footprint was defined as the sky DESI can reach from Kitt Peak, which means Dec above about -20 (snippet, arXiv:1804.08657). DECaLS and DES imaging goes further south, but the spectra do not. So DESI DR1 or DR2 gives nothing in our pilot box at Dec -45 to -55 (my inference from that limit, not checked against a DR2 footprint map). DESI DR1 itself has 18.7 million redshifts over about 14,000 deg2 (opened abstract, arXiv:2503.14745). I did not find the faint limits per tracer; the full paper would have them (UNVERIFIED).

**4MOST.** The Cosmology Redshift Survey covers 5,700 deg2 in the south, with bright galaxies at r < 19.25 (snippet, arXiv:2508.07311 and 2510.02449). A VISTA-bright galaxy limit is far brighter than our pairs. The pairs sit near I_E 22.7 (23.9 - 2.5 log10(3)), so 4MOST's main survey will not target them. A dedicated 4MOST proposal for them is possible but I found none (UNVERIFIED).

**Euclid's own spectra.** The DR1 spectroscopy paper (arXiv:2611.17960) extracts NISP spectra for objects brighter than H_E = 23.5, over the three deep fields and 1,900 deg2 of the wide survey (snippet). The abstract I opened reports 98.5% agreement with DESI DR1 in the north deep field (opened). The red grism sees H-alpha at z = 0.84 to 1.88 (snippet, arXiv:2405.13491). The design line flux is 2e-16 erg/s/cm2 (snippets disagree on 2e-16 versus 3e-16; I would quote neither). A faint compact pair will often fall below that flux, and two nuclei 1.2 arcsec apart will blend in a slitless spectrum. So a NISP redshift is plausible for the brighter candidates and unlikely for the faintest. I could not find a completeness number at our flux (UNVERIFIED).

**X-ray.** The eROSITA-DE half is Galactic longitude 180 to 360, released on 31 January 2024 (snippet). The pilot box lies in that half by my arithmetic (l about 260 to 275, UNVERIFIED against a map). The catalogue is 50% complete at about 5e-14 erg/s/cm2 in 0.5 to 2 keV (snippet). At z = 1.1 that is roughly 1e44 erg/s (my arithmetic, UNVERIFIED), so only a very luminous AGN would show. Upper limits exist for every position (snippet, arXiv:2401.17305), which is useful: a non-detection is still a number.

**Radio.** VLASS reaches only Dec -40 and north (snippet, arXiv:2303.05141), so the pilot box is outside it. RACS-low covers -90 to +41 and RACS-mid -90 to +49 (snippets). LoTSS is northern, so it does not touch the box (see Round 8). That leaves RACS at about 0.2 to 0.3 mJy rms and 10 to 25 arcsec beam (Round 8 numbers; I did not reopen them).

**What a cross-match shows.** With these beams (eROSITA about 5 arcsec, RACS 10 arcsec or more), a candidate pair at 1.2 arcsec is one source in X-ray and radio. We can say "an AGN is somewhere in this system", not "both nuclei". Only a bright detection helps; a non-detection rules out little.

Use for us: (1) in the pilot box the realistic redshift route is NISP spectra plus photometric redshifts; (2) do not promise DESI confirmation there; (3) report the DESI check only for candidates north of about Dec -20, where it does apply.

- LITERATURE_ROUND_87: Confirming a figure-eight candidate list: DESI covers only Dec above about -20, so the Dec -45 to -55 pilot box has no DESI redshifts; Euclid NISP spectra (H_E < 23.5) and RACS radio are the realistic checks; eRASS1 reaches only about 5e-14 erg/s/cm2.

## Round 88 (21 Dec 2026): how much of my 329 pairs per deg2 is chance projection

Round 60 already covers the COSMOS anchor and the extrapolation, so I only add what is new. Opened pages are abstract level, no full texts.

**1. w(theta) below 2 arcsec.** Morganson and Blandford, "A Measurement of The Faint Source Correlation Function in the GOODS and UDF Survey" (arXiv:0805.4458, abstract page opened). Sources at 25 < V < 29, barely resolved. They report w rising above one on subarcsecond scales, fitted by a power law with index 2.5, against about 0.7 for brighter galaxies. Their catalogues include close pairs and faint detections. They read the signal as giant star-forming regions inside one galaxy. So at the faint end the sub-arcsecond excess is partly clumps in one galaxy, not two galaxies. I did not get an amplitude at 1 arcsec from the page. Snippet only (UNVERIFIED in detail): Colley et al. found an excess of pairs under about 1 arcsec in the HDF; Connolly et al. found w near 0.1 at 1 arcsec for i < 27; Fynbo et al. (astro-ph/0001105) say HST and ground amplitudes differ by up to a factor of 3. I did not find a w(theta) for I_E near 22.7 at 0.3 to 2 arcsec.

**2. Subtracting chance pairs.** Kartaltepe et al. (arXiv:0705.2266, abstract page opened): 1,749 pairs from 106,188 COSMOS galaxies, 5 to 20 kpc, corrected statistically for chance superposition. The page gives no method and no random fraction; that is in the full text, which I did not open. From the snippets in round 60 and my notes: random catalogues with Landy-Szalay, shuffled positions, background annulus, or probabilistic pair counts (Duncan, Mundy). All of these remove chance pairs on average, not per pair. For me that means the n^2 formula is the right zeroth-order subtraction, and the 1 + w factor from round 60 is the correction on top.

**3. Deblending loss below 1 arcsec.** Snippets only, UNVERIFIED unless noted. The search summary of arXiv:2609.16982 (Lai et al., HST EGS, PDF fetch failed, so not read) says blending loses detections at about 0.6 arcsec in F160W and that at 0.3 arcsec the pair is often fitted as one object. DEVILS (arXiv:2504.06613) is said to show a pair deficit near 2 arcsec in COSMOS and to fit a polynomial for the lost area. GAMA (arXiv:1408.1476) is said to lose about 20% of the area within 20 kpc/h to deblending. zCOSMOS (arXiv:1104.5470) is said to limit pairs to about 1 arcsec. No source gave a completeness curve for Euclid VIS.

**What it means for my numbers.** Random expectation 435 per deg2 is an upper bound, since close-in completeness is below one. Against 329 found that implies completeness times (1 + w) near 0.76 if every pair were chance. If w is 0.3 to 1.7 (round 60 range), chance pairs could account for all of the 329 with completeness 0.45 to 0.58. So the pair excess over random is not demonstrated at this stage. The cleaner test is the one in round 60: shuffle positions in my own tiles and compare per separation bin, since the 0.3 to 0.5 arcsec bin (210 pairs) is where chance is smallest and deblending loss largest.

- LITERATURE_ROUND_88: chance pairs at 0.3 to 2 arcsec, sub-arcsecond w(theta), chance-pair subtraction and deblending loss; four abstract pages opened, the rest snippets, no measured w at I_E 22.7 found

## Round 89 (21 Dec 2026): arXiv endorsement for a first-time astro-ph submitter, fallbacks and AI disclosure

Decision 8 asked who can endorse me. Round 61 said a student should not count on automatic endorsement. This round shows that is now certain, not just cautious.

**Endorsement rules.** I opened info.arxiv.org/help/endorsement.html. It says endorsement is needed before a first submission and again for each new category. Automatic endorsement needs an institutional email and a claimed co-authored paper. Otherwise one positive personal endorsement per category is required. I opened the arXiv blog post of 21 Jan 2026 (attention-authors-updated-endorsement-policy). As of that date an institutional email alone no longer counts for new submitters in any category. Automatic endorsement now needs the institutional email and an earlier accepted paper in the same endorsement domain. Everyone else needs a personal endorser from the same domain, and arXiv staff cannot give one. So with no prior arXiv paper, my university email does not help me. I need a person.

**Domains and endorsers.** The help page (opened) says most top-level areas are endorsement domains, and for physics the individual classes are. It does not mention astro-ph, so whether astro-ph.GA and astro-ph.CO share one domain is UNVERIFIED. The page says an endorser needs a number of papers that depends on the area, counting only papers from three months to five years ago, and a positive endorsement of their own. Endorsement is not a review of the science.

**How to ask.** I start a submission and choose the category. arXiv then sends an endorsement link that I forward. The page says to find endorsers through the "Which authors of this paper are endorsers?" link on abstract pages of related papers, and not to mass-mail or repeat requests. I will send a short note with my topic, the abstract, the link, and the paper draft. I will ask one person at a time.

**Fallbacks.** RNAAS does not need arXiv. Round 61 covered the 1,500-word limit and no author charge. Zenodo gives a DOI to a preprint without review. That is from earlier snippets only, because the Zenodo support page timed out and I did not open a current Zenodo page. OSF preprints: not checked, UNVERIFIED. MNRAS Letters and A&A Letters need a significant result, so a null result is a poor fit (round 61). A&A author pages gave 403 again, so the A&A AI rules are UNVERIFIED.

**AI disclosure.**
- arXiv (blog of 31 Jan 2023, opened): an AI tool cannot be an author, significant use must be reported, and I am responsible for all content. That post points to a moderation page for the current wording, which I did not open, so a 2026 change is UNVERIFIED. A search snippet mentions a block on AI-written survey papers in computer science only.
- AAS journals (author-llm-guidelines, opened): I must disclose LLM use at submission in a statement at the end of the article, naming the tool and the purpose. Unsupervised generation of any part, undisclosed AI text or figures, and invented references are prohibited. I assume this covers RNAAS, but I did not see that stated (UNVERIFIED).
- MNRAS: the RAS Editorial Code of January 2026 bars AI authors (snippet only). A third-party summary of OUP says language-only edits need no declaration (snippet only, UNVERIFIED).

**What I do.** Write the AI disclosure statement now. Find one astro-ph endorser, and ask once the note is nearly ready. If none agrees, submit to RNAAS and put the data on Zenodo.

**Report.** Opened: arXiv endorsement help, arXiv blog 21 Jan 2026, arXiv 2023 AI post, AAS author LLM page. Snippet only: MNRAS/RAS/OUP, arXiv survey-paper block. Failed: Zenodo support (timeout), A&A (403), AAS ai-policy URL (404).

- LITERATURE_ROUND_89: arXiv first-time endorsement for astro-ph (decision 8): since 21 Jan 2026 an institutional email alone no longer gives automatic endorsement; personal endorser needed; AAS and arXiv AI-disclosure rules checked.

## Round 90 (21 Dec 2026): Known close pairs as a truth set for MER pair recovery

I looked for real pairs below about 2 arcsec that I could use to test whether MER splits them. I skipped what rounds 1 to 89 already cover (Mezcua 2604.13170, the Discovery Engine A and C papers, the Cosmic Owl). Method: web search snippets, arXiv abstract pages and one HTML full text.

**1. Euclid Q1 sub-arcsec dual and lensed AGN (arXiv:2508.19494).** "Euclid: A machine-learning search for dual and lensed AGN at sub-arcsec separations" runs a CNN on cutouts of about 6000 Q1 quasars. Opened abstract page and opened HTML full text (first 100,000 characters plus the rest of the page). The CNN flags 265 of 5,993 cutouts; after a threshold and a false-positive cut 49 remain, which the text calls about 0.8% of the sample, while the abstract says about 0.25% (the two numbers do not obviously agree; I did not resolve this). The minimum separation is 0.15 arcsec, the quoted candidate scale is about 0.4 arcsec, and the authors expect most pairs above 0.5 arcsec to be stellar contaminants. Candidate separations below 0.5 arcsec are the interesting range for us. Validation was on simulated data, not on a known real set. I found no mention of a public candidate table: UNVERIFIED, and worth an email or a look at the journal supplement.

**2. The MER statement I was after.** In Section 4.4 of the same paper, of 32 visually classed dual candidates (classes 0 and 1), only one third have double entries in the MER catalogue. The authors say MER is not effective for binaries closer than 0.8 arcsec with a flux ratio above 2 (opened HTML). This is the only direct statement on MER recovery of close pairs that I found, and it fits the shuffle result in docs/PAIR_SHUFFLE.md, where the catalogue has far fewer pairs than chance below 0.5 arcsec. Caveat: the sample is 32 objects, quasar pairs, and the rest is my reading (about 21 merged entries is my arithmetic, not a number the paper states).

**3. Q1 lens candidates (arXiv:2503.15324).** Snippet only (search result summary, not opened): 497 lens candidates in 63 deg2, many with Einstein radii below 1 arcsec; the Zenodo record 15025832 stores the MER object id in the object_id field for the discovery-engine subset. So each candidate is tied to one MER row, but I found nothing on whether the lensed images are separate MER sources. Since a lens is tied to one MER id, I would guess the images are mostly merged into one source or one lens galaxy row, but that is UNVERIFIED and I could not check it without the table. This could be tested directly by matching the Zenodo catalogue to MER in a Q1 tile.

**4. External truth set (arXiv:2611.38152).** Cooper, Belokurov and Koposov, "Hunting arcsecond-scale dual and lensed quasars in wide-field surveys". Opened abstract page. 201 main-tier systems with two Gaia detections, including 9 confirmed dual AGN and 26 known lensed quasars, separations 0.177 to 1.498 arcsec, at most 88 expected chance alignments. A search snippet says 44 candidates fall in Euclid DR1, 40 with usable VIS data and 39 clear duals; I could not read the PDF text, so that is snippet only and UNVERIFIED. If it holds, this is the best ready-made list of real pairs at exactly our separation, with VIS cutouts and a MER cross-match to do ourselves.

**What I would do next.** (a) Match the 26 known lensed quasars and 9 duals to DR1 MER and count how many show two rows; (b) ask the authors of 2508.19494 for their 49 candidates; (c) match the Zenodo lens table to Q1 MER. Nothing here confirms a public truth set yet; the three tables above are leads, not verified downloads.

- LITERATURE_ROUND_90: Truth sets for sub-2-arcsec pairs in MER; the Q1 dual/lensed AGN CNN paper (2508.19494) says only about a third of its candidates have two MER entries; lens catalogue ties to MER ids but says nothing on deblending.

## Round 91 (21 Dec 2026): Lenses and lensed quasars as false positives, and the size overlap

**Correction first.** arXiv:2609.36096 (opened abstract page) is Sreejith and Nichol, "Comparing Active Anomaly Detection Frameworks", not a ring search. Its hybrid Protege plus PineForest run on 10,000 Euclid cutouts gave 799 unusual objects, including 29 strong lens systems or candidates (9 with no match in the published Q1 lens catalogues) and 202 visually classed ring galaxies. So one anomaly search found both classes in the same cutouts and sorted them by eye. That is the only paper I found handling both together.

**Size overlap.** Cosmic Owl (arXiv:2506.10058, opened HTML): each ring about 1 arcsec across, the two AGN 1.17 arcsec apart, rings bluer outside and older inside, eyes red from dust. The paper does not discuss lensing as an alternative (opened). For the Infinity galaxy (arXiv:2506.15618) a search snippet gave 10 kpc projected at z=1.14 and a Chandra page gave about 4 arcsec overall; my conversion is about 1.2 arcsec, matching the 1.4 in my notes only roughly. I did not open the paper, so the 1.4 is UNVERIFIED. For lenses, the Q1 Discovery Engine A abstract (arXiv:2503.15324, opened) says Euclid resolves Einstein radii below 1 arcsec in large numbers, and names complete rings and quads. A snippet quotes a typical radius of about 0.4 arcsec in the ECLIPSE papers, UNVERIFIED. I found no median for the Q1 sample. So both known examples at 1 to 1.2 arcsec sit at or above the typical Einstein radius (ring diameter 2 theta_E, so a 0.5 to 1 arcsec radius gives 1 to 2 arcsec across). The ranges overlap at the upper end of lenses.

**Where the classes were already mixed.** The DR1 lens catalogue (arXiv:2611.15883, snippet only this round) has about 20 ring-like objects with empty centres in an appendix, and the authors say they are not artefacts and point to collisional rings. Round 91 could not open the full PDF (over 10 MB), so I have not read the criteria they used.

**Cheap separators, from my own reasoning, not from a paper I opened.**
- A central lens galaxy: a ring or cross made of lensed images has a red early-type galaxy in the middle; a collisional ring has an empty or faint centre and, in a figure-eight, two nuclei inside the rings.
- Colour: lensed images share one colour (same source), while the two rings of an Infinity-type system need not.
- Flux ratio and parity: lensed images of one source are similar in colour and often unequal in flux; two nuclei with equal masses suggest a pair.
- Redshift: a lens has a foreground galaxy at lower z than the arcs. Not available for most objects.

I did not find a published test of these for Euclid ring versus lens, so treat them as hypotheses.

**What I would do.** Add Q1 grade A and B lenses and the 202 rings of 2609.36096 (ask the authors for IDs) as hard negatives; score each figure-eight candidate for a central red galaxy and for equal colour between the lobes; keep dual and lensed quasars (round 90, arXiv:2508.19494) as the same cross-match list.

**Report.** Opened: 2609.36096 abs, 2503.15324 abs, 2506.10058 html. Snippet only: 2506.15618, 2611.15883 (PDF too large), the 0.4 arcsec figure. Not found: Einstein radius median, any ring-versus-lens criteria paper.

- LITERATURE_ROUND_91: False positives for a figure-eight search: lenses and lensed quasars overlap our 1 to 1.5 arcsec size; 2609.36096 is not a ring search; separators are a central lens galaxy, colour, flux ratio, redshift (mostly unverified, no Euclid-specific ring-versus-lens criteria found).

## Round 92 (21 Dec 2026): How many Infinity-like systems should exist, and for how long are they visible

I skipped what rounds 1 and 5 already cover (Lavery, Madore, Appleton, Elagali, Fiacconi, Mapelli). Opened pages: arXiv abstract pages for 2005.11880, 0803.0545, 2603.11575, and the first 100,000 characters of the Cosmic Owl HTML (2506.10058v2). Everything else is snippet only.

**1. Observed density and double rings.**
- Yuan et al. 2020, arXiv:2005.11880 (opened abstract). Ring galaxy R5519 at z = 2.19. The authors conclude that massive collisional rings were about as rare then as now. They give no number density. This contradicts the steep (1+z)^5 trend of Lavery (round 1), so the factor 1 to 45 range from round 5 still stands, with the flat end now better supported by a direct high-z object.
- Vizgan et al., arXiv:2603.11575 (opened abstract page, z = 4.01 ring): the abstract page has no rates or counts. The statement that Yuan and Elagali favour a flat rate while Smirnov and Reshetnikov (2209.06875) expect growth is from a search snippet only.
- I found no HST or JWST paper that counts double-ring systems at z about 1. The Cosmic Owl text (opened) says rings are about 0.01% of local galaxies and that two comparable galaxies ringing at once is unusual. It gives no counts. So the twin share is only the two known objects (Owl, Infinity) against a few hundred known rings. A share near 1% is my guess, UNVERIFIED.

**2. Ring visibility time.**
- The Owl text (opened) says rings dissipate within a few hundred Myr (simulations, reference without id). Elagali 2018 (1807.08251) gives about 700 Myr in EAGLE (round 5, partial read).
- D'Onghia, Mapelli and Moore, arXiv:0803.0545 (opened abstract): ring formation rate traces the cosmic merger rate, merger rate about 10 times lower today than at z = 2. No ring lifetime or ring fraction of mergers in the abstract. The "1 in 5000 collisions" figure remains from Appleton (round 1, NED review).
- Both rings visible at once is a shorter window. The Owl is about 38 Myr after impact (opened), Arp 147 about 50 Myr (opened, citing 1105.4423). I found no simulation giving a two-ring visibility time. I will use 20 to 100 Myr, as in round 5.

**3. Expected number in Euclid Wide.** Search found no paper that forecasts this (snippet only). My own arithmetic: Q1 has 7 collisional rings in 63 deg2 (Sreejith and Nichol, round 1), about 0.11 per deg2 of any redshift. If 1% are twin-like and half are found, I expect about 0.0006 per deg2, or about 1 in the DR1 Wide area of 1,900 deg2. At 10% it is about 10. My limit of 0.05 per deg2 corresponds to a twin share of about 45%, so it constrains nothing. The Q1 area cannot test any model here.

**What I do.** Write the limit as "consistent with a rare event". Quote a range of 0.3 to 10 expected systems in DR1 Wide, marked as my estimate. Do not claim a rate constraint. If a reviewer asks, the answer is that nobody has published a forecast.

**Report.** Opened: 2005.11880, 0803.0545, 2603.11575 (abstract pages), 2506.10058v2 (first 100,000 characters). Snippet only: rate evolution debate, Q1 ring counts. Not found: ring fraction at z about 1 from HST or JWST, double-ring counts, two-ring visibility simulation, Euclid forecast.

- LITERATURE_ROUND_92: formation rate and visibility time of collisional rings; no published Euclid-wide forecast for Infinity-like systems; observed ring rate at z about 1 to 2 looks flat (Yuan 2005.11880), so my limit of 0.05 per deg2 is far above any plausible expectation

## Round 93 (21 Dec 2026): Documented known issues of DR1 and Q1 MER that matter for a close-pair search

Earlier rounds covered the spurious-flag threshold , the PSF over-fit caveat and the deblending setup on deep tiles. This round reads the DR1 Explanatory Supplement itself. I opened the index of Chapter 15 (known issues, 15.2, and MER release notes, 15.3) and then sections 15.2.5, 15.3.2, 15.3.3, 15.3.4, 15.3.7 and 15.3.8 on euclid.esac.esa.int/dr/dr1/expsup. Page text came through a summarising fetch tool, so I paraphrase and quote nothing.

**1. Duplicates in tile overlaps (15.3.7, opened).** Tile membership is decided with the position of the parent pixel cluster, not the object itself, so one source near a tile border can be kept in both tiles. The page sorts duplicates by DEBLENDED_FLAG (0 in both, 1 in both, mixed). A DR2 fix is proposed for those deblended in at least one tile; the undeblended case has no fix yet. The rate is given as about 1e-5 of all DR1 sources. For us this matters twice: a duplicate is a zero-separation pair, and it could also sit at a tile border next to a real neighbour. I should drop rows with separation below about 0.1 arcsec between different tiles before counting pairs.

**2. T-PHOT bugs (15.3.2, opened).** Two bugs, a wrong-direction position correction in PSF fitting and flipped array orientation in PSF homogenisation. The page says the effect is small for galaxies and significant for point-like sources, and that fixing them improved the VIS PSF-fit fluxes. It names no columns and I could not tell whether the DR1 catalogue carries the fix (UNVERIFIED). So flux_vis_psf of a bright compact nucleus is the least safe number to rely on.

**3. Faint NIR sources (15.3.8, opened).** T-PHOT uncertainties are underestimated, so SNR flattens near 3 to 5 at the faint end. Only 27% of those sources carry SPURIOUS_FLAG or FLAG_Y. The page gives no magnitude limit and no cut. A second faint-end source of false companions, to be checked against the NIR-only fraction in my pair list.

**4. Missing-band fits and PSF choice (15.3.3 and 15.3.4, opened).** In tiles without full band coverage, Sersic fluxes can just repeat the input guess instead of NaN; a script is available from the helpdesk. Some sources also got a wrong broad PSF, which only adds noise to aperture photometry. Both mainly hit partly covered tiles, so I would exclude those from the clean sample.

**5. Search snippets, not opened.** The OU-MER DR1 paper (arXiv:2611.17832) says a detailed issue list is in the Explanatory Supplement. The NIR paper (2611.16119) reports a persistence-related astrometry problem over about 3% of the area at 30 mas and 0.3% at 60 mas, uncorrected until DR2. The IRSA MER notebook suggests a spurious cut of 0.7 instead of 0.5, as an advice not an erratum.

**6. Not found.** The IRSA known-issues page (snippet only, not opened) lists missing catalogues and interface bugs and nothing on MER. 15.2.5 only points to 15.3. I found nothing on bright-star masks, VIS cosmic-ray or ghost artefacts, or astrometric offsets between tile overlaps. All UNVERIFIED as documented issues.

**Report.** Opened: Ch15 index and six subsections. Snippet only: arXiv papers, IRSA pages. Next step: apply the duplicate cut and test the faint NIR fraction.

- LITERATURE_ROUND_93: DR1 MER known issues for a close-pair search: tile-overlap duplicates (about 1e-5 of sources), T-PHOT point-source bugs, flat SNR at the faint NIR end, spurious flag 0.5 vs 0.7, IRSA known-issues page lists no MER problems; explanatory-supplement pages opened.

## Round 94 (21 Dec 2026): literature support for the planned Gaia pair completeness test of MER

Rounds 47, 69 and 74 already cover Fabricius (arXiv:2012.06242) and Shen (arXiv:2208.04979), both opened as full text, and the Cooper et al. dual-quasar list (arXiv:2611.38152). I do not repeat those numbers. Here I only add what is new. Two standard searches and three abstract pages; no PDFs.

**1. Gaia completeness (snippet only unless stated).**
- A search snippet quoting Fabricius via arXiv:2511.07554 says completeness drops below about 1.5 arcsec, about 80% at 0.7 arcsec, almost nothing below 0.4 arcsec, and 50% incompleteness at 0.5 arcsec against the Washington Double Star Catalog. This matches round 69, so it is confirmation, not news. Not opened.
- arXiv:2012.02061 (EDR3 nearby-star catalogue) estimates the minimum resolvable separation against magnitude difference from the 99.5th percentile of separations (snippet only). That is a second, empirical resolution curve I could compare with the Shen table. Not opened.
- arXiv:2504.06415 says the Shen functions still hold for DR3 (snippet only; the plan already cites it).
- I found no DR3-specific measurement newer than Shen and Fabricius. UNVERIFIED that none exists.

**2. Star versus galaxy contamination.**
- Search found nothing that addresses MER treating stars and galaxies in one catalogue for pair work. My own point stands: at G above 20 a Gaia pair can include compact galaxies or quasars, and quasar pairs are physical objects, not a clean star control. Bright-star masks are covered in rounds 78 and in arXiv:2503.15305 and 2611.16602.
- arXiv:2405.03457 (Kovaleva, opened abstract) is about Gaia wide binaries and is not useful here. I only note it so I do not open it again.

**3. Gaia pairs used to test another survey.**
- I found no paper that tests DES, HSC or LSST deblending against Gaia pairs. Two searches returned only Gaia pair-completeness papers and lens searches (snippet only). UNVERIFIED that none exists.
- The closest items are lens searches. Lemon et al., arXiv:1709.08976 (opened abstract): of 49 known lensed quasars below 2 arcsec in the SDSS footprint, Gaia DR1 showed multiple components for 8 and a single source for 41. They use the single detections against ground-based flux and position as a blending signal. This is the reverse of my test, since Gaia is the one failing to split.
- The DES paper arXiv:1711.03971 (opened abstract) is a WISE plus Gaia search. The abstract says nothing on how DES or Gaia resolve multiplets. A search snippet claims it found Gaia deblending behaves erratically with separation and flux ratio; I could not confirm that on the abstract page. UNVERIFIED.

**What I do with it.** The headline completeness stays on the 1.0 to 2.0 arcsec bins. Because Gaia sometimes returns a single source for a real pair, a Gaia-resolved pair is a biased subsample, as the plan already says. I will add one line to the plan that the lens literature shows the same erratic Gaia behaviour below 2 arcsec, so I treat 0.5 to 1.0 as an upper bound only.

**Report.** Opened: abstract pages of 1711.03971, 1709.08976, 2405.03457. Snippet only: 2511.07554, 2012.02061, 2504.06415 and everything in point 1. Not found: DR3 completeness newer than Shen, MER stellar-contamination study, any Gaia-based deblending test of DES, HSC or LSST.

- LITERATURE_ROUND_94: support for the Gaia pair test of MER: Gaia resolution limits confirmed at snippet level only; Gaia/WISE lens papers show Gaia single-versus-multiple detection is erratic below 2 arcsec; I found no paper that tests another survey's deblending against Gaia pairs

## Round 95 (22 Dec 2026): Can public simulations measure MER pair completeness without my own injections?

I wanted to know if someone has already run MER on simulated Euclid images and published how well close pairs are recovered. Short answer: I found no such curve, and I could not confirm that the simulated images are public. Earlier rounds only noted that MER deblending was tuned on True Universe (round 4 area); this round checks what is actually usable.

**1. Flagship mock catalogue (Euclid V, arXiv:2405.13495).** Search snippet only (the PDF was too large to open). The snippets say the catalogue is public through CosmoHub, covers one octant out to z = 3, holds about 3.4 billion galaxies and about 400 properties. I did not confirm that it carries per-galaxy shapes good enough for a figure-eight, and it is a catalogue, not images (the image part is my reading of the snippets, UNVERIFIED). Usable at most for the number density and size distribution of ordinary pairs.

**2. True Universe and MER (Q1 MER paper, arXiv:2503.15305).** Opened the arXiv HTML, all but the last 7,000 characters. True Universe is called a pre-launch simulation (Serrano et al. 2024, no id found). The deblender scale and convergence parameters were chosen by minimising over- and under-deblended sources against a segmentation map built from the True Universe catalogue. The text gives no completeness or purity by separation or blend type. Its only True Universe numbers are for the spurious classifier (about 90% of spurious found, 0.13% of real flagged at threshold 50%). The text says nothing about public release. The Q1 data-product pages I found (search snippets) list no simulated images, so I treat the True Universe images as not public. UNVERIFIED.

**3. Other MER-on-simulation results.** Snippets only. The DR1 MER paper (arXiv:2611.17832, PDF would not decode) is reported to say deblending is over-aggressive in Wide and under-aggressive in Deep. The DR1 photometry validation (arXiv:2611.16825) reports about 40% DEBLENDED_FLAG=1 among matched deep galaxies. A 2016 conference slide deck (Roscani, indico.ijclab.in2p3.fr) describes pair grids on MER simulations; I could not see its numbers. A HST mock study (arXiv:2609.16982) says deblending often fails near 0.3 arcsec. None is a Wide MER pair completeness curve.

**4. Image simulations for my own injection.** I did not find a public Euclid-like image set with MER processing. Nothing about SkyLens or Flagship VIS stamps was confirmed. So the injection into real Q1 or DR1 tiles stays the plan; BlendingToolKit and GalSim (round 4) remain the tools.

**What I do.** State that MER pair completeness has no published separation curve and that I measure it myself with injections into real tiles. Ask the helpdesk or a Euclid author whether the True Universe MER outputs are available.

**Report.** Opened: Q1 MER HTML (arXiv:2503.15305), arXiv abstract page of the same paper. Not opened: 2405.13495 (too large), 2611.17832 (PDF unreadable). Snippet only: everything on Flagship, DR1 deblending, Roscani slides. Not found: public True Universe images, MER completeness versus separation.

- LITERATURE_ROUND_95: public simulated Euclid data for MER pair completeness: the Flagship mock catalogue is public (CosmoHub, catalogue only, no images), the True Universe images used to tune MER deblending are not confirmed public, no published MER completeness versus separation for pairs found

## Round 96 (22 Dec 2026): Euclid DR1 science papers from the first weeks that could matter for a figure-eight search

Earlier rounds covered DR1 MER issues, the lens catalogue appendix with about 20 ring-like objects (arXiv:2611.15883, round 91) and Q1 morphology. I did not repeat those. Method: an arXiv abstract search for DR1 with morphology, merger, ring, anomaly and AGN terms, then abstract pages. "Opened" means I fetched the abstract page through a summarising reader, so the wording is second hand. "Snippet" means a search summary only.

**1. What I found for each topic.**
- Morphology, Galaxy Zoo, Zoobot (DR1): nothing. A title search and an abstract search returned no such paper. The only Zoobot catalogue is the Q1 one (arXiv:2503.15310, snippet), which has merger and tidal-feature columns but covers Q1 only. One older Euclid paper says Zoobot should improve for DR1 (snippet). UNVERIFIED that none exists, since the listing was cut off after about 29 results.
- Mergers, pair counts, rings (DR1): nothing new. A second abstract-field query with merger and ring terms gave zero results (opened). Only the Q1 merger and AGN paper turned up (snippet).
- Anomaly or rare-object searches (DR1): none found.
- Dual AGN (DR1): none found. 2611.29615 includes 334 Euclid DR1 AGN, but it is a little-red-dot Halpha paper. I opened the abstract page. It does not say how they were selected or what area they cover.

**2. What does exist: lens papers.**
- 2611.31231, ECLIPSE catalogue with more than 15,000 candidates, about 1,900 deg2 (opened). The page does not say whether the table is public.
- 2611.15877, redshifts and properties of 9,538 lenses (opened). No area, no public statement.
- 2612.10219, 4,432 faint candidates from 320.7 million MER detections (opened). No area, no public statement.
- 2611.20166, 84 double-source-plane candidates (snippet only).
- 2611.17420, 11,256 grade A or B lenses from about 67 million cutouts (snippet only).
- None of these says anything about the RA 40 to 60, Dec -45 to -55 region. A 1,900 deg2 catalogue probably includes it, but I could not confirm that. UNVERIFIED.

**3. What this means for me.** The ECLIPSE and 4,432-candidate lists are the only DR1 tables where a figure-eight could sit as a false positive. A cross-match would need the tables, and I could not confirm any of them is public. The 20 ring-like objects from round 91 stay my only DR1 ring evidence. I will not claim novelty over DR1 morphology work, because I only know that I found none, not that none exists.

**Report.** Opened: 2611.31231, 2611.15877, 2611.29615, 2612.10219, two arXiv search pages. Snippet only: 2503.15310, 2611.20166, 2611.17420. Not found: any DR1 morphology, merger, ring, anomaly or dual-AGN paper.

- LITERATURE_ROUND_96: first weeks of Euclid DR1 papers: no DR1 morphology, merger, pair-count, ring, anomaly or dual-AGN catalogue found; only lens catalogues (ECLIPSE 2611.31231 over 1,900 deg2, 4,432-candidate 2612.10219), none confirmed public; Q1 Zoobot catalogue remains the only public morphology table

## Round 97 (22 Dec 2026): how often a deblender splits one galaxy at 0.3 to 2 arcsec

I searched for published rates of over-deblending in space-based imaging (HST, JWST, Euclid), comparisons of SExtractor, SEP, Photutils and ASTErIsM, and Euclid Q1 or DR1 comparisons of MER detections with COSMOS HST or JWST catalogues for close pairs. Short answer: I found no paper that gives a split rate as a function of separation in the 0.3 to 2 arcsec range. "Opened" means I read the page through a summarising reader, so the wording is second hand. "Snippet" means only a search summary.

**Euclid, opened**
- 2611.17832 (DR1 MER paper), section 6.1, tile 102020534 in EDF-S: of 114,810 wide objects, 96,704 (about 84%) have a deep counterpart within 0.3 arcsec; about 16% do not. The authors state over-deblending in the wide data and under-deblending in the deep data. They list S/N differences, diffraction spikes and diffuse NIR features as causes. Separate tuning for wide and deep is planned for DR2. No separation-resolved split rate.
- 2611.16825 (DR1 photometry validation on COSMOS), sections 5.3 and 6.4: about 40% of matched spec-z galaxies carry the deblended flag in the deep catalogue, about 20% for photo-z. Fewer deep than wide spec-z matches (8,631 against 9,081) is blamed on a suboptimal deep deblending set-up. A reprocessing with another configuration fixed the one example they show. Cross-match radius was 0.1 arcsec. They give no close-pair counts and no HST or JWST deblending numbers. I read only the first 200,000 characters of a roughly 220,000 character page.

**Euclid, snippet only**
- 2503.15305 (Q1 MER): ASTErIsM deblending, tuned on the True Universe simulation by counting over- and under-deblended sources. Spirals named as a failure case. I saw no numbers. UNVERIFIED.
- 2604.03182 (DeepDISC on Q1): JWST EDF-N catalogue as reference, about 90% purity. UNVERIFIED for anything about pairs.

**Other, snippet only (all UNVERIFIED)**
- 2404.10847 (S-PLUS Fornax): SExtractor over-deblends large star-forming galaxies; ground-based, no headline rate.
- 1505.01160 (UVUDF, HST): one threshold set cannot serve both small and large galaxies; only 90 galaxies were merged back after wrong splits.
- 1906.04751: changing the deblending parameter affected under 5% of sources in a clump study.
- 1905.01324: in a simulated HST-like test, SExtractor split into more than two objects in 3% of blended systems.
- 2503.16680: COSMOS ground-versus-HST unrecognised blends, the opposite error (under-deblending).

**What this means for me.** Nothing here tells me how often a MER object near the figure-eight scale is really two catalogue entries. The DR1 papers say the wide catalogue over-deblends, which supports treating split pairs as a likely false-positive source. The next useful step would be the full text of 2611.17832 section 6.1 and the COSMOS-Web side. I did not search for Roman or Photutils-specific papers beyond one query, which returned nothing.

- LITERATURE_ROUND_97: no paper found that measures catalogue splitting of one galaxy into two sources at 0.3-2 arcsec; closest are Euclid DR1 MER vs COSMOS (2611.17832, 2611.16825: over-deblending in wide, under-deblending in deep, about 40% of spec-z matches flagged deblended in deep) and SExtractor over-deblending notes (2404.10847, 1505.01160)

## Round 98 (22 Dec 2026): number densities of collisional ring galaxies

I looked for observed and simulated densities of Cartwheel-like collisional rings, per deg2 or per Mpc3, and for redshift evolution. "Opened" means I read the page through a summarising reader, so the wording is second hand. I found no Horizon-AGN or IllustrisTNG collisional-ring density and no head-on collision rate from any of the three simulations. The TNG50 paper I saw (2511.03127) is about polar rings, not collisional ones.

**Opened**
- astro-ph/0405128 (Lavery et al. 2004, HST WFPC2 archive): 25 collisional ring candidates in 162 fields, 7.31e-5 sr, so about 0.24 deg2. My arithmetic gives about 104 per deg2. Redshift range 0.1 to 1. Local density adopted 4.3e-6 h^3 Mpc^-3 (a 20% cut from Few and Madore 1986), possibly a third of that after reclassification. Evolution (1+z)^m with m = 5.2 +/- 0.7, up to 7.9 after completeness corrections. The most distant bin looks incomplete.
- 1807.08251 (Elagali et al. 2018, EAGLE Ref-L100N1504, 100 Mpc box): 55 ring galaxies, 46 from interactions, 7 at z = 0. Density agrees broadly with Lavery's 4.3e-6 Mpc^-3, with a moderate mismatch near z of 0.7 to 0.9. Rings are biased tracers of mergers, with a bias independent of redshift. The exact density table was not in the part I read. I did not read the last 20,000 characters.
- 2209.06875 (Smirnov and Reshetnikov 2022, SDSS luminosity functions): density rises as (1+z)^m with m of about 5 or more up to z of 1. The abstract has no absolute density.
- 2201.01430: only qualitative, expects more rings at high redshift. No densities.
- 0902.4629 (Madore et al. 2009): 127 collisional rings, mostly from the Southern Arp-Madore atlas. No density.
- 2609.36096 (Euclid Q1, abstract only): 202 visually classified rings among 10,000 images. A search snippet said 12 collisional, another place said 52. I could not settle which. Q1 area not stated there. UNVERIFIED.

**Snippet only (UNVERIFIED):** 2603.11575 (JWST clumpy ring at z = 4.01).

**Prior for 120 deg2.** This is my own rough arithmetic. Comoving volume out to z = 1 for 120 deg2 is about 4e8 Mpc3. At a local 1.5e-6 Mpc-3 with no evolution that is about 600 rings, and evolution would raise it. Lavery's HST density scaled up would give about 12,000, but Euclid VIS is shallower and has a different selection. If Q1 is about 63 deg2 (my assumption), 202 rings would scale to roughly 400 per 120 deg2, and 12 to 52 collisional ones to roughly 25 to 100. I would plan for tens to a few hundred collisional rings, with about a thousand as an upper bound.

- LITERATURE_ROUND_98: no catalogue gives a Euclid-depth ring density; best anchors are Lavery 2004 (astro-ph/0405128: 25 HST candidates, about 104 per deg2, local 4.3e-6 h^3 Mpc^-3, (1+z)^5.2), EAGLE (1807.08251: 55 rings in 100 Mpc box, matches Lavery), Euclid Q1 (2609.36096: 202 rings, collisional count unclear); my prior for 120 deg2 is tens to a few hundred collisional rings, up to about a thousand if shallow detection is generous

## Round 99 (22 Dec 2026): ring and merger contamination in lens searches

I looked for how lens-finding papers describe false positives from rings, mergers, polar rings and close pairs, how many Euclid Q1 candidates were thrown out as rings or mergers, and whether any lens catalogue has a figure-eight or double-nucleus class. "Opened" means I read the abstract page through a summarising reader. Everything else comes from search snippets and is UNVERIFIED. Short answer: I found no rejection fraction for rings or mergers in Euclid, and no catalogue with figure-eight or double-nucleus morphology.

**Opened (abstract only)**
- 2503.15326 (Euclid Q1, Zoobot search): top 1000 ranked objects hold 122 grade A and 41 grade B. The deeper search gave 250 A and 247 B. Nothing on rings or mergers in the abstract.
- 2611.06667 (Euclid Q1, Space Warps): purity 41% before researcher inspection, completeness 79% for grades A+B, projected about 12,500 lenses in DR1. So roughly 59% of volunteer-passed candidates were rejected, but the abstract does not split them by type.
- 2604.21977 (AstroVink): abstract says retraining used negatives that other classifiers flagged and inspectors rejected. No ring or merger numbers there.

**Snippet only (UNVERIFIED)**
- 2508.14624 (Euclid Q1 overview): the most common false positive is chance alignment of elongated galaxies near ellipticals. Spirals and rings are said to be less prevalent than for earlier networks. About 500 high-quality candidates. The PDF was too large to open.
- 2604.21977 body: negative test set reportedly has about 60 rings and 250 mergers. I could not confirm this in the text.
- 2604.06648 (AgileLens): residual false positives include spikes, barred spirals, galaxies with companions, and some tidal or merger cases in the top 4000.
- 2110.11972 (UNIONS): visual inspection produced catalogues of 361 rings, 238 mergers, 950 spirals as negatives.
- 2109.00014 (Rojas et al., DES): 539 ring galaxy candidates published as a false-positive training set.
- 2503.08041 (AGEL DR2): six false positives, sorted into rings, red star on blue galaxy, and red galaxy beside blue blobs.
- 1808.04838 (STRIDES): a "galaxy pair or merging/irregular" false-positive class for quasar doubles. This is the closest thing to a double-nucleus category.

**Figure-eight and double nucleus.** Searches with those terms returned nothing that uses them as a class. Polar rings and close pairs were not found as named contaminant classes either, only as part of general merger wording. For my detector this means I cannot borrow a rejection rate. A figure-eight finder will probably overlap with the "merging/irregular" and "pair" rejects, and I would have to count those in the Euclid grading tables myself.

- LITERATURE_ROUND_99: no lens paper reports a count of figure-eight, double-nucleus or ring candidates rejected; Euclid Q1 numbers exist only for the whole funnel (about 7500 graded, 497 high-grade, purity 41% before expert inspection; 2611.06667, 2503.15326); rings and mergers are named as known contaminants and kept as negatives (UNIONS 2110.11972: 361 rings, 238 mergers), no lens catalogue lists figure-eight or double-nucleus as a class

## Round 100 (22 Dec 2026): chance projection and deblender splits in close-pair studies

I looked for how published pair studies handle chance projection and blending at small separations, and whether a Euclid pair-fraction paper exists. "Opened" means I read the page through a summarising reader. Everything else is from search snippets and is UNVERIFIED. Short answer: the chance-projection part is well covered, the deblender part is not.

**Opened**
- 0705.2266 (Kartaltepe, COSMOS): pairs 5-20 kpc. Ten random catalogues keep the observed redshift distribution, same |dz| <= 0.05 search. Pair fraction = (total - random) / sample. Random share about 20-37% by my reading of their table (text says 15%). They drop pairs below 5 kpc because ACS cannot separate structure inside one galaxy from a real pair. Blended ground-based pairs were found in ACS, visually cleaned, and recovery is about 90% (80-95%), handled by the matched random sample, not a separate factor.
- 2407.09472 (Duan, JWST, z 4.5-11.5): weights each pair by redshift overlap, N_z = integral of 2P1P2/(P1+P2). Range 20-50 kpc. Below 10 kpc clumps look like pairs. Completeness is calibrated by dropping 10-90% of galaxies in CANDELS and fitting a linear correction. Blending is not treated explicitly.
- 2511.02970 and 2503.15317 (Euclid Q1): abstracts only. Radio-merger host fractions and a CNN merger fraction. Neither is a pair fraction. I found no Euclid Q1 or DR1 pair-fraction paper.

**Snippet only (UNVERIFIED)**
- 1109.2895 (massive galaxies, 0<z<3): Monte Carlo over 500 realisations, about half of observed pairs are chance projections.
- 1112.3764: Monte Carlo reshuffle of COSMOS positions, or a photo-z overlap criterion.
- 1909.00967: background density subtracted from companion counts, PSF subtraction near bright sources.
- 2405.14980 (COSMOS-Web): probabilistic pair counting against chance superposition.

**Recipe for my numbers**
1. Chance share at each separation bin is shuffled/observed = 1/E, with E the observed/shuffled ratio, and 100% for E at or below 1. At 1.5x that is 67%, at 1.83x it is 55%, at 1.92x it is 52%. The excess 1 - 1/E (33% at 1.5x, 45% to 48% at 1.83x to 1.92x) is what clustering, deblender splits and real pairs share; part of it is physical clustering, so the chance share is the shuffle estimate with no clustering. The chance pairs being just over half at 1 to 2 arcsec is in line with the roughly half found in 1109.2895. I corrected this item on 22 Dec after a script check; it first said 1 - 1/E was the chance share.
2. Physical excess N_phys = N_obs - N_shuf, counted per bin. Use a shuffle that matches magnitude and, if I have it, redshift or colour, as in 0705.2266.
3. Below 0.5 arcsec the deficit is the deblender. Estimate completeness C(theta) by injecting fake companions of the right flux ratio and measuring recovery. Then N_phys = N_obs/C - N_shuf. The shuffle itself is only free of this loss if shuffled positions skip the deblender, so I need to check which case I have.
4. Where C is below about 0.5, cut and say so, as Kartaltepe did at 5 kpc. Over 1-2 arcsec the loss should be small, so the excess there is the safest number.
5. A split galaxy adds false pairs at small theta with matched colours. Colour or photo-z agreement cannot rule these out. Visual or morphology checks on a sample would.

- LITERATURE_ROUND_100: no paper found that corrects a pair excess below ~3 arcsec for deblender splits at VIS-like resolution, and no Euclid Q1/DR1 pair-fraction paper found; the usable recipe is the standard one (Kartaltepe 0705.2266, Duan 2407.09472): observed minus random from a redshift-matched shuffle, with a hard minimum separation where the deblender fails (5 kpc there), plus an injection-recovery completeness curve that I would have to build myself

## Round 101 (22 Dec 2026): MER detection and deblending settings, Euclid Q1 and DR1

I read the full text of both papers (pdftotext on the PDFs): Q1 MER 2503.15305 and DR1 MER 2611.17832 (v3, 20 Nov 2026). I did not open the ESA or IRSA DR1 data-product pages, so anything from them is UNVERIFIED. Section numbers for Q1 beyond 4.2 and 4.3 are from my earlier notes.

**Detection settings (SourceExtractor++, Table 1 in both papers, DR1 Sect. 2.3, Q1 Sect. 4.2)**
- VIS: segmentation filter Gaussian FWHM 2.4 pix, detection threshold S/N 0.9 per pixel, minimum area 10 pix, core threshold 1.3, core minimum area 10 pix.
- NIR: filter FWHM 5.0 pix, threshold 0.4, minimum area 10 pix, core threshold 0.55, core minimum area 10 pix.
- The core threshold is a second cut that rejects false detections around big galaxies. Q1 says the parameters were calibrated on simulations for a false-detection rate below 1%.
- DR1 states the same parameters are used for wide and deep.

**Detection bands**
- VIS detection is on the IE mosaic. NIR detection is on a weighted sum of YE, JE and HE (Q1 Sect. 4.2). Detection is done independently in VIS and NIR. NIR-only objects are those whose NIR position falls on VIS segmentation value 0. Their pixels are added without overwriting VIS pixels, and any left with fewer than 10 pix are dropped (Q1 Sect. 4.3). Euclid bands only, no EXT bands.

**Deblending**
- ASTErIsM: DBSCAN finds sources, a modified DENCLUE (kernel density replaced by image convolution) splits blends (Q1 Sect. 4.3).
- Two tuned parameters: the typical scale of sources blended in a cluster, and the convergence criterion for the local maximum. They were tuned on True Universe by minimising over- plus under-deblended counts. No numeric values given in either paper. No contrast or merging criterion is stated.
- DR1 Sect. 6.1: wide looks over-deblended, deep under-deblended, and the same parameters are used for both. A smaller "deblender scale factor" was tried (Fig. 14) and sometimes over-deblends. Optimisation for DR2 is called active research.

**Total and PSF flux**
- FLUX_DETECTION_TOTAL is the Kron elliptical-aperture flux on the detection image (IE, or the NIR stack for NIR-only sources). R_Kron = max(7a, flux-weighted radius), summed over about 6a, final area 2.5 R_Kron. DR1 Sect. 5 says it does not depend on the PSF model or its normalisation.
- The VIS PSF-fit flux comes from T-PHOT, VIS only (Q1 photometry section). In DR1 Sect. 5, eq. 3, it is divided by the IE PSF normalisation S, which has median 0.957-0.961 in the two tiles of Table 4. So flux_vis_psf is normalisation-dependent and flux_detection_total is not.

**Minimum separation**
- None stated. The only separation number is for PSF stamps (Q1): catalogue separations can be under 3 arcsec, so stamps are made in three passes and more than 80% of sources get their own stamp.

**Not found**: numeric DENCLUE scale, contrast criterion, completeness against separation or flux ratio, and anything from the ESA/IRSA pages.

- LITERATURE_ROUND_101: SE++ detection settings are published (Table 1 in both Q1 and DR1: VIS threshold 0.9, min area 10 pix, core 1.3; NIR 0.4, 10 pix, core 0.55), but the ASTErIsM/DENCLUE deblending scale and convergence values, any contrast criterion and any minimum separation are NOT stated in either paper; I would have to measure the splitting limit myself

## Round 102 (22 Dec 2026): Prior for physical pairs and double nuclei at 3-15 kpc

I opened the arXiv abstract of Kartaltepe 0705.2266, the HTML of Duan 2407.09472 (first 100k characters only), the HTML of Li 2405.14980 (first 100k characters) and the HTML of the Horizon-AGN paper 2605.12599. I did not read the DEVILS paper 2504.06613, the TNG mock paper 2211.09677, or anything on EAGLE; all of that is UNVERIFIED. I found no paper that quotes pairs per deg2 for 3-15 kpc.

**What the papers say**
- Kartaltepe 0705.2266: 5-20 kpc, 0.1 < z < 1.2, 106,188 galaxies brighter than M_V = -19.8, 1,749 pairs, chance-corrected pair fraction rises as (1+z)^3.1 +/- 0.1. The absolute fraction is not in the abstract (UNVERIFIED, I did not read the table).
- Duan 2407.09472: z = 4.5-11.5, 20-50 kpc only, mean f_p 0.17 +/- 0.05. They state results stay consistent with a 5 kpc lower limit (Fig. 5a, no numbers). They avoid below 10 kpc because clumps mimic pairs and the 0.031 arcsec pixels are too coarse. Not usable below 10 kpc, and wrong redshift.
- Li 2405.14980 (COSMOS-Web, X-ray AGN, under 15 kpc): 571 AGN, 89 projected pairs, 59 dual and 30 offset candidates. Probabilistic counting leaves about 38 genuine pairs (28 dual, 10 offset), which is about 43% of the projected pairs, so about 57% are chance. Pair fraction 4.5% at z 0.5. Duals extend to about 2 kpc with no pile-up below 2 kpc. Horizon-AGN is about 2 times low at z < 1.5. Dividing 38 by roughly 0.26 deg2 gives about 150 per deg2; that is my arithmetic and it is for AGN only.
- Horizon-AGN 2605.12599: 5 kpc lower limit to avoid internal substructure; it does not analyse 5-10 kpc and gives no pair fractions in text (Fig. 3 only).

**Scaling with separation inside 10 kpc**
No paper I opened gives a slope. My own reasoning: chance pairs grow as r^2 in cumulative counts, while the physical excess from a correlation function with slope near -1.8 grows only about r^0.2, so the excess is nearly flat in cumulative terms. That would be UNVERIFIED and likely too shallow at small r. Li sees a flat per-kpc distribution for duals between 2 and 15 kpc, which is consistent with a shallow rise, but that includes chance pairs.

**Rough prior (my arithmetic, UNVERIFIED)**
About 5e4 galaxies per deg2 at this luminosity (106,188 over about 2 deg2). With a fraction of 2-6% in 5-20 kpc pairs and about half of that in 3-15 kpc, I get roughly 400-2000 physical pairs per deg2. For double nuclei in one system, I have no number.

- LITERATURE_ROUND_102: no paper gives pairs per deg2 at 3-15 kpc for z 0.5-1.5; my arithmetic prior from Kartaltepe-type pair fractions (a few percent at 5-20 kpc) is roughly 400-2000 physical pairs per deg2 (UNVERIFIED, my own estimate), with Li COSMOS-Web 2405.14980 giving only about 6.6% of X-ray AGN with a genuine companion under 15 kpc and Horizon-AGN a factor 2 low at z<1.5; pair counts below 10 kpc are flat to rising only slowly in separation, no published slope

## Round 103 (22 Dec 2026): Euclid astrometry and VIS-NISP matching of a 1-2 arcsec pair

I read the local text of the DR1 MER paper (2611.17832), the arXiv HTML of the Q1 MER paper (2503.15305), the Q1 VIS paper (2503.15303) and the DR1 NISP astrometric calibration paper (2611.16486). I did not open the Q1 NISP paper or the Euclid Early Release Observations astrometry papers. A web search summary quoted ERO numbers (VIS 6 mas internal, 8 mas external; NISP 15 and 10 mas), which is UNVERIFIED.

**Absolute accuracy against Gaia**
- Q1 VIS (2503.15303, Sect. 4.5, Fig. 12): residuals of about 5.5 mas in RA and 5.7 mas in Dec (text), 5.7 and 6.0 mas (caption); 709 sources. Sect. 7.3, Fig. 19: scatter 7 mas in RA and 8 mas in Dec, with a small curl pattern from an outdated distortion matrix. Internal registration across exposures is much better than 1 mas.
- Q1 MER (2503.15305, Sect. 9.1): tile offsets under 10 mas in both axes for filling factor above 0.5; EDF-S mean 3.4 mas (RA) and -0.3 mas (Dec), RMS 2.2 and 5.6 mas. Sect. 8.4 uses a 0.3 arcsec Gaia match radius.
- DR1 MER (2611.17832, Sect. 3.1, Fig. 5): offsets below 10 mas for filling factor above 0.5, "well within" the requirement.
- DR1 NISP (2611.16486): the abstract gives 30 mas for 97% of the area. Sect. 3.1: calibration accuracy about 10 mas, under 20 mas for 99% of dithers. Sect. 3.2.2: focal-plane offsets within 5 mas, scatter 15 mas (Y, J) and 10 mas (H). Requirements: 100 mas relative and 200 mas absolute for DR1/DR2.

**VIS versus NISP**
- DR1 NISP Sect. 3.6, Fig. 10: RMS against VIS above 30 mas over 3% of the area, above 60 mas over 0.3%, above 90 mas over 0.1%; median about 20 mas. No per-band Y/J/H offset is given. Q1 VIS Sect. 7.3 gives no NISP comparison either.

**Matching and blending**
- Q1 MER Sect. 4.4: NIR centres are projected onto the VIS segmentation map; a non-zero value means the object is already in VIS. There is no matching radius, and the paper does not say how the merged position is built. NIR-only objects get their positions recomputed.
- DR1 MER Sect. 2.3: independent VIS and NIR detection and deblending, then merged as in Romelli et al. 2026 (not opened, UNVERIFIED).
- Centroid bias for blended sources: not stated in any paper I opened. The NISP paper says only that persistence false detections can disturb centroids (Sect. 4.1).

**What it means for a 1-2 arcsec pair**
The 5-30 mas astrometric scatter is 1-2% of the separation, so positional uncertainty alone does not prevent matching. The open question is blending: NISP pixels are 0.3 arcsec and the PSF is about 0.5 arcsec, so a 1 arcsec pair may be one NISP detection against two VIS detections. Because the segmentation-map lookup has no radius, two VIS components could share one NISP counterpart, and I found no number for the resulting centroid shift (UNVERIFIED, my own reasoning).

- LITERATURE_ROUND_103: Euclid absolute astrometry is 5-8 mas (VIS Q1 5.7/6.0 mas, NISP DR1 about 10 mas, 30 mas for 97% of area), so positional error is at least 30 times smaller than a 1-2 arcsec pair separation; no paper I opened gives a VIS-NISP offset per band or any centroid bias for blended sources, and MER matches VIS and NISP by segmentation-map lookup with no radius, so the real risk is deblending, not astrometry

## Round 104 (22 Dec 2026): Radio and X-ray coverage over the Euclid strip at RA 40-60, Dec -45 to -55

I read the arXiv abstracts or pages for 2511.22732, 2401.17274, 2311.12369, 2411.04958, 2012.00747 and astro-ph/0303188, the EMU progress table and the MeerKAT EDFS project page. Everything marked UNVERIFIED comes from a search snippet only. I did not check which part of the strip Euclid DR1 actually covers.

**Radio**
- EMU (944 MHz, ASKAP): pilot depth 25-30 uJy/beam rms at 11-18 arcsec (search summary of the Norris pilot paper, UNVERIFIED). The progress table lists 15 tiles with Dec -41 to -56 and RA 02:32 to 04:30, all with an SBID and a release date, e.g. EMU_0259-51, EMU_0314-46, EMU_0344-46, EMU_0332-51, EMU_0405-51. Released to CASDA; I did not open the catalogues.
- RACS-mid (1367.5 MHz, 2311.12369): sky below Dec +49, 36,200 deg2, median resolution 11.2 x 9.3 arcsec, 95% complete above 1.6 mJy. RACS-high (1655.5 MHz, 2501.04978, search summary): median rms 195 uJy/beam, 11.8 x 8.1 arcsec, up to Dec +48. RACS-low (887.5 MHz, 2012.00747 for the survey): about 15 arcsec; a snippet gave 260 uJy and 18 arcsec for the catalogue (UNVERIFIED). All are on CASDA.
- SUMSS (843 MHz, astro-ph/0303188): 45 arcsec, completeness 8 mJy south of Dec -50 and 18 mJy north of it. Positions 1-2 arcsec only for sources above 20 mJy. Too coarse.
- GLEAM (1610.08318, snippet): about 2 arcmin, 50% complete at 55 mJy. GLEAM-X DR2 (2406.06921): about 56 arcsec, 1.5 mJy rms. Neither is useful for a pair.
- MeerKAT: MIGHTEE DR1 (2411.04958) covers COSMOS, XMM-LSS and 1.5 deg2 of CDFS only, at 5-9 arcsec and 1-3 uJy. That touches the Fornax region, not the strip. The MeerKAT EDFS pilot is described on the project page as about 6 uJy rms at about 6 arcsec over 23 deg2. I found no paper and no release statement.

**X-ray**
- eRASS1 (2401.17274): western Galactic hemisphere, l above 180 deg, which includes this strip by my own reckoning (not computed). Main catalogue 930,203 entries, mean flux limit 5e-14 erg/s/cm2 (0.2-2.3 keV), mean 1 sigma position error 4.6 arcsec, range 1-15.
- XMM-SERVS W-CDF-S (2106.10572, snippet): 1e-14 erg/s/cm2 (0.5-10 keV), but it sits near CDFS at Dec -28, not in the strip.
- I found no Chandra or XMM deep field at Dec -45 to -55.

**Euclid-radio cross-matches**
- 2511.22732 (EMU x Euclid Q1) is a clustering cross-correlation, detected above 8 sigma, on EDF-S at (61.2, -48.4). It is not a source cross-match. The Euclid-LOFAR Q1 papers are about EDF-N only. I found no paper for Fornax or for the strip.

**For the pair**
The 15 arcsec beam is 12 times the separation. EMU or RACS-mid could confirm a radio source near the pair, and its position error would decide which component, at best. X-ray cannot split it.

- LITERATURE_ROUND_104: for a 1.2 arcsec pair at RA 40-60, Dec -45 to -55 the best public radio check is EMU (944 MHz, ~15 arcsec, 15 released tiles cover the strip) plus RACS-mid/high at 8-12 arcsec; none of them resolves a 1.2 arcsec pair, so a radio hit can only say "one of the two", and eRASS1 (5e-14 erg/s/cm2, 4.6 arcsec mean position error) is too shallow and too coarse to split it; no deep Chandra or XMM field and no public Euclid-radio catalogue cross-match exists for this strip that I found

## Round 105 (22 Dec 2026): Euclid DR1 sky coverage and release plan

I read the text of the DR1 overview paper (arXiv 2611.16510), the surveys paper (2611.17040, Tereno et al.) and the MER paper (2611.17832), and I fetched the ESA DR1 page and the ESA timeline page. I did not open the figures, so anything about where on the sky the footprint lies is UNVERIFIED.

**Area**
- Overview paper, Table 3: the EWS has 2092.2 deg2 in IE and 1975.4 deg2 in the NISP bands; the deep fields add 77.0 deg2. The abstract quotes 1975 and 77 deg2. The all-data-set total is 2268.7 deg2.
- Overview Sect. 2: two blocks, EWS-South about 1600 deg2 and EWS-North about 500 deg2. Surveys paper Sect. 3.3: 2099.3 deg2 at DR1, of which 1538.6 deg2 southern and 560.7 deg2 northern. The scheduled area was 2639 deg2; 302.3 deg2 (633 tiles) was dropped for lack of ground-based data.
- The SGS-validated EWS area is 1900 deg2 (surveys paper Table 6; ESA DR1 page says about 1,900 deg2, 14% of the six-year survey).
- Against 14,000 deg2: 1975 is 14.1%, 1900 is 13.6%, 2099 is 15.0%. These are my divisions.

**Footprint**
The text gives no RA/Dec limits. It only says the EWS runs in two mainlands and two islands inside a region of interest (Fig. 14), and shows the valid area in Fig. 6. Tiles that cross RA = 0 h are excluded (39 tiles). EDF-S is the part of the strip that matters; I have its centre as (61.2, -48.4) from round 104, not from these papers. Whether RA 40-60, Dec -45 to -55 is fully inside the valid area: UNVERIFIED. The gaps listed (no ground data, outages, ice-age data) are not tied to coordinates in the text.

**MER tiles**
MER paper Sect. 7.1.1: 8887 tiles released, 7803 (88%) with coverage above 80%. I found no number for tiles with a filling factor of exactly 1. Sect. 7.1.2 counts incompletely covered tiles per band: 34 (IE), 405 (YE), 560 (JE), 510 (HE). Another companion paper cites 10,322 EWS tiles (search snippet only, UNVERIFIED).

**Release plan**
- DR1 came out on 12 November 2026; the shear and Level 3 products follow in June 2027 (overview abstract and Sect. 1). EUDF early 2027.
- DR2 is scheduled for 2029 (overview, conclusions). The ESA timeline page says June 2029; a search summary said March 2029. DR3 is October 2031 on the ESA page. All tentative.
- No DR2 or DR3 area in any page I opened. A search summary mentioned older plans of 7500 deg2 for DR2 and 15,000 for DR3, UNVERIFIED. The overview says about 8700 deg2 had been observed at the time of writing.

- LITERATURE_ROUND_105: Euclid DR1 (released 12 Nov 2026) has an EWS area of 1975 deg2 in the overview paper (2611.16510, Table 3), 1900 deg2 SGS-validated, 2099 deg2 at LE1, plus 77 deg2 of deep fields; that is about 14% of 14,000 deg2; 8887 MER tiles released, 88% (7803) with coverage above 80%; DR2 is scheduled for 2029 (March or June, two sources) and DR3 for October 2031, no area stated for either; the RA/Dec limits of the footprint are only in Fig. 6 and Fig. 14, which I could not read, so whether RA 40-60, Dec -45 to -55 is fully covered is UNVERIFIED

## Round 106 (22 Dec 2026): How long a head-on collision ring stays visible

I searched the web and read abstracts or fetched text for a few papers. I did not get the full text of Renaud (the PDF came back unreadable), Elagali, Mapelli 2008, or the Appleton, Lynds and Toomre, Gerber and Struck papers. Everything from those is UNVERIFIED.

**Visibility time**
- Renaud et al. 2018 (1709.02826), abstract: the Cartwheel-like system dissolves about 200 Myr after the collision. Nothing else numeric was readable. The search snippet said the ring expands at roughly 120 km/s over that time; I did not see that in the text, so UNVERIFIED.
- Mapelli and Mayer 2012 (1111.0028, via ar5iv): the ring starts developing 20-30 Myr after impact, the resonant ring stays fairly clean for about 50 Myr, and at 50 Myr the diameter is 15-19 kpc. No lifetime is given.
- Elagali et al. 2018 (1807.08251), abstract only: 83% of EAGLE ring galaxies come from interactions, 17% are long-lived barred rings (over 2 Gyr). No collisional ring duration, velocity, impact parameter or mass ratio in the abstract.

**Expansion velocity**
Arp 147 observed: 113 +/- 4 km/s. Mapelli and Mayer simulated mean radial speed inside 10 kpc at 50 Myr: about 140 +/- 80 km/s (runs from 114 to 174 km/s, Table 3).

**Impact parameter and mass ratio**
- Impact parameter 8 kpc gives complete rings; 12 kpc plus other changes gives incomplete ones (Sect. 3.2).
- Mass ratio target to intruder of 2 versus 1: equal mass gives a thicker disc; the ring in the lighter-intruder run was about 1.5 times smaller (Sect. 3.2).
- A snippet about the amplitude, width, lifetime and expansion speed all rising for massive companions has no source I opened. UNVERIFIED. A second snippet (Chen et al. 2018) says lifetime correlates with the vertical impact velocity. UNVERIFIED.

**Rate**
D'Onghia, Mapelli and Moore 2008 (0803.0545, abstract): the ring formation rate tracks the merger rate, which is about 10 times lower today than at z of 2; massive halos have about 2 mergers from z of 2 to now. No ring fraction or ring number density in the abstract.

**Infinity galaxy and Cosmic Owl**
Infinity galaxy (2506.15618): the authors say simulations would strengthen the case, so none were in the paper. The Cosmic Owl paper (2506.10058) says twin rings need numerical simulations. I found no simulation of either.

**Conversion to rings per deg2**
With no published value, this is my arithmetic: visible rings per deg2 = (head-on collision rate per galaxy per Gyr) x (visible time, about 0.05-0.2 Gyr from the numbers above) x (galaxies per deg2 in the mass range). Rings seen as two rings with a nucleus between them likely need a shorter, near-simultaneous window, so I would take the lower end. The collision rate itself I did not find.

- LITERATURE_ROUND_106: no paper I opened gives a ring visibility time as a number for head-on collisions; the closest are Renaud et al. (1709.02826, Cartwheel-like hydro run), where the ring expands and dissolves about 200 Myr after the collision, and Mapelli and Mayer (1111.0028), where the ring starts at 20-30 Myr and is compared at about 50 Myr with expansion about 140 km/s (Arp 147 observed 113 km/s); impact parameter and mass ratio change ring size and completeness, not a tabulated lifetime; no simulation of the Infinity galaxy or the Cosmic Owl (2506.10058) found; rings per deg2 = collision rate x visible time x galaxy density, my arithmetic, no published value found

## Round 107 (22 Dec 2026): Real systems to use as templates for the detector

I opened the abstract and an ar5iv text for the Infinity galaxy and one for 2506.10058, and the rest came from search snippets. Anything not marked as opened is UNVERIFIED. Arcsec-to-pixel is my arithmetic at 0.1 arcsec per VIS pixel.

**High redshift, the closest match to my target**
- Infinity galaxy (2506.15618, opened): z = 1.14, COSMOS field, RA 10h00m14.189s, Dec +2d13m11.67s. Two ringed nuclei about 10 kpc apart projected (15 kpc deprojected), with a black hole between them. No arcsec value is given. At roughly 8 kpc per arcsec I get about 1.2 arcsec, so 12 VIS pixels between the centres. HST and JWST data are public (DOI 10.17909/r5ab-6953), and the position is in the paper. Because the nuclei are only 0.1 arcsec across, VIS will barely resolve each one.
- 2506.10058 (opened): the text I got says z = 1.14, rings about 1 arcsec across (about 8 kpc), AGN 1.17 arcsec (9.6 kpc) apart, same coordinates as above. That looks like the same object, so I cannot confirm what the Cosmic Owl is or whether it is a different system. UNVERIFIED. Data: JWST in MAST, DOI 10.17909/e6db-b169.

**Local collision rings, search snippets only**
- Arp 147 (IC 298): z = 0.0314, about 39 by 17 arcsec, about 115,000 light years across. Centre separation not found. HST image public.
- Arp 148 (Mayall's Object): z = 0.0345, about 30 by 12 arcsec. HST WFPC2 image public (heic0810ae).
- II Hz 4: z about 0.043, rings about 21.6 by 15.7 kpc. At about 0.85 kpc per arcsec that is roughly 25 by 18 arcsec, my estimate.
- AM 0644-741: about 6600 km/s, ring about 95 by 52 arcsec (MUSE paper 2402.13230), double ring. HST ACS image public.
- NGC 922: z = 0.0103, ring about 15 kpc, C-shaped. Angular size not found.
- Hoag's object: z = 0.0424, catalogue size about 17 arcsec, but one source says the ring is larger. A ring around a nucleus, not off to one side.
- Cartwheel: not searched. z about 0.03 and diameter about one arcminute from memory. UNVERIFIED.

**Euclid**
- I found no dedicated collisional ring catalogue. 2609.36096 builds 202 visually classified Q1 ring galaxies, 12 first put in the collisional class. I could not read the PDF text, so no names or positions. 2611.15883 mentions about 20 ring-like lens candidates with a companion. UNVERIFIED.

**Use**
The local systems are 15 to 100 arcsec, far bigger than the 1 to 2 arcsec target, so they need downscaling or redshifting. The Infinity galaxy is the only real match in size.

- LITERATURE_ROUND_107: known figure-eight, double-ring and ring-plus-nucleus systems as test cases; only the Infinity galaxy (2506.15618, z=1.14, nuclei about 10 kpc apart, public HST/JWST DOI 10.17909/r5ab-6953, RA 10h00m14.189s Dec +2d13m11.67s) was opened with numbers; the fetch for 2506.10058 returned Infinity-galaxy-like data (z=1.14, rings about 1 arcsec, AGN 1.17 arcsec), so my link between that id and the Cosmic Owl is UNVERIFIED; local ring galaxies (Arp 147, Arp 148, II Hz 4, AM 0644-741, NGC 922, Hoag, Cartwheel) are from search snippets only; no Euclid Q1 or DR1 ring catalogue found, but 2609.36096 reports 202 visually classified Q1 ring galaxies (12 collisional) and 2611.15883 mentions about 20 ring-like lens candidates with companions

## Round 108 (22 Dec 2026): Cosmic Owl and Infinity galaxy are the same object

The id I doubted last round was right. I opened the abstract page and the HTML text of 2506.10058, and the abstract page of 2506.15618. Everything else is marked UNVERIFIED.

**Cosmic Owl (2506.10058, opened)**
- Title: "The Cosmic Owl: Twin Active Collisional Ring Galaxies with Starburst Merging Front at z=1.14". First author Mingyu Li, with Emonts, Cai, Tanaka, Mercier and others. Submitted 11 Jun 2025, revised 19 Feb 2026.
- Position: RA 150.0591202 deg, Dec +2.2199215 deg (10h00m14.189s, +02d13m11.72s), COSMOS field.
- Redshift: z = 1.14 (CO(4-3) gives 1.1392).
- Two AGN 1.17 arcsec apart, 9.62 kpc projected. Each ring is about 1 arcsec across, about 8 kpc. The paper gives no ring-centre separation of its own.
- Data are JWST, ALMA and VLA. It does not mention Euclid, the Infinity galaxy or van Dokkum.

**Infinity galaxy (2506.15618, opened)**
- van Dokkum, Brammer, Baggen, Keim, Natarajan, Pasha. Submitted 18 Jun 2025, one week after the Owl.
- z about 1.14, COSMOS, two ringed nuclei about 10 kpc apart, black hole between them. The abstract page gives no coordinates. The position I have from round 107 is RA 10h00m14.189s, Dec +2d13m11.67s.

**Verdict**
The two papers describe the same system. The redshift, field, nucleus separation (about 10 kpc against 9.6 kpc), two ringed nuclei and the sky position to under 0.1 arcsec all agree. The Owl authors and the van Dokkum team named it independently. So it counts as one test case, not two.

**Open points**
- A separate Euclid paper on this object: nothing found. 2611.15883 only mentions about 20 ring-like lens candidates with companions.
- Whether this position lies in the Euclid DR1 area: UNVERIFIED. I did not open any DR1 footprint.

- LITERATURE_ROUND_108: Cosmic Owl is arXiv 2506.10058 (Li et al., JWST/ALMA/VLA, no Euclid data), RA 150.0591202 Dec +2.2199215 (10h00m14.189s +2d13m11.72s), z=1.14, AGN 1.17 arcsec apart, rings about 1 arcsec; Infinity galaxy 2506.15618 is the same position and redshift, so very likely the same object found twice, not two systems; Euclid DR1 coverage of COSMOS UNVERIFIED

## Round 109 (22 Dec 2026): Follow-up without telescope time

I searched and opened what I could. Most official pages came back thin, so a lot below is marked UNVERIFIED.

**Archive routes**
- Euclid DR1: the ESA timeline page (opened) says DR1-Foundation comes in November 2026 with raw data, calibrated images, catalogues and spectra over about 1900 deg2. Full DR1 follows in mid-2027 (the overview abstract says June 2027 and about 1975 deg2 Wide plus 77 deg2 Deep). A search snippet from the overview paper, 2611.16510, says over 170 million NISP spectra; I did not see that number on a page I opened. Whether my strip lies inside the footprint, and the H_E<23.5 limit for spectra: UNVERIFIED. I did not confirm the actual release happened.
- ESO archive (MUSE, X-shooter), DECaLS/DES/Legacy Surveys DR10 imaging, DESI, 4MOST, OzDES, 6dFGS, JWST/HST fields in the strip, ALMA archive: not opened, all UNVERIFIED. Nothing found from me, not nothing exists. The first useful step is a cone search at the candidate position in each archive.

**Proposal routes**
- ESO: the Phase 1 page (opened) says regular cycles are closed and "The next call will be released in July 2027." A search result on the P118 call gives a deadline of 22 September 2026 for a period running 1 May 2027 to 30 April 2028; I did not open that call. That means nothing regular is open for 2027. The deadline for the July 2027 call, and which period number it is, I could not establish; I also found nothing on P119/P120 dates, so treat those as UNVERIFIED. ESO DDT goes through the same p1 tool per the page; its criteria I did not read.
- NOIRLab (Gemini-S, SOAR): a search result shows 2027A closed on 30 September 2026, 11:59 pm Mountain Standard Time. For 2027B, earlier B calls closed on 31 March (2023, 2025), so about 31 March 2027 is likely, but that is my inference. NOIRLab says the call usually appears about a month before. Official page: noirlab.edu/science/observing-noirlab/proposals/call-for-proposals/ (it came back empty when I fetched it).
- NOIRLab DDT, Chilean time (CNTAC), student eligibility: nothing found, UNVERIFIED.

**What I would do**
Euclid first, since it costs nothing and may already show the ring structure. Then Legacy Surveys DR10 cutouts. A student-led proposal for 2027B around the end of March is the realistic route; I would ask a supervisor at a member institution to be co-I.

- LITERATURE_ROUND_109: follow-up routes for a figure-eight candidate at RA 40-60, Dec -45 to -55 in 2027: Euclid DR1-Foundation (Nov 2026, about 1900 deg2, 170M spectra per overview; Fornax deep-field overlap UNVERIFIED) is the first thing to check; ESO P118 deadline was 22 Sep 2026 (period 1 May 2027 to 30 Apr 2028, missed), next ESO call released July 2027, deadline UNVERIFIED; NOIRLab 2027A deadline 30 Sep 2026 (missed), 2027B about 31 Mar 2027 inferred from earlier B calls, UNVERIFIED; student-specific rules, DDT criteria, Chilean time dates, DESI/4MOST/OzDES/6dFGS/JWST/HST/ALMA overlap all UNVERIFIED

## Round 110 (22 Dec 2026): Upper limit with uncertain completeness

I searched and opened what I could. Search snippets only, no full texts, so the literature part is thin.

**Formulas.** With zero detections and expected count mu = lambda * A * C, the likelihood is exp(-lambda A C). A classical 95% limit on mu is -ln(0.05) = 2.996, so lambda_up = 2.996 / (A * C). With a flat prior on lambda and a prior p(C), the marginal likelihood is L(x) = integral p(C) exp(-C x) dC with x = lambda * A. For C uniform on (a,b) this is L(x) = (exp(-a x) - exp(-b x)) / ((b-a) x), and its total area is ln(b/a) / (b-a). The limit x_up solves integral from 0 to x_up of L = 0.95 of the total.

**Worked number, A = 120 deg2.**
- C = 0.3: 2.996 / 36 = 0.083 per deg2
- C = 0.55: 2.996 / 66 = 0.045 per deg2
- C = 0.8: 2.996 / 96 = 0.031 per deg2
- Marginalised, uniform(0.3,0.8): x_up = 6.62, so 0.055 per deg2 (numerical integration, my own run). That is 1 per 18 deg2, equal to a fixed C of about 0.45.
- Using the geometric mean C = 0.49 gives 0.051, close but not the same. A log-uniform prior on C: not computed.

The marginalised limit sits between the extremes but closer to the conservative end, because small C leaves a long tail. Quoting only the C = 0.8 value would understate the limit by almost a factor of 3.

**Methods.** Feldman-Cousins (arXiv physics/9711021, Phys. Rev. D 57, 3873) is a classical belt with likelihood-ratio ordering. For n = 0 and no background it gives a limit close to the Poisson one (from memory about 3.09 at 95%, UNVERIFIED). It does not handle a nuisance parameter by itself. Cousins-Highland (1992, Nucl. Instrum. Methods A 320, 331) averages the likelihood over the nuisance parameter, which is what I did above; I could not find the paper in search, so its content is UNVERIFIED. A Bayesian nuisance parameter with a flat prior is the same calculation. A profile-likelihood or fully frequentist treatment would give a more conservative number; I did not check.

**Astronomy papers.** I found no paper that marginalises over C for a rare-object limit. Closest hits: ASAS-SN kilonova rate, arXiv 2603.26871 (zero kilonovae, 95% limit 4400 per yr per Gpc3, completeness from injection-recovery; whether C is marginalised UNVERIFIED), and Sandoval et al., arXiv 2312.02311 (dual AGN fraction below 4.8% at 2.5<z<3.5, zero found; completeness handling UNVERIFIED). arXiv 2006.11306 (ZTF kilonova) turns zero detections into a probability for several assumed luminosity cases, which is the fixed-scenario style. I found nothing for strong lens limits, TDEs, or Hephaistos.

**What I would do.** Quote the three fixed values in a table and the marginalised 0.055 per deg2 as the headline, with the prior stated.

- LITERATURE_ROUND_110: rate upper limit for zero detections with uncertain completeness C in 0.3-0.8, A=120 deg2: fixed scenarios give 0.083 / 0.045 / 0.031 per deg2 (C=0.3 / 0.55 / 0.8, Poisson 95% N_up=2.996); marginalising over C~uniform(0.3,0.8) with a flat rate prior gives 0.055 per deg2 (computed by me, effective C about 0.45); Feldman-Cousins arXiv physics/9711021 (opened via search, no nuisance parameter), Cousins-Highland 1992 not found, no astronomy paper found that marginalises over C for a rare-object limit, Hephaistos not found, ASAS-SN kilonova 2603.26871 and Sandoval dual AGN 2312.02311 only abstract-level, method details UNVERIFIED

## Round 111 (22 Dec 2026): Can Euclid DR1 photo-z reject chance pairs at 1-2 arcsec?

I opened the DR1 photo-z paper (arXiv 2611.15987, the full PDF, read as text) and the abstracts of three pair papers. The PHZ physical-properties paper (arXiv 2611.16444) I downloaded but did not search through, so anything from it is UNVERIFIED.

**Depth first.** VIS 3-10 uJy is I_E about 21.4 to 22.7 AB (my conversion, 23.9 - 2.5 log10 of the flux in uJy; the first version of this note had 23.9 to 24.4, which was wrong). That sits inside the range the paper tests, where the scatter is smaller than the 0.072 quoted for I_E below 24.5, but still far above the 0.003 a 1000 km/s pair needs.

**Accuracy versus magnitude (Sect. 4.3, Table 2, weighted to a flux-limited sample).**
- 17 < I_E < 24.5: sigma_NMAD 0.072, outliers 20.2% (|dz|/(1+z) > 0.15). COSMOS comparison: 0.080, 21.8%.
- 17 < I_E < 24: NMAD 0.054 / 13.1% (north with u), 0.066 / 18.5% (north without u), 0.054 / 12.5% (south).
- H_E < 22: NMAD 0.038 to 0.044, outliers 7.1% to 9.1%.
- 22 < H_E < 23.5: NMAD 0.068 to 0.098, outliers 19.1% to 28.6%.
- The abstract says the I_E < 24.5 performance is below the requirement (40% in scatter, factor 2 in outliers). I found no bin for H_E 23.5 to 24, and spectroscopic samples this faint are thin, so the real number there is likely worse.

An NMAD of 0.07 at z = 1 is a redshift error of about 0.14, which is tens of thousands of km/s. A physical pair needs a difference under about 1000 km/s. So the point estimates cannot confirm a pair. They can only reject pairs that differ a lot, say beyond 3 sigma, which is roughly dz > 0.2 to 0.3.

**Per source?** Yes in effect. NNPZ runs for every target in the MER final catalogue (Sect. 2.2, 2.3.2). Galaxy SEDs are produced for all objects not rejected at ingestion, regardless of class (Sect. 2.3.5). So both halves of a split galaxy get a value. But the fluxes are the 2FWHM aperture fluxes (Sect. 2.2). For a 1 to 2 arcsec pair that aperture is about as big as the separation, so the two colours are mixed. My inference, not stated in the paper: the two photo-z will come out too similar, and the test would then fail to reject chance pairs.

**Columns.** PHZ_MEDIAN, PHZ_MODE_1, PHZ_MODE_2, central 68% limits, and a smoothed zPDF (sigma_z = 0.02) are given (Sect. 2.3.2). PHZ_FLAGS = 1 means no neighbour with weight above 1e-3 (Sect. 2.1.2). I found no other quality flag text, and no pair or overlap quantity. The paper also notes that blended objects exist in the catalogue and a few NIR-only detections are missed deblends (Sect. 2.3.8). It reports the PDF calibration (Table 2, PDF outliers 3% to 10%, Fig. 7), which matters if I compute overlaps myself.

**Pair papers.**
- López-Sanjuan et al., arXiv 1409.1142, ALHAMBRA: close-pair merger fractions from full photo-z PDFs. Chance-pair handling and separation range are UNVERIFIED (abstract only).
- Dougherty et al., arXiv 2305.05692: pair probability from the convolution of two posteriors, within +-1000 km/s, separations 5 to 100 kpc, CANDELS and COSMOS. Magnitude limit UNVERIFIED.
- Donoso et al., arXiv 2610.29116: PDF-aware pair counts for clustering, not close pairs.
- arXiv 2502.01721 (JADES mergers) appeared only as a search snippet; UNVERIFIED.

**Result.** I found no Euclid paper that uses photo-z to reject chance pairs. At 1 to 2 arcsec and I_E about 24, photo-z gives at best a statistical weight. The cleaner route is a random-position or shuffled-catalogue background subtraction.

- LITERATURE_ROUND_111: Euclid DR1 photo-z cannot separate physical from chance pairs at 1-2 arcsec for VIS 3-10 uJy (I_E about 21.4-22.7; corrected from 23.9-24.4): DR1 PHZ paper arXiv 2611.15987 Sect. 4.3 Table 2 gives NMAD 0.072 / outliers 20.2% at I_E<24.5, 0.054 / 12.5-18.5% at I_E<24, 0.068-0.098 / 19-29% at 22<H_E<23.5 (nothing fainter than H_E 23.5); photo-z per MER source via NNPZ with 2FWHM aperture fluxes (Sect. 2.2, 2.3.2); PHZ_FLAGS=1 only means no neighbour weight >1e-3; no PDF-overlap column found; photo-z PDF-overlap pair method exists elsewhere (ALHAMBRA arXiv 1409.1142, JADES-type convolution arXiv 2502.01721 snippet only, Dougherty 2305.05692); no Euclid paper found that uses photo-z to reject chance pairs; PHZ physical-properties paper 2611.16444 text did not yield per-magnitude numbers, UNVERIFIED

## Round 112 (22 Dec 2026): Which Euclid VIS artefacts can fake a close pair at 0.3-2 arcsec?

I read the DR1 MER paper (arXiv 2611.17832), the DR1 VIS paper (2611.15890) and the Q1 VIS and Q1 MER papers (2503.15303, 2503.15305), all as text. Of the explanatory supplement I only opened the MER final-catalogue product card, and it gave one-line column descriptions with no bit table. So the DET_QUALITY_FLAG bit values 128 and 256 are UNVERIFIED here. They come from my own earlier decode of the catalogue, not from a document this round.

**PSF.** DR1 VIS Sect. 4.6: the median FWHM of Gaia-matched stars is 0.140 arcsec (SExtractor FWHM_IMAGE, Gaussian assumption). The quadrant range is 0.135 to 0.150, and edge quadrants reach about 0.176. Red stars are 3.3% broader. Q1 VIS Sect. 4.3 gives the PSFex model FWHM as 0.157 to 0.164, mean 0.158, which is the "0.16" I usually quote. The two numbers differ by method. I found no encircled-energy numbers in any of these papers. A pair at 0.3 arcsec is about two PSF FWHM, so only a real second peak can produce it.

**Ghosts (Q1 VIS Sect. 4.7).** Only stars brighter than I_E 14 make a dichroic ghost. It is attenuated by about 1e-6 and sits a few hundred pixels from the star. That is tens of arcsec, so a ghost cannot sit within 2 arcsec of a real source by itself. The ghost is flagged by a flux threshold but not modelled. DR1 VIS Sect. 5.2 says some deep-image ghosts stay unmasked, look like small diffuse objects, and produce spurious MER detections. Better masking is promised for DR2.

**Bleeding and persistence (DR1 VIS Sect. 5.2).** Stars near I_E 10 bleed along the serial register and smear bright pixels. The fix is planned for DR2. Q1 MER Sect. 9.3 (Fig. 14) also notes NIR persistence lines of false detections.

**Cosmic rays (Q1 VIS Sect. 3.7).** About 1.6% of pixels are flagged. The tuned setting finds 78.3% of cosmic rays with 0.03% false positives, so a fifth of cosmic-ray pixels are missed. DR1 MER Sect. 6 (Fig. 13) names unrecognised cosmics and bad pixels as a cause of false NIR detections, not VIS ones.

**CTI (Q1 VIS Sect. 3.8).** It is not corrected in DR1. For a bright star the flux loss is about 3e-4 and the shift about 2e-3 pixel. Faint sources suffer more in relative terms. I found no statement that trails make second detections.

**Diffraction spikes.** DR1 MER Sect. 6 says false detections along wide-survey spikes find no deep counterpart and are marked in DET_QUALITY_FLAG. Q1 MER Sect. 4.3 (Fig. 5) shows a spike distorting a galaxy segmentation.

**Star masks (DR1 MER Sect. 2.8, Q1 MER Sect. 8.3).** The mask is built from Gaia positions with a disc, three spike rectangles and a VIS blooming rectangle, scaled by brightness bracket. Objects inside are flagged in two bits, one for VIS and one for NIR bands. No halo mask and no radius are given. The DR1 text on spike masks stops mid-sentence at a page break in my copy.

**Spurious flag (DR1 MER Sect. 2.7).** A 0.5 cut is called too aggressive and 0.7 is suggested. Nothing says how it treats real close companions.

**Result.** I found no stated radius around stars where detections are unreliable. The pair test should use the star-mask bits and the spurious probability, with a random-position background for the rest.

- LITERATURE_ROUND_112: Euclid VIS/MER artefacts that could fake 0.3-2 arcsec pairs: no paper gives a radius around stars inside which detections are unreliable; DR1 MER Sect. 2.8 star mask = Gaia-based disc + 3 spike rectangles (+ VIS blooming rectangle, Q1 MER Sect. 8.3) scaled by star brightness, flags objects in two DET_QUALITY_FLAG bits (masked area 1-5% EWS, 2-10% EDF-S, 3-15% EDF-N), bit values 128/256 NOT re-read from a document this round (UNVERIFIED); VIS PSF FWHM 0.140 arcsec median (DR1 VIS Sect. 4.6, edge quadrants 0.176) and 0.158 model (Q1 VIS Sect. 4.3), no encircled-energy numbers found; ghosts only for I_E<14 stars, offset a few hundred pixels, 1e-6 attenuation (Q1 VIS Sect. 4.7), unmasked ghosts still give spurious MER detections in DR1 (DR1 VIS Sect. 5.2); CRs 1.6% of pixels, TPR 78.3% (Q1 VIS Sect. 3.7); CTI not corrected in DR1, effect tiny (3e-4 flux, 2e-3 pix, Q1 VIS Sect. 3.8); SPURIOUS_FLAG 0.5 too aggressive, 0.7 suggested (DR1 MER Sect. 2.7)

## Round 113 (22 Dec 2026): What can one script do against the Euclid DR1 archives?

I opened the ESA DR1 landing, data and credits pages, the astroquery.esa.euclid documentation, and the IRSA Euclid Explorer overview. The ESA data-access page and the IRSA user guide PDF either held no numbers or timed out. Anything below not named as read is UNVERIFIED.

**Release dates.** The ESA DR1 page lists DR1-Foundation for 12 November 2026 and the full DR1 for 16 June 2027, tentatively and described as mid-2027. IRSA says Foundation was released in November 2026 and the rest follows in mid-2027. I should check which parts our tiles sit in.

**ESA archive (TAP/ADQL).** Entry point is euclid.dataspace.esa.int. Anonymous access works for discovery. A registered account gives "extended time-out quotas for ADQL queries", but no value is published on the pages I read. In astroquery, cone_search returns 50 rows by default and Euclid.ROW_LIMIT = -1 removes that. Sync is advised below 2,000 rows, async above. The documentation says all queries time out after 7,200 seconds. Anonymous async results are deleted after 72 hours. A logged-in user area holds up to 10 GB of async jobs. Login works with a credentials file, so a script can run unattended. I found nothing on a concurrent-job limit and nothing on HTTP 503 behaviour. A script should back off and retry on its own.

**Sizes.** The documentation gives MER mosaics at about 1.4 GB and calibrated VIS frames at about 7 GB. It gives no separate VIS tile figure, so the VIS tile size is UNVERIFIED. One whole tile per target is not realistic.

**Cutouts.** astroquery's get_cutout works only on MER background-subtracted mosaics. A 1 by 1 arcmin cutout is about 5.5 MB and takes under a second. A 10 arcsec cutout should be much smaller, but I did not measure it. I did not open a SIA or datalink recipe for cutouts. Datalink is documented only for spectra.

**IRSA.** The Explorer overview says DR1 products are "available only on the cloud". It does not describe TAP settings, SIA, cutouts or limits. IRSA rate limits and maximum cutout size are UNVERIFIED. The Q1 tutorials use the S3 bucket nasa-irsa-euclid-q1 and lazy FITS reading, which may carry over to DR1 (UNVERIFIED).

**Policy.** DR1 is CC BY-NC 3.0 IGO, so non-commercial use is free. Papers need: "This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026," plus DOI https://doi.org/10.57780/esa-d079c51 in the bibliography. Non-paper uses need "Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026."

**Result.** Server-side cutouts through ESA are possible and small. Concurrency caps and 503 handling are not documented where I looked.

- LITERATURE_ROUND_113: Euclid DR1 archive access limits for one script: ESA DR1 page lists DR1-Foundation 12 Nov 2026 and full DR1 16 Jun 2027 (tentative, described as mid-2027; check which release holds our tiles); ESA TAP via astroquery.esa.euclid: cone_search ROW_LIMIT 50 (set -1), sync advised under 2000 rows, async above, all queries time out after 7200 s, anonymous async results deleted after 72 h, logged-in user area 10 GB of async jobs, registered account gets "extended time-out quotas" (values not published); get_cutout works only on MER mosaics, 1x1 arcmin ~5.5 MB in under 1 s; MER tile ~1.4 GB, calibrated VIS frame ~7 GB; IRSA hosts DR1 "only on the cloud"; DR1 licence CC BY-NC 3.0 IGO, credit "ESA Euclid/Euclid Consortium/NASA/DR1-2026", DOI 10.57780/esa-d079c51; concurrent-job cap, 503 behaviour, IRSA rate limits, IRSA cutout max size, SIA/datalink cutout recipe UNVERIFIED (not found)

## Round 114 (22 Dec 2026): What is in DR1-Foundation, and what waits for the full DR1?

I opened the ESA DR1 page, the ESA DR1 timeline, the arXiv abstract of 2611.16510 and the MER final catalogue product card. The ESA DR1 Data Access and Data Model pages, the datalabs pages and the full paper text I did not open. Anything not named as read is UNVERIFIED.

**Foundation, as stated.** The ESA DR1 page gives 12 November 2026 and lists over 900 million galaxies, around 15,000 strong lensing candidates, over 60 million quasar candidates, and spectra from more than 160 million sources. It covers the Wide Survey over 1,900 square degrees, about 1.7 million GB. The timeline says Foundation holds "all raw data and calibrated images, catalogues, spectra". The paper abstract says the same in short form: images, spectra and catalogues.

**Full DR1.** The abstract says the full release adds "the shear measurements and the Level 3 products required for cosmological analyses", due June 2027. The timeline describes the same step as higher-level products for clustering and weak lensing. The 16 June 2027 date itself I did not see on the pages I read this round, only in the earlier ESA DR1 page note.

**Per product.** MER mosaics and catalogue, PHZ, SPE and morphology are not named on any page I read. The lens candidates and the spectra are named as Foundation. By the wording "catalogues", MER, PHZ and SPE are probably in Foundation, but that is my reading, not a statement. Shear and Level 3 are the only items clearly placed in the full DR1. Morphology is UNVERIFIED.

**MER wide catalogue columns.** I could not confirm flux_vis_psf, flux_detection_total, parent_id or spurious_flag. The MER final catalogue product card is a template with the column list not rendered, and it describes DPDD version 1.1/1.2, not a named release. One search summary also mentioned a 21 October 2026 date on another ESA page. I could not reconcile it with 12 November.

**Result.** Nothing found that says the MER wide catalogue with those columns is in or out of Foundation. The next place to check is the ESA DR1 Data Model page or a real TAP query for the table and its columns.

- LITERATURE_ROUND_114: Euclid DR1-Foundation (12 Nov 2026) vs full DR1 (16 Jun 2027): ESA pages and arXiv 2611.16510 abstract say Foundation = images, spectra, catalogues (~1900 deg2, 900M galaxies, ~15000 lens candidates, 60M quasar candidates, spectra of 160M sources); full DR1 adds shear measurements and Level 3 products; per-product split for MER/PHZ/SPE/morphology and whether MER wide catalogue columns flux_vis_psf, flux_detection_total, parent_id, spurious_flag are in Foundation UNVERIFIED (not found; Data Model page not opened)

## Round 115 (22 Dec 2026): How many of my 1-2 arcsec pairs could be clumps inside one galaxy?

I opened the abstracts of Guo 2015, Shibuya 2016 and Huertas-Company 2020, and I read extracted text of Guo 2015 (only the first 100,000 characters), Kalita 2024 and Kalita 2025 (also the first 100,000 characters). Zanella and Elmegreen I only saw second-hand in search results. Everything about them is UNVERIFIED.

**Fraction of clumpy galaxies.** Guo 2015 (arXiv:1410.7398, HST CANDELS, 3239 galaxies, 0.5<z<3) gives the fraction with at least one off-centre clump: about 60% for log M below 9.8 at all redshifts, 40% for intermediate mass and 15% for massive galaxies at z~0.5; 55% at z~3. Huertas-Company 2020 (arXiv:2006.14636, 1<z<3) gives 20-40% for galaxies near 10^10 solar masses. Kalita 2024 (arXiv:2402.02679, JWST, 1<z<2, 418 galaxies) finds about 40% in near-IR and 25% in the UV. Shibuya 2016 (arXiv:1511.07054) gives only a trend in the abstract, no number.

**Clumps per galaxy.** Guo assumes an average of two per clumpy galaxy for its completeness correction; it does not measure it. Kalita 2025 (arXiv:2501.03328, 32 massive galaxies at z~1.5) has 167 detections, 102 after a quality cut, in 26 galaxies, about 4 per clumpy galaxy. That sample is Halpha-selected and massive, so it is an upper end.

**Flux fractions.** Guo's definition is a clump with more than 8% of the galaxy's rest UV light. Total clump light is 20-30% of the UV (quoted second-hand in a JWST paper). Huertas-Company: only 2-5% of stellar mass sits in clumps. Kalita 2025: single clumps 0.1-10% of host stellar mass, 5-30% of rest optical flux in total.

**Separations.** I found no kpc or arcsec clump-to-clump separations. What exists: Guo requires clumps beyond 0.5 effective radii and within 8; Kalita 2024 finds them out to about 2.5 radii; Kalita 2025 gives disk r90 of 5-10 kpc, about 1.5 arcsec. One kpc is about 0.12 arcsec at z~1, so 1-2 arcsec is 8-16 kpc.

**Deblending at VIS.** Clumps are 0.1-1 kpc (Kalita 2025) to about 1 kpc (HST), under 0.15 arcsec. VIS FWHM 0.14 arcsec is about 1.1 kpc at z~1. Clumps a few kpc apart are therefore resolved and a deblender can split them. Whether the MER settings do is UNVERIFIED.

**My estimate, not from a paper.** Clumps sit within a few kpc of the centre, so most clump-clump separations are 0.2-0.8 arcsec. Separations of 1-2 arcsec need large massive disks with outer clumps. I would guess clump pairs are a few percent of my 1-2 arcsec pairs, up to about 10% at z~1-2 with massive hosts. This needs a test on my own pairs, for example whether the two components share a smooth disk.
 

- LITERATURE_ROUND_115: clumpy star-forming galaxies at z 0.5-2 as false 1-2 arcsec pairs: Guo 2015 (1410.7398) f_clumpy 60% low mass, 40% mid, 15% massive at z~0.5, clump >8% of UV light, clumps assumed ~2 per clumpy galaxy; Kalita 2024 (2402.02679) 25-40% of 1<z<2 galaxies clumpy, PSF 0.14"; Kalita 2025 (2501.03328) 102 clumps in 26 of 32 massive galaxies, disk r90 5-10 kpc; Huertas-Company 2020 (2006.14636) 20-40% with one massive clump; no paper gives clump-clump separations in arcsec directly, so the 1-2" share inside one galaxy is my estimate only (small, roughly a few percent to ~10%, UNVERIFIED); Shibuya 2016 (1511.07054), Elmegreen, Zanella numbers not obtained

## Round 116 (22 Dec 2026): Could ground-based imaging see my 1.2 arcsec pair on its own?

I opened the arXiv abstract of DES DR2 (arXiv:2101.05765), the Legacy Surveys DR10 description page and one live cutout request. VHS, VIKING and Rubin come from search snippets only. I did not open the DR10 depth histograms, which are only images on the page.

**DES DR2.** The footprint is about 5,000 deg2 of the southern sky in grizY, and RA 40-60, Dec -45 to -55 should lie inside it (UNVERIFIED, I did not check a footprint map). Median seeing is g 1.11, r 0.95, i 0.88, z 0.83, Y 0.90 arcsec. Depth in the paper is 10 sigma in a 1.95 arcsec aperture: g 24.7, r 24.4, i 23.8, z 23.1, Y 21.7. A 5-sigma value would be about 0.75 mag deeper, but that is my arithmetic. These are survey medians, not values for this patch.

**Legacy Surveys DR10.** The description page gives no median seeing and no measured depth in text. The only numbers are the planned ones for two passes at 1.5 arcsec seeing: g 24.7, r 23.9, z 23.0. Pixel scale is 0.262 arcsec. Where DR10 uses DES data, I expect the DES seeing to carry over (UNVERIFIED).

**VISTA.** VHS covers the south; a DES paper quotes about 4,500 deg2 overlap with DES and Ks about 20.3 AB at 5 sigma (second-hand). VIKING is about 1,350 deg2 with median 5-sigma J about 22.1, Ks about 21.2 AB in one paper, seeing no worse than 1.2 arcsec. I found no statement that VIKING reaches Dec -50 at these RA, so I assume it does not (UNVERIFIED).

**Rubin.** DP2 is described in draft RTN-115 as LSSTCam data, phased across Jul-Dec 2026, and available to data rights holders only. I could not confirm that it has been released or that it covers my area. DP1 fields were not obtained.

**Splitting limit.** With seeing 0.83-1.1 arcsec, a pair at 1.2 arcsec is about 1.1-1.4 FWHM. Two similar-brightness stars would show as an elongated or double blob in i and z. Below about 0.8-1.0 arcsec I would not expect a split; that threshold is my rule of thumb, not a published number. A faint companion next to a bright source would be lost at 1.2 arcsec.

**Cutouts.** Legacy Surveys is public. This request returned a JPEG: https://www.legacysurvey.org/viewer/cutout.jpg?ra=50&dec=-50&layer=ls-dr10&pixscale=0.262&size=256. The page also documents jpeg-cutout and fits-cutout with bands=griz, maximum 512 pixels. I did not open any DES DR2 cutout service; the paper only says one exists.

- LITERATURE_ROUND_116: ground-based check of a 1.2 arcsec pair at RA 40-60, Dec -45 to -55: DES DR2 (2101.05765) median seeing g 1.11, r 0.95, i 0.88, z 0.83, Y 0.90 arcsec, depth 24.7/24.4/23.8/23.1/21.7 at 10 sigma in 1.95" aperture (5-sigma AB not given, about 0.75 mag deeper, my arithmetic); Legacy DR10 seeing and depth not obtained; VHS Ks about 20.3 AB 5 sigma, VIKING not expected here (UNVERIFIED); Rubin DP1 fields and DP2 coverage of this area not obtained; Legacy cutout.jpg and jpeg-cutout work, DES DR2 cutout URL not obtained

## Round 117 (22 Dec 2026): Can Euclid DR1 slitless spectra give redshifts for both members of my 1.2 arcsec pair?

I downloaded and searched the text of the Q1 SIR paper (arXiv:2503.15307), the Q1 SPE paper (2503.15308), the DR1 overview (2611.16510), the DR1 SIR calibration paper (2611.17305) and the DR1 SPE paper (2611.17960). I read the relevant passages, not every page. The DR1 SIR processing paper by Copin is listed as "in prep" in the overview, so I could not open it.

**Resolution.** Q1 SIR Sect. 2.3.6 gives a pixel scale of 0.3 arcsec and says 20% of the NISP-S PSF flux falls outside 0.68 arcsec. The cross-dispersion point-source profile is under-sampled, sigma about 0.6 pixel. The extraction aperture is 5 pixels, 1.5 arcsec. My pair is 4 pixels apart, so each member sits inside the other's aperture.

**Contamination handling.** Sect. 2.3.6: sources from the imaging catalogue are modelled with a power-law spectrum and a blurred spatial profile, then subtracted pixel by pixel in every dither. Pixels where contaminants exceed 10% of the target flux are masked. The paper estimates 10 to 30 overlapping sources per spectrogram. Q1 used H_E < 22.5 for contaminants. This is subtraction, not joint fitting. Sect. 2.3.7 uses an average over the aperture, with no profile-weighted extraction yet.

**Depth.** DR1 overview Sect. 3.8: a spectrum is extracted for every MER object with H_E < 23.5, one magnitude deeper than Q1. The same section warns that many spectra have no measurable feature. The line flux limit is 2e-16 erg/s/cm2 (Q1 SPE Sect. 1; DR1 SPE Sect. 4.3).

**Completeness and success.** Q1 SPE Sect. 1 states the design goal of 45% complete and 80% pure at S/N above 3.5 for sources up to 0.5 arcsec FWHM. Q1 SPE Sect. 6.2 gives success up to 85% in 0.9 < z < 1.8 at probability 0.99. DR1 SPE Sect. 4.3 reports 98.5% agreement with DESI over 3985 objects in EDF-N, at 0.85 < z < 1.85 and Halpha above 1.5e-16, with seven red-grism visits. The wide survey has fewer visits, and I found no completeness figure for it.

**Pairs.** I found no statement about pairs below 2 arcsec in any of these papers (grep for pair, blend and close, plus reading the decontamination sections).

**My reading.** With four dispersion directions, the two spectra overlap in some. A 4-pixel offset along the dispersion shifts one spectrum by about 5.5 nm (my arithmetic, 1.37 nm per pixel). A redshift for the fainter member looks unlikely unless it is bright in Halpha.

- LITERATURE_ROUND_117: Euclid DR1 NISP slitless spectra for a 1.2 arcsec pair: pixel 0.3 arcsec, 20% of PSF flux outside 0.68 arcsec, extraction aperture 5 pixels (1.5 arcsec), decontamination subtracts modelled neighbours from the imaging catalogue, pixels flagged if contaminant above 10% of target; DR1 extracts all H_E < 23.5 (Q1 22.5); Halpha cosmology sample 2e-16 erg/s/cm2, 0.85 < z < 1.85; no statement about pairs below 2 arcsec found; DR1 SIR processing paper (Copin) not available (in prep)

## Round 118 (22 Dec 2026): What do the 202, 12 and 52 in the Euclid Q1 anomaly paper really count?

I downloaded the PDF of arXiv 2609.36096 and read the text with pdftotext. I opened the abstract, Sect. 4.1, 4.2.3, 5.1, 5.2 and the conclusions.

**The numbers.** The 202 is the total of ring galaxies in general, not collisional rings. Abstract: "202 visually classified ring galaxies". Sect. 5.2: 214 of 799 anomalies were first called ring candidates, 197 were kept, and "Including the 5 systems reclassified from the strong lens sample (Figure 14) the final sample comprises 202 visually classified ring galaxies." Collisional rings are a separate class: "Twelve objects were initially assigned to the category of collisional ring galaxies ... characterised by asymmetric ring-like structures and prominent star-forming knots suggestive of off-centre galaxy collisions." After a second look, "seven objects were retained", the other five became mergers, peculiar galaxies or disturbed spirals. The conclusions say "7 collisional ring galaxies". So 12 is the first pass and 7 is the final count. The 52 is not a ring count. It is the jellyfish-like one-sided asymmetric galaxies ("The 52 systems recovered here", Sect. 5.2).

**The sample.** Sect. 4.1: the images come from the Q1 morphological catalogue of about 378,000 sources. Quality cuts left 326,642 objects, and artefact removal left 283,354 (Sect. 4.2.3). The same section names Q1 as 63.1 deg2, but the paper gives no area for the 10,000. I found no cutout size. The only size I found is the 128 x 128 pixel resize for the network (Sect. 4.2.1).

**The 10,000.** Sect. 5.1: one person "manually inspected and labelled a total of 10,000 images". The first 1800 came from Protege, then 8200 more from PineForest. So the 10,000 are what the active search served up, not all of Q1 and not a random draw.

**Other classes.** I found no figure-eight, polar-ring, double-ring or overlapping-ring class. Eight categories exist and I only read the ones above. "Double nuclei" appear once, as a feature of merger remnants (86 objects). The merger text also mentions "overlapping components and multiple nuclei" in Sect. 4.4.1. I did not read the other categories in full, so UNVERIFIED for any hidden class.
 

- LITERATURE_ROUND_118: arXiv 2609.36096 (Sreejith and Nichol, A-AD comparison, Euclid Q1): 202 = all visually classified ring galaxies; collisional rings 12 initial, 7 retained; 52 = jellyfish-like galaxies, not rings; 10,000 images = images inspected by hand in an active search over a 283,354-object Q1 catalogue subset (1800 Protege + 8200 PineForest), not all of Q1; Q1 area 63.1 deg2 (whole survey, sample footprint not given); cutout size not stated; no figure-eight, polar-ring or double-ring class, double nuclei only as a feature of merger remnants

**Correction to round 98.** Round 98 scaled the Q1 ring count to a collisional number from a search snippet that gave 12 or 52. Round 118 read the paper: 202 is all rings, 7 are collisional after the second inspection, and 52 counts jellyfish-like galaxies. So the Q1 scaling in round 98 does not hold, and the ring prior there rests on Lavery 2004 and the simulations alone.

## Round 119 (22 Dec 2026): Is there a public truth set of close quasar pairs in my search area?

I looked at arXiv 2611.38152 and checked whether its table is public. I got the abstract page and the PDF text, and I read the main-tier table.

**What the paper is.** Cooper et al. is not a Euclid candidate catalogue. They search quasars from SDSS, DESI and Quaia with Gaia multiplicity and DECaLS ground imaging. The abstract and Sect. 4.4 give 201 main-tier systems (two Gaia detections) and 235 additional-tier systems (one Gaia detection), 436 in total. Separations run 0.177 to 1.498 arcsec. Euclid DR1 is only a check: 44 of the 436 are covered, 40 have usable VIS data, 39 are clearly two sources and one is not clearly resolved (J094112.53+621719.4). That passage sits in the discussion after the results; I did not read the section number off the page, so UNVERIFIED.

**Is the table public?** Yes, as arXiv ancillary files for v2: https://arxiv.org/src/2611.38152v2/anc with README.txt, columns.csv, main_tier.csv, additional_tier.csv and final_candidates.csv. I found no VizieR, CDS, IRSA, Zenodo or GitHub copy. The paper only links GitHub for a colour code.

**Columns.** main_tier.csv has 29 columns, including primary_ra_deg, primary_dec_deg, secondary_ra_deg, secondary_dec_deg, separation_arcsec, redshift, projected_separation_kpc, both Gaia IDs and literature_class (dual_agn, lens, uncertain, unclassified).

**Inside RA 40-60, Dec -45 to -55.** In main_tier.csv (201 data rows) exactly one system falls inside, using primary coordinates: J035051.46-461109.4 at RA 57.7144, Dec -46.1860, separation 1.304 arcsec, z 1.46 (Quaia photometric), literature_class lens (Lemon et al. 2022 and Ducourant et al. 2026, arXiv 2603.12810). The reading was done through a page-fetch tool, not a local script, so I would rerun the box cut on the file myself before relying on "1". The additional tier (235 rows) I did not open: UNVERIFIED.

**Other papers.** The search also showed arXiv 2508.19494 (Euclid Q1 machine-learning dual AGN search, about 6,000 QSOs, mostly near 0.4 arcsec) and arXiv 2611.39459 (Euclid DR1 lensed quasars, 26 new candidates, 0.42 to 5.06 arcsec). I did not open either, so I do not know whether they have tables: UNVERIFIED.

**Result.** Public table found, but only one confirmed-type pair in my box from the main tier. It is too small to serve as a truth set alone.

- LITERATURE_ROUND_119: arXiv 2611.38152 (Cooper, Belokurov, Koposov, close dual/lensed quasar candidates): not a Euclid candidate list, candidates come from Gaia + DECaLS imaging; Euclid DR1 only used to check 40 of them; public as arXiv ancillary CSVs (main_tier.csv 201 rows, additional_tier.csv, final_candidates.csv 436), no VizieR/CDS/Zenodo found; main_tier columns primary/secondary ra/dec deg, separation_arcsec; inside RA 40-60, Dec -45 to -55: 1 main-tier system (J035051.46-461109.4, 1.30 arcsec, z 1.46, literature class lens); additional tier UNVERIFIED; other Euclid papers with tables: none opened

## Round 120 (22 Dec 2026): Two Euclid papers as truth sets of real close pairs

I tried both papers through their arXiv pages and the HTML versions. The PDFs came back unreadable, so everything below is from the HTML text, read through a page-fetch tool that summarises. I did not open any VizieR or IRSA page.

**He, Tang, Shu, arXiv 2611.39459 (DR1 lensed quasars).** Table 2 sits in the paper itself (Sect. 4 and the appendix) and lists all 26 candidates. Columns are System, RA (deg), Dec (deg), Sep_max (arcsec), plus photo-z, number of images, Einstein radius and model values. Sep_max runs from 0.42 to 5.06 arcsec, median 1.96. The appendix names accompanying files: candidate_systems.csv, candidate_members.csv, model_diagnostics.csv and parent_sample.adql. Where they are hosted I could not tell, and I found no VizieR statement: UNVERIFIED. The data come from the ESA Euclid Archive.

In the table no candidate lies at RA 40-60, Dec -45 to -55. The nearest are J0401-4409 (60.36, -44.16) and J0321-5722 (50.50, -57.37), both just outside. On MER, the pairs are generally two separate catalogue entries, each matched to a distinct image. One exception is J0602-3852, where images C and D are 0.39 arcsec apart and share one entry. Some images have no counterpart and were marked by hand.

**Ulivi et al., arXiv 2508.19494 (Q1 machine-learning dual AGN).** Of 5993 cutouts the CNN flagged 265 duals. 49 passed the cuts (Sect. 4.1), and 32 of those were visually class 0 or 1 (Sect. 4.2.3). That is the "about 32". I found no table with RA and Dec. Appendix C has only a figure of two lens candidates, and Table 3 only counts classes (about 35 foreground contaminants, about 12 below 0.45 arcsec, 3 above). There is no data availability section, and no VizieR, IRSA or ancillary file is mentioned. Whether Table 3 carries coordinates I could not tell: UNVERIFIED.

Sect. 4.4 says the MER catalogue "is not effective for binary sources at distances less than 0.8 arcsec and with flux ratios > 2". Only one third of the 32 duals have two MER entries.

The box test is UNVERIFIED for this paper, because I saw no coordinates. Q1 covers three fields, and only the southern one is near the box, so overlap would be small anyway.

**Result.** Only the DR1 paper gives a usable public table, and it has nothing in my box. The Q1 paper gives no coordinates I could find, so I would have to ask the authors.

- LITERATURE_ROUND_120: arXiv 2611.39459 (He, Tang, Shu, Euclid DR1 lensed quasars): 26 candidates in Table 2 in the paper, columns RA/Dec deg + Sep_max arcsec, range 0.42-5.06, none in RA 40-60 / Dec -45 to -55 (nearest J0401-4409 at 60.36, -44.16 and J0321-5722 at 50.50, -57.37); MER mostly two entries per pair; CSV files named in the appendix, location UNVERIFIED; arXiv 2508.19494 (Ulivi et al., Euclid Q1 ML dual AGN): no coordinate table found, no data statement, 32 visual class 0/1 duals of 49, only one third have two MER entries (Sect. 4.4); box test UNVERIFIED

## Round 121 (22 Dec 2026): Can the Euclid Deep Field South give a truth set for splits in wide data

I read the Q1 overview (arXiv 2503.15302), the DR1 overview (2611.16510) and the DR1 MER paper (2611.17832) as full text. The photometry validation paper (2611.16825) I only saw as search snippets.

**Area.** EDF-S centre is RA 61.241, Dec -48.423 (Q1 Table 1). Q1 area is 28.1 deg2. In DR1 the EDF-S deep area with maximum overlap is 27.8 deg2 in VIS and 23.2 deg2 in NISP (overview Table 3). Visits: Q1 is one visit. DR1 is 10 visits for EDF-S, each at the depth of one wide field (overview Sect. 2). DR3 plans 45 visits.

**Depth.** The Q1 text says only "single-visit depth of the EWS" and "2 mag deeper by DR3". I found no table of 5 sigma AB limits for EDF-S in VIS or NISP. MER Table 5 gives exposure time instead: wide 2.5 ks in IE and 0.35 ks in YE, JE, HE, against deep 27.0 ks and 2.8 ks (Sect. 6.1). That is about 11 times in VIS and 8 times in NISP. The 5 sigma depth versus the wide survey stays UNVERIFIED. The Fig. 9 depth plot is for EDF-N, not EDF-S.

**Wide-depth data inside the deep field.** Yes, in a stronger way than I hoped. MER Sect. 2.1 says that for the EDFs DR1 has MER data for both Deep tiles and Wide tiles (single reference observing sequence). The wide tile 102020534 lies in EDF-S and the deep tiles are separate (101 prefix, independent tiling). So I do not need to simulate wide depth, the MER wide catalogue already exists there.

**Columns.** Same pipeline, same MER output, and Sect. 6.1 matches the two catalogues directly. That the column lists are identical I did not check against the data model: UNVERIFIED.

**Wide versus deep comparison.** Only MER Sect. 6.1 and Figs. 13 and 14. Tile 102020534 against nine deep tiles: 96 704 of 114 810 wide objects (84%) match within 0.3 arcsec. Unmatched wide objects are mostly diffraction spikes, different deblending at different S/N, diffuse NIR detections and bad pixels. The text says wide is over-deblended and deep under-deblended, and that a smaller deblender scale factor can fix some cases and break others. The COSMOS paper (2611.16825) apparently calls the deep deblending configuration suboptimal and a known issue: UNVERIFIED, snippet only.

**Result.** No paper compares wide and deep detections of close pairs. The deep catalogue is under-deblended, so it is a weak truth set for splits. Better truth would be the deep VIS image itself with my own detection, or the wide split pairs checked by eye against it.

- LITERATURE_ROUND_121: Euclid EDF-S as deep truth set for wide splits: Q1 area 28.1 deg2 (Q1 overview Table 1, arXiv 2503.15302), DR1 deep area 27.8 deg2 VIS and 23.2 deg2 NISP (DR1 overview Table 3, arXiv 2611.16510); DR1 EDF-S = 10 visits, each at EWS depth, deep tiles ~27.0 ks VIS vs wide ~2.5 ks (MER DR1 Sect. 6.1, arXiv 2611.17832); DR1 has MER for both Deep and Wide tiles of the EDFs (MER Sect. 2.1); only wide-vs-deep comparison is MER Sect. 6.1 (96 704 of 114 810 wide matched within 0.3 arcsec, wide over-deblended, deep under-deblended) - no pair-level truth study found; 5 sigma EDF-S depth numbers and column identity UNVERIFIED

## Round 122 (22 Dec 2026): Using a deeper image as truth for splits in a shallower catalogue

I read the full text of Liang et al. (arXiv 2503.16680) and large parts of the DeepDISC paper (2610.10986, first 100 000 of 216 807 characters, so the results section V.4 is UNVERIFIED). For the Euclid COSMOS paper (2611.16825) I read the matching and deblending passages only.

**Matching method.** Liang et al. match the ground catalogue to HST F814W. A ground object gets one primary match, the closest HST object within 2 arcsec. Any other HST source counts as an additional match only if separation divided by the sum of the two flux radii is below 1.5, and it is at most 2 mag fainter than the ground source. The HST radius is convolved to the ground PSF first. This two-step rule stops a correctly split ground pair from being counted as a blend. They use no star or galaxy cut on the ground side before matching. Result: 17% of ground objects are unrecognized blends at i+ < 24.5 (138 844 objects). The rule is credited to Dawson et al. 2016, which I did not open.

**Rubin.** DeepDISC compares DP1 in ECDFS with CANDELS GOODS-S F160W, about 2 mag deeper, using a 0.5 arcsec match. Unrecognized blends are 14.9% (95% CI 12.5 to 17.8) for DeepDISC and 18.0% for the production catalogue. A FOF plus Hungarian grouping labels shreds and merges. Injection appears only as a cited DP1 test.

**Euclid.** The DR1 paper 2611.16825 matches MER to COSMOS2025 (JWST) at 0.1 arcsec. It finds deep MER under-deblended, with about 40% DEBLENDED_FLAG=1 among spec-z matches, but it is a photometry check, not a pair study.

**Injection.** I found it only for completeness: FENIKS (2401.03107) and the EGS HST paper (2609.16982) say pair fitting fails near 0.3 arcsec. Both are search snippets, UNVERIFIED. I found no paper that injects companions into a shallow image and scores splits against a deeper catalogue.

**Not found.** No Q1 MER or Roman/HLS validation of this kind.

- LITERATURE_ROUND_122: Deeper image as truth for close-pair splits in shallow catalogue: standard published method is catalogue matching to the deeper (HST) catalogue, two-step primary/additional match, not fake injection. Liang et al. arXiv 2503.16680: HST ACS F814W vs Subaru COSMOS, 17% unrecognized blends at i+<24.5, additional match needs sep/(rC+rH')<1.5 and m814-i+<=2 (after Dawson 2016, UNVERIFIED); DeepDISC on Rubin DP1 arXiv 2610.10986: CANDELS GOODS-S F160W (~2 mag deeper), 0.5 arcsec match, unrecognized-blend fraction 14.9% (12.5-17.8%) vs 18.0% production DP1; Euclid DR1 COSMOS check arXiv 2611.16825 uses COSMOS2025 JWST, 0.1 arcsec match, finds under-deblending but gives no pair-level truth numbers; injection papers found only for completeness (FENIKS 2401.03107, UNVERIFIED snippet); no Euclid Q1/DR1 MER split-vs-JWST pair study found

## Round 123 (22 Dec 2026): Terms for publishing derived tables from Euclid DR1

I read five pages through a fetch tool that returns summaries, not raw HTML. Every quote below is therefore UNVERIFIED against the live page and should be checked by eye before we rely on it. I am only reporting what the pages say, not giving legal advice.

**Licence.** The ESA page "Euclid DR1 Data License and Credits" says: "Euclid DR1 data is licensed with the CC BY-NC 3.0 IGO licence" and "The Euclid DR1 data are therefore open and free for non-commercial use, provided that credit is given to 'ESA Euclid/Euclid Consortium/NASA/DR1-2026.'" It points to the ESA archive Terms and Conditions, which say: "Data hosted in the ESA Space Science Archives are distributed under the CC BY-NC 3.0 IGO licence."

**Derivatives and redistribution.** Neither ESA page addresses them. The CC legal code (section 1(h)) defines an Adaptation as "a work derived from or based upon the Work, or upon the Work and other pre-existing works." Section 3(b) allows adaptations if "You clearly label, demarcate or otherwise identify that changes were made to the original Work." Section 4(b) restricts uses "primarily intended for or directed toward commercial advantage or private monetary compensation." Whether an id, ra, dec, flux table counts as an Adaptation is not stated anywhere I read.

**Zenodo and arXiv.** Nothing I read says either one is excluded or allowed. The only test on the pages is the section 4(b) wording above. I found no ESA statement about repositories.

**Acknowledgement.** "This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026," followed by https://doi.org/10.57780/esa-d079c51. The page also asks for the DOI in the bibliography and for citing the DR1 papers that describe the products used.

**Consortium policy.** A Euclid Consortium Publication Policy exists (pubs.euclid-ec.org/public). It covers authorship, opt-in and internal review for Consortium papers. I read only the first 100 000 of 104 312 characters, and it did not say whether it applies to non-members. Nothing found that says it does. The ESA DR1 page states no publication policy.

**Contact.** The DR1 page says "If you find an issue with the data, please contact the Euclid Helpdesk." The Questions and Helpdesk page gives euclid-helpdesk@cosmos.esa.int and a ticket system. Commercial licence requests go to data.licences@esa.int.

- LITERATURE_ROUND_123: Terms for publishing derived Euclid DR1 tables: ESA DR1 Data License and Credits page says DR1 is CC BY-NC 3.0 IGO, "open and free for non-commercial use" with credit "ESA Euclid/Euclid Consortium/NASA/DR1-2026"; acknowledgement sentence "This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026" plus DOI 10.57780/esa-d079c51; CC legal code s.1(h) defines Adaptation, s.3(b) requires labelling changes, s.4(b) defines NonCommercial; ESA page says nothing on derivatives or redistribution; nothing found saying Zenodo or arXiv is excluded (not stated either way); EC publication policy found but its scope for non-members is not stated; helpdesk euclid-helpdesk@cosmos.esa.int; pages read via fetch summaries only, quotes UNVERIFIED against raw text

## Round 124 (22 Dec 2026): Crowd and expert vetting routes for a handful of candidates

I searched and fetched pages through a summarising tool, so every number below is UNVERIFIED against the raw pages. I did not log in to Zooniverse.

**Space Warps Euclid.** The project is at zooniverse.org/projects/aprajita/space-warps-esa-euclid, led by Aprajita Verma (Oxford). Its results page says the Q1 search produced 497 strong lens candidates from over 800 000 classifications by more than 1 000 volunteers. For DR1 the team shows about 300 000 pre-selected images (MPG page), roughly 30 times the Q1 set per the Euclid Consortium page. Dated entries: 8 May 2026 "a million classifications for ESA Euclid DR1", 21 May 2026 Refine launched, 31 July 2026 second Classify batch, 25 November 2026 images briefly opened to visitors, not counted in the final samples. The page links Talk threads, for example one for an edge-on disk lens and one for the DR1 papers. A Talk section is listed for chatting with the team. I did not see how to submit a new object, and I did not see an object-of-the-day feature.

**Galaxy Zoo Euclid.** The ESA page speaks of tens of thousands of galaxies from more than 800 000 images, and the questions it quotes are "Is the galaxy round?" and "Are there signs of spiral arms?" The Q1 morphology paper (arXiv:2503.15310) uses 1.56 million labels from an August 2024 campaign and covers about 378 000 galaxies. I found nothing saying Galaxy Zoo Euclid classified DR1 tiles, so RA 40-60, Dec -45 to -55 is not shown as covered. I could not read the Euclid question tree, so I cannot say whether it has merger, ring or two-nuclei answers. The abstract only says the catalogue includes ongoing mergers. Talk and object-of-the-day for this project: not found.

**What a student could do.** Nothing I read describes a formal submission route. The realistic options are a Talk post on the Space Warps project with coordinates and a cutout, or an email to the science team. I did not find a contact address for the team. The Euclid helpdesk from round 123 is for data issues, not candidates. A candidate list should state that DR1 is CC BY-NC.

- LITERATURE_ROUND_124: Crowd/expert vetting routes for a few unusual Euclid candidates: Space Warps Euclid on Zooniverse (project aprajita/space-warps-esa-euclid) has Talk, Classify then Refine stages, DR1 campaign (~300 000 images, launched Apr-May 2026, 1M classifications announced 8 May 2026, Refine 21 May, public explore 25 Nov 2026); Q1 gave 497 candidates from 800 000 classifications by 1000+ volunteers. Galaxy Zoo Euclid: Q1 only found (1.56M labels, Aug 2024, 378 000 galaxy catalogue, Zoobot); no DR1 GZ tiles in RA 40-60 Dec -45 to -55 found, question tree with merger/ring/two-nuclei answers NOT found; Talk board and object-of-the-day not confirmed; all pages read via summaries, UNVERIFIED

## Round 125 (22 Dec 2026): How bright is the Infinity galaxy in the Euclid bands

I read the HTML versions of both papers through a summarising tool. The PDFs were too large to fetch. Every number below is therefore UNVERIFIED against the raw text. I did not open the tables or figures themselves.

**What the Infinity paper gives.** The paper is "The infinity galaxy: a candidate direct-collapse supermassive black hole between two massive, ringed nuclei" (van Dokkum et al., arXiv 2506.15618). In Sec. III.1 the best-fit integrated F444W magnitudes are m444 = 20.7 for the NW nucleus and m444 = 20.5 for the SE nucleus (the SE sentence was truncated in what I saw). In Sec. III.3 and Appendix A the whole system has a GALEX NUV AB magnitude of 24.7 (+-0.1). The paper uses F814W only to calibrate the Keck spectrum (Sec. II.2.1) and quotes no F814W flux. It quotes no F606W, F775W, F160W, F150W or F200W magnitudes for the system, either nucleus, or the rings. I found no Euclid fluxes.

**My own arithmetic.** With uJy = 10^((23.9 - m)/2.5):
- NW nucleus, F444W 20.7: about 19.1 uJy.
- SE nucleus, F444W 20.5: about 22.9 uJy.
- Flux ratio NW/SE: about 0.83 (SE is 1.2 times brighter) in F444W.
- Whole system, NUV 24.7: about 0.48 uJy.

**What this means for my 3, 5 and 10 uJy cuts.** Nothing. F444W sits at rest-frame 2 micron, while Euclid VIS sits at rest-frame about 0.4 micron. The nuclei are old and massive, so VIS will be much fainter than F444W. I cannot turn the F444W numbers into a VIS flux without a colour, and the paper gives none. The only hint is the NUV point, which is a blended whole-system value at far lower resolution. I will not guess a VIS number or a VIS flux ratio.

**Cosmic Owl.** The Cosmic Owl paper (arXiv 2506.10058) is titled "Twin Active Collisional Ring Galaxies with Starburst Merging Front at z=1.14". The part I read does not say it is the same object as the Infinity galaxy, and it cites the Infinity paper as related work (Sec. IV.2). It has radio, X-ray and Paalpha fluxes and no AB magnitudes in HST or JWST bands. I read only the first 100 000 characters plus a short excerpt, so this is not complete. From what I saw, I doubt these are one object. Round 108 compared both papers and found the same coordinates (RA 150.059, Dec +2.220), redshift 1.14 and AGN separation (1.17 arcsec), and the README and round 34 already treat them as one object, so I keep that reading and treat the doubt above as a gap in what I could read here.

**Next step.** Measure the nuclei myself in the Euclid VIS cutout, or look for a COSMOS-Web catalogue entry with F150W and F814W. Nothing usable was found in the papers.

- LITERATURE_ROUND_125: Infinity galaxy (arXiv 2506.15618, van Dokkum et al.) brightness: NO published HST F814W/F606W/F775W/F160W or JWST F150W/F200W magnitudes for system, nuclei or rings found; only F444W nuclei m=20.7 (NW) and 20.5 (SE) (Sec III.1) = 19.1 and 22.9 uJy (my arithmetic), flux ratio NW/SE 0.83; whole-system GALEX NUV 24.7+-0.1 = 0.48 uJy (Sec III.3/App A); VIS flux of nuclei cannot be derived, so 3/5/10 uJy cuts not testable from papers; Cosmic Owl 2506.10058 appears to be a different object (twin collisional rings, no optical/NIR photometry found); read via summarising tool, UNVERIFIED

## Round 126 (22 Dec 2026): What the public COSMOS catalogues say about the Infinity galaxy

I ran a small cone search of 3 arcsec around RA 150.0591202, Dec +2.2199215 through the IRSA TAP service (https://irsa.ipac.caltech.edu/TAP/sync). I asked for a few columns only. Magnitudes are as given in each table. The uJy values are my own arithmetic, uJy = 10^((23.9 - m)/2.5).

**COSMOS2020 Classic (cosmos2020c).** One row, id 844303, at 150.059115, +2.219933, 0.05 arcsec from the target. HSC i is 21.46 (auto) and 21.75 (3 arcsec aperture), which is 9.4 and 7.3 uJy. HSC z is 20.91 (auto), 15.7 uJy. Y 20.40, J 20.23, H 19.88 and Ks 19.43 (auto) are 25, 29, 41 and 62 uJy.

**COSMOS2020 Farmer (cosmos2020f).** One row, id 193219, at 150.059104, +2.219958, 0.14 arcsec off. HSC i 21.92 (6.2 uJy), z 21.46 (9.5), UltraVISTA Y 20.68, J 20.60, H 20.22, Ks 19.73 (19, 21, 30 and 46 uJy).

**COSMOS2015 (cosmos2015).** One row, id 607340, 0.16 arcsec off. Subaru i+ is 21.51 (auto), 9.0 uJy, and 21.82 in the 3 arcsec aperture, 6.8 uJy. Y 20.38, J 20.22, H 19.85, Ks 19.42 are 25, 30, 42 and 62 uJy.

**ACS-COSMOS F814W (acs_iphot_sep07).** Three rows within 3 arcsec. They sit 0.40, 0.66 and 1.13 arcsec from the target and are 0.83, 1.13 and 1.79 arcsec apart from each other. MAG_AUTO is 21.63, 22.21 and 22.67, which is 8.1, 4.8 and 3.1 uJy (sum about 16 uJy). All three have flags 3 (blended, with neighbours) and large radii. I read them as pieces of one extended system and not as the two nuclei. No two of them are 1.17 arcsec apart in a way I can match to the nuclei.

**The fainter nucleus against 3, 5 and 10 uJy.** The ground-based catalogues see one blended source of about 6 to 9 uJy in i. That total is below 10 uJy, so the fainter nucleus is also below 10 uJy. I cannot say whether it is above 5 or 3 uJy from these tables. If the F444W flux ratio of 0.83 held in the optical, the fainter nucleus would be about 3 to 4 uJy. That is an assumption, UNVERIFIED. The ACS pieces (3.1, 4.8, 8.1 uJy) do not settle it, because they are fragments.

**Not done.** I did not query COSMOS-Web, Euclid VIS or Y/J/H from HST. The units and aperture choices in the tables are as I read them, UNVERIFIED against the catalogue papers. Raw outputs are in the r126 folder next to this file.

- LITERATURE_ROUND_126: IRSA TAP 3 arcsec cone at Infinity galaxy (150.0591202, +2.2199215): COSMOS2020 Classic (1 row id 844303, 0.05 arcsec off), Farmer (1 row id 193219, 0.14 arcsec), COSMOS2015 (1 row id 607340, 0.16 arcsec): none resolve the two nuclei (blended single source); HSC i auto 21.46 = 9.4 uJy (aper3 21.75 = 7.3), Farmer i 21.92 = 6.2 uJy, 2015 Subaru i+ auto 21.51 = 9.0 uJy; ACS-COSMOS F814W table acs_iphot_sep07 has 3 deblended fragments (MAG_AUTO 21.63/22.21/22.67 = 8.1/4.8/3.1 uJy, flags 3, 0.4/0.66/1.13 arcsec from target) that are not clean nuclei; fainter nucleus vs 3/5/10 uJy not measurable from catalogues (UNVERIFIED guess 3-4 uJy if F444W ratio held); COSMOS-Web not tried

## Round 127 (22 Dec 2026): Looking for a space-based catalogue that resolves the two nuclei

I wanted a catalogue from HST or JWST that lists the two nuclei of the Infinity galaxy (RA 150.0591202, Dec +2.2199215, about 1.17 arcsec apart) as separate rows. I used the IRSA TAP service with a few columns only, 3 arcsec cones and short timeouts. Nothing large was downloaded.

**COSMOS-Web and COSMOS2025.** I searched the IRSA table list (TAP_SCHEMA.tables) for names and descriptions containing web, 2025, jwst, nircam, cosmos-web and cosmosweb. That returned nothing. The IRSA cosmos schema has COSMOS2015, COSMOS2020 (Classic and Farmer), the ACS morphology tables, ground-based catalogues (Subaru, CFHT, UltraVISTA, GALEX, IRAC), and image tables (candels_images, cosmos_wfc3, cosmos_nicmos, cosmos_acs_2_0). The image tables list files and are not catalogues. So COSMOS-Web and COSMOS2025 are not available through this service. I did not find a form step because there is no table to reach, so I stopped there. I did not check the COSMOS-Web project pages for a download.

**CANDELS COSMOS.** No catalogue table at IRSA, only the image list. VizieR (which would hold the Nayyeri et al. catalogue) did not answer from this machine (HTTP 000 twice), so I could not check it. UNVERIFIED either way.

**HST ACS F814W, deeper cut.** The morphology table cosmos_morph_zurich_1 gives the same three rows as round 126, at 150.059296/+2.219667, 150.059021/+2.220074 and 150.059219/+2.219967. MAG_AUTO 22.67, 22.21 and 21.66 is 3.1, 4.8 and 7.9 uJy (my arithmetic, column is AB mag). They are the same blended fragments and do not split into two nuclei.

**Estimate for the fainter nucleus.** There is no new data, so this is only my arithmetic. The F814W fragments sum to about 15.8 uJy and the ground i-band total is 6 to 9 uJy, so the fragments overcount and are not a clean flux. If the F444W ratio of 0.83 held at F814W, the fainter nucleus would be about 0.45 times the total, so 3 to 4 uJy. UNVERIFIED. That sits near the 3 uJy line, above it for the ACS total and below 5 and 10 uJy.

**Result.** Nothing found that resolves the two nuclei. The next step is the COSMOS-Web DR1 files from the project site, or my own photometry on a cutout.

- LITERATURE_ROUND_127: IRSA TAP table list searched for COSMOS-Web / COSMOS2025 / JWST / NIRCam / CANDELS catalogues at Infinity galaxy (150.0591202, +2.2199215): NONE hosted (no cosmosweb or cosmos2025 table; IRSA cosmos schema has only COSMOS2015/2020, ACS morphology tables, ground catalogues and image tables incl. candels_images, cosmos_wfc3); ACS morphology tables (cosmos_morph_zurich_1) return the same 3 F814W fragments as round 126 (21.66/22.21/22.67 = 7.9/4.8/3.1 uJy); VizieR TAP unreachable from this machine (HTTP 000), so Nayyeri CANDELS-COSMOS and any COSMOS-Web VizieR table UNVERIFIED/not tried; no space-based resolved nuclei flux found, fainter nucleus vs 3/5/10 uJy still open

## Round 128 (22 Dec 2026): Making the repo citable and archivable

I looked at what the repo already has and wrote down what I remember about Zenodo, CFF and the AAS rules. I opened no web pages this round, so every outside fact below is UNVERIFIED and has to be checked before I rely on it.

**What the repo has.** CITATION.cff exists. It has cff-version 1.2.0, message, title, type software, one author (Eicke, Erik), repository-code, license MIT, abstract and keywords. There is no .zenodo.json. The CFF file has no version, no date-released, no doi or identifiers, no orcid and no url. The package version is 0.1.0 in pyproject.toml and is not copied into the CFF file.

**CITATION.cff.** As I remember the 1.2.0 schema (https://citation-file-format.github.io/), the required fields are cff-version, message, title and authors, and type defaults to software. Version, date-released, doi and orcid are optional but recommended. What is missing for a release is version and date-released, and the doi once Zenodo gives me one. The validator is `cffconvert --validate`, which I have not run. UNVERIFIED.

**Zenodo and GitHub.** I switch the repo on at zenodo.org under Account, GitHub (https://zenodo.org/account/settings/github/). After that, publishing a GitHub release makes Zenodo archive the source zip of that tag and mint a version DOI plus a concept DOI that always points to the latest. The deposit is the whole repo at that tag, so it includes docs and tests. Metadata comes from .zenodo.json if present, otherwise from CITATION.cff, otherwise from GitHub. UNVERIFIED. The licence field of the record is only a label, but the zip carries LICENSE as well, so both should say the same.

**Euclid data and the candidate table.** The repo has no Euclid pixels, so a plain deposit is not a problem. A table of catalogue rows from DR1 is derived data under CC BY-NC 3.0 IGO. I believe the non-commercial term travels with it, Zenodo accepts such records if the licence is stated, and other astronomy repos usually give their own licence plus a line naming the source release and its terms. I did not verify any example. My README already says the table waits on the Euclid helpdesk, so I keep it out of the first deposit and add it only after the answer. Q1 may carry different terms; UNVERIFIED.

**AAS and RNAAS.** As I remember, AAS journals ask for a data availability statement and a software citation, with the deposit DOI in the reference list. RNAAS is short, about 1000 words, and also encourages a DOI for data and code. I did not open the policy pages. UNVERIFIED.

**Next.** Add version and date-released, tag v0.1.0, enable Zenodo before the release, then paste the DOI back into the CFF file.

- LITERATURE_ROUND_128: repo already has CITATION.cff (cff-version 1.2.0, message, title, type software, one author without orcid, repository-code, license MIT, abstract, keywords) and LICENSE (MIT) but NO .zenodo.json, NO version / date-released / doi / identifiers / orcid / url / codemeta in CITATION.cff; pyproject version 0.1.0 not mirrored; README licence section says code MIT, docs CC BY 4.0, Euclid DR1 CC BY-NC 3.0 IGO, derived tables wait on Euclid helpdesk; no web page opened this round, Zenodo/AAS/RNAAS/Euclid-licence points all UNVERIFIED (from memory)

## Round 129 (22 Dec 2026): Stellar contamination of close pairs

I read the MER classifier text in two papers and looked for any Euclid number on faint stars at high latitude. Short answer: the classifier text is clear, the star numbers I wanted are not in anything I opened.

**MER columns.** In the Q1 MER paper (arXiv:2503.15305) Sect. 7.4 says the star-galaxy classifier is a simple one. It uses MU_MAX minus MAG_AUTO as a stand-in for SPREAD_MODEL and interpolates a table of star and galaxy counts from pre-flight simulations. The authors state it is biased towards purity and has low completeness. Their rule of thumb for stars is I_E < 17 or POINT_LIKE_PROB > 0.96. POINT_LIKE_FLAG is that cut plus bits 1 to 4 of DET_QUALITY_FLAG equal to 0. The DR1 MERge paper (arXiv:2611.17832, Sect. 2.6.3) repeats this and says the 0.96 cut gave 99% star purity in the simulation. A lower threshold gives a more complete star sample. DR1 Sect. 3.3 compares the count of PROB > 0.96 objects with Gaia matches per tile.

**Gaia match.** Q1 propagates Gaia DR3 to the MER epoch and matches within 0.3 arcsec. The columns are GAIA_ID and GAIA_MATCH_QUALITY. That is 800 to 3000 matches per catalogue depending on latitude. Gaia only covers bright stars, so it says nothing about stars at I_E 22 to 25.

**Faint stars.** The PHZ Q1 paper (arXiv:2503.15306) compares star counts to the Besancon model and reports agreement for I_E 20 to 24, with completeness dropping fainter. In EDF-N the counts are 20 to 30% low at I_E < 23. I only saw this in a search summary, so UNVERIFIED. I found no density per square degree at b about -57 and no star fraction for 3 to 10 uJy. That flux range is I_E about 21.4 to 22.6, using AB 23.9 for 1 uJy.

**Close pairs.** I found no Euclid paper on wide binaries or stellar pairs at 0.3 to 2 arcsec. The classifier works on single objects, so a blended star pair will not look point-like and can end up as a galaxy.

**AGN and QSO.** The Q1 AGN paper (arXiv:2503.15320) uses MUMAX_MINUS_MAG for point-like selection and limits it to I_E < 21 because galaxy contamination is unknown fainter. The ultracool dwarf paper (arXiv:2503.22497) says POINT_LIKE_PROB is available only for a subset of sources. Both from the search summary, UNVERIFIED.

**Next.** Compute the star density from a Besancon or TRILEGAL run at the field centre, and say plainly that I have no Euclid-derived number.

- LITERATURE_ROUND_129: MER classifier is only MU_MAX-MAG_AUTO vs MAG lookup (Q1 arXiv:2503.15305 Sect. 7.4; DR1 MERge arXiv:2611.17832 Sect. 2.6.3), POINT_LIKE_FLAG = PROB>0.96 (99% star purity in SC8, high purity / low completeness), Gaia match max 0.3 arcsec with GAIA_ID + GAIA_MATCH_QUALITY (Q1 section before Sect. 9); no Euclid number found for star density at I_E 22-25 at b~-57 or for star fraction at 3-10 uJy (I_E 21.4-22.6), no wide-binary/0.3-2 arcsec stellar-pair study found; PHZ Q1 arXiv:2503.15306 star counts match Besancon I_E 20-24 (from search snippet only, UNVERIFIED); QSO: Q1 AGN paper arXiv:2503.15320 limits point-like selection to I_E<21

## Round 130 (22 Dec 2026): Star density from Gaia DR3 at my field

I ran small COUNT queries on the Gaia archive TAP (sync, no rows downloaded). The archive answered, but about a third of the first requests returned HTTP 503, so I retried until every count came through.

**Counts per 1 deg cone.** Centre A (RA 46.68, Dec -49.35) is at Galactic latitude b = -55.9 deg (l = 262.7). Centre B (RA 52, Dec -48) is at b = -53.2 deg (l = 258.1). Area is pi square degrees.

- G < 18: A 3035 (966 per deg2), B 3212 (1022)
- G < 19: A 4648 (1480), B 4836 (1539)
- G < 20: A 6990 (2225), B 7201 (2292)
- G < 20.5: A 8544 (2720), B 8749 (2785)
- G < 21: A 10595 (3373), B 10778 (3431)

The two fields agree within about 3%. The parallax_over_error < 5 query drops sources without a parallax, because a null fails the test. So it is not the faint tail I wanted. A at G < 18, 19, 20.5, 21 gave 349, 1148, 4362, 5750. B at G < 18, 19, 20, 20.5, 21 gave 355, 1137, 2944, 4353, 5748. I did not get A at G < 20. I trust the plain counts more.

**Caveats.** Gaia is incomplete beyond G about 20.5. At G > 19 some of the sources are galaxies and quasars, so the numbers are not pure stars. The slope between G 20 and 21 is only about 0.18 dex per magnitude.

**To I_E < 22.7.** My guess is I_E is about G minus 0.35, so 22.7 is roughly G < 23. Gaia does not reach that. Gaia-only gives about 3400 per deg2 as a lower bound. Extrapolating two more magnitudes at 0.1 to 0.15 dex per magnitude gives about 4300 to 6800. My guess is 3400 to 6800, central 5000.

**Random pairs.** A = pi(2^2 - 0.3^2) = 12.3 arcsec2. Pairs per deg2 = n^2 x A/2, with 1 deg2 = 12.96 million arcsec2. That is about 4.7e-7 x n^2.

- n = 3400: about 5.5 pairs per deg2
- n = 5000: about 12
- n = 6800: about 22

**Compared with 57.** Chance star-star pairs are about 10 to 40% of my 57 pairs per deg2, central guess 20%. Stars are clustered and wide binaries add real pairs, so this is a floor. The PSF cut removes some stars, so the pilot may see fewer. Stars are not negligible, but they do not explain 57.

- LITERATURE_ROUND_130: Gaia DR3 TAP counts in 1 deg cones (area 3.1416 deg2), G<18/19/20/20.5/21: A (46.68,-49.35) 3035/4648/6990/8544/10595 = 966/1480/2225/2720/3373 per deg2; B (52,-48) 3212/4836/7201/8749/10778 = 1022/1539/2292/2785/3431 per deg2; b = -55.9 (A), -53.2 (B); poe<5 subset only counts sources with a parallax, so it is a lower count (A G<21: 5750, B G<21: 5748); GUESS I_E~G-0.35, I_E<22.7 ~ G<23 not covered by Gaia, extrapolated 3400-6800 per deg2, random star-star pairs 0.3-2 arcsec ~5-22 per deg2 (central ~12) vs 57 in PSF-cut pilot; Gaia sources at G>19 include galaxies/QSOs

## Round 131 (22 Dec 2026): Real Gaia close pairs in my field

I counted Gaia DR3 close pairs with ADQL self-joins on the archive TAP sync endpoint. Only counts came back, no rows. The archive answered. About one in three requests returned HTTP 503, and I retried until each count came through. One first attempt with a CASE-sum wrapper got HTTP 400, so I ran one plain COUNT query per bin instead. The 0.5 deg radius worked, so I did not shrink to 0.25 deg.

**Setup.** Cone centre RA 46.68, Dec -49.35, radius 0.5 deg (area 0.7854 deg2). Both members have G < 20.5 and sit inside the cone (CONTAINS). A pair is counted once (source_id1 < source_id2). The source count is 2117, which is 2695 per deg2. That matches my round 130 value of 2720 for the 1 deg cone.

**Pairs per bin.**

- 0.3-0.5 arcsec: 1 pair, 1.3 per deg2, expected random 0.11 (0.14 per deg2), ratio 9.0
- 0.5-1.0 arcsec: 8 pairs, 10.2 per deg2, expected 0.52 (0.66 per deg2), ratio 15.4
- 1.0-1.5 arcsec: 6 pairs, 7.6 per deg2, expected 0.86 (1.10 per deg2), ratio 6.9
- 1.5-2.0 arcsec: 6 pairs, 7.6 per deg2, expected 1.21 (1.54 per deg2), ratio 5.0

There was also 1 pair below 0.3 arcsec (22 within 2 arcsec in total). Expected random uses n^2 x area_bin / 2, with 1 deg2 = 12.96 million arcsec2.

**Against my shuffle result for VIS pairs (0.18, 1.25, 1.83, 1.92).** They do not look alike. Gaia is above random in every bin, by 5 to 15 times, and the ratio falls with separation. My shuffle ratios rise with separation and stay near or below random at the smallest bins.

**What I make of it.** The Gaia excess is most likely real physical binaries and some galaxy or quasar pairs, plus a few spurious Gaia duplicates. That is a guess. The counts are tiny, so each ratio has a Poisson error of 40 to 100 percent. The 0.3-0.5 bin rests on one pair. Gaia also loses pairs below about 0.5 to 0.6 arcsec, so that bin is not comparable to VIS anyway.

**Takeaway.** At G < 20.5 the sky holds about 27 real pairs per deg2 between 0.3 and 2 arcsec in Gaia. That is roughly 7 times random, and far fewer than the 57 per deg2 in my pilot. I would not read the shuffle ratios as a Gaia-style excess.

- LITERATURE_ROUND_131: Gaia DR3 self-join counts, 0.5 deg cone (46.68,-49.35), area 0.7854 deg2, G<20.5 both, N=2117 (2695 per deg2); pairs 0.3-0.5/0.5-1/1-1.5/1.5-2 arcsec = 1/8/6/6 (1.3/10.2/7.6/7.6 per deg2); random expected 0.11/0.52/0.86/1.21 in cone (0.14/0.66/1.10/1.54 per deg2); obs/exp 9.0/15.4/6.9/5.0 (Poisson errors huge); 1 more pair <0.3; no shuffle-like ratios, Gaia shows real-binary excess, not 0.18/1.25/1.83/1.92; full 0.5 deg radius answered, no shrink needed

## Round 132 (22 Dec 2026): How much pair excess is just galaxy clustering?

I looked for published small-scale w(theta) at 1-2 arcsec for galaxies at I_E 21-23, z about 0.5-1.5. I found nothing that measures exactly that, so what follows is partly my own extrapolation.

**What I opened.**

- arXiv 2511.22732 (EMU and Euclid, Q1): a radio-optical cross-correlation in harmonic space, 8 sigma detection. It gives no w(theta) at arcsec scales, so it does not help here.
- Infante, de Mello and Menanteau, astro-ph/9608037: CTIO fields, 2.31 deg2, 19 < m_R < 21.5, mean z about 0.35. They see an excess at 2-6 arcsec at about 5 sigma above the large-scale power law. Their small-scale fits need r0 5.1 h^-1 Mpc with strong evolution, or r0 7.3 with none, at about 19 h^-1 kpc. The abstract gives no slope.
- Ye et al., 2507.02515 (HSC/COSMOS Lyman-break galaxies, z 3-5): the slope steepens below about 3 arcsec, and the authors drop the first three points (2.6-3.1 arcsec, 20 kpc) from their halo fits. The 1-halo term hands over to the 2-halo term near 10-20 arcsec. I could not read the last part of the page, and the w values are only in figures.
- Ishikawa et al., 1912.05668 (HSC, 145 deg2, 0.3 < z < 1.4): satellite fraction about 20 percent at z below 1. I saw no small-scale numbers.

**Not opened (UNVERIFIED).** No COSMOS, CFHTLS, CANDELS or JWST paper with w at 1-2 arcsec reached me. Any amplitude and slope I would quote for those is from memory and I do not trust it.

**My number.** Take the usual faint-galaxy fit w = A theta^-0.8 with A near 1e-3 to 4e-3 for theta in degrees. At 1-2 arcsec that gives w of roughly 0.5 to 2.5. Allowing for the steeper 1-halo slope (about -1 to -1.2), I put w at 1-2 arcsec between 0.3 and 3, so E = 1 + w between 1.3 and 4. This is UNVERIFIED.

**Can clustering alone explain E of 1.5-1.9?** Yes, plausibly. That E (w of 0.5-0.9) sits inside my range, and the 1-halo regime at these separations (under 15 kpc at z about 1) is where excess is expected. It is not shown, though, because my range is wide and I have no measurement at this depth. Blending and deblending losses below about 1 arcsec would pull E down, and stars or lens candidates would push it up.

- LITERATURE_ROUND_132: pair excess E=1+w; no paper found with w(1-2") for I_E 21-23 z0.5-1.5; opened: Infante+ astro-ph/9608037 (m_R 19-21.5, <z>~0.35, 2-6" excess ~5 sigma over large-scale extrapolation, r0 5.1 h^-1 Mpc eps -2.4 or r0 7.3 eps 0, ~19 h^-1 kpc), Ye+ 2507.02515 (COSMOS LBGs z3-5, fits drop points <2.6-3.1", steeper slope below ~3", 1-halo to 2-halo near 10-20"), Ishikawa+ 1912.05668 (HSC 145 deg2, satellite fraction ~20% at z<1; no small-scale numbers seen); 2511.22732 (EMU x Euclid Q1) is harmonic-space, no w at arcsec; my own estimate w(1-2")~0.3-3 (E 1.3-4, UNVERIFIED extrapolation); clustering alone cannot be ruled out for E 1.5-1.9, plausible but not demonstrated

## Round 133 (22 Dec 2026): How published pair and merger searches measure completeness and false positives at 1-2 arcsec

I wanted a completeness number I can quote for my own detector at 1 to 2 arcsec separation. I read what I could open. I found no paper that gives a completeness or false-positive rate for pairs at 1 to 2 arcsec in space-based imaging as a function of separation. What I found is below, and the gap is the main result.

1. **Euclid Q1 CNN mergers (La Marca et al., arXiv 2503.15317).** I read the HTML in two chunks and skipped the last 25000 characters. The CNN is trained on mock Euclid IE images from IllustrisTNG. The test set has 61,697 galaxies, balanced to 50% mergers for the metrics (Sects. 2.2, 3.1). For the merger class, precision is 0.80, recall 0.68 and F1 0.74 (Table 2). For non-mergers, precision is 0.72 and recall 0.83. Sect. 5.3 uses purity as precision and completeness as recall. The merger threshold is a score of 0.59, chosen to keep merger precision at or above 0.80. Between 0.35 and 0.59 galaxies stay unclassified (36.2% of the sample). The paper says that most merger-classified galaxies are pairs with visible close companions (Fig. 3), but I found no performance as a function of pair separation. The cutouts are 80 x 80 pixels of 0.1 arcsec (8 arcsec). Two close galaxies, if both were detected, were treated individually and not as one system (Sect. 3.1). So this is a number from simulated mergers of any kind, not for 1 to 2 arcsec pairs. I did not find a visual comparison in the part I read. Appendix A (Zoobot comparison) was not in the text I got.

2. **COSMOS-Web CNN mergers (La Marca et al., arXiv 2602.19997).** I read the first 100000 of about 210000 characters. Three authors visually inspected 2,000 galaxies. They kept a galaxy only if all three agreed, which gave 891 non-mergers and 378 mergers, with a balanced test set. On that visual truth the combined CNN (merger only if both the TNG-trained and Horizon-AGN-trained networks agree) has precision 0.876 and recall 0.897 for mergers (Table 2). The single networks have recall 0.70 and 0.66. Merger precision was kept above 0.80. The sample is 13,789 galaxies at S/N above 10, of which 2,276 are mergers, 6,009 non-mergers and 5,504 unclassified. The paper states no completeness or contamination for close pairs and nothing at small arcsecond separations. The only arcsecond numbers are a 1 arcsec X-ray match radius and a 6.5 arcsec exclusion radius for mock placement. It says visual classification suffers from low accuracy and incompleteness, citing Huertas-Company et al. 2015, which I did not open. The visual test set is a useful design to copy, but the visual truth is only as good as three people agreeing, and it was not tested at 1 to 2 arcsec.

3. **HST COSMOS pairs (Xu et al., arXiv 1109.3693).** I read this one as text from the PDF, Sects. 2, 3.1, 3.2 and Appendix A. It is the only paper I opened that quantifies the 1 to 2 arcsec regime, and it does it for a ground-based photo-z catalogue, not for HST detection. The photo-z catalogue has a common PSF of 1.5 arcsec FWHM, so pairs below about 2 arcsec are incomplete. They use the HST ACS lensing catalogue to count pairs the photo-z sample missed (47 single photo-z ACS pairs). The incompleteness is 0.01 +- 0.01, 0.06 +- 0.03, 0.08 +- 0.03 and 0.20 +- 0.04 in four redshift bins (Sect. 3.1, Appendix A). At z above 0.5 their 5 h^-1 kpc lower bound corresponds to about 1 arcsec. Their random-placement Monte Carlo (100 runs, 138,001 galaxies in 1.7 deg2) predicts 103.3 +- 7.0 spurious pairs below 2 arcsec, and they count 118 confirmed spurious photo-z pairs in the very close ACS pairs. For artefacts, they visually inspected 335 pair candidates on ACS F814W and found 14 spurious. Eight had wrong astrometry and six were pieces of single large discs. That is 4.2% by my arithmetic. Their false-positive handling is a shuffle test plus visual inspection, which is the same idea as my shuffle rounds.

4. **Other papers, UNVERIFIED.** Duan et al. (arXiv 2407.09472) is a JWST pair-fraction paper at 20 to 50 kpc that corrects for detection incompleteness using the JAGUAR simulation. I only saw it in a search snippet, and it does not list COSMOS-Web among its fields. UNVERIFIED. The Euclid Q1 close-encounter and radio paper (arXiv 2511.02970) uses the same CNN, but I only read its abstract page. I could not confirm how a close encounter is defined or any reliability numbers. UNVERIFIED. The 80% purity and 45% completeness design goal for Euclid spectra is already in round 117 and is not a pair number. The Q1 MER paper (arXiv 2503.15305) says deblending parameters were validated on the True Universe simulation. I saw that only as a snippet, so UNVERIFIED, and round 101 already covers MER.

5. **What I can quote for my detector.** Nothing published gives me a completeness for 1 to 2 arcsec pairs in VIS. The numbers I may quote with a source are these. The Euclid Q1 CNN has merger recall of 0.68 at precision 0.80 on simulated mergers (2503.15317). The COSMOS-Web combined CNN has recall about 0.90 at precision about 0.88 on a three-person visual truth set (2602.19997). Neither says anything about pair separation. The HST pair study gives an incompleteness of 0.01 to 0.20 below 2 arcsec for a 1.5 arcsec PSF catalogue (1109.3693). That is not transferable to VIS, because VIS has FWHM about 0.16 arcsec (round 101 and the Q1 VIS paper), so it only shows the size of the effect for a worse PSF. I should state my own completeness as measured, not borrowed. That means injecting fake companions at 1.0, 1.5 and 2.0 arcsec with a range of flux ratios, running the full detector, and quoting recovery with a binomial error. This is the method I already set out in round 100.

6. **How I would build the false-positive rate.** I would follow Xu et al. and the COSMOS-Web design. First, the shuffle test for chance pairs. Second, a visual truth set where several people must agree. Third, precision and recall against that set, with a threshold chosen to hold precision at a stated floor (0.80 in both La Marca papers). I should report the recall at that precision and say which separation bins the truth set covers. If the truth set has only a handful of 1 to 2 arcsec pairs, the error bar will be large, and I should say so.

- LITERATURE_ROUND_133: no paper opened gives completeness or false-positive rate vs separation for 1-2 arcsec pairs in space imaging; Euclid Q1 CNN mergers (arXiv 2503.15317, La Marca) merger precision 0.80 recall 0.68 F1 0.74 on 61,697 TNG mock test galaxies balanced 50/50, threshold 0.59, 36.2% unclassified, no separation dependence, 0.1 arcsec pixels 8 arcsec cutouts, Appendix A Zoobot comparison not read; COSMOS-Web CNN (arXiv 2602.19997, La Marca) vs 3-author unanimous visual truth (891 non-merger, 378 merger of 2,000 inspected) combined CNN precision 0.876 recall 0.897 acc 0.885, singles recall 0.70/0.66, 13,789 galaxies S/N>10 (2,276 mergers/6,009/5,504 unclassified), no pair-separation numbers, only first 100k of 210k chars read; Xu et al. HST COSMOS pairs (arXiv 1109.3693, read in PDF text) photo-z catalogue 1.5 arcsec PSF incomplete below ~2 arcsec: 0.01/0.06/0.08/0.20 (+-0.01/0.03/0.03/0.04) in four z bins from 47 ACS single photo-z pairs, MC spurious 103.3+-7.0 vs 118 confirmed, 14 of 335 ACS-inspected candidates spurious (4.2%, 8 astrometry, 6 disc pieces); UNVERIFIED snippet-only: Duan JWST pair fractions arXiv 2407.09472 (JAGUAR completeness, COSMOS-Web not in fields), Q1 close-encounter radio arXiv 2511.02970 (abstract only), MER True Universe deblend validation arXiv 2503.15305; no quotable VIS 1-2 arcsec completeness, measure own by injection at 1.0/1.5/2.0 arcsec with several flux ratios, hold precision floor 0.80 like La Marca

## Round 134 (22 Dec 2026): How many figure-eight candidates could be dual-AGN collisions?

I looked for published dual-AGN fractions at z about 1 to 1.5 and at separations of 1 to 2 arcsec (about 8 to 17 kpc there). I read the abstract pages of three papers and one HTML paper in part. I found no paper that gives a dual-AGN fraction for ordinary galaxies at that redshift and separation, so the prior below is my own bracket from the numbers I did read.

1. **Euclid Q1, dual AGN in low-mass galaxies (Mezcua et al., arXiv 2604.13170).** I read the abstract only. It reports 9 candidates in galaxies below 1e10 solar masses, at projected separations of about 20 to 51 kpc, and 49 more in more massive galaxies. The dual-AGN fraction is 0.1% for the low-mass galaxies. It uses Euclid Q1 data with DESI spectra, LOFAR high-band radio, and X-ray and mid-infrared counterparts, at z of about 1 or below. The abstract gives no arcsecond values and no fraction for the massive sample. The separations are well above my 1 to 2 arcsec range, so this is a wide-pair number.

2. **Euclid sub-arcsec dual and lensed AGN (arXiv 2508.19494).** I read the abstract page. A CNN searches around about 6,000 known quasars in Q1 for companions down to about 0.15 arcsec. The dual candidate fraction is about 0.25% at about 0.4 arcsec (about 3 kpc at z = 1). Above 0.5 arcsec (about 4 kpc at z = 1) most pair candidates are likely contaminants, mainly stars. Below 0.5 arcsec contamination is expected to be under 20%. The abstract gives no completeness, purity or total candidate count. This is a fraction of quasars, not of galaxies, and it covers 0.15 to 0.8 arcsec, which is below my range.

3. **COSMOS-Web dual and offset AGN (Li et al., arXiv 2405.14980).** I read the first 100,000 of about 109,500 characters of the HTML. The parent sample is 571 Chandra X-ray AGN with L_X above about 1e42 erg/s. Companions must lie within about 15 kpc (the paper says about 1.8 arcsec at z of about 2) and have a stellar mass ratio above 1:6. That leaves 89 companions around 78 AGN: 59 dual and 30 offset candidates. After probabilistic pair counting about 28 dual and 10 offset remain, which is about 38 of 571, or about 6.6% by my arithmetic. The pair fraction rises from about 4.5% at z of about 0.5 to about 22.9% at z of about 4.5, and the paper calls that trend tentative. The z of 1 to 1.5 value is only in Fig. 8, which I could not read, so I cannot quote it. No pairs were found below about 2 kpc. This is a pair fraction among X-ray AGN hosts. Duals here are defined by an AGN component in the SED fit of the companion (delta BIC above 10), not by a second X-ray source.

4. **The Infinity galaxy itself (van Dokkum et al., arXiv 2506.15618).** I saw this only through search snippets and the Yale and NASA pages, so UNVERIFIED. The snippets say z = 1.14 and a figure-eight shape with two ringed nuclei. They also say the AGN sits between the two nuclei in both position and velocity. If that is right, the Infinity galaxy is one AGN between two collided nuclei and is not a dual-AGN system. That matters for my prior, because my candidates are then closer to "collision with at most one AGN" than "two AGN".

5. **What I can state as a prior.**
- Dual AGN among all galaxies is small in the published numbers I read: 0.1% for low-mass galaxies at 20 to 51 kpc (2604.13170) and about 0.25% of quasars at about 0.4 arcsec (2508.19494). Neither is for 1 to 2 arcsec at z of 1 to 1.5.
- Among X-ray AGN at z up to about 4.5, about 6.6% have a dual or offset companion within 15 kpc (2405.14980). Only a small share of galaxies host such an AGN, so the share of all galaxies is far below 6.6%.
- Taking those as an order-of-magnitude bracket, I would expect well under 1% of figure-eight candidates to be two-AGN collisions if they were a random galaxy sample. This is my own bracket, UNVERIFIED as a number. My candidates are selected as interacting systems, which raises the rate by an unknown factor. I found no paper that gives the AGN rate among close-pair or merger-selected systems at z of 1 to 1.5, so I cannot say by how much.
- For my current counts, if I have N candidates, a prior of 0.1 to 1% means about 0.001 N to 0.01 N dual-AGN collisions. For N = 100 that is about 0.1 to 1 object. I would say "at most a few, probably none" and not state a tighter number.

6. **What would turn this into a measurement.** A check against Euclid-covered X-ray and radio catalogues (eROSITA, LOFAR, and the Q1 mid-infrared counterparts used in 2604.13170) for each candidate would give a count of AGN-hosting candidates directly. I did not do that here, and it needs no new downloads beyond catalogue cross-matches I would do later. Li et al. also suggest the JWST route (SED fit for an AGN component), but my candidates have VIS only, so I cannot copy it. Round 135 read the full text and found that the two discovery papers disagree on one AGN versus two; see round 135.

- LITERATURE_ROUND_134: no paper read gives dual-AGN fraction for galaxies at z 1-1.5, 1-2 arcsec; Euclid Q1 dual AGN low-mass (arXiv 2604.13170, abstract only): 9 low-mass candidates 20-51 kpc, 0.1% fraction, +49 massive, z<~1, DESI+LOFAR+X-ray+MIR; Euclid sub-arcsec CNN (arXiv 2508.19494, abstract only): ~6000 Q1 quasars, ~0.25% dual candidates at ~0.4 arcsec (~3 kpc at z=1), min 0.15 arcsec, >0.5 arcsec mostly contaminants, <0.5 arcsec contamination <20%; COSMOS-Web (Li+ arXiv 2405.14980, read 100k of 109.5k chars): 571 Chandra AGN, 59 dual + 30 offset candidates <15 kpc (~1.8 arcsec at z~2), ~28 dual + 10 offset after pair counting (~6.6%, my arithmetic), 4.5% at z~0.5 to 22.9% at z~4.5 tentative, z 1-1.5 value only in Fig. 8 unread, none <2 kpc; UNVERIFIED snippet-only: Infinity galaxy (arXiv 2506.15618) z=1.14, single AGN between two nuclei, so not a dual AGN; my prior: well under 1% of random galaxies, rate for merger-selected candidates unpublished, for N=100 expect ~0.1-1 dual-AGN object (my bracket, UNVERIFIED)

## Round 135 (22 Dec 2026): Where is the AGN in the Infinity galaxy, and how far apart are the two nuclei?

I opened the arXiv HTML full text of both papers through WebFetch. For 2506.15618 I read the whole text in two passes. For 2506.10058 the fetch returned the first 100,000 of about 146,000 characters, so the last third is UNVERIFIED. I did not use the PDFs, because both were too large to fetch.

1. **Where the AGN sits (van Dokkum et al., arXiv 2506.15618, Sec. III.3 and III.4).** The AGN is between the two nuclei and not on either one. The X-ray, radio, high-ionization optical emission and the radial velocity all trace that region, which the paper calls the infinity-centre. The VLA 3 GHz centroid lies within about 0.1 arcsec of the brightest pixels there, and the radial velocity falls between those of the two rings. So the paper describes one active black hole in the middle, not two.

2. **Separation in van Dokkum et al.** The abstract gives a projected separation of about 10 kpc. Sec. IV.3 gives about 15 kpc deprojected, assuming round rings inclined by about 40 degrees. No arcsec value for the nucleus separation appears in the text I read. The text also gives no total extent in arcsec: it names an elongated structure of about 10 kpc between the nuclei (Sec. III.5). The effective radii are 0.11 arcsec for the NW nucleus and 0.052 arcsec for the SE nucleus (about 0.9 and 0.4 kpc, Sec. III.1). The "about 40 kpc" in the text belongs to another object, II Hz 4, not to this galaxy.

3. **Dual AGN wording in van Dokkum et al.** The paper does not call it a dual AGN. The word "dual" appears once, in footnote 2, where it describes the dual-ring morphology that gave the nickname. Sec. IV.2.3 says both nuclei may host very massive black holes, but that AGN activity in them would need radio or spectroscopic confirmation. The paper does not cite Li et al. (not in the text or the reference list as far as the fetch showed).

4. **The Cosmic Owl paper (Li et al., arXiv 2506.10058).** The title is "The Cosmic Owl: Twin Active Collisional Ring Galaxies with Starburst Merging Front at z=1.14". It says that van Dokkum et al. found the same target independently and called it the infinity galaxy. Both agree on z = 1.14, a stellar mass of about 3e11 solar masses and a head-on collision that made two rings. So the Owl is the Infinity galaxy, one object, not a second system.

5. **Separation in the Owl paper (Sec. III.2).** The two AGN are 1.17 arcsec apart in projection, which is 9.62 kpc, at 8.225 kpc per arcsec. Each ring is about 1 arcsec across, about 8 kpc. The Discussion says "ring radius of about 8 kpc", which contradicts that; the Summary supports diameter, so I take diameter. The 9.62 kpc fits the 10 kpc of the other paper.

6. **Where the AGN sit in the Owl paper, and the dual wording.** Here the AGN are in the two nuclei: broad Paschen-alpha with FWHM of about 2953 km/s in the SE eye and about 2018 km/s in the NW eye, from the COSMOS-3D grism spectrum. Black hole masses are about 6.7e7 (SE) and 2.6e7 (NW) solar masses. The paper calls it a galaxy-scale binary AGN (Sec. III.2) and a galactic-scale binary AGN (Summary), and says an earlier X-ray study called it a candidate kpc-scale dual AGN. The beak between the eyes has no confirmed AGN; the authors say a third black hole cannot be ruled out until better radio data exist, but they argue none is needed.

7. **The two papers disagree on the AGN position.** Van Dokkum et al. say one AGN between the nuclei (and propose a third black hole formed by direct collapse). Li et al. say two AGN, one in each nucleus, and attribute the beak to a starburst merging front plus a jet shock. The 1.17 arcsec is the distance between the two eyes in the Owl paper, and in the Infinity paper it is a nucleus-to-nucleus distance only by inference from the kpc value (about 10 kpc is about 1.2 arcsec at 8.2 kpc per arcsec, my arithmetic).

8. **What I wrote in docs/STATUS.md and docs/RESULTS.md.** The exact phrase "AGN 1.17 arcsec apart" does not occur in either file. It occurs in docs/LITERATURE.md (round 71, round 108 and other lines). STATUS.md line 22 (2026-12-16) says "the Cosmic Owl is the Infinity galaxy itself (z 1.14, cores 1.17 arcsec apart, about 12 VIS pixels)". That agrees with both papers on identity, z and the 9.6 to 10 kpc scale. The only issue is that "cores" hides the disagreement: 1.17 arcsec is the Owl paper's AGN-to-AGN value, and the Infinity paper puts its AGN between the cores. 12 VIS pixels is 1.17 arcsec at 0.1 arcsec per pixel, which is my arithmetic.

9. **Statements that disagree with the papers, or that I cannot support.**
- STATUS.md line 22 treats "cores 1.17 arcsec apart" as settled. Paper I gives no arcsec value, and the kpc value is projected 10 kpc (15 kpc deprojected). Fix: say "nuclei about 1.17 arcsec (9.6 kpc) apart in projection, from Li et al."
- RESULTS.md line 58 says MER lists three sources within 1.1 arcsec and that the outer two are 1.4 arcsec apart. That is a catalogue result and not a paper number. It is 0.2 arcsec wider than the 1.17 arcsec of the Owl paper, so it is not the same quantity; no change needed, but I should not mix them.
- RESULTS.md line 84 says the 45 Myr age is "50 Myr in paper I, 38 Myr for the Cosmic Owl". I did not find the ages in the parts I read, so this is UNVERIFIED in this round.
- Any place in my notes that says the Infinity galaxy hosts a dual AGN or two AGN is wrong for paper I. Round 134 point 4 said "one AGN between two collided nuclei, so not a dual-AGN system"; that now has full-text support from Sec. III.3, III.4 and IV.2.3. It holds for paper I only. Li et al. do call it a binary AGN.
- Round 134 point 5 treats the Infinity galaxy as one AGN between nuclei. For the dual-AGN prior I should say that the literature is split: one AGN (paper I) or two (Li et al.).
- I found no size of the Infinity galaxy in arcsec in either paper. The only size statements are 1 arcsec per ring and about 1.17 arcsec between the AGN (Li et al.), and about 10 kpc projected (paper I). Anything in my notes that quotes a total extent in arcsec is mine, not from the papers.

- LITERATURE_ROUND_135: Infinity galaxy full text read (HTML, arXiv 2506.15618): single AGN BETWEEN the two nuclei (X-ray, radio, high-ionization optical, velocity; VLA centroid within ~0.1 arcsec of brightest pixels, Sec. III.3/III.4); nuclei ~10 kpc projected (abstract), ~15 kpc deprojected at ~40 deg inclination (Sec. IV.3), no arcsec value given; not called dual AGN ("dual" only in footnote 2 for dual-ring morphology), nuclei may host SMBHs needing confirmation (Sec. IV.2.3); does not cite Li et al.; Cosmic Owl (Li et al., arXiv 2506.10058, first 100k of ~146k characters read, rest UNVERIFIED) is the same object, two AGN in the two eyes 1.17 arcsec = 9.62 kpc apart (Sec. III.2, 8.225 kpc/arcsec), rings ~1 arcsec (~8 kpc) across (Discussion says radius, inconsistent), called binary AGN, beak no confirmed AGN; papers disagree on AGN position; docs: "AGN 1.17 arcsec apart" is not in STATUS.md or RESULTS.md, only LITERATURE.md; STATUS.md line 22 "cores 1.17 arcsec apart" should be attributed to Li et al.; paper ages 50 and 38 Myr in RESULTS.md line 84 UNVERIFIED here

## Round 136 (22 Dec 2026): Is the 45 Myr an age or a time since collision?

1. I found the claim in docs/RESULTS.md line 82 ("the age of the Infinity galaxy, 38 to 50 Myr in the literature") and line 84 ("the age of the Infinity galaxy (50 Myr in paper I, 38 Myr for the Cosmic Owl)"). The task also calls these "ring ages", but the repo text says "age of the Infinity galaxy".
2. Paper I (van Dokkum et al., arXiv 2506.15618, HTML full text, Sec. IV.3) gives 50 Myr as the time since the collision, not a ring age. The sentence I read says "We can use the deprojected geometry to estimate Δt, the time that has elapsed since collision." The result is Δt ~ 50 Myr for a deprojected separation of 15 kpc (deprojected velocity difference about 260 km/s, rings assumed round, axis ratio about 0.77, inclination about 40 deg). The paper says this is consistent with typical collisional-ring formation timescales in simulations.
3. Paper I states its assumptions in the same section: the [O II] velocities of the two sides stand in for the nuclear velocities (not expected to be exact), and the nuclei have not yet turned around. 50 Myr appears twice in the paper (Sec. IV.3, also as the black-hole growth interval and "stochastic over the past ~50 Myr"). 38 Myr does not appear in paper I.
4. Paper II (Li et al., arXiv 2506.10058, the Cosmic Owl, which is the same object) gives 38 Myr in Sec. IV.1: "Assuming a relative velocity of ~250 km s-1 (derived from the CO(4-3) line FWHM) and a projected separation of 9.62 kpc as the actual distance, the collision is estimated to have occurred approximately 38 Myr ago, aligning with the starburst timescale." So it is also a time since collision, from the projected separation taken as the real distance. My check: 9.62 kpc / 250 km/s is about 38 Myr, which matches.
5. Paper II also says collisional rings dissipate "within a few hundred million years" (Sec. IV.1), and its SED fit allows a late starburst in the last 20 Myr (Sec. III.1). It quotes 50 Myr and 225 km/s for Arp 147's collision timescale and ring expansion, which is another system and not the Infinity galaxy.
6. So the 38 and 50 Myr in the repo are correct as numbers, but they are collision times from nuclear separation over velocity, not ring ages and not visibility windows. The two estimates are not independent: same object, different separation (9.62 kpc projected vs 15 kpc deprojected) and similar velocity (250 vs 260 km/s). The 50 Myr is "~50", and 15 kpc over 260 km/s is nearer 56 Myr, so I would not read the 12 Myr gap as a real range.
7. Read status: paper I read in full via HTML (summary of Sec. IV.3 paragraph; the fetch tool would not return that paragraph verbatim, so the sentences in point 2 are partly paraphrase and only the first sentence is quoted exactly). Paper II: first 100000 of about 146000 characters read; the rest is the reference list, which I did not read in full. Paper II sentences quoted in point 4 and point 5 are verbatim fragments. Any other Myr statement in paper II beyond Sec. III.1 and IV.1 is UNVERIFIED.
8. Proposed replacement sentence for RESULTS.md line 84 (first sentence): "The 45 Myr stays the headline, but it is a time since collision for the Infinity galaxy, taken from the two papers (about 50 Myr in paper I, from a deprojected nuclear separation of 15 kpc and a velocity difference of about 260 km/s; 38 Myr in the Cosmic Owl paper, from a projected separation of 9.62 kpc and about 250 km/s), not a ring age and not a measured visibility window." For line 82 I would change "the age of the Infinity galaxy, 38 to 50 Myr in the literature" to "the time since collision of the Infinity galaxy, 38 to 50 Myr in the two discovery papers, both from separation over velocity".

- LITERATURE_ROUND_136: RESULTS.md lines 82/84 "age of the Infinity galaxy, 50 Myr paper I, 38 Myr Cosmic Owl" checked against full text: numbers correct but both are time since collision (separation/velocity), not ring ages; paper I (2506.15618 Sec. IV.3) dt ~50 Myr from 15 kpc deprojected, ~260 km/s, ~40 deg inclination, nuclei assumed not turned around; Li et al. (2506.10058 Sec. IV.1) 38 Myr from 9.62 kpc projected, ~250 km/s CO(4-3) FWHM; same object, not independent; Li says rings dissipate within a few hundred Myr; paper I full text read (Sec. IV.3 paragraph only paraphrased by the fetch tool), Li first 100k of ~146k chars read, remainder is references; anything else UNVERIFIED; corrected sentence for RESULTS.md line 84 given in round136.md point 8; nothing edited in repo

## Round 137 (22 Dec 2026): Do "cores of 0.16 to 0.5 uJy" and "6 to 9 uJy in i" conflict?

I wanted to know where the 0.16 to 0.5 uJy in docs/RESULTS.md comes from and whether it can sit next to the 6 to 9 uJy of the ground catalogues. Short answer: they are different bands and apertures, so they do not conflict, but the first one is a PSF flux and is probably a poor measure of how bright the cores are.

1. **Where the number comes from.** It is one query of euclid_dr1_mer_catalogue_deep_mode on 16 Dec (docs/STATUS.md, entry "Infinity galaxy in the DR1 catalogue"; docs/RESULTS.md section 2, line 58; docs/FAINT_END.md line 7). The column is flux_vis_psf, a VIS-band PSF flux in uJy, with 0.26 uJy at 0.17 arcsec, 0.50 uJy at 0.40 arcsec and 0.16 uJy at 1.05 arcsec from 150.0591, +2.2199. The same column is the default in scripts/scan_dr1.py (FLUX_COL = "flux_vis_psf"), so the 3 uJy floor is a floor on that column. The repo says the I_E reading is an assumption and the aperture may not match the survey depth (RESULTS.md line 58, FAINT_END.md line 75). I did not find an aperture radius for flux_vis_psf in the repo, so the aperture is a PSF model, not a fixed circle.
2. **Where the 6 to 9 uJy comes from.** Round 126 (IRSA TAP at the same position): HSC i auto 21.46 = 9.4 uJy and 3 arcsec aperture 21.75 = 7.3 uJy; Farmer i 21.92 = 6.2 uJy; Subaru i+ auto 21.51 = 9.0 uJy and 3 arcsec 21.82 = 6.8 uJy. These are ground-based, one blended source, whole system, i band (about 0.77 micron), auto or 3 arcsec apertures. The VIS band is broader (about 0.55 to 0.9 micron), so the bands overlap but are not equal.
3. **They differ by a large factor.** The three VIS sources sum to about 0.9 uJy and the whole-system i fluxes are 6 to 9 uJy, a ratio of about 7 to 10 (my arithmetic). A band or colour difference between VIS and i cannot explain a factor of 7 to 10 for an object this red (A_V about 2 per paper I, Sec. III.1, where I read it as moderately red but not extreme, my reading). So I read the gap as mainly aperture: a PSF flux fits a point-source model to rings about 1 arcsec across, and counts only the compact part. UNVERIFIED, I have not measured it. Round 126 also lists the HST F814W catalogue split into three fragments with MAG_AUTO fluxes 8.1, 4.8 and 3.1 uJy (flags 3, not clean nuclei), which are in the 3 to 8 uJy range and so also point away from 0.16 to 0.5 uJy being the total light of a core. That sum overlaps the ground values, so the fragments are probably not independent; UNVERIFIED.
4. **What the two papers give (full text via WebFetch).** Neither gives VIS, F814W or i photometry for the nuclei. Paper I (2506.15618) never mentions Euclid and gives no F814W, F115W, F150W or F277W magnitude. Its only nuclear photometry is GALFIT Sersic fits to F444W (Sec. III.1): NW m = 20.7 and SE m = 20.5 AB, model-integrated. By AB = 23.9 - 2.5 log10(flux in uJy) that is about 19 and 23 uJy at 4.4 micron, so about 42 uJy together (my arithmetic). That is a much redder band, so it says only that the nuclei are not faint objects. The stellar masses (8e10 NW, 1.8e11 SE) come from SED fits in 0.5 arcsec circular apertures on HST plus JWST, but the per-band fluxes are not in the text. The only whole-galaxy total is GALEX NUV AB 24.7 (Appendix A). The Owl paper (2506.10058, first 100,000 of about 146,000 characters) uses Kron photometry (k = 2.5) on PSF-matched NIRCam for the whole system as one composite source, with values only in a figure. It mentions HSC grizy and COSMOS2020, but gives no numbers and does not mention F814W or Euclid. So no paper I read gives a flux in VIS or a band near it for either nucleus. The last 46,000 characters of the Owl paper are UNVERIFIED.
5. **Verdict.** Different bands and apertures, not a contradiction. VIS PSF flux of 0.9 uJy in total against 6 to 9 uJy in ground i auto or 3 arcsec flux is a consistent picture if the PSF flux misses most of the extended light. But it also means "cores of 0.16 to 0.5 uJy" in RESULTS.md (lines 82, 144) and WRITEUP_OUTLINE.md (lines 39, 84) overstates how faint the cores are in total light. They are faint in PSF flux only.
6. **What this implies for the 3 uJy cut.** The cut is on flux_vis_psf, so the Infinity galaxy fails it by 6 to 19 on that column, as the repo says. But the repo has not checked what flux_detection_total gives for the same three rows (I found no line in docs/ with it for the Infinity sources). If the total flux of each core is a few uJy, as the HSC and HST numbers hint (UNVERIFIED guess of 3 to 4 uJy for the fainter nucleus, round 126), the Infinity galaxy could pass a 3 uJy cut on flux_detection_total or at least sit within a factor of 2 to 3 of it. That would mean the statement "the Infinity galaxy is far below the floor" is a statement about the PSF column and not about the object. The cut itself is still a limit of my pair route, but its stated reach into the faint end depends on which flux column is meant.
7. **What I would change, without editing anything now.** (a) Wherever I write "cores of 0.16 to 0.5 uJy", add "in flux_vis_psf (VIS PSF flux)" and one clause that the same system is 6 to 9 uJy in ground i. (b) Query flux_detection_total (and any aperture or Kron flux column the table has) for the three rows at the Infinity position, one cone, no download. That decides whether the 3 uJy floor on the total column would have kept it. (c) Keep the sentence "the limit holds for systems with cores above 3 uJy" but name the column.
8. **Not checked.** I did not look up flux_vis_psf in the MER column description, I did not run the query, and I did not read the Owl paper's last third. Everything in point 3 about why the factor is 7 to 10 is my reading and UNVERIFIED.

- LITERATURE_ROUND_137: the 0.16/0.26/0.50 uJy are MER deep-mode flux_vis_psf (VIS PSF flux, STATUS.md 16 Dec entry, RESULTS.md l.58, FAINT_END.md l.7; scan_dr1.py FLUX_COL=flux_vis_psf, no aperture radius in repo); 6-9 uJy are ground i whole-system fluxes (round 126: HSC i auto 9.4/3" 7.3, Farmer 6.2, Subaru i+ auto 9.0/3" 6.8); sum 0.9 vs 6-9 uJy is a factor ~7-10, I read it as PSF-flux-vs-extended-aperture (UNVERIFIED), not a contradiction; 2506.15618 (full text via WebFetch) has no Euclid/VIS/F814W/i photometry, only GALFIT F444W m=20.7 NW (~19 uJy) and 20.5 SE (~23 uJy) AB and 0.5" SED apertures without fluxes, GALEX NUV 24.7; 2506.10058 (first 100k of ~146k chars) Kron NIRCam composite, values only in figures, no VIS/F814W; implication: the 3 uJy floor is a floor on flux_vis_psf, Infinity fails it 6-19x on that column but flux_detection_total for the three rows is not queried and could be a few uJy (UNVERIFIED), so suggested wording "cores of 0.16-0.5 uJy in VIS PSF flux (6-9 uJy in ground i)" and one cone query of flux_detection_total; nothing edited in repo

## Round 138 (22 Dec 2026): Which Infinity rows pass the 3 uJy cut on flux_detection_total?

I ran the one cone query that round 137 said was missing. It tells me the Infinity galaxy is not as faint as my flux_vis_psf numbers made it look, and that it sits right at the edge of the pair window instead of far below the flux floor.

1. **Query.** IRSA TAP sync, table euclid_dr1_mer_catalogue_deep_mode (the same table and DR1 release as the 16 Dec query), cone of 3 arcsec around RA 150.0591202, Dec +2.2199215, one synchronous call, no credentials. I checked the column list first (480 columns) and selected object_id, flux_vis_psf, flux_detection_total, flux_vis_sersic, flux_vis_1fwhm_aper, flux_vis_2fwhm_aper, flux_vis_3fwhm_aper, vis_det and the flags. The script is q138.py in the scratchpad. Conversion is I_E = 23.9 - 2.5 log10(flux in uJy), the same one as in the repo.
2. **The three rows (separation from the cone centre, flux in uJy, I_E in brackets).**
   - Row A, 0.07 arcsec, object_id ...199358, flags 0 and 0: PSF 0.262 (25.35), detection_total 7.31 (21.74), Sersic 6.32 (21.90), 1 FWHM aperture 1.45, 2 FWHM 4.15, 3 FWHM 6.01.
   - Row B, 0.33 arcsec, ...200114, DET_QUALITY 2, DEBLENDED 1: PSF 0.499 (24.66), detection_total 5.48 (22.05), Sersic 5.17 (22.12), apertures 1.37, 3.56, 4.43.
   - Row C, 1.08 arcsec, ...196476, DET_QUALITY 2, DEBLENDED 1: PSF 0.156 (25.92), detection_total 1.79 (23.27), Sersic 1.59 (23.40), apertures 0.84, 1.82, 2.28.
   All three have vis_det 1 and spurious_flag 0. Two more rows at 2.2 arcsec are noise-level (detection_total 0.04 and 0.05) and I ignore them.
3. **Pass or fail at 3 uJy on flux_detection_total.** Row A passes at 7.3, row B passes at 5.5, row C fails at 1.8 (a factor of 1.7 below). On flux_vis_psf all three fail by 6 to 19, as the repo says. So the factor 6 to 19 is a property of the PSF column, and on the total column the two brightest sources are above the floor by a factor of 1.8 and 2.4.
4. **Total against PSF.** The ratio detection_total over PSF is 28 for A, 11 for B and 11 for C. The three totals sum to 14.6 uJy, I_E 21.51, which is in the range of the ground i fluxes of round 126 (6 to 9 uJy for the blended system, my reading is that the Euclid total is a bit higher because VIS is broader and the deblender counts the extended light). That settles the puzzle from round 137: the 0.9 uJy was the compact part only.
5. **What this says about the Infinity template in the total-flux scoring run.** On flux_detection_total with a 3 uJy floor, A and B pass (flux ratio 1.33) and C fails. The outer pair that makes the figure eight, A and C at 1.12 arcsec or B and C at 1.41 arcsec, therefore fails the flux cut, because C is a factor of 1.7 too faint. The Infinity galaxy is not a template that the 3 uJy total-flux run would keep. Correction on 22 Dec: my first reading here was that it is a usable template, which was wrong.
6. **I cannot tell whether A and B are two real sources.** A and B are 0.299 arcsec apart (my arithmetic from the catalogue positions), just under the 0.3 arcsec lower edge of the pair window. From the catalogue alone I cannot tell whether they are two real sources or fragments of one nucleus, because round 141 found no published splitting rate. The papers put the two nuclei about 1.2 arcsec apart. The outer pair fails the 3 uJy cut because the third source is 1.8 uJy. Lowering the window to 0.25 arcsec would catch A and B, but I do not know whether that is a figure eight or a fragment pair. I did not check this against the images (UNVERIFIED).
7. **What I would change, without editing anything now.** (a) In RESULTS.md line 58 and FAINT_END.md line 7, name the column and add the totals: 7.3, 5.5 and 1.8 uJy on flux_detection_total, 14.6 uJy in sum, I_E 21.5. (b) Say that the statement "the Infinity galaxy fails the floor" holds for flux_vis_psf only. (c) Decide whether the lower pair edge of 0.3 arcsec should be 0.25 for the total-flux run, since the one real example lies at 0.299. (d) The 44 units per uJy estimate gives about 640 units for 14.6 uJy, which is inside the range the net was tested at (500 to 3000), so the net test of the earlier section now applies to the real object.
8. **Not checked.** I did not read the MER column descriptions to confirm what flux_detection_total measures (I take it as the total flux of the detection, UNVERIFIED), and one object is one example. The 0.299 arcsec separation uses catalogue ra and dec rounded as returned, I did not compute an error.

- LITERATURE_ROUND_138: IRSA TAP sync, euclid_dr1_mer_catalogue_deep_mode, 3 arcsec cone at 150.0591202 +2.2199215, 3 rows: flux_detection_total 7.31 (I_E 21.74, PSF 0.262, 0.07"), 5.48 (22.05, PSF 0.499, 0.33"), 1.79 (23.27, PSF 0.156, 1.08") uJy, sum 14.6 uJy I_E 21.51, vis_det 1 spurious 0; at 3 uJy on flux_detection_total two pass (A, B, ratio 1.33) and C fails by 1.7, on flux_vis_psf all fail; A-B separation 0.299" is just under the 0.3" lower pair edge (A-C 1.12", B-C 1.41" but C below floor); so I cannot tell from the catalogue whether A and B are two real sources or fragments of one nucleus (no published splitting rate, round 141; the two nuclei in the Cosmic Owl paper are 1.17 arcsec apart, and paper I gives no arcsec value), and the outer pair fails the 3 uJy cut because C is 1.8 uJy (corrected 22 Dec); Sersic and 3 FWHM aperture fluxes agree with the total within 30%; nothing edited in repo

## Round 139 (22 Dec 2026): pairs below 0.3 arcsec in the total-flux collect, and what a 0.25 arcsec window would add

1. **Where the data is.** The total-flux collect sits in ~/ih-runs/dr1_total (npz folder with 462 files, collect.log, collect2.log, tiles.csv). docs/TOTAL_FLUX_FULL_SET.md gives 43,027 rows and 35,302 unique pairs at 3 uJy or more. I read the files only, nothing was changed.
2. **The collect did not keep pairs below 0.3 arcsec.** The header of collect.log says it keeps pairs 0.3 to 2 arcsec apart with a flux ratio of at most 3, and scan_dr1.py calls close_pairs with 0.3 and 2.0. The smallest separation in the 43,027 meta rows is 0.306 arcsec. So the bins 0.15-0.2, 0.2-0.25 and 0.25-0.3 cannot be counted from these files, they are empty by construction.
3. **The 0.3-0.4 bin I can count.** With my own quick repeat removal (a cruder key than dedup_rows, it gives about 36,100 unique pairs instead of 35,302, so treat the numbers as approximate) and the fainter member at 3 uJy or more: 0.3-0.35 has 10 pairs, 0.35-0.4 has 25, so 0.3-0.4 has about 35. For comparison, 0.4-0.5 has 176, 0.5-0.6 has 283, 0.6-0.7 has 437 and 0.7-0.8 has 630. This fits the 210 for 0.3-0.5 in TOTAL_FLUX_FULL_SET.md (35 plus 176).
4. **What the curve suggests below 0.3.** The counts fall by a factor of five or more per step towards 0.3, from 176 to 35, and within the last bin from 25 to 10. If that continues, 0.25-0.3 would hold only a handful of pairs and the bins below that fewer still. This is an extrapolation of a falling curve, UNVERIFIED. It may also drop because the catalogue stops splitting sources at small separations, so the real count could be even lower.
5. **How I would get the real sub-0.3 count.** A re-collect with the lower window, 0.15 instead of 0.3 in the close_pairs call, over all 462 tiles. The first collect ran from 09:23 to 17:41 on 21 Dec, so about 8.3 hours, plus about 20 minutes for the retry run after the 503 errors. A new run would cost about the same, roughly 8 to 9 hours of network time and low CPU, and it needs new queries to the archive, which I did not run. UNVERIFIED, it is the old run time and I have not timed a new one. A cheaper way would be to count only, without cutouts, if the catalogue positions were kept, but the npz files hold only the pair rows and not the full source lists, so that would still need the queries.
6. **What a 0.25 arcsec window would add.** On the curve above, the 0.25-0.3 bin adds on the order of 5 to 15 pairs to the 35,302, so under 0.05 percent. At 2.5 s per pair that is about 15 to 40 seconds of scoring, nothing against the 24.5 hours for the full 35,302. The 2.5 s is an earlier figure I have not measured on these files. All of this is UNVERIFIED because it rests on the extrapolation in point 4.
7. **The cost is in the collect, not in the scoring.** Lowering the window only pays off if I redo the collect, about 8 to 9 hours. For the Infinity galaxy and Cosmic Owl case from round 138, which sits at 0.299 arcsec, a window of 0.25 would also catch it. I would only do the re-collect if I want that edge covered, and then in the same run as any other change to the collect.
8. **Not checked.** I did not run dedup_rows itself, I did not look at the sub-0.3 population in the catalogue, and I did not time a new collect.

- LITERATURE_ROUND_139: ~/ih-runs/dr1_total/npz meta rows (43,027, min sep 0.306 arcsec): the total-flux collect kept only 0.3 to 2 arcsec, so no counts below 0.3; 0.3-0.4 at 3 uJy or more has about 35 pairs (10 in 0.3-0.35, 25 in 0.35-0.4, rough repeat removal), 0.4-0.5 has 176; extrapolated 0.25-0.3 adds roughly 5 to 15 pairs, about 15 to 40 s at 2.5 s per pair, UNVERIFIED; a re-collect with a 0.15 window costs about 8 to 9 hours like the first (09:23 to 17:41 on 21 Dec), UNVERIFIED.

## Round 140 (22 Dec 2026): How often do z about 1 mergers and pairs show an X-ray or radio AGN, and would eRASS1 see an Infinity-like source?

I read the abstract pages (arxiv.org/abs) of seven papers and the HTML of the Infinity paper in part. I did not open any full text for the merger-AGN papers, so every number below is an abstract number. I found no paper by Gao or Secrest in my searches, so I cannot say anything about them.

1. **Silverman et al. 2011, zCOSMOS (arXiv 1109.1292).** 562 galaxies in kinematic pairs (stellar mass above 2.5e10, projected separation under 75 kpc, velocity offset under 500 km/s) at 0.25 < z < 1.05, against 2726 controls. AGN are Chandra sources with L_X above 2e42 erg/s. The abstract gives only enhancement factors, 1.9 observed and 2.6 intrinsic, and says about 17.8% (+8.4/-7.4) of moderate-luminosity AGN activity sits in early-interaction galaxies. It gives no raw AGN fraction for the pairs.
2. **Late-stage mergers in COSMOS (arXiv 1406.2327).** 44,164 galaxies, mass-complete sample at 0.25 < z <= 1.00, late-stage mergers with two nuclei 2.2 to 8 kpc apart. X-ray AGN activity is enhanced by a factor of about 2 against controls, and 20 +/- 8% of AGN activity is tied to close encounters or mergers. The abstract gives no absolute fraction and no L_X limit. A search-result snippet quoted an X-ray AGN fraction of 5 +/- 2% for these mergers, but I did not see that on the abstract page, so it is UNVERIFIED (arXiv 1406.2327).
3. **eROSITA post-mergers (arXiv 2401.17277).** 923 post-mergers in DECaLS and 4,565 SDSS pairs under 120 kpc with mass ratio within 1:10, X-ray from the first eROSITA release. Post-mergers are 1.8 +/- 0.1 times as likely to host an X-ray AGN as controls, and X-ray AGN are 2.0 +/- 0.24 times as likely to be post-mergers. Pairs within about 20 kpc are heavily obscured. The abstract page gives no redshift range and no flux limit. It is a low-redshift sample, so it is not a z of 1 number (redshift UNVERIFIED).
4. **Radio, Euclid Q1 with LOFAR (Magliocchetti et al., arXiv 2511.02970).** For radio AGN with extended or complex radio emission, about half are in merging systems and about 15% are isolated. For AGN above 1e24 W/Hz/sr at 144 MHz at z < 1, about 60% are in mergers and about 10% are isolated. Low-luminosity radio sources lean the other way. These are fractions of radio AGN that are mergers, not fractions of mergers that have a radio AGN. The abstract gives no sample size, so I cannot turn it round.
5. **Close pairs at low redshift (arXiv 2512.19236).** Pairs at z up to 0.25 with X-ray, 20 cm radio, WISE colour and emission-line AGN indicators. The abstract says there is no strong evidence that AGN are more common in closer pairs. No fractions in the abstract. It is z below 0.25, so only a caution here.
6. **What I can say for my cross-match.** Published enhancement is a factor of about 2 for X-ray AGN in pairs and mergers at z below about 1, and the abstracts I read give no absolute fraction of pairs or mergers with an X-ray AGN at z of about 1. For radio I have no rate of AGN per merger either. I would not predict a hit rate from these. I would measure it on my own candidates and compare with an equal number of control galaxies, because the enhancement of about 2 is the quantity the papers support.
7. **Infinity galaxy X-ray and radio values (van Dokkum et al., arXiv 2506.15618, Sec. II.3, read in HTML).** Chandra, 16.2 ks, 74 +/- 10 counts in 0.5 to 7 keV (54 +/- 8 in 0.5 to 2 keV, 19 +/- 5 in 2 to 7 keV), flux F(0.5-7 keV) = (4.1 +/- 0.6)e-14 erg/s/cm2, L_X about 1.5e44 erg/s (rest 2 to 10 keV, power law with index 1.8). Radio: 1.5 mJy at 1.4 GHz and 0.43 mJy at 3 GHz, and L(144 MHz) about 2e26 W/Hz from LOFAR (Sec. III.2). The paper gives no 3 GHz luminosity.
8. **eRASS1 depth (Merloni et al., arXiv 2401.17274, abstract).** The adopted uniform all-sky limit at 50% completeness is 5e-14 erg/s/cm2 in 0.5 to 2 keV. The main catalogue is detected in 0.2 to 2.3 keV, about 930,000 entries. The abstract page does not give a 5 sigma limit for that band, and a search snippet for 4.7e-14 in 0.2 to 2.3 keV came from a simulation paper I did not open (UNVERIFIED).
9. **Does eRASS1 reach the Infinity galaxy?** My own arithmetic, flat cosmology with H0 = 70 and Omega_m = 0.3, z = 1.14, luminosity distance about 7.8 Gpc. A flux of 5e-14 corresponds to about 3.6e44 erg/s, with no band conversion, which is a rough scale only. The 0.5 to 7 keV flux of the Infinity galaxy is 4.1e-14, and only part of it falls in 0.5 to 2 keV, so I expect its soft flux to be below the eRASS1 limit. By this reading eRASS1 would not detect the Infinity galaxy itself. The band conversion is not done, so this is a rough expectation, UNVERIFIED. Two more points: a source of L_X 1.5e44 at z 1.14 sits about a factor of 2 to 3 below the eRASS1 scale, and eRASS1 positions are arcsecond-level, which I did not look up, so the source would not resolve two galaxies 1 to 2 arcsec apart (UNVERIFIED).
10. **What I would do.** For X-ray, use Chandra and XMM archive fields (COSMOS, and deep fields where Euclid overlaps) with 1 arcsec matching, and treat eRASS1 only as a check for the brightest, L_X above about 3e44, quasars. For radio, use LoTSS 144 MHz and VLA 3 GHz where available, with the limits quoted per field. Expect few matches, and always report counts with binomial errors against matched controls.

- LITERATURE_ROUND_140: abstract pages only; Silverman+ (arXiv 1109.1292) 562 zCOSMOS pair galaxies 0.25<z<1.05 vs 2726 controls, Chandra L_X>2e42, AGN enhancement 1.9 observed/2.6 intrinsic, 17.8 (+8.4/-7.4)% of AGN activity in early interactions, no raw fraction; COSMOS late-stage mergers (arXiv 1406.2327) 44,164 galaxies 0.25<z<=1, 2.2-8 kpc, X-ray AGN enhancement ~2, 20+/-8% of AGN activity, 5+/-2% figure snippet-only UNVERIFIED; eROSITA post-mergers (arXiv 2401.17277) 923 post-mergers, 4,565 pairs, 1.8+/-0.1x X-ray AGN rate, z not stated; Euclid Q1+LOFAR radio (arXiv 2511.02970) ~50% of extended radio AGN in mergers vs ~15% isolated, ~60% vs ~10% above 1e24 W/Hz/sr at z<1, no sample sizes; low-z pairs (arXiv 2512.19236) no AGN enhancement vs separation, z<0.25; Gao and Secrest papers not found; Infinity (arXiv 2506.15618 Sec. II.3) Chandra 16.2 ks 74+/-10 counts, F(0.5-7)=4.1e-14, L_X~1.5e44 (2-10 keV, Gamma 1.8), 0.43 mJy at 3 GHz, L144~2e26 W/Hz; eRASS1 (arXiv 2401.17274) 5e-14 erg/s/cm2 in 0.5-2 keV at 50% completeness, ~930,000 sources in 0.2-2.3 keV; my arithmetic at z=1.14 (dL ~7.8 Gpc) 5e-14 ~ 3.6e44 erg/s unconverted, so Infinity itself is probably below eRASS1 (band conversion not done, UNVERIFIED); no absolute AGN fraction for z~1 pairs found; nothing edited in repo

## Round 141 (22 Dec 2026): Is there a published rate for splitting one core at 0.2 to 0.4 arcsec, and what do the Infinity papers say about the nuclei?

I looked for any Euclid statement that tells me how often one galaxy or one bright core becomes two catalogue rows at 0.2 to 0.4 arcsec. I found none. The only things I can cite are qualitative, and the Infinity paper gives me one useful size argument. Read status is stated per paper below.

1. **Q1 MER paper (Romelli et al., arXiv 2503.15305, v4, HTML full text read in two chunks, about 200,000 of 206,954 characters).** No over-deblending rate, no fragment fraction, no separation in arcsec for splits. What it does say: Sect. 4.2 says plain detection "picks up 'objects' in the extended parts of large galaxies as individual sources", and a second threshold (core-threshold-value 1.3 and core-minimum-area 10 pixels in VIS, Table 1; detection-threshold 0.9, minimum area 10 pixels) was added to reduce this. The pixel scale of the mosaics is 0.1 arcsec (Sect. 2), so 10 pixels is a small area of about 0.1 arcsec2 (my arithmetic). Sect. 4.3 says the deblending parameters were tuned on the True Universe simulation so that "the total number of over- and under-deblended sources is minimised", but the resulting counts are not in what I read. Figure 5 is qualitative: "the arms of a spiral galaxy have been partially over-deblended". Sect. 9.7 only points to an external list of known issues. The last 6,954 characters I did not read (UNVERIFIED).
2. **DR1 MER paper (Kümmel, Romelli et al., arXiv 2611.17832, HTML read to 200,000 of about 217,699 characters).** Sect. 6.1 matches wide and deep objects within 0.3 arcsec and says this "indicates an over-deblending for the wide and an under-deblending for the deep survey data". In tile 102020534, 96,704 of 114,810 wide objects have a deep counterpart, so about 16 percent are unmatched (my calculation). Different S/N at the same position "leads to very different deblending results". A smaller deblender scale factor "could also lead to over-deblending in others". Optimising the parameters is called "an active research area in preparing for DR2". This is a wide-versus-deep mismatch statement, not a rate of one core split into pieces, and it gives no separation distribution. No change in deblending configuration from Q1 is listed in Sect. 2.3. The last 17,699 characters are UNVERIFIED.
3. **DR1 COSMOS photometry validation (arXiv 2611.16825, HTML read to 200,000 of about 219,733 characters).** Sect. 5.3 and 6.4: the DR1 deep processing used a "suboptimal deblending configuration"; about 40 percent of matched spec-z galaxies in the deep catalogue have DEBLENDED_FLAG=1 against about 20 percent for photo-z (Fig. 11), and the flag fraction is higher for bright sources. A reprocessing with another configuration deblended the Fig. 9 source. That is mostly the under-deblending side (neighbours merged), and the sections I read do not mention fragments of one core or arcsec separations. The last 19,733 characters are UNVERIFIED.
4. **SourceXtractor++ papers.** Kümmel et al. (arXiv 2212.02428, HTML, tutorial paper): nothing on over-deblending, thresholds or fragment rates in the text I could see. Euclid Morphology Challenge (arXiv 2209.12906, first 100,000 of about 193,954 characters): Sect. 3.5 says "over-extraction of sources impacts the performance of the run-time required, and may also reduce the accuracy of morphological measurements if objects are over-deblended". No fraction, no separation. Appendix B.5 and the rest are UNVERIFIED. The SourceXtractor++ detection-and-deblending tuning in the Euclid mission overview (arXiv 2405.13491) I did not open (UNVERIFIED).
5. **What I can say about the 0.299 arcsec pair.** There is no published number I can use for how often a single nucleus is split at 0.2 to 0.4 arcsec in MER. The papers confirm that over-deblending of extended objects happens (spiral arms, wide versus deep mismatch), that the MER settings were not optimised for DR1 deep, and that the two configuration choices (core threshold, deblender scale) trade fragments against merged neighbours. Whether A and B are fragments of one nucleus therefore rests on the Infinity paper and on my own catalogue flags, not on a rate. My own flags: B has DEBLENDED=1 and DET_QUALITY 2 (round 138), which is consistent with a split, but DEBLENDED=1 is just the label for any source from a blended parent (Q1 paper Sect. 8.2), so it is weak evidence.
6. **Infinity paper I (van Dokkum et al., arXiv 2506.15618, HTML).** Nuclei separation: "projected separation of" about 10 kpc in the abstract and about 15 kpc deprojected (Sect. IV.3). No arcsec value for the separation, so the 1.2 arcsec is my conversion from the Owl paper's 1.17 arcsec (arXiv 2506.10058, Sect. III.2, read in round 135). Sizes (Sect. III.1): the NW nucleus is "well-resolved", circularized effective radius 0.11 arcsec, Sersic n=1.2, b/a=0.8 (about 0.9 kpc); the SE nucleus is "only just resolved", r_e 0.052 arcsec, b/a=0.9 (about 0.4 kpc). I did not see which filter these fits use in the text I got back (UNVERIFIED; round 137 has them as the F444W GALFIT fits). The nuclei "were identified as unique sources in the automatic catalog procedure without modification" (Sect. III.1), so the catalogue they used saw two nuclei, not four or five.
7. **Substructure inside one nucleus.** Paper I describes none as separate components. What it lists: a dust lane across the SE nucleus (Sect. III.1, "may be" foreground), strong 8 micron PAH emission and ongoing star formation in the NW nucleus (Sect. II.1, III.1), a 3 GHz radio extension toward the NW nucleus (Sect. III.3), and a compact blue object between the nuclei in the central region (Sect. III.3, not assigned to either nucleus). Footnote 2 says the authors first thought the system was a single galaxy duplicated by an astrometry problem. The text does not mention Euclid. In the Owl paper I have only the earlier-round reading (first 100k characters, no nucleus substructure noted), the rest is UNVERIFIED.
8. **Size argument for A and B.** If the real nuclei have r_e of 0.11 and 0.05 arcsec, each is much smaller than 0.3 arcsec, so a single nucleus should not produce two catalogue sources 0.3 arcsec apart from its own light profile alone; a split at that scale would need a dust lane, a bright knot or the PSF-sized core structure to drive it (my reasoning, not a paper statement). Also the three MER rows are at 1.12 arcsec (A to C) and 1.41 arcsec (B to C), and the paper's two nuclei are about 1.17 arcsec apart in projection, so A plus B together could be the NW nucleus with C the SE one, or A the NW one with B and C near the SE one. I cannot decide this without checking positions against the paper's nuclei (UNVERIFIED, the paper gives no coordinates I read). So I should drop the phrase "probably one nucleus split by the deblender" from round 138 point 6 and write "either two close components or a split core, not decided".
9. **Wording I can use.** "No Euclid paper I read gives a rate for single cores split at 0.2 to 0.4 arcsec. The Q1 and DR1 MER papers describe over-deblending qualitatively (spiral arms, wide against deep mismatch, about 16 percent unmatched in one DR1 tile within 0.3 arcsec) and say the settings were not tuned for DR1 deep. The Infinity paper puts the nuclei about 10 kpc apart in projection (about 1.2 arcsec by my conversion) and their effective radii at 0.05 to 0.11 arcsec." Nothing about 0.2 to 0.4 arcsec fragments is published in what I read.
10. **What I did not do.** I did not open the Euclid mission overview, the MER explanatory supplement or the Q1 known-issues list, which may hold a number. I did not search for ASTErIsM or DENCLUE method papers (Tramacere et al., UNVERIFIED). No query to the archive, no download, nothing edited in the repo.

- LITERATURE_ROUND_141: no published rate for single cores or galaxies split at 0.2 to 0.4 arcsec found; Q1 MER (2503.15305, ~200k of 207k chars) only qualitative: Sect. 4.2 extended parts of large galaxies picked up as sources, core threshold 1.3 and 10 pix in VIS, Sect. 4.3 tuning minimises over- and under-deblending on True Universe, Fig. 5 spiral arms partially over-deblended; DR1 MER (2611.17832, ~200k of 218k) Sect. 6.1 wide over-deblended vs deep under-deblended at 0.3" match, ~16% of 114,810 wide objects unmatched in one tile, parameters an open topic for DR2; COSMOS validation (2611.16825) 40% vs 20% DEBLENDED_FLAG, suboptimal deblending config; SE++ papers 2212.02428 and 2209.12906 give no fractions; Infinity paper I (2506.15618) nuclei ~10 kpc projected / 15 deprojected, no arcsec value, NW r_e 0.11" n=1.2, SE r_e 0.052" (filter UNVERIFIED), "unique sources in the automatic catalog", no substructure inside a nucleus (dust lane SE, PAH NW, blue compact object between); so A-B 0.299" cannot be called a fragment pair from the literature, round 138 wording to be softened to "two close components or a split core, not decided"; unread tails and the overview paper 2405.13491 UNVERIFIED; nothing edited in repo

## Round 142 (22 Dec 2026): Radio side of the cross-match, what the Infinity papers report and which of my radio catalogues would detect an Infinity-like source at z = 1.14

I read the HTML of both Infinity papers (the Owl paper only the first 100k of 146k characters), the EMU main-survey paper in part (about 200k of 222k characters), and abstract pages for LoTSS-DR2, RACS-low and the VLA-COSMOS 3 GHz catalogue paper. Survey depths are from those pages; the flux scalings and luminosity limits are my own arithmetic.

1. **Infinity paper I (arXiv 2506.15618, Sect. II.3.2).** VLA data come from the IPAC COSMOS archive: 1.5 mJy at 1.4 GHz and 0.43 mJy at 3 GHz. LOFAR at 144 MHz gives 23.4 mJy. The paper fits a spectral index from the three bands, S proportional to nu^-alpha with alpha = 1.3, and quotes L(144 MHz) = 2e26 W/Hz. The 3 GHz beam is 0.77 arcsec (Fig. 5 caption). The paper gives no rms, no LOFAR survey name and no beam for the other bands. It has no MeerKAT, VLASS or RACS value.
2. **Owl paper (arXiv 2506.10058, Sects. II and III.4).** It uses public VLA-COSMOS mosaics with typical rms 2 uJy/beam at 3 GHz (beam 0.75 arcsec), 10.5 uJy/beam at 1.4 GHz and 0.5 mJy/beam at 90 cm (8 x 6 arcsec). Figure captions give 2.4 and 10.8 uJy/beam. East hotspot 0.430 mJy and west hotspot 0.053 mJy at 3 GHz, jet extent about 6 arcsec (50 kpc). Total 1.66 +/- 0.17 mJy in a 5 arcsec aperture, which Sect. III.4 assigns to 1.4 GHz. The Sect. V summary line as the tool returned it says 3 GHz, which conflicts; I take it as a typo, UNVERIFIED because I did not read that part myself. 90 cm peak 11.3 +/- 0.5 mJy/beam, alpha = -1.41 +/- 0.03 over the three bands. FIRST detects it at more than 10 sigma (1 sigma about 0.14 mJy). The paper reports no radio luminosity and no LOFAR or MeerKAT.
3. **Survey depths I read.**
   - EMU main survey (Hopkins et al., arXiv 2505.08271): central 943 MHz, common 15 arcsec resolution; 10 h tiles median rms 30 uJy/beam, 5 h tiles median 46 uJy/beam, typical about 30. Peak-flux 5 sigma limit about 0.17 mJy/beam for 10 h and 0.31 mJy/beam for 5 h. The goal quoted is 20 to 30 uJy/beam. The pilot spanned Dec -63 to -48. I found no mention of EDF-South or COSMOS in the 200k characters I read (the last 22k are unread), so there is no EDF-S rms from the paper; EDF-S at Dec -48.4 would sit in the survey's normal depth, which is my inference.
   - RACS-mid (Duchesne et al., arXiv 2311.12369 and its release paper, via search snippets only): 1367.5 MHz, median rms about 198 uJy/beam (catalogue value 182). RACS-low: the abstract page (arXiv 2012.00747) gives 887.5 MHz, about 15 arcsec, 903 images south of Dec +41, but no rms. The 0.3 mJy/beam in docs/XRAY_RADIO.md comes from an earlier comparison table, not re-read now.
   - LoTSS-DR2 (arXiv 2202.11733): median rms 83 uJy/beam, 144 MHz, 6 arcsec, 5,635 deg2 in two regions around 12h45 +44 and 1h00 +28. Neither COSMOS (Dec about +2) nor EDF-S (Dec -48) is near those centres; that is by coordinates only, UNVERIFIED.
   - COSMOS: VLA 3 GHz median rms 2.3 uJy/beam over 2 deg2 at 0.75 arcsec, 10,830 sources above 5 sigma (arXiv 1703.09713, search snippet only). The Owl paper gives 2.0 to 2.4 uJy/beam for the same data.
   - EDF-S has no deep radio survey that I found. VLASS (about 120 uJy per epoch in docs) stops at Dec -40, so EDF-S is outside.
4. **Scaling the Infinity spectrum (my arithmetic, alpha = 1.3 from paper I, 144 MHz anchor 23.4 mJy).** At 888 MHz I get about 2.2 mJy (2.7 mJy if I anchor on 1.4 GHz instead), at 943 MHz about 2.1 to 2.5 mJy, at 1368 MHz about 1.5 mJy (the 1.4 GHz point itself). The 3 GHz point of 0.43 mJy is steeper than 1.3 would give, so the spectrum may curve. These are interpolations, not measurements.
5. **Would each catalogue detect it (5 sigma, point source; Infinity's jet is about 6 arcsec so it is unresolved at 10 to 25 arcsec).**
   - EMU: 2 mJy against 30 uJy rms is about 70 sigma, and even a 5 h tile (46 uJy rms, 0.31 mJy limit) is cleared by a factor of about 7. Clear detection wherever a tile exists. Footprint check for EDF-S stays "probably covered" per docs/EMU_TILES_CHECK.md; COSMOS is outside the current plan (up to about Dec -10).
   - RACS-low: about 2.2 to 2.7 mJy against 0.3 mJy rms is 7 to 9 sigma. Detected but not by a wide margin; a source 3 times fainter would drop out.
   - RACS-mid: about 1.5 mJy against about 0.2 mJy rms is about 7 sigma, again only a small margin.
   - VLASS: 0.43 mJy (3 GHz) against about 120 uJy gives about 3.6 sigma single-epoch, so marginal at best, and EDF-S is outside the footprint anyway.
   - LoTSS: 23.4 mJy against 83 uJy is far above the limit, but I could not place EDF-S or COSMOS inside DR2, so footprint decides, not depth.
6. **Luminosity reach (my arithmetic, D_L about 7.98 Gpc as in docs, K-correction (1+z)^(alpha-1), alpha 1.3).** The EMU 5 sigma limit of 0.17 mJy corresponds to about 1.6e24 W/Hz at 943 MHz, roughly 13 times below Infinity at the same band (about 2e25). RACS-low 5 sigma (about 1.5 mJy) is about 1.4e25 W/Hz, only a factor of about 1.5 below Infinity. So an Infinity-like source is only about 1.5 times above the RACS-low limit, and anything half as luminous at the same spectrum would be missed.
7. **What I would plan.** Use EMU as the main radio check for EDF-South and keep RACS-low and RACS-mid as a weak backup (hit means at least Infinity-class, no hit means nothing). For COSMOS candidates use VLA 3 GHz and 1.4 GHz catalogues (rms 2 to 10 uJy), which reach a source thousands of times fainter. For EDF-North and Fornax the plan in docs stays as written. I would not write "RACS would detect it" without the 7 to 9 sigma caveat.
8. **UNVERIFIED.** The LOFAR survey behind the 23.4 mJy (paper I does not name it; I only know LoTSS-Deep does not obviously cover COSMOS from memory). The RACS-low rms in this round, the last 22k characters of the EMU paper, the last 46k of the Owl paper, and the VLASS rms and declination limit (not re-read). Nothing was downloaded and nothing was edited in the repo.

- LITERATURE_ROUND_142: Infinity radio per papers: paper I (2506.15618 Sect. II.3.2) VLA 1.5 mJy 1.4 GHz, 0.43 mJy 3 GHz, LOFAR 23.4 mJy 144 MHz, alpha 1.3, L144 2e26 W/Hz, no rms and no MeerKAT/VLASS/RACS; Owl (2506.10058) 1.66+/-0.17 mJy 1.4 GHz (5" aperture), 3 GHz hotspots 0.430 and 0.053 mJy, 90 cm 11.3 mJy/beam, alpha -1.41, VLA-COSMOS rms 2.0/10.5/500 uJy at 3 GHz/1.4 GHz/90 cm, FIRST >10 sigma, no luminosity; depths: EMU 2505.08271 median 30 uJy (10 h), 46 uJy (5 h), 5 sigma 0.17/0.31 mJy, 943 MHz 15", no EDF-S or COSMOS text; RACS-mid ~198 uJy (2311.12369 snippet), LoTSS-DR2 83 uJy (2202.11733), VLA-COSMOS 3 GHz 2.3 uJy (1703.09713 snippet); my scaling gives ~2.2 mJy at 888 MHz, ~1.5 mJy at 1368 MHz: EMU ~70 sigma, RACS-low 7-9 sigma (only ~1.5x above limit in luminosity), RACS-mid ~7 sigma, VLASS ~3.6 sigma and outside EDF-S; EDF-S has no deep radio survey found; LOFAR source, last parts of both papers UNVERIFIED; nothing edited in repo

## Round 143 (22 Dec 2026): Does the DR1 wide area overlap EMU, RACS and the German half of eRASS1, and what share could each cover

I read the DR1 overview (arXiv 2611.16510, PDF text), the DR1 surveys paper (arXiv 2611.17040, HTML, about 200k of 254k characters), the EMU main-survey paper (arXiv 2505.08271, first 100k of 222k characters), the RACS-low abstract (arXiv 2012.00747) and the eRASS1 release paper (arXiv 2401.17274, first 100k of 241k characters). Nothing downloaded, nothing edited in the repo.

1. **What my DR1 wide area is.** Overview Table 3: EWS 2092.2 deg2 in IE and 1975.4 deg2 in the NIR bands, which is the "about 1975" I use. The overview calls the EWS "two irregularly shaped blocks, EWS-South and EWS-North", about 1600 and 500 deg2. The surveys paper (Sect. 3.2) gives 2099.3 deg2 scheduled, 1538.6 deg2 southern mainland and 560.7 deg2 northern mainland, and says the validated area is about 1900 deg2. These numbers differ by definition, so I should state which one I use. The south share is about 73 to 80 percent of the area, depending on the pair of numbers.
2. **What I could not read.** No paper text gives RA or Dec limits of either block. The footprint is only in the surveys paper's Fig. 6 and the overview's Fig. 3, which are images. The tile list is not in the text either. So every overlap fraction below is a bound from the survey limits, not a count of tiles. To get real numbers I would need the footprint file or the tile centres. UNVERIFIED which tile list in docs/ holds them; I did not find a footprint table there.
3. **EDF-S.** Surveys paper Table 1 and Sect. 3: centred at RA 61.241, Dec -48.42, design area 22.7 deg2, 10 of 45 planned visits in DR1. Overview Table 3 gives 27.8 deg2 in IE and 23.2 deg2 in the NIR bands. The overview Fig. 3 caption says there are no EWS data in the EDF-F, but the EDF-S area has been observed as part of the EWS, and that there are no EWS data under the EDF-N. So EDF-S sits inside the southern block, EDF-N does not touch the wide area. By my own conversion EDF-S is at galactic l about 256, b about -47, so it lies in the German half (l above 180) of eRASS1.
4. **EMU.** Hopkins et al. (2505.08271): the current plan is 2 pi sr, from the south pole to about Dec -10, where tiles north of Dec -10 need two 5 h visits. The 3 pi sr plan up to Dec +30 is only a future extension. The paper does not mention Euclid. Status as of April 2025: 307 of 1014 tile observations released, about 20 percent of observations rejected in validation, completion projected for 2028 (the 13 Dec 2026 progress table that docs/ cites says 608 of 1014, which I did not re-read now). Share of the DR1 wide area: the part of EWS-South south of Dec -10 could be fully inside the footprint; the part north of Dec -10 is only covered if the future extension happens. I do not know what fraction of the 1539 deg2 lies south of Dec -10, UNVERIFIED. EWS-North (560.7 deg2) is almost certainly mostly outside, because a north block of a survey that also overlaps UNIONS should sit at positive declination, but I have no coordinate to confirm it, UNVERIFIED. Upper bound: about 73 percent of the area (the southern block), lower bound: whatever is released so far, which I cannot compute from text. EDF-S is inside the footprint (Dec -48), and docs/ says probably covered by released tiles.
5. **RACS.** RACS-low (arXiv 2012.00747): first release covers the sky south of Dec +41, 903 images at 887.5 MHz, whole sky visible from ASKAP. The abstract gives no depth and no area. RACS-mid and RACS-high limits (+49 and +48) come from docs/RADIO_FOOTPRINTS.md and I did not re-read them. The southern block is covered by RACS provided it lies south of +41, which is true for any south block I would expect, but not shown in text. EWS-North: RACS-low could cover its part south of +41, and I have no Dec range for the north block, so the share is between 0 and 560.7 deg2, UNVERIFIED. Practical range: 1539 to 2099 deg2, which is 73 to 100 percent of the area.
6. **eRASS1 German half.** Merloni et al. (2401.17274): the German consortium owns the western Galactic hemisphere, "359.9442 > l > 179.9442". The boundary is a great circle through the Galactic poles and Sgr A*, so it is not a straight cut at l = 180. Depth: uniform flux limit F(0.5 to 2 keV) greater than 5e-14 erg/s/cm2 at 50 percent completeness (abstract), exposure about 100 s at the ecliptic equator and above 10 000 s near the ecliptic poles (Fig. 3 caption). The text I read gives no area in deg2 for the German half, and no mention of Euclid or DES. The Euclid wide area spreads over two ecliptic hemispheres, away from the Galactic plane, so a rough share of one half is plausible, but I have no tile-level number. My fraction for eRASS1 is therefore between 0 and 100 percent with a guess near 50 percent, UNVERIFIED; EDF-S is inside (item 3). The deeper exposure at the ecliptic poles matters little, because the wide survey avoids a 77.8 degree ecliptic latitude cap region only partly (surveys paper: caps at plus and minus 77.8 degrees), so I cannot say how much deep eRASS1 area overlaps.
7. **Euclid roi detail that helps.** Surveys paper: the region of interest is about 16,200 deg2 in four quadrants (two mainlands and two islands), with the Galactic bulge, the LMC, Taurus and Orion and a 10 degree circle around the northern equatorial pole removed. The DR1 patches favoured DES and UNIONS area, and the south was done first because DES data came earlier. A red stripe of tiles at RA = 0 h in the south is excluded from DR1.
8. **Overlap statement I can use.** "EDF-S is inside the German half of eRASS1, the EMU footprint and RACS. The southern block, about 1539 deg2 or 73 percent of the wide area, is the part that EMU and RACS can reach; the northern block (561 deg2) is in RACS only if it lies south of Dec +41. The share in eRASS1 German half is not known from the text." Where I need numbers I have to use tile centres from the footprint.
9. **What I did not do.** I did not read the last 22k characters of the EMU paper, the last 141k of eRASS1, or the last 54k of the surveys paper (offset 200000). I did not open Fig. 6 as an image. I did not find the Tereno et al. sky-content paper by arXiv id (the overview cites it as "submitted"), UNVERIFIED. No query to the archive.

- LITERATURE_ROUND_143: DR1 wide area in overview 2611.16510 Table 3: EWS 2092.2 deg2 (IE) / 1975.4 (NIR), blocks about 1600 S + 500 N; surveys paper 2611.17040 Sect. 3.2: 2099.3 total, south 1538.6, north 560.7, validated about 1900; no Dec/RA limits in text (Fig. 6 image only), so overlap fractions are bounds; EDF-S RA 61.241 Dec -48.42, inside EWS-South, galactic l about 256 (my arithmetic) so inside eRASS1-DE; EMU (2505.08271) 2 pi sr to about Dec -10, 307/1014 released Apr 2025, no Euclid mention, share of wide area unknown, upper bound about 73% (south block); RACS-low (2012.00747) south of +41, 73 to 100% by my bound; eRASS1 (2401.17274) German half 359.9442 > l > 179.9442, 5e-14 erg/s/cm2, no area or Euclid statement, share UNVERIFIED (near half by guess); tile centres needed for real numbers; nothing edited in repo

## Round 144 (22 Dec 2026): Where the 462 scanned total-flux tiles sit against the EMU, RACS-low and eRASS1 German-half limits

I read round 143 first and used its limits: EMU south of about Dec -10 (UNVERIFIED as an exact edge, it is the 2 pi sr plan from the paper), RACS-low south of Dec +41, and the eRASS1 German half at Galactic l between 179.9442 and 359.9442. Then I took the tile centres in ~/ih-runs/dr1_total/tiles.csv and converted them with astropy. The file has no header. The columns are tile id, RA, Dec and the archive URL. Nothing was downloaded, nothing in the repo was edited, and the script lives in the scratchpad.

1. **Tile list.** The file has 462 rows and 462 distinct ids. These are the scanned subset, not the whole 1975 deg2 wide area, so every share below describes the scan and not the survey.
2. **Ranges.** RA runs from 37.72 to 55.64 deg. Dec runs from -55.00 to -43.50 deg. Galactic l runs from 252.2 to 273.2 deg and b from -61.5 to -50.0 deg. So the scan is one compact patch in the south, a bit over 11 deg tall in Dec, near the EDF-S region (RA 61.2, Dec -48.4) but not centred on it.
3. **EMU limit.** All 462 tiles (100 percent) are south of Dec -10. The northernmost tile is at -43.5, so the answer does not depend on where exactly the EMU edge is. The UNVERIFIED part stays: I did not check that EMU has actually observed and released these fields. That only matters for coverage, not for the declination cut.
4. **RACS-low limit.** All 462 tiles (100 percent) are south of Dec +41, and none sit north of it.
5. **eRASS1 German half.** All 462 tiles (100 percent) have l between 179.9442 and 359.9442. The smallest l is 252.2, so no tile is anywhere near the boundary on either side.
6. **Low latitude.** Zero tiles have |b| below 20. The smallest |b| is 50.0 deg, so the Galactic plane is not a concern for this scan.
7. **What this means for round 143.** There I could only give bounds, 73 to 100 percent for RACS and 0 to 100 percent for the German half. For the scanned tiles the bounds collapse: every tile is in the EMU and RACS-low Dec range and in the German half. This holds for the scan only. The tiles are all in the southern block, so they say nothing about the northern block of about 561 deg2, which I still cannot place in Dec or l.
8. **Caveats.** A tile centre is a point, and tiles have an extent, but a margin of 33 deg in Dec to the EMU limit and 18 deg in l to the German boundary makes edge effects irrelevant here. I did not check the footprint limits against the survey masks, only against the numbers from the papers. A statement such as "the scanned patch is entirely inside the EMU and RACS-low declination ranges and the eRASS1 German half" is safe. A statement about the whole wide area is not.

- LITERATURE_ROUND_144: 462 scanned tiles in ~/ih-runs/dr1_total/tiles.csv (no header; id, RA, Dec, URL), astropy: RA 37.72 to 55.64, Dec -55.00 to -43.50, l 252.2 to 273.2, b -61.5 to -50.0; 100% south of Dec -10 (EMU limit, UNVERIFIED edge) and of +41 (RACS-low), 100% in eRASS1 German half (179.9442 < l < 359.9442), 0 tiles at |b| < 20 (min |b| 50.0); scan only, one southern patch, says nothing about the 561 deg2 north block; nothing edited in repo

## Round 145 (22 Dec 2026): Source counts of eRASS1, RACS and SUMSS over my scanned patch, and how many of my 35,302 candidate pairs could have a counterpart by chance

I ran only SELECT COUNT(*) queries, a handful of them, each returning one number. Nothing was downloaded and nothing in the repo was edited. The scripts and curl calls ran from the scratchpad. The box is RA 37.7 to 55.6 and Dec -55.0 to -43.5.

1. **Box area.** dRA is 17.9 deg, Dec mid is -49.25 deg with cos = 0.6523, and dDec is 11.5 deg. So the area is 17.9 x 0.6523 x 11.5 = 134.3 deg2. The exact spherical area is 134.1 deg2, so the flat formula is fine. All densities below use 134.3.
2. **VizieR TAP at CDS.** tapvizier.cds.unistra.fr did not answer from here. A capabilities request and a table query both timed out (15 s with curl, 40 s and 90 s in Python, also over IPv4), and the Harvard mirror returned 404. So I got no count from J/A+A/682/A34 through VizieR and stopped there for that endpoint.
3. **CASDA TAP (casda.csiro.au, no login needed).** RACS-low DR1 sources (galacticcut v2021_08_v02): 12,101 sources, 90.1 per deg2. RACS-low2 v02: 24,858, 185.1 per deg2 (UNVERIFIED what this table is exactly; it is a second RACS-low release and I did not read its description, so I use it only as an upper case). RACS-mid sources v01: 13,689, 101.9 per deg2. EMU: the only table is the pilot catalogue AS101.emu_ps_catalog_v01 with 178,921 rows, but its Dec range is -63.2 to -48.2 and it has 0 rows in my box. So EMU early science gives no density for this patch, and I did not find an EMU main-survey table.
4. **HEASARC TAP (heasarc.gsfc.nasa.gov, no login needed).** It carries the eRASS1 tables, so this replaced the VizieR query. erass1main: 10,774 sources, 80.2 per deg2. erass1hard: 53 sources, 0.4 per deg2. SUMSS: 3,559 sources, 26.5 per deg2. NVSS: 0, which is expected because NVSS stops at Dec -40.
5. **Check on the eRASS1 count.** The German-half result from round 144 holds for all tiles, so the box is entirely in the German half. I did not apply a detection-likelihood cut, so the 10,774 includes faint and extended entries. I did not compare it with the all-sky total.
6. **Chance arithmetic (UNVERIFIED).** I treat each of the 35,302 candidate pairs as one sky position and ask how many land within r of a catalogue source if the sources were scattered at random. The expected number is 35,302 x density x pi r2. For r = 5 arcsec, pi r2 is 78.5 arcsec2, which is 6.06e-6 deg2. That gives about 19 pairs for RACS-low DR1, 22 for RACS-mid, 40 for the RACS-low2 upper case and 6 for SUMSS. For eRASS1 at r = 5 arcsec I get 17 pairs. X-ray positions are worse than that, so at r = 10 arcsec (pi r2 = 314 arcsec2, 2.42e-5 deg2) it is 69 pairs. For the hard-band list it is 0.3 pairs at r = 10 arcsec.
7. **What that says.** At 5 arcsec, a random radio match per position is about 0.05 to 0.06 percent, and a random eRASS1 match is 0.05 percent at 5 arcsec and 0.2 percent at 10 arcsec. So of 35,302 pairs I should expect a few tens of purely accidental radio or X-ray matches, roughly 20 to 40 per catalogue. Any real counterpart claim for a single pair is therefore weak, but a match rate over the whole set far above these numbers would mean something. If I count matches for the 35,302 and get, say, 60 radio matches at 5 arcsec in RACS-low, that is only three times chance, not a signal.
8. **Caveats.** I assumed a uniform sky density, but radio and X-ray sources cluster and my candidate pairs may sit on massive galaxy groups, which raises the real chance rate. I assumed one position per pair; using both members would roughly double the numbers. I did not apply flux cuts, so a depth cut such as a RACS-low flux limit would lower the counts. Source completeness and the real RACS and eRASS1 position errors are not included. RACS is at 888 MHz and 1.37 GHz, SUMSS at 843 MHz.

- LITERATURE_ROUND_145: box RA 37.7-55.6, Dec -55.0 to -43.5 = 134.3 deg2 (17.9 x cos(-49.25)=0.6523 x 11.5); counts via CASDA TAP and HEASARC TAP (VizieR TAP at CDS timed out, Harvard mirror 404): RACS-low DR1 12,101 (90.1/deg2), RACS-low2 v02 24,858 (185.1, table meaning UNVERIFIED), RACS-mid 13,689 (101.9), eRASS1 main 10,774 (80.2; hard 53), SUMSS 3,559 (26.5), NVSS 0, EMU pilot catalogue 0 in box (its Dec range -63.2 to -48.2); chance matches for 35,302 pairs, one position each: about 19 (RACS-low), 22 (RACS-mid), 6 (SUMSS) at 5 arcsec, eRASS1 17 at 5 arcsec and 69 at 10 arcsec (UNVERIFIED arithmetic, uniform sky assumed); nothing edited in repo

## Round 146 (22 Dec 2026): Where I can get the EMU main-survey source catalogue for my southern box (RA 37.7 to 55.6, Dec -55 to -43.5) and why the pilot table gave 0 rows

I read, through WebFetch, the HTML of the EMU pilot paper (Norris et al., arXiv 2108.00569, first 100k of 162k characters) and the EMU main-survey paper (Hopkins et al., arXiv 2505.08271, characters 0 to 200k of 222k, so the Data availability tail is only partly covered). The PDFs were too large for the tool. For the rest I used the HTML of the EMUSE paper (2506.15090), the ORC/object-detection paper (2506.08439, first 100k of 120k) and the abstract page of 2603.10579, plus web search snippets. I did not query CASDA this round, nothing was downloaded and nothing in the repo was edited.

1. **The pilot paper is about a different part of the sky.** Norris et al. (2108.00569): the pilot (Phase I) covers about 270 deg2 inside the Dark Energy Survey footprint, 944 MHz, ten tiles. The tool derived the tile centres from the paper's Table 3 as roughly RA 20:27 to 22:05 (hours:minutes) and Dec -51:07 to -60:19. The tile names agree: EMU_2059-51, EMU_2034-60, EMU_2042-55, EMU_2115-60, EMU_2132-51, EMU_2027-51, EMU_2118-55, EMU_2156-60, EMU_2154-55, EMU_2205-51 (name is hhmm and Dec in degrees). That is RA about 306 to 331 degrees. My box is RA 37.7 to 55.6, which is 2h31m to 3h42m. So the pilot misses my box in RA by more than 70 degrees. In round 145 I only saw that the table's Dec range (-63.2 to -48.2) did not reach the box, which was incomplete: the box does overlap that Dec range in -55 to -48.2, so the RA is the real reason. The tile-centre RA is the tool's reading of Table 3, I did not see the table myself.
2. **"Hopkins et al. EMU pilot 2" is not a paper I could find.** Hopkins et al. 2025 (2505.08271) is the main-survey overview, and it mentions only the first pilot (Dec -63 to -48). A search for a Hopkins pilot-2 data paper found nothing. What I did find is that the Pilot Survey Phase II (PS2) is an extragalactic field near the celestial equator, about RA 41 to 29 and Dec -12 to +3, and only about 38 deg2 of it is in the western Galactic hemisphere. That comes from the SWAG-X/ASKAP paper arXiv 2511.22319 via the tool; I did not read that paper's own PS2 section and the RA units (degrees or hours) are unclear in the tool's reading. UNVERIFIED (2511.22319). On either reading PS2 is at Dec -12 to +3, so it is not in my box either. I also found no PS2 catalogue paper, so I do not know if PS2 is in the pilot table at all. UNVERIFIED.
3. **The main survey has its own CASDA project.** Hopkins et al. Sect. 8 (as the tool returned it): tiles and Selavy catalogues are publicly available on CASDA under "Project AS201", and a search on that project number returns all publicly available EMU data. The pilot used AS101 (Norris et al.). So the AS101 pilot table and the AS201 main data are separate things.
4. **Public or proprietary.** Same section: the tile mosaics and Selavy catalogues (island and component catalogues per tile, Sect. 4) are public once validated. The value-added EMUCAT products are proprietary to the EMU team until a public release. Sect. 6.1 says EMUCAT is currently served through a TAP server at AusSRC, not at CASDA, and that "first public data release around mid-2025" was anticipated, with three public releases in total over the survey life; the second would hold one half to two thirds of the final data. So I have: Selavy catalogues per tile public on CASDA, merged value-added catalogue proprietary as of the paper (April 2025 text).
5. **Release status in 2026.** I found no EMU data release paper from 2025 or 2026. Two searches (one extended) returned nothing on an EMU DR1; the 2026 "DR1" hits were all Euclid (2611.16510). So whether the mid-2025 public release happened is UNVERIFIED; I could not find any text that says so. Release counts: Hopkins Sect. 1.3 says 307 of 1014 tile observations were validated and released as of April 2025; Sect. 5 says 220 fields passed validation as of July 2024 (the two numbers are from different dates, I did not reconcile them). The 608 of 1014 I noted in round 143 comes from the docs file, not from a paper.
6. **First-year set.** EMUSE (2506.15090) and the ORC paper (2506.08439): 160 tiles, about 4,500 deg2, SBIDs from 45638 to 59612, validated data from February 2023 to March 2024, about 3 million sources, 15 arcsec "conv" images, Selavy catalogues from CASDA. The tool did not return individual tile names, so I cannot say whether the box tiles are inside this set. The ORC paper says nothing on public status, and neither paper gives TAP table names. EMUSE gives the Dec range as -11.4 to the south pole plus some equatorial regions up to +7.0, which includes my box by declination.
7. **Tile numbers for my box.** Hopkins Sect. 3: tiles are named EMU_hhmm+/-dd, 853 tile footprints, tiles north of Dec -10 are split into 5 h A and B halves (161 tiles), and tiles are constant-declination strips north of Dec -70. By that naming my box should be tiles with hhmm from about 0230 to 0345 and dd from about -44 to -55. The exact list needs the footprint table, which the text does not contain, so I cannot give the tile list or SBIDs. UNVERIFIED (2505.08271, Fig. 1 and Fig. 7 are images).
8. **TAP table names.** No paper I read gives CASDA TAP table names for the EMU main survey. The pilot paper says only that the validation metrics are queryable through TAP and that TAP can search AS101 observations. CASDA's data-products page (search snippet) lists continuum island, continuum component and polarisation component catalogues, without names. My round 145 query found only AS101.emu_ps_catalog_v01 in CASDA TAP, which says the main-survey catalogue is not a separate table there. Whether the Selavy component tables for AS201 are in CASDA TAP, and what they are called, I would learn from the TAP_SCHEMA tables, not from these papers. UNVERIFIED.
9. **Next step.** I would list TAP_SCHEMA tables on CASDA for names with continuum_component, then filter by obs_publisher_did or project code AS201 and my box, and check released status; I would also ask the EMU team (or read the CASDA EMU page) about the EMUCAT release, because the merged catalogue is the proprietary piece. Pilot data would not help in this box at all.

- LITERATURE_ROUND_146: pilot table has 0 rows in box because pilot Phase I (Norris 2108.00569, 270 deg2 in DES, project AS101) lies at RA about 20h27-22h05 (tile names EMU_2027-51 ... EMU_2205-51, Dec -51 to -60; centres from tool's reading of Table 3), 70+ deg away in RA, not just the Dec range; main survey is CASDA project AS201 (Hopkins 2505.08271 Sect. 8): per-tile mosaics and Selavy island/component catalogues public once validated, EMUCAT value-added catalogue proprietary until public releases, served via AusSRC TAP, first public release anticipated mid-2025, three releases planned; tile names EMU_hhmm+/-dd (box roughly 0230-0345, -44 to -55, exact list not in text); 307/1014 tiles released April 2025, first-year 160 tiles/4,500 deg2 SBIDs 45638-59612 (2506.15090, 2506.08439); no CASDA TAP table name for AS201 in any paper, no 2025-26 EMU data release paper found, "Hopkins pilot 2" paper not found (PS2 at Dec -12 to +3 per 2511.22319, UNVERIFIED); nothing edited in repo

## Round 147 (22 Dec 2026): COSMOS2025 (COSMOS-Web) catalogue, access and whether it separates the Infinity nuclei

I read the arXiv HTML of Shuntov et al. (first 100,000 characters of about 195,000, then the rest through the tool), the COSMOS2025 site pages, and the Franco et al. data-reduction paper. Everything below is what those pages said; the rest is marked UNVERIFIED.

1. **Paper and release.** Shuntov et al., "COSMOS2025: The COSMOS-Web galaxy catalog of photometry, morphology, redshifts and physical parameters", arXiv:2506.03243, v1 submitted 3 June 2025, no later version listed. Published as A&A 704, A339 (December 2025 issue, bibcode 2026A&A...704A.339S). The arXiv HTML still said "Released on TBD". The COSMOS project news page (dated 18 June 2025) says the catalogue was released "last week", so mid-June 2025 (my reading of that page; no exact day given).
2. **Content.** 784,016 sources over about 0.54 deg2; 694,341 have warn_flag = 0 ("most secure"). Photometry in 37 bands, with SourceXtractor++ (SE++) profile-fitting total photometry in all of them; hot+cold aperture photometry only for HST F814W, the four NIRCam bands and MIRI F770W.
3. **Where to get it.** The paper says the catalogue, plus the NIRCam and MIRI imaging, is released at https://cosmos2025.iap.fr/, with a README describing the columns and an interactive FitsMap view at https://cosmos2025.iap.fr/fitsmap/. The site's download page (catalog_download.php) sits behind a form (first name, last name, email, optional message, captcha) that redirects to the catalogue files; I did not submit it, so I did not see file names or formats. The site's front page lists version v1.1, updated 2026-05-04 (corrected MIRI photometry in tiles B5, B9 and B10, links updated in place). No licence text and no initial release date on the pages I read.
4. **TAP.** No TAP service is mentioned in the paper excerpts, on the news page or on the site front page. I would call it absent from what I read; UNVERIFIED (2506.03243) that none exists.
5. **Is it in IRSA?** Round 126 said no, and I still find no sign of it. The IRSA COSMOS data page lists the COSMOS overview, the primary data (image atlas), cutouts and the IRSA COSMOS catalogue search, and nothing on COSMOS-Web, COSMOS2025 or JWST. A web search for the catalogue plus IRSA returned no IRSA page; the COSMOS-Web data-release page says the mosaics are on the project server (exchg.calet.org/cosmosweb-public/DR1/, per Franco et al., arXiv:2506.03256), and its snippet did not name a host for the DR1.0 catalogue. So the statement still holds as "not found", not as proof.
6. **Pixel scales.** COSMOS-Web mosaics are public at 30 and 60 mas per pixel; 20 mas on request (Franco et al.). The reference HST F814W mosaic is at 0.03 arcsec per pixel.
7. **Detection image and PSF.** Detection is a chi2 coaddition of the four NIRCam bands (F115W, F150W, F277W, F444W), each PSF-homogenised to F444W and noise-equalised, with negative pixels set to zero; initial threshold chi2 = 13.3 (3 sigma, N = 2). PSFs come from PSFEx per mosaic tile (20 tiles) and per band, first-order polynomial across the tile; average size error below 10% by Galsim HSM moments. I did not find an F444W FWHM value in either paper (the tool gave none; the Shuntov PSF appendix only refers to figures). So the detection image is effectively at F444W resolution, but I cannot quote the number. UNVERIFIED (2506.03243, 2506.03256).
8. **Close pairs.** The paper states no minimum separation and I found no close-pair completeness or injection test, as in round 24. The method is a hot+cold SEP detection (cold: 4 sigma, deblend_nthresh 64, deblend_cont 0.001; hot sources inside an enlarged cold ellipse, scale 6, minimum radius 10 px, are removed), then SE++ fits grouped neighbours together, brightest first, in three meta-iterations. The authors also note that faint sources can have brighter companions nearby that spoil effective radii. Nothing in the text says that two sources 1 arcsec apart are kept apart; that is my inference from the method.
9. **Fluxes per object.** Yes in principle: SE++ total photometry exists in all 37 bands, which includes F115W, F150W, F277W and F444W, and the aperture photometry covers them as well. I did not see column names (the README has them). UNVERIFIED (2506.03243) for exact names and for whether each source has a value in every band.
10. **Would it split the Infinity nuclei at 1.17 arcsec?** My reading is likely yes, but I did not check it. The pair is about 7 times the width I would expect for an F444W PSF (the number I have in mind is about 0.16 arcsec, which I did not read here, UNVERIFIED), the nuclei are compact, and the discovery paper says it found them by looking at the COSMOS-Web NIRCam mosaic (arXiv:2506.15618, as noted earlier). The risk is the rings: the extended light around each nucleus could cause the cold mode to merge them or the hot mode to add fragments. The only way to know is to look up the object near RA 150.05912, Dec +2.21992 in the catalogue and see whether it has one entry or two (or more). I have not done that, and the files sit behind the form.
11. **What I would do next.** Fill in the form myself (it is an email request, so it is a step for Erik, not for me), download the catalogue, and cone-match the three Euclid rows from round 138 at 0.1 and 1.5 arcsec. If COSMOS2025 lists two nuclei, it gives the truth table for the pair and F115W to F444W fluxes in one place; if it lists one, that is itself a data point on how the deblender treats a 1.2 arcsec ringed pair.

- LITERATURE_ROUND_147: COSMOS2025 = Shuntov et al. arXiv:2506.03243 (v1 3 Jun 2025; A&A 704, A339; project news says released mid-Jun 2025; site shows v1.1 updated 2026-05-04); access via cosmos2025.iap.fr form-gated download plus README and FitsMap; no TAP found; not in IRSA (IRSA COSMOS page lists no COSMOS-Web/JWST, same as round 126); 784,016 sources; detection chi2 image of F115W+F150W+F277W+F444W homogenised to F444W, PSFEx PSFs per tile/band, F444W FWHM not read; hot+cold SEP + SE++ grouped fits, no minimum separation or pair completeness stated; SE++ total photometry in 37 bands incl. the four NIRCam bands, column names UNVERIFIED; Infinity 1.17 arcsec split likely but UNVERIFIED until the catalogue is cone-matched; nothing edited in repo

## Round 148 (22 Dec 2026): What published models say about ring radius, ring width, contrast and timing in a head-on collision with two ringed nuclei, and what my GalSim generator should use

I read these papers myself: Lynds and Toomre 1976 (ApJ 209, 382; no arXiv id, I read the full OCR text of the ADS scan), the Infinity Galaxy paper (arXiv 2506.15618, HTML, two passes, the middle part with Sec. IV.1 and IV.3 only through a summary), Fiacconi et al. (arXiv 1111.0028, ar5iv HTML), Renaud et al. (arXiv 1709.02826, first 100k of 129k characters) and Wu and Jiang (arXiv 1308.2024, ar5iv HTML). Several of these came through a fetch tool that summarises the page, so numbers marked "tool reading" are not checked against the page by me. Nothing downloaded for data, nothing edited in the repo, and I did not repeat the GalSim vetting. The file I read for the generator is src/infinity_hunt/synth.py and the 2.1 sits in src/infinity_hunt/crossmatch.py and ring.py.

1. **What the first double-ring model says (Lynds and Toomre 1976).** They model II Hz 4 as an axial penetration of one Gaussian disc by another mass, with the two central masses at a centre-to-centre separation r0/3 when they interpenetrate. For the model ring they give the major axis (the diameter, viewed at 45 degrees) as about 2.0, 2.7 and 3.3 times r0 in frames 2, 3 and 4, and 2.3, 3.1 and 3.9 times r0 for a half-mass intruder, so only about 15 percent larger. They say the speed of the wave keeps "an approximate equality between the diameter of the expanding ring and the distance to the receding intruder" in frames 1 to 4. So in their test-particle model the diameter grows roughly linearly with time and tracks the distance between the two centres. In my reading that means ring radius over centre separation is about 0.5 for a single ring around the target while the intruder recedes. It is my reading of one sentence, not a number they tabulate for two rings.
2. **What they say about the two rings of II Hz 4.** The companion "seems embedded in a second and much fainter ring" (abstract). They find "similarities in shape and dimensions of the rings" and say the nuclei are noncentral in both rings. The physical size is only for the principal ring: a 30 arcsec major axis, about 30 kpc by their distance scale. They give no ring radius for the faint ring, no nuclear separation in kpc, no ring width and no brightness ratio, beyond "much fainter". They also say the second ring needs a disc of comparable radius and a favourable orientation, perhaps one quarter of all orientations, and that the impact must be within about the central 15 percent of the disc radius.
3. **What the Infinity Galaxy paper gives (arXiv 2506.15618, z = 1.14).** Projected nuclear separation about 10 kpc; deprojected about 15 kpc assuming round rings and a tilt of about 40 degrees (Sec. IV.3); ring axis ratio b/a about 0.77 (Fig. 10 caption); nuclei with r_e about 0.9 kpc (NW) and 0.4 kpc (SE) in F444W; stellar masses about 8e10 and 1.8e11 solar masses; time since collision about 50 Myr from a velocity difference of about 260 km/s over 15 kpc. The wording is "figure eight", "dual-ring morphology" and "a prominent ring or shell" around each nucleus. The text I got does not contain a ring radius, a ring width, a ring-to-separation ratio or a ring-to-nucleus brightness ratio. It says only that rings and nuclei are both prominent in F277W, F356W and F444W with little colour variation. The word Cartwheel does not appear in it. So no published number tells me how large the rings of this one object are compared with its separation. I could not read the figure.
4. **Ring radius against time, single-ring models.** Fiacconi et al. (1111.0028, Arp 147, v_rel 900 km/s at start): ring begins forming 20 to 30 Myr after the collision, diameter 15 to 19 kpc at about 50 Myr, so a radius of 7.5 to 9.5 kpc (the radius is my division); typical mean radial velocity about 140 km/s against an observed 113 km/s. Renaud et al. (1709.02826, Cartwheel-like, mass ratio 1:2): the ring expands at about 120 km/s, roughly constant over the first 200 Myr, outer radius about 17 kpc at 90 Myr, and the ring dissolves at about 200 Myr. I did not find a 22 kpc Cartwheel match in the 100k characters I read. Wu and Jiang (1308.2024): first-generation ring speeds 116, 108, 91 and 87 km/s for four systems, ring lifetime about one dynamical time. By my arithmetic 120 km/s over 50 Myr is about 6 kpc, which matches the order of the Infinity separation of 10 to 15 kpc.
5. **Ring width and contrast.** Fiacconi et al.: no width and no contrast number in the text; the gas ring is thinner than the stellar one and the density peak is only shown in a figure. Renaud et al.: no outer-ring width; the inner ring is about 2 kpc wide and its density contrast is "much lower" than the main ring's. Wu and Jiang: S3 had two rings of equal width, 2.8 kpc, at the same time, at radii of about 11 and 17 kpc (ratio 1.55 by my division); the widest ring in S2 about 10 kpc; largest average density contrast in S2 about 5; observed inner-ring contrast 0.09 to 0.9. Their definition of contrast I did not read. These are surface densities of simulated particles, not surface brightnesses in a band, so none of them is a flux ratio I can paste into the generator. From the S3 numbers my own width over radius is about 0.16 to 0.25 (2.8 over 17 and 2.8 over 11), and only for that one pair of rings.
6. **Two rings from one collision is not the same as two ringed nuclei.** The two coexisting rings in Wu and Jiang S3 are first and second generations around one target. They report nothing about two nuclei. In Lynds and Toomre two separate discs each get a ring. The Infinity case looks like the second kind. The generator needs the second kind.
7. **What I did not read.** Elagali et al. (EAGLE ring galaxies, arXiv 1807.08251): I saw only the abstract (about 83 percent of rings from interactions, long-lived rings above 2 Gyr); the PDF came back unreadable, so no ring sizes, UNVERIFIED (1807.08251). Mapelli and Mayer (MNRAS 420, 1158, the off-centre-collision paper; I believe arXiv 1111.0028 is Fiacconi's, so the id for Mapelli and Mayer is UNVERIFIED, search showed 1206.5813 but I did not open it) and the Auriga's Wheel paper (arXiv 1203.2610) are known to me only by search snippets, UNVERIFIED. Appleton and Struck-Marcell 1996 (Fund. Cosmic Phys. 16, 111) and Smith and Wallin 1992 had no id in my results and I read neither, UNVERIFIED. Struck 2010 I did not find. The Vorobyov and Bizyaev paper (astro-ph/0301525) has the Cartwheel outer ring at about 100 km/s by search snippet only, UNVERIFIED.
8. **Is sep/2.1 supported?** At 2.1 the ring diameter is 0.95 times the separation, so the two rings nearly touch, which is how the figure eight looks. The only published statement I read that bears on it is Lynds and Toomre: ring diameter about equal to the distance to the receding mass (radius over distance about 0.5, 2.1 gives 0.476). That is a single-ring statement. For the Infinity Galaxy I found no ring radius in the text. So 2.1 is a reasonable centre value but it is not a measured number for any object, and I should say so in the docs.
9. **What the generator should use.** (a) Keep sep/2.1 as the central value but do not present it as a literature value. (b) Draw ring radius over separation from a range instead of one number. I suggest 0.35 to 0.60, which is my choice: its middle is about 0.48 as in Lynds and Toomre, its top lets the rings overlap, and its bottom gives clearly separate rings. It is not from a paper. (c) Draw the two ring radii independently within about 15 percent, because Lynds and Toomre found about 15 percent difference for a half-mass intruder and Infinity has two unequal nuclear masses (8e10 and 1.8e11); this is my reading. (d) Make rings elliptical with axis ratio about 0.77 for some fraction of cases, the one measured value from Infinity. (e) For width use sigma over radius of 0.07 to 0.12, which is FWHM over radius of about 0.16 to 0.28 and covers the S3 range in item 5; this is my arithmetic and my choice. (f) Keep ring_frac as it is. The papers give particle density contrasts, not band flux, so nothing here justifies a different value; I would test a wide range, with the ring peak between about 0.2 and 2 times the bulge peak, and say it is untied to a paper. (g) Time evolution: I would not model it, because the ratio of ring radius to separation changes only on a scale of 50 to 200 Myr and a fixed image is one snapshot, but I would let the ratio vary as in (b) to stand in for the age.
10. **Where I am unsure.** I did not see any figure, so every "looks like" statement is from text. Several numbers come from a summarising fetch tool and may contain slips; the Lynds and Toomre numbers I read in the OCR text and the Infinity numbers in two fetches that agreed. Different papers define ring radius differently (density peak, outer edge, major axis), so I should not mix their numbers in one formula.

- LITERATURE_ROUND_148: Lynds and Toomre 1976 (ApJ 209, 382, read OCR text): model ring major axis 2.0, 2.7, 3.3 x r0 (2.3, 3.1, 3.9 with half-mass intruder), diameter about equal to distance to receding intruder (my reading: R/d about 0.5, sep/2.1 gives 0.476), second ring "much fainter", no radius, width or contrast number for it; Infinity Galaxy (2506.15618): sep 10 kpc projected, 15 deprojected, ring b/a 0.77, dt about 50 Myr, no ring radius or width in text read, no Cartwheel mention; ring expansion about 100-120 km/s (Fiacconi 1111.0028, Renaud 1709.02826, Wu and Jiang 1308.2024), Wu and Jiang S3 widths 2.8 kpc at R 11 and 17 kpc, particle contrast up to about 5; Elagali 1807.08251, Mapelli and Mayer, Appleton and Struck-Marcell, Smith and Wallin not read (UNVERIFIED); recommend sep/2.1 as centre only, draw R/sep from about 0.35-0.60 (my choice), radii differing up to 15%, b/a 0.77 for some, sigma/R 0.07-0.12; nothing edited in repo

## Round 149 (22 Dec 2026): What arXiv asks of a first-time submitter to astro-ph.GA or astro-ph.IM, what it says about AI-assisted writing, whether an upper limit with a code repository fits, and whether Euclid DR1 needs a publication-policy check

Question: for the plan in docs/WRITEUP_OUTLINE.md (a short null-result note of 1,000 to 1,500 words in the style of an RNAAS Research Note, with an upper limit and a public repository), what do I have to arrange before I can post it on arXiv, and does the Euclid licence add a step?

1. **Endorsement is required for a first submission.** The arXiv endorsement page (info.arxiv.org/help/endorsement.html) says users must be endorsed before submitting their first paper or a new category. At least one positive endorsement per endorsement category is needed.
2. **Who can endorse.** The page says endorsers must have authored a certain number of papers in the endorsement domain, only papers from three to five years ago count, and endorsers must be registered as authors of those papers and hold an active endorsement themselves. For students it names a thesis advisor or another professor in the field who is an active arXiv author. I did not read the exact paper count.
3. **A university email is not enough on its own.** The page says an institutional address helps only if I have also claimed a paper a co-author submitted, and that some accounts with an institutional email and claimed papers still need a personal endorsement. I have no claimed papers, so I should plan on a personal endorsement.
4. **How the request works.** I start a submission, then send the endorsement request email, which carries a link for the endorser and leads to a six-character code the endorser enters. The page warns against mailing many people at once or the same person repeatedly.
5. **Astro-ph handling UNVERIFIED.** The page does not mention astro-ph, so I do not know whether GA and IM are separate endorsement domains or one astro-ph domain. The page only says physics is an exception where individual classes are domains. I will see which category the form asks for.
6. **A cross-check page failed.** info.arxiv.org/about/policies/endorsement.html returned 404, so everything above comes from the help page alone.
7. **What arXiv says about AI-assisted writing.** The submission help page (info.arxiv.org/help/submit/index.html) says nothing about AI or LLM tools. Two other sources do. The arXiv blog post of 1 October 2026 (updated rate-limit policy) says AI is allowed as a research tool if it is disclosed and the work meets arXiv's standards. A secondary report of 14 May 2026 (Gigazine, via a web search summary, not arXiv's own text) says a moderator announced that authors who submit papers with unchecked LLM output, such as invented references, face a one-year ban, and that every author is responsible for all content however it was produced. I did not find arXiv's own wording of that rule, so the ban details are UNVERIFIED.
8. **What this means for me.** I should disclose in the note how AI tools were used, check every reference against its source by hand, and name myself as responsible for all content. The disclosure format is not specified anywhere I read.
9. **Rate limits.** The 1 October 2026 post says two submissions per calendar month across all categories and three active at once. One note is far below that.
10. **Scope.** The astro-ph page describes astro-ph.GA as phenomena pertaining to galaxies or the Milky Way, including galactic nuclei, active galactic nuclei, supermassive black holes and gravitational lenses. astro-ph.IM covers data analysis and statistical methods and software and database design. A search for galaxy collisions with a rate limit fits GA by topic. The search method and the code repository would fit IM as a secondary category. Whether moderators accept a pure upper limit is UNVERIFIED, because neither page says anything about null results. The submission page asks for topical and refereeable scientific contributions, and I think a limit with a stated method qualifies, but that is my reading.
11. **A public repository is not a problem on arXiv's side.** I found no rule against linking code. Per docs/WRITEUP_OUTLINE.md, no DR1 pixels may sit in that repository (licence, item 12).
12. **Euclid DR1 licence and credit, read on the page.** The DR1 data page (cosmos.esa.int/web/euclid/dr1-data) says all DR1 data is released under CC BY-NC 3.0 IGO. The DR1 credits page (cosmos.esa.int/web/euclid/dr1-data-credits) gives the credit line "Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026" for non-publication uses. For papers it gives "This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026" with the DOI 10.57780/esa-d079c51. It also asks me to cite the DR1 papers listed on its DR1 Papers page, and to cite Navarro et al. (2024) if I use ESA Datalabs. This matches what round 113 recorded.
13. **No Consortium publication-policy check is mentioned.** Neither the DR1 data page nor the credits page mentions a Euclid Consortium publication policy or any approval before publishing. The Q2 credits page does not either. That only covers these pages. Whether the Consortium has an internal rule that binds outside users is UNVERIFIED, and I did not find a DR1 paper that states one. I also did not open the ESA Terms and Conditions that the page links to. The ESA press page for DR1-Foundation reportedly lists a different licence (CC BY-SA 3.0 IGO or the ESA standard licence), seen only in a search summary, so I should read the licence on the archive page I download from before submission.
14. **"NC" and arXiv.** The page does not explain what non-commercial means in practice. I post only derived numbers and a candidate table, not pixels, and arXiv's own licence choice for my note is a separate setting I have not read.
15. **Next steps for me.** Ask an astronomer with recent arXiv papers in the field to endorse once the draft exists. Add the DR1 acknowledgement, DOI and DR1 citations to the draft. Open the ESA Terms and Conditions page once and read it. Ask the Euclid helpdesk only if that page leaves a doubt. Check arxiv.org for the AI-disclosure wording again on the day of submission.

- LITERATURE_ROUND_149: arXiv endorsement help page read: endorsement required before first submission, at least one per category, endorsers need papers in the domain (3-5 years old), institutional email alone not enough (needs claimed paper, and may still need personal endorsement); astro-ph not named there (GA/IM domain handling UNVERIFIED); policy page 404; submit help page silent on AI; blog 1 Oct 2026 says AI use allowed if disclosed, rate limit 2 per month; May 2026 one-year ban rule for unchecked LLM output only via secondary report (UNVERIFIED); GA scope covers galactic nuclei/AGN/lenses, IM covers methods and software; null-result fit UNVERIFIED; Euclid DR1 CC BY-NC 3.0 IGO, credit line and DOI 10.57780/esa-d079c51 on cosmos.esa.int credits page, no Consortium publication-policy or approval mentioned there (internal rule UNVERIFIED, ESA T&C not read)

## Round 150 (22 Dec 2026): Scoop check for the Infinity galaxy (2506.15618) and the Cosmic Owl (2506.10058), last three months

I read the tail of docs/LITERATURE.md and grepped it for earlier checks. Then I queried the arXiv API (export.arxiv.org, newest first) through WebFetch with abstract-level keyword searches, and ran two web searches. I read abstracts and listing rows only, no full texts, and what I saw came through a summarising reader, so wording is second hand. Nothing was downloaded and nothing in the repo was edited.

1. **Earlier checks in the file.** Line 7 (top summary, undated): "Nobody has published a search for Infinity-like (twin-ring) systems" and no rate in either discovery paper. Round 3, section R3.2 (16 Dec 2026): same verdict at abstract level, confidence moderate; Semantic Scholar gave HTTP 429, ADS needs a token, INSPIRE returned unrelated papers. Round 72 (20 Dec 2026): no competing paper, 2611.16109 seen by title only. Round 86 (21 Dec 2026): newest follow-ups to both papers, header only in my tail read. Line 2147 and line 2263 repeat "nobody has published a competing explanation" and "nobody has published a forecast".
2. **Citations of the two papers.** I have no real citation list. ADS needs a token and Semantic Scholar was blocked earlier, so I did not retry them. A web search for papers citing 2506.15618 returned no list, only the paper itself and press pages. So "nothing cites them in the last 3 months" is UNVERIFIED. I can only say that none of the abstracts I list below mention the Infinity galaxy or the Cosmic Owl.
3. **Newest ring paper, one new id: arXiv:2612.30053 (18 Dec 2026), Cooper et al., "An Ultra Infrared-Luminous, Optically-Extended Galactic Ring Candidate at z=4.05".** RUBIES-166691 in UDS has a clumpy ring and tentative kinematic support for a collisional origin, which the abstract calls the highest-redshift collisional ring so far. I read the abstract page: it has no mention of Infinity, Cosmic Owl, figure-eight, double ring or a rate. It is a single ring, so it does not compete with my search, but the full text might cite the two discovery papers (UNVERIFIED, not read).
4. **Other collisional-ring papers of the last 3 months or just before, all single-ring systems (abstract level).** arXiv:2605.29618 (28 May 2026), a new Cartwheel-like ring galaxy, the Eridanus Wheel, at z=0.0856 in DESI Legacy imaging. arXiv:2604.13655 (15 Apr 2026), HST clusters in the Arp 147 ring. arXiv:2603.15899 (16 Mar 2026), a Type Ia supernova in a 70 kpc collisional ring. arXiv:2603.12429 (12 Mar 2026), integral field stellar populations of three collisional ring candidates. arXiv:2603.11575 (12 Mar 2026), JWST PEARLS clumpy ring at z=4.0148, probably collisional. arXiv:2512.14874 (16 Dec 2025), GA-NIFS ring candidate from a head-on collision at z=3.08. arXiv:2509.12308 (15 Sep 2025), Khoram et al., a collisional ring at z=1.61 with quenching. None of the abstracts mentions a double ring or a rate. Only 2512.14874 and 2612.30053 are inside or near the last three months by date.
5. **Direct-collapse and seed papers from Oct to Dec 2026.** A search on "direct-collapse", "II Hz 4", "binary collisional ring" and "twin ring" returned 15 entries from 2 Oct to 21 Dec 2026, for example arXiv:2612.35148 (21 Dec, Little Red Dots and light seeds) and arXiv:2611.36572 (26 Nov, synchronized-pair seeding of LRDs). The summariser flagged none as mentioning the Infinity galaxy or the Cosmic Owl. That is a gist-level reading, so a citation inside a full text is not excluded (UNVERIFIED).
6. **Searches for more figure-eights or double rings.** An abstract search for head-on collision plus Euclid or JWST gave only 2606.05144 (3 Jun 2026, NGC 1052 distances, off topic), 2603.11575, 2512.14874 and 2506.15618 itself. A web search for 2026 papers finding double-ring analogues in Euclid Q1 found none. I also found no paper on collisional ring pairs in Euclid DR1 or in COSMOS-Web. A Euclid Q1 ring paper cited as 2609.36096 came up only through a GitHub pull request of mine (PR 104), not from arXiv, so I did not verify that id (UNVERIFIED). Per that source it has no figure-eight or double-ring class.
7. **Euclid DR1 listing.** The Euclid-and-ring query returned 43 hits, but I read only the first two (both lensing: 2611.15891 and 2611.15883, 11 Nov 2026), the page was truncated. So 41 hits are unread (UNVERIFIED), and a Euclid DR1 ring or pair paper could sit among them.
8. **Rates and upper limits.** The ring-rate query returned occurrence-rate papers for polar rings (2611.36005, 26 Nov 2026, nine polar-ring galaxies; 2311.03529 and 2309.05841, 1 to 3 percent incidence) and a void ring sample (2604.09983, 341 ring galaxies, 11 Apr 2026). None of them gives a rate or limit for double-ring head-on collisions at z about 1. For that, my estimate of 0.3 to 10 expected systems in DR1 Wide (round 92) still has no published counterpart I can find.
9. **Verdict as of 22 Dec 2026.** I found no paper that searches for Infinity-like or double-ring systems and no rate or upper limit for them. Confidence is moderate at best: abstract-level keyword searches, no working citation index, 41 of 43 Euclid-ring hits unread, and the arXiv API search only matches words in the abstract. The one step that would raise it is a citation list from ADS or Semantic Scholar with a token, which I cannot do from here.

- LITERATURE_ROUND_150: scoop check 22 Dec 2026, abstract level via arXiv API and web search: no paper found that searches for figure-eight/double-ring head-on collisions or gives a rate/upper limit (Euclid Q1, DR1 or COSMOS-Web); no abstract seen mentions Infinity (2506.15618) or Cosmic Owl (2506.10058); newest ring paper arXiv:2612.30053 (18 Dec 2026, RUBIES-166691 single collisional ring at z=4.05); other single-ring papers 2605.29618, 2604.13655, 2603.15899, 2603.12429, 2603.11575, 2512.14874, 2509.12308; citation lists UNVERIFIED (ADS token, Semantic Scholar blocked), 41 of 43 Euclid-ring hits unread, 2609.36096 UNVERIFIED; earlier checks line 7, R3.2 (16 Dec), Round 72 (20 Dec), Round 86 (21 Dec); nothing edited in repo

## Round 151 (22 Dec 2026): What flux_detection_total is in the Euclid DR1 MER catalogue

I looked up the definition that rounds 137 and 138 left open. It is a Kron total flux on the detection image, so a 3 uJy cut on it is a cut on the total flux of the detected object, with some caveats. I also checked which table the total-flux collect read, and it was not the one I used in round 138.

1. **Sources.** (a) The MER Photometry Cookbook, euclid.esac.esa.int/dr/q1/dpdd/merdpd/merphotometrycookbook.html, read through WebFetch. This page sits under the Q1 path, so I read it as the Q1 wording and did not find a DR1 column card. (b) The DR1 photometry validation paper on COSMOS, arXiv 2611.16825, full text from the PDF via pdftotext. I did not open 2503.15305 (the Q1 paper).
2. **Definition.** The Cookbook calls FLUX_DETECTION_TOTAL the reference total flux, measured within a Kron aperture in the detection mosaic, and says it is the counterpart of SExtractor FLUX_AUTO. The DR1 paper says the same in its own words: the flux within an ellipse with semimajor axis 2.5 Kron radii, with the Kron radius from equation 2 of Romelli et al. 2026 (I did not read that paper). Units are uJy and the zero point is 23.9 in all bands, so I_E = 23.9 - 2.5 log10(flux), as used in the repo.
3. **Which image.** The detection mosaic is the VIS mosaic or the NIR-stack mosaic. VIS_DET = 1 means the source was detected in VIS (VIS has priority), VIS_DET = 0 means NIR stack. For VIS_DET = 1 it is the VIS Kron flux, and the DR1 paper treats it as the I_E flux ("the I_E flux in the APHOT row is FLUX_DETECTION_TOTAL"). For VIS_DET = 0 the Cookbook calls the value a non-physical NIR-stack flux. That is why scan_dr1.py adds vis_det=1 to the query for this column.
4. **Relation to the other columns.** FLUX_VIS_PSF is a PSF-fitting flux on VIS only (Cookbook). FLUX_<band>_SERSIC is a single-Sersic model flux from SourceXtractor++, a model total, and the paper uses it as a separate method (SERSIC) next to APHOT, which is the Kron flux. FLUX_<band>_nFWHM_APER (n = 1 to 4) are fixed circular apertures of n times the worst-band PSF FWHM on PSF-matched images, so they are not total fluxes. The other-band totals are built from the detection total by a colour term, for example F_H,tot = FLUX_DETECTION_TOTAL x FLUX_H_nFWHM_APER / FLUX_VIS_nFWHM_APER. This agrees with what I saw in round 138, where Sersic and 3 FWHM aperture fluxes were within 30% of the total and the PSF flux was 11 to 28 times lower. I read the PSF flux as the compact part only; the Cookbook does not say that, so it stays my reading.
5. **Reliability.** DET_QUALITY_FLAG is described as encoding the reliability of FLUX_DETECTION_TOTAL. Bits: 1 contaminated by neighbours or bad pixels, 2 blended with another source (PARENT_ID not -1), 4 saturated, 8 close to a border, 128 in the VIS bright star mask, 256 in the NIR bright star mask, 512 in an extended object area, 1024 skipped by deblending. For a blended source (bit 2) the Kron flux is measured after deblending, but the pages I read do not say how the flux is shared. UNVERIFIED.
6. **Wide and deep.** The Cookbook does not mention wide or deep mode. The DR1 paper uses MER final catalogues for both deep and wide tiles and uses FLUX_DETECTION_TOTAL as the I_E flux in the comparison for both depths, which I read as the column existing in both. Two checks from my own runs back this up: round 138 selected it from euclid_dr1_mer_catalogue_deep_mode (480 columns), and the total-flux collect queried it in the wide table (point 8). Neither is a documentation statement. I did not read a column list for the wide-mode table itself.
7. **Is a 3 uJy cut a cut on the total flux of the detected object?** Yes for VIS_DET = 1: it is a Kron total flux in VIS, so the cut is on the total I_E flux of that catalogue entry. Three caveats. (a) The entry is what the deblender made, so a galaxy split in two has two entries and each carries its own share; the cut is on the piece, not on the whole system. (b) A Kron aperture misses some outer light of faint extended objects (general property of Kron fluxes, not read in the Euclid pages, UNVERIFIED for MER). (c) For VIS_DET = 0 it is not a physical flux, so the vis_det = 1 condition has to stay.
8. **Which table the total-flux collect used.** The WIDE survey. scripts/scan_dr1.py sets CATALOGUE = "euclid_dr1_mer_catalogue_wide_survey" and COLLECTION = "euclid_dr1_wide_DpdMerBksMosaic", and the query adds vis_det=1 and spurious_flag=0 for flux_detection_total (lines 24, 25, 80). I opened the first npz in ~/ih-runs/dr1_total/npz and its flux_col entry reads flux_detection_total; the tile list is at RA about 49, Dec about -55 (tiles.csv). docs/TOTAL_FLUX_SCORING_PLAN.md does not name a table, it only says the collect has 462 pilot tiles. So the collect is wide and the Infinity numbers of round 138 are deep (COSMOS is only in deep_mode, STATUS.md 16 Dec). The 3 uJy floor means the same column in both, but the wide mosaic is shallower, so I would not read the Infinity result as how the wide collect would see a system like it. I did not check whether wide_survey and wide_mode hold the same rows. UNVERIFIED.
9. **Not checked.** The DR1 column card for the table itself, the Romelli et al. MER paper, the Q1 paper 2503.15305, any statement that the Kron flux is split between deblended children, and whether the wide_survey and deep_survey tables carry all 480 columns.

- LITERATURE_ROUND_151: FLUX_DETECTION_TOTAL = Kron total flux (SExtractor FLUX_AUTO counterpart, ellipse of 2.5 Kron radii) in the detection mosaic (VIS if VIS_DET=1, NIR stack otherwise, then non-physical), uJy, ZP 23.9 (MER Photometry Cookbook, Q1-path page; arXiv 2611.16825 text); PSF = VIS PSF fit, SERSIC = single-Sersic model total, nFWHM_APER = fixed circular apertures on PSF-matched images, not totals; DET_QUALITY_FLAG is its reliability flag; DR1 paper uses it for both deep and wide, round 138 got it from deep_mode and the collect from wide_survey; a 3 uJy cut is a cut on the total I_E flux of the catalogue entry (after deblending) when vis_det=1; the total-flux collect used euclid_dr1_mer_catalogue_wide_survey, Infinity numbers are deep; nothing edited in repo

## Round 152 (22 Dec 2026): Does the wide-survey table hold the Infinity galaxy, and does it split it like the deep table?

I ran the round 138 cone query against the wide-survey table. It returned no rows, so there is nothing to compare and the wide collect cannot see this object.

1. **Query.** IRSA TAP sync, table euclid_dr1_mer_catalogue_wide_survey, cone of 3 arcsec around RA 150.0591202, Dec +2.2199215, one synchronous call, no credentials. The script is q152.py in the scratchpad, a copy of q138.py with only the table name changed. The column list came back with 480 columns, and object_id, ra, dec, flux_vis_psf, flux_detection_total, flux_vis_sersic, vis_det and the flag columns all exist, so the query itself was valid.
2. **Result.** 0 rows. The table has no source within 3 arcsec of the position.
3. **Which would pass the 3 uJy cut.** None, because there are no rows.
4. **Separations between them.** None to report.
5. **Does the wide table split the object like the deep one.** I cannot say. The deep table gave three entries (A, B and C at 0.07, 0.33 and 1.08 arcsec), and the wide table gave nothing, so there is no split to compare.
6. **What I read into this.** My reading is that the wide survey simply does not cover COSMOS at this position, which fits round 151, where I wrote that COSMOS is only in deep_mode (STATUS.md, 16 Dec). I did not prove the missing coverage. A larger cone count would have confirmed it, but those queries ran past two minutes and I stopped them, so the reason for the empty result is UNVERIFIED. An empty result because of a position or column mistake is unlikely, since the deep query with the same coordinates returned rows.
7. **Consequence.** The Infinity galaxy cannot serve as a check of the wide total-flux collect. Round 138 stays the only measurement of it, and it is a deep-table result. Nothing edited in the repo.

- LITERATURE_ROUND_152: IRSA TAP sync, euclid_dr1_mer_catalogue_wide_survey, same 3 arcsec cone at 150.0591202 +2.2199215 as round 138, columns valid (480), 0 rows; so no row passes the 3 uJy cut, no separations, and no comparison with the deep split (A, B, C) is possible; probably the wide survey does not cover COSMOS (consistent with STATUS.md 16 Dec), but wider cone counts timed out and the cause is UNVERIFIED; Infinity result of round 138 remains deep-only; nothing edited in repo

## Round 153 (22 Dec 2026): How often does deep MER split or merge what wide keeps, and what does it mean for counting 0.3 to 2 arcsec pairs in the wide table versus the deep table?

I went back to the two DR1 papers behind round 141 point 3 and read the deblending parts closely, this time from the full PDF text. Short answer: neither paper gives a rate for deep splitting what wide keeps as one, or the reverse, and neither gives anything by separation. I do have a few hard numbers about wide-versus-deep matching and about how many deep sources carry the blended flag. I only claim what I read and mark the rest UNVERIFIED.

1. **Sources read.** The DR1 COSMOS photometry validation (Gasparetto et al., arXiv 2611.16825): full text via pdftotext, including Sect. 4.2, 5.3, 6.3, 6.4, the Fig. 10 and Fig. 11 captions and legends, and the conclusions. The DR1 MER overview (Kümmel et al., arXiv 2611.17832, listed in round 141): Sect. 6.1 and Figs. 13 and 14, read in the PDF text. The rest of the MER overview I did not read in this round (UNVERIFIED).
2. **What 2611.16825 says about the deep configuration.** In Sect. 5.3 the authors write that many more objects are missing from the deep catalogue than from the wide one in the spec-z case, and that this is "due to a suboptimal deblending configuration used for the processing of the deep fields in DR1", a known issue in OU-MER. The effect in their words is fewer sources in the strict cross-match and an overestimated flux, because the source was not deblended and its segmentation includes pixels of neighbours. So the documented direction for deep is merging, not splitting. In Sect. 6.4 they say the deblending parameters were not optimised for the deep processing, and that a reprocessing of the COSMOS deep tiles with a different configuration deblended the Fig. 9 source. They call the analysis of that reprocessing "under way", so no numbers.
3. **Numbers in 2611.16825 for matched sources.** All are matches to COSMOS2025 within 0.1 arcsec (Sect. 4.2), not wide-to-deep matches. Spec-z sample: 8,631 objects match the deep MER catalogue and 9,081 match the wide one, so wide holds about 450 more (5 percent, my arithmetic). Photo-z sample: 69,729 deep and 54,146 wide, which the paper does not tie to deblending (depth is the obvious reason, my reading). Deep catalogue, DEBLENDED_FLAG=1 share: about 40 percent in the spec-z case (the Fig. 10 legend for I_E, SERSIC, has 3,632 of 8,614 flagged, 42 percent by my division) and about 20 percent in the photo-z case (Fig. C.4 legend, I_E, 14,617 of 69,115, 21 percent). The 8,614 and 69,115 subcounts differ from the 8,631 and 69,729 matches I see in Sect. 4.2 and 5.3 of 2611.16825, and I did not find where the smaller numbers come from, so I would quote the 8,631 and 69,729 and treat the two flagged counts as unchecked. The flagged share is higher at bright magnitudes (Fig. 11 caption). For wide the Fig. 11 curves exist, but I found no wide DEBLENDED_FLAG counts in the text or legends, so I cannot give a wide fraction (UNVERIFIED, Fig. 11 not read as numbers).
4. **What the flag means, and why those 40 percent are not a split rate.** Footnote 11 says DEBLENDED_FLAG=1 means the object was initially contaminated by nearby objects in the detection image and was then separated from them by the deblender. So it marks any source that came out of a blended parent, including a faint real neighbour next to a bright galaxy. It does not say one galaxy was cut in two. The paper itself says that a positional match "does not automatically guarantee a good deblending" (Sect. 4.2). There is one wrinkle I could not resolve: the Fig. 9 example is labelled DEBLENDED_FLAG=1 in deep, while the text says the source was not deblended in deep. I did not find how the paper reconciles that (UNVERIFIED).
5. **What 2611.17832 gives for wide versus deep.** Sect. 6.1 compares MER tile 102020534 (Euclid Wide Survey, in EDF-S, about 2.5 ks in I_E) with a deep catalogue built from the nine overlapping EDF-S tiles (about 27 ks in I_E). Within a maximum distance of 0.3 arcsec, 96,704 of 114,810 wide objects have a deep match. The unmatched wide objects number 18,106 (16 percent, my subtraction), 54 percent of them VIS-detected (about 9,800 by my arithmetic) and 46 percent NIR-detected. The paper traces the unmatched ones to a limited number of features shown in Fig. 13: diffraction spikes, different S/N at the same position that "leads to very different deblending results", diffuse NIR detections and bad pixels in the NIR. Only rows 3 and 4 of the eight example rows in Fig. 13 are deblending mismatches. The paper gives no count for that sub-group and no separation distribution. Its conclusion is "an over-deblending for the wide and an under-deblending for the deep survey data".
6. **Direction of the mismatch.** Both papers agree on the sign. Deep merges neighbours that wide separates (2611.17832 Sect. 6.1, 2611.16825 Sect. 5.3), and the DR1 overview adds that a smaller deblender scale factor, tried to fix this, "could also lead to over-deblending in others" (Fig. 14, bottom panels). I found no statement that deep splits what wide keeps as one, apart from that remark about the new configuration. So for the reverse direction I have no number at all. The overview only matches wide to deep, so the share of deep objects without a wide partner is not given (UNVERIFIED, I did not see it).
7. **Separation dependence.** Nothing. The match radius is 0.3 arcsec, and the one place the papers touch separation is that radius and the 0.1 arcsec COSMOS match. I found no plot or table of split or merge rate against pair separation in either paper. Round 141 and the earlier rounds in docs/LITERATURE.md found none in the Q1 MER paper either, so this gap stands.
8. **What this means for the 0.3 to 2 arcsec pair count (my reasoning, not read in a paper).**
   - The wide table and the deep table are not two measurements of the same pair list. Where the papers say deep merges, a real close pair in deep may sit as one catalogue row, so a deep count of 0.3 to 2 arcsec pairs is more likely too low than too high at the bright end, where the blended-flag share is highest. The 40 percent flagged share for spec-z objects points the same way, because bright large galaxies are the ones that blend.
   - The wide table is the one the papers call over-deblended. A wide count of 0.3 to 2 arcsec pairs can therefore include fragments of one extended galaxy (spiral arms, as in the Q1 paper Fig. 5). Wide is shallower, so it also loses faint real companions that deep keeps. The two effects work in opposite directions and I cannot say which wins at a given separation or magnitude.
   - The pairs I care about are at 0.3 to 2 arcsec, so a pair at the upper end is likely resolved in both tables, and one near 0.3 arcsec is the case where the deblender setting decides. That is a plausibility argument only, no paper gives it.
   - The 0.3 arcsec match radius in the overview sits at the bottom of my window, so a pair at 0.3 arcsec or a bit more would not be matched as the same object if one table merges it. This is my inference from the radius, not a statement in the paper.
   - Practical reading for the scan and the Infinity query: compare the two on the same sky only in EDF-S, EDF-N or EDF-F where both exist (the overview's comparison is for EDF-S). COSMOS is deep-only in my own runs (rounds 151 and 152), so the Infinity galaxy cannot be used to test the wide scan. A wide count and a deep count of the same pair class should be quoted separately, not pooled and not read as one completeness.
9. **Not done, UNVERIFIED.** The MER DR1 release notes or known-issues page for the exact wide and deep deblender scale factors (2611.17832 says smaller scale factor for the test, no value read). Fig. 11 as numbers. The deep-to-wide unmatched share. The reprocessing results mentioned in 2611.16825 Sect. 6.4 ("in-depth analysis is under way"; the cited MER26 paper is arXiv 2611.17832 as far as I can tell, not confirmed). Nothing queried, nothing downloaded for the archive, nothing edited in the repo. The two PDFs are in scratchpad/p153 only to read them.

- LITERATURE_ROUND_153: no wide-vs-deep split or merge rate by separation found in 2611.16825 or 2611.17832; deep DR1 used a suboptimal deblending configuration so deep merges neighbours (2611.16825 Sect. 5.3, 6.4), wide over-deblends (2611.17832 Sect. 6.1, tile 102020534, 96,704 of 114,810 wide objects matched within 0.3", 18,106 unmatched, 54% VIS-detected, only 2 of 8 Fig. 13 example rows are deblending mismatches, no count); spec-z matches to COSMOS2025 within 0.1": 8,631 deep vs 9,081 wide; deep DEBLENDED_FLAG=1 about 40% spec-z (3,632 of 8,614) and 21% photo-z (14,617 of 69,115), a blended-parent flag not a fragment rate; no wide flag count read; reprocessing with new configuration fixed the Fig. 9 source, analysis under way; implication: deep count of 0.3-2" pairs likely low at bright end, wide count may include fragments but loses faint companions, quote wide and deep separately; reverse direction (deep splits what wide keeps) has no number; nothing edited in repo

## Round 154 (22 Dec 2026): What Euclid, Galaxy Zoo Euclid and older merger papers report on agreement and false positives of visual vetting, and what protocol I can defend for 10 to a few hundred pair candidates

I did not repeat rounds 64 (grader counts and grade cuts), 9.3 (Space Warps planted positives) and 118 (the 202 rings). Two PDFs were converted locally and read in the relevant passages: arXiv:2503.15310 (text extract, 83 kB) and arXiv:1001.2772 and arXiv:0910.5718 (full text extracts). The rest is search summary or abstract.

1. **Galaxy Zoo Euclid, Walmsley et al. 2025, arXiv:2503.15310 (read in part).** I found no kappa and no volunteer-to-volunteer agreement figure. Five volunteer annotations per galaxy for 110,000 of 114,000 galaxies, against the 40 per galaxy of earlier Galaxy Zoo; the authors say fewer volunteers add label noise. The only agreement number is model against volunteers on 3,500 galaxies with 25 annotations each: over 99% accuracy on 7 of 13 questions and at least 95% on every question when the label is confident (vote fraction above 0.8), and more mixed results when low-confidence labels are included. Zoobot predicts the volunteer vote fraction to within about 10%. The merger question is part of the catalogue, but I did not find a merger-specific false-positive rate in the text I read. Use for me: the paper gives no human-human statistic to quote, so I cannot borrow a kappa from it.

2. **CFHTLS Deep interacting galaxies, Bridge et al. 2010, arXiv:1001.2772 (Sect. 3.3 read).** The author classified everything. Two further people classified a blind subsample of 700 objects given no information about them (490 tidal tails, 110 bridges, 50 potential, 50 non-mergers). Before the test 86% were called interacting by the author; the two checkers called 88% and 87% interacting. The extra 1 to 2% were mostly "potential" and under 0.5% were non-mergers. A blind self-test of 500 galaxies (350 interacting, 150 not) kept the same class 97% of the time. No kappa. My reading is that these are fractions of one class, not chance-corrected, and the sample is 93% pre-selected positives, so it says little about false positives. The authors credit strict criteria (clear tidal signatures) for the agreement and say the result is a lower limit.

3. **STAGES interacting galaxies, Jogee et al. 2009, arXiv:0910.5718 (Sect. 3.3 read).** Three classifiers trained on about 100 galaxies, two classified the full sample, ambiguous and interacting cases were discussed by all three, and random checks were done by the third. The maximum difference in class fraction between classifiers was 4% (symmetric), 19% (irregular) and 16% (mergers). The authors adopt 20% as the subjectivity error on the merger fraction and add it in quadrature to the binomial error. No kappa. The difference is a population fraction, not a per-object agreement rate.

4. **Other summaries, search snippets only (UNVERIFIED beyond that).** arXiv:2403.06437 (four inspectors, post-merger types agreed better than merger types, the authors suspect clumps); a KYDISC paper, arXiv:1806.05186 (most frequent call among five); the snippet for 2606.31140 (DEVILS merger fractions) was not opened. A search for Cohen kappa on visual merger calls returned no paper that reports one, so I cannot say that none exists; I only did not find it.

5. **Euclid Q1 rings, arXiv:2609.36096.** I opened the abstract page again: it gives 202 visually classified rings and nothing on inspector count or agreement. The 12 first and 7 retained collisional rings are from round 118 (a second look cut the list by 5 of 12, about 40%). I could not read the PDF text, so the cause of the cut is UNVERIFIED. If it is a second look, it is the nearest published false-positive number for collisional rings in Euclid.

6. **Related false-positive numbers already in the file.** arXiv:2506.16090 (snippet): 18,802 flagged, 12,196 confirmed by eye, precision 64.87%. Guerrette et al., arXiv:2610.34049: each tile inspected by at least two people, no agreement figure reported in what I read in round 1.

7. **What the literature does not give me.** No Euclid paper I opened reports kappa for mergers or rings, and none reports the share of candidates confirmed by an independent second inspector, except possibly item 5. I should not write "typical kappa is x". What I can write is that published visual merger work usually reports fraction agreement or a spread of class fractions, with 3 to 5 classifiers or volunteers, and that agreement is higher when the criteria are strict.

8. **Protocol I can defend as a single author.**
   a. Fix the written rubric before looking (round 64: A, B, C, reject, with the over-deblending check).
   b. Build one set of cutouts: my flagged pairs, known non-pairs (random MER pairs inside the same flux and separation cuts, plus lens doubles and single rings as hard negatives), and injected GalSim positives from the generator, all rendered with the same pipeline and stretch.
   c. Strip scores, IDs and file order; shuffle with a seed I store. The injected share should stay low and I should not know it per batch (round 9.3: a high planting rate teaches a reviewer to say yes).
   d. First pass, then a second pass at least a week later, again shuffled, without looking at the first grades. This is the self-test of Bridge et al. (97% same class on 500). It is a repeatability check, not independence, and I must say so.
   e. For anything I cite as a candidate, ask one outside person or run an independent pass by someone else on the A and B grades only. If nobody is available, say that no independent check was done.
   f. Report: self-agreement raw and as Cohen kappa (my calculation, not a published figure), recovery of injected positives per grade, rejection of known negatives, and the A and B counts with and without the second pass. The false-positive rate on real candidates stays unknown; I can only bound it by the known negatives.
   g. With 10 candidates kappa is meaningless; I would give raw counts. From about 100 pairs a kappa is possible but its interval is wide, so I would print it.

9. **What I still do not know.** Whether the Galaxy Zoo Euclid merger question has any published human-human agreement figure (not in the text I read, the rest of the 16-page paper was not searched for the word merger beyond the extract). Whether 2609.36096 states how the 12 became 7 (UNVERIFIED). Nothing edited in the repo.

- LITERATURE_ROUND_154: no kappa for visual merger or ring vetting found in arXiv:2503.15310 (5 volunteers per galaxy, model-vs-volunteer 95 to 99% on confident labels), arXiv:1001.2772 (blind 700-object check: 86% vs 88% and 87% interacting; self-repeat 97% on 500), arXiv:0910.5718 (class-fraction spread 4, 19, 16%; 20% adopted); Euclid ring second look 12 to 7 from round 118 (cause UNVERIFIED, arXiv:2609.36096); defensible single-author protocol = rubric first, shuffled blind set with known negatives and injected positives, second pass a week later, kappa from my own pass labelled as self-agreement, outside check on A and B only; nothing edited in repo

## Round 155 (22 Dec 2026): How does the Euclid Q1 sub-arcsec dual and lensed AGN paper measure completeness against separation and flux ratio, and what does it imply for my 0.3 arcsec pair window edge and the A-B 0.299 arcsec Infinity sources?

I read arXiv 2508.19494 as HTML. The page text I could fetch is 154,696 characters. I read all of it in two passes, but the figures are images, so numbers that only live in Fig. 10 and similar plots are UNVERIFIED. Both passes came back as summaries from the fetch tool and not as raw text, so every quote below is as relayed and I did not check it against the PDF.

1. **How the test set was made (Sect. 2.4 and 2.5).** It is injection. Synthetic AGN, modelled as point sources with the VIS PSF, were added to real Euclid VIS galaxy images. The set has 100,000 images, 50,000 single and 50,000 dual. The PSFs come from the official PSF grid, 200 random ones per tile, drizzled to a 19 by 19 oversampled stamp. The primary magnitude is drawn from a Gaussian centred on I_E = 21 with sigma 1.2. The host flux is 0 to 10 times the primary. The secondary has a separation uniform from 0.1 to 0.8 arcsec and a magnitude uniform from the primary's down to 25. Labels are 0 for single, 1 for dual below 0.25 arcsec and 2 for dual above 0.25 arcsec. The split is 60 percent training, and the wording of the rest (validation and test) is ambiguous as I got it.
2. **How completeness was measured (Sect. 3).** On the test set the AUC is 0.98 (Fig. 5). With labels 1 and 2 both counted as dual, completeness is about 78 percent and F1 is 0.86; 337 false positives (about 2 percent) out of 15,969 test sources (Sect. 3.4.1). For label 2 alone, precision is 98.6 percent and completeness 68 percent. The authors say these global numbers are "not necessarily meaningful" for real data, because the real separation and magnitude distributions are not known. Completeness against separation and magnitudes is in Fig. 10, with dashed lines at flux ratios 1, 10 and 100. The only numbers I have from it are in Sect. 3.5: about 60 percent average completeness at 0.2 to 0.3 arcsec for contrasts up to a factor of ten, and "very high" completeness at larger separations for Delta m below 4 with no number given.
3. **Separation range with acceptable purity and recall.** The paper does not state one range in the body text as far as I could read. What it gives: about 60 percent completeness at 0.2 to 0.3 arcsec (Sect. 3.5); the threshold of 0.9 was optimised over 0.2 to 0.6 arcsec (Sect. 3.4); the most reliable real candidates are at 0.2 to 0.45 arcsec (Sect. 5.1); separations above 0.5 arcsec are consistent with contaminants (Sect. 4.2). The abstract, which I read in round 134, says contamination is under 20 percent below 0.5 arcsec. The adopted configuration (threshold 0.90, separation 0.15 arcsec, Table 2) has TP = 32, FP = 7, true positive rate 35 percent and false positive rate 0.12 percent (Sect. 4.3).
4. **Pixel scale and PSF.** I did not find a VIS PSF FWHM in the text. The abstract only says the 0.15 arcsec limit is comparable to the VIS PSF. The pixel scale is not quoted directly; Sect. 2.5 cuts a 3 by 3 arcsec cutout into 30 by 30 pixels, which gives 0.1 arcsec per pixel (my arithmetic), and that matches the 0.1 arcsec pixel scale I took from the Q1 MER paper in round 141. So 0.3 arcsec is three VIS pixels and 0.15 arcsec is one and a half.
5. **Flux ratio statements.** Sect. 4.4 says the MER catalogue "is not effective for binary sources at distances less than 0.8" and with flux ratios > 2" (as relayed). The network was trained down to a secondary of I_E = 25 (Sect. 4.2.3). The a posteriori cut Delta m below 4 corresponds to a flux ratio of about 40 by my arithmetic; the paper does not state that number. The Delta m prediction scatter is about 0.5 mag and grows at small separation (Sect. 3.3).
6. **Real-data numbers (Sect. 4.5, Table 3).** 5,993 quasar cutouts. The CNN gives 265 candidates without a threshold and 49 with it. About 35 of the 49 are foreground contamination. About 3 candidates lie above 0.45 arcsec and about 12 below it. The quoted dual fraction after removing foreground is about 0.25 percent. The puzzle of 49 candidates against 0.25 percent is resolved (audit of 22 Dec): about 35 of the 49 are foreground and about 15 of the 5,993 remain, which is about 0.25 percent; the sum of 15 is inferred, not stated in the paper.
7. **What it means for my window edge at 0.3 arcsec.** This paper is not a calibration of my catalogue pairs. It tests a neural network on image cutouts around known quasars with injected point sources, and it does not test MER catalogue rows. The one catalogue statement is Sect. 4.4, which says the MER catalogue is not effective inside 0.8 arcsec for flux ratios above 2. My pairs sit at 0.3 to 2 arcsec with flux ratio at most 3, so the lower part of my window is exactly where this paper says the catalogue is weak. I would write that the pairs I count between 0.3 and about 0.8 arcsec are incomplete, and that I cannot give the completeness as a number from this paper. The 60 percent at 0.2 to 0.3 arcsec is the network, for point sources, and I should not transfer it to MER rows.
8. **What it means for A-B at 0.299 arcsec.** A-B is just below my cut, inside the 0.25 to 0.3 arcsec part of the paper's 0.2 to 0.3 bin. If A and B were two point-like sources of similar brightness, the paper says images at that separation can be recognised about 60 percent of the time by the network, so a pair at 0.3 arcsec is at the edge of what Euclid VIS can separate at all. That is a statement about detectability of point sources, not about the Infinity nuclei, which round 141 gave as resolved (r_e 0.11 and 0.052 arcsec, filter UNVERIFIED). The paper's most reliable candidates are for quasar companions and not for galaxy cores, so it does not tell me whether A-B is two components or one split core. My round 141 wording stays: two close components or a split core, not decided.
9. **What I would change.** (a) Keep 0.3 arcsec as the lower edge, since the paper puts the catalogue limit at 0.8 arcsec for flux ratio above 2 and my edge is already well inside the weak regime; moving it lower would only add pairs the catalogue handles worst. (b) State in the write-up that counts below about 0.8 arcsec are lower limits. (c) Do not quote the 60 percent or the 0.25 percent for my sample; both are for quasars and for the network. (d) If I want a real completeness curve, I would need to inject point or Sersic pairs into VIS cutouts and run my own extraction, which this paper does for its CNN and not for MER. I did not do that here.
10. **What I did not do.** No figure was read, so Fig. 10, Fig. 9 and Fig. 7 values are UNVERIFIED. The VIS PSF FWHM is UNVERIFIED. The appendices were not in the part I could see. The 49 against 0.25 percent difference is resolved by the foreground count, see point 6. No git, no downloads, nothing edited in the repo.

- LITERATURE_ROUND_155: Euclid Q1 sub-arcsec dual/lensed AGN (arXiv 2508.19494, HTML ~155k chars read as relayed summaries, figures not read): training/test set by injection of point-source AGN with VIS PSFs into real VIS galaxy images, 100,000 images (50k single, 50k dual), separation uniform 0.1-0.8", secondary down to I_E=25; test AUC 0.98, completeness ~78% (label 2 only: 68%, precision 98.6%); completeness ~60% at 0.2-0.3" for contrast up to 10 (Sect. 3.5), 0.2-0.45" most reliable candidates, threshold tuned 0.2-0.6", abstract: contamination <20% below 0.5"; no body statement of one acceptable range; pixel scale 0.1"/px implied (3" cutout = 30 px), PSF FWHM not found (UNVERIFIED); Sect. 4.4 says MER catalogue not effective for binaries <0.8" with flux ratio >2; this is a CNN on cutouts around quasars, not a test of MER rows, so no completeness number transfers to my 0.3-2" pairs (counts below ~0.8" are lower limits) and says nothing on whether A-B (0.299") is two components or a split core; 60% and 0.25% are not to be quoted for my sample; nothing edited in repo

## Round 156 (22 Dec 2026): How many rings, double rings and head-on-collision galaxies per deg2 do HST catalogues list at z about 1, and is any figure-eight listed?

I did not repeat rounds 1 and 150 (Lavery 2004 and Smirnov and Reshetnikov as a rate prior, no scoop found) or the COSMOS-Web and CANDELS ring search noted in the file. This time I read the HST morphology papers themselves, as text extracted from the arXiv PDFs: Willett et al. (Galaxy Zoo: Hubble, arXiv:1610.03068, the whole text including Table 1 and the Fig. 13 labels), Scarlata et al. (ZEST, astro-ph/0611644, grepped for ring, peculiar, merger and area, not read in full), Kartaltepe et al. (CANDELS classifications, arXiv:1401.2455, scheme and tables only), Elmegreen and Elmegreen (astro-ph/0607579, Sect. 1 and 2 and the abstract), Lavery et al. (astro-ph/0405128, abstract, Sect. 2 and 3.2) and Smirnov and Reshetnikov (arXiv:2209.06875, the page with the 56 rings). Every deg2 number below is my own conversion (1 deg2 = 1.296e7 arcsec2 = 3282.8 sr^-1 in deg2 per sr), not a number in a paper. No figure was inspected, only text.

1. **Galaxy Zoo: Hubble (Willett et al. 2017, MNRAS, arXiv:1610.03068).** 119,849 galaxies, 8,630 arcmin2 in total. COSMOS part: about 1.8 deg2 (Table 1 gives 6,480 arcmin2, 84,954 galaxies), 590 ACS pointings, 2,028 s in F814W, 0.05 arcsec per pixel, 50% completeness at I_814 = 24.7 for a half-light radius of 0.5 arcsec. The main sample is selected at I_814 < 23.5 (deeper for GOODS 5-epoch, down to 26.8). Median redshift 0.9 +/- 0.6. GEMS is about 800 arcmin2 and AEGIS about 710 arcmin2 (limits 25.7 AB in V and 24.2 in z for GEMS; 26.23 in V and 25.61 in I for AEGIS), GOODS about 320 arcmin2.
2. **What GZH asks about rings and mergers.** Task T06 "Is there anything odd?" and T08 "Is the odd feature a ring, or is the galaxy disturbed or irregular?" with answers Ring, Lens or arc, Disturbed, Irregular, Other, Merger, Dust lane. The text says odd features are for "relatively rare (about 1% or less)" phenomena. The catalogue is vote fractions per galaxy, so a ring or merger count needs a threshold that the paper does not give.
3. **Did I find a ring or merger count in GZH? No.** The only count is in the Fig. 13 labels for a volume-limited COSMOS sample (z < 1, I < 22.5): 1,289 "odd feature" against 8,286 "nothing odd", of which 574 were "star or artifact". The split of the other 715 into ring, lens, disturbed, irregular, merger is in the figure and I did not get it from the text. So a ring rate per deg2 from GZH is UNVERIFIED and would need the public table. Also, the 1,289 of about 9,575 is 13%, which does not fit "about 1% or less", so I do not trust my reading of the labels. The sample size within 1.8 deg2 is not stated for Fig. 13.
4. **Galaxy Zoo: CANDELS (Simmons et al., arXiv:1610.03070).** I only have it from a search summary: 49,555 images in GOODS-N, GOODS-S, EGS, UDS and COSMOS. I did not open the paper. Any ring or merger count is UNVERIFIED.
5. **COSMOS ZEST (Scarlata et al. 2007, astro-ph/0611644).** ZEST sorts galaxies into three types only: early (T=1), disk (T=2) and irregular (T=3). The grid is calibrated on a catalogue covering about 40% of the 2 deg2 field (the central 0.74 deg2, ACS F814W, Cycle 12, 260 images), with I_AB <= 24 for the sample. There is no ring class and no count of rings, peculiar objects or head-on collisions in the text I searched. It mentions a merger-rate study for COSMOS by Kampczyk et al. 2006 and a later full-field ZEST by Carollo et al. as planned work; I did not look up either.
6. **Kartaltepe et al. 2015 (ApJS 221, 11, arXiv:1401.2455), CANDELS GOODS-S.** Released: 7,634 galaxies in the wide area (at least 3 classifiers each), 2,534 in the deep area (at least 5 classifiers, three depths), H < 24.5. The scheme has an interaction class (Merger, Interaction within the segmentation map, Interaction beyond it, Non-interacting companion) and structure flags that include "double nuclei" and "spiral arms/ring". The Merger class explicitly includes "sources with double nuclei". The paper gives no counts for these flags or classes; it says the merger analysis is for a later paper. The GOODS-S area in deg2 is not in the parts I read, UNVERIFIED.
7. **The one real HST ring count per area I found: Elmegreen and Elmegreen 2006 (astro-ph/0607579).** In GEMS and GOODS (V_606 limit 27.5 AB for GOODS extended objects, about two magnitudes shallower for GEMS), searched by eye in the 81 V images, they select 9 rings and 15 partial rings (24 in all), plus 15 "bent chains". Mean z = 0.8 +/- 0.3, range 0.1 to 1.4, surveyed area 2.8e6 arcsec2. My conversion: 0.216 deg2, so 24 / 0.216 = about 110 per deg2 for rings plus partial rings at 0.1 < z < 1.4, or about 40 per deg2 for the 9 full rings alone. Size cut: all rings larger than 30 pixels (0.9 arcsec). The authors say that their number per unit redshift and solid angle is similar to Lavery's. They call most of them similar to local collisional rings, but say some symmetric ones could be resonance rings.
8. **Lavery et al. 2004 (astro-ph/0405128), for the same unit.** 25 candidates in 162 WFPC2 deep fields, exposure above 4,000 s for the parallel fields, F606W, F622W, F702W or F814W, 0.1 <= z <= 1 (Elmegreen and Elmegreen give the area as 4.2e6 arcsec2, which is 0.32 deg2 and gives about 77 per deg2; Lavery's own text gives 7.31e-5 sr from 486 WF CCDs without the 10% obscured-area correction, which is 0.24 deg2 and gives about 104 per deg2). The two numbers disagree by 35%; I did not resolve it. Lavery notes that only 14 of the 41 P-type rings in the Few and Madore sample were unanimously confirmed on reclassification, so his selection is conservative.
9. **Smirnov and Reshetnikov (arXiv:2209.06875).** They combine Lavery 1996 (7 rings behind Tucana), Lavery 2004 (25) and Elmegreen and Elmegreen (24 rings, bent chains dropped) to get 56 galaxies at 0.0 < z <= 1.4 in a total area of 1.39e-4 sr. My conversion: 0.456 deg2, about 120 per deg2 on average over 0 to 1.4. That mean is not per redshift slice and is not at z about 1.14 alone. All three come from the same few HST archives, so this is one measurement, as RESULTS.md already says.
10. **Double rings, figure-eights and double nuclei with rings.** In the text I read, no object is listed that has two rings or two ringed nuclei. Elmegreen and Elmegreen mention a double ring only for the local AM 0644-741 (Arp and Madore 1987). GZH has no double-ring answer. Kartaltepe has a "double nuclei" flag and a ring flag, but no table I saw combines them. The GZH and CANDELS catalogues are public, so a flag combination search is possible, but I have not done it and I cannot say that none exists. Not read: Kartaltepe 2007 (COSMOS merger fraction), Straughn et al. 2006 (GEMS mergers, cited by Elmegreen), Conselice-type close-pair papers.
11. **What this means for the prior.** The best I can say is that HST visual searches of 0.2 to 0.5 deg2 find roughly 80 to 120 ring or partial-ring candidates per deg2 at 0.1 < z < 1.4, with no per-redshift split and no double-ring members, and a scatter of the same size from selection (size cut, exposure, depth, visual strictness). Applying that to 0.9 < z < 1.4 would be my guess, not a result. One key limit: these are rings of one galaxy with a companion, not two ringed nuclei. The figure-eight rate would have to be a small fraction of those, but no paper I read gives that fraction.
12. **What I did not do.** No GZH or CANDELS table was downloaded. I did not count rings myself. I did not check the "40 per deg2 for full rings alone" against Elmegreen's figure captions. The GZH Fig. 13 label reading is uncertain. No git, no data downloads, nothing edited in the repo.

- LITERATURE_ROUND_156: no HST catalogue lists a per-deg2 figure-eight or double-ring count; only direct counts are Elmegreen and Elmegreen 2006 (astro-ph/0607579, GEMS+GOODS 2.8e6 arcsec2 = 0.216 deg2, V_606 limit 27.5 AB GOODS, 9 rings + 15 partial rings, z 0.1-1.4, ~110 per deg2 incl. partial, ~40 per deg2 full rings; my arithmetic) and Lavery 2004 (astro-ph/0405128, 25 in 162 WFPC2 fields, 0.24 deg2 from its own 7.31e-5 sr = ~104 per deg2, or 0.32 deg2 per Elmegreen = ~77, F606W-F814W, 0.1<z<1); Smirnov and Reshetnikov (2209.06875) pool 56 in 1.39e-4 sr = ~120 per deg2 (same data, not independent); Galaxy Zoo: Hubble (1610.03068, ~1.8 deg2 COSMOS ACS F814W 2,028 s, I<23.5, 84,954 galaxies) has T08 ring/merger answers but no ring count in text (Fig. 13 label 1,289 odd of ~9,575 in z<1 I<22.5 sample, split UNVERIFIED); ZEST (astro-ph/0611644) has no ring class; Kartaltepe 2015 (1401.2455, GOODS-S, H<24.5) has double-nuclei and ring flags but no counts; Galaxy Zoo CANDELS (1610.03070) not opened; no double-ring or figure-eight object listed in any text I read; nothing edited in repo

## Round 157 (22 Dec 2026): Can existing spectroscopy confirm a 1 to 2 arcsec figure-eight candidate in my patch (RA 37.7 to 55.6, Dec -55 to -43.5), and is MUSE or JWST the realistic route?

I read the 4MOST overview (arXiv 1903.02464, PDF text) and the WAVES survey paper (arXiv 1903.02473, PDF text, Table 1). Everything else below is from search-result summaries or abstracts only, and I mark it. Nothing downloaded beyond those two PDFs, nothing edited in the repo.

1. **DESI.** A Legacy Surveys overview (arXiv 1804.08657, search snippet) defines the DESI footprint as extragalactic sky above b = 15 deg observable from Kitt Peak, at Dec above -20 deg. The DESI survey-operations paper (arXiv 2306.06309, snippet) quotes -18 deg. Either way my patch at Dec -55 to -43.5 is about 25 to 35 degrees south of the edge, so DESI has no spectra there. This matches the Euclid Q1 papers I saw in the search, which compare against DESI only in EDF-N (arXiv 2503.15308 abstract).
2. **DESI fibre limits, for the record.** The DESI DR1 compact-group paper (arXiv 2612.04297, snippet) gives a patrol radius of about 1.48 arcmin and a working collision threshold of 1.2 arcmin. This does not matter for my patch, but it shows that even in the DESI area a 1 to 2 arcsec pair would be one fibre target at best, with a fibre footprint much larger than the pair. I did not find the DESI fibre diameter in what I read (UNVERIFIED).
3. **4MOST facility.** From the overview (arXiv 1903.02464): field of view about 4.2 deg2, 1624 low-resolution and 812 high-resolution fibres, fibre diameter 1.45 arcsec, accessible sky above 30,000 deg2, and in the specification table a "smallest target separation" of 15 arcsec on any side, with at least 3 fibres in a random 2 arcmin circle. So the collision limit is 15 arcsec, not arcmin. A 1 to 2 arcsec pair is far inside it and would be one fibre spectrum at best, with the 1.45 arcsec fibre covering both images only if they sit inside it. A search snippet for another 4MOST paper quotes 17 arcsec as the physical minimum (UNVERIFIED, I did not open it). Both numbers say the same thing for my purpose.
4. **WAVES (4MOST).** Table 1 of arXiv 1903.02473 lists WAVES-Wide South at RA -30 to 52.5 and Dec -35.9 to -27 (625 deg2), WAVES-Wide North at RA 157 to 225, Dec -3 to 4, and Deep fields GAMA23 (RA -21 to -9, Dec -35 to -30), ELAIS-S (RA 8.95, Dec -43.70), XMM-LSS, ECDFS (RA 53.0, Dec -28.0) and E-COSMOS, each 4 deg2. Wide targets are about Z < 21.1 with photometric redshift below about 0.2. None of this overlaps my patch: the Wide South block ends at Dec -35.9, and ELAIS-S is at RA 8.95, far outside RA 37.7 to 55.6. ECDFS has the right RA but is at Dec -28. The wide survey is a low-redshift sample, so even a hit would not be a z about 1 source.
5. **4MOST Cosmology Redshift Survey.** A search summary gives about 5700 deg2, 5.4 million redshifts, with bright galaxies and luminous red galaxies selected from Legacy Survey and DES imaging (arXiv 2508.07311 and 2510.02449, snippets only). I could not find its RA and Dec limits in what I read, so whether it covers any of my patch is UNVERIFIED. If it does, it targets bright galaxies and LRGs, not faint arc sources. I found no 4MOST survey described as a Euclid Deep Field South programme. The "4MOST Euclid" survey I was asked about: I found no paper with that name (UNVERIFIED that it exists under that title).
6. **2dF, OzDES and other southern surveys.** The OzDES first-year paper (arXiv 1504.03039, snippet) says the minimum fibre separation on 2dF is about 30 arcsec (30 to 40 arcsec quoted) because of the fibre buttons, with a fibre diameter of about 2 arcsec. Its fields are the DES supernova fields E1, E2, X1, X2 and X3, which I did not match to my patch (no coordinates read, so UNVERIFIED whether any touches it). 2dFLenS (arXiv 1608.02668, snippet) reports pair-completeness losses below about 1 to 2 arcmin. I did not look up the 6dFGS, 2dFGRS or SDSS southern limits for the patch, so UNVERIFIED for those.
7. **Which spectroscopy overlaps the Euclid Deep Field South.** I found no dedicated EDF-S compilation. A Q1 star-forming main sequence paper (arXiv 2503.15314, snippet) says the reliable spectroscopic subset is mostly in EDF-F and EDF-N with only 123 objects in EDF-S, from DESI, SDSS DR16 and VVDS. That 123 is a sample count in that paper, not a survey footprint, and the DESI part there is odd given the Dec cut (UNVERIFIED, I did not open it). A Q1 cluster paper (arXiv 2503.19196, snippet) kept 65 reliable redshifts in EDF-S after visual inspection. A Euclid Consortium cross-match with about 40 external surveys is described as in preparation, with 47,466 redshifts in EDF-N (snippet, Saulder et al., id not found). EDF-S is at RA 61.241, Dec -48.42 from my round 143 notes, which is just east of my patch edge at RA 55.6. The WAVES list contains no field there.
8. **Euclid's own spectra.** The DR1 SIR paper (arXiv 2611.17305, abstract only) says DR1 has more than 170 million validated slitless spectra in the red and blue grism modes. The abstract gives no resolution, magnitude limit or confusion statement, so I cannot say what happens to a 1 to 2 arcsec pair. Slitless spectra of two sources 1 to 2 arcsec apart will overlap, but this is my expectation, not something I read. This is the one existing spectral dataset that does cover my patch, and the first thing to check next.
9. **MUSE as the route.** The DESI Strong Lens Foundry IV paper (arXiv 2509.18078, HTML first 100k characters) observed 76 candidates with MUSE (the abstract says 76, the body text I read says 75 and 185 spectra while the abstract says 223, so numbers in that paper differ between versions; I quote the abstract). It determined lens and source redshifts for 55 systems and lens-only for 15, with 6 confirmed non-lenses. MUSE in wide-field mode has a 60 by 60 arcsec field and 0.2 arcsec pixels, and each block used four 700 s exposures. The paper says MUSE is "well suited for obtaining lens redshifts for targets in the southern hemisphere, where alternative spectroscopic facilities are limited". A 1 to 2 arcsec figure-eight fits many times over in 60 arcsec, so field of view is not the limit. The paper gives no Einstein radii and does not discuss resolving close pairs. My patch is at Dec about -49, reachable from Paranal.
10. **Slit width, JWST.** I did not read a source on a 1 arcsec slit for these objects. Round 143 and earlier rounds already cite JWST NIRSpec IFU for the Infinity galaxy and the z = 3.08 ring (arXiv 2512.14874), which shows JWST is used for single named objects, not for lists. I have no number for the cost of a JWST programme for one candidate (UNVERIFIED).

**Conclusion.** Existing large spectroscopic surveys will not confirm a candidate in my patch. DESI stops at Dec -20, WAVES Wide and Deep miss the patch by position, the 4MOST fibre limit is 15 arcsec and 2dF is about 30 arcsec, and a 1 to 2 arcsec pair is below all of them. The realistic route for one candidate is a targeted integral-field observation, with MUSE the obvious first choice at this declination and JWST for something fainter or at higher redshift. Before that I should look at the Euclid slitless spectra for the object, and ask whether the 4MOST Cosmology Redshift Survey footprint touches my patch.

- LITERATURE_ROUND_157: DESI (Dec > -20) and WAVES (Wide South Dec -35.9 to -27, ELAIS-S RA 8.95, ECDFS Dec -28) do not overlap RA 37.7 to 55.6, Dec -55 to -43.5; 4MOST fibre limit 15 arcsec (arXiv 1903.02464), 2dF about 30 arcsec (arXiv 1504.03039 snippet), so no survey resolves a 1 to 2 arcsec pair; MUSE 60 arcsec field is the realistic follow-up (arXiv 2509.18078); CRS footprint and EDF-S spectroscopy compilation UNVERIFIED.


## Round 158 (22 Dec 2026): Which existing deep imaging or integral-field data cover EDF-S, and could any of them show a candidate in my patch (RA 37.7 to 55.6, Dec -55 to -43.5) at better resolution than VIS?

I read the pages named below through a page reader, with no PDF downloads. The reader returned only part of some papers, and I say so each time. Everything else is from search summaries and marked UNVERIFIED. Nothing edited in the repo.

1. **Where EDF-S is.** The Q1 fields memo (search snippet) gives the centre as 04:04:57.84 -48:25:22.8, which is RA 61.24, Dec -48.42, the same as my round 143 value. The SPT-3G paper (arXiv 2506.00298, HTML, first 100k of 378k characters) centres its field at RA 61.25, Dec -48.75, and says the box of 69 deg2 spans 11.5 deg in RA and 6 deg in Dec to cover a "30-square-degree" EDF-S. The Q1 cluster paper (arXiv 2503.19196, HTML, first 100k of 161k characters) calls it "a 28 deg2 field with an extended shape" that encompasses two adjacent Rubin deep-drilling fields. The DR1 design area is 22.7 deg2 (my round 143 notes). So the area is 23 to 30 deg2 depending on definition, and I found no text that gives RA limits of 52 to 62 for it. That range is a guess that does not match what I read: a field of about 25 deg2 around RA 61.2 does not reach RA 52. The 11.5 deg in the SPT box is a map size, not the Euclid field, and I do not know if it is in RA coordinate or on-sky degrees (UNVERIFIED).
2. **Overlap with my patch.** My patch edge is RA 55.6, and the EDF-S centre is at 61.2. At Dec -48.5 one degree of RA is about 0.66 deg on the sky (my arithmetic), so the centre is about 3.7 deg east of my edge. Whether the western tip of the extended EDF-S shape reaches RA 55.6 I cannot say, because I found no footprint coordinates in text (UNVERIFIED). My patch is about 134 deg2 by my own arithmetic (17.9 deg of RA times 0.65 times 11.5 deg of Dec), so even at best EDF-S covers a small strip of it.
3. **Rubin DP1.** The DP1 portal tutorial (dp1.lsst.io, page read) gives the EDFS centre as RA 59.10, Dec -48.73, a field of about 1 degree, ugrizy deep coadds, and visit counts 20 u, 61 g, 87 r, 42 i, 42 z, 20 y (272 visits). The page gives no numeric depth and no seeing. RA 59.10 is 3.5 deg of RA east of my edge, which is about 2.3 deg on the sky, and the field radius is about 1 deg, so DP1 does not touch my patch. A DeepDISC paper (arXiv 2610.10986, abstract only) says EDFS was chosen to overlap the Euclid field and that its band coverage is more limited than ECDFS (from a search summary, UNVERIFIED in the text). Coverage of my patch: none by this reading. Resolution: I have no seeing number, so I cannot say whether it beats VIS. Ground seeing near 0.7 arcsec or more would not, but that is my expectation, not something I read.
4. **Rubin LSST deep-drilling fields.** From the SPT paper and the cluster paper: two adjacent deep-drilling fields, Rubin-a and Rubin-b, sit inside EDF-S. A Rubin-Euclid working group note (search snippet, UNVERIFIED) describes an elongated 20 deg2 area. I found no data from them beyond DP1 and no coordinates in text.
5. **DES wide.** DES DR2 (arXiv 2101.05765, abstract via search summary): about 5000 deg2, grizY, median PSF FWHM g 1.11, r 0.95, i 0.88, z 0.83, Y 0.90 arcsec, median depth g 24.7, r 24.4, i 23.8, z 23.1, Y 21.7 (10 sigma, 1.95 arcsec aperture). The Q1 cluster paper lists DECam among the external bands in the Q1 patches. I did not read DES Dec or RA limits, so how much of my patch is in DES is UNVERIFIED. My expectation is that most of it is, since it is in the southern cap. If it is, DES is worse than VIS by about a factor 5 in FWHM and cannot split a 1 to 2 arcsec pair, though it gives colours of the blended pair.
6. **Spitzer.** The three Euclid deep fields have four-band IRAC coverage (arXiv 2506.00298 text, and arXiv 2110.13928 listed in search, not read). IRAC resolution is about 1.7 arcsec or worse (my recollection, not read here), so it would not help, and it is in EDF-S only.
7. **MUSE.** The MUSE search returned the HDFS pointing at Dec -60 33 (arXiv 1411.7667 summary): 1 by 1 arcmin, 27 h, 189 redshifts. HDFS is at RA about 22h33 (my recollection, not read), nowhere near my RA 37.7 to 55.6. MUSE Hubble Ultra Deep Field and MUSE-Wide are in the CDFS and CANDELS area at Dec about -27 (UNVERIFIED, the search did not confirm the declination). None of these is within Dec -55 to -43.5. I found no MUSE Deep Field in my patch or in EDF-S. Overlap with my patch: zero by what I found. I did not search the ESO archive for MUSE pointings, so single archive pointings, for example lens follow-up, are UNVERIFIED.
8. **HST and JWST.** The search returned nothing on either in this sky area. HST deep fields I know of (HUDF, CANDELS, HDFS) are at other declinations, but I did not read a list, so I cannot say there is no HST or JWST pointing inside my patch. Any such pointing would be a few arcmin across, a tiny fraction of 134 deg2. UNVERIFIED, no arXiv id.
9. **External spectroscopy in EDF-S.** The cluster paper says EDF-S has far fewer external spectroscopic redshifts than the other fields, "of order 100s". Consistent with round 157.

**Conclusion.** From what I read, nothing deeper or sharper than VIS covers my patch. The one dataset I could place is Rubin DP1 EDFS, and it sits east of my edge, outside the patch, with no seeing number. DES probably covers most of the patch but at about 0.9 arcsec it cannot resolve the pair. MUSE deep fields and HST and JWST deep fields are at other positions. So the realistic route stays what round 157 said: targeted follow-up of single candidates. Before I trust the "EDF-S is at RA 52 to 62" idea, I would need the footprint, which is only in a figure or in the Q1 or DR1 tile files.

- LITERATURE_ROUND_158: EDF-S centre RA 61.24 Dec -48.42, 23 to 30 deg2 (arXiv 2506.00298, 2503.19196), no text gives RA 52 to 62 so overlap with my edge RA 55.6 UNVERIFIED; Rubin DP1 EDFS centre RA 59.10 Dec -48.73, about 1 deg, ugrizy, outside my patch (dp1.lsst.io); DES DR2 seeing 0.83 to 1.11 arcsec (arXiv 2101.05765, snippet) cannot resolve a 1 to 2 arcsec pair, footprint share UNVERIFIED; MUSE HDFS at Dec -60.5 (arXiv 1411.7667) and no MUSE, HST or JWST deep field found in the patch; so none beats VIS there.

## Round 159 (22 Dec 2026): How do comparable Euclid and HST pair or merger papers word a result that holds only for a stated separation range, flux ratio and completeness, and how should I word my limit given that completeness below about 0.8 arcsec is only a lower bound?

I read two papers as extracted PDF text (Xu et al. 2012, arXiv 1109.3693; Shibuya et al. 2015, arXiv 1401.1209) and used the round 155 notes on arXiv 2508.19494. For the Euclid Q1 merger paper (La Marca et al., arXiv 2503.15317) I saw only the abstract page, so its pair conditions are UNVERIFIED. No git, no data downloads, nothing edited in the repo.

1. **What I found about the form of the statement.** Neither HST paper gives an upper limit on a count. Both give a rate or fraction and tie it to a separation or flux-ratio window and to a measured completeness. I found no Euclid or HST paper that words a non-detection limit in that way (UNVERIFIED that none exists; I searched only briefly). So the model sentences below show the conditioning, not the limit.
2. **Model 1, window and correction stated together (Xu et al., Sect. 3, Table 3, paraphrased).** The pair sample is defined by a projected separation of at most 20 h^-1 kpc, and the incompleteness from very close pairs missed by the photometric catalogue is estimated separately for four redshift bins, from about 1% at z 0.2 to 0.4 to about 20% at z 0.8 to 1.0 (Table 3 gives completeness factors of 0.99, 0.94, 0.92 and 0.80 for missing close pairs). The combined completeness correction, which also includes photo-z errors, runs from 0.78 down to 0.60, and the merger rate is quoted after applying it. The merger timescale used is valid only for pairs inside that same separation limit.
3. **Model 2, flux ratio and magnitude named as the condition (Shibuya et al., Sect. 3.2.1, paraphrased).** The authors insert artificial pairs into blank HST cutouts and detect them the same way as the real objects. For a flux ratio of 0.5 to 1 they recover more than 50% of pairs brighter than 26.5 mag in I814. For a ratio of 0.3 to 1 the completeness is only about 50% even for pairs brighter than 24 mag, because the fainter component is measured too faint. They then restrict the merger fraction to objects above 26.5 mag. Note that a flux ratio of 0.3 is the same as my ratio of 3, and this paper shows it is the weak end of such a window.
4. **Model 3, global completeness is not the number to quote (Euclid, arXiv 2508.19494, from round 155, as relayed).** The authors say their global completeness numbers (78% overall) are "not necessarily meaningful" for real data, because the real separation and magnitude distributions are unknown, and they give completeness as a function of separation and contrast in a figure instead. This is a CNN on injected point sources and not a test of MER rows. Its Sect. 4.4 says the MER catalogue is not effective for binaries below 0.8 arcsec with flux ratio above 2. These two points support giving completeness as a range tied to the window, not as one number.
5. **What this means for my wording.** The comparable papers do three things: name the window, give the completeness as measured inside it, and say what is left out. I cannot copy the second step. I have no injection test on MER rows, so the completeness of 0.3 to 0.8 is a bracket I chose, and the true value below 0.8 arcsec could be lower. So the limit should say that 0.050 and 0.055 per deg2 hold only if the completeness is in that bracket, and that a lower completeness gives a weaker limit (the limit scales as 1/C, so it rises, for example to 0.083 at C of 0.3 and higher above that if C is lower, my own arithmetic from 3.0 / (A x C) at 120 deg2).
6. **Draft for docs/WRITEUP_OUTLINE.md (three sentences, Erik's voice).**
   "I found no figure-eight collision in about 120 deg2 of Euclid, and the 95% limit is 0.050 per deg2 (0.055 when I average over my completeness bracket), and it holds only for cores above about 3 uJy, flux ratio of 3 or less, and separations of 0.3 to 2 arcsec. It also assumes a completeness of 0.3 to 0.8 in that window, and below about 0.8 arcsec this is a bracket and not a measurement, because the MER catalogue is reported to be ineffective there at flux ratio above 2 (arXiv 2508.19494) and I have not injected pairs to test it. If the true completeness is lower than 0.3 the limit is weaker, so my counts below 0.8 arcsec are lower bounds and the limit is a statement about this window only."
7. **Checks on the draft.** The numbers 0.050, 0.055, 3 uJy, flux ratio 3 or less, 0.3 to 2 arcsec and 0.3 to 0.8 are yours from earlier rounds. "Ineffective below 0.8 arcsec at flux ratio above 2" is from round 155 as relayed and was not checked against the PDF. I did not read the Euclid Q1 merger paper's methods, so I make no claim about its separation or flux-ratio cuts (UNVERIFIED).
8. **Not done.** No Euclid pair-rate paper with an explicit separation and flux-ratio completeness statement was read. The sentence in point 6 is therefore my own wording, shaped by points 2 to 4, and not a copy of any paper.

- LITERATURE_ROUND_159: Conditional-limit wording. Read Xu et al. 2012 (arXiv 1109.3693: pairs at projected separation at most 20 h^-1 kpc, completeness factors 0.60 to 0.78 combined, missed-close-pair factor 0.99 to 0.80 across z 0.2 to 1.0, rate quoted after correction) and Shibuya et al. 2015 (arXiv 1401.1209: injected pairs, flux ratio 0.5 to 1 above 50% for I814 below 26.5, flux ratio 0.3 to 1 only about 50% even below 24 mag); round 155 relay of 2508.19494 (global completeness "not necessarily meaningful", MER ineffective below 0.8 arcsec at ratio above 2). No paper found that words a non-detection limit this way; Euclid Q1 merger paper 2503.15317 abstract only (UNVERIFIED). Draft three-sentence statement in point 6 is my own wording; completeness 0.3 to 0.8 stays an unmeasured bracket; nothing edited in repo


## Round 160 (22 Dec 2026): Positional accuracy of RACS-low, RACS-mid, EMU/Selavy and eRASS1, the match radii published cross-matches use, and which row (2, 5 or 10 arcsec) of scripts/chance_counterparts.py fits each survey

I read the eRASS1 paper (arXiv 2401.17274) as extracted PDF text. For the other five papers I got the text through a page reader that returns answers about the page, not the page itself, and in several cases only the first 100,000 characters. I say which below. I did not check numbers against the PDFs for those. No git, no data downloads, nothing edited in the repo.

1. **RACS-low catalogue (Hale et al., arXiv 2109.00956, page reader, text cut off in Sect. 6.3).** Median offsets of RACS minus the comparison survey, in arcsec, with 16th/84th percentile spreads: vs NVSS dRA -0.71 (+2.28/-2.22), dDec +0.31 (+2.31/-2.38); vs SUMSS dRA +0.46 (+4.05/-3.66), dDec +0.12 (+2.51/-2.62); vs AT20G dRA -0.85, dDec +0.21 with spreads of about 0.8 to 1.3. The text says |offset| is at most about 0.8 arcsec, the pixel is 2.5 arcsec, and offsets stay within one or two pixels. I saw no formula for the position error and no S/N dependence in what I read. Their own cross-match radius to other radio catalogues is 10 arcsec, which they say is 4 pixels. Duplicates from overlapping tiles are anything closer than 5 arcsec. The spreads against NVSS and SUMSS are dominated by the 45 arcsec beams of those surveys, so they overstate the RACS error (my reading, not a claim in the paper).
2. **RACS-low after the new astrometry (arXiv 2503.14856, page reader, methods and results complete).** Before correction the median offsets for RACS-Low1 were 0.58 arcsec in RA and 0.26 in Dec, and for RACS-Low3 0.29 and 1.24. After a WISE-based correction the medians are 0.00 and the 68% interval is about 0.16 to 0.21 arcsec. The authors recommend a 1-sigma systematic uncertainty of 0.30 arcsec in RA and Dec away from the Galactic plane (0.40 inside it). Only sources at 6 sigma or higher entered the correction. The model gets worse above Dec +10 and below Dec -60. My patch at Dec -55 to -43.5 is inside the good range. Their WISE match radius was 5 arcsec at first and 2 arcsec for the residual step. The correction is for the new epochs of that paper; I did not check whether the CASDA table I counted in round 145 has it applied (UNVERIFIED).
3. **RACS-mid catalogue (Duchesne et al., arXiv 2311.12369, page reader, both halves read).** Self-calibration gives beam-to-beam offsets of up to 1 to 2 arcsec, independent of S/N, and up to about 2 arcsec at the highest declinations. The text says the uncertainty stays fairly constant with S/N and gives no numbers per S/N bin. Table 5 (primary catalogue, after the declination fit, which is Dd = 0.175 - 0.0150 d - 0.000301 d^2 arcsec): scatter 0.97 against ICRF3, 1.02 against VLASS-QL, 1.07 against FIRST, 1.15 against RACS-low in Dec, with RA scatter of 0.61 to 0.65 against the same. Median offsets are generally 0.3 arcsec or less. Against SUMSS and NVSS the scatter is about 3 to 4 arcsec (beam-limited). Matching between RACS-low and RACS-mid used (major x minor)/4 of the fitted axes as the radius. Matching to other surveys used half the PSF major FWHM of the coarsest survey. No optical or WISE cross-match appears in the text I saw. The RACS-mid imaging paper (arXiv 2306.07194, search summary only) says offsets are confined to the 2 arcsec pixel (UNVERIFIED).
4. **EMU pilot survey and Selavy (Norris et al., arXiv 2108.00569, page reader, about 160k characters, first 100k plus the next part read).** The only astrometric number I got is a mean offset of about 0.3 arcsec between radio components and CWISE W1 positions, called small against the 18 arcsec convolved resolution, and not corrected. I got no scatter, no S/N dependence and no per-component error from the reader, so Selavy's quoted accuracy is UNVERIFIED. The radio-to-CWISE matching used a maximum of 3 arcsec (false-ID rate 8%, total cross-match rate 75%, catalogue includes matches to 10 arcsec). For CWISE to DES DR1 the radius is 2 arcsec, and for DES to Gaia EDR3 it is 0.2 arcsec. The radio-to-SUMSS check used 3 arcsec. Separately, in round 145 I found that the EMU pilot table has 0 rows in my box (Dec -63.2 to -48.2), so EMU gives no density here either way.
5. **eRASS1 (Merloni et al., arXiv 2401.17274, PDF text, Sect. 5.1 and 6.2).** The catalogue gives RADEC_ERR as a function of detection likelihood (Fig. 5, no single number in the text). That value is the quadrature sum of the two axes, so the 1-dimensional 68% error is RADEC_ERR / sqrt 2. Validation against Gaia/unWISE QSOs (DET_LIKE_0 above 7, point sources, more than 30 counts) gives POS_ERR = sqrt(A sigma^2 + sigma0^2) with A = 1.3 +/- 0.1 and sigma0 = 0.9 +/- 0.1 arcsec. For fewer than 30 counts sigma0 is below 0.2 arcsec (3-sigma) and the error is dominated by the scaled statistical term; the catalogue uses POS_ERR = sqrt(1.3^2 sigma^2 + 0.9^2) for all. The preliminary astrometric correction shifted positions by -4.0 to +3.9 arcsec in longitude and -1.5 to +2.5 in latitude, per latitude stripe. PSF half-energy width is 16.1 arcsec on the ground (about 18 on axis in survey mode, about 30 averaged in the survey per Salvato below). Their own radii: 15 arcsec (point) and 30 arcsec (extended) for tile overlaps, 10 arcsec maximum for the 4XMM comparison.
6. **eRASS1 optical counterparts (Salvato et al., arXiv 2509.02842, page reader, cut off in Sect. 7).** NWAY ranks candidates within 60 arcsec of the X-ray position, weighted by error-normalised distance and local density. The paper quotes a 1-sigma median positional uncertainty of about 4.5 arcsec, a half-energy width of about 30 arcsec, and says errors above 15 arcsec are not uncommon for faint sources. Chosen counterparts lie within 15 arcsec in 95% of cases for Legacy Survey DR10, 73% for Gaia DR3 and 95% for CatWISE2020. I could not tell from the reader whether 4.5 arcsec is the one-axis or the two-axis quantity (UNVERIFIED), and the text says larger separations go with lower DET_LIKE_0.
7. **Other radii in the RACS literature (search summaries only, not opened).** The Sydney Radio Star Catalogue (arXiv 2404.07418) matched RACS-low to stellar catalogues with radii of 2.3 and 2.7 arcsec from a Monte Carlo test. RadioSED I (arXiv 2407.16201) puts the largest acceptable RACS-low match radius at 25 arcsec (point where random matches reach 5% of real ones). RACS-low2 circular polarisation (arXiv 2606.16182) uses stellar radii of 5.9 to 12.3 arcsec and a 4 arcsec maximum for radio-to-optical in one catalogue. All UNVERIFIED beyond the summary. I found no RACS paper that matches to a deep optical catalogue like DES or Legacy at a stated radius.
8. **What I recommend for scripts/chance_counterparts.py.** The script takes one radius per row, so I pick the row by what a real match would need.
   - RACS-low: **5 arcsec** (the positional-accuracy radius; 10 and 15 arcsec are shown as a bracket and for eRASS1, 15 being the script default row). Real scatter against compact radio sources is about 1 to 1.5 arcsec in RA and Dec (RACS-mid vs RACS-low, Table 5) and about 0.3 arcsec systematic after the new astrometry. The old catalogue allows 1 to 2 pixels (2.5 to 5 arcsec). The 2 arcsec row would miss real matches for sources near the S/N limit. The 10 arcsec row is what Hale used for catalogue comparison, but it is a pure bookkeeping radius and doubles the chance rate.
   - RACS-mid: **5 arcsec**, same reasoning, with scatter about 1 arcsec and the 2 to 2.5 arcsec pixel. The 2 arcsec row is a defensible tight choice only for bright cores.
   - EMU/Selavy: **5 arcsec if I ever use it**, but the survey has no sources in my patch, so the choice is moot. Norris used 3 arcsec to CWISE, which sits between the 2 and 5 rows, and I could not read its scatter (UNVERIFIED).
   - eRASS1: **10 arcsec**, the largest row, and still tight. With a median 1-sigma of about 4.5 arcsec, 95% of chosen counterparts lie within 15 arcsec, so 10 arcsec would lose a noticeable fraction (my reading of the numbers, not a stated completeness). I would run it with `--radius 10 --radius 15` for eRASS1 and report both. At 15 arcsec, pi r^2 is 706 arcsec2, which with 80.2 per deg2 gives about 0.4% of positions and roughly 155 of 35,302 by my arithmetic. The 2 and 5 arcsec rows are not meaningful for eRASS1.
9. **Two caveats for the chance numbers.** Every radius above is an observed or recommended match scale for a source and a counterpart of the same kind, not a test of what a figure-eight in Euclid would need. A 1 to 2 arcsec pair also has centroid scatter of its own. And the real eRASS1 error varies by source (POS_ERR), so a fixed radius is a rough stand-in; a per-source radius of about 2 to 3 times POS_ERR would be the proper version, and I did not build that.

- LITERATURE_ROUND_160: RACS-low (arXiv 2109.00956) offsets within 0.8 arcsec, pixel 2.5, own match radius 10; after the WISE correction (arXiv 2503.14856) 68% scatter 0.16 to 0.21, systematic 0.30 arcsec, good inside Dec -60 to +10; RACS-mid (arXiv 2311.12369) scatter 0.6 to 1.15 arcsec after Dec fit, beam offsets up to 1 to 2 arcsec independent of S/N; EMU pilot (arXiv 2108.00569) mean offset 0.3 arcsec to CWISE, radio-to-CWISE radius 3, scatter UNVERIFIED, 0 rows in my box; eRASS1 (arXiv 2401.17274) POS_ERR = sqrt(1.3^2 sigma^2 + 0.9^2), median 1-sigma about 4.5 arcsec, 95% of counterparts within 15 arcsec (arXiv 2509.02842, 4.5 axis meaning UNVERIFIED); use 5 arcsec for RACS-low and RACS-mid, 10 and 15 for eRASS1; nothing edited in repo


## Round 161 (22 Dec 2026): What fraction of Euclid Q1 AGN sit in merging or interacting hosts at z about 1, and what does that say about the share of my figure-eight candidates with an AGN counterpart?

I read the full text of La Marca et al. (arXiv 2503.15317, PDF text, Tables 4 and 5, Sect. 5.3, Appendix C). I read only abstract pages for Matamoro Zatarain et al. (arXiv 2503.15320, the Q1 AGN catalogue) and Magliocchetti et al. (arXiv 2511.02970). Nothing else was opened, no git, no downloads beyond one PDF, nothing edited in the repo.

1. **Sample and method (listed as Euclid Collaboration; lead author La Marca as I recall it, UNVERIFIED; arXiv 2503.15317).** Stellar-mass-complete (M* above 10^9.8) galaxies from the Q1 Deep Fields at 0.5 <= z <= 2, photo-z. Mergers come from a CNN trained on IllustrisTNG mocks, major mergers only (mass ratio up to 4:1), including pre-mergers (close pairs) and post-mergers. AGN are X-ray, DESI spectroscopy, MIR colours (two AllWISE diagnostics, C75 and R90), and an image-decomposition AGN fraction from VIS (DL-based, point-source fraction fPSF of 0.2 or more). The paper has no radio selection.
2. **Fraction of AGN that are mergers, at 0.9 <= z <= 2 (Table 5).** X-ray 44 +/- 4% (66/149). DESI 59 +/- 6% (37/63). DL-based 54.9 +/- 0.5%. MIR C75 40.7 +/- 0.7%. MIR R90 65 +/- 2% (252/386). Non-AGN controls are 26 to 27% in every case. At 0.5 <= z < 0.9 the numbers are similar (X-ray 51 +/- 3%). The text says there is no redshift evolution except possibly for X-ray, within 2 sigma. So at z about 1, roughly 40 to 65% of AGN are labelled mergers, depending on selection.
3. **Caveats on those numbers.** The CNN precision on the TNG test set is 0.80 for mergers and 0.72 for non-mergers (Sect. 5.3), and the control rate of 25 to 28% is about what that contamination would give, so the absolute levels are inflated. The paper's own check against Zoobot labels gives precision 71% for mergers. The excess over controls (about a factor of 1.6 to 2 in fmerg) is the more robust result, and the paper runs Monte Carlo tests of it. About 36 to 39% of galaxies are unclassified. The authors say fmerg for the faint, non-dominant AGN is not above control level, and mergers dominate only for strong AGN: at 0.9 <= z <= 2, fmerg rises with point-source luminosity and reaches 50% only near L_PSF of 10^45 erg/s (abstract). This is a classifier label of a major merger, not a visual interacting-host count, and I did not read of any visual check at z about 1.
4. **The other way round: AGN per merger (Table 4, 0.9 <= z <= 2).** Share of CNN-mergers hosting an AGN: X-ray 0.15 +/- 0.02% (66/43,644), DESI 0.08%, MIR R90 0.58%, MIR C75 4.4%, DL-based 11.4%. Controls are 0.070%, 0.027%, 0.127%, 2.57% and 3.52%. Excess factors: X-ray 2.2 +/- 0.3, DESI 3.1, R90 4.5, C75 1.7, DL-based 3.2. Merger excess ranges from 2 to 6 over all selections (abstract). This is the number I need, and it is small for the clean selections.
5. **Radio (Magliocchetti et al., arXiv 2511.02970, abstract only).** About half of radio AGN with extended or complex radio emission are in merging systems and about 15% in isolated hosts. For P(144 MHz) above 1e24 W/Hz/sr at z < 1, 60% are in mergers and 10% isolated. The trend is mainly driven by z < 1 and runs to z = 2. The abstract gives no sample size or merger definition, and no AGN-per-merger rate. UNVERIFIED beyond the abstract (arXiv 2511.02970).
6. **Q1 AGN catalogue (Matamoro Zatarain et al., arXiv 2503.15320, abstract only).** 229,779 candidates at 18 < I_E <= 24.5 (3,641 per deg2), 30,422 at I_E <= 22 (482 per deg2). The abstract has nothing on host morphology or on the redshift distribution. The X-ray paper by Roster et al. (4XMM, CSC, eRASS1 counterparts) was not found with an arXiv id and not read. I did not find a Q1 paper that gives an X-ray, radio or MIR AGN fraction in visually classified interacting hosts. UNVERIFIED whether one exists.
7. **What this means for my prior.** The papers I read support two statements. First, AGN hosts at z about 1 are labelled mergers about twice as often as controls. Second, only 0.15% (X-ray) to 0.6% (R90 MIR) of CNN-mergers carry such an AGN, up to 4% with the loose C75 MIR cut and 11% with the PSF-fraction cut. If my figure-eight candidates behave like generic mergers, I should expect about 0.3 to 0.6% X-ray and clean MIR AGN, with a few percent from loose selections. A mass-matched, compact, high-surface-brightness collision may sit at the high end, but that is my guess, not a result. The Infinity galaxy itself has an X-ray source at L_X about 1.5e44 (round 140), which would be an upper-end case.
8. **Practical consequence.** For N candidates, X-ray hits expected are about 0.002 to 0.005 N, so I should not treat an absent X-ray or radio counterpart as evidence against a candidate. A rate far above about 5% would itself be notable, but I would compare against an equal number of matched control galaxies, since the paper's enhancement of about 2 to 4 is the supported quantity. The 0.15% rate is for M* above 10^9.8 galaxies with Q1 X-ray catalogues, not eRASS1 depth.

- LITERATURE_ROUND_161: At z of 0.9 to 2, La Marca et al. (2503.15317) label 40 to 65% of Q1 AGN as mergers against 26 to 27% of controls (CNN, precision about 0.7 to 0.8), but only 0.15% of mergers carry an X-ray AGN and 0.6% an R90 MIR AGN (4% C75, 11% PSF-fraction); radio 2511.02970 abstract only; expect AGN counterparts for under 1% of figure-eight candidates in clean selections.


## Round 162 (22 Dec 2026): How many Euclid Q1 lens candidates per deg2, at what image separation, how do they differ from mergers and rings, and how much of my 1 to 2 arcsec pair list could a lens cross-match remove?

I checked the ids first. arXiv:2503.15324 to 2503.15328 are the Q1 Strong Lensing Discovery Engine papers A to E (A overview and catalogue, B high velocity dispersion galaxies, C machine learning, D double-source-plane, E ensemble). I read the abstract pages for all five and the HTML text of A in two chunks (about 190,000 characters; the reader answered from summaries of each chunk, so the numbers below are what it returned, not my own reading of the full page). I did not repeat the lens entries already in the file (rounds 64, 118 and the ML paper 2512.05899). Nothing edited in the repo.

1. **Density.** arXiv:2503.15324: 497 galaxy-galaxy lens candidates (250 grade A, 247 grade B) in 63 deg2. That is 7.9 per deg2 for A+B and 4.0 per deg2 for A (my division, not a figure in the paper). The introduction cites 10 per deg2 from the earlier Early Release Observations search. arXiv:2503.15328: 63.1 deg2, 52 +/- 2% purity for A/B at 50% completeness for the ensemble. arXiv:2503.15325 (high velocity dispersion galaxies): 11,660 images inspected, 38 grade A and 40 grade B. The DR1 count already in the file (15,072 A+B in about 2,000 deg2, arXiv:2611.15883) is 7.5 per deg2, close to the Q1 figure. Note that the catalogue is incomplete by design: the paper says detectability drops sharply below an Einstein radius of 0.6 arcsec.

2. **Image separations.** The paper gives no separation list. It says most lenses have Einstein radii below 1 arcsec, that Euclid resolves down to about 0.6 arcsec, and that 56% of the successfully modelled candidates have Einstein radii of 0.5 to 1.0 arcsec. For a double the two images lie roughly 2 theta_E apart (my physics, not from the paper), so theta_E of 0.5 to 1 arcsec means about 1 to 2 arcsec between images. That is exactly my window. I should treat the overlap as large, not as a rare corner.

3. **Grades.** A: clear lensing features, nothing more needed. B: probable, more information needed. C: features that can be explained without lensing (585 grade C candidates). The score cuts are above 2.0 (A), 1.5 (B), 1.0 (C).

4. **Features that separate lenses from mergers and rings.** The paper text I got back gives no written checklist for this. What it does say: the contaminants it discusses are ring galaxies, galaxies with faint spiral arms or tidal tails, mergers, red galaxies without lensing, artefacts and single arcs with no counter-image. Of 374 successfully modelled candidates, 59 were judged not to be strong lenses, and modelling revealed faint counter-images that helped confirm 60 of the 374. So the counter-image and a model that reproduces it are the working test. For arc colour versus lens colour and for a ring around a single centre I found no statement in what I read (UNVERIFIED, arXiv:2503.15324 sections 5 to 8 would hold it, and the reader may have missed it). Round 118 already holds the ring-galaxy confusion from the lens side.

5. **Lensed quasars.** I found no Q1 lensed-quasar paper among 2503.15324 to 15328 and a search returned none. The overview text says nothing on quasars. Stars and point sources were removed with Gaia and other catalogue cuts, so point-source doubles are probably not in the lens catalogue at all (my inference, UNVERIFIED). A quasar double would therefore not be removed by a galaxy-lens cross-match.

6. **Double-source-plane.** arXiv:2503.15327: 4 candidates in 63 deg2, forecast 6 +/- 3. Too few to matter for my list.

7. **How much a cross-match could remove.** I do not know my pair-list length, so I can only give the lens side. My patch (RA 37.7 to 55.6, Dec -55 to -43.5) is roughly 134 deg2 as a plain rectangle (bounding box; the union of tiles is about 105 deg2 per round 186, and 120 deg2 is the effective area used with Q1 in round 167) with cos(Dec) at -49 degrees (my estimate). At 7.5 to 7.9 per deg2 that is about 1,000 A+B lens candidates, of which most have images 1 to 2 arcsec apart, if DR1 reaches my patch. A cross-match removes only those pairs that sit on a published candidate, and it can remove nothing that no one has graded. Because completeness is below 50% for the ensemble in a Q1 test and drops below theta_E of 0.6 arcsec, the unlisted lenses stay in my list. The cross-match is therefore a floor on the lens contamination, not an estimate of it. The number removed = pairs matching a listed candidate within a small radius; I cannot give it without running the match. I must also check that the DR1 lens table covers the patch (UNVERIFIED: footprint overlap).

8. **What I should do.** Cross-match the pair list against the Q1 and DR1 lens catalogues (Zenodo record 15025832 for Q1, already in the file), flag rather than delete the matches, and keep them as a separate "known lens" class in the hard-negative set. Then check my remaining pairs for a counter-image and a lens galaxy between the components, since a missing grade is not a negative.

- LITERATURE_ROUND_162: Q1 lens candidates 497 A+B in 63 deg2 = 7.9 per deg2 (4.0 grade A), DR1 7.5 per deg2 (arXiv:2503.15324, 2611.15883); 56% of modelled candidates have theta_E 0.5 to 1.0 arcsec, so about 1 to 2 arcsec image separation, my window; contaminants named are rings, tidal tails, mergers, single arcs without counter-image (59 of 374 modelled fits not lenses); lensed-quasar list and arc-colour criteria not found, UNVERIFIED; ensemble 52% purity at 50% completeness (arXiv:2503.15328), so a cross-match is only a floor, about 1,000 candidates expected over my roughly 134 deg2 if DR1 covers it.

Summary: Q1 has 7.9 lens candidates per deg2, mostly with Einstein radii of 0.5 to 1 arcsec, so images 1 to 2 arcsec apart. That overlaps my window. Counter-image modelling is the working test. No quasar list or colour criteria found (UNVERIFIED). A cross-match is a floor, since completeness is about 50%.



## Round 163 (22 Dec 2026): EMU main-survey position accuracy, noise, beam and completeness from Hopkins et al. (arXiv 2505.08271), and which radius to use for EMU rows in scripts/chance_counterparts.py

I read the HTML of the paper through WebFetch in 100k-character pieces. The reader answers questions about the text, it does not hand me the raw text, so every number below is as the reader reported it and I did not check it against the PDF. I covered characters 0 to 200k of 222k plus a re-read of 85k to 185k; the last 22k is only references and page boilerplate. No git, no downloads, nothing edited in the repo.

1. **There is no position accuracy by S/N bin.** The paper has no S/N 5 to 20 astrometry analysis. Sect. 4.2 (known image processing limitations) says the astrometric error is independent of the source S/N, in the words "This astrometric error is independent of the signal-to-noise (S/N) ratio of the source". It adds that phase disturbances can give position errors that differ from beam to beam. No numbers back the sentence. So for S/N 5 to 20 I can only say the paper claims a flat error, and I cannot say how flat.
2. **There is no Selavy-specific astrometric scatter either.** Sect. 4 describes Selavy (sliding-box local noise threshold, island catalogue, component catalogue of fitted Gaussians) but gives no position uncertainty and no formula. Sect. 5.2 gives only external offsets between EMU and other catalogues (next item). Those scatters mix the Selavy fit, the imaging and the reference catalogue's own error.
3. **External offsets, Sect. 5.2.**
   - Gaia DR3 quasars (pQSO above 0.8, about 35,000 matches, 10 arcsec search radius): mean offsets dRA = -0.319 +/- 0.011 and dDec = -0.109 +/- 0.011 arcsec, standard deviation 2.14 arcsec in both axes (Fig. 10a).
   - VLASS Quick Look (about 21,000 matches, deconvolved major axis below 1 arcsec): dRA = -0.538 +/- 0.005 and dDec = -0.137 +/- 0.005 arcsec, standard deviations 0.760 in RA and 0.678 in Dec (Fig. 10b).
   - The authors read both as EMU sitting about 0.5 arcsec west and 0.1 arcsec north of the reference frame. Split at Dec -54, the RA bias is -0.18 +/- 0.02 arcsec south of it and -0.44 +/- 0.02 north of it. My box runs from Dec -55 to -43.5, so it straddles the split.
   - The pilot (Norris) had dRA = +0.11 arcsec against CatWISE, per the reader. The pixel is 2 arcsec.
   - I did not see a WISE or RACS astrometric comparison in this paper. RACS-low appears only in the flux comparison (Sect. 5.3, 3 arcsec match radius).
4. **Why Gaia and VLASS differ.** The Gaia sample is optical quasars, whose radio and optical centroids can differ and which include extended sources, and the paper's 2.14 arcsec is much larger than the 0.7 arcsec against VLASS. The paper's explanation for the difference is UNVERIFIED, I did not see one. My reading is that the 0.7 arcsec against compact VLASS sources is the closer guide to the radio-frame scatter and the 2.14 arcsec is an upper bound that includes real radio-optical offsets and the faint end.
5. **Beam.** The recommended "conv" images are restored with a common 15 arcsec beam (Sect. 4, Sect. 4.3 gives the solid angle 5.99e-9 sr). The "raw" images have native beams of typically 11 to 13 arcsec and the "highres" images typically 7 to 9 arcsec. So the 15 arcsec I assumed is right for the conv products. Which of these three image types the Selavy catalogues on CASDA come from I did not read. UNVERIFIED.
6. **Noise (Sect. 5).** Median rms is 30 uJy/beam for the 10 h observations and 46 uJy/beam for the 5 h observations (range 40 to 60). With a minimum S/N of 5 the survey detects down to about 0.17 mJy/beam (10 h) and about 0.31 mJy/beam (5 h) (Fig. 8). Sect. 2.1 quotes a 5 sigma limit of 100 uJy/beam as the survey goal and Sect. 1.2 a design goal of 20 to 30 uJy/beam at 15 arcsec. These are goals, not measurements. The reader gave these as medians over the released tiles, not per AS201 tile; I did not find a per-tile table, and which tiles lie in my box is still UNVERIFIED (round 146).
7. **Completeness and reliability at 5 sigma: not given.** I found no completeness or reliability number for the EMU catalogue. The paper cites Boyce et al. (2023) for a comparison of Selavy with other source finders, but does not report their results in the text I read. The only 5 sigma statements are the detection thresholds in item 6. I did not open Boyce et al., so any completeness figure from there is UNVERIFIED.
8. **Radius for EMU rows in scripts/chance_counterparts.py: 5 arcsec.** This is my judgement, not a number from the paper.
   - If I treat the Gaia standard deviation of 2.14 arcsec per axis as a Gaussian, the share of real matches within r is 1 - exp(-r^2 / (2 x 2.14^2)). That gives about 35% at 2 arcsec, about 93% at 5 arcsec and nearly 100% at 10 arcsec. This is my arithmetic on the reported scatter and assumes a Gaussian, which the paper does not state.
   - With the 0.7 arcsec VLASS scatter, 2 arcsec would already hold about 99%, so 2 arcsec is only fine for bright compact cores.
   - The 15 arcsec beam and the 2 arcsec pixel make anything above about 5 arcsec a bookkeeping radius for compact sources. The 10 arcsec row doubles the chance rate and mostly adds extended-source associations. I would report 10 arcsec only as a second line.
   - This replaces the "5 arcsec if I ever use it" of round 160, now with a reported scatter behind it. It stays moot if the EMU tiles do not cover my box or the Selavy tables are not on CASDA TAP (round 146).
9. **Open after this round.** Per-tile median rms and tile list for the box (needs CASDA), the paper's reason for the Gaia versus VLASS gap, and Boyce et al. (2023) for completeness and reliability.

- LITERATURE_ROUND_163: Hopkins 2505.08271: no S/N 5-20 astrometry and no Selavy-specific scatter; Sect. 4.2 only says astrometric error is independent of S/N (no numbers); Sect. 5.2 external scatter Gaia QSO 2.14 arcsec per axis (mean -0.32, -0.11) and VLASS QL 0.76/0.68 (mean -0.54, -0.14), RA bias -0.18 south and -0.44 north of Dec -54, pixel 2 arcsec; conv beam 15 arcsec (raw 11-13, highres 7-9); median rms 30 uJy/beam (10 h), 46 (5 h), S/N 5 limit 0.17 / 0.31 mJy/beam; completeness and reliability at 5 sigma NOT GIVEN (Boyce 2023 cited, UNVERIFIED); use 5 arcsec for EMU rows (about 93% of real matches if Gaussian with 2.14 scatter, my arithmetic), 10 only as a second line; nothing edited in repo


## Round 164 (22 Dec 2026): Which cutout and viewing services exist for Euclid DR1 that a single-author vetting sheet of flagged pairs could rely on, with what limits, band composites and stable position links?

I read the pages named below through a page reader, with no downloads and no repo edits. I did not repeat what rounds 113 and 116 already say about astroquery and the Legacy Surveys cutout. Anything I did not see on a page is marked UNVERIFIED with the URL I would check.

1. **IRSA image server cutouts (read: https://irsa.ipac.caltech.edu/ibe/cutouts.html).** The pattern is the image URL plus ?center=RA,Dec&size=... with an optional gzip flag. Centre without units is degrees. Size takes one value (used for width and height) or two, in arcsec, arcmin, deg or pixels, and defaults to degrees. Cutouts are gzipped by default. A cutout that sticks out of the parent image is clipped, and only a cutout with no overlap returns an error. The page names no maximum size and no rate or request limit. It uses Euclid MER NISP H-band mosaics as its first example and says Euclid cutouts should use the MER mosaics, not the single exposures, because the exposure files hold each detector as a separate extension that the service does not support. So the route is one URL per band per position, and I would have to loop over VIS, Y, J, H myself.

2. **What I did not see for IRSA.** The page does not give the DR1 directory path for the MER mosaics, so I cannot write a working DR1 URL from it (UNVERIFIED, I would list the DR1 tree under https://irsa.ipac.caltech.edu/ibe/data/euclid/ to confirm). The IRSA Explorer overview says DR1 products are available only on the cloud (https://irsa.ipac.caltech.edu/onlinehelp/euclid/euclid/overview.html). Whether the IBE cutout route also serves DR1 is therefore UNVERIFIED.

3. **IRSA generic Cutouts service (read: https://irsa.ipac.caltech.edu/applications/Cutouts/docs/CutoutsProgramInterface.html).** It is a CGI at /cgi-bin/Cutouts/nph-cutouts with locstr, sizeX, units and mission parameters, and a per-mission size table. Euclid is not in the table. I would not use it for Euclid.

4. **IRSA Euclid Data Explorer viewer (read: https://irsa.ipac.caltech.edu/onlinehelp/euclid/euclid/visualization.html).** Default cutout is 60 arcsec across, with a scissors icon to change size and centre. The page gives no maximum and says large cutouts load slowly. Up to 8 bands per tile are shown. The image-set view has a 3-colour mode where I assign bands to red, green and blue, with one stretch per plane and a hue-preserving stretch after Lupton et al. 2004. Tiled and paged views show 8 images at a time. Lock by WCS is recommended. Images can be saved as PNG; a saved FITS file loses stretches and overlays. The page says nothing about a URL that encodes a position, so a link to a position from this viewer is UNVERIFIED (the FAQ or the IRSA help desk would be the place to ask; I did not open the FAQ).

5. **ESA Euclid archive cutouts.** I could not read the archive manual page. Both archive-help URLs I tried (https://eas.esac.esa.int/archive-help/04._Images_from_the_command_line.html and the easotf manual) returned 404 to my reader, although search listings show them. From search snippets only: a SIA v2 endpoint at https://eas.esac.esa.int/sas-sia/sia2/query? and a cutout tab in the web interface. Size limits, number per request and rate are UNVERIFIED. The astroquery page (https://docs.astropy.org/projects/astroquery/en/stable/esa/euclid/euclid.html) documents get_cutout only for MER mosaics, takes a coordinate and a radius, writes FITS, says a 1 by 1 arcmin cutout is under one second and about 5.5 MB, and states no maximum or per-request limit. Its DR1 mentions are about planned authenticated access, not cutouts.

6. **ESASky skies list (read: https://cosmos.esa.int/web/esdc/esasky-skies).** It lists DR1-Foundation skies: Euclid DR1 VIS Wide and Deep, NIR-Y, NIR-J and NIR-H each Wide and Deep, and "Euclid DR1 Colour Wide", described as built from the I, Y, J and H channels. I read no word on whether a Deep colour map exists, or on how the colours are assigned. So in ESASky I can view VIS, Y, J, H singly and a wide-survey colour map, but I cannot make my own composite there from what I read.

7. **ESASky URL pattern (read: https://www.cosmos.esa.int/web/esdc/esasky-url-parameters).** Parameters are chained after a question mark: target (RA Dec in degrees, or a name; example target=75.50 -7.91, with a space that needs encoding), fov (0 to 360 depending on projection, default about 1, in degrees), hips (the survey name, default DSS2 color) and sci=true or false. There are also projection, cooframe=J2000 or GALACTIC and hide_welcome. A link of the form https://sky.esa.int/esasky/?target=RA%20DEC&fov=0.01&hips=<name> is my own assembly from this page; I did not load it. The exact HiPS name strings for the DR1 skies are UNVERIFIED: the page says a list comes from the API call getAvailableHips, and I did not run it. The names in point 6 are menu names, not necessarily the hips= values. A fov of 10 arcsec would be 0.0028 deg; whether the viewer accepts that small value in the main page is UNVERIFIED (the page states the range only as 0 to 360).

8. **ESASky image service for static pictures (read: https://sky.esa.int/esasky/hipsCutout/help.html and index.html).** A URL at sky.esa.int/esasky-tap/skyimage takes target (RA and Dec separated by a space), fov (180 down to 0.0000001), hips (survey id), size (longest side in pixels, maximum 8192, default 1024), fmt (PNG or JPG), norder, timeout (default 15000 ms), and an optional catalog list for overlays. Neither page mentions Euclid, colour composites, request limits or a rate limit, and the index page asks users not to hotlink the service URL and to save the image instead. So it can make one PNG per position and survey, with a marker overlay, but I would save the files once and not link to it from the sheet.

9. **Q1 colour HiPS at CDS (read: https://alasky.cds.unistra.fr/Euclid/Q1/CDS_P_Euclid_Q1_color/properties).** Colour from NISP H, Y and VIS, VIS as luminance, PNG tiles, order 13, about 65 deg2, licence CC BY-NC 3.0 IGO. It is Q1 only and does not cover my patch. I did not find a CDS DR1 colour HiPS (UNVERIFIED, I only know the Q1 entry).

10. **Aladin Lite as a link target.** I did not read the Aladin Lite documentation, so a position link with Aladin and its parameters is UNVERIFIED (https://aladin.cds.unistra.fr/AladinLite/doc/).

11. **What I could rely on for a vetting sheet.**
   a. Positions as plain ra, dec in the CSV, as I already store them. This part depends on no service.
   b. One ESASky link per row, with target and fov and a hips value, made from the documented parameters in point 7, once I have checked three or four real links by hand. The risk is that a HiPS name changes between releases, so I would store the exact hips string and the date next to the link.
   c. One IRSA IBE URL per band, after I confirm the DR1 path. This gives real FITS data with no stated size limit, so I would keep my own cutouts small (my existing 9 arcsec box) and, since no rate limit is documented, send them one after the other with a pause. This is a choice, not a documented rule.
   d. For the colour picture I should make it myself from the four FITS cutouts, with a stated recipe (bands to channels, stretch), because I read no service that lets me fix the recipe through a link. IRSA's viewer allows it by hand but I found no URL for it.
   e. I should record in the sheet the service, the date and the hips or file name for each link, since the pages give no promise that a link will keep working.

12. **Not done.** I did not call any of the services, so no limit above was tested. The ESA archive limits, the IRSA DR1 cutout path, the ESASky DR1 hips strings and a small-fov test are open. A test of three links on known positions, such as the Infinity galaxy at 150.0591, +2.2199, is the cheapest next step.

- LITERATURE_ROUND_164: Euclid DR1 cutout and viewing services, documentation read only. IRSA IBE cutout URL ?center=&size= (any angular unit, gzip default, clipped at edges, no max size or rate limit stated, Euclid MER mosaics only, DR1 path UNVERIFIED, irsa.ipac.caltech.edu/ibe/cutouts.html); IRSA Explorer viewer 3-colour mode and 60 arcsec default but no position URL; ESASky skies list has DR1 VIS/Y/J/H Wide and Deep plus Colour Wide, URL params target, fov, hips, sci (cosmos.esa.int/web/esdc/esasky-url-parameters), static image service max 8192 px, no Euclid or limit text; ESA archive cutout limits UNVERIFIED (archive-help pages returned 404); nothing tested live.


## Round 165 (22 Dec 2026): What fraction of mergers at z~0.5-1.5 have a radio counterpart at the RACS/EMU depth or an eRASS1 X-ray counterpart?

I found no paper that gives the radio-detection fraction of mergers at the RACS/EMU depth (EMU rms 30-46 uJy/beam; RACS rms is about 0.2-0.4 mJy/beam, per round 195) at z~0.5-1.5, and none that gives an eRASS1 detection fraction for merger hosts at that redshift. What exists are merger fractions among radio or X-ray AGN (the opposite conditional) and enhancement ratios. Any estimate below is my own arithmetic and not a published number. Anything I did not verify is marked UNVERIFIED.

1. **Radio, merger fraction among radio sources (Chiaberge et al. 2015, arXiv:1505.07419, ApJ 806, 147).** 92% of radio-loud type 2 AGN at 1<z<2.5 look like recent or ongoing mergers in HST/WFC3, against 38% for matched radio-quiet AGN. This is a merger fraction among radio sources, not a radio fraction among mergers, and the sample is small.
2. **Euclid Q1 plus LOFAR (arXiv:2511.02970, title as I read it: "The connection between galaxy close encounters and radio activity").** Out to z=2, about half of radio AGN with extended or complex radio emission are in mergers and about 15% are isolated. For P(144 MHz) > 1e24 W/Hz/sr at z<1, 60% are in mergers versus 10% isolated (another version gives 56%, so the version needs checking). The AGN trend is driven mainly by z<1. Radio star-forming galaxies lean isolated (40% isolated vs 20% merging below 1e23 W/Hz/sr). I read only the abstract, so the LOFAR flux limit and the overall radio-detected fraction of mergers are UNVERIFIED.
3. **Low redshift (Ellison, Patton, Hickox 2015, arXiv:1504.06255).** In SDSS pairs the excess of low-excitation radio-loud AGN does not depend on pair separation out to at least 500 h^-1 kpc, so mergers are probably not the main fuel for that class.
4. **Post-mergers (arXiv:2301.03681, 699 SDSS post-mergers; authors and title UNVERIFIED).** Optical and mid-IR AGN excess, but no significant excess of low-excitation radio AGN in post-mergers or pairs. I did not find the Gao/Ellison LOFAR or Hopkins/EMU merger papers and cannot cite numbers from them.
5. **X-ray, Euclid Q1 (listed as Euclid Collaboration, lead author La Marca as I recall it, UNVERIFIED; arXiv:2503.15317, title as I read it: "Euclid Quick Data Release (Q1) XVII, first Euclid statistical study of AGN in mergers"; first author and title UNVERIFIED).** For M* > 10^9.8 Msun and z=0.5-2 the AGN fraction in mergers is higher than in non-merger controls for all selections, by a factor 2 to 6, largest for mid-IR AGN. The merger fraction exceeds 50% above L_PSF ~ 2e43 erg/s at z<0.9 and above ~1e45 erg/s at z>0.9. The abstract gives no overall X-ray detection rate.
6. **X-ray, eRASS1 at low z (Bickley et al. 2024, arXiv:2401.17277, z<0.3, SDSS-like).** X-ray AGN hosts are 2.0 +/- 0.24 times as likely to be post-mergers as controls, and post-mergers are 1.8 +/- 0.1 times as likely to host an X-ray AGN. The eRASS1 flux limit is quoted as about 5e-14 erg/s/cm2 (0.2-5 keV).
7. **X-ray, obscured AGN (Donley et al. 2018, arXiv:1712.02424, CANDELS/COSMOS).** 75% (+8/-13) of luminous obscured IR-only AGN are interacting or disturbed, against 31% (+6/-6) of X-ray-only AGN.
8. **X-ray pairs (Pierce et al. 2023, arXiv:2305.05692, authors UNVERIFIED).** At 0.5<z<3, X-ray AGN (L_X > 1e42) are not preferentially in pairs. Kocevski 2012 and Cisternas 2011 also find no difference in disturbance between X-ray AGN and controls; I did not look up their arXiv ids (UNVERIFIED).
9. **My X-ray estimate (my arithmetic, not from a paper).** eRASS1 at 5e-14 erg/s/cm2 means L ~ 5e43 erg/s at z=0.5 and ~ 2.5e44 erg/s at z=1 (flat LCDM, d_L ~ 2.9 and 6.6 Gpc). Only luminous quasars are detected, a few percent of any galaxy sample, so I expect well under 1% of figure-eight candidates to have an eRASS1 counterpart, apart from chance cluster or foreground sources. I treat this as a guess in the range 0.1-1%.
10. **My radio estimate (my arithmetic, UNVERIFIED).** At 5 sigma of about 150-230 uJy, L_1.4GHz ~ 5e21 W/Hz at z=1 (spectral index approximations), so detections are AGN or starbursts above roughly 100 Msun/yr. For a generic massive galaxy sample this is a few percent. With the 2-6x merger excess from point 5 it could be 5-15% for mergers.
11. **What this means for the count.** For my patch (134 deg2 bounding box; 105 deg2 tile union per round 186; 120 deg2 effective with Q1) the expected counterparts are about 0.05-0.15 N in radio and 0.001-0.01 N in X-ray, with N the candidate count. Both should be measured by cross-matching and not assumed.
12. **Beam size caveat.** The eROSITA PSF (about 26 arcsec) and the RACS-low beam (25 arcsec; RACS-mid and RACS-high are not checked here) are larger than a figure-eight, so a counterpart cannot be assigned to a single component. EMU (about 15 arcsec) is better.

- LITERATURE_ROUND_165: Radio and X-ray counterpart fractions of mergers. No paper gives the radio fraction of mergers at RACS/EMU depth or an eRASS1 fraction at z~0.5-1.5. Opposite conditional only: 92% of radio-loud AGN merging (arXiv:1505.07419), 60% vs 10% for high-power LOFAR AGN at z<1 (2511.02970, abstract only), X-ray AGN 2.0x as likely post-mergers (2401.17277), Euclid Q1 AGN excess 2-6x (2503.15317). My estimates: radio 0.05-0.15 N, X-ray 0.001-0.01 N, both UNVERIFIED and to be measured by cross-match.


## Round 166 (22 Dec 2026): What published rates and rate limits exist for ring galaxies and other rare collisional systems, and do any use Feldman-Cousins or completeness-marginalised limits?

This was a literature pass only. My notes are short, and abstract-level where stated. Anything I did not see is marked UNVERIFIED.

1. **Polar-ring rate (Mosenkov et al. 2024, arXiv:2311.03529).** The polar-ring galaxy rate is 1.1% (about 3% with projection), a number density of 4.8e-6 Mpc^-3 against 4.2e-4 Mpc^-3 for the parent sample. The volume correction V/Vmax is 2.32 for the rings and 1.41 for all galaxies. N = 18,362, z<0.3, r<=17.77. The paper states no error method, and the purity is not quantified.
2. **Euclid Q1 ring search (Sreejith and Nichol, arXiv:2609.36096).** 202 visually classified ring galaxies out of 799 unusual objects in 10,000 Euclid Q1 images, of which 12 were initially collisional rings (round 191 reads the paper: 7 were retained as collisional rings, and the 52 systems mentioned elsewhere in it are jellyfish-like objects, not rings). I saw no completeness or purity figure (abstract only, UNVERIFIED beyond that).
3. **Collisional rings (Madore et al. 2009, arXiv:0902.4629).** 127 collisional rings are catalogued, with no rate given.
4. **Not found.** I found no HST, HSC, DES or Euclid ring search that uses a Feldman-Cousins limit or a limit marginalised over completeness. So my limit method has no direct precedent in this literature, as far as I found.

- LITERATURE_ROUND_166: Ring-galaxy rates. Mosenkov+ 2024 (arXiv:2311.03529) PRG rate 1.1%, 4.8e-6 vs 4.2e-4 Mpc^-3, V/Vmax 2.32 and 1.41, N=18,362, no error method, purity unquantified; Sreejith and Nichol (2609.36096) 202 rings in 10,000 Q1 images, no completeness seen; Madore+ 2009 (0902.4629) 127 collisional rings, no rate. No ring search with Feldman-Cousins or completeness-marginalised limits found.


## Round 167 (22 Dec 2026): Does my upper-limit method give the standard Poisson values, and what does marginalising over a completeness bracket do to the limit?

I ran a stdlib script (scratchpad r167.py, seconds to run). Round 168 then checked the textbook values against the printed tables and confirmed them, so the numbers in point 1 are settled. Point 2 is my own calculation and point 3 matches the PDG statement. The marginalisation in point 5 is my own calculation.

1. **Classical 95% one-sided upper limit, no background.** n=0 gives 2.9957, n=1 gives 4.7439, n=2 gives 6.2958, n=3 gives 7.7537 (computed). These match Gehrels 1986 (ApJ 303, 336, no arXiv id), Table 1: 2.996, 4.744, 6.296, 7.754, confirmed in round 168.
2. **With background (CLs-style, P(<=n|s+b)/P(<=n|b) = 0.05).** n=0 stays 2.996 for any b. For b=1 the limits are 4.11, 5.41, 6.78 for n=1, 2, 3. For b=2 they are 3.82, 4.82, 5.98. This is computed by me and not compared with a table.
3. **Flat-prior Bayesian with background.** It gives the same numbers as the CLs-style version (PDG), and for b=0 it equals the classical value. The PDG equations are quoted in round 168.
4. **Fixed completeness, n=0, A = 120 deg2 (my arithmetic).** C = 0.55 gives 0.0454 per deg2, the harmonic C = 0.5098 gives 0.0490, C = 0.3 gives 0.0832, C = 0.8 gives 0.0312.
5. **Marginalised over C ~ U(0.3, 0.8), A = 120 deg2, Bayes with a flat prior on the rate (my calculation).** n=0 gives 0.0552 per deg2, which I quote as 0.055. n=1 gives 0.0899, n=2 gives 0.1214, n=3 gives 0.1517 per deg2.

- LITERATURE_ROUND_167: Limit method check. Classical 95% upper limits n=0..3 of 2.996, 4.744, 6.296, 7.754 (Gehrels 1986, confirmed round 168). With background n=0 stays 2.996. Marginalised over C ~ U(0.3, 0.8) at 120 deg2 the n=0 limit is 0.055 per deg2 (0.0552), fixed C from 0.0312 (C=0.8) to 0.0832 (C=0.3). My calculation, script r167.py.


## Round 168 (22 Dec 2026): Which textbook values and methods back my upper limits (Gehrels, PDG, Feldman-Cousins, Cousins-Highland)?

I read the printed values and equations named below, and this round confirms the round 167 numbers. Items I did not open are marked UNVERIFIED.

1. **Gehrels 1986 (ApJ 303, 336, Table 1, no arXiv id; read from the ADS scan text layer).** Poisson single-sided upper limits at 95%: n=0 2.996, n=1 4.744, n=2 6.296, n=3 7.754. At 90%: 2.303, 3.890, 5.322, 6.681. This confirms the round 167 values of 2.996, 4.744, 6.296 and 7.754.
2. **PDG 2024, Review of Statistics (no arXiv id), Table 40.3, no background.** 95% mu_up is 3.00, 4.74, 6.30, 7.75 for n=0 to 3. Eq. 40.82b gives mu_up = 1/2 F^-1_chi2(1-alpha; 2(n+1)). The Bayesian limit with background, Eq. 40.70, is s_up = 1/2 F^-1_chi2[p, 2(n+1)] - b with p = 1 - alpha[1 - F_chi2(2b; 2(n+1))]. For b=0 it reduces to Eq. 40.72 and gives the same numbers.
3. **Feldman and Cousins 1998 (arXiv:physics/9711021).** Table IV (90%, n0=0): b=0 gives [0, 2.44], b=1 gives 1.61, b=3 gives 1.08, b=5 gives 0.98. Table XII, sensitivity at b=0: 90% is 2.44 and 95% is 3.09. So the Feldman-Cousins 95% limit for n=0 is 3.09, not the classical 3.00. I need to say which one I use.
4. **Cousins and Highland 1992 (NIM A320, 331, no arXiv id).** I did not open it (UNVERIFIED). Conrad et al. (arXiv:hep-ex/0202013) characterise it as a "semi-Bayesian approach where an average over the probability distribution of the experimental sensitivity (and its uncertainty) is performed", with limited accuracy at high relative uncertainty.
5. **Efficiency prior (Stenson, arXiv:physics/0605236).** It uses a Gaussian efficiency prior truncated to [0, 1]. This differs from my uniform bracket on C.

- LITERATURE_ROUND_168: Limit textbook values. Gehrels 1986 Table 1 (read from the ADS scan): 95% n=0..3 is 2.996, 4.744, 6.296, 7.754; PDG 2024 Table 40.3 agrees; Feldman-Cousins (arXiv:physics/9711021) Table XII gives 3.09 for the 95% n=0 limit at b=0. Cousins-Highland 1992 not opened; characterised via hep-ex/0202013. Round 167 values confirmed.


## Round 169 (22 Dec 2026): What is the status, access route, licence and credit line of Euclid DR1 as of 22 Dec 2026?

I read the ESA pages named below on 22 Dec 2026. Q1 text came through a page summariser and not verbatim. Anything I did not see is marked UNVERIFIED.

1. **Status (https://www.cosmos.esa.int/web/euclid/euclid-dr1, .../dr1-timeline, .../data-release-dr1).** DR1-Foundation has been public since 12 Nov 2026. It covers about 1900 deg2 of the Wide Survey (the ESA page figure; Aussel et al. Table 3 gives 1975.4 deg2 NISP-valid, see round 170), with data from spring 2024 to spring 2025. Full DR1 is not yet public: the ESA data-release page lists 16 June 2027, and the timeline page says "mid-2027". Q1 has been public since 19 Mar 2025 (63.1 deg2, Deep Fields).
2. **Access (https://www.cosmos.esa.int/web/euclid/dr1-data).** The routes are the ESA Euclid Science Archive (web, IVOA TAP/ADQL, astroquery.esa.euclid), ESASky, ESA Datalabs (a separate request, public moderated beta) and IRSA via the NASA/IPAC Euclid Science Center. The page says "anonymous access is allowed for data discovery and data visualisation." An ESA Cosmos account is optional and gives longer ADQL timeouts. The IRSA DR1 TAP endpoint specifics are UNVERIFIED.
3. **Licence and credit (https://www.cosmos.esa.int/web/euclid/dr1-data-credits).** The licence is CC BY-NC 3.0 IGO, "open and free for non-commercial use". The publication line is "This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026," plus the DOI https://doi.org/10.57780/esa-d079c51. The credit is "ESA Euclid/Euclid Consortium/NASA/DR1-2026". The DR1 papers should be cited (list at /web/euclid/dr1-papers, not read in this round). No embargo is mentioned.
4. **Citations.** The Q1 overview is Aussel et al., arXiv:2503.15302 (A&A 711, A1, 2026). The Q1 VIS paper is arXiv:2503.15303. The DR1 overview arXiv id was not verified in this round (round 170 gives 2611.16510 from the ESA paper list).
5. **Publishing as a non-member.** The page only requires credit and citation, so a non-member DR1 result appears to be allowed. I did not find a rule that bars non-members from publishing. The full ESA archive Terms and Conditions were not read (UNVERIFIED).

- LITERATURE_ROUND_169: Euclid DR1 facts checked 22 Dec 2026. DR1-Foundation public since 12 Nov 2026 (about 1900 deg2); full DR1 listed 16 June 2027 (ESA data-release page) or "mid-2027" (timeline). Access via ESA archive, ESASky, Datalabs, IRSA; anonymous access for discovery and visualisation. CC BY-NC 3.0 IGO, DOI 10.57780/esa-d079c51, credit line given. Q1 overview arXiv:2503.15302. No embargo or non-member bar seen; full Terms and Conditions not read.


## Round 170 (22 Dec 2026): What do the Euclid DR1 papers say about survey area and about MER deblending of close pairs?

The ESA page https://www.cosmos.esa.int/web/euclid/dr1-papers lists 37 papers. I read the abstracts and text named below. The arXiv ids are as given on the ESA page (2611.* numbering) and I did not check them against arXiv itself. Anything I did not see is marked UNVERIFIED.

1. **DR1 overview (Aussel et al., arXiv:2611.16510).** The abstract gives 1975 deg2 (validated; the 1975.4 figure is the NISP-valid area in Table 3, while Tereno et al. below give about 1900 deg2 validated). Table 3 gives 2092.2 deg2 for VIS I_E coverage and 1975.4 deg2 with all three NISP bands valid. EWS-South is about 1600 deg2 and North about 500 deg2, so about 2100 deg2 in total.
2. **Surveys at DR1 (Tereno et al., arXiv:2611.17040).** The EWS is about 2100 deg2 in two regions, with about 1900 deg2 validated in higher-level processing. A weak-lensing DR1 paper (arXiv:2612.06413) also says about 1900 deg2. So the area depends on the definition, and I should state which one I use.
3. **MERge (Kuemmel et al., arXiv:2611.17832).** It gives no sky area in deg2 but counts 8,887 EWS tiles, about 7,803 of them with more than 80% coverage.
4. **MER details.** VIS and NIR are deblended independently (ASTErIsM-based) and the lists are merged. The Wide catalogue over-deblends and the Deep under-deblends, and the optimisation is deferred to DR2. FLUX_DETECTION_TOTAL is a Kron elliptical aperture flux in the detection band (VIS I_E or the NIR stack), independent of the PSF. A SPURIOUS_PROB threshold of 0.7 is suggested over 0.5. The 5 sigma depth comes from 2 arcsec apertures, with numbers only in figures. A Wide to Deep match within 0.3 arcsec holds for 84% of objects (96,704 of 114,810). The paper has no close-pair or minimum-separation analysis.
5. **Not read.** Multi-band photometry validation in COSMOS (Gasparetto et al., arXiv:2611.16825) and photometric masks (Odier et al., arXiv:2611.16602) were not read.
6. **Not found.** I found no dedicated DR1 paper on close pairs, blending or splitting below 1 arcsec, and I did not identify a photometric completeness paper (UNVERIFIED).

- LITERATURE_ROUND_170: Euclid DR1 papers. Overview arXiv:2611.16510 gives 1975 deg2 validated (Table 3: 2092.2 deg2 VIS, 1975.4 deg2 with three NISP bands); Tereno et al. 2611.17040 about 1900 deg2 validated of about 2100; MERge 2611.17832: Wide over-deblends, Deep under-deblends, 84% Wide-Deep match within 0.3 arcsec, no close-pair analysis. No DR1 close-pair completeness paper found. Ids as given by the ESA page.


## Round 171 (22 Dec 2026): How much of my close-pair signal could come from over-deblending of clumpy galaxies?

I used the text of arXiv abstracts and HTML pages only, and I list what I did not verify.

1. **MER over-deblending (Kuemmel et al., arXiv:2611.17832, Sect. 6.1).** The paper states "an over-deblending for the wide and an under-deblending for the deep survey data". In tile 102020534, 96,704 of 114,810 wide objects match a deep object within 0.3 arcsec. It gives no numbers for clumps or spiral arms, and DR2 will tune the deblending.
2. **Clump definition and fractions (Guo et al. 2015, Clumpy galaxies in CANDELS I, arXiv:1410.7398).** A clump is at least 8% of the galaxy rest-UV light, at a distance between 0.5 and 8 r_e. The clumpy fraction is about 60% for low mass, flat from z=3 to 0.5, about 40% for intermediate mass and about 15% for massive galaxies at z~0.5. Typical clump sizes are below 1 kpc. Their SExtractor clump finder "tends to over-deblend elongated galaxies" (so they apply a q>0.5 cut), and they assume n_c=2 clumps per clumpy galaxy.
3. **Secondary clumpy fractions.** Shibuya 2016 (secondary source, arXiv id not checked) gives 50-60% at z=1-3 and at most 30-40% at z~0.5. UVCANDELS (arXiv:2305.09021) gives a peak of about 65% at z=1-2 and about 40% at lower z. arXiv:2308.00041 gives 35% for low mass and 22% for the others at z=0.5-1.
4. **Not verified.** I did not verify clump-to-clump separations, Huertas-Company, or any Euclid clump paper. So I cannot say from these sources how often a clumpy galaxy would show up as a 0.3-2 arcsec pair in MER.

- LITERATURE_ROUND_171: Over-deblending and clump pairs. MERge (arXiv:2611.17832, Sect. 6.1) says wide over-deblends and deep under-deblends; no clump numbers. Guo+ 2015 (1410.7398): clumpy fraction about 60% low mass, 40% intermediate, 15% massive at z~0.5, clump finder over-deblends elongated galaxies. UVCANDELS 2305.09021 about 40% at lower z. Clump separations and Euclid clump papers not verified.


## Round 172 (22 Dec 2026): What angular scales and galaxy sizes at z~0.5-1.5 are relevant for a 0.3-2 arcsec pair window?

My notes for this round are short, and I only list the values I recorded. The arXiv id was not noted.

1. **Angular scale (Planck18, my calculation).** 6.29 kpc/arcsec at z=0.5, 8.24 at z=1 and 8.69 at z=1.5.
2. **Size-mass relation, late-type galaxies (van der Wel et al. 2014, Table 1, arXiv id not noted).** The intercept log A (kpc, at 5e10 Msun) is 0.78 at z=0.75 and 0.70 at z=1.25, with slope alpha = 0.22 and scatter sigma = 0.16-0.17 dex.
3. **Median sizes (same paper, Table 2).** For late-type galaxies at z=0.75 the median log Reff is 0.56 at 10^9.75 Msun, 0.64 at 10^10.25 and 0.75 at 10^10.75.
4. **Not extracted.** I did not extract the clump distances of Guo et al. 2018.

- LITERATURE_ROUND_172: Scales and sizes. Planck18 6.29, 8.24, 8.69 kpc/arcsec at z=0.5, 1, 1.5 (my calculation). van der Wel+ 2014 late-type log A 0.78 (z=0.75), 0.70 (z=1.25), alpha 0.22, sigma 0.16-0.17 dex; median log Reff at z=0.75 of 0.56, 0.64, 0.75 for 10^9.75, 10^10.25, 10^10.75 Msun. Guo+ 2018 clump distances not extracted; paper ids not noted.


## Round 173 (22 Dec 2026): What do the Euclid Q1 Sersic and morphology papers say about typical galaxy sizes and clumps?

I read the text of the pages named below, not the PDFs (they were not readable), and the last 12k characters of the first paper were not read. The Re statement in point 2 is corrected by round 174, and I give the corrected form. Anything I did not see is marked UNVERIFIED.

1. **Sample (Euclid Q1 VIII, Sersic fits, arXiv:2503.15309, A&A 711, A8).** The parent sample is I_E <= 24.5, mostly restricted to I_E < 23. There are 1,312,068 galaxies to I_E<23, and 774,837 with z<=1.3 after cuts. The fit-quality cut is 0.1a < Re < 20a. Poorly deblended objects in the halos of foreground sources were found and removed. 94.1% of I_E<23 sources have an effective diameter above 3 times the PSF FWHM. The paper does not mention clump fragmentation.
2. **Re peak (arXiv:2503.15309, corrected by round 174).** The Re distributions peak "around 1.0 arcsec", shifting smaller for fainter bins. Round 174 shows that this is a semi-major axis mode over all masses and redshifts at I_E<23, and not a median. It is not comparable to the z~1 median of 0.4-0.5 arcsec that I used in earlier rounds, so I must not use the 1.0 arcsec peak as the typical size of a z~1 galaxy. The text I read gives no fraction with Re > 0.5 or > 1 arcsec.
3. **Visual morphology catalogue (Euclid Q1, arXiv:2503.15310).** Selection is a segmentation area above 1200 px, or I_E < 20.5 with area above 200 px (195,716 galaxies). The dynamic catalogue uses an area above 700 px (380,111 galaxies, about 1.5% of Q1). 700 px "roughly corresponds to 1.5 arcsec in radius" at 0.1 arcsec per pixel.
4. **Clumps in the visual catalogue.** Clumps are one of the Galaxy-Zoo-style questions (accuracy 0.76 for all, 0.95 for high-confidence answers). I found no clump fraction and no discussion of shredding.
5. **Not verified.** I found no dedicated Q1 clump paper.

- LITERATURE_ROUND_173: Euclid Q1 sizes and clumps. arXiv:2503.15309: 1,312,068 galaxies at I_E<23, 94.1% larger than 3 PSF FWHM, Re mode "around 1.0 arcsec" which round 174 shows is a semi-major axis mode over all masses and redshifts, not comparable to the z~1 median 0.4-0.5 arcsec. arXiv:2503.15310: 195,716 and 380,111 galaxies, no clump fraction, no shredding discussion. No Q1 clump paper found; PDFs not readable.


## Round 174 (22 Dec 2026): What exactly is the Re peak at 1.0 arcsec in Euclid Q1 VIII (arXiv:2503.15309), and can I compare it to a z~1 median size?

I read the arXiv HTML text and the Fig. 1 caption only. I did not inspect the figure image or its axes.

1. **Text (Sect. 4).** "Re show distributions peaking around 1.0", with lower peaks and overall histograms shifting towards smaller Re for fainter magnitudes (arXiv:2503.15309).
2. **Fig. 1 caption.** The distributions of Re peak around 1.0", with lower values for fainter magnitudes. Pixel sizes and PSF FWHM are drawn as vertical dotted lines. The samples are I_E<21, 22 and 23.
3. **Unit and definition.** The unit is arcsec (the double-quote symbol in the paper). Re is the semi-major axis of the half-light ellipse, not circularised. The fit cleaning is 0.1a < Re < 20a, with a the isophotal semi-major axis.
4. **What this means.** The peak is the mode of a histogram over all masses and redshifts at I_E<23, in semi-major axis. It is not a median, and not a circularised size, so it cannot be set against a z~1 median of 0.4-0.5 arcsec. This corrects the reading in round 173.
5. **Only size fraction.** 94.1% of I_E<23 sources have an effective diameter above 3 times the PSF FWHM (0.16"). The paper gives no fraction above 0.5" or 1".
6. **Not verified.** The figure axis label, binning and log scale, the medians and the percentiles.

- LITERATURE_ROUND_174: Re peak in Euclid Q1 VIII (arXiv:2503.15309), Sect. 4 text and Fig. 1 caption. Peak "around 1.0" arcsec, semi-major axis, all masses and redshifts at I_E<21, 22, 23, lower for fainter bins; not a median and not comparable to a z~1 median of 0.4-0.5 arcsec. 94.1% of I_E<23 sources larger than 3 times the PSF FWHM; no fraction above 0.5" or 1". Axis, medians and percentiles not verified.


## Round 175 (22 Dec 2026): How do published catalogues assign a radio or X-ray counterpart when the beam is much larger than the optical pair, and what wording should my methods use?

I read the abstracts or HTML text named below, not the full PDF for all of them. The chance-match arithmetic is mine. Anything I did not see is marked UNVERIFIED.

1. **NWAY (Salvato et al. 2018, arXiv:1705.10711).** p_any is the probability that any candidate is the true counterpart. p_i is the relative probability of candidate i and sums to 1 per X-ray source. match_flag 2 marks a secondary with p_i/p_i,best > 0.5. The search radius is 2 arcmin (for 2RXS, 95% of sources have a 1-sigma error below 29 arcsec). Reliability is 94.8% (2RXS) and 97.4% (XMMSL2) against 4,524 known counterparts. Chance association is below 5% overall, and below 2% for p_any well above 0.5. A shifted-position test (6 arcmin in Dec) gives about 5% of random positions with p_any > 0.5 and p_i > 0.8. The AllWISE density is about 17,000-21,000 per deg2, far denser than my 80-100 per deg2. 16.6% of 2RXS and 6.8% of XMMSL2 sources have more than one candidate.
2. **eFEDS (Salvato et al. 2022, arXiv:2106.14520; this is eFEDS, not eRASS1).** NWAY plus ASTROMATCH gives a reliable counterpart for 24,774 of 27,369 Main sources (90.5%), and 2,514 Main sources have a second equally likely candidate. The p_any threshold, radius and false-match rate were not verified.
3. **eRASS1 (Salvato et al. 2025, arXiv:2509.02842, A&A 704, A344).** NWAY with trained priors, a 60 arcsec radius, and LS10, Gaia DR3 and CatWISE2020. The p_any threshold is chosen where completeness and purity cross (per tile, depending on DET_LIKE_0). Purity is 1 minus the completeness of a randomised catalogue. Multiple-counterpart cases are flagged, not merged. No treatment of multi-nucleus galaxies is stated. About half of the Gaia DR3 matches are probably chance.
4. **Pineau et al. 2017 (arXiv:1609.00818).** A chi-square acceptance ellipsoid with 2(n-1) degrees of freedom, with the expected spurious count from the ellipsoid volume. I did not verify a numeric false-match rate.
5. **eRO-ExTra (arXiv:2501.04208, via search snippet only).** p_any > 0.17 corresponds to chance coincidences below 5%. UNVERIFIED beyond the snippet.
6. **Not verified.** EMU or RACS optical-ID papers, and any NWAY run at 80-100 per deg2.
7. **Chance-match arithmetic (mine, per source).** At 90 per deg2 (6.9e-6 per arcsec2), a 15 arcsec radius (707 arcsec2) gives about 0.005 expected chance sources per radio position (0.5%). A 26 arcsec radius (2124 arcsec2) gives about 0.015 (1.5%). For the 15 arcsec RACS-low match (the script's default row, not the radius I chose; 5 arcsec is the positional-accuracy radius, with 10 and 15 arcsec shown as a bracket and for eRASS1), the chance count for the sample is 173.3, which I got by running scripts/chance_counterparts.py with its defaults (35302 pairs, RACS-low 90 per deg2), and it is a count for the whole sample, not a per-source estimate.
8. **Draft methods wording.** "The 15 arcsec radio beam and the 26 arcsec eRASS1 PSF are larger than the optical pair, so the radio or X-ray position cannot separate the two nuclei. I therefore assign the counterpart to the pair as a system. For each radio or X-ray source I take all optical sources within the positional-error ellipse (at most 60 arcsec), compute the Bayesian distance probability as in NWAY (Salvato et al. 2018), and report p_any. If the two nuclei are both candidates and the pair centroid lies within the error ellipse, I do not choose one nucleus. I merge them into a single counterpart at the flux-weighted centroid and record p_any for that merged object. I also quote the chance-match count from randomly shifted positions."

- LITERATURE_ROUND_175: Counterparts for large beams. NWAY (arXiv:1705.10711) p_any and p_i, reliability 94.8% and 97.4%, shifted-position test about 5%; eFEDS 90.5% reliable (2106.14520); eRASS1 with a 60 arcsec radius, purity from randomised catalogues, multiple counterparts flagged, no multi-nucleus treatment (2509.02842); Pineau 1609.00818 and eRO-ExTra 2501.04208 numbers UNVERIFIED. The 15 arcsec RACS-low chance count is 173.3 (scripts/chance_counterparts.py). Methods paragraph drafted in point 8.


## Round 176 (22 Dec 2026): How do published papers word a sample definition that was frozen before the search, and how do they report deviations?

My notes for this round are short. I list the three examples I recorded, and one I did not verify.

1. **Frozen rule with a held-out half (Cerati, OrbitSift, arXiv:2611.14330).** The rule was frozen, half of the data was held out, four criteria were fixed beforehand, and deviations are listed.
2. **Predefined criteria with a validation sample (Park et al., arXiv:2604.27511).** The criteria were predefined, a validation sample was used and not tuned on, and the result was 1 in 445.
3. **Thresholds set after inspection (Suazo et al., arXiv:2405.02927).** The thresholds are free parameters. The SNR>3.5 cut was set after inspecting about 5000 candidates, and the paper makes no trials statement. This is the pattern I should avoid or disclose.
4. **Not verified.** Rojas (arXiv:2503.15325) was not verified; listed as Euclid Collaboration, lead author Rojas as I recall it, UNVERIFIED.

- LITERATURE_ROUND_176: Sample-definition wording. Cerati OrbitSift (arXiv:2611.14330) froze the rule, held out half, fixed four criteria and listed deviations; Park et al. (2604.27511) predefined criteria, used an untuned validation sample, 1/445; Suazo et al. (2405.02927) set SNR>3.5 after inspecting about 5000 candidates, no trials statement. Rojas 2503.15325 not verified.


## Round 178 (22 Dec 2026): How do published close-pair studies estimate and remove chance pairs?

I read the pages named below. The Kartaltepe quotes came from a fetch-tool summary and were not checked against the raw page. Anything I did not see is marked UNVERIFIED.

1. **Randomised positions (Kartaltepe et al. 2007, arXiv:0705.2266, ApJS 172, 320; read via ar5iv, Sect. 3.3).** The position of each real galaxy was randomised while its redshift was kept, so the random samples have the observed redshift distribution.
2. **Correction by subtraction (same paper).** The pair fraction is "corrected for the expected random count", and Table 1 has a column "Total - Random". The observed to random ratio appears only in Fig. 1, as a diagnostic.
3. **Result (same paper).** 106,188 galaxies and 1749 pairs, with a pair fraction evolving as (1+z)^n with n = 3.1 +/- 0.1.
4. **Photo-z PDFs (Mundy et al. 2017, arXiv:1705.07986, MNRAS 470, 3507).** It follows Lopez-Sanjuan et al. 2014, with full photo-z PDFs and a pair PDF Z(z) = 2 P1 P2 / (P1 + P2). I saw no random catalogue in the first 100k characters, and Sect. 5 onwards was not read (UNVERIFIED).
5. **Lopez-Sanjuan 2015 itself.** Not read. Per Duncan et al. 2019 (arXiv:1903.12188), the method "directly accounts for random line-of-sight projections that are typically subtracted from pair-counts through Monte Carlo simulations". The same paper mentions "searching over random positions in the sky" as another approach.
6. **Not searched.** Duan et al. (Euclid or HSC) was not searched (UNVERIFIED).

- LITERATURE_ROUND_178: Chance pairs in published close-pair studies. Kartaltepe+ 2007 (arXiv:0705.2266): randomised positions with redshifts kept, subtraction of the random count, 106,188 galaxies, 1749 pairs, n=3.1+/-0.1 (via a summary, not checked raw). Mundy+ 2017 (1705.07986) uses photo-z PDFs, no random catalogue seen in the first 100k characters. Duncan+ 2019 (1903.12188) describes PDF methods versus Monte Carlo subtraction. Duan et al. not searched.


## Round 179 (22 Dec 2026): What do recent Euclid and spectroscopic dual-nucleus papers say about chance alignment and completeness?

My notes for this round are short, and the completeness reading in point 1 was settled later, in round 181 (see round_181_final.md); the candidate counts remain UNVERIFIED. Fabricius et al. was read through a summarising tool, so its numbers are second-hand (UNVERIFIED against the PDF).

1. **Fabricius et al. (arXiv:2511.02988, Euclid Q1 secondary nuclei in early-type galaxies).** Chance pairs are below 1% within 1 arcsec and about 3% at 2 arcsec per source. For completeness, a CNN injected-nucleus test (Sect. 5.3 of the paper; settled in round 181, edit dated 22 Dec 2026) gives about 50% at I_E=23 for separations above 0.2 arcsec. The App. A figure of about 60% is a different quantity, the MER-selection completeness. I do not quote the 60% as the CNN completeness.
2. **Mezcua et al. (arXiv:2604.13170, dual AGN).** 9 of 11,863, which is 0.1%, at 20-51 kpc. DESI fibre collisions leave 9-14% missing.
3. **Duan et al. (arXiv:2407.09472).** This is a JWST paper at 20-50 kpc. I found no HSC or Euclid paper by Duan et al. on this.

- LITERATURE_ROUND_179: Chance alignment and completeness. Fabricius+ 2511.02988: chance pairs below 1% within 1 arcsec, about 3% at 2 arcsec; CNN about 50% at I_E=23 above 0.2 arcsec (completeness settled by round 181, counts UNVERIFIED: Sect. 5.3 injection test, App. A is MER-selection completeness about 60%). Mezcua+ 2604.13170 dual AGN 9/11,863 at 20-51 kpc, 9-14% missing from DESI fibre collisions. Duan+ 2407.09472 is JWST 20-50 kpc.


## Round 180 (22 Dec 2026): What do Fabricius et al. (arXiv:2511.02988, Euclid Q1 secondary nuclei in early-type galaxies) give for selection, counts, completeness and chance alignment?

I read arxiv.org/html/2511.02988 through a summarising fetch tool, so every number is second-hand and not checked against the PDF (the PDF text layer could not be decoded). The completeness reading was settled by round 181; the counts 666, 648 and 639 remain UNVERIFIED.

1. **Selection (Sect. 3.1, 3.3).** There is no flux-ratio or separation limit, and candidates are chosen by visual inspection. The pre-cut is a MER segmentation area above 5500 px and a flux in a 1xFWHM aperture above 20 uJy (about 20.5 AB in VIS), which gives 90,502 detections. A Gaia DR3 (G<20) match within 5 arcsec rejects 83%, and requiring a Kron radius leaves 15,172. The area cut drops crowded, overlapping regions, and this is the only deblending-related handling. Residual-image masking with kappa-sigma clipping flags central offsets (Sect. 3.2).
2. **Table 1.** Columns are host ID, host RA/Dec/z, z type and source, candidate ID, RA/Dec, Kron radius (arcsec), separation from the host centre (arcsec) and I_E.
3. **Counts (Sect. 4, UNVERIFIED).** 4420 smooth or early-type hosts, and 504 hosts with at least one secondary (316 one, 86 two, 25 three, 18 more). The catalogue has 666 candidates (abstract and Sect. 4), 648 of them with host redshifts, and Fig. 9 shows 639 (z<0.4). These are probably three different subsets (UNVERIFIED). 44 lie below 2 kpc projected. There is no per-deg2 table and no count per arcsec bin. The area is 63.1 deg2, so 666/63.1 is about 10.6 per deg2 (my arithmetic). The authors expect over 10,000 within 10 kpc and about 2,000 within 2 kpc in DR1.
4. **Completeness (settled by round 181).** Sect. 5.3 holds a CNN injected-nucleus test at separations of 0.1-1.5 arcsec, with about 50% completeness at I_E=23 above 0.2 arcsec and a CNN test accuracy of 98.8%. App. A is the MER-selection completeness against redshift and mass, close to or above 60% for massive hosts at z<0.4. The earlier reading that no injection test exists was wrong. The 50% comes from the CNN injection test, not from injecting pairs into the MER catalogue.
5. **Chance alignment (Sect. 5.1).** From 10,000 random EDF-N positions, for the faintest bin the chance of a source within 1 arcsec is below 1% and within 2 arcsec about 3%. A boost up to about 7x occurs in rare cases (below 0.1%).
6. **Stars and lenses.** Stars are handled by the Gaia cut and the visual class. Over 120 bright lens candidates were seen (Sect. 3.3), and no contamination fraction is reported.
7. **Over-deblending.** Not discussed in anything I read, and the last part of the text is not verified.
8. **Use for me.** Their separations are mostly above 0.2 arcsec but the candidates are mainly kpc-scale. The chance-alignment numbers (1% at 1 arcsec, 3% at 2 arcsec, faint bin) are a usable order-of-magnitude check for my 0.3-2 arcsec window.

- LITERATURE_ROUND_180: Fabricius+ (arXiv:2511.02988), second-hand via a fetch summary. 666 candidates, 648 with redshifts, 639 in Fig. 9 (63.1 deg2, about 10.6 per deg2, my arithmetic); CNN injection test Sect. 5.3 about 50% at I_E=23 above 0.2 arcsec, App. A MER-selection completeness about 60% (settled by round 181); chance alignment below 1% at 1 arcsec and about 3% at 2 arcsec; no over-deblending discussion seen.


## Round 181 (22 Dec 2026): Which section of Fabricius et al. (arXiv:2511.02988) holds the completeness test, and what are the candidate counts?

This round settles the disagreement left by rounds 179 and 180. The text came through WebFetch summaries and was not checked verbatim against the PDF, so the numbers remain second-hand (UNVERIFIED against the PDF).

1. **Injection test (Sect. 5.3, not App. A).** An injected-nucleus CNN test exists, with separations of 0.1-1.5 arcsec across an I_E range. The completeness is about 50% at I_E=23 for separations above 0.2 arcsec.
2. **App. A.** This gives the completeness against redshift and mass, which "falls close to or above 60%". It is the MER-selection completeness and not the CNN completeness.
3. **Counts.** The abstract and Sect. 4 give 666 candidates in the catalogue, 648 of them with host redshifts, and the Fig. 9 caption gives 639 (z<0.4). These are probably different subsets (UNVERIFIED).
4. **Chance alignment (Sect. 5.1).** The chance of an object within 1 arcsec is below 1%, with a boost up to about 7 in rare cases (below 0.1%).
5. **Blending.** Only the Sect. 3.1 segmentation cut for crowded regions is mentioned. I found no over-deblending discussion.

- LITERATURE_ROUND_181: Fabricius+ (arXiv:2511.02988) via WebFetch summaries. CNN injection test in Sect. 5.3: about 50% at I_E=23 above 0.2 arcsec, separations 0.1-1.5 arcsec; App. A is MER-selection completeness near or above 60%. Counts 666 catalogue, 648 with redshifts, 639 in Fig. 9. Chance alignment below 1% within 1 arcsec. No over-deblending discussion. Settles rounds 179 and 180.


## Round 182 (22 Dec 2026): Which journals and preprint routes could take a single-author null-result paper on figure-eight collisions in Euclid DR1-Foundation, with what limits?

I read the official pages through a page reader where they opened and used search snippets where they did not, so several items below are UNVERIFIED. I did not repeat earlier rounds on arXiv endorsement.

1. **Research Notes of the AAS (https://journals.aas.org/research-notes/).** At most 1,500 words and one figure or one table, not both. A note is not peer reviewed, the editor moderates but does not edit, and null results are named as in scope. The page gives no decision time and says accepted notes appear online within days. At the time I read it the page said submissions are closed until January (reopening date UNVERIFIED). Rules on authors without an institution and on AI use were not on the page (UNVERIFIED).

2. **The Open Journal of Astrophysics (https://astro.theoj.org/for-authors and /about, read in a browser in round 183).** It is free for authors and readers. No length limit is stated. A managing editor screens the paper and an editor picks one or more referees, judging scientific quality, originality, relevance and comprehensibility. No time to decision is given. I found no rule against authors without an institution, and none on null results. The paper has to be in English, be my own original work, and not be published or under review elsewhere. The page says there is no blanket ban on AI, but its use has to be declared in the acknowledgments, an AI-based analysis needs an account of how it was validated, and hallucinated references lead to rejection. Data and code have no hard requirement. The final version must be on arXiv to be published, and I did not open the Ethics or style-file pages.

3. **A&A (https://www.aanda.org/for-authors/author-information/author-guide).** The site returned 403, so this rests on snippets. Letters have a strict 4-page main body under the policy from 2 April 2025, with 5 appendix pages mentioned. A 2016 editorial says the Research Note category was discontinued, so I think it is not available. Review model, decision time, affiliation and AI rules are UNVERIFIED. A Letter needs a clear novel result, which a null limit may not be.

4. **MNRAS Letters (https://academic.oup.com/mnras/pages/General_Instructions).** The first submission is up to 5 pages without title block, data availability, acknowledgements and references, and appendices count. The abstract is at most 200 words. Review is single-anonymous with usually two or more referees and an accelerated route for Letters. No typical decision time is stated. Revisions are due in 1 month (minor) or 2 months (moderate). The title page needs a full institutional address for every author, which may be a problem without an institution, so I would ask the editorial office. Null results are not mentioned, the test is novelty and significance. AI tools may not be authors and AI use has to be disclosed in the cover letter and in the methods or acknowledgements.

5. **arXiv (https://info.arxiv.org/help/endorsement.html).** A first submission or a new category needs endorsement. It is automatic with an institutional email and claimed papers, otherwise one established author in astro-ph has to endorse. I found no mandatory AI disclosure rule on an official page. News reports from 14 May 2026 (TechCrunch, CERN Courier) say authors are responsible for all content and that unchecked hallucinated content risks a one-year ban (UNVERIFIED, news only).

6. **Reading.** RNAAS fits a short null result best but is closed until January. arXiv needs an endorser or an institutional email with claimed papers. No page I read names Euclid Consortium membership as a requirement for authors using public DR1 data, and the data page only asks for credit and a citation (round 169).


## Round 183 (22 Dec 2026): What are the author rules of the Open Journal of Astrophysics (OJAp)?

I read the author and about pages of the journal. Both only render in a real browser, so the text is what I could get from them, and the linked ethics policy and style-file page were not opened. No arXiv id applies to this round, so each point names the page it comes from.

1. **Fees.** The journal is free for authors and readers. The author page says "entirely free of charge both to authors and to readers" (astro.theoj.org/for-authors), and the about page says the same (astro.theoj.org/about).
2. **Length.** Neither page states a page or word limit. Review articles are accepted if the board finds them useful (for-authors).
3. **Review model.** Conventional refereeing with an editorial board. The managing editor screens a submission, then an editor picks one or more referees. It is not open review. The criteria are quality, originality, relevance and comprehensibility. No time to decision is stated (for-authors).
4. **Unaffiliated authors.** Not mentioned, so I found no stated bar. The only rules are that authors must be on the author list, the work must be original and in English, and it must be suitable for the astro-ph section of the arXiv (for-authors).
5. **Null results.** No statement either way (for-authors).
6. **AI use.** There is no blanket ban. Use must be declared in the acknowledgments, and any AI-based calculation or analysis needs an account of how it was validated. Hallucinated references or leftover prompts in the text lead to rejection (for-authors).
7. **Data and code.** No hard requirement. The page only points to "Best Practices for Data Publication in the Astronomical Literature" (for-authors).
8. **arXiv first.** Strongly encouraged, with a CC-BY licence. Direct submission is possible, but the final version must be on the arXiv to be published (for-authors).
9. **Other conditions.** The journal does no copy-editing and refuses poorly written papers. The paper must not be published or under review elsewhere. A LaTeX style file is preferred for the final version (for-authors).
10. **Not reached.** The /submission and /policies pages returned 404 (UNVERIFIED whether they hold further rules).

- LITERATURE_ROUND_183: OJAp author rules from astro.theoj.org/for-authors and /about, read in a browser. Free for authors and readers; no length limit stated; standard refereeing; unaffiliated authors and null results not mentioned; AI use allowed if declared and validated; no data or code requirement; arXiv posting strongly encouraged. Ethics policy and style-file page not opened.


## Round 184 (22 Dec 2026): Is there newer literature on the Infinity galaxy and the Cosmic Owl?

I found very little since mid-2025. Web, Wikipedia and IOP searches turned up no simulation paper, no ALMA or MUSE paper and no new figure-eight object that cites either paper. The arXiv API query timed out, so that check stayed open, and round 185 partly closed it with INSPIRE (see round_185_final.md). Details come from search summaries and abstract pages, not from the full texts (UNVERIFIED where marked).

1. **Same system.** The Infinity galaxy and the Cosmic Owl are the same z=1.14 system in COSMOS, found independently by two teams. The Wikipedia page and the IOP abstract place both at that redshift and field. I did not compare coordinates myself.
2. **Follow-up on the Infinity galaxy (arXiv:2506.15619).** van Dokkum, Brammer, Jennings, Pasha and Baggen, "Further Evidence for a Direct-Collapse Origin of the Supermassive Black Hole at the Center of the Infinity Galaxy". v1 18 Jun 2025, v2 13 Aug 2025. Round 185 confirmed that this id is the follow-up and that 2506.15618 is the discovery paper. The journal reference "ApJL 990, L48" came from Wikipedia only and is UNVERIFIED, because the arXiv page says only "Accepted for publication in ApJ Letters".
3. **What the follow-up reports (arXiv:2506.15619).** JWST NIRSpec IFU shows a gas cloud between the two ringed nuclei, photoionized by an AGN-like source near its centre. The central black hole's velocity is within about 50 km/s of the gas, which fits formation inside the cloud. Both nuclei show broad H-alpha with FWHM about 3000 km/s, so both host active black holes, and the authors argue this makes recoil ejection unlikely. It is only slightly newer than the discovery paper, and only its v2 falls after mid-2025.
4. **Cosmic Owl (arXiv:2506.10058).** Li et al., "The Cosmic Owl: Twin Active Collisional Ring Galaxies with Starburst Merging Front at z=1.14". v1 11 Jun 2025, v2 19 Feb 2026. Journal: ApJ, DOI 10.3847/1538-4357/ae3c10 (round 185). A volume, page and date of "ApJ 999(1), 23 Feb 2026" appeared in one search result and is UNVERIFIED.
5. **What the Cosmic Owl paper reports (arXiv:2506.10058).** JWST grism spectra show AGN in both galaxies. A bipolar radio jet from one AGN reaches the merging front, where a starburst with extended nebular emission and a large cold gas reservoir sits. The abstract says the twin-ring structure needs numerical simulations. I did not read the last 6000 characters of the page.
6. **Ring expansion speed (arXiv:2506.10058).** One search summary gave about 225 km/s (UNVERIFIED).
7. **Collision time (arXiv:2506.10058).** One summary gave 50 Myr and another 38 Myr. I could not check the paper, and the two values stay unresolved.
8. **Related, not the same object.** A Euclid DR1 strong-lens catalogue paper, listed as arXiv:2611.15883, reportedly flags about 20 ring-like objects, all with a nearby companion, and suggests they are collisional rings similar to Arp 147 rather than lenses. I did not open it, so the id, the count and whether any is figure-eight shaped are UNVERIFIED.
9. **Direct-collapse context.** A 2026 reanalysis of UHZ1 at z=10.05 and a 2026 dynamical mass measurement of Abell 2744-QSO1 appeared in search results. I saw titles only, with no arXiv ids or findings (UNVERIFIED).
10. **Not found.** No JWST, ALMA or MUSE follow-up beyond arXiv:2506.15619, no simulation of collision-induced direct collapse aimed at this system (van Dokkum's team named such simulations as a next step in 2025), and no new figure-eight or "two nuclei plus a black hole between them" object. A search snippet on a NIRSpec IFU broad-line study is almost certainly arXiv:2506.15619 itself.
11. **Still open.** The ADS and Google Scholar citation lists for the two papers, which need a browser.

- LITERATURE_ROUND_184: Little new since mid-2025. Infinity galaxy follow-up is arXiv:2506.15619 (confirmed in round 185); Cosmic Owl is arXiv:2506.10058, ApJ, DOI 10.3847/1538-4357/ae3c10, v2 19 Feb 2026. Same z=1.14 system found by two teams. "ApJL 990, L48" unverified. Collision time 50 vs 38 Myr unresolved. No simulation, ALMA or MUSE paper found.


## Round 185 (22 Dec 2026): Which arXiv ids belong to the Infinity galaxy and Cosmic Owl papers, and who cites them?

I fetched the three arXiv abstract pages and the INSPIRE citation list. All three ids exist and match the descriptions below. Semantic Scholar returned HTTP 429, so I used INSPIRE. I read abstracts only, not the paper bodies.

1. **Discovery paper (arXiv:2506.15618).** van Dokkum, Brammer, Baggen, Keim, Natarajan and Pasha, "The Infinity Galaxy: a Candidate Direct-Collapse Supermassive Black Hole Between Two Massive, Ringed Nuclei" (the ApJ title uses the symbol). Submitted 18 Jun 2025, v1 only. The page says "ApJ Letters, in press", with no volume or pages.
2. **Abstract numbers (arXiv:2506.15618).** z=1.14. Two nuclei of about 10^11 Msun each. Projected separation 10 kpc. The black hole lies between the nuclei in position and in radial velocity. H-alpha equivalent widths of 400 to 2000 Angstrom in the F150W excess. The radio and X-ray luminosities are quasar-like (Keck, VLA, Chandra). The abstract gives no time since collision, no X-ray flux and no radio flux, so those must come from the paper body, which I did not read (UNVERIFIED).
3. **Follow-up (arXiv:2506.15619).** van Dokkum, Brammer, Jennings, Pasha and Baggen, "Further Evidence for a Direct-Collapse Origin of the Supermassive Black Hole at the Center of the Infinity Galaxy". v1 18 Jun 2025, v2 13 Aug 2025. The page says "Accepted for publication in ApJ Letters". NIRSpec IFU confirms a gas cloud between the nuclei, with radial velocity within about 50 km/s of the surrounding gas. Both nuclei show broad H-alpha with FWHM about 3000 km/s, which argues against recoil ejection.
4. **Journal reference for the follow-up.** The arXiv page shows no volume or page, so "ApJL 990, L48" stays UNVERIFIED.
5. **Cosmic Owl (arXiv:2506.10058).** Mingyu Li, Emonts, Cai, Tanaka, Mercier, Wu, Yu, Sun, Bian, Daddi, Fan, Lin, Lyu, Kartaltepe and Valentino (15 authors), "The Cosmic Owl: Twin Active Collisional Ring Galaxies with Starburst Merging Front at z=1.14". v1 11 Jun 2025, v2 19 Feb 2026. Accepted by ApJ, DOI 10.3847/1538-4357/ae3c10. The abstract's only number is z=1.14. It uses JWST, ALMA, VLA and COSMOS-3D grism data and reports a radio jet reaching the merging front. It gives no separation, collision age or flux.
6. **Same system.** arXiv:2506.15618 and arXiv:2506.10058 describe the same z=1.14 system, found by two teams.
7. **Citations of arXiv:2506.15618 (INSPIRE record 2936691, 7 citations as of 9 Feb 2026).**
   - arXiv:2506.15619, the follow-up above.
   - arXiv:2512.04166, "JWST Confirmation of a Runaway Supermassive Black Hole via its Supersonic Bow Shock" (Dec 2025). It probably concerns a different object, which I did not check (UNVERIFIED).
   - arXiv:2506.10058, the Cosmic Owl.
   - arXiv:2509.20453, "On the Fate of Little Red Dots".
   - arXiv:2507.22014, little red dots as discs accreting on supermassive stars.
   - arXiv:2603.24550, massive star clusters as birth places of intermediate-mass black holes (Mar 2026).
   - arXiv:2509.25325, "Direct Collapse Black Hole Candidates from Decaying Dark Matter".
8. **No dedicated follow-up.** No ALMA, MUSE, Chandra or simulation paper on this object shows up among the citations. The Cosmic Owl is the only ALMA and VLA study.
9. **Limits.** The INSPIRE count was current only to Feb 2026, so newer papers may be missing. I did not search for papers that mention the object without citing arXiv:2506.15618. Collision time, X-ray flux and radio flux remain unchecked, and the collision time of 50 vs 38 Myr from round 184 stays unresolved.

- LITERATURE_ROUND_185: Discovery paper arXiv:2506.15618 (z=1.14, two nuclei about 10^11 Msun, 10 kpc apart); follow-up arXiv:2506.15619 confirmed (v2 13 Aug 2025, ApJ Letters accepted, "ApJL 990, L48" unverified); Cosmic Owl arXiv:2506.10058 (ApJ, DOI 10.3847/1538-4357/ae3c10, v2 19 Feb 2026). Same system found by two teams. INSPIRE lists 7 citations to Feb 2026, none a dedicated ALMA, MUSE or simulation paper.


## Round 186 (22 Dec 2026): What are the Euclid Q1 field areas, depth and MER product, may Q1 area be added to DR1, and does EDF-S overlap the DR1 pilot patch?

This round combines my literature read of the Q1 overview paper with my own overlap geometry. The paper text came through a summarising reader and was not checked against the PDF, so every paper number is second-hand (UNVERIFIED). The geometry is my own and not a published statement.

1. **Field areas (arXiv 2503.15302, Table 1, UNVERIFIED).** EDF-N is 22.9 deg2 (centre RA 269.733, Dec -66.018), EDF-S is 28.1 deg2 (centre RA 61.241, Dec -48.423) and EDF-F is 12.1 deg2 (centre RA 52.932, Dec -28.088). The text calls the third field EDF-F and not "Fornax"; it is centred on the CDFS.
2. **Total.** The abstract gives 63.1 deg2 "of the Euclid Deep Fields (EDFs) to nominal wide-survey depth". This equals 22.9 + 28.1 + 12.1, so it is the sum of the three EDFs. LDN 1641 is a dark cloud and not an EDF, with "approximately 0.5 deg2"; the four together would be 63.6 (UNVERIFIED).
3. **The 53 deg2 figure.** A search snippet said the EDFs make up 53 deg2. I think this is the planned area (20 + 10 + 23 = 53), matching the "DR3-depth" areas of 20, 23 and 10 deg2 in the same table. I did not confirm that (UNVERIFIED).
4. **The 57.8 deg2 figure.** The 57.8 deg2 "masked in all four bands" appears in our project notes (docs/DECISIONS_NEEDED.md, STATUS.md 18/20 Dec) as the masked Q1 area. I did not find it in the paper text I read, so it stays unverified from the paper.
5. **Depth.** The overview says Q1 is at "nominal wide-survey depth". A snippet from the same paper says the single-visit depth equals one Reference Observation Sequence (ROS), "similar to the Euclid Wide Survey" (UNVERIFIED). I found no statement of 2 visits and none of "deeper" for the EDFs in Q1.
6. **Later depth.** By DR3 the EDFs become about 2 mag deeper than the wide survey, with 40 to 52 visits. LDN 1641 is about 1.5 mag deeper (68 exposures), but it is tiny and I would leave it out. I could not verify what a "visit" means for the DR1 wide tiles in terms of ROS count.
7. **MER product.** Q1 MER uses the same design as the wide survey: 32' x 32' tiles with 2' overlap, a master catalogue selected in I_E and in a combined Y+J+H stack. Q1 was processed with "early versions of the processing pipelines" (overview abstract page). I did not find a source saying the DR1 wide MER catalogue has identical columns or pipeline version, and I only checked the overview, not the MER release notes (Explanatory Supplement 15.2.3). Product identity is therefore unverified.
8. **Is the sum legitimate?** Depth matches in principle, so adding Q1 area to DR1 area is defensible for a count limit. It holds only if three conditions are met: the Q1 and DR1 areas do not overlap, the same detection and flag cuts work in both catalogues (needs a column check because of the older Q1 pipeline), and the completeness C is applied per sample.
9. **Overlap with the DR1 pilot patch.** The pilot list is ~/ih-runs/dr1_total/tiles.csv with 462 tiles (430 scored, 105 deg2 union, with the 134 deg2 bounding box and 107.3 deg2 as bounds and 120 deg2 the effective area with Q1; docs/STATUS.md 17 Dec), footprint RA 37.72-55.64, Dec -55.00 to -43.50, tile size taken as 0.5333 deg square. EDF-F (about 15 deg away in Dec) and EDF-N (Dec -66) do not overlap.
10. **EDF-S, circles of 10 deg2.** I modelled EDF-S as two tangent circles of 10 deg2 each (radius 1.78 deg) at centre RA 61.24, Dec -48.42, with cos(-48.4) = 0.663. If the long axis runs along RA, a distance test puts the nearest pilot tile (centre RA 55.635, Dec -49.50) about 0.08 deg (about 5 arcmin) outside the west circle, so there is no overlap. A naive RA-only test would suggest overlap, which is why I used distance. If the axis runs along Dec, the nearest tile is about 1.7 deg away.
11. **Caveat on the area.** Table 1 gives 28.1 deg2, which is larger than 2 x 10 deg2. At 28 deg2 the radius is about 2.1 deg and overlap with the corner tile at (55.64, -49.5) becomes likely. I did not find the orientation or the true shape. A check against the Q1 region map or mask would settle it.
12. **Any extra sky is new.** The scan list holds no tiles beyond RA 55.64, so any EDF-S sky beyond the pilot footprint would be new area anyway.
13. **Geometry numbers for the Q1 part of the count.** The Q1 part used all three deep fields (EDF-N, EDF-F, EDF-S) with 18 arcmin radius circles on a near-tangent grid (51 circles in EDF-N). The circle unions are 12.67, 6.38 and 7.05 deg2, which add up to 26.1 deg2 (docs/DECISIONS_NEEDED.md decision 3, STATUS.md 18/20 Dec).
14. **The 15 deg2.** I cannot reproduce it. It came from a weighting by judged pairs and neither the paper's per-field areas nor my circle unions support it. Q1 already includes EDF-S, only about 7 deg2 of it, so DR1 EDF-S data would be new area except for its Q1 part.
15. **Decision 3.** It proposes counting HEALPix mask pixels, which replaces both the 15 deg2 and the 26.1 deg2 with the actual cone area inside the footprint. I think that is the right number to use and not any of the paper totals.

- LITERATURE_ROUND_186: Q1 areas from arXiv 2503.15302 Table 1 via a summarising reader (UNVERIFIED): EDF-N 22.9, EDF-S 28.1, EDF-F 12.1, total 63.1 deg2 at nominal wide-survey depth (about one ROS); MER same design but early pipeline, product identity unverified. Summing with DR1 is defensible if there is no overlap, the cuts match and C is per sample. My own geometry: EDF-S circles of 10 deg2 stay about 0.08 deg clear of the pilot tiles, a larger real area could touch the corner tile, extra sky would be new. Q1 circle unions 12.67 + 6.38 + 7.05 = 26.1 deg2; the 15 deg2 cannot be reproduced; decision 3 proposes HEALPix mask counting.


## Round 187 (22 Dec 2026): How many stars (b) and spiral or ring galaxies (c) contaminate a 0.3-2 arcsec pair list in Euclid Q1, and which cuts remove them?

I found no published Euclid number for how many pairs closer than 2 arcsec contain a star, and no clean stellar contamination fraction at I_E 21-24. What exists is below. The Q1 MER paper (arXiv:2503.15305) I read as HTML text; the other Q1 papers I read only in part, so their numbers are second-hand (UNVERIFIED where marked).

1. **Q1 size (arXiv:2503.15305).** Q1 covers 63.1 deg2 of the Euclid Deep Fields and holds nearly 30 million objects.
2. **Star/galaxy separation (Sect. 7.4, arXiv:2503.15305).** It runs only on VIS-detected objects. The classifier is "heavily biased towards a high purity, and thus has a low completeness". POINT_LIKE_PROB therefore under-flags faint stars, and a faint star in a pair can easily stay unflagged. I would not use that flag as a veto.
3. **Gaia matching (Sect. 8.4, arXiv:2503.15305).** The match radius is 0.3 arcsec. Only 800 to 3000 matches per final catalogue, depending on Galactic latitude. Gaia thus identifies bright stars only (Euclid saturates near 8 mag; photometry validated at I_E < 19.5).
4. **Validation tile 102021017 (Sect. 9.6, arXiv:2503.15305).** 1104 objects have Gaia matches and 1070 have high point-like probability. Of these 1070, 744 have Gaia matches and 326 do not. So about 30 percent of confident point-like sources in this tile are faint stars or quasars that Gaia cannot confirm. This is one tile, not a catalogue-wide rate.
5. **Over-deblending (Sect. 4.3, arXiv:2503.15305).** The deblender can split spirals and bright-star surroundings. This is the (c) risk: knots in face-on spirals can appear as separate sources at 0.3-2 arcsec. No count is given.
6. **Spurious classifier (Sect. 8.2, arXiv:2503.15305).** It finds up to 90 percent of spurious sources at a 50 percent threshold, with 0.13 percent of real objects wrongly labelled. It is useful against diffraction spikes and halos.
7. **VIS/NIR blends (Sect. 4.4, arXiv:2503.15305).** Artificial side-by-side blends between VIS and NIR are flagged through PARENT_VISNIR.
8. **Gaia veto in the secondary-nuclei paper (arXiv:2511.02988).** Rejecting detections within 5 arcsec of any Gaia source removed 83 percent of 90 502 MER detections in that selection, and 15 172 sources remained after the Kron-radius requirement as well. The 83 percent mixes stars with a very generous radius, so it is not a stellar fraction.
9. **Point-like cut in the mergers/AGN paper (arXiv:2503.15317).** It uses MUMAX_MINUS_MAG > -2.6 to remove point-like sources.
10. **Star-probability cut in the AGN inpainting paper (arXiv:2503.15321).** It uses phz_star_prob_phz_class < 0.3. I saw this only in a search snippet (UNVERIFIED).
11. **Not verified.** (a) The catalogue-wide stellar fraction at I_E 21-24 and the fraction of MER sources flagged point-like; the Sect. 7.4 text I read gave neither (arXiv:2503.15305). (b) Any count of pairs under 2 arcsec with a star. (c) The Tucci et al. star/galaxy/QSO classification paper, cited by other Q1 papers; I did not retrieve its arXiv id. (d) Rates for ring galaxies with knots, hostless transients and satellite trails in Q1; I found none.
12. **What I would do for the pair list.** Use three vetoes: a Gaia match at 0.3 arcsec (cheap, bright stars only), PHZ_STAR_PROB with the 0.3 cut from arXiv:2503.15321, and the spurious flag from arXiv:2503.15305. For faint stars the only real defence is my own morphology check on the cutout, since the point-like flag is purity-biased. I should also run a 2 arcsec Gaia veto on one sample tile to measure my own pair-with-star rate.

- LITERATURE_ROUND_187: No published Euclid count of close pairs containing a star and no stellar fraction at I_E 21-24 found. Q1 MER paper (arXiv:2503.15305): point-like flag is purity-biased, Gaia (0.3 arcsec) covers bright stars only, tile 102021017 has 326 of 1070 point-like sources without Gaia match (about 30 percent), deblender can split spiral knots, spurious classifier finds up to 90 percent at 0.13 percent false labels. Cuts from arXiv:2511.02988 (83 percent Gaia 5 arcsec rejection, not a stellar fraction), arXiv:2503.15317 (MUMAX_MINUS_MAG > -2.6) and arXiv:2503.15321 (star prob < 0.3, UNVERIFIED). Plan: Gaia, PHZ_STAR_PROB and spurious vetoes plus own cutout check.


## Round 188 (22 Dec 2026): Which Euclid artefacts can fake close pairs, how does MER flag them, and which of those cuts do my pair scans apply?

I read the arXiv HTML of 2503.15305 (MER Q1, v5), 2503.15303 (VIS Q1, v2), 2503.15302 (Q1 overview) and 2611.17832 (DR1 MER, v3), plus the Q1 explanatory supplement pages. The Q1 AGN and LensMC cut lists come from search snippets only (UNVERIFIED against the full text).

1. **Spurious sources (arXiv:2503.15305, Sect. 8.2).** SPURIOUS_PROB comes from a random forest trained on 430,000 simulated sources, with 26 features: TPhot fluxes and S/N, the per-band FLAG_<band>, DET_QUALITY_FLAG and DEBLENDED_FLAG. The default is SPURIOUS_PROB above 0.5. On the test set that finds "up to 90%" of true spurious sources and mislabels 0.13% of real ones. A cut at 0.75 loses only 0.04% of real sources but finds only 80% of spurious ones.
2. **Spurious threshold in DR1 (arXiv:2611.17832, Sect. 2.7).** The model is still trained on pre-launch simulations and is optimised for WIDE processing. The science groups say 0.5 "seems too aggressive" and suggest 0.7 for setting SPURIOUS_FLAG.
3. **Spikes, saturation, blooming (arXiv:2503.15305, Sect. 8.3; arXiv:2611.17832, Sect. 2.8).** Gaia stars up to about 8th magnitude are drawn as a central circle, three rectangles for the diffraction spikes and one for VIS blooming. Their union is projected onto the mosaics. Objects inside the I_E mask, or inside any Y/J/H mask, are marked in DET_QUALITY_FLAG in two separate bits. Bits 1 to 4 of DET_QUALITY_FLAG = 0 also go into POINT_LIKE_FLAG (POINT_LIKE_PROB > 0.96).
4. **Masked area (arXiv:2611.17832, Sect. 2.8).** About 1 to 5% of EWS tiles, depending on Galactic latitude. For the multi-roll deep fields 2 to 10% (EDF-S) and 3 to 15% (EDF-N), which the authors call an upper limit because spikes often cancel. I found no Q1 number for the fraction of sources flagged.
5. **Quality cuts from other Q1 papers.** The Q1 AGN paper (arXiv:2503.15320) kept DET_QUALITY_FLAG in {0, 2, 512}, SPURIOUS_FLAG = 0 and band flags = 0. A LensMC paper (arXiv:2606.20829) kept {0, 1, 2, 512}. UNVERIFIED: snippets only, no section known. I did not recover the full bit table, and the meanings of 2 (blended) and 512 (extended-object area) come only from the AGN snippet.
6. **Cosmic rays and ghosts (arXiv:2503.15303).** LACosmic flags cosmic rays. About 1.6% of pixels are flagged in nominal images, with TPR 78.3%, FPR 0.03% and star false positives of 1.1% for I_E < 20. A quadrant with more than 5% flagged pixels gets CR_REGION, which handles the solar-flare X-ray pattern. Dichroic ghosts come from stars with I_E < 14, are offset a few hundred pixels, have attenuation of about 1e-6, and are not subtracted. Affected pixels go into the flag map by a flux threshold. I did not note the section numbers.
7. **Stacking (arXiv:2503.15305 and arXiv:2503.15302).** SWarp combines frames with weight maps, and bad pixels (CR, ghost flags) get zero weight. Q1 mosaics use four nominal plus two short exposures, 2422 s per pixel. Rejection is by flag and weight, not by median clipping. So the papers support removal of flagged pixels, but only where the flag catches them. Section numbers not noted.
8. **Satellite trails.** The VIS, MER and overview papers (arXiv:2503.15303, 2503.15305, 2503.15302) contain no mention of satellite trails, streaks or asteroids. I could not verify any trail masking or whether dithering removes them. I would treat them as unflagged residuals (UNVERIFIED, absence of evidence).
9. **Explanatory supplement.** MER chapter 9 only points back to the MER paper. Release notes 15.2.3.3 say NIR persistence streaks from NISP spectroscopy are masked insufficiently, and parts of them are detected as false positives in the final catalogue. It gives no numeric cut. The supplement's recommendations on flags are therefore not verified beyond this.
10. **Cuts my pair scans apply (scripts/scan_dr1.py, docs/STATUS.md, docs/TOTAL_FLUX_FULL_SET.md).** The catalogue step selects spurious_flag, det_quality_flag and deblended_flag for every source and stores them with each pair. With the default flux column flux_vis_psf the query applies no quality cut at all. Only with --flux-col flux_detection_total does it add vis_det=1 and spurious_flag=0, and the full-set run in TOTAL_FLUX_FULL_SET.md used that column. The binary spurious_flag is the 0.5 cut of the papers (arXiv:2611.17832, Sect. 2.7). I apply no spurious_prob threshold anywhere, because the probability is never queried, so I cannot reproduce the suggested 0.7 without a new query. det_quality_flag is not applied as a cut in the collect step, and the det_quality cut is off by default in train: --drop-dq-mask defaults to 0, and the "default" mask 1|4|8|128|256|1024 (close neighbours, saturated, near border, VIS and NIR bright-star masks, skipped by deblending) only acts if I pass it. That mask leaves bits 2 (blended) and 512 alone on purpose and tests only those six bits. The AGN paper's list keeps only the exact values 0, 2 and 512, so it also drops every source with any other bit set (for example 16 or 514), which my mask does not. --drop-spurious is also off by default. TOTAL_FLUX_FULL_SET.md counts star-mask pairs (bits 128 or 256) as a statistic, 4.7% of pairs above 3 uJy, and does not remove them. I have not checked from the logs which published numbers used --drop-spurious or --drop-dq-mask (UNVERIFIED), so I treat the quoted pair counts as having no det_quality cut.

- LITERATURE_ROUND_188: Euclid artefact flags (arXiv:2503.15305 Sect. 8.2-8.3, 2503.15303, 2611.17832 Sect. 2.7-2.8). SPURIOUS_PROB above 0.5 is the default, 0.75 loses 0.04% of real sources, DR1 groups suggest 0.7; bright-star masks go into DET_QUALITY_FLAG; AGN paper keeps {0, 2, 512} (snippet only); no satellite-trail text found. My scans apply spurious_flag = 0 and vis_det = 1 only with flux_detection_total, apply no spurious_prob threshold, and apply no det_quality_flag cut unless --drop-dq-mask is passed (off by default).


## Round 189 (22 Dec 2026): Which MER quality cuts do Euclid Q1 papers apply to galaxy samples, and which would I use for a figure-eight pair search?

I read the arXiv HTML versions of five Euclid Q1 papers. The PDFs would not parse, and the long HTML pages were only partly read, so some cuts may sit in text I did not see (UNVERIFIED for anything not listed below).

1. **2503.15317 (mergers and AGN), Sect. 2.1.** VIS_DET = 1; DET_QUALITY_FLAG < 4; SPURIOUS_FLAG = 0; MUMAX_MINUS_MAG > -2.6 (drops point-like sources); I_E from FLUX_DETECTION_TOTAL < 23.5 (formula garbled in the HTML, UNVERIFIED); PHZ_FLAGS, PHYS_PARAM_FLAGS and QUALITY_FLAG all 0; 0.5 <= z <= 2.0; M* > 10^9.8. No S/N cut.
2. **2503.15309 (Sersic fits), Sect. 2 and 5.1.** VIS_DET = 1; spurious_flags = 0; point_like_prob <= 0.1; I_E < 23 (the catalogue goes to 24.5), giving 1,312,068 galaxies; 0.05 < q < 1; 0.302 < n < 5.45; 0.1a < Re < 20a; phys_param_flags = 0. I found no DET_QUALITY_FLAG or S/N cut.
3. **2503.15321 (AGN inpainting), Sect. 4.1.** vis_det > 0; I_E < 22.5; det_quality_flag = 0 and flag_vis = 0; spurious_prob < 0.2; segmentation_area > 200; flux/error > 15, or segmentation_area > 1200 as an alternative. The point-like subset adds point_like_prob < 0.2 and phz_star_prob < 0.1.
4. **2511.02988 (secondary nuclei), Sect. 3.1 (Appendix A not read).** Segmentation area > 5500 pixels; flux in a 1xFWHM aperture > 20 uJy (about 20.5 AB); no Gaia DR3 source with G < 20 within 5 arcsec; a Kron radius requirement (wording cut off, UNVERIFIED). 90,502 sources remain after the first two cuts and 15,172 after the rest. I saw no flag cuts.
5. **2503.15325 (lens search), Sect. 2.4 (only partly seen).** I found only visual-inspection vote and score cuts and no MER flag cuts.
6. **Flag meanings from other Q1 papers, found via search and not checked at source (UNVERIFIED).** One AGN paper keeps DET_QUALITY_FLAG = 0, 2 or 512 (no problem, blended, inside an extended-object area) plus SPURIOUS_FLAG = 0. A LensMC paper keeps 0, 1, 2 or 512. A HIERO paper uses < 4. The DR1 MERge paper (2611.17832) reportedly says a SPURIOUS_PROB limit of 0.5 "seems too aggressive"; I could not confirm that wording and did not read its Sect. 2.7 and 2.9 (UNVERIFIED).
7. **What I would add for a pair search.**
   - DET_QUALITY_FLAG below 4 is the cheapest cut with precedent (2503.15317, Sect. 2.1). A close pair is exactly what the blended bit might mark, so I would instead allow {0, 1, 2, 512} as the LensMC paper does, and reject the rest. I still need to check what bits 1 and 2 hide.
   - SPURIOUS_PROB below 0.2 (2503.15321, Sect. 4.1), not the flag alone, given the doubt about the 0.5 limit.
   - VIS_DET = 1 always, since both members of a pair must be seen in VIS.
   - A point-like cut (point_like_prob <= 0.1 to 0.2, or MUMAX_MINUS_MAG > -2.6) removes stars and quasars, but it also removes compact real galaxies and AGN hosts. I would keep the point-like objects as a separate list and not drop them.
   - I_E below 23 as a conservative limit (2503.15309), or flux/error above 15 (2503.15321).
8. **Completeness cost.** No paper gives a completeness cost for any single cut. The only numbers I verified are sample counts (1,312,068 galaxies at I_E < 23 in 2503.15309; 15,172 of 90,502 left in 2511.02988), and those are not completeness. The cost has to be measured on my own scans, by counting how many known or visually confirmed pairs each candidate cut removes.

Not verified: the exact DET_QUALITY_FLAG bit definitions, the garbled magnitude formula in 2503.15317, and any DR1 recommendation.

- LITERATURE_ROUND_189: Five Euclid Q1 papers via arXiv HTML. DET_QUALITY_FLAG < 4 (2503.15317 Sect. 2.1), spurious_prob < 0.2 and flux/error > 15 (2503.15321 Sect. 4.1), VIS_DET = 1, I_E < 23 (2503.15309 Sect. 2), point-like cut at 0.1 to 0.2. For pairs I would allow {0, 1, 2, 512}, keep point-like as a separate list. No paper gives a completeness cost per cut, so I measure it on my own scans. DR1 MERge wording UNVERIFIED.


## Round 190 (22 Dec 2026): What do the quality cuts from the Euclid Q1 papers cost on my own total-flux scan?

This round is my own computation on my own total-flux DR1 scan, not a literature result. I took the quality cuts the Euclid Q1 papers use and counted how many of my pairs survive each one. Nothing here comes from a paper's numbers.

1. **Reproduction of the base set.** I read the 462 npz files in ~/ih-runs/dr1_total/npz. They hold 43,027 pairs, and every file has all 11 meta columns.
2. **Cuts that define the base.** I kept pairs with min(flux1, flux2) >= 3 uJy, max/min flux ratio <= 3, and separation 0.3-2 arcsec. Then I ran scan_dr1.dedup_rows. This gives 35,302 unique pairs, which matches the earlier number.
3. **Field names.** Columns 5 and 6 are spurious_flag for member 1 and member 2. Columns 7 and 8 are det_quality_flag for member 1 and member 2. Each cut below is applied to both members.
4. **Pairs kept per cut (of 35,302).** My own counts:
   - spurious_flag == 0: 35,302 (100%)
   - det_quality_flag in {0,1,2,512}: 31,649 (89.7%)
   - det_quality_flag < 4: 32,020 (90.7%)
   - det_quality_flag in {0,2,512}: 31,610 (89.5%)
   - DQ_DROP_DEFAULT (1421 = 1|4|8|128|256|1024), with (dq1|dq2)&1421 == 0: 32,355 (91.7%)
5. **The detection-quality cuts keep 89.5 to 91.7 %.** So they remove roughly 8 to 10.5 % of the base set, depending on which rule I choose.
6. **spurious_flag has no effect.** It is 0 on every pair, because the scan query already filters it. The cut keeps 100% by construction and does not show that the flag is harmless. Combining it with any detection-quality rule gives the same counts as that rule alone (31,649 / 32,020 / 31,610 / 32,355).
7. **Exact value versus bit mask.** I compare det_quality_flag as the exact stored value, except for the DQ_DROP_DEFAULT row, which is a bit test. So "in {0,1,2,512}" drops values such as 3 or 514. A bit-mask reading would keep more pairs, and I did not measure by how much.
8. **Loss per separation bin** (spurious_flag == 0 and dq in {0,1,2,512}):
   - 0.3-0.5 arcsec: 210 pairs, 174 kept, 17.1% lost
   - 0.5-1 arcsec: 3,713 pairs, 3,097 kept, 16.6% lost
   - 1-1.5 arcsec: 12,246 pairs, 10,984 kept, 10.3% lost
   - 1.5-2 arcsec: 19,133 pairs, 17,394 kept, 9.1% lost
9. **Reading of the bins.** The loss is clearly larger at small separation, about 17% below 1 arcsec against 9 to 10% above 1 arcsec. The innermost bin has only 210 pairs, so its 17.1% is a small-number figure. I only describe the pattern here and do not explain it.

**What I did not do**
10. I did not check which of the dropped pairs are real and which are artefacts. A cut that removes 17% of close pairs could be removing the genuine ones.
11. The dedup uses the repo's dedup_rows with equal logits, and the first row is kept on ties. So which duplicate survives is arbitrary, and a different tie rule could change which pair is kept, though not the count of unique pairs.
12. I applied only the cuts listed above, and only to this scan.

- LITERATURE_ROUND_190: My own computation on the total-flux DR1 scan, not literature. Base reproduced at 35,302 pairs from 43,027 rows (flux >= 3 uJy, ratio <= 3, 0.3-2 arcsec, dedup_rows). The detection-quality cuts keep 89.5 to 91.7 %; spurious_flag is 0 everywhere because the query already filters it. With exact-value matching the loss per bin is 17.1, 16.6, 10.3 and 9.1 % from 0.3 to 2 arcsec. Not checked: which dropped pairs are real; which duplicate survives dedup is arbitrary.


## Round 191 (22 Dec 2026): Do arXiv:2609.36096 and arXiv:2611.15883 give a count or rate of collisional ring galaxies in Euclid?

Both ids exist. I fetched the arxiv.org/abs pages and read the PDF text with pdftotext, so the quotes in points 1 to 9 are from the PDF text of the two papers. Numbers from the papers and my own arithmetic are kept apart below.

1. **Paper (arXiv:2609.36096).** "Comparing Active Anomaly Detection Frameworks: From Light Curves to Images", by Sreevarsha Sreejith and Robert C. Nichol (note the spelling Sreejith). Submitted 28 September 2026, astro-ph.IM, v1.
2. **Selection (arXiv:2609.36096).** A hybrid Protege-PineForest search of 10,000 Euclid images found 799 morphologically unusual objects.
3. **Rings overall (arXiv:2609.36096).** 214 were classified as ring-galaxy candidates in visual inspection, and 197 of them stayed convincing. 4 went to strong lenses and 5 rejected lens candidates were added, so the final sample is 202 visually classified ring galaxies. The 13 other initial candidates were rejected.
4. **Collisional rings (arXiv:2609.36096).** The paper says twelve objects were initially assigned to the collisional ring category, and after inspection seven objects were retained. So the 12 initial collisional rings were reduced to 7 retained.
5. **The 52 are not rings (arXiv:2609.36096).** The conclusion lists 202 ring galaxies, 7 collisional ring galaxies, 52 jellyfish-like systems and 270 merging or interacting systems. The 52 are jellyfish-like systems, not rings. The earlier note from round 166 mis-read this as 52 recovered ring systems, and that reading was wrong.
6. **Area and rates (arXiv:2609.36096).** The paper states that it is not aware of a dedicated ring-galaxy catalogue from Euclid Q1. Q1 covers 63.1 deg2 and DR1 about 1900 deg2 (validated area, as stated in that paper; the lens paper below uses about 2000 deg2). The paper scales only the jellyfish count (1500-1600 for DR1) and gives no per-deg2 rate for rings or collisional rings. Figure-eight systems do not appear in the lines I searched.
7. **Paper (arXiv:2611.15883).** "Euclid Data Release 1 (DR1). Euclid Lens Identification Pipeline and Scientific Exploration (ECLIPSE) A: Strong lens catalogue overview", Euclid Collaboration, first author N. E. P. Lines. v1 on 11 November 2026, v2 on 23 November 2026, astro-ph.GA.
8. **Lens numbers (arXiv:2611.15883).** The abstract gives 15,072 high-confidence candidates (6073 grade A plus 8999 grade B; 9010 further grade C are not in that total) over about 2000 deg2 (the lens paper's figure, against about 1900 deg2 validated in the ring paper).
9. **Ring-like objects (arXiv:2611.15883).** Appendix C says approximately 20 objects were flagged with ring-like morphologies and seemingly empty centres in all Euclid bands. It adds that all cases have a nearby companion galaxy and calls them more likely to be collisional ring systems. One DESI DR1 case (J175700.256+631344.17) has a companion at about 21 kpc in projection with matching redshift. The paper gives no per-deg2 rate.
10. **My own arithmetic, not from either paper.** 7 / 63.1 deg2 is about 0.11 per deg2. The 7 come from a subset of only 10,000 selected images, so this is a lower limit and not a rate. Likewise about 20 over about 2000 deg2 is roughly 0.01 per deg2, but the 20 are a by-product of a lens search and not a complete count, so I would not call it a rate either. The two figures differ by about a factor of ten and cannot be combined into one estimate.
11. **Other Euclid papers.** I found no other Euclid paper with a collisional ring count or rate. This was a web search only and is not exhaustive (UNVERIFIED as a negative result). I did not check Euclid merger papers such as arXiv:2503.15317 for ring counts.

- LITERATURE_ROUND_191: arXiv:2609.36096 (Sreejith and Nichol): 10,000-image subset, 202 rings, 12 initial collisional rings reduced to 7 retained, 52 jellyfish-like (not rings; round 166 mis-read it); no rate in the paper. arXiv:2611.15883 (Lines et al., ECLIPSE A): about 20 ring-like objects over about 2000 deg2, no rate. My arithmetic: 7/63.1 is about 0.11 per deg2 as a lower limit, about 20/2000 is roughly 0.01 per deg2, not a complete count. No other Euclid count found (search not exhaustive, UNVERIFIED).


## Round 192 (22 Dec 2026): How long does a collisional ring or figure-eight stay visible, and how common are head-on encounters?

I could answer the visibility time only partly, and I found no head-on fraction at all. Everything below comes from abstracts and search snippets, not full papers, so every number is second-hand (UNVERIFIED against the full text).

1. **Ring lifetime, hard bound.** Renaud et al. 2018, "Morphology and enhanced star formation in a Cartwheel-like ring galaxy" (arXiv:1709.02826): the abstract says the rings dissolve about 200 Myr after the collision. This is the one upper bound I could confirm, and it is for a single Cartwheel-like ring.
2. **Ring evolution in simulations.** Mapelli and Moore 2008 (title and arXiv id UNVERIFIED, found via snippets): the outer ring forms about 100-200 Myr after the collision, reaches about 70-90 kpc by about 0.5 Gyr, and fades into a giant low surface brightness galaxy after 0.5-1.0 Gyr.
3. **Cartwheel age estimates.** Hernquist and Weil 1993 give about 160 Myr, Higdon 1996 about 300 Myr, and Amram et al. 1998 above 200 Myr. A snippet gives a range of 150-400 Myr. Titles and arXiv ids not checked (UNVERIFIED).
4. **Origin of rings.** Elagali et al. 2018, "Ring Galaxies in the EAGLE Hydrodynamical Simulations" (arXiv:1807.08251): 83% of EAGLE rings come from interactions, and the other 17% are very long-lived bar rings (over 2 Gyr). The abstract gives no lifetime for the interaction rings.
5. **My inference, not a published number.** A clean ring seems visible for roughly 100-300 Myr after impact, with the thin bright phase shorter. A figure-eight observed at 38-50 Myr would then be in the early compact phase, and the visibility window is probably a few tens of Myr up to about 100 Myr.
6. **Rate evidence, local.** Collisional rings are about 0.01% of local galaxies (arXiv:2512.14874, the z=3.08 ring GS18660 paper; exact title not checked, UNVERIFIED).
7. **Rate evidence, redshift.** Lavery et al. 2004 (astro-ph/0405128) needed a merger rate scaling as (1+z)^m with m of at least 5.2 to match ring counts. Elagali et al. 2018 (arXiv:1807.08251) found a roughly constant ring formation rate with redshift. The literature disagrees, so a simple conversion from merger rate to ring rate is uncertain.
8. **Not reached.** I did not get Lynds and Toomre 1976 or Appleton and Struck-Marcell 1996, so I cannot quote a lifetime from them. The snippet for Renaud et al. 2018 on bulge-to-disk ratio (arXiv:1807.06598) cut off before any lifetime.
9. **No dedicated simulation.** I found none made for the Infinity galaxy or the Cosmic Owl. The Infinity paper (van Dokkum et al., arXiv:2506.15618) only cites Lynds and Toomre and the analog II Hz 4. Off-centre work by Mapelli and Mayer suggests that an impact parameter above zero gives arcs or offset rings (UNVERIFIED, snippet only).
10. **Head-on fraction.** I found no number for the fraction of massive-galaxy encounters at z~1 that are near head-on. I would have to build it from merger-tree orbit distributions, for example from Illustris or EAGLE.
11. **Verdict.** An estimate is feasible in principle: rate of figure-eights = merger rate times head-on fraction times visibility time, divided by a typical merger timescale. The visibility time is about 100 Myr give or take a factor of two (my inference). The head-on fraction is the missing input.

- LITERATURE_ROUND_192: Abstracts and snippets only. Renaud+ 2018 (arXiv:1709.02826): rings dissolve about 200 Myr after the collision. Mapelli and Moore 2008 (id UNVERIFIED): ring forms 100-200 Myr after impact, fades after 0.5-1.0 Gyr. Elagali+ 2018 (arXiv:1807.08251): 83% of EAGLE rings from interactions. Rings about 0.01% of local galaxies (arXiv:2512.14874). Lavery+ 2004 (astro-ph/0405128) needs m >= 5.2. No head-on fraction found. My inference: a figure-eight at 38-50 Myr is in the early compact phase, window probably a few tens to about 100 Myr.


## Round 193 (22 Dec 2026): How are pericentres of massive-galaxy encounters distributed, and what fraction of mergers is head-on enough for a ring?

I only read abstracts and ar5iv pages. The PDF fetches returned unreadable binary, so every number below is second-hand and marked UNVERIFIED against the PDF unless I say otherwise.

1. **Halo-level pericentres (Wetzel 2011, "On the Orbits of Infalling Satellite Halos", arXiv:1001.4792).** The median pericentre is 0.21 R_vir at z=0, and the distribution falls off roughly exponentially with almost nothing beyond 1 R_vir. Circularity peaks at 0.52 (eccentricity 0.85) at z=0. Satellite mass has no significant effect. Orbits get more radial with redshift: mean circularity drops by nearly 30% from z=0 to z=5, and the median pericentre falls to less than half of its z=0 value (UNVERIFIED). This is halo level, not galaxy level.
2. **No fraction below 0.1 R_vir in the paper.** I did not find one in Wetzel 2011 (arXiv:1001.4792). My own guess, not a paper number: with a median of 0.21 and a falling tail, 20 to 30% of orbits may lie below 0.1 R_vir, and more at z~1. Treat that as a guess.
3. **Mass-ratio trend (Jiang, Cole, Sawala and Frenk 2015, "Orbital parameters of infalling satellite haloes in the hierarchical LCDM model", arXiv:1409.1179).** Satellites with higher mass ratio (M_s/M_h 0.05 to 0.5) have more eccentric, radially biased orbits, and their circularity distribution peaks near 0.5. Mean V/V200 at infall for a 10^12 host is 1.22, 1.18 and 1.10 for the ratio bins 1e-4 to 5e-3, 5e-3 to 0.05 and 0.05 to 0.5 (UNVERIFIED). They give no pericentre fractions. This is the closest match to my 1:1 to 1:4 case, but only the qualitative trend is solid.
4. **Major mergers (Khochfar and Burkert 2006, "Orbital parameters of merging dark matter halos", astro-ph/0309611, A&A 445, 403).** For mergers up to 4:1, almost half of the encounters are nearly parabolic, and pericentre correlates tightly with circularity. I did not get a pericentre number from it (UNVERIFIED).
5. **Benson 2005 (astro-ph/0407428).** It covers radial and tangential velocity distributions and eccentricity. I got no pericentre numbers. Jiang+ 2015 (arXiv:1409.1179) says Benson saw a mass-ratio dependence but could not characterise it (UNVERIFIED).
6. **Units problem.** Wetzel 2011 (arXiv:1001.4792) and Jiang+ 2015 (arXiv:1409.1179) give pericentres in units of the host virial radius. My own guess is that 0.1 R_vir is about 25 to 30 kpc at z~1 for a 10^12.5 halo, which is far larger than the ring condition below. Dynamical friction and orbit decay between halo contact and galaxy contact will change the distribution, and none of the sources I read converts to galaxy impact parameters in kpc.
7. **Ring condition (Mapelli, D'Onghia and Moore 2008, "Merger and ring galaxy formation rates at z<=2", arXiv:0803.0545).** A collisional ring needs an intruder of at least 1:10 and a pericentre below about 15% of the disc radius, which is about 4 kpc. Their simulations give 57 ring galaxies between z=0.1 and 2, and the ring rate at z=0 is about ten times lower than at z~2. They give no absolute ratio of rings to mergers (UNVERIFIED).
8. **Other ring numbers, second-hand (UNVERIFIED).** EAGLE (arXiv:1807.08251): 83% of simulated rings have an interaction origin and 17% are long-lived. Lavery et al. 2004 (astro-ph/0405128) found 25 distant ring candidates in 162 HST fields, counts only. Few and Madore 1986 gave about 60% of observed rings as collisional, which I only have second-hand and without an arXiv id.
9. **Not found.** I found no head-on fraction for massive galaxies, and no Vitral paper or Illustris/TNG merger-orbit paper that gives one. I found no observed ring-per-merger fraction either.
10. **What this means for my estimate.** The ring condition is a pericentre below about 4 kpc, much stricter than the 10 kpc example I used before. I need a pericentre distribution in kpc, and the halo-orbit papers do not provide one. A rate estimate from the merger rate is therefore not possible yet.

- LITERATURE_ROUND_193: Wetzel 2011 (arXiv:1001.4792) halo median pericentre 0.21 R_vir at z=0, circularity peak 0.52; Jiang+ 2015 (arXiv:1409.1179) more radial for large mass ratios; Khochfar and Burkert 2006 (astro-ph/0309611) almost half of mergers up to 4:1 nearly parabolic; Mapelli+ 2008 (arXiv:0803.0545) ring needs intruder >= 1:10 and pericentre below about 15% of the disc radius (about 4 kpc), 57 rings for z=0.1 to 2, z=0 rate about ten times lower than z~2. No head-on fraction for massive galaxies found; the 20 to 30% below 0.1 R_vir and 0.1 R_vir about 25 to 30 kpc are my own guesses. A rate estimate from the merger rate is not possible yet.


## Round 194 (22 Dec 2026): Which service limits at IRSA and ESA apply to a full DR1 pair scan run as per-tile queries?

I could verify the query timeouts and a few ESA numbers from official pages. I could not verify row caps, rate limits, cutout limits or per-tile timings, and those are marked UNVERIFIED below.

1. **IRSA TAP, sync (verified).** A synchronous query "either completes or times out within 5 minutes." Source: https://irsa.ipac.caltech.edu/docs/program_interface/TAP.html
2. **IRSA TAP, async (verified).** "The timeout limit for asynchronous queries is 3 days." Same URL as point 1.
3. **IRSA row count (UNVERIFIED).** The TAP page gives no maximum row count and no default MAXREC. MAXREC only limits rows, and an overflow shows as QUERY_STATUS=OVERFLOW. I found no stated row cap.
4. **IRSA rate and retention (UNVERIFIED).** I found no rate or fair-use limit on the TAP page, and nothing on how long async results are kept.
5. **IRSA cutouts (UNVERIFIED).** I found no official page with cutout size, download size or request-rate limits. The one URL I tried (ontheflyUsage.html) returned 404.
6. **IRSA tile filter (verified as use, not as index).** The IRSA MER tutorial runs DR1 wide-survey queries with a `tileid` column, so a tile-id filter appears to work on IRSA. Source: https://caltech-ipac.github.io/irsa-tutorials/euclid-intro-mer-catalog
7. **IRSA tutorial timing (UNVERIFIED as a per-tile figure).** The same page says to use `async_job=True` "so that larger queries do not time out," and that the wide-survey query "takes about a minute." That was one query of unstated size, so I cannot read it as a per-tile time. I also did not check whether `tileid` is indexed or what the exact column list of the DR1 MER table is (UNVERIFIED).
8. **IRSA HEALPix (UNVERIFIED for DR1).** IRSA offers a HATS (HEALPix-partitioned) merged-objects set, described for Q1: https://caltech-ipac.github.io/irsa-tutorials/euclid-q1-hats-intro. I did not check whether a DR1 version exists.
9. **ESA row default (verified as a client default).** The astroquery guide says a cone search on mer_catalogue is capped at 50 rows by default, and `Euclid.ROW_LIMIT = -1` removes the cap. This is a client default, not necessarily a server cap, and the page gives no separate server row limits for anonymous and logged-in users (UNVERIFIED). Source: https://docs.astropy.org/projects/astroquery/en/latest/esa/euclid/euclid.html
10. **ESA sync and async advice.** The same guide recommends sync below 2,000 rows and async above.
11. **ESA timeout (verified).** "all the queries time out after 7200 seconds." Same URL as point 9.
12. **ESA result retention and quota (verified).** Anonymous results are deleted after 72 hours. Logged-in results stay until deleted, and the user area holds up to 10 GB of jobs for logged-in users. Same URL as point 9.
13. **ESA tiles and HEALPix (UNVERIFIED).** `tile_index` is a column in `q1.mosaic_product` and in SIA output, and cutout URLs take `tileindex=...`. I found no example that filters the ESA MER catalogue by tile or by HEALPix, and the guide does not mention HEALPix at all.
14. **ESA user guide.** The cosmos.esa.int/web/euclid user guide pages I tried were not reachable (euclid.esac.esa.int/dr/q1/doc gave 404), so I have no quotes from them.
15. **Not found anywhere.** Row caps, rate or fair-use limits at either archive, cutout limits, and typical per-tile query times reported by users. All UNVERIFIED.
16. **Plan.** Per-tile async queries filtered by `tileid` on IRSA fit within the stated timeouts. Before launching about 8,000 of them, I will test one tile first and measure the row count and the time.

- LITERATURE_ROUND_194: IRSA TAP sync 5 minutes, async 3 days, no row cap or rate limit stated; ESA anonymous results deleted after 72 h, 7200 s timeout, 50-row client default, 10 GB quota for logged-in users; IRSA tutorial uses a tileid column. Not verified: row caps, rate limits, cutout limits, per-tile timings, HEALPix on ESA. Next step is one test tile for row count and time before the full scan.


## Round 195 (22 Dec 2026): Would the Infinity galaxy show up in RACS and eRASS1?

This round checks the survey limits against the fluxes I have for the Infinity galaxy. The paper text was read in part, and the radio and X-ray fluxes of the galaxy are taken from the brief and not re-checked, so those inputs stay UNVERIFIED. My earlier notes said RACS would detect it. That has to be softened to "marginal in RACS-low".

1. **eRASS1 limit (Merloni et al. 2024, "The SRG/eROSITA all-sky survey: First X-ray catalogues and data release of the western Galactic hemisphere", arXiv 2401.17274).** The abstract gives a uniform flux limit at 50 % completeness of F(0.5-2 keV) > 5e-14 erg/s/cm2. I checked this in the abstract and in Sect. 5.4.
2. **eRASS1 details (same paper, Sect. 5.4).** The median over the hemisphere is about 5e-14 before and about 6e-14 after Galactic absorption correction, in 0.5-2 keV. The 50 % point is for an aperture holding 75 % of the PSF photons, with a Poisson threshold of 4e-6. The paper's energy conversion factors assume a power law of slope 2.0 and NH = 3e20 cm^-2 (Sect. 4.3.3).
3. **What I could not find (same paper).** I found no median flux limit in 0.2-2.3 keV and no per-sky-area table in the text. Fig. 11 (right panel) plots area against flux limit in 0.6-2.3 keV, and I could not read it. Any exact 0.2-2.3 keV limit is UNVERIFIED.
4. **Correction to the RACS citation.** Hale et al. 2021, "The Rapid ASKAP Continuum Survey Paper II: First Stokes I Source Catalogue Data Release", is arXiv 2109.00956. The id 2102.01446 in the brief is wrong, because that paper is on plasma physics.
5. **RACS-low (arXiv 2109.00956).** The survey is at 887.5 MHz with 25 arcsec common resolution, covers dec -80 to +30 and holds 2.1 million sources. The median rms is about 0.3 mJy/beam over the whole sky, about 200-250 uJy/beam south of dec -50 and 350-400 uJy/beam near dec 0. The source finder uses a 5 sigma threshold, so the 5 sigma limit is about 1.5 mJy. Completeness for point sources is 50 % at about 0.8 mJy and 95 % at about 2.9 mJy; both numbers come from the paper, and I could not reconcile 50 % completeness at 0.8 mJy with the 5 sigma limit of about 1.5 mJy (UNVERIFIED). The first-pass paper (McConnell et al. 2020, "The Rapid ASKAP Continuum Survey I: Design and first results", PASA 37, e048) quotes about 260 uJy/PSF.
6. **RACS-mid (Duchesne et al. 2024, arXiv 2311.12369; image paper arXiv 2306.07194).** The frequency is 1367.5 MHz and the median rms is about 200 uJy/PSF for secondary sources. I did not verify a 5 sigma value in the paper. The roughly 1.0 mJy is my own multiplication.
7. **RACS-high (arXiv 2501.04978).** The frequency is 1655.5 MHz and the median rms is 195 (+43/-32) uJy/PSF. The 5 sigma value of about 1 mJy is again my own multiplication.
8. **Radio result for the Infinity galaxy (inputs from van Dokkum et al. 2025, as given in the brief, not re-checked, UNVERIFIED).** The VLA flux is 1.5 mJy at 1.4 GHz. With a spectral index of -0.7 (my assumption) this scales to about 2 mJy at 887.5 MHz. That is above the 5 sigma limit of about 1.5 mJy but below the 95 % completeness of 2.9 mJy, so it is marginal in RACS-low and not a safe detection.
9. **RACS-mid and RACS-high.** At 1.4-1.6 GHz the flux stays near 1.5 mJy against an rms of about 0.2 mJy, so the detection is at about 7 sigma. Both surveys should see it, assuming the position is inside their coverage. I did not check the declination range or the exact position.
10. **LOFAR.** The 23.4 mJy at 144 MHz from the brief is far above any RACS limit, but LOFAR is not part of RACS, so it does not help here.
11. **X-ray result for the Infinity galaxy.** The Chandra 0.5-7 keV flux of 4.1e-14 erg/s/cm2 (from the brief, UNVERIFIED) converts with my own stdlib check for Gamma = 1.7. The factor is 0.680 for 0.2-2.3 keV, which gives 2.8e-14, and 0.427 for 0.5-2 keV, which gives 1.75e-14.
12. **Against eRASS1.** The 1.75e-14 in 0.5-2 keV is about a factor 2.9 below the 50 % completeness limit of 5e-14. A blind eRASS1 catalogue detection is therefore unlikely. It would need an unusually favourable low-noise region.
13. **Caveat on the conversion.** The check ignores absorption and eROSITA's own band-specific conversion, which assumes slope 2.0 and not 1.7. The exact eROSITA position and exposure are not checked.
14. **Wording to use from now on.** Notes that say RACS would detect the object must read "marginal in RACS-low, about 7 sigma in RACS-mid and RACS-high". The X-ray statement is "below the eRASS1 limit by about a factor 2.9".

```python
g=1.7; p=2-g
f=lambda a,b: b**p-a**p
print(f(0.2,2.3)/f(0.5,7))   # 0.680
print(f(0.5,2)/f(0.5,7))     # 0.427
```

- LITERATURE_ROUND_195: eRASS1 (Merloni+ arXiv 2401.17274) limit 5e-14 erg/s/cm2 in 0.5-2 keV at 50 % completeness. RACS-low is Hale+ 2021 arXiv 2109.00956 (2102.01446 is wrong), rms about 0.3 mJy, 5 sigma about 1.5 mJy, 95 % completeness 2.9 mJy; RACS-mid 2311.12369 and RACS-high 2501.04978 rms about 0.2 mJy. Infinity galaxy radio about 2 mJy is marginal in RACS-low and about 7 sigma in RACS-mid and RACS-high. X-ray 1.75e-14 (0.5-2 keV, factor 0.427, Gamma 1.7, my own check) is about 2.9 below eRASS1. Earlier "RACS would detect it" must be softened to "marginal in RACS-low". Fluxes of the galaxy UNVERIFIED.


## Round 196 (22 Dec 2026): Do the arXiv ids and first authors I cited from memory or from snippets match the papers?

I opened the arxiv.org/abs page of each id and read the title, first author and date from the page. Where the first author is the collaboration name, I could not confirm the lead author.

1. **All 16 ids exist and match the papers I meant.** The checks are listed in the points below, with the corrections first.
2. **RACS-mid (arXiv:2311.12369) and RACS-high (arXiv:2501.04978).** The first author of both is Duchesne, not Hale. The titles are "The Rapid ASKAP Continuum Survey V: cataloguing the sky at 1367.5 MHz and the second data release of RACS-mid" (21 Nov 2023) and "The Rapid ASKAP Continuum Survey (RACS) VI: The RACS-high 1655.5 MHz images and catalogue" (9 Jan 2025).
3. **RACS design paper.** arXiv:2012.00747, McConnell et al., "The Rapid ASKAP Continuum Survey I: Design and First Results" (1 Dec 2020). I found it by title search and opened its page.
4. **arXiv:2511.02970.** The first author is Magliocchetti. The title is "Euclid: Quick Data Release (Q1) - The connection between galaxy close encounters and radio activity", so the paper is about close encounters and radio activity.
5. **arXiv:2503.15317 and arXiv:2503.15325.** arXiv lists "Euclid Collaboration" as first author for both. I could not confirm La Marca or Rojas as lead authors from the pages. The title of 2503.15325 is "The Strong Lensing Discovery Engine B - Early strong lens candidates from visual inspection of high velocity dispersion galaxies".
6. **Euclid DR1 papers.** arXiv:2611.16510 "Euclid First Data Release 1 (DR1) - Data release overview" (12 Nov 2026), arXiv:2611.17040 "Euclid Data Release 1 (DR1): The Euclid surveys at DR1" (12 Nov 2026) and arXiv:2611.17832 "Euclid Data Release 1 (DR1): The MERge processing" (13 Nov 2026). All first author "Euclid Collaboration".
7. **Others, all OK.** arXiv:2401.17274 eRASS1 main paper (Merloni, 30 Jan 2024); arXiv:2109.00956 RACS-low catalogue, Paper II (Hale, 2 Sep 2021); arXiv:2509.02842 eRASS1 counterparts (Salvato, 2 Sep 2025); arXiv:1705.10711 NWAY (Salvato, 30 May 2017); arXiv:2511.02988 secondary nuclei in early-type galaxies (Fabricius, 4 Nov 2025); arXiv:2506.15618 The Infinity Galaxy (van Dokkum, 18 Jun 2025); arXiv:2506.15619 follow-up on a direct-collapse origin (van Dokkum, 18 Jun 2025); arXiv:2506.10058 The Cosmic Owl (Li, 11 Jun 2025).
8. **Not verified.** The individual lead authors behind the collaboration byline on arXiv:2503.15317, arXiv:2503.15325 and the three 2611 papers.

- LITERATURE_ROUND_196: Citation check of 16 ids, all exist. RACS-mid and RACS-high first author is Duchesne (not Hale); RACS design paper is 2012.00747 (McConnell); 2511.02970 is Magliocchetti, about close encounters and radio activity; 2503.15317 and 2503.15325 list Euclid Collaboration as first author (lead authors UNVERIFIED); the three DR1 papers 2611.16510, 2611.17040, 2611.17832 are OK.


## Round 197 (22 Dec 2026): What does the Euclid DR1 lens catalogue (arXiv:2611.15883) say about the ring-like objects with empty centres in Appendix C, and does any of it touch my patch or the figure-eight search?

I read the arXiv HTML version of the paper in full text form, not the PDF, so every number below is second-hand until someone checks it against the PDF (UNVERIFIED against the PDF).

1. **How many objects (App. C, first paragraph, arXiv:2611.15883).** Only an approximate number is given: "approximately 20 objects were flagged". They show ring-like morphologies with seemingly empty centres in all Euclid bands and in ground-based data. I found no exact count.
2. **No table (App. C, arXiv:2611.15883).** Names appear only in figure captions and in the text. I found no machine-readable list of the ring objects (UNVERIFIED that none exists elsewhere).
3. **Five named objects (Fig. C.1, Fig. C.2 and text of App. C, arXiv:2611.15883).** Fig. C.1 names J170734.355+555258.98, J171525.314+583731.15 and J094904.876+652707.32. Fig. C.2 and the text name J100937.880+724953.06 (the lens-modelling test) and J175700.256+631344.17.
4. **Position against my patch.** My patch is RA 37.7-55.6 and Dec -55 to -43.5. All five named objects sit at Dec +55 to +73, so none is inside it. Nothing in this appendix can be checked against my scan directly.
5. **Redshifts (App. C text, arXiv:2611.15883).** For J175700.256+631344.17 the DESI spectra give z=0.7718 for the ring and z=0.7732 for the companion, about 240 km/s apart. That fits a ring and companion at the same redshift.
6. **How they were found (App. C, arXiv:2611.15883).** The objects were flagged "during the Space Warps inspection phase", so this was a volunteer and visual step and not a network score cut. They were mostly graded as non-lenses (grade X). Follow-up checks excluded Euclid artefacts. The authors do not state a score threshold for them.
7. **The authors' reading (App. C, arXiv:2611.15883).** They read these as collisional rings, since every one has a nearby companion. They cite Arp 147 (Madore et al. 2009) as the comparison.
8. **Figure-eight, double ring, two nuclei.** None of those phrases occurs anywhere in the paper. The nearest topics are the 84 candidate double-source-plane lenses (abstract and summary) and a passing remark that an off-centre impact can displace a nucleus into the ring. Neither is the same thing as my figure-eight case.
9. **Ten-coordinate list (UNVERIFIED, probably unrelated).** Directly before the Fig. C.1 caption the HTML text holds a lettered list a-j of ten coordinates. I could not tie it to a caption. It sits just before Appendix C and is probably the Appendix B grade C figure, although that appendix says three objects. I would treat it as unrelated until someone looks at the PDF.
10. **My incidental look at that list.** This is not a positive control. Coverage is judged from the 0.40 deg query cone around each tile centre in tiles.csv, because the npz files hold no footprint. The base is 462 npz files with 43,027 stored pairs, 35,302 after the cuts and dedup_rows, which matches my earlier count.
    - J025740.734-494114.13 (RA 44.41973, Dec -49.68726) is covered. The nearest tile centre is 0.234 deg away, well inside the cone, and it lies in the cone of two tiles. The nearest pair in the 35,302 set is 159 arcsec away (pair separation 1.60 arcsec, fluxes 13.3 and 22.6). So there is no pair within 60 arcsec, and none within 10 arcsec.
    - J032906.375-434038.64 (RA 52.27656, Dec -43.67740) is outside my tiles. The nearest tile centre is 1.02 deg away and the nearest pair is 2425 arcsec away.
    - J032418.949-550556.29 (RA 51.07895, Dec -55.09897) is outside my tiles. The nearest tile centre is 0.599 deg away and the nearest pair is 1209 arcsec away. It also sits just beyond the Dec edge of the patch.
    - The npz files store only pairs that already passed flux >= 3, ratio <= 3 and separation 0.3-2 arcsec, so there are no any-flux rows. The count over all 43,027 stored rows within 10 arcsec is 0 for all three.
    - Only one of the three is covered, and one covered coordinate with nothing nearby says nothing about the list. A covered tile without a pair is expected for most positions.
11. **Lens counts (Abstract and Sect. 8, arXiv:2611.15883).** Grade A 6073, grade B 8999, grade C 9010, plus 2580 grade X non-lenses. The 15,072 high-confidence candidates over about 2000 deg^2 are A and B only (6073 + 8999 = 15,072). Grade C is not part of that figure. Of the candidates, 417 A, 161 B and 55 C were already published (App. D).
12. **Not verified.** The exact count of ring objects, any catalogue of them, the identity of the a-j list, and all of the above against the PDF.

- LITERATURE_ROUND_197: Euclid DR1 lens catalogue (arXiv:2611.15883), App. C, read from the HTML text. About 20 ring-like objects with empty centres, no exact count and no table, found in the Space Warps volunteer inspection step and mostly grade X; read by the authors as collisional rings. The five named objects are all at Dec +55 to +73, outside my patch; one has DESI z=0.7718 (ring) and 0.7732 (companion). No mention of figure-eight, double ring or two nuclei. The unlabelled ten-coordinate list is UNVERIFIED and probably unrelated; of three coordinates in my area one is covered by my scan with no pair within 60 arcsec (nearest 159 arcsec) and two are outside my tiles. Counts: A 6073, B 8999, C 9010, X 2580; 15,072 high-confidence (A+B only) over about 2000 deg^2.


## Round 198 (22 Dec 2026): Can NWAY match radio and X-ray catalogues (RACS, eRASS1) to our roughly 35,000 optical pair centroids?

This round checks whether NWAY is feasible for the counterpart matching. I read the README (https://github.com/JohannesBuchner/nway) and the docs sources (https://raw.githubusercontent.com/JohannesBuchner/nway/master/doc/matching.rst and https://raw.githubusercontent.com/JohannesBuchner/nway/master/doc/synopsis.rst). I did not open the paper itself (arXiv:1705.10711) this round (UNVERIFIED against the paper).

1. **Install.** The README says `pip install nway` (add `--user` without admin rights). The dependencies it lists are numpy, scipy, matplotlib, astropy, tqdm, joblib, healpy and pandas. healpy is the one most likely to cause trouble on the old Intel Mac. I did not try the install (UNVERIFIED). The licence is AGPLv3.
2. **Input format.** Each catalogue is a FITS file with the table in the second extension. The table needs a name, which becomes the column prefix, and a `SKYAREA` keyword in square degrees. Coordinates go in `RA` and `DEC` columns in degrees. The primary catalogue needs an `ID` column. The header helper is `python nway-write-header.py mycat.fits mytablename myskyarea`.
3. **Position error.** It is given per catalogue on the command line, in arcsec, either as `:colname` to read a column (for example `:pos_err`) or as a plain number for a fixed error (for example `0.1`). So per-source errors would work for RACS and eRASS1, and a fixed value would work for the optical centroids.
4. **Command line for two catalogues.** The doc example is `python ../nway.py COSMOS_XMM.fits :pos_err COSMOS_OPTICAL.fits 0.1 --out=example1.fits --radius 15 --prior-completeness 0.9`. The first catalogue is the primary. For us the X-ray or radio catalogue would likely be the primary and the optical one the counterpart.
5. **Priors.** They are optional. Without `--mag`, matching uses distance only. With a prior, the form is `--mag OPT:MAG auto --mag-radius 3.5` or `--mag OPT:MAG file.txt`. `--mag` can be repeated, and a colour would need its own column. There is also `--local-density CATALOGUE MAP` for a HEALPix density map.
6. **Output columns.** All input columns are kept, plus `dist_bayesfactor`, `dist_post`, `p_single`, `p_any`, `p_i` and `match_flag`. `match_flag` is 1 for the best match, 2 for near-equal secondaries and 0 for the rest. The docs suggest `--min-prob 0.1` on `p_i`, and calibrating the `p_any` cutoff with a fake catalogue and `nway-calibrate-cutoff.py`.
7. **Runtime example.** The doc example had a naive 1,007,283,192 pairs, reduced to 22,435 within 15 arcsec, and finished in under 20 seconds. Larger radii and denser catalogues get much slower.
8. **Tens of thousands of sources.** At a small radius this looks feasible, but that is my inference from the example and not a documented benchmark (UNVERIFIED).
9. **Memory.** It is not stated anywhere I read (UNVERIFIED).
10. **`--radius` unit.** synopsis.rst says degrees, while the example treats 15 as arcsec (UNVERIFIED). I would run `--help` before trusting either.
11. **`--acceptable-prob` default.** It is 0.5 in matching.rst and 0.005 in synopsis.rst (UNVERIFIED). I would check the code or `--help`.
12. **Catalogue details.** I have not checked whether RACS and eRASS1 give positional errors in arcsec, or whether the `SKYAREA` handling suits partial-sky catalogues (UNVERIFIED).

- LITERATURE_ROUND_198: NWAY (https://github.com/JohannesBuchner/nway) via README, matching.rst and synopsis.rst; paper arXiv:1705.10711 not opened. `pip install nway` (healpy untested on the Intel Mac); FITS second extension with `SKYAREA`, `RA`/`DEC` in degrees, `ID` column; position errors in arcsec per catalogue; example under 20 s for 22,435 pairs within 15 arcsec; output `p_any`, `p_i`, `match_flag`. Tens of thousands of sources feasible is my inference. Unverified: `--radius` unit, `--acceptable-prob` default (0.5 vs 0.005), `SKYAREA` for partial-sky catalogues, memory.


## Round 199 (22 Dec 2026): Is there a published kappa or repeat-grading number for one-person visual vetting of lens or pair candidates?

I found no published kappa and no published repeat-grading number for lens or pair vetting. Every number below is a context number and not a reliability figure. The text of the Euclid papers came from my reading, and the full text of Space Warps was not opened, so I mark what I could not check (UNVERIFIED).

1. **Euclid Q1 lens search (arXiv:2503.15324, "Euclid Quick Data Release (Q1): The Strong Lensing Discovery Engine A -- System overview and lens catalogue").** Experts used grades A, B, C and X, scored X=0, C=1, B=2, A or A+=3. I read that 61 experts made 80,009 annotations of 8,132 images, and that each image was retired after ten expert annotations. Grade A needs a mean score above 2.0 and Grade B above 1.5. The result was 250 A, 247 B and 585 C candidates. The paper reports no inter-grader agreement, no kappa, no time per candidate and no per-expert false-positive rate.
2. **Closest evidence in the same paper (arXiv:2503.15324).** Of 374 modelled candidates, 59 were judged not to be lenses, and only seven of those had been graded A. The 7 of 374 (about 2 %) is my own division of two numbers from the paper. It is not a rate the authors quote, and it is not a repeat-grading error rate.
3. **Space Warps (arXiv:1504.06148, "Space Warps: I. Crowd-sourcing the Discovery of Gravitational Lenses"; arXiv:1504.05587, "Space Warps II. New Gravitational Lens Candidates from the CFHTLS Discovered through Citizen Science").** Simulated lenses and empty fields were injected at random and gave volunteers instant feedback. The injection rate is deliberately far above the natural rate. The authors expected Stage 2 to be over 90 % complete and 30 % pure. I could not open the full text, so I have no per-volunteer true-positive or false-positive rate (UNVERIFIED).
4. **Galaxy Zoo Euclid (arXiv:2503.15310, "Euclid Quick Data Release (Q1): First visual morphology catalogue").** 9,976 volunteers gave 2.9 million annotations of 114,000 galaxies, with five annotations per galaxy for most. A 3,500-galaxy subset got 25 annotations each. Zoobot is "only 30% below the best possible classification accuracy". I found no kappa in the parts I read.
5. **SuGOHI IX (UNVERIFIED, search snippet only).** The snippet says the share of systems whose two grades differ by two or more points fell from 7 % to under 3 % after discussion, and that SuGOHI used a unanimity rule for Grade A. I did not open the paper, so I have no title or arXiv id I can stand behind, and I will not cite these figures as checked.
6. **Not found.** I found no candidates-per-hour figure, no single-grader false-negative rate against consensus, and no repeat-classification kappa.
7. **What I would cite.** (a) Euclid Q1 retires each image after ten graders (arXiv:2503.15324), so a single grader is not the published norm. (b) The 7 % to under 3 % two-point-disagreement figure from SuGOHI IX, only with the UNVERIFIED caveat. (c) Space Warps (arXiv:1504.06148) for the idea of injected positives and known negatives.
8. **How I frame my own kappa.** For the week-later pass I have to state my kappa as my own measurement of my own repeat grading, with the sample size and the gap between passes. It is a new number and not a literature value, and I should not compare it to any published kappa because I found none.

- LITERATURE_ROUND_199: No published kappa or repeat-grading number found for lens or pair vetting. Euclid Q1 (arXiv:2503.15324) retires each image after ten expert annotations and reports no agreement statistic; my 7 of 374 (about 2 %) is my own division. Space Warps (arXiv:1504.06148, 1504.05587) full text not opened; SuGOHI IX 7 % to under 3 % is from a search snippet only (UNVERIFIED). My kappa must be framed as my own measurement.


## Round 200 (22 Dec 2026): How good are the Euclid Q1 and DR1 photometric redshifts (PHZ) for judging whether two pair candidates are at the same redshift, z 0.5-1.5?

Both releases carry a PHZ catalogue for the MER objects, and I read the full text of both PHZ papers. Neither gives accuracy numbers split by redshift bin, so I found no z-binned accuracy for z 0.5-1.5. The numbers below are overall values from the papers, plus my own estimates that are marked as such.

1. **Q1 method and columns.** In "Euclid Quick Data Release (Q1). Photometric redshifts and physical properties of galaxies through the PHZ processing function" (Tucci et al., arXiv 2503.15306), Phosphoros template fitting gives the zPDF on [0,6] in steps of 0.01, and the zPDF median (PHZ_MEDIAN) is the default point estimate. NNPZ (nearest neighbour) gives the physical properties (PHZ_PP_MEDIAN_*, PHZ_PP_68_*).
2. **DR1 method.** In DR1, NNPZ also gives the redshifts for non-cosmological use ("Euclid Data Release 1 (DR1). The PHZ processing function for the physical properties of galaxies", arXiv 2611.16444). I did not see the exact column name phz_pp_median_redshift in the text (UNVERIFIED).
3. **PHZ_FLAGS (arXiv 2503.15306).** 0 = good for core science, 10 = NIR-only, 11 = missing bands, 12 = too faint.
4. **Q1 accuracy (arXiv 2503.15306).** An outlier means |dz|/(1+z) >= 0.15. Against about 72,000 spec-z, sigma_NMAD is 0.03 at I_E < 23 and 0.04-0.06 at I_E 23-24.5. Outliers are 10 % (north) and 12 % (south) at I_E < 23, rising to 16 % and 27 % at the faint end. The bias is 1-2 %. Outliers cluster at z_spec 0.5-0.8 with z_phot 0.2-0.3, which is the redshift range I care about. The Euclid requirement is sigma < 0.05(1+z) with outliers < 10 %. The spec-z sample is bright, so these numbers are optimistic.
5. **DR1 accuracy (arXiv 2611.16444).** For the EWS-like processing, sigma_NMAD is 0.021 (north) and 0.027 (south), with outliers of 3.7 % and 7.6 %. The paper puts Q1 at about 0.03, so DR1 has clearly fewer outliers. The spec-z sample is bright (Q_f = 4), and the paper itself says these values are mild underestimates for the full population. I found no table by z bin.
6. **Pair cut (my own estimate, not from a paper).** If each member has sigma of about 0.03(1+z) and the errors are independent, the pair difference has a sigma of about 0.042(1+z). A cut of |z1-z2| < 0.1(1+z) is then about 2.4 sigma. For two true companions I would expect to keep about 80-90 %, because a pair survives only if neither member is an outlier: 0.9 x 0.9 = 0.81 at the Q1 outlier rate, and about 0.85 for DR1 at 7.6 %. This is a guess (UNVERIFIED). A cut that uses the overlap of the two zPDFs should work better than one on the point values.
7. **Coverage (arXiv 2503.15306).** Q1 had 344 tiles with almost 30 million MER sources. 28 tiles (8 % of tiles, under 1 % of sources) were dropped from the PHZ products, and objects with no class are not processed. I found no PHZ coverage fraction, meaning the share of MER sources with PHZ_FLAGS = 0. It has to be counted in the archive (UNVERIFIED). The DR1 paper (arXiv 2611.16444) mentions nearly 880 million detected sources, but gives no PHZ coverage fraction either.
8. **What I would do.** Use a soft consistency cut with PHZ_FLAGS = 0, and keep pairs with a missing photo-z as a separate tier.

- LITERATURE_ROUND_200: Q1 PHZ (Tucci et al., arXiv 2503.15306): sigma_NMAD 0.03 at I_E < 23, outliers 10 % north and 12 % south, bright spec-z so optimistic. DR1 PHZ (arXiv 2611.16444): sigma_NMAD 0.021 and 0.027, outliers 3.7 % and 7.6 %, also optimistic. PHZ_FLAGS 0, 10, 11, 12. No z-binned accuracy and no PHZ coverage fraction found. Pair dz sigma about 0.042(1+z) and 80-90 % kept at |dz| < 0.1(1+z) are my own estimates.


## Round 201 (22 Dec 2026): What do DEBLENDED_FLAG and BLENDED_PROB mean in the Euclid MER catalogue?

I could confirm the column descriptions, but not the exact trigger, the BLENDED_PROB method or the fraction of all sources with the flag. The page fetcher truncated the long papers, so "not found" below means not seen, not absent.

1. **DEBLENDED_FLAG (DPDD card).** The Q1 MER final catalogue card (euclid.esac.esa.int/dr/q1/dpdd/merdpd/dpcards/mer_finalcatalog.html, first 100k characters only) describes it as "originally blended with another one" (integer).
2. **BLENDED_PROB (DPDD card, same page).** It is the probability that the source is blended with another source (float).
3. **Related columns (same card).** SEGMENTATION_AREA is the isophotal area above the analysis threshold, in pixels (SExtractor ISOAREA_IMAGE). DET_QUALITY_FLAG is described as detection-step flags that could indicate a possible corruption of MAG_STARGAL_SEP. The card text I read has no bit list.
4. **MER paper, Sect. 8.2 (arXiv:2503.15305).** DEBLENDED_FLAG is "a flag telling if the source comes from a blended parent". It is also an input feature of the spurious-source classifier.
5. **MER paper, Sects. 7.4 and 8.3 (arXiv:2503.15305).** POINT_LIKE_FLAG uses bits 1 to 4 of DET_QUALITY_FLAG (Sect. 7.4). The bright-star masks are marked in two separate bits (Sect. 8.3).
6. **Which stage (MER paper, Sects. 2 and 4.3).** The preliminary segmentation is refined by an optimal deblending algorithm. I did not see the body of Sect. 4.3.
7. **DR1 paper, Sect. 2.3 (arXiv:2611.17832).** Deblending runs independently in VIS and NIR, with two topometric clustering algorithms, and the two lists are then merged.
8. **My inference, UNVERIFIED.** If the flag is set when a source came from a blended parent in either band's list, one member of a close pair would almost always be flagged. That would explain why nearly every close pair has a flagged member. No paper I read says this.
9. **DR1 paper, Sect. 6.1 (arXiv:2611.17832).** The wide data show over-deblending and the deep data show under-deblending.
10. **Not verified.** The exact rule that sets DEBLENDED_FLAG and how BLENDED_PROB is computed. Neither name appears in the DR1 text I read. I also have no all-source fraction for DEBLENDED_FLAG=1.
11. **Next step.** Read the DPDD card beyond offset 100000 and the MER paper's Appendix A.3 via the PDF.

- LITERATURE_ROUND_201: DEBLENDED_FLAG is "originally blended with another one" and BLENDED_PROB the probability of blending (DPDD card, first 100k characters); MER paper Sect. 8.2 says the flag marks a source from a blended parent. DR1 Sect. 2.3 describes independent VIS and NIR deblending, merged afterwards; my reading that this explains the flagged close-pair members is UNVERIFIED. Trigger rule, BLENDED_PROB method and all-source fraction not seen.


## Round 202 (22 Dec 2026): What are the DET_QUALITY_FLAG bits, and what does the DR1 "40 %" for DEBLENDED_FLAG refer to?

I found the bit table in the MER Photometry Cookbook, not in the DPDD card or the Q1 paper. The fetcher reproduced it, so it is second-hand and not checked against a rendered page.

1. **Source.** euclid.esac.esa.int/dr/q1/dpdd/merdpd/merphotometrycookbook.html (Q1, DM 10.0.4). Bits are counted from 1, so value = 2^(bit-1).
2. **Bit 1, value 1.** Source contaminated by close neighbours or with bad pixels.
3. **Bit 2, value 2.** Source blended with another one; it must comply with PARENT_ID != -1.
4. **Bit 3, value 4.** Source saturated.
5. **Bit 4, value 8.** Source close to a border.
6. **Bit 8, value 128.** Source within the VIS bright star mask.
7. **Bit 9, value 256.** Source within the NIR bright star mask.
8. **Bit 10, value 512.** Source within an extended object area.
9. **Bit 11, value 1024.** Source skipped by the deblending algorithm due to large pixel size.
10. **Bits 5 to 7 (values 16, 32, 64).** Not listed. I cannot say whether they are unused or whether the fetcher dropped rows (UNVERIFIED).
11. **POINT_LIKE_FLAG (MER paper Sect. 7.4, arXiv:2503.15305).** It uses bits 1 to 4, so values 1, 2, 4 and 8. By the table a blended source (value 2) cannot be point-like by that flag. This is my inference, UNVERIFIED.
12. **Q1 AGN paper cut {0, 2, 512}.** Read through the table, this is none, blended and extended-object area. It keeps everything except contamination, saturation, border, bright-star masks and skipped deblending. The reading comes from a search summary; I did not open that paper (UNVERIFIED).
13. **Repo default mask 1421 (my own observation).** 1421 = 1|4|8|128|256|1024. It drops contaminated, saturated, border, both bright-star mask and skipped-deblending sources, but it does not drop blended (2) or extended-area (512) values.
14. **DR1 COSMOS paper, Sect. 5.3 (arXiv:2611.16825).** It says DEBLENDED_FLAG=1 is approximately 40 % in the deep catalogue for the spec-z matched case. So the 40 % applies to the spectroscopically matched sample, not to all sources. I read only characters 100000 to 200000 of the page and did not check what "spec-zz" exactly means.
15. **Not verified.** Whether bits 5 to 7 exist, whether the DPDD card has its own bit table, and whether DR1 changed the table.

- LITERATURE_ROUND_202: DET_QUALITY_FLAG bits from the MER Photometry Cookbook: 1 contaminated, 2 blended (PARENT_ID != -1), 4 saturated, 8 border, 128 VIS bright star mask, 256 NIR bright star mask, 512 extended area, 1024 skipped by deblending; bits 5 to 7 unlisted (UNVERIFIED). Q1 AGN cut {0, 2, 512} reads as none, blended, extended; repo mask 1421 keeps values 2 and 512 (my observation). DR1 COSMOS Sect. 5.3: DEBLENDED_FLAG=1 is about 40 % for the spec-z matched case only.


## Round 203 (22 Dec 2026): What does det_quality_flag look like on my own pairs, and what do exact-value and bit-mask quality rules cost?

This round is my own computation on my own total-flux DR1 scan, not a literature result. I looked at which det_quality_flag values my pairs carry and compared four ways of turning the flag into a cut. Nothing here comes from a paper's numbers.

1. **Base set.** I reproduced the 35,302 deduplicated pairs (flux >= 3 uJy, ratio <= 3, 0.3-2 arcsec, dedup_rows). That gives 70,604 pair members. A pair is kept only if both members pass, which I test on the OR of the two flags. The script is dqbm.py.
2. **Value 2 dominates.** 62,492 of the 70,604 members (88.5 %) carry det_quality_flag = 2, which is the blended bit alone. 86.3 % of the pairs are [2,2], so both members are blended.
3. **What that means.** Nearly every pair in my list consists of sources that came out of deblending a larger parent. This fits the DR1 note that the wide data are over-deblended. It also means the flag cannot separate real close pairs from fragments, because almost all of them carry it.
4. **What I did not measure.** I do not know whether fragment pairs dominate my list. The flag only says the sources were deblended, not whether the split was right.
5. **Other member values.**
   - 0 (none): 2,026 (2.9 %)
   - 514 (blended + extended): 1,494 (2.1 %)
   - 386 (blended + VIS star + NIR star): 1,494 (2.1 %)
   - 6 (blended + saturated): 572 (0.8 %)
   - 3 (contaminated + blended): 528 (0.7 %)
   - 258 (blended + NIR star): 419 (0.6 %)
   - 130 (blended + VIS star): 342 (0.5 %)
   - 7 (contaminated + blended + saturated): 247 (0.35 %)
   - 512 (extended): 121 (0.2 %)
   - Pairs of 514/514 are 2.0 % and pairs of 386/386 are 1.9 %.
6. **Pairs kept per rule (of 35,302).**
   - (a) exact values {0,1,2,512}: 31,649 (89.7 %)
   - (b) only bits 2 and 512 allowed (values 0, 2, 512, 514): 32,355 (91.7 %)
   - (c) drop bits 1, 4, 8, 128, 256, 1024 (mask 1421): 32,355 (91.7 %)
   - (d) drop bits 4, 8, 128, 256 only: 32,830 (93.0 %)
7. **Rules (b) and (c) are identical on my data.** No stored value carries any bit outside 1421, 2 and 512, so the two readings cannot differ here.
8. **Exact value against bit mask.** Rule (a) loses 706 more pairs than (c). Almost all of them have value 514, which is blended plus extended. The bit mask keeps it and exact matching drops it. Value 1 alone is allowed in (a) but not in (c), which is the small remainder.
9. **Loss per separation bin under (c).**
   - 0.3-0.5 arcsec: 210 pairs, 176 kept, 16.2 % lost
   - 0.5-1 arcsec: 3,713 pairs, 3,153 kept, 15.1 % lost
   - 1-1.5 arcsec: 12,246 pairs, 11,224 kept, 8.3 % lost
   - 1.5-2 arcsec: 19,133 pairs, 17,802 kept, 7.0 % lost
10. **Reading of the bins.** The loss is about twice as large below 1 arcsec as above it. The innermost bin has only 210 pairs, so its figure is a small-number one. I describe the pattern and do not explain it.

**What I did not do**
11. I did not check which dropped pairs are real and which are artefacts.
12. I did not test whether the pairs that are not blended differ in any other way from the blended ones.
13. I applied these rules only to this scan.

- LITERATURE_ROUND_203: My own computation on the total-flux DR1 scan, not literature. 88.5 % of all pair members carry value 2 (blended) and 86.3 % of pairs are [2,2], so nearly every pair consists of sources from deblending a larger parent; this fits the DR1 note that wide data are over-deblended, and the flag cannot separate real close pairs from fragments. Whether fragment pairs dominate is not measured. Exact-value rule (a) keeps 31,649 (89.7 %), the bit-mask rules (b) and (c) keep 32,355 (91.7 %) and are identical, rule (d) keeps 32,830 (93.0 %). Rule (a) loses 706 more pairs, almost all value 514. Loss per bin under (c): 16.2, 15.1, 8.3, 7.0 %.


## Round 204 (22 Dec 2026): Do rounds 201, 202 and 203 agree with each other and with rounds 190 and 196?

This round is my own check of my own earlier blocks, not a literature result. I compared the numbers and claims in rounds 201, 202 and 203 against each other and against rounds 190 and 196, and recomputed the percentages and sums by hand from the printed counts.

1. **Contradictions found: none.** No block needs a correction.
2. **Pair counts.** The base of 35,302 is the same in rounds 190 and 203. The kept counts 31,649, 32,355 and 32,830 agree where both rounds give them, and the 706 difference between 32,355 and 31,649 is right.
3. **Percentages.** 89.7, 91.7, 93.0 and 89.5 % all recompute from their counts.
4. **Bin losses.** The round 190 bins sum to 35,302 pairs and 31,649 kept. The round 203 bins sum to 35,302 and 32,355 kept. All eight loss percentages recompute.
5. **Q1/DR1 areas and chance counterpart counts.** None of these blocks contains them, so there was nothing to compare. Round 196 has no pair counts.
6. **Loose wording.** Round 201 guessed that one member of a close pair would be flagged. Round 203 finds both members blended in 86.3 % of pairs, which replaces that guess.
7. **Different measures.** Round 202's 40 % is DEBLENDED_FLAG in the DR1 COSMOS spec-z sample. Round 203's 88.5 % is bit 2 of det_quality_flag on my pairs. They are different columns and samples, so I should not quote them as one rate.
8. **Open reading.** Round 190 counts the Q1 AGN cut {0, 2, 512} as exact values (31,610). A bit-mask reading would also keep 514 and give 32,355. I did not open that paper.
9. **Citations.** arXiv:2503.15305 and arXiv:2611.16825 are cited in rounds 201 and 202 but were not in the round 196 id check.
10. **Small oddity.** Values 514 and 386 both show exactly 1,494 members in round 203. The surrounding numbers are consistent, so it may be chance, but I would look once.

**What I did not do**
11. I did not rerun dqbm.py or the scan, so this checks consistency, not the counts themselves.
12. I did not reopen any paper.

- LITERATURE_ROUND_204: My own consistency check of rounds 201 to 203 against 190 and 196; no contradiction found. Pair counts, percentages and bin losses agree and recompute. No Q1/DR1 areas or chance counterpart counts appear in these blocks. Loose points: 40 % (spec-z sample) and 88.5 % (bit 2) measure different things; exact versus bit-mask reading of the Q1 AGN cut is open; 2503.15305 and 2611.16825 were not in the round 196 id check; the identical 1,494 counts for 514 and 386 deserve one look.


## Round 205 (22 Dec 2026): Three loose points from round 204, checked

This round is my own check of my own earlier blocks, not a literature result. I read rounds 203 and 204, dq_bitmask.md and dqbm.py, and I opened the two arXiv abstract pages.

1. **The two 1,494 counts.** Round 203 shows value 514 and value 386 with exactly 1,494 members each. dq_bitmask.md carries the same two figures and nothing more. The script dqbm.py would print the raw counts, but I found no saved output of it . So I cannot say whether the match is chance or an error. The two values are different bit combinations (2+512 and 2+128+256), and nothing in the other numbers contradicts them. I did not rerun the scan.
2. **Citations, checked on the abstract pages.**
   - arXiv:2503.15305 is "Euclid Quick Data Release (Q1): From images to multiwavelength catalogues: the Euclid MERge Processing Function", first author E. Romelli (347 authors).
   - arXiv:2611.16825 is "Euclid Data Release 1 (DR1). Multi-band photometry validation on COSMOS extragalactic sources", first author T. Gasparetto (1,214 authors).
   - Round 203 itself contains no arXiv ids. The ids sit in rounds 201 and 202, where they are tied to the MER paper and the DR1 COSMOS paper. Both of those descriptions match the titles.
3. **40 % against 88.5 %.** The 40 % is the DEBLENDED_FLAG share in the DR1 COSMOS spec-z matched sample. The 88.5 % is bit 2 of det_quality_flag on my pair members.

**What I did not do**
4. This block did not rerun dqbm.py. I reran it afterwards, see the update below. The match is in the data, and I did not look into why.
5. I did not open the papers beyond the abstract pages, so I did not recheck the section numbers or the 40 % figure.

- Update: I reran the bit-mask count on the 35,302 pairs. Values 514 and 386 both really have 1,494 members (2.12 % each). The match is in the data and is not a typing slip. I did not look into why.

LITERATURE_ROUND_205: My own check, not literature. The identical 1,494 counts for values 514 and 386 is real: I reran the count and both values have 1,494 members (2.12 %); I did not look into why. The abstract pages confirm 2503.15305 as the Euclid Q1 MER paper (first author E. Romelli) and 2611.16825 as the Euclid DR1 COSMOS photometry validation paper (first author T. Gasparetto); round 203 does not cite them, rounds 201 and 202 do, correctly. The 40 % is DEBLENDED_FLAG in the spec-z sample and the 88.5 % is bit 2 of det_quality_flag on my pairs.


## Round 206 (22 Dec 2026): What is published on the fraction of collisions that make a collisional ring, and how long does the ring phase last?

I checked the ring-fraction and ring-lifetime claims in my notes against the sources. Earlier rounds had them second-hand.

1. **Appleton and Struck-Marcell via the NED review, now read directly (section 2.2, "Morphology of Ring Galaxies and Ring Galaxy Samples").** The page says only one in 5000 collisions would be expected to produce a ring. It quotes a ring space density of 5.4e-6 h^3 Mpc^-3, about 10^4 below ordinary disc galaxies, and a ring phase of "typically a few x 10^8 yr".
2. **Few and Madore 1986.** The NED text says they split 69 rings into O-type and P-type, drawing on a catalogue of 214 rings. I did not find the MNRAS paper itself, so its volume and page stay UNVERIFIED.
3. **Madore, Nelson and Petrillo 2009 (arXiv:0902.4629, abstract page opened).** 127 collisional rings, each with a plausible companion, DOI 10.1088/0067-0049/181/2/572. The abstract gives no frequency. It calls double or concentric rings rare and/or short-lived. The "1 in 1000" from round 1 stays UNVERIFIED.
4. **Lavery et al. 2004 (astro-ph/0405128, abstract page opened).** 25 candidates in 162 WFPC2 fields, z 0.1 to 1, (1+z)^m with m = 5.2 +/- 0.7, perhaps 7 to 8. Journal reference ApJ 612, 679 is now VERIFIED (round 1 had it as UNVERIFIED). The abstract states no local density.
5. **Lavery et al. 1996 (astro-ph/9606020, abstract page opened).** 7 candidates in the Tucana field. No ring gives under 1% chance without evolution, about 10% with (1+z)^4.5. ApJ Letters, volume and page not checked.
6. **My arithmetic, not from a paper.** If a ring is visible for 0.3 Gyr and the density is 5.4e-6 h^3 Mpc^-3, rings form at about 2e-5 per Mpc^3 per Gyr. Times 5000 gives roughly 0.1 collisions per Mpc^3 per Gyr, about one per galaxy per Gyr. That looks high, so I do not lean on these two together.
7. **Lifetimes in my notes.** Elagali et al. 2018 give about 700 Myr (star-formation count); the Infinity galaxy papers give 40 to 50 Myr. A rate limit needs a stated lifetime range.

**What I did not do**
8. I did not read the 1996 review, Few and Madore 1986, or the Lavery 2004 full text and found no published fraction of mergers that are collisional rings.
9. I found no ring fraction among mergers at z about 1.

- LITERATURE_ROUND_206: No published fraction of mergers that become rings turned up. The only figure is one in 5000 collisions with a ring phase of a few x 10^8 yr (Appleton and Struck-Marcell, read on the NED page); Lavery 2004 ApJ 612, 679 is now VERIFIED. Madore 2009 gives no frequency on its abstract page. Not checked: Few and Madore 1986 itself, the 1996 review, and any ring fraction among mergers at z about 1.


## Round 207 (22 Dec 2026): Do the numbers in my freeze proposal match the notes they come from?

This round is my own check of my own notes, not a literature result. I compared the proposal and the decisions note with rounds 190, 203, 206 and cut_costs.md.

1. **Quality-flag numbers match.** 32,355 kept means 2,947 lost, 8.3 %. Exact values keep 31,649, so 10.3 % lost. The bins, the 210 pairs, mask 1421, value 514, 88.5 % and 86.3 % all agree with round 203 and cut_costs.
2. **One number is wrong.** The proposal calls the marginalised 0.055 "11 % higher" than 0.049. The ratio is 1.127, so about 13 % higher. The 11 % in the decisions note is right, because there the shortcut is the low one (0.888).
3. **The two documents disagree.** The proposal freezes a bit mask (8.3 % lost). The decisions note, question 3, asks for the exact set {0,1,2,512}, with about 10 % lost and 17 % below 1 arcsec. Those are round 190 figures. Round 203 supersedes them, and under the mask the loss below 1 arcsec is about 15 to 16 %.
4. **Wording slip.** "The one cut with a measured cost" is not quite true: the spurious row shows 0 lost, but only because the query already filters it.
5. **Round 206 warning.** The 1-in-5000 collision figure and the ring lifetime of a few x 10^8 yr do not fit as a pair. I searched both documents for any head-on, collision or ring rate and found none, so nothing needs changing.
6. **Not in these sources.** The 0.299 arcsec edge, the references to rounds 188 and 202, the chance counts at 5, 10 and 15 arcsec, and the 3 uJy tuning remark cannot be checked from these five files.

**What I did not do**
7. I did not open rounds 188 or 202 so point 6 stays unchecked.
8. I did not edit the proposal or the decisions note.

- LITERATURE_ROUND_207: My own check, not literature. The quality-flag figures match rounds 190 and 203. Wrong: the marginalised limit is about 13 % higher than the fixed one, not 11 %. The proposal (bit mask, 8.3 % lost) and the decisions note (exact set, about 10 % lost) disagree. Neither uses a head-on or ring rate, so round 206's warning needs no change. Not checked: the 0.299 arcsec edge, rounds 188 and 202, the chance counts.


## Round 209 (22 Dec 2026): Where does 97.7 % blended come from, and does it conflict with 88.5 %?

This round is my own check of my own documents, not a literature result. I searched the docs and round notes only.

1. **Source of 97.7 %.** docs/TOTAL_FLUX_FLAGS.md: bit 2 is set on at least one member of 11,681 of 11,951 pairs. Both members carry it in 11,529 pairs (96.5 %).
2. **Population.** Total-flux pairs (flux_detection_total) from 131 tile files collected on 21 December, while the run was still adding files. It is a partial snapshot, not the pilot. The file does not state the flux cut or dedup; I did not confirm either.
3. **Source of 88.5 % and 86.3 %.** Round 203 and dq_bitmask.md: 35,302 deduplicated pairs (3 uJy, ratio 3, 0.3-2 arcsec) from 462 files, the full scan.
4. **Conflict?** No. They measure different things on different samples: 97.7 % is "either member has bit 2", 88.5 % is "member has value 2 exactly". The closest like-for-like pair is 96.5 % (both members, partial) against 86.3 % ([2,2], full). The rest of the gap is mostly values such as 514 and 386, which carry bit 2 but are not 2.
5. **The 10 to 19 % is not a quality-cut cost.** In RESULTS.md line 76 it is the marginalised limit (0.055 to 0.059) above the fixed 0.050. The quality-cut costs are 8.3 % (bit mask) and 10.3 % (exact values).
6. **Wording.** The docs should call 97.7 % a partial either-member count.

**What I did not do**
7. I did not edit any file.

- Update: I computed the either-member share on the full 35,302-pair scan. Bit 2 is set on at least one member of 97.0 % of pairs and on both members of 95.6 %. This agrees with the partial snapshot (97.7 % and 96.5 %), so the two numbers do not conflict. The 88.5 % counts members with exactly the value 2, which is a narrower measure than bit 2 set.

LITERATURE_ROUND_209: My own check, not literature. 97.7 % is the either-member bit 2 share in a partial snapshot of 11,951 total-flux pairs from 131 tiles. 88.5 % and 86.3 % come from the 35,302-pair full scan. Different measures, no conflict. The "10 to 19 %" is the marginalised limit against 0.050, not a quality-cut cost. On the full scan, bit 2 is set on at least one member of 97.0 % of pairs and on both members of 95.6 %. Not done: no file edited.


## Round 214 (22 Dec 2026): How do other surveys stop deblending fragments from inflating close-pair counts, and do any use a separation floor?

I checked the abstract pages and read the quoted passages in the full text.

1. **DEVILS (Fuentealba-Fuentes et al., arXiv:2504.06613, Sect. 3.1.1).** Companion counts within 50 arcsec show a "sharp deficit" at 2 arcsec, where two sources can no longer be deblended. Pairs are up-weighted by W = 1 / (1 - D_ang(2 arcsec, z)^2 / D_proj^2), with D_proj = 20 h^-1 kpc. The mean weight grows from 1.22 to 2.34 with redshift. This corrects lost pairs, the opposite direction to my concern.
2. **GAMA (Robotham et al., arXiv:1408.1476, Sect. 3.1).** Same idea with a 3 arcsec window. About 20% of the pair area inside 20 h^-1 kpc is lost by z = 0.3.
3. **Spurious pairs, the direction I need (Woods & Geller 2007, arXiv:astro-ph/0703729).** A visual estimate, with no counts, criteria or error given, that about 15% of SDSS minor pairs with projected separation under 50 kpc h^-1 were one poorly deblended galaxy, most often at small separation. Closest to my worry, but ground-based, minor pairs, low redshift.
4. **A separation floor (Mundy et al. 2017, arXiv:1705.07986).** A minimum of 5 kpc, "to minimise the influence of objects whose photometry has become blended" and to stop the host counting as its own companion; the paper says this is 0.7-1.5 arcsec. Doubling it to 10 kpc left the discrepancy in place.
5. **No match for the surveys I named.** I found no HSC, COSMOS2020 or COSMOS-Web pair paper that corrects for over-deblended fragments. Duan et al. (arXiv:2407.09472, JWST) is already cited in docs/LITERATURE.md from earlier rounds: a 20 kpc floor because clumps may look like pairs and consistent 5 kpc fractions, with no deblender-fragment correction that I know of. The 2.4 arcsec number I came across is not an HSC flag. It comes from arXiv:1710.00885 (Mandelbaum et al., shear calibration simulations), where a COSMOS GOOD_ZPHOT_SOURCE cut excludes pairs closer than 2.4 arcsec; a quality cut, not a fragment correction.

**What this means for me.** DEVILS (2 arcsec) and GAMA (3 arcsec) describe deblending, fibre and window limits that they correct for, not separation floors. Only Mundy et al. use a floor, a physical cut that works out to 0.7-1.5 arcsec. My window starts at 0.3 arcsec, and none of these papers measured fragment rates at VIS resolution.

**What I did not do**
6. I did not read DEVILS Appendix B or GAMA text past the first 100,000 characters.
7. I ran only two searches for HSC and JWST fragment tests.

- LITERATURE_ROUND_214: Fragments in other surveys' pair counts. DEVILS (2504.06613) and GAMA (1408.1476) correct for pairs lost below 2 and 3 arcsec, the opposite direction. Woods & Geller 2007 (astro-ph/0703729) give a visual estimate, without counts, that about 15% of SDSS minor pairs under 50 kpc h^-1 were one poorly deblended galaxy. DEVILS and GAMA limits are deblending, fibre and window effects, not floors. Mundy+ 2017 uses a 5 kpc floor. No HSC, COSMOS2020 or COSMOS-Web fragment correction found. Duan+ 2407.09472 is already in docs/LITERATURE.md (20 kpc clump floor, no fragment correction known); the 2.4 arcsec number is a COSMOS GOOD_ZPHOT_SOURCE cut in Mandelbaum+ 1710.00885, not an HSC flag.


## Round 215 (22 Dec 2026): What do Duan et al. (arXiv:2407.09472) and the HSC calibration paper (arXiv:1710.00885) really say about blended or close pairs?

I opened both abstract pages. For Duan I read the HTML text up to about 100,000 of 251,748 characters. For 1710.00885 I read the converted PDF text around the flag.

1. **Duan et al. 2025 (JWST, z 4.5-11.5).** The abstract says nothing on blending. Sect. 4.1.1 says clumpy galaxies "may appear as pairs" below 10 kpc and that 0.031 arcsec pixels are too coarse, hence the 20 kpc floor. Pair fractions stay consistent with a 5 kpc floor. Sect. 3.1: visual review removes under 5% of galaxies.
2. **Result for me.** Duan has a clump floor but no deblender-fragment correction. It is high redshift and 20-50 kpc, so it does not help at 0.3-2 arcsec.
3. **The 2.4 arcsec flag is not in an HSC shear catalogue.** 1710.00885 is Mandelbaum et al., shear calibration simulations built from HST COSMOS images. Its abstract mentions nearby galaxies and "unrecognized blends", about a 10% multiplicative bias.
4. **What the flag is.** The COSMOS GOOD_ZPHOT_SOURCE = 1 cut excludes pairs closer than 2.4 arcsec, and removes all pairs with both members above the detection limit at 0.9 arcsec. The paper lists poor ground-based deblending, photo-z failures or HST over-deblending as possible causes and does not decide.
5. **Result for me.** This is a side effect of one quality flag, not a measured fragment rate. It only shows that a cut can silently drop pairs at 0.9-2.4 arcsec.

**What I did not do**
6. I did not read the last 151,748 characters of Duan.
7. I did not search for a paper that measures fragment rates at space resolution.

- LITERATURE_ROUND_215: Duan+ 2407.09472 (first 100,000 characters): clumps may look like pairs below 10 kpc, 20 kpc floor, 5 kpc consistent, under 5% visual rejection; no fragment correction. The 2.4 arcsec flag is the COSMOS GOOD_ZPHOT_SOURCE cut in Mandelbaum+ 1710.00885, not an HSC shear flag; cause undecided, no fragment rate. Rest of Duan not read.


## Round 216 (22 Dec 2026): How did Woods & Geller measure the 15% poorly deblended share, and what does it imply for my 35,302 pairs?

I read the full text of astro-ph/0703729 (PDF, Sect. 2, sample selection). The passage is one short paragraph, so there is little to extract.

1. **How they measured it (a).** By visual inspection of all pair galaxies. They write that they "estimate" about 15% of minor pairs with projected separation under 50 kpc/h are one poorly deblended galaxy. No count of pairs under 50 kpc/h, no criteria, no error. The full sample is 1,204 galaxies in minor pairs (|dm_z| >= 2), SDSS DR5, m_z < 17.77, low redshift. The sub-sample behind the 15% is UNVERIFIED.
2. **Separation dependence (b).** Only qualitative: the problem is "most common" at small projected separation. No table or figure gives the fraction against separation.
3. **What it means for my pairs (c).** Applied naively, 15% of 35,302 is about 5,300 pairs. I do not treat this as a real lower bound. Their pairs are minor pairs of spectroscopic, nearby, extended galaxies. Mine have flux ratio <= 3 at 0.3-2 arcsec. SDSS seeing is about 1.4 arcsec and Euclid VIS about 0.16 arcsec, so what counts as a fragment differs completely. At best, it says a double-digit fragment share is plausible in a close-pair sample, and that it likely rises toward the smallest separations. That fits the pattern in round 190, where the quality-flag loss was larger below 1 arcsec, but I have not tested any link.
**What I did not do**
4. I only keyword-searched the other sections; I found no second mention.
5. I did not look for later papers that revisit the 15%.
6. I did not inspect my own pairs visually, so the fragment share in my sample remains unmeasured.

- LITERATURE_ROUND_216: Woods & Geller 2007 (astro-ph/0703729, Sect. 2) estimate by visual inspection that about 15% of SDSS minor pairs under 50 kpc/h are one poorly deblended galaxy, most common at small separation; no sample size, criteria or separation-binned numbers are given. For my 35,302 pairs this is only a loose reference (about 5,300 if applied naively), not a bound, since SDSS seeing (about 1.4 arcsec) and Euclid VIS (about 0.16 arcsec) differ. My own fragment share is unmeasured.


## Round 218 (22 Dec 2026): Is there new literature from Nov to Dec 2026 on the Infinity galaxy, the Cosmic Owl, double or collisional rings at z about 1, or new ring searches in Euclid, JWST or HSC?

I checked the arXiv API for 1 Nov to 22 Dec 2026 and web search, then opened the one hit on its abstract page. I read headings of LITERATURE.md first so I would not repeat rounds 184, 185, 191 and 197.

1. **Infinity galaxy and Cosmic Owl.** An arXiv query for "Infinity galaxy", "Cosmic Owl" and "ringed nuclei" in that window returned 0 entries. Web search gave only the known papers: arXiv:2506.15618, arXiv:2506.15619 and arXiv:2506.10058. Nothing new.
2. **Collisional rings, one hit.** arXiv:2612.30053 (Cooper et al., submitted 18 Dec 2026, verified on its abstract page) is "An Ultra Infrared-Luminous, Optically-Extended Galactic Ring Candidate at z=4.05". It is the submillimetre galaxy RUBIES-166691 in UDS with a clumpy outer ring that may be collisional, with only tentative kinematic support. It is a single object at z=4, not z about 1, not double-ringed, and the abstract gives no rate or number density. It does not mention the Infinity galaxy or the Cosmic Owl. It does not help my rate or limit.
3. **Ring galaxies with Euclid, JWST or HSC.** A second arXiv query (ring galaxies with Euclid, JWST or Hyper Suprime-Cam, same window) returned 0 entries. My two queries are narrow, so this is not proof that nothing exists.
4. **Euclid DR1 lens catalogue.** arXiv:2611.15883 appeared again in search. It is already covered in rounds 191 and 197, so I add nothing.

**What I did not do**
5. I did not read the full text of arXiv:2612.30053.
6. I did not search ADS or Google Scholar for papers that mention the objects without the exact phrases I queried.
7. I did not search conference abstracts or non-arXiv sources.

- LITERATURE_ROUND_218: Nothing new on the Infinity galaxy or the Cosmic Owl in Nov to Dec 2026, and no new ring or figure-eight search in Euclid, JWST or HSC found. The only hit, arXiv:2612.30053 (18 Dec 2026), is a single collisional-ring candidate at z=4.05 with no rate. Narrow queries only; full text not read.


## Round 219 (22 Dec 2026): How do rare-object searches word a Poisson 95 % upper limit when the completeness is uncertain?

This was a pass over abstract pages only. What the full texts do with completeness is UNVERIFIED. Rounds 159, 166 and 167 already cover rate papers and my own limit, so I looked only at the wording of null results.

1. **Ofek et al. (arXiv:astro-ph/0101230), FIRST lensed quasars.** The abstract gives a 95 % upper limit on the lensing fraction of 3.3e-4, "assuming 9100 quasars". The source redshift distribution is described as poorly known, so the limit is conditional on an assumed denominator. No completeness is stated.
2. **Sandoval et al. (arXiv:2312.02311), dual AGN in deep Chandra surveys.** The abstract gives a 4.8 % upper limit on the dual AGN fraction at 2.5 < z < 3.5. It names no confidence level and no completeness. A search snippet said the text uses Gehrels (1986) limits, which I did not check (UNVERIFIED).
3. **Pacucci et al. (arXiv:2206.01217), 22 Chandra quasars at z above 5.8.** The abstract excludes multiple images at 95 % only inside windows: separation above 1 arcsec with count ratio above 0.4, and down to 0.7 arcsec with ratio above 0.7. The window shrinks where detection is weak. This is the closest match to my wording.
4. **Reading.** None gives a per-deg2 limit with a completeness range. Two give a bare number and one ties it to a window. My plan to quote 0.050 and 0.055 per deg2 with the window and the 0.3 to 0.8 bracket is more explicit than these.

**What I did not do**
5. I opened no full text, so I do not know how any of them treats uncertain completeness in the calculation.
6. I found no wide-survey paper that quotes N_up/(A x C) with an uncertain C, so that form is not confirmed by this search.
7. I edited nothing in the repo and ran no code.

- LITERATURE_ROUND_219: Null-result wording, abstracts only. Ofek+ (astro-ph/0101230): 95 % limit 3.3e-4 "assuming 9100 quasars", no completeness. Sandoval+ (2312.02311): 4.8 % limit, no confidence level or completeness in the abstract (Gehrels use UNVERIFIED). Pacucci+ (2206.01217): 95 % exclusion only above 1 arcsec at ratio above 0.4, and 0.7 arcsec at ratio above 0.7. No paper found with a per-deg2 limit and uncertain completeness; full texts unread.


## Round 220 (22 Dec 2026): Which statistics papers give an upper limit when the efficiency is uncertain, and what do they do with a flat prior on completeness?

I checked abstract pages only (arXiv, INSPIRE). Round 168 already quoted Conrad et al. and Stenson, so I did not repeat them beyond what is new here. Full texts are UNVERIFIED.

1. **Cousins and Highland 1992 (NIM A320, 331-335; no arXiv id; abstract seen on INSPIRE).** The abstract says it adds the uncertainty of the experimental sensitivity into an upper limit on a branching ratio. It gives a simple correction for zero events and no background, and a simple solution when the background is known well. I have not read the paper.
2. **What I take that method to do for a flat prior on C (my reading of the abstract, UNVERIFIED).** One construction is to average the Poisson chance of seeing zero events over C and set the limit where that average falls to 0.05. For a flat C between 0.3 and 0.8 this solves (exp(-0.3x) - exp(-0.8x)) / (0.5x) = 0.05, which by hand gives x of about 6.1, so about 0.051 per deg2 at 120 deg2. That is not what my repo does for 0.0552. The repo uses a flat prior on the rate, averages the marginal likelihood over a flat C between 0.3 and 0.8, and takes the 95 % cumulative point, which gives x_up = 6.62 and 0.0552 per deg2. Both lie between the limits for C = 0.8 and C = 0.3, not at the one for the mean. What the Cousins-Highland paper's own recipe is, I have not checked (UNVERIFIED).
3. **Conrad et al. 2003 (arXiv:hep-ex/0202013, Phys. Rev. D 67, 012002; abstract page opened).** It integrates over a density describing the uncertainty, including signal efficiency, and does this inside Feldman-Cousins intervals, with coverage tests. For a flat density the same averaging would go into the belt construction. The abstract does not say which densities it uses (UNVERIFIED).
4. **Stenson (arXiv:physics/0605236, abstract opened).** It says Convery's method for folding in a multiplicative uncertainty uses approximations that need not hold, and derives a more exact solution. Round 168 says it uses a truncated Gaussian, so a flat prior is not covered.

**What I did not do**
5. I read no full text, so I cannot say how any of them treats a flat bracket or a bound at C = 1.
6. I computed no number.
7. I edited nothing in the repo.

- LITERATURE_ROUND_220: Efficiency-uncertainty limits, abstracts only. Cousins-Highland 1992 (NIM A320, 331; INSPIRE): adds sensitivity uncertainty to an upper limit. Conrad+ (hep-ex/0202013): integrates efficiency uncertainty inside Feldman-Cousins. Stenson (physics/0605236): more exact than Convery. For flat C, averaging the zero-event chance over C gives about 0.051 per deg2 (hand estimate), while my repo's 0.0552 (x_up 6.62) integrates the marginal likelihood to 95 %; the paper's own recipe is UNVERIFIED. I found none quoting N_up/(A*C) in wide-survey searches.


## Round 223 (22 Dec 2026): How much do published papers reject when people inspect CNN-selected rare galaxies?

I looked for Euclid Q1 or DR1 papers that state a false-positive rate for visually classified mergers or rings after a CNN pre-selection. I found none. The closest numbers come from a lens search and one post-merger search in another survey.

1. **Euclid merger and ring papers give no rejection rate.** The Q1 merger CNN (arXiv:2503.15317) and the Q1 ring-like list (arXiv:2609.36096, already in my notes) report no purity. I did not find a Euclid paper that counts how many CNN-picked mergers or rings people threw out.
2. **Pearce-Casey and others 2024, arXiv:2411.16808, Euclid Perseus field lens CNNs (abstract page opened).** On real Euclid images "the highest lens purity is just 11%." Most false positives were spirals, multiple sources or artefacts that volunteers could spot. They suggest a second filtering stage. The counts 8,469 flagged and 97 kept (Round 51) come from a search snippet, UNVERIFIED.
3. **Bickley and others 2022, arXiv:2205.14103, CNN post-mergers in UNIONS (abstract page opened; I first took the counts from a summary page, and Section 3.2 was later read in the full text, round 224).** Of 2,000 galaxies with CNN p > 0.75, 1,301 (about 65%) were rejected on inspection and 699 kept. Ground-based, not Euclid.
4. **Already in my notes.** Lines and others (arXiv:2512.05899): 24% purity on real Q1 data. AgileLens (arXiv:2604.06648): about 11% A/B among the top 4,000 graded (my division).

What this means for my pairs (my reading):
5. The published rejection fractions run from about 65% (post-mergers) to 76 to 89% (lenses). If my visual stage behaves like these, I should plan on rejecting roughly two thirds of the pairs I pass to it as a working figure (round 224 checks this wording).
6. My pairs are selected by flux, separation and flags, not by a CNN, so 65% is not a floor and not a prediction. The published range is 65 to 89%.

**What I did not do**
7. I read no full Euclid paper, so a rejection count may sit in a section I did not see.
8. I did not check how the graders scored: one expert versus a vote changes the rejected share.

- LITERATURE_ROUND_223: No Euclid paper I found reports a false-positive rate for visually classified mergers or rings after a CNN. Nearest numbers: lens purity 11% on real Euclid Perseus data (arXiv:2411.16808), 24% in Q1 (arXiv:2512.05899), and 65% of 2,000 CNN post-mergers rejected in UNIONS (arXiv:2205.14103). Use about two thirds rejected at the visual stage as a working figure, published range 65 to 89%, not a floor (round 224). Not checked: full Euclid texts, grader scheme.


## Round 224 (22 Dec 2026): Is "at least about two thirds rejected" too strong for the visual stage?

This follow-up checks the wording of round 223.

1. **What the 65% measures (Bickley and others, arXiv:2205.14103; abstract page opened, Section 3.2 read in the full text).** About 2,000 galaxies with CNN p > 0.75 were inspected in r-band cutouts, first by one author, then jointly by three. Doubtful cases were rejected on purpose. Around 65% were removed (1,301 of 2,000) and 699 kept. So 65% covers both inspection stages together, for low-redshift ground-based post-mergers.
2. **Why it is not a floor for my pairs.** The strictness was a choice, the objects were post-mergers, and the main rejects were double nuclei and ringed spirals. My pairs come from flux, separation and flags.
3. **A second paper (Dobrycheva and others, arXiv:2604.24471; abstract page opened).** The authors visually inspected all 2,574 CNN merger candidates in SDSS at 0.003 < z < 0.1 and confirmed 612. That is about 24% kept and 76% not kept; the division is mine, the abstract gives only the 612. I do not know who inspected.
4. **Range.** Published rejection after a CNN runs from about 65% to 76 to 89%. The merger figures (65% in UNIONS, 76% in SDSS) are outside Euclid. The lens figures (89% and 76% rejected, from 11% and 24% purity in arXiv:2411.16808 and arXiv:2512.05899) are Euclid data. All are CNN-selected samples, so none predicts my pairs.
5. **New wording.** "Published visual stages after CNN selection reject about 65 to 89%. I plan on roughly two thirds as a working figure; the real share is unknown until my own vetting." I drop "at least".

**What I did not do**
6. I found no Euclid paper with a rejection count for mergers or rings.
7. I did not check how the UNIONS rejections split between the two stages.

- LITERATURE_ROUND_224: "At least about two thirds" is too strong. The 65% in arXiv:2205.14103 is 1,301 of 2,000 CNN post-mergers removed over two strict inspection stages. arXiv:2604.24471 keeps 612 of 2,574 CNN merger candidates (about 76% not kept, my division). Use "about two thirds as a working figure, published range 65 to 89%, not a floor". The merger figures are outside Euclid; the lens figures are Euclid. Not checked: any Euclid rejection count.


## Round 225 (22 Dec 2026): At what redshift and stellar mass do field collisional rings sit at z 0.5 to 1.5, and has the two-ring subset been counted?

I did not repeat the ring counts per deg2 (round 156) or the single JWST rings I already have. I checked abstract pages and one search summary.

1. **Redshift.** The one sizeable HST sample is Elmegreen and Elmegreen 2006 (astro-ph/0607579, abstract VERIFIED): 24 rings or partial rings in GEMS and GOODS out to z about 1.4. Round 156 gives the mean as 0.8. So the typical redshift is about 0.8, and my window reaches the top of that range.
2. **Stellar mass.** I found no mass distribution for any ring sample at z 0.5 to 1.5. The Elmegreen abstract gives clump masses only. This gap stays open.
3. **Nearest anchors.** Khoram et al. (arXiv:2509.12308, abstract VERIFIED): one ring host at z = 1.61 with log M* = 11.4. Vizgan et al. (arXiv:2603.11575): 10.41 at z = 4.0. Both are single objects.
4. **Rings that are not collisional.** Dekel et al. 2020 (arXiv:2003.08984, abstract VERIFIED) say star-forming rings exist above about 1e9.5 to 1e10 Msun at z < 4 and are not likely to come from collisions. A search summary says about 10% of galaxies above 1e10.5 Msun at z 0.5 to 1.2 show clumpy rings (UNVERIFIED). In a mass-limited sample most rings may not be collisional.
5. **Two-ring subset.** I found no count of two-ringed systems at any redshift. The Infinity galaxy (also published as the Cosmic Owl) is the only one I know.

**What I did not do**
6. I did not open full texts, so tables with masses may exist.
7. I did not search COSMOS-Web or CANDELS catalogues directly.

- LITERATURE_ROUND_225: typical field ring redshift about 0.8 (up to 1.4); no stellar-mass distribution found for z 0.5 to 1.5 rings; only single objects (log M* 11.4 at z 1.61, 10.4 at z 4.0); Dekel arXiv:2003.08984 says many high-z rings are not collisional (10% figure UNVERIFIED); no count of two-ring systems found.


## Round 227 (22 Dec 2026): How much of a faint z 0.8-1.5 pair could get a public spec-z in the Euclid Deep Fields and Q1 fields?

I opened four abstract pages (arXiv 2503.15308, 2101.07645, 1510.02106, astro-ph/0612291). Everything else is from search summaries and marked UNVERIFIED.

1. **Euclid's own spectra (2503.15308, Le Brun et al.).** Q1 has slitless spectra for H_E < 22.5. Against DESI in EDF-North the success rate is about 89% at 0.9 < z < 1.8. The abstract says nothing on pairs 1 to 2 arcsec apart.
2. **VANDELS (2101.07645, Garilli et al.).** 2,087 redshifts at z about 1 to 6.5, about 40% target completeness at i = 25. A summary names UDS and CDFS, about 1,000 spectra in CDFS. I assume CDFS sits inside EDF-Fornax, unchecked.
3. **3D-HST (1510.02106, Momcheva et al.).** 9,621 grism redshifts at 0.7 < z < 1.5, error about 0.003(1+z), CANDELS fields only. Overlap with a Q1 field is UNVERIFIED.
4. **zCOSMOS (astro-ph/0612291, Lilly et al.).** Bright is I_AB < 22.5 at 0.1 < z < 1.2; deep is colour-selected at 1.4 < z < 3.0. Neither fits I_E 21 to 24 at z 0.8 to 1.5.
5. **Compilation coverage.** Gentile et al. (2511.02964) quote about 5% of the galaxies in their analysis with a good spec-z, falling from 10% at z = 0.25 to 2% at z = 1 (read in round 228). This covers their 0.25 < z < 1 sample only, so it does not cover faint galaxies at z 0.8-1.5.
6. **DESI.** Only EDF-North overlaps, per the Q1 papers.

**What I did not do**
7. I found no count of spec-z per field at I_E 21 to 24 and z 0.8 to 1.5.
8. I read no full text and not the compilation paper.

- LITERATURE_ROUND_227: Public spec-z is thin for faint z 0.8-1.5 galaxies. The only Euclid-wide figure is about 2% at z = 1 (Gentile et al., 0.25 < z < 1 only, round 228). VANDELS, 3D-HST and zCOSMOS are small, small-area or the wrong redshift range; DESI covers EDF-North only. I would plan for under 5% of candidates getting a spec-z for one member and almost none for both.


## Round 228 (22 Dec 2026): Where does the Euclid Q1 spec-z fraction of about 5 % come from?

This round settles point 5 of round 227. I read the full text of Gentile et al. (arXiv 2511.02964) and searched Tucci et al. (2503.15306).

1. **Source found.** The figure is in the data section of Gentile et al. They use a spectroscopic compilation from within the Euclid Consortium (C. Saulder, private communication), matched to Euclid sources. It draws on DESI, SDSS DR16, PRIMUS, OzDES, 3D-HST, VANDELS, JADES DR3, VVDS and others.
2. **The sentence.** With only secure redshifts (Qf >= 3), they get spectroscopic coverage of about 5% of the galaxies in the analysis, "decreasing quite linearly from 10% at z = 0.25 to 2% at z = 1". The number and the trend are verified.
3. **Scope.** It applies to their sample at 0.25 < z < 1, not to all Q1 galaxies and not to a faint I_E 21 to 24 subset. The paper says the coverage is biased towards star-forming galaxies.
4. **Not a public list.** The compilation is a private consortium product, so I cannot assume every redshift in it is public.
5. **Tucci et al.** It uses a similar external spec-z set but I found no matching fraction there.

**What I did not do**
6. I found no spec-z fraction at I_E 21 to 24 or at z 0.8 to 1.5, and I did not extrapolate beyond z = 1.

- LITERATURE_ROUND_228: Point 5 of round 227 is verified. Gentile et al. (2511.02964) give about 5% spec-z coverage (Qf >= 3) for 0.25 < z < 1, falling roughly linearly from 10% at z = 0.25 to 2% at z = 1, biased to star-forming galaxies, from a private consortium compilation. It does not cover faint galaxies at z 0.8 to 1.5, so my plan of under 5% stands.


## Round 229 (22 Dec 2026): How null searches state sample size and completeness

I looked for two published "none found" results to model my null paragraph on. I read abstract pages only; neither paper is about mergers.

1. **ASAS-SN kilonova rate (Desai et al., arXiv:2603.26871).** No kilonovae were found in 11 years of all-sky monitoring. The 2-sigma (about 95%) limit is roughly 4400 per year per Gpc^3. Completeness comes from an injection-recovery test, but the abstract gives no completeness number and no event count. VERIFIED on the abstract page.
2. **JADES Origins Field (Robertson et al., arXiv:2312.10033).** No candidates at 15 < z < 20, next to eight at z of about 11.5 to 15. The non-detections enter the luminosity-function fit. The abstract gives depth but no area and no completeness. VERIFIED on the abstract page.
3. **Pattern.** Both state the null result and the baseline, and leave the completeness number to the body.
4. **Wording I could reuse.** "I found no figure-eight systems in N pairs over A deg2. For an assumed completeness C, the one-sided 95% limit is 2.996 / (A x C) per deg2." Neither abstract puts N, A and C together.

**What I did not do**
5. I did not read either full text, so where completeness is stated is UNVERIFIED.
6. I found no Euclid Q1 or strong-lens null search with a per-deg2 limit. UNVERIFIED that none exists.

- LITERATURE_ROUND_229: Two null results read on abstract pages: ASAS-SN kilonova (arXiv:2603.26871, 95% limit about 4400 per yr per Gpc3, injection-recovery completeness, no number in abstract) and JADES (arXiv:2312.10033, none at 15 < z < 20). Neither abstract gives N, area and C together. No Euclid Q1 per-deg2 null found; full texts not read.


## Round 230 (22 Dec 2026): Do dust and clumps hide a collisional ring in Euclid VIS, and how do rest-UV HST ring catalogues describe rings?

I read abstract pages, plus the full text of Elmegreen and Elmegreen. VIS at z = 1 is rest 0.28 to 0.45 um (my arithmetic).

1. **Elmegreen and Elmegreen 2006 (astro-ph/0607579, VERIFIED).** GEMS and GOODS ACS, V606, 24 rings and partial rings. The abstract says most resemble local collisional rings in "clumpy star formation". The text calls partial rings "clumpy arcs" (Sect. 2) and allows a nucleus, an offset nucleus or an empty interior (Sect. 1). It says "partial ring", never "broken ring".
2. Ring nuclei are about 24.5 mag in V606 (Sect. 3.2), so a faint nucleus is not the published norm; empty interiors are the worry.
3. Dust is only a model assumption for clump ages (Sect. 3.2), not measured.
4. **Santhosh et al. 2026 (arXiv:2601.16439, VERIFIED, abstract).** UV-slope dust correction for the nearby collisional ring NGC 5291.
5. **Cooper et al. 2026 (arXiv:2612.30053, VERIFIED, abstract).** Clumpy ring at z = 4.05 in a dusty galaxy; no UV faintness number.

**What I did not do**
6. I found no paper measuring dust loss for a ring in rest 0.3 to 0.45 um at z = 1.
7. I did not read the Elmegreen figures, so I cannot say how many rings look broken.
8. I found no I-band ring catalogue at z about 1.

- LITERATURE_ROUND_230: Elmegreen and Elmegreen 2006 (astro-ph/0607579) call z about 0.8 partial rings "clumpy arcs" with centred, offset or empty interiors, nuclei about 24.5 mag in V606, no dust measurement. Santhosh 2026 (2601.16439) and Cooper 2026 (2612.30053) checked at abstract level. No dust-loss number for VIS; no I-band ring catalogue found.


## Round 231 (22 Dec 2026): Would a typical non-AGN collisional ring at z about 1 fall below the eRASS1 and RACS-low limits?

Part literature, part arithmetic. The ring SFR of 100 to 300 Msun/yr is my assumption. Rounds 232 and 234 rechecked the numbers.

1. **Rings in X-rays (Wolter et al. 2018, arXiv:1806.02746, abstract).** Seven Chandra rings, 63 point sources.
2. **Cartwheel (Wolter and Trinchieri 2004, arXiv:astro-ph/0407446, abstract).** Brightest source about 1e41 erg/s.
3. **X-ray scaling (Lehmer et al. 2016, arXiv:1604.06461).** The fit log L_X = 39.82 + 0.63 log SFR + 1.31 log(1+z) is rest-frame 2-10 keV.
4. **My X-ray number.** At z = 1, L_X is 3.0e41 to 6.0e41 erg/s (7e41 was slightly high). Flux is 5.7e-17 to 1.1e-16 erg/cm2/s. That is 440 to 880 times below 5e-14. Caveat: the fit is rest-frame, the eRASS1 limit observed-band.
5. **Radio (Delvecchio et al. 2021, arXiv:2010.05510, abstract).** q_IR about 2.46 for M* = 1e11. With L_IR = SFR/1.7e-10 Lsun (older factor from Kennicutt 1998; the 2012 review gives about 1.5e-10, changing the flux by about 13 %) I get L_1.4GHz about 2.1e23 to 6.2e23 W/Hz.
6. **My radio number.** About 68 to 200 uJy at 887.5 MHz (index -0.7), 7 to 22 times below the RACS-low 5 sigma of about 1.5 mJy in the main estimate, and other relations give 3 to 30 times (1.5 mJy is consistent with the paper's 10 sigma limit of about 3 mJy, not printed; 1.8 to 2.0 near dec 0).

**What I did not do**
7. I found no Chandra or RACS stack of z about 1 rings, and I did not check ring SFRs, scatter or absorption. q_IR stays unconfirmed.

- LITERATURE_ROUND_231: A non-AGN ring at z = 1 (SFR 100-300, my assumption) gives L_X 3.0e41-6.0e41 erg/s, flux 5.7e-17-1.1e-16, 440-880 times below eRASS1, and about 68-200 uJy, 7-22 times below RACS-low in the main estimate (other relations 3-30 times). Rechecked in rounds 232 and 234. Rings need an AGN to reach those surveys. Lehmer fit verified; 1.7e-10 is the older factor (1.5e-10 changes flux about 13 %); 1.5 mJy consistent with the paper, not printed; q_IR UNVERIFIED.


## Round 232 (22 Dec 2026): Do the scaling numbers in round 231 hold up?

This round is my own check of my own estimates, not a new literature result. I assume z = 1 (D_L about 6.6 Gpc), SFR 100 to 300 Msun/yr, no K-correction.

1. **Lehmer coefficients, VERIFIED.** The text of arXiv:1604.06461 gives log L(2-10 keV) = 39.82 + 0.63 log SFR + 1.31 log(1+z). The band is rest-frame 2-10 keV.
2. **X-ray luminosity, corrected.** 3.0e41 erg/s at SFR 100 and 6.0e41 at SFR 300. Round 231 said 3e41 to 7e41.
3. **X-ray flux.** 5.7e-17 to 1.1e-16 erg/cm2/s. Against 5e-14 that is 440 to 880 times below eRASS1, so "over 300 times" holds.
4. **Radio, Delvecchio relation.** With q_IR = 2.46 and L_IR = SFR/1.7e-10 Lsun (older Kennicutt 1998 factor; the 2012 review gives about 1.5e-10, changing the flux by about 13 %), L_1.4GHz is 2.1e23 to 6.2e23 W/Hz. With index -0.7 the flux at 887.5 MHz is 68 to 200 uJy, matching round 231.
5. **Against RACS-low.** With 1.5 mJy as the 5 sigma limit (consistent with the paper's 10 sigma limit of about 3 mJy, not printed; 1.8 to 2.0 near dec 0) that is 7 to 22 times below. "7 to 20" holds for this relation only.
6. **Other relations.** SFR = L/5.9e21 gives 190 to 570 uJy, only 3 to 8 times below. A Murphy-style relation gives 51 to 153 uJy, 10 to 29 times below. The honest range is about 3 to 30 times.

**What I did not do**
7. I did not confirm q_IR = 2.46. It stays UNVERIFIED.

- LITERATURE_ROUND_232: My own check. Lehmer coefficients verified (2-10 keV). L_X 3.0e41 to 6.0e41 erg/s, flux 5.7e-17 to 1.1e-16, 440 to 880 times below eRASS1, claim holds. Radio 68 to 200 uJy holds for Delvecchio (7 to 22 times below); other relations give 3 to 30 times. 1.7e-10 is the older factor; 1.5 mJy is consistent with the paper but not printed.


## Round 234 (22 Dec 2026): Are the RACS-low 5 sigma limit of 1.5 mJy and the SFR-to-L_IR factor of 1.7e-10 right?

This round checks two numbers I marked UNVERIFIED in round 232. I read the RACS-low paper (Hale et al., arXiv:2109.00956) and the Kennicutt and Evans review (arXiv:1204.3552) as full text, not only the abstracts.

1. **RACS-low noise.** Section 4.1 says the median rms is about 0.3 mJy/beam over the sky, 0.2-0.25 mJy/beam south of dec -50 and 0.35-0.4 mJy/beam near dec 0.
2. **RACS-low threshold.** PyBDSF uses a 5 sigma threshold. In the spectral index section the paper takes the approximate 10 sigma limit of RACS as 3 mJy, which implies about 1.5 mJy at 5 sigma. So 1.5 mJy is verified as a 5 sigma limit at the median rms, but the paper does not print it as one number.
3. **Near dec 0.** With 0.35-0.4 mJy/beam the 5 sigma limit is 1.8-2.0 mJy, so my 1.5 mJy is optimistic there.
4. **Conversion constant.** Kennicutt and Evans Table 1 gives log C = 43.41 for L_TIR (3-1100 micron, erg/s), so SFR = L_TIR / 10^43.41, which is 3.9e-44 per erg/s. In solar luminosities that is about 1.5e-10 (my arithmetic, L_sun = 3.83e33 erg/s).
5. **The 1.7e-10.** It matches Kennicutt 1998 (4.5e-44 per erg/s, 8-1000 micron, Salpeter IMF), which I did not open. The 1998 value is about 13 % higher than 1.5e-10 (1.7 over 1.5, stated relative to the smaller value). The review lists a ratio of 0.86, which I did not reconcile with that figure.

**What I did not do**
6. I did not read Kennicutt 1998 itself.
7. I did not find a printed RACS-low 5 sigma value in the paper's Table 4 text.

- LITERATURE_ROUND_234: RACS-low (2109.00956): median rms about 0.3 mJy/beam (0.2-0.25 south of dec -50, 0.35-0.4 near dec 0), 5 sigma source finder, paper's own 10 sigma about 3 mJy, so 1.5 mJy 5 sigma is consistent but not printed; about 1.8-2.0 mJy near dec 0. Kennicutt and Evans 2012 Table 1: log C(TIR) = 43.41, about 1.5e-10 per L_sun; 1.7e-10 matches Kennicutt 1998 (not opened), about 13 % higher. Kennicutt 1998 and a printed RACS 5 sigma value remain UNVERIFIED.


## Round 236 (22 Dec 2026): How does the Euclid Q1 visual morphology paper make its cutouts, so my pair montage panels follow the same convention?

I read Walmsley et al., "Euclid Quick Data Release (Q1): First visual morphology catalogue" (arXiv:2503.15310): abstract page, then Sections 2.1, 2.2 and 5.2 in the HTML version. I did not read any DR1 paper.

1. **Composite.** VIS (I_E) is blue, Y_E is red, green is the mean of the two (Sect. 2.2). J and H are not used.
2. **Stretch.** 99.85th percentile clip, arcsinh with Q = 100 (Sect. 2.2). Exact formula UNVERIFIED.
3. **Greyscale.** One panel is plain VIS. The other is a low-surface-brightness VIS version after Gordon et al. (2024): stretch 20, power 0.5, 98th percentile clip.
4. **Pixel scale.** MER mosaics are 0.1 arcsec per pixel (Sect. 2.1, footnote).
5. **Size.** Cutouts are stored at native resolution and may be resized; the example uses 300 x 300 pixels (Sect. 5.2). The catalogue has a cutout_width_arcsec column, but I found no fixed size or scaling rule. UNVERIFIED.
6. **Plan.** I will use the VIS-Y composite with these channels and Q = 100, plus a VIS-only panel. The window size is my own choice, scaled to the pair separation.

**What I did not do**
7. I did not check whether any Euclid DR1 paper uses another convention.
8. I did not open the Zenodo catalogue or the cutout code, so the size rule is still open.

- LITERATURE_ROUND_236: Walmsley et al. (arXiv:2503.15310) use VIS blue, Y red, green their mean, 99.85th percentile clip, arcsinh Q = 100, plus VIS-only and low-surface-brightness versions; cutouts are native 0.1 arcsec per pixel and resizable. Not found: the cutout size in arcsec and its rule; DR1 not checked.


## Round 237 (22 Dec 2026): Does the Euclid Q1 visual morphology paper say how cutout width is chosen, and what is the exact composite stretch?

I followed up the two open items from round 236. I read the HTML of Walmsley et al. (arXiv:2503.15310) in full, and I searched the HTML of the Q1 data release overview (arXiv:2503.15302) for cutout conventions. The overview text I could retrieve was incomplete.

1. **Cutout width rule.** Not found. Section 5.2 says cutouts are saved at native resolution for storage efficiency, and users may resize them. The 300 x 300 pixel resize is only an example of how to do that in a footnote, not a setting used for the dataset. UNVERIFIED: any fixed angular size, or any scaling with galaxy size.
2. **Size hints elsewhere.** Selection uses segmentation area (1200 or 700 pixels), not cutout size. Section 5.1 lists a Kron radius column, but the text does not link it to cutout size. The cutout_width_arcsec column therefore stays unexplained in the paper text.
3. **Composite stretch.** Section 2.2 confirms: Y_E red, I_E blue, green the mean of the two, 99.85th percentile clip, then an arcsinh stretch with Q = 100.
4. **Exact formula.** The formula is garbled in the HTML text I got, so I cannot confirm the normalisation (for example a division by a constant). UNVERIFIED.
5. **Greyscale settings.** Stretch 20, power 0.5 and 98th percentile clip belong to the low-surface-brightness greyscale image, not to the composite. No separate stretch value is given for the composite.
6. **Overview paper.** I found nothing on stamp sizes or a cutout service in the parts I could read. The data access section was not in the retrieved text. UNVERIFIED.

**What I did not do**
7. I did not read the PDF, where the formula may be legible.
8. I did not open the Zenodo catalogue or the cutout code.

- LITERATURE_ROUND_237: Walmsley et al. (arXiv:2503.15310) give no cutout width rule; cutouts are native resolution and resizable (300 x 300 only an example). Composite: Y red, I_E blue, green their mean, 99.85th percentile clip, arcsinh Q = 100; exact normalisation UNVERIFIED (formula garbled in HTML). Overview paper (arXiv:2503.15302) data access section not retrieved, so stamp convention UNVERIFIED.


## Round 238 (22 Dec 2026): What does the Euclid Q1 cutout service allow, and is there a recommended stamp size?

I tried the Q1 data release pages instead of the morphology paper. I read the ESA Euclid Q1 release and contents pages on cosmos.esa.int, and Section 7 (Data access) of the Q1 overview, arXiv:2503.15302, in its HTML version. I did not read the PDF, which was too large to fetch.

1. **Service exists.** The ESA contents page says an image cutout service is available in the web interface of the Science Archive, and that cutouts can also be made on ESA Datalabs. The overview says an image cutout service on the mosaics is offered.
2. **Default size.** Not stated on any page I read. UNVERIFIED.
3. **Maximum size in arcsec.** Not stated. UNVERIFIED.
4. **Recommended stamp size.** None given. UNVERIFIED.
5. **Pointers.** The ESA page links an Archive User Guide, and the tool's own interface probably shows the limits. I did not open either.
6. **Sizes other papers chose.** A search summary mentioned 10 arcsec and 5 x 5 arcsec cutouts, and one study using 1.2 times the Kron radius. I did not open those papers, so these are second-hand.
7. **Morphology paper.** The earlier open items (cutout width rule, exact stretch normalisation) are unchanged and stay UNVERIFIED.

**What I did not do**
8. I did not open the Archive User Guide, the Explanatory Supplement or the Datalabs documentation.
9. I did not use the cutout tool itself.

- LITERATURE_ROUND_238: The Q1 pages confirm a cutout service in the Science Archive web interface and in Datalabs, but give no default size, maximum in arcsec or recommended stamp size; all UNVERIFIED. Next place to look: the Archive User Guide or the tool itself.


## Round 239 (22 Dec 2026): What are the size limits and input format of the Euclid Science Archive cutout service?

I tried to read the Archive user guide and the ESA Datalabs Q1 cutout notebook. The Archive user guide address and the ESA archive help pages returned 404, so I read only the Q1 tutorials page, the Q1 Explanatory Supplement chapter 17 overview, and the Datalabs Cutouts notebook and its helper file on GitHub. I read the first 100,000 of about 970,000 characters of the notebook.

1. **Default size of the archive tool.** Not found. UNVERIFIED.
2. **Maximum size in arcsec.** Not found. UNVERIFIED.
3. **Input format of the archive tool.** Not found. UNVERIFIED.
4. **Rate limits of the archive tool.** Not found. UNVERIFIED.
5. **Datalabs notebook.** It has no default size. cutout_size is mandatory and goes to astropy Cutout2D. Its examples are 0.2 arcmin square, 20 x 30 pixels, or a size per source from the Kron radius. The helper code enforces no minimum or maximum. That is the notebook's code, not the archive service.
6. **Datalabs input format.** The source table needs columns named ra and dec (or right_ascension and declination). Edge sources get a smaller cutout by default.
7. **Recommended size.** None stated. UNVERIFIED. The 0.2 arcmin example is only an example.
8. **Datalabs resources.** Each user gets 32 GB RAM and 2 CPU cores, with two instances at once. That is not a cutout rate limit.

**What I did not do**
9. I did not read the rest of the notebook or use the archive cutout tool.
10. I did not contact the Euclid helpdesk.

- LITERATURE_ROUND_239: The archive cutout service's default size, maximum in arcsec, input format and rate limits are all UNVERIFIED because the guide pages returned 404. The Datalabs notebook has no default or maximum size and takes any Cutout2D size from a table with ra and dec columns, with 0.2 arcmin as an example only. Next: the Euclid helpdesk or the tool itself.


## Round 240 (22 Dec 2026): How many graders and what agreement threshold do published Euclid and HST visual projects use, and how is disagreement reported?

I wanted a published convention for vetting my pair candidates. None of the three papers reports a kappa.

1. **Euclid Q1 lenses (arXiv:2503.15324).** Ten experts grade each image (X=0, C=1, B=2, A=3). Grade A needs a mean above 2, Grade B above 1.5. Disagreement gets no number.
2. **CANDELS (Kartaltepe et al., arXiv:1401.2455).** At least three classifiers per galaxy, at least five in the deep area. "High agreement" means more than 3/5 choose one class, reported as percent of objects: about 96 % at the bright end, above 70 % overall.
3. **Galaxy Zoo Euclid (arXiv:2503.15310).** High-confidence labels use a vote fraction above 80 %. I found no merger or ring cut in the part I read (UNVERIFIED for the rest).
4. **What I would copy.** A score cut fixed before grading, and agreement as percent of objects above a stated fraction. With one grader I can only apply this to my own repeat pass.

**What I did not do**
5. I did not read the last third of arXiv:2503.15310.

- LITERATURE_ROUND_240: Euclid Q1 lenses use ten graders and mean-score cuts of 2 and 1.5; CANDELS uses three to five classifiers and a more-than-3/5 agreement cut; Galaxy Zoo Euclid uses an 80 % vote fraction. No kappa in any. Not checked: the rest of arXiv:2503.15310.


## Round 242 (22 Dec 2026): Do JWST COSMOS-Web, CEERS or JADES papers give a number density or fraction of collisional or ring-like galaxies at z 1 to 3?

I looked for a JWST-based rate I could set against the Euclid DR1 COSMOS patch. I found none. Everything below was checked on the arXiv abstract page; no full texts were read.

1. **No survey-level ring count.** Two web searches and three abstract-page checks turned up no ring catalogue or ring fraction from COSMOS-Web, CEERS or JADES. This matches rounds 11 and 24, which found the same. It is not an exhaustive search.
2. **Perna et al., arXiv:2512.14874 (VERIFIED, submitted 16 December 2025).** The abstract says collisional rings are only about 0.01% of galaxies in the local Universe, and the introduction applies the same figure to cosmic noon as well as today. It is a quoted figure and not a measurement, and it was not made at z 1 to 3. Rounds 243 and 244 look at where it comes from. The paper reports GS18660 at z = 3.08.
3. **Vizgan et al., arXiv:2603.11575 (VERIFIED, submitted 12 March 2026).** The ring at z = 4.0148 is outside my redshift range. The abstract gives no number density, and it warns that lens surveys should treat high-redshift rings as contaminants.
4. **Guo et al., arXiv:2409.06100 (VERIFIED, 9 September 2024) and Le Conte et al., arXiv:2510.07407 (VERIFIED, 8 October 2025).** Both are CEERS bar-fraction papers (about 10% or less at z 2 to 4; 0.16 falling to 0.07). Neither abstract mentions rings. They show the kind of fraction I want but for bars only.
5. **Fernandez et al., arXiv:2107.06920 (VERIFIED, 14 July 2021).** About 22% of bright face-on SDSS spirals have rings of some kind. This is low redshift and mostly secular, so I cannot use it for collisional rings at z about 1.

**What I take from it.** The only usable reference is still the quoted 0.01% figure (origin unverified; Perna et al. apply it to both cosmic noon and today), with the (1+z)^m scaling from earlier rounds as an upper-end prior. A comparison with the Euclid patch has to come from my own counts.

**What I did not do**
6. I did not read any body text, so a ring count may sit in a table I never saw (UNVERIFIED).
7. I did not search the COSMOS-Web catalogue pages or the CEERS data release for ring flags.
8. CEERS lies in the EGS field, not COSMOS, so it would not overlap the Euclid patch anyway.

- LITERATURE_ROUND_242: Found no JWST COSMOS-Web, CEERS or JADES number density or fraction of collisional rings at z 1 to 3. Only a quoted 0.01% ring fraction (arXiv:2512.14874, applied there to both cosmic noon and today; origin UNVERIFIED, not a measurement) is stated. The CEERS bar papers (2409.06100, 2510.07407) give bar fractions only, not rings. All five citations verified on abstract pages; no body text read.


## Round 243 (22 Dec 2026): What does the 0.01 % ring fraction in Perna et al. (arXiv:2512.14874) actually refer to?

Round 242 only saw the abstract. This time I opened the HTML text of the paper through a fetch tool that answers via a small model, so the quotes are excerpts. I read the HTML text and not the PDF, so I have not checked the sentences below against the PDF.

1. **Abstract.** It says collisional rings make up "only about 0.01 % of galaxies in the local Universe". No sample, luminosity range or citation is given there.
2. **Introduction.** The same figure appears again, now for cosmic noon: such systems "were as rare at cosmic noon as they are today (about 0.01 %, Elagali et al. 2018)". So the paper quotes it from the literature and does not measure it.
3. **Source.** Elagali et al. 2018 is the EAGLE simulation paper (arXiv:1807.08251, MNRAS 481, 2951). I did not open it in this round. Round 244 read it and found no such figure. The Cosmic Owl paper cites Madore, Nelson and Petrillo (2009), whose Section 2 does state 0.01 % (a later round), so Perna et al. probably took it from there, though I have not checked that link. They apply the figure to both cosmic noon and today.
4. **Sample and luminosity range.** Perna et al. state neither. The paper has one object, GS18660, so it has no sample of its own.
5. **Higher redshift.** No number. The paper only says rings were as rare at z of about 1 to 3 as locally, and that Elmegreen and Elmegreen (2006) suggested they were more common. The latter is qualitative and Perna et al. say later work contradicts it.
6. **For the Euclid limit.** The 0.01 % is a quoted figure that traces to Madore et al. 2009 (Section 2), where it is a catalogue count over a visual survey and not a measured rate. It conflicts with their own at-least-1-in-1000 in Section 4, so I should quote it with that caveat. Perna et al. apply it to both cosmic noon and today.

**What I did not do**
7. I did not open Elagali et al. 2018 in this round (round 244 did) or Madore et al. 2009 (a later round did).
8. I read the HTML text and not the PDF, so a mention in a table or figure caption could have been missed (UNVERIFIED).

- LITERATURE_ROUND_243: In Perna et al. (2512.14874) the 0.01 % is quoted background, not measured; the introduction credits Elagali et al. 2018 (EAGLE) for it, and applies it to cosmic noon and today. No sample, luminosity range or higher-redshift number is given. Elagali has no such figure in the part I could read. Madore et al. 2009 state it (a later round), but I have not shown that Perna et al. took it from there.


## Round 244 (22 Dec 2026): Where does the 0.01 % ring fraction come from in Elagali et al. 2018 (arXiv:1807.08251)?

Round 243 traced the 0.01 % in Perna et al. to Elagali et al. 2018. This time I read the Elagali text itself, as the ar5iv HTML text and not the PDF, so I have not checked the quotes against the PDF.

1. **No 0.01 % ring fraction.** I found no ring fraction in per cent in the part of Elagali et al. I could read; the rest is UNVERIFIED. The only "0.01" is a specific star formation rate threshold for star-forming central galaxies, which has nothing to do with rings. So Perna et al. cite the wrong paper for it. Madore et al. 2009 state the figure in Section 2 (a later round), but I have not shown that Perna et al. took it from there.
2. **What Elagali does give.** A comoving number density rate of collisional rings per volume per time, and a comparison with observations. It reports broad agreement, with a moderate difference near z of 0.7 to 0.9. The only absolute density I saw is 4.3e-6 Mpc^-3 from Lavery et al. (2004); whether it carries h^3 in Elagali is UNVERIFIED. Lavery's own value is in h^3 units, an observed value used to estimate expected counts. Round 245 traced it to Few and Madore 1986, whose 5.4e-6 h^3 Mpc^-3 is cut by 20 % for edge-on systems.
3. **Sample and rings.** Galaxies with stellar mass of at least 1e10 solar masses in the 100 Mpc EAGLE box. Rings are found by looking for a bump of at least 10 % in flux over at least 2 kpc, then by visual inspection. The search runs to z of 2 and the analysis to about z 1.5.
4. **Counts.** Fewer than ten rings per redshift in the box. Elagali calls any redshift trend tentative.
5. **Round 242 wording.** "Locally" is wrong as a measurement. The 0.01 % is a figure the Perna introduction quotes for cosmic noon and today, and Elagali does not state it. I should call it a catalogue-based figure from Madore et al. 2009, which Perna et al. credit to Elagali.

**What I did not do**
6. I did not read the PDF. Table A1 was garbled in the HTML text, and the ring counts I saw in it are approximate.

- LITERATURE_ROUND_244: No 0.01 % ring fraction found in Elagali et al. 2018; its density is a rate compared with Lavery et al. (2004) for M* >= 1e10, z up to 2. The Perna figure is misattributed; Madore et al. 2009 state it, and I have not shown that Perna et al. took it from there. Round 242's "local" wording should be corrected.


## Round 245 (22 Dec 2026): Does 4.3e-6 per Mpc^3 match the ring density in Lavery et al. 2004, and is it the same as 5.4e-6 h^3?

This round I read the Lavery et al. 2004 full text (astro-ph/0405128, ApJ 612, 679) to check the density that round 244 saw quoted in Elagali et al. 2018.

1. **Abstract.** It gives no density value. It only refers to "the local collisional ring galaxy volume density".
2. **Section 4.1 and the text before it.** Lavery does not measure the density. They take 5.4e-6 h^3 Mpc^-3 from Few and Madore 1986 (FM86), based on 214 rings in the Catalogue of Southern Peculiar Galaxies, a sample complete to 278 h^-1 Mpc.
3. **Where 4.3e-6 comes from.** Lavery reduces the FM86 value by 20 % for edge-on systems. The result is 4.3e-6 h^3 Mpc^-3. So 4.3e-6 does match Lavery, but only with the h^3 factor.
4. **h and redshift.** Lavery use h = H0/100 and H0 = 71. The density is local, and the integral over the merger rate runs over 0.1 <= z <= 1. The 25 candidates in 162 fields are the distant sample, not the density.
5. **Comparison.** For h = 0.7, 5.4e-6 x 0.343 = 1.85e-6 and 4.3e-6 x 0.343 = 1.47e-6. Both are in the 1e-6 range, so they are the same order and differ by the 20 % correction.
6. **Consequence for round 244.** The "4.3e-6 per Mpc^3" without h^3 is only right if Elagali already set h = 1. Whether they did is UNVERIFIED. If not, it is high by a factor of about 2.9.

**What I did not do**
7. I did not read the Elagali text again, so I cannot say how it handles h.
8. I did not read FM86 itself.

- LITERATURE_ROUND_245: Lavery 2004 quotes 4.3e-6 h^3 Mpc^-3, which is the FM86 value of 5.4e-6 h^3 reduced by 20 % (edge-on correction), not a new measurement. For h = 0.7 these are 1.47e-6 and 1.85e-6, the same order. The Elagali version without h^3 is UNVERIFIED; FM86 not read.


## Round 246 (22 Dec 2026): Do rounds 206 and 242 to 245 agree on the ring density, the h factors and the 0.01 % figure?

This round is my own check of my earlier notes against each other, not a literature result. Rounds 243 and 244 were corrected after this check, so points 1, 3 and 5 describe them as they stand now.

1. **Round 243 is corrected.** It now says round 244 opened Elagali et al. 2018 and found no such figure.
2. **Round 206 still must be corrected.** Point 8 says I did not read the Lavery 2004 full text, but round 245 did. Point 1 gives 5.4e-6 h^3 to the NED review, while round 245 traces it to Few and Madore 1986 (214 rings). The point 6 arithmetic leaves out h^3, so it is high by about 2.9 at h = 0.7.
3. **Round 244 is corrected.** Its 4.3e-6 carries the h^3 factor, and the stale line about Lavery is gone.
4. **Numbers that agree.** 5.4e-6 h^3, 4.3e-6 h^3 (20 % edge-on cut), 1.85e-6 and 1.47e-6 at h = 0.7 are consistent.
5. **Wording.** Rounds 243 and 244 now say plainly that I read the HTML text and not the PDF.

**What I did not do**
6. I did not open any paper again, and I did not edit round 206.

- LITERATURE_ROUND_246: My own check, no new sources. Rounds 243 and 244 were corrected after it. Round 206 is still to correct (Lavery read, FM86 origin, missing h^3). The 0.01 % stays unverified at source. The density numbers agree.


## Round 247 (22 Dec 2026): Which head-on collisions make two rings, and what mass ratio and impact parameter do they need?

I wanted a number for the share of collisions that are near head-on and near equal mass, for my ring prior. I did not find one. I checked three citations on their abstract pages.

1. **Struck, arXiv:0912.4474 (abstract page VERIFIED, submitted Dec 2009, no journal reference on the page).** Systems with two rings give the best constraints, and for flat rotation curves the outward speeds of successive rings scale with ring size. The abstract gives no mass ratio and no impact parameter.
2. **Renaud et al., arXiv:1709.02826 (abstract page VERIFIED, MNRAS, accepted 2017).** A nearly head-on hit of a small companion on a larger disc gives one ring, dissolving about 200 Myr after impact. The abstract gives no mass ratio, impact parameter or ring count. The 1:2 ratio in my earlier notes came from the body text.
3. **Gerber, Lamb and Balsara 1996 (UNVERIFIED).** I could not open its abstract page. A secondhand snippet from a later paper says they ran equal, 1/4 and 1/10 intruders, and that in equal-mass runs the inner ring shows only after about 100 Myr, when the outer one has diffused. I treat this as unconfirmed.
4. **What this means for the prior.** Two rings from one collision are successive rings around one target. Nothing I opened simulates two ringed nuclei side by side, so none of it gives a fraction. My earlier note (round 106, Mapelli and Mayer 2012, arXiv:1111.0028) says 8 kpc gave complete rings and 12 kpc did not. Those are the impact parameters b of two simulated runs (D with b = 8 kpc, complete; E with b = 12 kpc, incomplete; mass ratio 2), not a cut-off. I read that run table through ar5iv text only, so it is UNVERIFIED against the PDF.

**What I did not do**
5. I did not read any full text this round, and I did not compute a fraction of near head-on equal-mass collisions. I will keep that fraction as a free parameter in the prior.

- LITERATURE_ROUND_247: No fraction found. Struck 0912.4474 and Renaud 1709.02826 abstracts VERIFIED, neither gives mass ratio or impact parameter ranges; Gerber, Lamb and Balsara 1996 UNVERIFIED (secondhand: equal-mass inner ring only after about 100 Myr). The 8 and 12 kpc values are impact parameters of two simulated runs in Mapelli and Mayer 2012 (read via ar5iv text, UNVERIFIED against the PDF), not a cut-off. No simulation of two ringed nuclei found, so the near head-on equal-mass fraction stays a free parameter.

