# Literature round 59 (2026-12-19): published Euclid VIS number counts against my source density of 1.0e4 per deg2 above 3 uJy

Question: my catalogue count gives about 1.0e4 sources per deg2 with flux_vis_psf >= 3 uJy in the DR1 MER wide catalogue, and a search snippet implied 2.75e4. Which is closer to what has been published, what does the Q1 MER and VIS literature say about I_E counts, and what random-pair expectation at 0.3 to 2 arcsec follows from each? This is the open item in docs/PAIR_DENSITY_CHECK.md, docs/DECISIONS_NEEDED.md and section 2 of docs/WRITEUP_OUTLINE.md.

Method and limits. Web searches, then the page itself or the PDF text for the items below. For arXiv:2503.15303 I read the PDF text locally (pdftotext) around the counts passage and the depth passage. The MER paper (arXiv:2503.15305) and the Euclid overview (arXiv:2405.13491) exceeded the fetch size limit, so I saw only the abstract page of the MER paper and a search snippet for the overview. I ran only a few lines of arithmetic and edited no existing file. Anything I could not confirm at the source is marked UNVERIFIED. I grepped the ids against docs/*.md: arXiv:2503.15303 is the one the notes already cite from a snippet, the others are listed per item.

## Result in one line

The 30 per arcmin2 at I_E = 24.5 is real and I read it. It is 1.08e5 per deg2 for galaxies to I_E = 24.5 in the Q1 deep-field stacks, not a count above 3 uJy. My 3 uJy cut is I_E = 22.70, not 24.5 as some notes say (24.5 is 0.575 uJy). To get from 1.08e5 at 24.5 to a count at 22.7 I need a count slope, and I found no published I_E slope. With the usual range of 0.25 to 0.40 dex per mag the count at 22.7 comes out at 2.1e4 to 3.8e4 per deg2, so 2.75e4 is the better-supported number and 1.0e4 looks low by a factor of about 2 to 4. That is a scaling estimate of mine, not a published count above 3 uJy, so the gap stays open until a total-flux re-query.

## References

1. arXiv:2503.15303, McCracken and others (Euclid Collaboration) 2025, "Euclid Quick Data Release (Q1): VIS processing and data products" (abstract page opened, PDF text read in the relevant passage; already in the notes through a snippet).
   Sect. on catalogue counts (Fig. 22 in the text, I read the passage not the figure): "The cumulative galaxy counts at I_E = 24.5 are around 30 arcmin-2, meeting the general Euclid requirement." The catalogues "can be considered complete here, given that the counts turn over at much fainter magnitudes". The counts are for the four Euclid Deep Fields (EDF-N, -S, -F agree; the Dark Cloud field is lower because of dust), use the VIS and MER stacks, are compared with a COSMOS2020 version where I_E is computed from the SED, and the area used "does not account for area lost by bright stars or image artefacts". The turnover differs by about 0.2 mag between three- and four-exposure stacks. The stack depth quoted is I_E = 25.6 at 10 sigma in 1.3 arcsec apertures, against the requirement of 24.5. Whether the counts use MAG_AUTO or another magnitude: the search summary said MAG_AUTO, the passage I read does not say (UNVERIFIED). Whether the counts include stars: not stated in the passage ("galaxy counts"), so I do not know.
   What it gives me: one anchor, 30 x 3600 = 1.08e5 galaxies per deg2 to I_E = 24.5, from deep stacks. No count at 22.7, no slope, and nothing for the wide-survey exposure depth.

2. arXiv:2503.15305, Euclid Collaboration (Romelli and others) 2025, "Euclid Quick Data Release (Q1): From images to multiwavelength catalogues: the Euclid MERge Processing Function" (abstract page opened; PDF too large, not read; arXiv v4 exists).
   The abstract gives the Wide Survey limit I_E = 24.5 at 10 sigma and the 14,000 deg2 area, and no counts or densities. A search summary said Q1 has about 29.7 million sources over 63 deg2 (about 4.7e5 per deg2 over all magnitudes) and another Q1 paper said 39 million objects in the three fields; the two totals differ and I did not trace either (UNVERIFIED, snippet only).
   What it gives me: nothing quantitative for my cut. I have not read how flux_vis_psf is defined or how the spurious and point-like flags are meant to be used for counts; that remains the MER paper's job (UNVERIFIED).

3. arXiv:2405.13504, Atek and others 2024, "Euclid: Early Release Observations. A preview of the Euclid era through a galaxy cluster magnifying lens" (abstract page opened).
   Photometric catalogues of about 500,000 objects in two cluster fields, VIS 5 sigma depth of 27.1 to 27.3 AB. These are lensing cluster fields with deeper stacks, and the abstract gives no area, so I cannot turn the total into a density.
   What it gives me: nothing usable for a density at 22.7.

4. arXiv:2405.13491, Euclid Collaboration (Mellier and others) 2024, "Euclid. I. Overview of the Euclid mission" (appeared in a search; the PDF exceeded the fetch limit, not read, UNVERIFIED).
   I would expect the survey requirements and the design source density here, but I cannot quote it.

5. arXiv:2502.09802, Euclid ERO strong-lens search with CNNs (PDF came back as undecodable text, not read, UNVERIFIED). I did not find a density in it.

6. arXiv:2611.05484, "Euclid: Forecasting the number counts of bright line emitters in the Euclid Wide Survey and Euclid Deep fields" (title seen in a search only, UNVERIFIED). Line emitters, not I_E continuum counts; probably not useful.

7. Search hits for Q1 papers using the catalogue (snippets only, UNVERIFIED): arXiv:2503.15309 (Sersic fits; one summary mentions a sample of 1,312,068 galaxies after cuts including a point-like probability cut and I_E < 23, about 6 per arcmin2 over 63 deg2, so about 2.2e4 per deg2 at I_E < 23 after cuts), arXiv:2503.15312 (multi-modal foundation model), arXiv:2503.22497 (ultracool dwarfs), arXiv:2503.15335 (dwarf galaxies). I did not open them. If the 1,312,068 figure is right it is a published count near I_E = 23 of about 2e4 per deg2 after selection cuts, which sits between my two numbers and nearer 2.75e4 (on a 63 deg2 area; the 63 deg2 comes from the summary and I did not check it).

## Calculations (my arithmetic, no code beyond one script)

Flux to magnitude: AB = 23.9 - 2.5 log10(f / uJy). 3 uJy gives 22.70. I_E = 24.5 gives f = 10^((23.9 - 24.5) / 2.5) = 0.575 uJy. So the notes that say "3 uJy (AB about 24.5)" should read 22.7.

Anchor: N(<24.5) = 30 per arcmin2 x 3600 arcmin2 per deg2 = 1.08e5 per deg2.

Cumulative counts at 22.7 for an assumed cumulative slope alpha (N(<m) proportional to 10^(alpha m)), over the 1.8 mag between 22.7 and 24.5:

| alpha (dex/mag) | N(<22.7) per deg2 |
|---|---|
| 0.25 | 3.8e4 |
| 0.30 | 3.1e4 |
| 0.33 | 2.75e4 |
| 0.40 | 2.1e4 |
| 0.50 | 1.4e4 |

To reach 1.0e4 I need alpha = 0.57, to reach 2.75e4 alpha = 0.33. I did not read an I_E slope; the 0.33 comes from the HST ACS I-band value in docs/PAIR_DENSITY_CHECK.md (arXiv:astro-ph/0309077, snippet only), so the 2.75e4 is not independent of that assumption. A slope of 0.57 is steeper than I would expect for galaxies between I of 22.7 and 24.5 (my expectation, not sourced), which is why I lean to 2.75e4 over 1.0e4.

Reasons my 1.0e4 may be low, all untested: flux_vis_psf under-measures extended galaxies, so fewer sources pass 3 uJy than a total-flux cut; the 21 to 25% NaN rows were not corrected for; the wide-survey stacks are shallower than the deep stacks, though that matters little at 22.7; and the published counts are galaxies in deep stacks while mine include everything in the catalogue. Reasons the published number may be high for my cut: it is 22.7 in total flux, not in PSF flux; it may include stars or not; and the deep fields may be denser than the wide fields (UNVERIFIED).

## Random-pair expectation, 0.3 to 2 arcsec

For a source density n per deg2 and an annulus of inner radius r1 = 0.3 arcsec and outer radius r2 = 2 arcsec, the area is A = pi (r2^2 - r1^2) = pi (4 - 0.09) = 12.28 arcsec2 = 9.48e-7 deg2.

Poisson: the number of unrelated neighbours in the annulus around a given source has mean mu = n A. The chance of at least one is 1 - exp(-mu). Unique pairs per deg2 (each pair counted once) = n mu / 2 = n^2 A / 2. The flux-ratio factor of 0.56 (share of random pairs with flux ratio up to 3, from the notes, not measured) multiplies this.

| n (per deg2) | mu | P(>= 1 neighbour) | unique pairs per deg2 | with factor 0.56 | 57 found / expected |
|---|---|---|---|---|---|
| 1.0e4 | 0.0095 | 0.0094 | 47 | 27 | 2.1 |
| 2.75e4 | 0.026 | 0.026 | 358 | 201 | 0.28 |
| 1.08e5 (the all-galaxy count at 24.5, for scale only) | 0.10 | 0.097 | 5528 | 3095 | 0.018 |

Since the pair count grows as n^2, a factor 2.75 in density is a factor 7.6 in pairs. At n = 1.0e4 the 57 unique pairs per deg2 are about twice the expectation; at 2.75e4 they are about 3.5 times below it (the notes say about four, which used the older 24 to 32 range). I do not claim 57 is either an excess or a deficit until n is measured with a total-flux column.

## What I would change in the notes

- Replace "3 uJy (AB about 24.5)" by "3 uJy (I_E = 22.7)" wherever it appears. The 30 per arcmin2 belongs to 24.5.
- Say that the 30 per arcmin2 is a published number (arXiv:2503.15303, deep-field stacks, galaxies, area not corrected for masks), not only a snippet, and that the step from 24.5 to 22.7 is my own scaling with an assumed slope.
- Keep the statement that the density gap is open. The one-cone re-query with a total-flux column in docs/DECISIONS_NEEDED.md is still the way to settle it; I would add a count in I_E bins from 21 to 24.5 from the same cone, which gives a measured slope and a direct comparison to the Q1 curve.

## Not found

- Any published I_E number count in the wide-survey depth, or in bins brighter than 24.5, in the pages I could read.
- A published count of MER sources above a flux cut near 3 uJy.
- The text of the MER paper's counting sections, and the design source density in the Euclid overview.
- Whether the 30 per arcmin2 includes stars, and its magnitude definition.

## Index lines

## Round 59 (2026-12-19): published Euclid VIS number counts against my source density of 1.0e4 per deg2 above 3 uJy

Six entries, one read in the relevant passage (arXiv:2503.15303), three abstract-level, two unread (arXiv:2405.13491, arXiv:2503.15305 PDF; arXiv:2502.09802 undecodable). arXiv:2503.15303 states that the cumulative galaxy counts at I_E = 24.5 are around 30 per arcmin2 (1.08e5 per deg2) in the Q1 deep-field stacks, with a 10 sigma stack depth of I_E = 25.6 and mask area not corrected. 3 uJy is I_E = 22.70, not 24.5 (0.575 uJy). Scaling 1.08e5 to 22.7 with an assumed cumulative slope of 0.25 to 0.40 gives 2.1e4 to 3.8e4 per deg2 (2.75e4 at 0.33, from an HST slope, snippet only); 1.0e4 needs a slope of 0.57. So 2.75e4 is closer on this check, as my scaling not as a published count. Random pairs at 0.3 to 2 arcsec (area 9.48e-7 deg2, Poisson): mu = 0.0095 and 0.026, unique pairs 47 and 358 per deg2, with the 0.56 flux-ratio factor 27 and 201; 57 found is 2.1 times above or 3.5 times below. Snippet-only ids: arXiv:2503.15309, arXiv:2503.15312, arXiv:2503.22497, arXiv:2503.15335, arXiv:2611.05484. Details in docs/LITERATURE_ROUND_59.md.

**Note (20 Dec).** The random expectation of 47 per deg2 at n = 1e4 leaves out the flux-ratio factor of 0.56; with it the expectation is 27 (the table above has both). Round 51 also gives 1,086,556 sources with I_E <= 22.5 in 63 deg2, about 1.7e4 to 2e4 per deg2. At I_E = 22.7 (3 uJy) the density should be a bit higher, which supports the view that 1.0e4 is low.
