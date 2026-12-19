# Literature round 46 (2026-12-19): tile overlaps, duplicate sources and flat-sky separations in catalogue-based pair counts

Question: what is best practice for counting close pairs in a catalogue that is built from overlapping tiles (Euclid MER tile overlaps, object-ID dedup, mosaic edges), how large is the error of a flat-sky separation against a spherical one at the separations I use, and does the Euclid documentation say whether MER has a flag or a unique object_id across tiles? Does any of this change my dedup (geometric, 0.2 arcsec midpoint match) or my 57 pairs per deg2?

Method and limits. Web searches by topic, then the arXiv or documentation page for most items. For each item I say whether I opened the page or only saw a snippet. The fetch tool summarises pages, so "opened" means the summary of the page text, not that I read it myself; the two big MER papers came back in chunks of 100,000 characters and I asked for specific passages only. Nothing here is a full read. Anything I could not confirm is marked UNVERIFIED. Statements that start "my reading" or "my arithmetic" are mine. I grepped every id against docs/*.md and I read the dedup code in scripts/scan_dr1.py and scripts/collect_pairs.py (no edits).

## Result in one line

MER is built so that the same object should not appear in two tiles: each tile is processed on an extended area that overlaps its neighbours by about 2 arcmin, but the catalogue is delivered only for a core area, and core areas of two tiles do not overlap (Q1 MER paper, Sect. 3.1). I found no statement that OBJECT_ID is unique across tiles, and no edge-of-tile flag. The only number for leftover duplicates is the DR1 release note, already in docs (about 1e-5 of sources). So tile-overlap duplicates cannot explain more than a tiny part of my row counts. My geometric dedup is not wrong, but it is probably catching something other than MER duplicates (see the reading under item 2). A flat-sky separation with cos(dec) is accurate to better than 1e-4 arcsec at 1.2 arcsec for any dec below 89 degrees (my arithmetic), so the flat-sky versus spherical question does not matter at my scales. My 57 pairs per deg2 does not change.

## References

1. arXiv:2503.15305, Euclid Collaboration (Romelli and others) 2025, Q1, the MERge Processing Function (HTML page opened in two chunks, Sect. 3.1 and 8 passages read through the summariser; already in docs).
   Sect. 3.1: extended tile areas overlap, tile centres step by 30 arcmin on a 32 arcmin extended tile, so the overlap is 2 arcmin. Detection and measurement run on the extended area, but "the catalogue output is delivered only for the core area". Core areas are HEALPix indices (Nside 13 as I read the summary) and do not overlap; overlap pixels go to the tile that is farthest from its own border. A galaxy larger than 2 arcmin can extend past its tile, so the tile holding its centre is enlarged until it contains the whole galaxy (an example tile grows to 33 arcmin). Sect. 8: the source id is OBJECT_ID, shared by all catalogues of the step. The summary found no sentence that says OBJECT_ID is unique across tiles and no edge flag. Sect. 9 only says that border tiles with a low FILLING_FACTOR (tiles not fully observed) have worse astrometry and depth.
   Changes my dedup: no. It says the catalogue should not hold a source twice, so duplicates from overlap should be rare. Changes 57 per deg2: no.

2. arXiv:2611.17832, Euclid Collaboration 2026, DR1, the MERge processing (HTML page opened, characters 0 to 200,000 of about 217,700 through the summariser; already in docs).
   Sect. 2.1.1: Wide tiles have an extended area of 32 x 32 arcmin; Deep tiles 17 x 17 arcmin with centres 15 arcmin apart, giving a 2 arcmin overlap. Deep core areas are HEALPix at Nside 8192; the text I got gave no core definition for Wide tiles. Sect. 2.1.2: 164,526 large objects (above 2 arcmin) are catalogued, special tiles are defined for them, but none was processed in DR1. Sect. 2.2 and 7.1.1: tiles are defined independent of the observations, so border tiles can be partly covered (one example at about 52%; 7,803 of 8,887 DR1 tiles, 88%, are above 80% coverage). The summary reported no description of duplicate handling across tiles, no OBJECT_ID uniqueness statement and no edge flag. The flags it lists are DET_QUALITY_FLAG, SPURIOUS_FLAG and POINT_LIKE_FLAG. The last 17,700 characters were not read (a reference list in one chunk).
   My reading about my own numbers: docs/FAINT_END.md has 6929 rows against 6011 unique pairs, which is 918 repeats or 13%, and attributes them to overlapping tiles. If MER delivers core areas only, repeats of that size are not expected from MER itself. The same note says that no pair closer than 0.3 arcsec crosses tiles in the cone test. So the 13% more likely comes from my own scan (overlapping cutouts or cones returning the same rows) than from duplicate MER sources. This is my guess and UNVERIFIED; it can be tested by checking whether the repeat rows carry the same OBJECT_ID pair from the same tile.
   Changes my dedup: no, but it changes what I should say about it in the write-up (see checklist).

3. DR1 Explanatory Supplement, MER release note 15.3.7 (already in docs/LITERATURE.md line 289 as VERIFIED in an earlier round; I did not reopen it this round and a search for it returned nothing new, so treat the wording as quoted from my own earlier note).
   About 1e-5 of DR1 sources are duplicates from tile borders. They arise because deblending is decided by the position of the parent cluster, so a blend split in two tiles can put children in both. The proposed fix drops duplicates that have DEBLENDED_FLAG = 1 in at least one tile; duplicates with DEBLENDED_FLAG = 0 in both tiles are hard to remove.
   My arithmetic: DR1 has 880,955,708 unique sources (search snippet from the DR1 photometry validation paper, arXiv:2611.16825, snippet only, UNVERIFIED), so 1e-5 is about 9,000 rows over about 14,000 deg2, which is under 1 per deg2. Only a duplicate that lands within 0.2 arcsec of its twin and sits next to a third source would add a false pair, so against 57 per deg2 this is negligible. The one case that matters is a duplicate of a real pair member: it creates a second copy of the pair or a spurious triple. My dedup requires the same midpoint, the same separation (0.02 arcsec) and the same two fluxes (relative 1e-3), so a re-measured duplicate with a slightly different flux would survive. That would be a pair counted twice, at a rate far below 1 per deg2. Changes my dedup: no, but the flux condition is the strictest part and the one a re-measured duplicate could fail.

4. arXiv:2503.15335, Euclid Collaboration 2025, Q1, census of dwarf galaxies (snippet only; the fetch of the PDF failed because the file was too large; already in LITERATURE.md).
   A search snippet says the MER catalogue of each tile leaves out sources in an edge region 60 arcsec wide, to avoid duplicates in the overlaps. UNVERIFIED, and it does not match item 1 (a 2 arcmin overlap with core areas, not an edge cut). It may be that paper's own description of the Q1 data. If it is right, a 60 arcsec strip on each side means pairs inside 60 arcsec of a tile border would be cut from both tiles only if the strip is removed from both, which I could not confirm.
   Changes my dedup: no. It is a reason to run the test below.

5. 2MASS catalog generation, handling of duplicate sources in scan overlap regions, IRSA documentation page (page opened; NEW; no arXiv id, URL irsa.ipac.caltech.edu/data/2MASS/docs/supplementary/catalog_final/criteria/duplicates.html).
   The rule was purely geometric: match within a radius under 3.5 arcsec (expected final value under 2), keep the detection closest to the scan centre line, or near corners the one farthest from its nearest edges. Quality of the detection was not allowed to override the geometric choice. Sources within 10 arcsec of scan edges are excluded. Galaxies are never merged. The page does not describe protection of real close pairs and lists "marginal multiples" (position match, brightness mismatch) as an open case.
   What it asks of me: nothing to change. Dedup by geometry only is standard practice and my rule is the same kind, only tighter (0.2 arcsec rather than a PSF-scale radius). The open case in the last sentence is the same one I handle by also requiring equal separation and fluxes.

6. Hudelot and others 2012 style CFHTLS stacked images and catalogues, arXiv:1101.1084 (snippet only; NEW). The authorship and year are not confirmed by me, UNVERIFIED.
   Snippet: inside overlap regions objects within 0.5 arcsec are treated as the same source and the second entry is removed; outside overlaps all sources are kept.
   What it asks of me: dedup applies only where tiles overlap, so one can restrict the match to pairs found in different tiles. I could add that condition (the tile id is in my rows) and it would stop two genuinely different but similar pairs in one tile from being merged. At 57 per deg2 the chance of two different pairs with the same midpoint, separation and fluxes is zero, so no change is needed.

7. Smith and others, UKIDSS Large Area Survey near-infrared proper motion catalogue, arXiv:1311.1227 (abstract page opened and says nothing on duplicates; a search snippet says the authors used the distribution of pair separations before and after dedup and found that nearly all close pairs were in different frames, taken as a sign of overlap duplicates; snippet only, UNVERIFIED; authorship not checked; NEW).
   What it asks of me: a cheap diagnostic. Plot the pair-separation histogram and split it into pairs whose two members come from the same tile and pairs from different tiles. A spike at separations near zero in the different-tile class is a duplicate signature. My cone test already did a version of this (0 or 1 pairs under 0.3 arcsec per cone, none across tiles), so this is a repeat on the full list.

8. All-Sky Portable catalogue, arXiv:1705.05434 (abstract page opened; it does not mention duplicates; a search snippet says an annulus method separates duplicates from real doublets and that the removal radius must sit beyond the point where both are equally frequent on the sky; snippet only, UNVERIFIED; NEW). RACS-mid, arXiv:2311.12369 (snippet only, NEW): duplicates flagged when the separation is below the mean PSF major axis, and sources within 2 arcmin of image boundaries are avoided.
   What it asks of me: the crossover idea is useful. My 0.2 arcsec tolerance is far below any real pair separation I keep (minimum 0.3 arcsec), so the choice sits on the safe side of the crossover for MER, whose positional repeatability should be tens of mas (the 10 mas figure in the DR1 paper is for tiles with FILLING_FACTOR above 0.5, per the summary).

## Flat-sky against spherical separation

I found no paper on this for catalogue pair searches. The search returned CMB and cosmic shear flat-sky papers (for example arXiv:2306.02993, arXiv:2307.13768, snippets only, not relevant to point-pair separations) and general notes saying the error grows with separation and toward the poles. I did the numbers myself (Python, great circle by haversine against a flat form, pair on a diagonal; my arithmetic, checked once, no second method):

- Flat form with cos(dec) taken at the first source, separation 1.2 arcsec: error 2e-13 arcsec at dec 0, 7e-7 at dec 30, 2e-6 at dec 60, 7e-6 at dec 80, 7e-5 at dec 89.
- Same at 0.2 arcsec: 2e-8 at dec 30, 2e-7 at dec 80, 2e-6 at dec 89.
- Flat form with cos(dec) taken at the mean dec of the two sources: under 1e-8 arcsec at 1.2 arcsec up to dec 89.
- At 60 arcsec (the tile-edge scale) the first-source form errs by 2e-3 arcsec at dec 30, 5e-3 at dec 60 and 0.02 at dec 80.

The Euclid deep fields sit at about dec +65 (EDF-N) and about -48 and -49 (EDF-F, EDF-S), so the error is below 1e-5 arcsec. The real risk is not the flat-sky approximation but a missing cos(dec), which at dec 65 would stretch the RA offset by 2.4. In my code scripts/collect_pairs.py uses cos(dec) at the new row's dec in a flat form, and dedup_rows in scripts/scan_dr1.py uses unit vectors (chord length), so both are fine at these scales. close_pairs itself I did not read.

## Note on my own code (added after reading close_pairs)

The statement above that the flat-sky error is negligible holds when cos(dec) is taken at each source. `close_pairs` in `src/infinity_hunt/catalogues.py` takes cos(dec) once, at the median declination of the patch (`k = cos(dec0) * 3600`). On a 0.40 deg tile that is a scale error in RA of about tan(dec) times the offset from the patch centre, up to roughly 0.8% at dec -49 and more near +65. A separation of 1 arcsec is then off by up to a few hundredths of an arcsec in the RA direction. That moves the 0.3 and 2.0 arcsec cut edges by about that much and changes the pair count by about one percent at most (my estimate, not measured). It does not change the limit, but the docstring promise of "a few arcmin" does not match the 0.40 deg tiles, and no test pins the cut edges.

## Where my numbers stand

- Geometric dedup, 0.2 arcsec midpoint, same separation and same fluxes: kept. It is the same kind of rule as 2MASS and CFHTLS, and it is tighter than those.
- 57 pairs per deg2: unchanged. It uses the 6011 unique pairs, and the repeats removed (918) are most likely from my own overlapping scans, not from MER. The area side (union of circles, not the sum) was already checked in docs/RESULTS.md.
- Pairs that straddle a core boundary. My arithmetic: for a square core of side 0.5 deg and a random pair orientation, the chance that a pair of separation s crosses a boundary is about 4s/(pi x side), which is 8.5e-4 for 1.2 arcsec and 1.1e-3 for 1.6 arcsec. If I search each tile on its own and not on a cone, I lose about 0.1% of pairs. Negligible, but a cone query would not have the problem at all. I assumed a 30 arcmin core, which is from the tile step in item 1 and not from a DR1 statement.

## Not found

- A statement that OBJECT_ID is unique across tiles, in Q1 or DR1. Only "shares the OBJECT_ID with all other catalogues of the step" (item 1). UNVERIFIED either way. A direct test: count repeated OBJECT_ID values in my merged scan output.
- An edge-of-tile flag in MER. None in the passages I read (items 1 and 2). The border-related quantity is FILLING_FACTOR, which is a tile-level number, not a per-source flag.
- The Wide-tile core-area definition and overlap in DR1 (the text I got only gave Deep: 2 arcmin).
- Literature on flat-sky error for pair counts. Probably it is too small a point to be written down; UNVERIFIED that it is absent.
- The ESA DR1 documentation page that carries release note 15.3.7 was not reachable in this round.

## Write-up checklist (my own list)

- Say that MER delivers core areas only, with a 2 arcmin overlap of extended areas (item 1), and that a residual duplicate rate of about 1e-5 is quoted in the DR1 release note (item 3).
- Say how many repeat rows my scan produced (918 of 6929) and what caused them. Check the cause first (same OBJECT_ID pair, same tile or not), then state it. Do not call them tile-overlap duplicates until that check is done.
- Report the pair-separation histogram split into same-tile and different-tile pairs (item 7); a clean different-tile class supports the dedup.
- State that separations use unit vectors or cos(dec) at the mid dec, and that the flat-sky error is below 1e-4 arcsec at my scales (flat-sky section).
- Optional, not needed for 57 per deg2: restrict the dedup match to pairs from different tiles (item 6).

## Grep results, which ids are new

Checked against docs/*.md:

- Already in docs: arXiv:2503.15305, arXiv:2611.17832, arXiv:2503.15335, arXiv:2611.16825 (snippet only this round).
- New this round, page opened: 2MASS duplicates page (no id), arXiv:1705.05434 (abstract only, no duplicate content on the page), arXiv:1311.1227 (abstract only, no duplicate content on the page).
- New, snippet only: arXiv:1101.1084, arXiv:2311.12369, and the flat-sky cosmology papers arXiv:2306.02993 and arXiv:2307.13768 (not used).
- Also not in docs and not opened: arXiv:2612.00329 (VISTA Ks-band imaging of the Euclid Deep Field South; a snippet says it merged overlapping tile detections and removed 128,473 duplicate rows; a different survey, UNVERIFIED).

## Index lines

## Round 46 (2026-12-19): tile overlaps, duplicate sources and flat-sky separations in catalogue-based pair counts

Eight entries at page-summary or snippet level, no full texts; new: 2MASS duplicate-handling page (opened), arXiv:1311.1227 and arXiv:1705.05434 (abstracts opened, no duplicate content), arXiv:1101.1084 and arXiv:2311.12369 (snippets only); already in docs: arXiv:2503.15305, arXiv:2611.17832, arXiv:2503.15335. MER processes extended tiles with a 2 arcmin overlap but delivers core areas only, so duplicates should be rare (about 1e-5 per the DR1 release note, already in docs); no statement found that OBJECT_ID is unique across tiles and no per-source edge flag (UNVERIFIED either way). The 918 repeat rows in the pilot (6929 against 6011) are probably from my own overlapping scans and not from MER, to be checked. Flat-sky error with cos(dec) is under 1e-4 arcsec at 1.2 arcsec up to dec 89 (my arithmetic); the real risk is a missing cos(dec). Dedup (0.2 arcsec midpoint, same separation and fluxes) and 57 pairs per deg2 unchanged. Details in docs/LITERATURE_ROUND_46.md.
