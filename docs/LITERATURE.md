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
- Wolter talk (Chandra symposium 2024, snippet only, UNVERIFIED): collisional rings are 0.02-0.2% of spirals, and the Madore 2009 figure of 0.01% of all galaxies (R1).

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
- **High-z cases with AGN (read in earlier rounds):** Infinity and Cosmic Owl (both nuclei AGN, X-ray 6.7e43 to 1.5e44, radio 1.7 mJy at 1.4 GHz, R1); Khoram et al. z = 1.61 ring host has an X-ray AGN (R3); Perna z = 3.08 ring has no AGN claim in the part read. Three high-z rings with AGN out of the few found with JWST is a selection effect: Khoram and Owl were found from X-ray or radio data, not from a morphology search.
- **Merger-radio link:** Magliocchetti et al. 2025 (arXiv:2511.02970, R4): half of extended radio AGN sit in mergers. Mezcua et al. 2026 (arXiv:2604.13170): 0.1% dual fraction in low-mass hosts.

Use for us: (1) there is no usable AGN fraction to set the expected number of X-ray or radio counterparts per figure-eight; for the cross-match we should simply report what fraction of our candidates have a counterpart, and say that for ring galaxies in general the literature gives no baseline (one old 13% optical Seyfert number). (2) Do not require an X-ray or radio source for a candidate, because ULX-only and quiet systems are expected; use it only as a ranking bonus. (3) The Infinity and Owl X-ray and radio levels remain the target values for a follow-up check on candidates (R1).

### R5.4 Euclid, HST, JWST ring and two-nuclei systems: any new ones?

Nothing new beyond R1-R3. The five JWST/HST/Euclid ring papers (Vizgan, Perna, Khoram, Nestor Shachar, the Owl/Infinity pair) all describe single rings or the one twin-ring object; O'Connor et al. is a low-z ring with a supernova. No Euclid paper in this round reports two ringed nuclei. Confidence moderate (abstract-level).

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
- Look for or commission a simple N-body test of an equal-mass face-on collision of two disc-plus-bulge galaxies to measure how long both rings are visible at once (this is a gap in the literature; would turn our lifetime assumption into a computed one; code is outside this worker's remit).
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
Use for us: a close pair can be recognised by (a) two catalogue rows within 0.3 to 2 arcsec, (b) DEBLENDED_FLAG = 1 on either, (c) DET_QUALITY_FLAG with bit 2 set, and (d) a shared segmentation or parent identifier if the table has one. The exact DR1 column names and the parent column need a read of the DR1 data model before any query is written. The COSMOS validation paper has Sect. 5.3 (blending) and Sect. 6.4 (deblending accuracy) that I did not see, and its abstract says fluxes show larger offsets for systems that were not correctly deblended. That is the best place in DR1 for evidence on how MER fails on real blends, and I recommend reading it before the plan runs.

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
