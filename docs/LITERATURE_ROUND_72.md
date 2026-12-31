# Literature round 72 (2026-12-20): overlap and scooping risk for a Euclid search of collisional rings, figure-eight systems and close-pair mergers

Question: has the Euclid Consortium, any Euclid working group or any outside team announced or published a search for collisional ring galaxies, figure-eight or head-on collision systems, or close-pair mergers in Euclid data? Which publication rules apply to someone outside the Consortium?

Method and limits. All searches were run on 20 Dec 2026. I used web searches, the arXiv API (export.arxiv.org) with title and abstract keywords, and the ESA Euclid pages. The fetch tool summarises pages, so "page opened" means I saw the page text through that summary. I read no PDF in full. I ran no code and edited no existing file. I grepped every arXiv id against docs/*.md and skipped items that docs/LITERATURE.md and rounds 57 and 67 already cover. Anything I could not confirm at the source is marked UNVERIFIED. An arXiv keyword search can only show what is already posted. It cannot show what a team is preparing, so the result below is a lower bound on the risk.

## Result in one line

I found no announced or published Euclid search for figure-eight or head-on collision systems, and no dedicated collisional-ring paper. The closest items are two Q1 pair or merger papers that are already in my docs, one anomaly-detection paper that found 202 rings, and a DR1 lens paper whose appendix flags about 20 ring-like objects with companions. The Euclid papers-in-preparation list is not public in the form I asked for, and the Consortium working group pages could not be opened, so the real risk from inside the Consortium stays unknown.

## References

1. arXiv API keyword search, Euclid with "ring galaxies", "collisional ring", "head-on", "figure-eight", "double ring", sorted by date, 20 Dec 2026, export.arxiv.org/api/query (opened, three hits).
   Only arXiv:2609.36096 (Sreejith and others, anomaly detection, already in LITERATURE.md and rounds 57 and 67) touches Euclid rings. arXiv:2210.00498 is a reinforcement-learning paper named EUCLID and has nothing to do with the survey. arXiv:2202.12776 (Wilde and others 2022, lens detection) uses "double rings" for lens configurations in simulated Euclid data, not for collisions. No hit uses "figure-eight" or "head-on" for Euclid data.
   What it asks of me: the exact phrase "figure-eight" is unclaimed on arXiv as of today. I should recheck it before any public release.

2. arXiv API keyword search, Euclid with "close pairs", "pair fraction", "merging galaxies", "dual AGN", "galaxy collision", 20 Dec 2026 (opened, first 100,000 characters of 138,000 only).
   Nine results, six read. Euclid-specific ones are arXiv:2604.13170 (Mezcua, Q1 dual AGN), arXiv:2511.02988 (Fabricius, secondary nuclei) and arXiv:2508.19494 (machine-learning search for dual and lensed AGN at sub-arcsec separations), all already in my docs. arXiv:2612.29068 (Liang and others, 17 Dec 2026, Roman pathfinder, close-pair fraction at z of 5 to 10, Euclid DR1 only as ancillary data) is already in LITERATURE_ROUND_35.md. The last three results were cut off and I did not read them (UNVERIFIED).
   What it asks of me: nothing new here. Pairs at 20 to 51 kpc (Mezcua) and sub-arcsec dual AGN with a quasar host (arXiv:2508.19494) do not cover galaxy-galaxy figure-eights at about 10 kpc.

3. arXiv API keyword search, Euclid with "interacting galaxies", "polar ring", "ring galaxy", "galaxy interactions", "galaxy mergers", submitted 1 Sep to 20 Dec 2026 (opened).
   One result only: arXiv:2609.36096 again, already known. No new paper in the last three months matches.
   What it asks of me: no new competitor appeared since September.

4. ESA, "Euclid Q1 Papers", cosmos.esa.int/web/euclid/q1-papers (page opened).
   Three titles relevant to me: La Marca and others, "First Euclid statistical study of galaxy mergers" (Q1 XVII, arXiv:2503.15317), Magliocchetti and others, close encounters and radio activity (arXiv:2511.02970), Fabricius and others, secondary nuclei (arXiv:2511.02988). All three are already in LITERATURE.md. No title on ring galaxies, collisions or dual AGN beyond Mezcua, and nothing marked "in preparation". The page has no arXiv ids; I matched them by title.
   What it asks of me: the published Q1 list does not contain a competing search. It also does not contain a papers-in-preparation list.

5. ESA, "Euclid DR1 Papers", cosmos.esa.int/web/euclid/dr1-papers (page opened).
   No DR1 title on ring galaxies, collisions, mergers, close pairs, dual AGN or multiple nuclei, and none marked "in preparation". The nearest morphology item is arXiv:2611.16109 (Dunn and others, Bayesian 3D shape inference of star-forming galaxies, NEW, title only, not opened), which is about intrinsic shapes. arXiv:2611.15891 (Bergamini, NISP spectroscopy of arcs and multiple images) is about lensing and is irrelevant.
   What it asks of me: nothing in the DR1 list overlaps today.

6. Euclid Collaboration, DR1 ECLIPSE A, arXiv:2611.15883 (via search snippet only; already in LITERATURE.md from an earlier round).
   The snippet says an appendix flags about 20 objects with ring-like morphology and empty centres, all with a nearby companion, which the authors say makes a collisional ring more likely than a lens. I opened that appendix in an earlier round (see LITERATURE.md), but I did not reopen it today.
   What it asks of me: this is a Consortium group that will see collisional rings as lens contaminants and may write them up. It is a source of overlap for single rings, not for figure-eights.

7. arXiv:2609.36096, Sreejith and others 2026 (search snippet and API abstract, already in LITERATURE.md and rounds 57 and 67).
   The abstract says a hybrid search of 10,000 Euclid cutouts gave 799 unusual objects including 202 visually classified ring galaxies. A web summary says the paper states that no dedicated Euclid ring catalogue exists and that twelve objects were first labelled collisional rings. I did not reread the paper today.
   What it asks of me: it is the only outside paper in Euclid data that names rings, and it does not look for figure-eights.

8. Euclid Consortium Publication Policy, pubs.euclid-ec.org/public/ (page opened, 104,000 characters read in two parts).
   It covers publication, acknowledgement, citation and style rules for the Consortium and lists 294 papers, plus papers marked "For submission to Astronomy and Astrophysics" and "Submitted to Astronomy and Astrophysics". Authorship is tiered by multi-year contribution; authors opt in; Consortium members review papers internally. It does not use the words member and non-member and says nothing about outside authors using public data. Some Q1-titled entries have no "Euclid Collaboration:" prefix, and the page does not say who they are.
   What it asks of me: nothing binding. It confirms that the policy is an internal one. The "For submission" section is the only forward-looking list on the Consortium side; I did not go through its titles for my keywords (UNVERIFIED), and I recommend that as the next check.

9. ESA, "Euclid Science Team Public Documents", cosmos.esa.int/web/euclid/est-publications (page opened).
   Seventeen documents. The LE1 publication policy (EUCL-ESAC-ME-8-003) and the proprietary data-sharing memo (EUCL-EST-ME-8-015, amended 2024-09-30) are described as covering Consortium members before public release. The Q1 scope memo (EUCL-EST-ME-8-007) was not readable: the PDF came back as binary and the summary gave nothing (UNVERIFIED). A web search summary says that memo describes Q1 as the first use of nominal-mission data by researchers outside the Consortium, which I could not confirm in the file.
   What it asks of me: the memos govern proprietary data. The public releases have no such restriction on the pages I saw.

10. ESA, DR1 Data License and Credits, cosmos.esa.int/web/euclid/dr1-data-credits, and "For Euclid Scientists", cosmos.esa.int/web/euclid/for-euclid-scientists (both opened; the credits page was already used in round 53, the second page is new).
   Neither page sets any rule for outside users beyond licence (CC BY-NC 3.0 IGO), credit line, DOI, citation of the DR1 papers for the products used, and the logo on websites and tools. Neither mentions Consortium review or approval before an outsider publishes. The second page points to a Questions and Helpdesk page for Q1 and DR1 and keeps the Mission Database, Wiki and Livelink behind logins.
   What it asks of me: I need no permission to publish. Round 61 already found this; today's pages agree.

## Not found

- The Euclid Consortium science working group pages for Galaxy Evolution and Active Galactic Nuclei. www.euclid-ec.org returned a certificate error twice (hostname not in the certificate), and a web search for the pages returned only papers. I have no description of what either group plans (UNVERIFIED, not read).
- A "Euclid Q1 papers in preparation" list or a DR1 equivalent. ESA's Q1 and DR1 pages list published papers only. The Consortium page has a "For submission" section that I did not scan.
- Any announcement, abstract or talk title for a Euclid figure-eight, head-on or double-ring search. My searches cover arXiv titles and abstracts only; conference programmes, ADS-only entries and Euclid Consortium meeting abstracts were not searched.
- Anything for Euclid close-pair mergers beyond La Marca and others (Q1 XVII), Magliocchetti and others (Q1) and Fabricius and others (Q1). A DR1 merger or pair paper may exist in the Consortium's internal pipeline; nothing public shows it.

## What this means for my plan

- Scooping risk from outside the Consortium looks low for the figure-eight and head-on part: no paper, no abstract, no listing.
- The risk is higher for single collisional rings and for merger or pair counts on DR1, because Consortium groups already work with ring-like objects in the lens appendix (arXiv:2611.15883) and with merger catalogues on Q1 (arXiv:2503.15317). A DR1 follow-up on these is plausible, but I have no evidence for it.
- The Consortium has no rule that stops me from publishing with public Q1 or DR1 data. It has an internal review that applies to its own members.
- Cheap checks before I post anything: repeat the arXiv API search for the words above in the week of release; scan the "For submission" section of pubs.euclid-ec.org/public/ for titles on rings, mergers and pairs; try euclid-ec.org again later for the working group pages; ask the helpdesk whether a Consortium paper on interacting galaxies in DR1 is planned (they may not answer).

## Index lines

## Round 72 (2026-12-20): overlap and scooping risk, Euclid ring, figure-eight and close-pair searches

Ten entries at page or API level, no full texts. No new competing arXiv paper found; new ids seen and not read: arXiv:2611.16109 (title only), arXiv:2210.00498 and arXiv:2202.12776 (irrelevant keyword hits). Working group pages (euclid-ec.org certificate error) and the Euclid Q1 scope memo (binary PDF) UNVERIFIED; the "For submission" list on pubs.euclid-ec.org not scanned. Publication policy at page level: internal to the Consortium, silent on outside users; ESA credits pages require only licence, credit line, DOI and citations.

Update 31 Dec: round 74 found an unrefereed ring list for Euclid DR1 outside arXiv, so the statement above about a dedicated ring paper no longer holds.
