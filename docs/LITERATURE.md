# Literature notes, The Infinity Hunt

Round 1, 2026-12-16. Read via arXiv abstract pages and web search snippets; only abstracts and the parts of full texts named in an entry were read. Anything marked UNVERIFIED was not checked at the source. A&A volume numbers for Euclid Q1 papers came back inconsistent between sources, so cite by arXiv id.

## Key findings of round 1

- Nobody has published a search for Infinity-like (twin-ring) systems in Euclid or elsewhere; no rate or abundance estimate exists in either discovery paper. Both state it is a one-off; our upper limit would be the first.
- Euclid DR1 now exists (about 2,000 deg2, ECLIPSE lens paper arXiv:2611.15883, Nov 2026). Our Q1 area (63 deg2 total, about 8 deg2 effective) is about 3% of what is now available. Worth confirming whether the MER catalogue and cutouts for DR1 are public to us.
- Strongest benchmark prior: collisional rings are about 0.01% of local galaxies (Cosmic Owl paper, Perna 2025); twin-ring is rarer still, and ring phase lasts only a few x 10^8 yr (Appleton and Struck-Marcell via NED review).

---

## 1. Infinity galaxy and Cosmic Owl

**van Dokkum, Brammer, Baggen, Keim, Natarajan, Pasha 2025, "The Infinity Galaxy: a Candidate Direct-Collapse SMBH Between Two Massive, Ringed Nuclei", ApJL, arXiv:2506.15618**
Found by two authors visually inspecting the COSMOS-Web NIRCam mosaic (first mistaken for one galaxy plus an astrometry artefact). z = 1.14; two compact nuclei of about 1e11 Msun each, projected separation about 10 kpc (about 15 kpc deprojected assuming round rings inclined about 40 deg); each nucleus has a ring or shell. Chandra L_X(2-10 keV) about 1.5e44 erg/s, LOFAR L_144MHz about 2e26 W/Hz (23.4 mJy, spectral index about 1.3). SMBH between the nuclei in position and velocity, mass about 1e6 Msun (could be lower) from broad Hgamma (FWHM 940 km/s); embedded in extended Halpha gas (EW 400-2000 A). Compared with II Hz 4 (z = 0.043, about 40 kpc across, Lynds and Toomre N-body model); ring phase about 50 Myr after collision (Struck 2010). No rarity or abundance estimate, no ring radii, no plan to search for more.
Use for us: the target template. Concrete numbers for planted systems: nucleus separation 1.2 arcsec at z = 1.14 (about 10 kpc), ring diameter about 1 arcsec, nuclei about 1e11 Msun red and compact, rings are faint relative to nuclei in NIR but strong in rest-UV/optical. X-ray and radio levels (1.5e44 erg/s, about 2e26 W/Hz) set what a follow-up check should see for a true analogue; a 50 Myr window sets the lifetime for rate arguments.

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
Use for us: for 0 detections the single-sided 95% upper limit on the expected count is 3.0 events (-ln 0.05 = 2.996), the 90% limit 2.3, so rate < 3.0 / (area x completeness). With 8 deg2 effective area that is 0.37 per deg2; the stated 0.5-0.8 per deg2 must therefore already include completeness below 1 (completeness of about 0.5-0.75). Report the limit and the completeness separately. I have not quoted the n = 0 table values from the paper itself (computed analytically).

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

No Euclid Q1 or JWST/HST paper that I could read lists a system with two ringed nuclei other than the Infinity/Cosmic Owl pair itself; the ring lists above do not describe twin-ring members (the objects themselves were not inspected).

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
- **Sizes**: DR1 about 1,900 deg2 for imaging and spectroscopy, about 53 deg2 Euclid Deep Survey (tutorial text); row counts of the wide table not given.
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
