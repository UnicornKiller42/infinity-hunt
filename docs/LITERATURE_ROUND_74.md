# Literature round 74 (2026-12-31): new work since round 72, and a public ring search in Euclid DR1 outside arXiv

Question: has anything appeared since 20 Dec 2026 on the Infinity galaxy, the Cosmic Owl, figure-eight or double-ring collisions, ring searches in Euclid Q1 or DR1, or direct-collapse black hole candidates in ring mergers?

Method and limits. All searches were run on 31 Dec 2026. I used web searches, the arXiv API with title and abstract keywords, and public pages on alphaxiv.org and github.com. The fetch tool summarises pages, so "page opened" means I saw the page through that summary. I read no paper text in full and ran no code. I grepped docs/ for the new names and ids before adding them. An arXiv keyword search only sees arXiv, and round 72 searched mainly there, which is probably why it missed the item below.

## Result in one line

The new item is an unrefereed, AI-assisted series by Jason Peyton that lists 1,428 ring-shaped galaxies in Euclid DR1, including 11 systems where both galaxies of a close pair are said to look like rings; this is the closest public overlap with my search that I know of, so round 72's "no dedicated ring paper" no longer holds.

## References

1. Jason Peyton, "The Peyton Survey II: 575 ring-shaped galaxies in Euclid's first data release", alphaxiv.org/abs/2612.peyton-survey-2-euclid-ring-galaxies (page opened; NEW; not on arXiv, an API search for "Peyton Survey" gave 0 results; not peer reviewed). The page showed submission on 27 Dec 2026, version 7.
   Euclid shape-score cuts kept about 41,000 galaxies with usable cutouts, a Zoobot ranking ordered them, and an AI model picked and classed the rings. Two further blind passes of the same model called 415 clear and 160 doubtful. The page says no professional astronomer has checked the list. Half the rings are under 4.5 arcsec long. Within 30 kpc, 12% of rings have a neighbour against 5% of ordinary galaxies, but non-ring galaxies chosen with the same shape cuts have a similar neighbour rate to the rings within 50 kpc (27% against 26%). Eleven close pairs have both galaxies looking like rings.
   What it asks of me: cross-match these 11 pairs, and the full ring list, against my candidates and flagged lists before I say anything about novelty. Double-ring pairs are not automatically figure-eights, and the page does not use the words figure-eight or double ring.

2. github.com/ogienet/peyton-survey, repository README and data_release_2 README (both pages opened; NEW).
   The data_release_2 folder has ring_galaxies.csv (575 rows, with positions, Euclid object id, tile and a partner column), ring_partners.csv (13 systems: 11 with two rings, 2 with a disc seen from the side) and neighbor_counts.csv. The README says the list is far from complete and that the first cuts kept only 39 of the 180 collisional rings of the JHMW atlas in this area (see round 57 for that atlas). Licence CC BY 4.0, with CC BY-NC 3.0 IGO for the Euclid pictures. The README also says an AI model ran the searches and drafted the texts.
   What it asks of me: the 39 of 180 figure is a warning about shape-score pre-selection in general. It is their number for their cuts and says nothing measured about my pipeline. I did not get the rows of ring_partners.csv: the page showed only its header, and I did not download the file. So the positions, separations and redshifts of the pairs are unread (UNVERIFIED).

3. Jason Peyton, "The Peyton Survey V: 853 more ring-shaped galaxies in Euclid's first data release", alphaxiv.org/abs/2612.peyton-survey-5-euclid-ring-galaxies (page opened; NEW; not peer reviewed).
   A second search with models trained on the first rings and on atlas objects adds 667 clear and 186 doubtful candidates, 1,428 in total with paper II. 13 may be lenses. Rings with off-centre, on-ring or unclear cores have a neighbour within 50 kpc in 24.9% of cases against 15.3% for controls, but disturbed non-ring galaxies are also high at 20.2%. The page does not mention pairs of two rings.
   What it asks of me: include this list in the same cross-match.

4. github.com/macrogrants/skydex, pull request 3612 (page opened; NEW).
   The 575-ring list was also entered into a third-party catalogue repository on 25 Dec 2026. The description says SIMBAD, 11 VizieR catalogues and two recent lens lists were not checked.
   What it asks of me: nothing beyond item 1. It shows the list was public by 25 Dec. The counts of earlier-listed objects there (16, and 14 possible lenses) differ from the paper page (23 and 12), so versions differ and I should quote the version I use.

## Nothing new

- Infinity galaxy and Cosmic Owl: arXiv API search and one web search showed no paper after those already in docs.
- Direct-collapse black holes with collisions, mergers or rings: the newest relevant API entry, arXiv:2612.35148, is already in docs.
- Figure-eight or head-on systems on arXiv since 19 Dec: none seen. A date-limited search for ring, collision, off-nuclear and two-nuclei words returned 7 entries, none on collisional systems.
- Euclid on arXiv: the newest results of a ring, merger, pair and dual AGN search (first part of the feed, back to November) add nothing on rings or mergers since 20 Dec.

## Also seen, not opened

arXiv:2612.27207 (Bhatt and others, 16 Dec 2026, diagnostics of black hole seeding channels), seen as an API summary only; nothing in it that I saw concerns ring mergers. alphaxiv also lists further Peyton Survey papers on bent galaxies, strange galaxies in one Reticulum field and lens candidates, seen as search titles and README lines only.

## Index lines

- LITERATURE_ROUND_74: unrefereed, AI-assisted Peyton Survey (alphaxiv and github.com/ogienet/peyton-survey, Dec 2026) lists 575 plus 853 ring candidates in Euclid DR1, with 11 close pairs where both galaxies look like rings; pair positions not read, cross-match with my candidates still to do. Nothing else new on the Infinity galaxy, figure-eights or direct-collapse candidates.
