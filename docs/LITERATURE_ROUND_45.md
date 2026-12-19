# Literature round 45 (2026-12-19): reproducibility and public-release practice for a null-result survey paper

Question: how do comparable Euclid and astro rare-object searches report the selection function, completeness tests (injection and recovery), candidate lists, and code and data release; which venues take a null-result paper (RNAAS, OJAp, MNRAS Letters and so on); and is there any 2026 guideline on reporting false-positive rates of ML detectors?

Method and limits. Web searches by topic, then the arXiv abstract page or the journal page for most items below. For each item I say whether I opened the page or only saw a snippet. I did not read any full text this round, so statements about what a paper "does" are abstract level and the fetch tool sometimes could not say whether a catalogue or code is released. Anything I could not confirm is marked UNVERIFIED. Statements starting "my reading" are mine. I grepped every arXiv id against docs/*.md.

## Result in one line

The Euclid lens-search papers are the best template I found for how a big survey reports completeness: an expert recovery test on injected or graded systems, a number with asymmetric errors, and the explicit statement that this is an upper limit on the true completeness. None of them is a null result, so none shows how to present an empty candidate list. I found no 2026 guideline that tells authors how to report the false-positive rate of an ML detector. The closest items are a 2024 Nature Reviews Physics guide (arXiv:2502.08222) and a 2026 single-author paper showing how badly a benchmark on easy negatives can overstate performance (arXiv:2610.42009). For venue, RNAAS names null results explicitly; OJAp and MNRAS give no such rule that I could read, and MNRAS Letters no longer exists as a journal.

## References

1. arXiv:2503.15324, Euclid Collaboration (Walmsley and others) 2025, Q1 Strong Lensing Discovery Engine A, system overview and lens catalogue (abstract page opened this round; already in docs).
   497 candidates in 63 deg2, 250 grade A. Candidate table is on Zenodo (DOI 10.5281/zenodo.15003116, from the abstract page). A search snippet says completeness was estimated from volunteer and expert responses to images with painted-in lenses, against Einstein radius and signal to noise, and gives about 66% (21 of 31) for one subset (snippet only, UNVERIFIED here). The abstract page itself gives no completeness number.
   What it asks of me: a recovery test with planted systems, a candidate table with a DOI, and a grading scheme.

2. arXiv:2611.15886, Euclid Collaboration (Holloway and others) 2026, DR1 ECLIPSE B, discovery pipeline (abstract page opened; NEW).
   Four-stage pipeline (catalogue cut, ML ensemble, citizen science, expert grading). Completeness of the comprehensive search is 0.73 (+0.08, -0.15) for grade A and 0.34 (+0.05, -0.06) for grade A+B. The abstract says grading is subjective and that inspector bias is calibrated. The page did not mention injection tests or what is released.
   What it asks of me: completeness with asymmetric errors, quoted per grade class, and a statement of how human grading bias was handled. My reading: my own vetting is partly visual, so I should say how many people looked and whether the grading was blind to the detector score.

3. arXiv:2611.15883, Euclid Collaboration (Lines and others) 2026, DR1 ECLIPSE A, strong lens catalogue overview (abstract page opened; already in docs).
   15,072 candidates in about 2000 deg2. Search covered 68 million of about 900 million sources that passed a catalogue cut. A search snippet says an expert-graded recovery gave 96% (290 of 303) for "sure" lenses and that the authors call this an upper limit on completeness for the full lens population (snippet only, UNVERIFIED). The abstract page gave no formal selection function and no download location.
   What it asks of me: state the parent sample (how many sources passed which cut) before any completeness number, and say whether the recovery number is an upper limit.

4. arXiv:2512.05899, Euclid Collaboration (Lines and others) 2025, Q1, "From simulations to sky" (abstract page opened; already in docs).
   A network trained on simulations recovers up to 92% of simulated lenses at 100% purity, but only 50% completeness at 24% purity on real Euclid data. Adding real lenses and non-lenses raises the expected yield by 25 to 30%. The page did not say whether code or models are released.
   What it asks of me: report completeness and purity on real data and not only on simulations, as a pair at a stated threshold. This is the same simulation-to-sky gap I noted in round 41.

5. arXiv:2603.28580, Euclid Collaboration (Ecker and others) 2026, Q1 Discovery Engine F, bright and low-redshift lenses (abstract page opened; NEW).
   72 extra lenses (38 grade A, 34 grade B) because an earlier Gaia-based pre-selection removed bright low-z lenses; adds more than 10% to the sample. The gap was found only after extensive visual inspection. No completeness number on the page, no release location.
   What it asks of me: list every pre-selection cut and test what it removes. For me that is the MER flags, the Gaia cross-match and the magnitude cut; each could remove real targets in the same way.

6. arXiv:2610.42009, Pagés Navarrete 2026, CNN search for ultra-short-period planets in TESS, blends among real false positives (abstract page opened; NEW).
   AUC 0.97 against catalogued eclipsing binaries falls to 0.50 when the negatives are real false positives rejected by follow-up. At least 42% of 145 real false positives are blends. The author says a detector alone is insufficient and quotes 435 unresolved candidates, 20 flagged, 19 of them false positives. Single author, not a guideline.
   What it asks of me: test the detector on real look-alike negatives (lenses, spirals, mergers, artefacts), not on easy negatives, and report the false-positive count after each vetting stage.

7. arXiv:2502.08222, Buchner and Fotopoulou (Nature Reviews Physics 6, 535, 2024; arXiv submission dated 12 Feb 2025), "How to set up your first machine learning project in astronomy" (abstract page opened; NEW).
   Guidance on defining the problem and on workflows that verify, characterise and calibrate ML models. The abstract gives no specific metric or release rules. A search snippet says it fixes terms that astronomers and ML people use differently (for example precision and false-positive rate) and asks for completeness and false-positive rate to be stated up front (snippet only, UNVERIFIED).
   What it asks of me: define purity, precision and false-positive rate in one sentence each, and keep the same meaning throughout. This is the nearest thing to a guideline I found; it is not from 2026.

8. Venue pages (opened this round):
   a. RNAAS, journals.aas.org/research-notes (page opened). Lists null results among accepted items. 1,500 words or fewer and one figure or table (a snippet from another page said 1,000 words, so the limit needs a second check). Not peer reviewed, moderated by the AAS lead editor. The page says nothing about data or code. It carried a notice that new submissions pause until January (the year was not clear to me, UNVERIFIED).
   b. OJAp, astro.theoj.org/for-authors (page opened, but the fetch returned only the title; the scope text came from a search snippet). Snippet: a paper is on topic if and only if it suits the astro-ph section of arXiv; submissions go to referees after a topic check; no simultaneous submission. No null-result rule seen, UNVERIFIED either way. No code or data policy seen.
   c. MNRAS Letters, academic.oup.com/mnrasl (page opened). It says MNRAS Letters has closed and new Letters are an article type within MNRAS, following the MNRAS author guidelines. From search snippets and a third-party guide (not official, UNVERIFIED): Letters limited to five pages, 200-word abstract, and a data availability statement is mandatory for MNRAS articles.
   What it asks of me: nothing about null results at MNRAS or OJAp that I could confirm. RNAAS is the only venue with an explicit line, and it is too short for a full survey write-up. My reading: a short RNAAS note could carry the headline limit, while a full paper goes to a journal that peer-reviews upper limits, with the question put to the editors before submission.

## Grep results, which ids are new

Checked against docs/*.md:

- Already in docs: arXiv:2503.15324, arXiv:2512.05899, arXiv:2611.15883.
- New this round, abstract page opened: arXiv:2611.15886, arXiv:2603.28580, arXiv:2610.42009, arXiv:2502.08222.
- Seen only in a search snippet, NEW: none of the ids I list above is snippet-only. Also seen in snippets and not opened: arXiv:2503.15325 (SLDE B, selection function and training sets, NEW) and arXiv:2611.00224 (in LITERATURE.md; snippet says 64% completeness as a lower limit for a CNN plus visual chain, UNVERIFIED).
- Word "Zenodo" already appears in docs/FAINT_END.md, docs/LITERATURE.md and docs/LITERATURE_ROUND_41.md; I did not check in what context.

## Not found

- A 2026 guideline or community standard for reporting false-positive rates of ML detectors in astronomy. Searches returned only the items above. This may be a search gap; UNVERIFIED.
- A Euclid or comparable rare-object paper that reports an empty candidate list with an injection-recovery upper limit. All Euclid items I opened found candidates.
- Official text on null results at OJAp and MNRAS.
- Whether the Euclid lens papers release their selection code or trained models. The abstract pages do not say.

## Write-up checklist (my own list)

- Parent sample: state the footprint, the number of sources, and every pre-selection cut (MER flags, Gaia cross-match, magnitude) with a test of what each cut removes (refs 3, 5).
- Completeness: give a number with asymmetric errors, per class of injected system, and say that it is an upper limit if it is (refs 2, 3). Keep the bracket 0.3 to 0.8 and show how the limit changes across it.
- Injection and recovery: describe how planted systems were made and where they were placed on real cutouts, and report the real-data recovery next to the simulation-only recovery (ref 4).
- False positives: list real look-alike negatives used (lenses, spirals, mergers, artefacts) and the count of survivors after each stage (ref 6). Define purity, precision and false-positive rate once (ref 7).
- Human grading: number of graders, blind or not to the detector score, how disagreement was handled (ref 2).
- Release: candidate table, including rejected near-misses, with a DOI (Zenodo, as in ref 1); the injection catalogue; the exact code version and run configuration; the data release and tile ids used.
- Null-result framing: put the limit 3 / (A x C) in the abstract with the bracket, say that an empty list is the result, and name what a positive detection would have needed.
- Venue: ask OJAp and the MNRAS editors whether they take a null-result survey before submitting; consider RNAAS only for a short companion note (check the current submission window and word limit).

## Index lines

## Round 45 (2026-12-19): reproducibility and public-release practice for a null-result survey paper

Eight entries at abstract or journal-page level, no full texts; new ids opened: arXiv:2611.15886, arXiv:2603.28580, arXiv:2610.42009, arXiv:2502.08222; already in docs: arXiv:2503.15324, arXiv:2512.05899, arXiv:2611.15883. Euclid DR1 lens search reports completeness 0.73 (+0.08, -0.15) for grade A and 0.34 for grade A+B, and Q1 shows simulation-trained recovery of 92% falling to 50% completeness at 24% purity on real data. A 2026 TESS paper shows AUC falling from 0.97 to 0.50 when negatives are real false positives. No 2026 false-positive reporting guideline found (UNVERIFIED, may be a search gap); no Euclid empty-list null-result paper found. RNAAS names null results explicitly (1,500 words or fewer, not peer reviewed); OJAp and MNRAS show no null-result rule I could read; MNRAS Letters is now an article type within MNRAS. Short write-up checklist at the end. Details in docs/LITERATURE_ROUND_45.md.
