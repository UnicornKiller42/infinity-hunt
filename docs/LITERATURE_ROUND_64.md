# Literature round 64 (2026-12-20): how visual grading of rare-object candidates is made reproducible, for a grading rule on my 13 top pairs

Question: how do published Euclid, HST and JWST rare-object searches grade candidates by eye in a way someone else can repeat (grade schemes, number of graders, blind or not, score formula, agreement numbers, which agreement statistic)? The aim is a short grading rule for my 13 top pairs and a false-positive check against over-deblended galaxies.

Method and limits. Web searches by topic, then for seven papers I downloaded the PDF, converted it with pdftotext and read the passages I grepped for (inspectors, grades, scores, agreement, kappa), not the whole text. For the rest I saw search-result summaries only; those are marked. I ran no code and edited no existing file. I grepped every id against docs/*.md. Anything I could not confirm at the source is marked UNVERIFIED.

## Result in one line

No lens, ring or merger paper I opened reports a Fleiss kappa for its grades. Euclid, HSC, KiDS and COSMOS-Web all do the same thing instead: several independent graders give a numeric grade, the mean score is cut into A and B, and the spread between graders is handled by using enough graders (six or more) and by checking graders against a labelled test set. So the statistic I should quote is the spread of the grader scores plus a test-set purity and completeness, and I can add a kappa myself if I want one. I did not find a source that defines the kappa for this use.

## References

1. Rojas and others (large author list) 2023, "The impact of human expert visual inspection on the discovery of strong gravitational lenses", MNRAS, arXiv:2301.03670 (PDF read in parts; NEW to docs).
   55 people completed more than 25% of the project; 80 filled in the form; 66,835 usable classifications, about 45 per image, on 1489 DES-like images (simulated lenses, real lenses, non-lens examples, unlabelled). Four options per image: certain lens, probable lens, probably not lens, very unlikely. Mean score per object from 0 to 1.
   Findings I can reuse: individual graders vary a lot and the variation does not depend on experience, confidence or academic position. When the same image is shown again, certain and very unlikely calls repeat about three quarters of the time and the middle two about three fifths; fewer than 2 percent change by more than one step. Teams of 6 or more independent classifiers give a score within 0.1 of the ensemble average for marginal systems (the 0 to 1 scale). Teams should grade independently and not defer to senior people. Arcs below g-band S/N of about 25 or Einstein radius below about 1.2 times the seeing are rarely recovered. No kappa was reported in the parts I read.
   What it gives me: the six-grader figure, and the rule that grading is independent and unseen by the others.

2. Euclid Collaboration: Walmsley and others 2025, Strong Lensing Discovery Engine A, arXiv:2503.15324 (PDF, grepped; already in docs, the grading details below are NEW).
   61 expert volunteers made 80,009 annotations on 8132 images; each image was retired after ten expert annotations; images were assigned at random. Grades: A (confident lens, no extra information needed), B (probable, needs extra information), C (possible, lensing features that can be explained without lensing), X (not a lens); plus A+ for rare configurations. Points follow Canameras et al. 2020 (I did not open it): B gives 2 and A or A+ gives 3, so I assume C gives 1 and X gives 0 (the C and X values UNVERIFIED). The final score is the mean over the ten experts after a correction for each expert's optimism (Appendix B: each expert's mean grade is shifted so that it matches the mean of the others on the same images; the effect on grades is minimal with ten experts). Grade A is score above 2, grade B is score above 1.5, chosen to match the confidence of earlier papers. Simulated lenses were mixed in to measure the experts' selection function. No kappa.
   What it gives me: grade wording for A, B, C, X that I can copy, and the point system.

3. Euclid Collaboration: Rojas and others 2025, Strong Lensing Discovery Engine B, arXiv:2503.15325 (PDF, grepped; already in docs, protocol details NEW).
   Stage 1: 28 experts in 6 groups (four of 5, two of 4), each group with at least one experienced person; each person classified about 2100 targets mixed with a 200-object labelled test set (150 simulations, 50 LRGs). Categories: Merger, Spiral, Ring, LRG, Other, plus Lens, Possible Lens, Simulation. A morphological class counts only with at least 3 votes out of 4 or 5 (LRG 2 votes). Stage 2: everyone re-graded the 1076 targets that had at least one lens vote, on a different test set (111 simulations, 80 non-lenses split between LRGs, mergers, rings and spirals). Most inspectors had purity above 95% and completeness above 70%; four inspectors (three with purity below 80%, one with completeness below 50%) were removed from the analysis. Score = (3 x N_lens + N_possible) / all votes, from 0 to 3. Cuts were set by eye on the score plot: A above 1.20 (36 targets), B from 0.70 to 1.20 (40). 34 real targets were flagged "Simulation" by at least one person, which shows how a hidden test set catches over-eager graders. Expert-labelled false positives (spiral, ring, merger, other) are described as 5366 objects in a companion paper (search summary, UNVERIFIED).
   What it gives me: the best template for a hidden test set, a purity and completeness cut for graders, and the false-positive categories.

4. Sonnenfeld and others 2018, SuGOHI I, arXiv:1704.01585 (PDF, grepped; id already in docs, the grading text is NEW).
   Nine people graded every candidate independently with an integer from 0 to 3 (0 non-lens, 1 C, 2 B, 3 A). Mean score rounded to the nearest integer gave a first list; then spectra were inspected and the list discussed; final grade A needed unanimity among all graders. Definitions are written as lens probability: A above 0.997, B 0.5 to 0.997, C 0.003 to 0.5, 0 below 0.003. The text names spiral arms or a disk component as a sign that a system is not a lens (the sentence was cut in my text, so the full list is UNVERIFIED).
   What it gives me: a unanimity rule for grade A and a rule that arms or a disk count against.

5. Li, Napolitano and others 2021, high-quality strong lens candidates in the final KiDS footprint, arXiv:2110.01905 (PDF grepped; author list not checked, UNVERIFIED; NEW).
   Seven inspectors graded candidates by letter; the highest and the lowest score per candidate are removed and the mean of the remaining five is used; "high-quality" means a mean score above 6 on the scale used there (the scale itself I did not read). No agreement statistic seen.
   What it gives me: a trimmed mean as a cheap guard against one outlier grader.

6. Nightingale and others 2025, COWLS I, arXiv:2503.08777 (search summary only, UNVERIFIED), and COWLS III, arXiv:2503.08785 (PDF grepped; NEW).
   JWST COSMOS-Web. Round one used 4 inspectors on the first half and 5 on the second half; per inspector Y (yes) or M (maybe); objects with at least 50% Y or M went to round two, which used 6 inspectors and a summed score out of 12 (a candidate graded A by all six gets 12); "likely" candidates scored at least 6 of 12. COWLS III states that the forecast was not blinded from the inspection team while round one ran, and says that six inspectors is the minimum found by Rojas et al. 2023. It also says future inspections should use more inspectors or machine learning.
   What it gives me: the only JWST case; it shows the weak point (graders who know the expected answer) that I should avoid.

7. Acevedo Barroso and others 2024, Euclid ERO Perseus lenses, arXiv:2408.06217 (already in docs, round 51; 41 expert classifiers each looked at every source brighter than I_E = 23, from my round 51 notes). Not reread this round.

8. Walmsley and others 2022, Galaxy Zoo DECaLS, arXiv:2102.08414 (PDF grepped, not read through; NEW).
   Volunteers answer a decision tree; the catalogue uses the fraction of votes per answer ("vote fraction") and the paper reweights each volunteer against the consensus and drops the volunteers who answer "artifact" implausibly often (1.1% of volunteers, 643, in the earlier project). Retirement rule: I saw "retire galaxies receiving 5 classifications" in a snippet but not its context (UNVERIFIED). No kappa found. Single-feature analogue for my case: use the vote fraction on one question ("is this one galaxy?") rather than a three-way label.

9. Marshall and others 2016, Space Warps, arXiv:1504.05587 (already in docs; I grepped it only for kappa and consensus and found neither).

Seen only in search summaries, not opened:

- Space Warps in UNIONS, arXiv:2110.11972: the summary says agreement between human classifiers is low overall and highest for the clear lens class (UNVERIFIED).
- STAGES (arXiv:0910.5718): max spread of merger fractions between three classifiers about 16%, taken as a 20% systematic (snippet only).
- CEERS (arXiv:2407.21279) and a cluster merger paper (arXiv:2403.06437): consensus by at least 2 of 3 and by more than 2 of 4 graders respectively (snippets only).
- Fleiss kappa itself: I only saw the Wikipedia definition (fixed number of raters, chance-corrected, Cohen's kappa is for two raters). I did not find an astronomy paper that applies it to candidate grades.

## Grep results, which ids are new

Checked against docs/*.md. New and read in parts: arXiv:2301.03670, arXiv:2110.01905, arXiv:2503.08785, arXiv:2102.08414. New, summary only: arXiv:2503.08777, arXiv:2110.11972, arXiv:0910.5718, arXiv:2407.21279, arXiv:2403.06437. Already in docs, new content added here: arXiv:2503.15324, arXiv:2503.15325, arXiv:1704.01585. Already in docs, not reread: arXiv:2408.06217, arXiv:1504.05587.

## What this means for the 13 pairs

- Graders: the literature says six or more independent graders for marginal cases and at least three for any morphology class. I will have one or two. So my grades are a first screen with the standard stated, not a measured sample, and I will say that in the write-up.
- Blind: Rojas, Walmsley and Sonnenfeld all grade independently; COWLS III admits a non-blind step. I will hide the detector score, the flags and the other grader's grade while grading.
- Test set: Rojas and Walmsley mix known positives and look-alikes into the set. I can mix in the over-deblended galaxies I already know about (MER splits of single spirals) and a few random pairs from the same tiles. If a grader calls a known single galaxy a pair, that grader's grades get less weight.
- Statistic: I will report the mean score and the range, the purity and completeness on the hidden test items, and Cohen's kappa for two graders if I get two (my own choice; no source I read does this). A Fleiss kappa needs at least three graders.
- Score and cuts: use the Euclid point system (A 3, B 2, C 1, X 0), cut A above 2 and B above 1.5, as in arXiv:2503.15324. For one grader the cut simply becomes the grade itself.

## Proposed grading rubric (six lines, my voice)

1. A: I see two separate cores in the VIS image, each with its own light profile, and the same two objects show up in the NIR bands and the colour image; the gap is wider than the PSF; I would say this to anyone who looks at it without the score.
2. B: Two cores are there, but one is faint or the second band is unclear, or there is one thing I cannot explain (a bridge, a tail); I would want one more piece of information before I call it.
3. C: Something is there but a single galaxy can explain it (a clump in a spiral arm, a bar end, a dust lane, a diffraction spike); I keep it in the table but do not count it.
4. Reject: the second source sits on a spiral arm, a ring or a bar of the first galaxy, the split follows a smooth isophote, one core has no peak of its own in VIS, or the second source is a star or an artefact.
5. Over-deblending check for every pair: look at the same cutout with the segmentation map off; fit or eyeball the isophotes of the main galaxy; if the two objects share one smooth profile, or the fainter one lies inside the main galaxy's half-light radius with no colour difference, call it over-deblended and reject.
6. Order of work: grade all 13 without scores or flags, with at least four known over-deblended galaxies and a few random pairs mixed in; write the grade and one reason per object before I look at anything else; any known single galaxy I call a pair means I regrade that batch; report the counts per grade and the miss rate on the mixed-in items.

## Not found

- A Fleiss kappa, or any kappa, in a lens, ring or merger candidate paper I opened.
- A published agreement number between Euclid experts on the same candidates (Walmsley and others give the optimism offsets as a figure and say the effect is minimal; I read no table of agreement).
- A source that grades pairs or over-deblending specifically; the nearest are the Rojas stage-1 morphology classes (Merger, Spiral, Ring, LRG, Other).
- The Canameras et al. 2020 point system itself; I only have Walmsley's description.

## Index lines

## Round 64 (2026-12-20): reproducible visual grading of rare-object candidates

Nine entries, seven read in parts from the PDF (arXiv:2301.03670, arXiv:2503.15324, arXiv:2503.15325, arXiv:1704.01585, arXiv:2110.01905, arXiv:2503.08785, arXiv:2102.08414), others from search summaries (arXiv:2503.08777, arXiv:2110.11972, arXiv:0910.5718, arXiv:2407.21279, arXiv:2403.06437). Result: no kappa reported in any paper I opened; the standard is 6 or more independent graders (Rojas 2023: within 0.1 of the ensemble), mean score with A above 2 and B above 1.5 (Euclid Engine A, 10 experts per image, optimism correction), a hidden labelled test set with purity above 95% and completeness above 70% (Engine B removed 4 of 28 graders), trimmed mean (KiDS) or unanimity for A (SuGOHI, 9 graders). Includes a six-line A/B/C/reject rubric for the 13 pairs with an over-deblending check.
