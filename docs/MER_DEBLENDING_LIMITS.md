# MER deblending limits for close pairs (19 Dec 2026)

Question: how close can two sources be before MER merges them into one entry, and does any primary source say so?

Tags: [read] means I read it in the source text. [inferred] means my own reasoning, not from a source. [not read] means I saw it only as a snippet or did not open it.

## Result
I found no published minimum separation, no flux-ratio dependence and no deblending failure rate for MER at 0.3 to 2 arcsec. This is "not found in the sources I read", not "does not exist". My completeness at these separations is therefore an assumption.

## What is published about close-pair separation
- [read] Q1 MER paper (arXiv:2503.15305, Sect. 4.3): ASTErIsM is DBSCAN plus a modified DENCLUE. Its parameters were tuned on the True Universe simulation by minimising over- and under-deblended counts against the truth segmentation map. One parameter is the typical scale of the sources blended in a cluster, the other is a convergence criterion for the centres. No values, no separation, no flux ratio, no completeness-versus-separation curve are given.
- [read] Q1 Fig. 5 (Sect. 4.3): the failures shown are a galaxy next to two bright stars and spirals that are partly over-deblended. Nothing on close faint pairs.
- [read] DR1 MER paper (arXiv:2611.17832, Sect. 2.3 and 6.1): deblending runs separately in VIS and NIR and is merged afterwards. The wide data look over-deblended, the deep data under-deblended. No separation limit. I read only the first 200,000 of about 217,000 characters.
- [read] The original ASTErIsM paper (arXiv:1609.06728, Sect. 2.2): DENCLUE splits close sources even with a large flux difference, with a kernel width of about 0.1 of the maximum blend radius, and the example pair is a few pixels apart. It gives no minimum separation and no deblending completeness. The numbers in its Sect. 8 are for morphology classification, not for deblending.
- [read] SE++: the main paper (Kummel+ 2020) is not on arXiv, so I did not read it. The ADASS paper (arXiv:2212.02428) has no deblending text. SEXTRACTORPP_VET.md already says SE++ only detects and has no scale option.
- [not read] Euclid blending papers from the science working groups, the Romelli+ 2026 reference, the MER DPDD pages.

[inferred] MER merges an unresolved pair into one entry without any flag. For comparable fluxes I would guess the floor lies around 0.3 to 0.5 arcsec. The VIS PSF is about 0.16 arcsec wide and the segmentation filter is 2.4 px, which is 0.24 arcsec. Unequal flux ratios should be worse. My injection with a peak finder (31 Dec, docs/RESULTS.md) gives only an upper bound for this.

## What DEBLENDED_FLAG means
- [read] DR1 product card: "flag marking if the object was originally blended with another one".
- [read] DR1 COSMOS photometry paper (arXiv:2611.16825, footnote 11): 0 means unaffected. 1 means contaminated by neighbours in the detection image and then split by ASTErIsM, with SE++ doing the detection.
- [read] Q1 MER paper, Sect. 8.2: the flag comes from a blended parent, and it is an input to the spurious classifier.
- [inferred] The flag marks sources that were split. It cannot mark a split that was missed. So it tells me nothing about pairs MER merged, which are exactly the pairs I am looking for.

## What the COSMOS validation paper does and does not show
Paper: arXiv:2611.16825, arXiv v1 of 12 Nov 2026. I read the full text. I did not view the figures, and the legend numbers come from text extraction.

It shows:
- [read] Euclid DR1 MER photometry compared with COSMOS2025. Match radius 0.1 arcsec, galaxies only, S/N above 10 in the JWST bands (Sect. 4.2).
- [read] Matched deep sources: about 40 % have DEBLENDED_FLAG=1 for the spec-z sample (3632 of 8614) and about 20 % for the photo-z sample (about 14.6k of 69.7k). Bright and large sources blend more.
- [read] The deep catalogue has fewer spec-z matches than the wide one, which the authors blame on a "suboptimal deblending configuration". A test reprocessing with a new ASTErIsM configuration fixed one example (Fig. 9). A fuller analysis is announced for DR2.
- [read] Flagged sources have larger flux offsets, strongest for APHOT.

It does not show:
- [read, keyword search] No analysis below 2 arcsec, no flux-ratio dependence, no pair counts, no count of missing COSMOS2025 sources, no over-deblending rate.
- [inferred] A 0.1 arcsec match on bright galaxies cannot measure close-pair completeness. The 40 % and 20 % are fractions of matched sources, not fractions of true pairs recovered.

## Two possible truth sets for a completeness test
No test is done yet. Each set covers a different separation range.

### A. Gaia DR3 pairs above 0.5 arcsec
- [inferred] Gaia sources with a neighbour at 0.5 to 2 arcsec. Gaia itself is only complete above about 1 to 1.5 arcsec. I would guess thousands of pairs in the 63 deg2 of Q1 at G below 20.
- Recipe: match Gaia to MER at 0.3 arcsec. For each Gaia pair with separation s and 17 < G < 20, check whether two distinct MER ids lie within 0.3 arcsec of both members. The share, binned in 0.25 arcsec steps of s, is the recovery.
- Caveat: these are stars, and bright ones saturate VIS. The result is a point-source upper bound for galaxies.

### B. COSMOS2025 below 0.5 arcsec
- [read] COSMOS2025 is the COSMOS-Web catalogue: 0.54 deg2, more than 700,000 sources, released June 2025 (arXiv:2506.03243), download at https://cosmos2025.iap.fr/.
- [read] It overlaps DR1: 19 of 60 deep tiles and 8 wide tiles. MER has 477,600 deep and 200,201 wide sources in that area. This replaces my earlier note that I could not confirm an overlap. Q1 has no COSMOS field [not read, only a search snippet].
- [inferred] JWST resolves pairs down to about 0.1 to 0.2 arcsec, so this is the only truth set deeper than VIS.
- Recipe: cone-search MER in the COSMOS box, match to COSMOS2025 at 0.2 arcsec, take COSMOS2025 pairs at 0.1 to 0.5 arcsec, and count the share that has two MER ids. Deep data cover only the 19 tiles.
- [not checked] Where to download the DR1 MER catalogue (probably ESDC or IRSA).

[inferred] Not useful: SDSS and DESI quasar pairs. Below 2 arcsec they are almost only lenses. The Q1 lens catalogue (arXiv:2503.15324) is selected from the same VIS images, so it is a sanity check at best.

## Consequence for my limit
Completeness at 0.3 to 2 arcsec stays an assumption until I run one of the truth-set matches above, because the injection run of 31 Dec used a peak finder and is only an upper bound for MER. The upper limits I quote scale with it.

Basis: zero events, 95% upper limit of 3.0 on the count, over 120 deg2 effective area (Q1 15 + DR1 pilot 105), limit = 3/(120 x completeness). The Q1 15 is my own count and cannot be re-run because the logs are gone, see decision 3 in docs/DECISIONS_NEEDED.md.

| Assumed completeness | Limit per deg2 |
|---|---|
| 0.3 | 0.083 |
| 0.5 | 0.050 |
| 0.8 | 0.031 |

I should report the limit as a function of completeness and not pick one value. Order of work: Gaia first for 0.5 to 2 arcsec, COSMOS2025 for the range below 0.5 arcsec, and an injection run to check both and to cover flux ratios (run on 31 Dec with a peak finder).
