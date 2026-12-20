# Literature round 53 (2026-12-19): release templates and Euclid/IRSA data-use terms for a small null-result project

Question: how should I package the candidate list, the injection-recovery scripts and a reproducible environment (Zenodo DOI, GitHub release, pinned requirements, container or conda lock)? What do ESA and IRSA require for acknowledgement, citation and derived products, and what is the Euclid DR1 acknowledgement text? The aim is to fill section 9 of docs/WRITEUP_OUTLINE.md, which is thin.

Method and limits. Web searches by topic, then the page itself for most items below. The fetch tool summarises pages, so "page opened" means I saw the page text through the summary; "snippet" means a search-result summary only. I read no PDF in full. I ran no code and edited no existing file. I grepped every arXiv id against docs/*.md. Anything I could not confirm at the source is marked UNVERIFIED. I am not a lawyer, and what the licence allows for a derived table is my reading, not advice.

## Result in one line

ESA publishes the DR1 acknowledgement sentence, a credit line, a DOI and a logo rule on its DR1 credits page, and it says nothing about derived products. IRSA gives a shorter Q1 sentence plus one DOI per product, also with nothing on derived products. For the code, the AAS policy asks for both a paper citation and a Zenodo version DOI, and GitHub reads CITATION.cff. I found no source that tells an astronomer how to pin the environment (conda lock, container); that part of my checklist rests on general practice, not on a reference.

## References

1. ESA, "Euclid DR1 Data License and Credits", cosmos.esa.int/web/euclid/dr1-data-credits (page opened).
   Licence CC BY-NC 3.0 IGO, "open and free for non-commercial use". Credit line: "ESA Euclid/Euclid Consortium/NASA/DR1-2026". For scientific publications the sentence is "This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026," followed by the DOI https://doi.org/10.57780/esa-d079c51; add the DOI to the bib file and cite it in the text; a LaTeX form with \url{} is on the page. For other uses (for example images from different processing): "Data from ESA Euclid/Euclid Consortium/NASA/DR1-2026." Websites that present research based on Euclid data, or tools that work with it, must display the ESA Euclid logo. Also cite the DR1 papers that describe the products used. If ESA Datalabs is used, cite Navarro and others (2024) and add the Datalabs sentence. Derived products: the page gives no rule; the summary says to check the linked terms and conditions or ask the Euclid helpdesk (UNVERIFIED whether those terms say more).
   What it asks of me: this exact sentence and DOI in the acknowledgements, the DR1 papers for MER and VIS in the references, and a question to the helpdesk about the candidate table.

2. ESA, "Euclid Q1 Data Licence and Credits", cosmos.esa.int/web/euclid/q1-data-credits (page opened).
   Same structure for Q1: CC BY-NC 3.0 IGO, credit line "ESA Euclid/Euclid Consortium/NASA/Q1-2025", sentence "This work has made use of the Euclid Q1 data from the Euclid mission of the European Space Agency (ESA), 2025," plus DOI https://doi.org/10.57780/esa-2853f3b, plus the Q1 papers for the products used, plus the logo rule for websites and tools. No derived-product rule on the page.
   What it asks of me: I use Q1 in the three deep fields and DR1 for the pilot tiles, so I need both sentences with the right year and DOI. Reusing the Q1 DOI for DR1 would be wrong.

3. IRSA, Euclid Q1 overview, irsa.ipac.caltech.edu/data/Euclid/docs/overview_q1.html (page opened).
   If Q1 data come from the IRSA archive: cite the journal article, cite the appropriate DOI(s), and include "This work has made use of the Quick Release (Q1) data from the Euclid mission of the European Space Agency (ESA)." The page lists 28 DOIs under the prefix 10.26131/IRSA, one per product group (MER mosaics, MER catalogues, PHZ, SPE, visibility masks). A search snippet gave 10.26131/IRSA602 for the MER catalogue (not matched on the page, UNVERIFIED). The summary says the page names no terms for derived products and points to the IRSA user guide and the ESA Explanatory Supplement. The page does not name the journal article; the search snippet suggests arXiv:2503.15302, already in docs.
   What it asks of me: record which route I used for each product (ESA archive or IRSA), and give the IRSA product DOI for each Q1 table I used. Whether the ESA and IRSA wording can be combined or one replaces the other is not stated (UNVERIFIED); I would give both.

4. ESA, "Euclid Data Release DR1", cosmos.esa.int/web/euclid/data-release-dr1 (page opened).
   Each release has its own credit lines and DOI; users should acknowledge the people involved and give the necessary citations. The summary lists DR1-Foundation as 12 November 2026 and full DR1 as 16 June 2027. A search snippet gave a DR1 release date of 21 October 2026 and DR1 papers cite the earlier date, so the dates conflict and I do not trust any of them yet (UNVERIFIED). Data access is through the Euclid Science Archive and the Euclid Data Space; the page did not mention IRSA for DR1 (UNVERIFIED either way).
   What it asks of me: say in the release which DR1 product (Foundation or full) and which tiles I used, and the retrieval date.
   Open conflict: DR1 papers cite two different DOIs. The ESA credits page and arXiv:2611.15890 and arXiv:2611.15891 use 10.57780/esa-d079c51; one search hit for arXiv:2611.17519 (ultracool dwarfs) used 10.57780/esa-ab289b7 (snippet only, UNVERIFIED which is for what). I follow the ESA credits page and recheck it on the day I submit.

5. AAS Journals, "Policy statement on software", journals.aas.org/policy-statement-on-software/ (page opened).
   Recommends an open source licence and archiving the published version of the code on Zenodo or FigShare for a DOI and long-term access. For citation, ideally both: the article that describes the software and a software DOI for the exact version used. Software may be listed in a \software section (AASTeX 6 macro). ASCL and the Software Citation Station are named for finding preferred citations. A search snippet adds that the AAS data editors review 90 to 100% of submissions for data content and software citation (UNVERIFIED on the page). The page does not make a code release mandatory.
   What it asks of me: a version DOI for the exact code behind the quoted limit, and a \software line.

6. GitHub Docs, "About CITATION files" (page opened), plus Zenodo's GitHub integration (search snippets only; help.zenodo.org returned 404 when I tried it).
   GitHub: a CITATION.cff in the repository root on the default branch gives a "Cite this repository" link with APA and BibTeX output; type: dataset gives a data citation; a preferred-citation block can point to the paper. The example has cff-version, message, authors with ORCID, title, version, doi and date-released. Zenodo (snippets, third-party guides, UNVERIFIED against Zenodo's own docs): publishing a GitHub release creates a Zenodo record; each release gets a version DOI and there is one concept DOI for all versions; Zenodo cites the specific version by default; a DOI cannot be reserved before the release, so the DOI can only be put into CITATION.cff and the paper after the first release; if both .zenodo.json and CITATION.cff exist, Zenodo may use only .zenodo.json and ignore the other, so the two must agree.
   What it asks of me: tag the release, let Zenodo mint the DOI, then add the DOI to CITATION.cff and README in a later commit (or a second release), and keep the author and title fields identical in both metadata files. The candidate table should be a separate Zenodo deposit (type dataset), not only a file in the code release, so it has its own DOI.

7. arXiv:2610.00528, Van-Lane, Broekgaarden, Katz and others (89 authors) 2026, "Best practices in software citation" (abstract page opened; NEW).
   Based on a NASA-funded workshop in April 2026. Software citation is inconsistent and rarely machine-actionable; the paper proposes changes by theme (culture, norms, infrastructure, AI-assisted research) and sees journals and publishers as the main lever. The page gave only the abstract, so I do not know the specific rules.
   What it asks of me: nothing concrete that I could read. It supports citing every package I used (astropy, PyTorch and so on) with the preferred citation, not only my own code.

8. arXiv:2406.04405, Wagg, Broekgaarden and Van-Lane 2024, "Streamlining and standardizing software citations with The Software Citation Station" (abstract page opened; NEW).
   A public website and tool that gives the correct citation and acknowledgement text for astronomy software packages and writes them into a bib file. The AAS policy points to it.
   What it asks of me: run my list of dependencies through it once at the end and paste the output into the acknowledgements.

Also seen, not counted above:

- arXiv:2111.12574, Allen 2021, "Citation method, please? A case study in astrophysics" (abstract opened; NEW). Of 135 code sites examined, only 41% had any citation information, and ASCL's outreach with CodeMeta and CITATION.cff did not raise adoption. It tells me that a CITATION.cff alone will not make people cite the code; the README should also give the citation line in plain text.
- arXiv:1609.00037, Wilson and others 2016, "Good Enough Practices in Scientific Computing" (abstract opened; NEW). General advice on project layout, data management, version control and manuscripts, written for newcomers. I did not read the text, so I cannot say what it says about environments (UNVERIFIED).

## Grep results, which ids are new

Checked against docs/*.md:

- Already in docs: arXiv:2611.15890 (DR1_DEEP_AREA.md, LITERATURE.md, LITERATURE_ROUND_50.md), arXiv:2611.16510, arXiv:2503.15302. arXiv:2611.15888 is in LITERATURE.md; I did not open it.
- New this round, abstract page opened: arXiv:2610.00528, arXiv:2406.04405, arXiv:2111.12574, arXiv:1609.00037.
- New, seen in a snippet only: arXiv:2611.17519, arXiv:2611.15891 (in the DOI discussion, not opened), arXiv:1905.05116 (hit in the AAS search, not opened, no claim made).
- "Zenodo" is already in docs/FAINT_END.md, docs/LITERATURE.md and docs/LITERATURE_ROUND_41.md and 45; this round adds the version-DOI mechanics.

## Not found

- Any source on pinned requirements, conda-lock or containers specific to astronomy. My search for it returned only the Wilson paper. The environment items in the checklist below are my own practice, not from a reference.
- Official DR1 terms on redistributing derived catalogues or cutouts. Both ESA pages and the IRSA page are silent. CC BY-NC allows non-commercial sharing of adaptations with credit as I read it (UNVERIFIED), but I would not rely on that for cutouts.
- The Zenodo help pages themselves (404). All Zenodo statements above come from third parties.
- A confirmed DR1 release date (three dates seen).

## Additions for my release checklist (docs/WRITEUP_OUTLINE.md section 9)

Section 9 now lists code version, run configuration, tile ids and the candidate table. I would add:

- Acknowledgement block: the ESA DR1 sentence with the DR1 DOI, the Q1 sentence with the Q1 DOI, the IRSA Q1 sentence if I used IRSA, the credit line "ESA Euclid/Euclid Consortium/NASA/DR1-2026" under any figure with Euclid pixels, and the DR1 and Q1 papers for MER and VIS. Recheck the DR1 DOI on the credits page on the day of submission.
- Licence: CC BY-NC 3.0 IGO stays attached to Euclid data. No DR1 or Q1 pixels in the public repo (already in STATUS.md). Cutouts of candidates go in figures only. Ask the Euclid helpdesk in writing whether a candidate table with coordinates and fluxes may be published under CC BY 4.0, and keep the answer in docs/.
- Candidate table: its own Zenodo deposit, type dataset, with coordinates, MER object ids, tile id, score, flag level, my grade and the reason for rejection, including near-misses. Say that grading was done by one person and whether the score was visible (the open item in section 9).
- Injection catalogue: its own deposit or part of the same one, with the random seed, the host cutouts' tile ids (not the pixels), the injected parameters and the recovered flag per source.
- Code: GitHub release with a tag, open source licence, CITATION.cff, README with the citation in plain text (Allen 2021), Zenodo enabled before tagging, DOI added afterwards, .zenodo.json and CITATION.cff kept consistent. Cite both the note and the version DOI (AAS policy).
- Environment (my practice, no source): pinned requirements with exact versions, a conda lock file or a container image digest, the Python and PyTorch versions, the model weights file with its hash, and a one-command script that rebuilds the figures and the limit from the tables. Say in the README that the pixel step needs Euclid data the user must download under the ESA terms.
- Software citations: run all dependencies through the Software Citation Station and add a \software line.
- Retrieval record: archive (ESA or IRSA), product name, retrieval date, DR1 stage (Foundation or full).
- Logo: if I put results on a web page, show the ESA Euclid logo.

## Index lines

## Round 53 (2026-12-19): release templates and Euclid/IRSA data-use terms for a small null-result project

Eight entries plus two side notes, all at page or abstract level, no full texts; Zenodo statements are from third-party snippets (help.zenodo.org gave 404). New ids opened: arXiv:2610.00528, arXiv:2406.04405, arXiv:2111.12574, arXiv:1609.00037; snippet only: arXiv:2611.17519, arXiv:2611.15891, arXiv:1905.05116; already in docs: arXiv:2611.15890, arXiv:2611.16510, arXiv:2503.15302. ESA DR1 credits page: CC BY-NC 3.0 IGO, credit line "ESA Euclid/Euclid Consortium/NASA/DR1-2026", sentence "This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026," plus DOI 10.57780/esa-d079c51, logo for websites, DR1 papers to be cited, nothing on derived products. DR1 papers cite a second DOI (10.57780/esa-ab289b7, snippet, UNVERIFIED) and the DR1 date is given as 21 Oct 2026, 12 Nov 2026 (Foundation) and 16 Jun 2027 (full) in different places. IRSA Q1: shorter sentence plus one 10.26131/IRSA DOI per product (28 listed). AAS policy: Zenodo version DOI plus paper citation, recommended not mandatory. No astronomy source on conda lock or containers found. Checklist additions for WRITEUP_OUTLINE section 9 at the end of the file. Details in docs/LITERATURE_ROUND_53.md.
