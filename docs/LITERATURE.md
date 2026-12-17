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

- DR1 overview abstract (arXiv:2611.16510, read): the Euclid Wide Survey part is 1975 deg2 and the Euclid Deep Fields are 77 deg2 combined. No separate field areas or VIS depths are in the abstract.
- Search summaries (UNVERIFIED, from the Q1 fields memo and the DR1 papers): the three deep fields are about 53 deg2 in total with EDF-North about 20, EDF-Fornax about 10 and EDF-South 20 to 23 deg2 (sources disagree). The Q1 overview gave 22, 12 and 28 deg2 for the same fields as released (63 deg2 in all), which are the footprints including margins. I cannot reconcile 53, 63 and 77 deg2 without the field papers. They may be different definitions (single-visit footprint, released area, DR1 area including COSMOS and others).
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
3. DR1 has 77 deg2 of deep fields (abstract) but only about 53 deg2 of footprint in the field papers, with EDF-North and South at 10 to 11 passes and Fornax at 2 (UNVERIFIED), plus COSMOS about 2 deg2 at about 5 times wide depth, so the faint test set is tens of deg2.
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
| EMU (ASKAP) | Southern sky to Dec +30 when complete (VERIFIED). The pilot covers 270 deg2 inside DES, which is not our pilot box as far as I know, UNVERIFIED. Whether the final survey data over EDF-South and Fornax is out yet is UNVERIFIED | Pilot 25 to 30 uJy/beam rms at 11 to 18 arcsec, about 220,000 sources; the full survey aims at 10 to 20 uJy/beam (VERIFIED) | Not checked | Pilot yes; full survey UNVERIFIED |
| RACS (ASKAP) | Whole southern sky, so the pilot box, EDF-South and Fornax, and COSMOS for RACS-mid (28,900 deg2). RACS-low is 23,300 deg2, with the Dec limits UNVERIFIED | RACS-low about 0.3 mJy/beam rms at 888 MHz and 25 arcsec; RACS-mid about 0.2 mJy/beam at 1368 MHz and 10 arcsec (VERIFIED from a survey comparison table; RACS-high not checked) | VizieR `J/other/PASA/41.3/sourcesm` (mid) and `J/other/PASA/38.58` (low), from XRAY_RADIO.md | Yes |
| LoTSS-DR2 (LOFAR, 144 MHz) | 5,634 deg2 in the north, 841 pointings (VERIFIED). None of our fields, I believe: EDF-N at Dec +66 has its own deep LOFAR data (Bondi+2024, see XRAY_RADIO.md), the rest is south. Overlap with EDF-N UNVERIFIED | Median 83 uJy/beam, mean 95 at 6 arcsec (VERIFIED) | VizieR table not checked | Yes |
| VLASS (VLA, 3 GHz) | North of about Dec -40 (UNVERIFIED, my search did not return the limit). So COSMOS, EDF-N and Fornax in, EDF-South and the pilot box out, as XRAY_RADIO.md already says | About 120 uJy rms per epoch at 2.5 arcsec (VERIFIED from a snippet; another table gave 0.14 mJy) | `J/ApJS/255/30/comp` from XRAY_RADIO.md | Yes |
| VLA-COSMOS | COSMOS only. 1.4 GHz Schinnerer+2007 and the 3 GHz Smolcic+2017 survey (about 2.6 deg2, about 2.3 uJy rms at 0.75 arcsec, from memory) | UNVERIFIED | VizieR `J/A+A/602/A1` for the 3 GHz catalogue, from memory, UNVERIFIED | Yes, believed |

### What an AGN has to emit at z = 1.1

With a flat cosmology (H0 about 68, Omega_m about 0.31) the luminosity distance at z = 1.1 is about 7.5 Gpc, so 4 pi D_L^2 is about 6.7e57 cm2. This is my own arithmetic, not from a paper. For a power-law spectrum with photon index near 2 the K-correction is close to 1 in the soft band, so L is roughly flux times 6.7e57:

| Flux limit | What it is | L_X at z = 1.1 |
| --- | --- | --- |
| 5e-14 (0.5-2 keV) | eRASS1 at 50% completeness | about 3e44 erg/s |
| 2.5e-15 (0.2-2 keV) | 4XMM-DR14s stacked | about 2e43 erg/s |
| 2.2e-16 (0.5-2 keV) | Chandra COSMOS Legacy | about 1.5e42 erg/s |

Reading it: eRASS1 sees only the luminous quasars at this redshift. A "normal" Seyfert-level AGN of 1e42 to 1e43 erg/s is invisible in eRASS1 and in almost all 4XMM, and only shows in the deepest 4XMM stacks and in Chandra COSMOS. Absorbed AGN lose more in the soft band, so a Compton-thick nucleus is worse again.

Check against the Infinity galaxy (round 1, line about cid_1139): Chandra L_X 6.7e43 erg/s at flux 9.3e-15. My conversion of 9.3e-15 gives about 6e43, so my distance factor is fine. That source would be under the eRASS1 limit by a factor of five, and would be seen by 4XMM stacks and by Chandra. So even the real template object would not appear in eRASS1. The only reason it is known as an X-ray source is that it sits in COSMOS with Chandra depth.

The starburst route is far weaker still: the ULX populations of rings (Wolter+2018, round 5) sum to well below 1e42 erg/s, so an X-ray detection above 1e43 at z = 1.1 points at an AGN, and no detection tells us nothing.

### What this means for the pipeline

- For the pilot box and EDF-South, the only usable X-ray data is eRASS1 plus scattered 4XMM pointings. A non-detection is uninformative below about 3e44 erg/s, so do not use X-ray as a veto or as a score term there.
- For COSMOS, Chandra at about 1.5e42 erg/s is deep enough that a detection is a good AGN flag and a non-detection is a real limit. This is the one field where an X-ray cross-match tests the idea.
- Radio: RACS (0.2 to 0.3 mJy rms) and EMU (25 to 30 uJy in the pilot) give a 5 sigma limit near 1 mJy and 0.15 mJy. At z = 1.1 a source of 1 mJy at 1.4 GHz is about 1e25 W/Hz (my arithmetic, spectral index -0.7, UNVERIFIED), which is radio-loud territory. The Cosmic Owl at 1.66 mJy would be just seen in RACS-mid. MIGHTEE at 2 uJy is the only survey that reaches radio-quiet AGN, and only in COSMOS and E-CDFS.
- Every one of these surveys has beams of 2.5 to 25 arcsec, so none of them resolves a 1.2 arcsec nucleus pair. Same caveat as round 5: any hit is "something at this position", not a pair.

### Open items

- Open the eRASS1 paper body for the footprint boundary (l = 180 line) and the 0.2-2.3 keV flux limit.
- XMM-SERVS depth and footprint over W-CDF-S, plus its VizieR or HEASARC name.
- VLASS declination limit, VLA-COSMOS 3 GHz depth and table name, MIGHTEE data release location.
- Whether EMU final-survey tiles over EDF-South, Fornax and the pilot box are public yet.
- The 4XMM-DR14 VizieR name, and the HEASARC name of eRASS1.

### R8 summary for us

1. The pilot box (RA 40 to 55, Dec -45 to -55) is Wide-survey sky 6 to 20 degrees west of EDF-South, not Fornax, so no deep X-ray or radio survey is there: only eRASS1, scattered 4XMM and RACS/EMU. Confirm this before writing it in the README.
2. eRASS1 limit 5e-14 (0.5-2 keV, VERIFIED) is about 3e44 erg/s at z = 1.1, so it finds only quasars; 4XMM stacks give about 2e43 and Chandra COSMOS about 1.5e42 (my arithmetic).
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
What this changes for us: this pulls against the steep (1+z)^5 growth. Elagali et al. 2018 (round 2, arXiv:1807.08251) is an EAGLE study: about 83% of its rings come from interactions and 17% are long-lived barred rings. Its abstract says only that the EAGLE ring number density is in broad agreement with observations and gives no value. A search summary also claimed a roughly constant formation rate and a ZFOURGE-COSMOS number density at 1.8 < z < 2.8 in its Figure 4; I did not see that figure or the number, so the ZFOURGE value stays UNVERIFIED. For the rate argument I now have two incompatible priors: growth by a factor of tens to z = 1.14 (Lavery, Smirnov and Reshetnikov, volume density of all rings) and roughly constant (Yuan, Elagali, for massive collisional rings). The expected number of twin-ring systems in our area spans more than an order of magnitude, so I will present the expected count as a range and not as a single prediction.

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
What this changes for us: this verifies the flux limit I called "about 2e-16" in round 8 and gives the hard-band limit that matters for obscured nuclei. My arithmetic with the round 8 distance factor (4 pi D_L^2 about 7.5e57 cm2 at z = 1.14): 2.2e-16 gives about 1.7e42 erg/s in the soft band and 1.5e-15 gives about 1.1e43 erg/s in the hard band. The half-obscured fraction means that for half of the AGN the soft-band limit is too optimistic, so the hard-band 1e43 is the safer number. The Infinity galaxy (6.7e43) is 6 times above it.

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
- No paper, in any search this round, presents an object with two ringed nuclei other than the Infinity galaxy and the Cosmic Owl, which are the same system. I found no Euclid DR1 twin-ring or Infinity-like candidate list.
- This is abstract and snippet level only. ADS citation lists and Euclid internal notes were not reachable (ADS needs a token, Semantic Scholar returned 429 in round 3), so a paper that cites the Infinity galaxy without the words in its abstract is not excluded.
What this changes for us: nobody else has published a list I can compare candidates against, so there are no external positives with X-ray or radio data to calibrate the bonus. The only calibration object is the one template. I should say that in the ranking note, since a weight tuned on one object is not a calibrated weight.

### R12.4 What this changes in `docs/XRAY_RADIO.md`

1. Keep the rule that a missing counterpart never counts against a candidate. The merger literature adds two reasons: about 80% of X-ray AGN are not in mergers (Lackner), and the X-ray excess in mergers is only a factor of 2 to 2.5 (Lackner, La Marca). A miss is exactly what most true mergers should show.
2. Keep the bonus small and sized by evidence. An X-ray detection is an AGN-level number at z about 1 (rings' ULXs are at 1e39 to 1e40, 3 or more orders below Chandra COSMOS). But a likelihood ratio of about 2.5 does not justify a large score. I would cap the X-ray bonus and the radio bonus at the same small size and add a second tier only for L_X above about 1e44 erg/s, where La Marca say mergers dominate at 1e46 and not before. That tier is my own suggestion, not found in a paper.
3. Add COSMOS-only depth numbers: Chandra about 1.7e42 (soft) and 1.1e43 erg/s (hard) at z = 1.14, VLA 3 GHz 5 sigma about 1.2e23 W/Hz at 1.4 GHz (my arithmetic). The template is about 6 times above the hard-band X-ray limit and about 100 times above the radio limit. In COSMOS only, a non-detection is a real upper limit, and I can say so in the output without using it for ranking.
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
3. Depth in luminosity at z = 1.14 (my arithmetic, flux limits verified): Chandra COSMOS Legacy about 1.7e42 (soft) and 1.1e43 erg/s (hard); VLA-COSMOS 3 GHz (2.3 uJy rms, 0.75 arcsec, arXiv:1703.09713) 5 sigma about 1.2e23 W/Hz at 1.4 GHz; the Infinity galaxy is about 6 times and about 100 times above those limits.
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
- Change since Q1: the DR1 paper says it follows the Q1 procedure and that the SourceXtractor++ detection parameters are the same for Wide and Deep (Table 1, same values as round 6). It does not say the deblender configuration was changed for DR1. So "unchanged from Q1" is the reading, but this is an inference from silence and I mark it UNVERIFIED.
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
