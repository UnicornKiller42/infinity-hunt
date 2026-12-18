# Euclid Q1 ring galaxies: arXiv:2609.36096 (2026-12-18)

Sreejith and Nichol, "Comparing Active Anomaly Detection Frameworks: From Light Curves to Images". Read from the PDF text (all 20 pages extracted; sections 4, 5 and 6 read closely, the light-curve half only skimmed). The arxiv.org/html page returned 404.

## Selection
- Parent sample D2: about 378,000 Euclid Q1 sources with Galaxy Zoo/Zoobot morphology (Walmsley et al. 2025). After catalogue cuts (VIS_DET=1, SEGMENTATION_AREA >= 259, SPURIOUS_PROB < 0.05, point_like_prob <= 0.2 and others) and artefact removal: 283,354 objects.
- Features: VICReg embedding from 128x128 VIS-J-Y cutouts plus catalogue parameters. Method: Protege labels, then PineForest as a hybrid search.
- Only 10,000 images were inspected (a first run plus 8,200 unseen images). The search gave 799 unusual objects, sorted by eye (SS, checked by RN) into eight categories made up after the fact.
- Rings: 214 candidates, 197 kept, plus 5 moved in from the lens sample, minus 4 moved out as lens candidates (13 rejected): 202. Single visual class, "purely morphological", no ring sub-types, no resonance (inner/outer/pseudo) classification.
- Collisional rings: 12 first assigned, 7 kept (asymmetric ring, star-forming knots, some Voorwerp-like diffuse light). 5 became mergers or disturbed spirals. These 7 are probably inside the 202, but the text does not say so.
- Figure-eight, double-ring or polar-ring class: none. Only "residual double nuclei" appears in a general remark.
- The 52 in the earlier snippet is the number of jellyfish-like one-sided galaxies, not rings.

## Not stated
- Redshift and magnitude ranges of the rings: not given. Only the cuts above (no magnitude limit named).
- Catalogue or coordinate table: not released. The paper says it knows of no dedicated Euclid Q1 ring catalogue, and no data link was found. Figures show Euclid object IDs only; one lens-candidate position is quoted (EUCL J180152.75+655455.5). Unverified: whether a table sits in a journal supplement.
- Completeness and purity: none. The authors say the samples are candidate sets, not complete or unbiased, and that no selection function was built. The 202 are a subset from 10,000 of about 283,000 images, so the sample is far from complete.
- Odd point: the text also gives 202 "other peculiar galaxies"; likely a repeated number, unverified.
