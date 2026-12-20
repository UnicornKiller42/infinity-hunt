# Literature round 67 (2026-12-20): anomaly-detection and "weird object" searches in Euclid and other deep surveys

Question: did any anomaly or outlier search on Euclid Q1/DR1 or another deep survey list or image a figure-eight, double-ring or head-on collision system? How many objects were scored, what fraction was flagged, how was it validated, and is the anomaly list public so I can cross-match my 13 top pairs against it?

Method and limits. Web searches, then the arXiv abstract or HTML page for each item. The fetch tool summarises pages, so "page opened" means I saw the text through that summary, not the PDF. I ran no code and edited no existing file. I grepped docs/LITERATURE.md and the other docs first; items already there are listed under "Already in docs" and only their new facts are added. Anything I could not confirm at the source is marked UNVERIFIED.

## Result in one line

I found no anomaly search that lists or shows a figure-eight, double-ring or head-on collision system. The closest hits are 2 "collisional ring" galaxies out of about 1,338 objects in the Hubble Legacy Archive AnomalyMatch search and 7 asymmetric collisional rings in the Euclid Q1 search I already have. The only public anomaly table I could confirm is the HLA one (Zenodo), which does not cover the Euclid fields. For Euclid Q1 I found no published AnomalyMatch run and no public anomaly catalogue of the Sreejith and Nichol kind, so a cross-match of my 13 pairs has to go through the authors.

## References

1. O'Ryan and Gomez 2025, "Identifying Astrophysical Anomalies in 99.6 Million Source Cutouts from the Hubble Legacy Archive Using AnomalyMatch", arXiv:2505.03508 (HTML v3 opened; already in LITERATURE.md, new facts only).
   Scored: about 99.6 million F814W cutouts, 2.5 days on ESA Datalabs. Flagged: the top 5,000 scores were inspected by eye, which is 5e-5 of the sample; de-duplication (10 arcsec) left 1,338 unique objects. Table 1 classes include mergers 629, lenses 140, odd galaxies 164, nominal galaxies (false positives) 163, unknown morphology 43, jellyfish 37, overlapping galaxies 39, ring galaxies 12, collisional ring galaxies 2, and no class for polar rings, head-on collisions or double nuclei. Validation: one person (the first author) classified every object, then a SIMBAD 3 arcsec cone search and ESASky for literature status; about 65 percent had no literature match. The contamination among high scores is about 10 percent (nominal-looking objects); no precision figure for this search. The paper's own numbers disagree between abstract and conclusion (417 vs 629 mergers, 138 vs 140 lenses, 18 vs 37 jellyfish), so I would quote Table 1 only. Data: a machine-readable table (IDs, coordinates, class, literature status) with the paper, and images and tables on Zenodo; the paper gives two different DOIs, 10.5281/zenodo.15298641 and 10.5281/zenodo.15298642 (UNVERIFIED which is right). Code on GitHub.
   What it asks of me: this is a public list I can actually cross-match, but only for HST fields. Of my 13 pairs, only those inside HLA coverage (for example COSMOS, if I have any there) can match. The 2 collisional rings are the only entries near my topic; I would pull the table and look at those two by eye.

2. Xie, Xu, Zhang, Chen, Cui 2026, "Making Euclid VIS Imaging AI-Ready: A Scalable Pipeline for Morphology, Anomaly Detection, and Similarity Search", arXiv:2609.32753 (HTML opened; id already in LITERATURE.md, new facts only).
   Data: 365,513 VIS cutouts from the Galaxy Zoo Euclid (Q1) catalogue (365,504 unique after nine duplicate ids; source catalogue 380,111). Method: DINOv2 ViT-S/14 embeddings (384 dimensions), Local Outlier Factor (k = 100, contamination 0.1) intersected with the 98th percentile of distance in a UMAP plane. Flagged: 1,681 candidates, about 0.46 percent, and the authors say the count depends on configuration. Validation: none quantitative; examples were looked at by eye, with no independent labels or rating protocol, and the authors call it qualitative triage. Rings are not mentioned. The closest text is "blended or potentially interacting systems" with double nuclei and asymmetric structure, not interpreted as collisions. Public: the cutout set at nadc.china-vo.org/res/r101833, code on GitHub with Zenodo DOI 10.5281/zenodo.21629100. A list of the 1,681 anomaly ids is not stated to be released (UNVERIFIED).
   What it asks of me: the cutouts and embeddings are public, so I can embed my 13 pairs with the same DINOv2 model and see whether LOF would have flagged them. That tests whether this kind of search could have found them, and it does not rely on their list. Their selection covers only the Galaxy Zoo Euclid sample (bright or extended sources), which excludes most compact pairs of my size (see the 700-pixel area cut in Walmsley Q1 IX, already in LITERATURE.md).

3. Euclid Collaboration, Siudek, Huertas-Company and others 2025, "Euclid Quick Data Release (Q1): Exploring galaxy properties with a multi-modal foundation model", arXiv:2503.15312 (abstract page opened; already in docs, new facts only).
   About 300,000 Q1 images with SEDs, AstroPT embeddings; outlier detection is one of four tasks. The abstract says adding SED data helps find more interesting anomalies "such as ringed or interacting galaxies" than imaging alone. The page gives no flagged fraction, no validation numbers and no data link; I did not read the full text (UNVERIFIED).
   What it asks of me: nothing new as a catalogue. It says ringed galaxies show up as outliers in embeddings, which fits the idea that a ring system is separable from normal galaxies, but it gives no count of twin-ring objects.

4. Dima, O'Ryan, Kruk, Ruhberg and Gomez 2026, "High-Redshift Gravitational Lens Discoveries in JWST NIRCam Using AnomalyMatch", arXiv:2605.03442 (abstract page opened; NEW).
   AnomalyMatch on ASTRODEEP and COSMOS-Web, trained on 11 known lenses with human-in-the-loop refinement. Result: 58 unique lenses, graded by four experts as 16 A, 16 B, 26 C; 37 not previously catalogued. The page does not give the number of cutouts scored, and no data link (UNVERIFIED in the full text). It is a lens search, not a general anomaly list.
   What it asks of me: it shows AnomalyMatch is now run on JWST COSMOS-Web, which is a place where double-ring or collision systems could appear, but it reports only lenses. I would not expect a ring list from it.

5. Sreejith and Nichol 2026, arXiv:2609.36096 (already in docs, EUCLID_Q1_RINGS.md holds the full-text reading; not reopened).
   For this question only: 10,000 Euclid Q1 cutouts inspected, 799 unusual, 202 rings and 7 collisional rings, no twin-ring or two-nuclei class in the text I read. Public list not confirmed. A search snippet this round again described the collisional-ring subset as 12 narrowed to 7, matching my earlier note.

6. Galaxy Zoo and citizen-science projects on Euclid (search results only; UNVERIFIED in detail).
   Galaxy Zoo Tidal Tales (Zooniverse, research page seen in a snippet) aims at a catalogue of mergers and tidal features in Q1. Space Warps on Q1 produced a lens candidate set of almost 500 (this matches 2503.15324 already in docs). A press page quotes Lintott hoping volunteers find the "weirdest galaxies"; I found no published weird-object list from Galaxy Zoo Euclid. arXiv:2509.22311, "Galaxy Zoo: Cosmic Dawn" (41,000 galaxies in Euclid Deep Field North from HSC imaging; NEW, seen in a snippet only, nothing read on rings or mergers), is a volunteer morphology catalogue on the same sky as one Q1 deep field, so it can be cross-matched by position, but I did not check that it has a ring or merger question (UNVERIFIED).
   What it asks of me: Zooniverse talk boards for Galaxy Zoo Euclid and Tidal Tales are the place where a figure-eight would be tagged by volunteers; I did not read them.

## Grep results, which ids are new

- Already in docs: arXiv:2505.03508, arXiv:2505.03509, arXiv:2503.15312, arXiv:2609.32753, arXiv:2609.36096, arXiv:2503.15324.
- New this round: arXiv:2605.03442 (abstract page opened), arXiv:2509.22311 (snippet only).
- Wrong id caught: a search hit for arXiv:2603.13148 looked like an anomaly paper but is Breton et al., simulated galaxy catalogues for non-standard cosmologies (page opened); not relevant.

## Not found

- Any anomaly search, in Euclid or elsewhere, that names a figure-eight, double-ring, twin-ring or head-on collision class.
- A published AnomalyMatch run on Euclid Q1 or DR1 (the HLA paper only says the method could be applied to Euclid). The Euclid Q1 anomaly paper I was asked about by Walmsley and others: I found no such paper; Walmsley's Q1 papers are the morphology catalogue and the lens papers. UNVERIFIED that none exists, since the arXiv API did not answer from here.
- A public list of the 1,681 LOF anomalies, the Sreejith and Nichol list, or the AstroPT outlier list.
- The sky area of the Galaxy Zoo Euclid sample relative to my three deep fields.

## What I would do with this

- Cross-match the 13 pairs against the HLA AnomalyMatch table by position (10 arcsec), only for pairs in HST footprint; expect few or none.
- Embed the 13 pairs and a matched control set with the public DINOv2 pipeline of Xie and others and report where they fall in the LOF score; this is a cheap recovery test for an anomaly search at my scale.
- Write to Sreejith and Nichol and to the Galaxy Zoo Euclid team for object ids; ask specifically whether any double-ring or two-nuclei system was seen and set aside.
- In the write-up, say that published anomaly searches did not flag a twin-ring class, and that this is weak evidence either way because their selections favour bright or extended sources and no search was calibrated on a planted twin-ring injection.

## Index lines

## Round 67 (2026-12-20): anomaly-detection and weird-object searches in Euclid and other deep surveys

Six entries, abstract or HTML level, no PDFs. No search found a figure-eight, double-ring or head-on collision class; HLA AnomalyMatch (arXiv:2505.03508) has 2 collisional rings among 1,338 objects out of 99.6 million cutouts, with a Zenodo table (two DOIs given, UNVERIFIED which). Euclid Q1 DINOv2 plus LOF (arXiv:2609.32753): 1,681 of 365,513 flagged, no validation, cutouts public, anomaly list not stated. New ids: arXiv:2605.03442 (opened), arXiv:2509.22311 (snippet). No public Euclid anomaly list found for cross-matching.
