# No figure-eight collisions found in about 120 square degrees of Euclid

Draft. Markers like [pending: decision N] point to docs/DECISIONS_NEEDED.md.

## Abstract

I searched about 120 deg2 of Euclid Q1 and DR1 for figure-eight head-on collisions like the Infinity galaxy and found none. The 95% limit is 3.0 / (A x C) for area A and completeness C: 0.050 per deg2 at C = 0.5, and 0.083 to 0.031 for C from 0.3 to 0.8 [pending: decision 11]. C is assumed, not measured [pending: decision 2]. The limit holds for cores above about 3 uJy, flux ratio 3 or less, separation 0.3 to 2 arcsec. The Q1 area cannot be re-run [pending: decision 3], and the DR1 scoring had a leak [pending: decision 9].

## Motivation

The Infinity galaxy, my template, has two ringed cores and was found by eye (van Dokkum et al. 2025a). Li et al. (2026) describe it as the Cosmic Owl, a twin collisional ring system. Van Dokkum et al. put one supermassive black hole between the nuclei and later find active ones in both nuclei (2025b), as Li et al. do.

A quick check in December 2026 showed me no refereed search or rate. There is an unrefereed, AI-assisted list of Euclid DR1 ring candidates, the Peyton Survey. Its second paper lists 575 ringed galaxies and 11 close pairs in which both look like rings, and a later paper brings the total to 1,428 candidates. Such a pair need not be a figure eight. I have not matched these lists, so I claim no novelty [pending: decision 16].

## Data and method

I use Euclid Q1 in the three Deep Fields (Euclid Collaboration: Aussel et al. 2026a) and 430 scored DR1 wide-survey tiles covering 105 deg2 (Euclid Collaboration: Aussel et al. 2026b). The validated DR1 wide area is about 1900 deg2 (Euclid Collaboration: Tereno et al. 2026), but I have not run it all [pending: no decision listed].

For the Q1 area of about 15 deg2, I weighted each search circle by the share of its pairs inside the image tile I read. The logs are gone. The circles with a second-pass result cover 26.1 deg2 as plain geometry, including unsearched ground, and the published Q1 area is 63.1 deg2 (57.8 after the masks in Bisigello et al. 2025) [pending: decision 3].

I start from the MER catalogue (Euclid Collaboration: Romelli et al. 2026). In DR1 I keep pairs 0.3 to 2 arcsec apart with PSF flux of at least 3 uJy per member and flux ratio at most 3, without cuts on spurious or quality flags. Q1 used a 1 uJy floor and no ratio cut, so it includes every pair passing the DR1 cuts.

A convolutional network, trained on figure eights planted into real backgrounds with half of the real pairs as negatives, scores a cutout of each pair. I looked by eye at every pair above a logit of 2.2.

In Q1 I scored 1753 pairs in EDF-N and 938 in EDF-F and EDF-S in the first pass and 2513 in the second, and flagged 137, 115 and 248. The DR1 pilot has 6929 pair rows, about 6011 unique, of which 10 (13 rows) pass the threshold. Recall on held-out planted systems was 0.93 to 0.97 in Q1 runs and 0.86 and 0.95 for the two DR1 networks. These systems are about 0.64 to 2.6 arcsec apart, so recall for closer pairs is not measured [pending: decision 10].

## Result and limit

I found no figure eight. The flagged pairs are galaxy pairs, mergers, spirals, star overlaps, edge-on discs and artefacts, and none shows two rings touching. I judged all pairs alone and did not record whether I saw the network score [pending: no decision listed].

The DR1 result has two weaknesses. First, I split the pairs into halves before merging repeats from overlapping tiles, so a network could score a pair it had seen as a negative. The code is fixed, but the pilot has not been rescored [pending: decision 9]. Second, the flagged list depends strongly on the training run. Four runs on a different sample of 6163 total-flux pairs flagged 19 to 29 pairs each. Of 55 flagged at least once, 32 were flagged in only one run and 5 in all four. I have not looked at them [pending: no decision listed]. A single run, as in the pilot, is not a stable candidate list.

With no detection and no background, the one-sided 95% Poisson limit is 2.9957 events, rounded to 3.0.

| Completeness C | Q1 only, 15 deg2 (per deg2) | Total, 120 deg2 (per deg2) |
| --- | --- | --- |
| 0.3 | 0.67 | 0.083 |
| 0.5 | 0.40 | 0.050 |
| 0.8 | 0.25 | 0.031 |

Both columns use my Q1 area [pending: decision 3]. With flat priors on C (0.3 to 0.8) and on the rate, the limit is 0.055 per deg2, and 0.059 with a prior flat in log C [pending: decision 11].

For a lifetime of 45 Myr and redshifts 0.9 to 1.4, the total limit corresponds to 1.0e-8 per Mpc3 and a formation rate of 2.3e-7 per Mpc3 per Gyr. The lifetime is the Infinity galaxy's time since collision (38 Myr in Li et al. 2026, about 50 Myr in van Dokkum et al. 2025a), not a measured visibility window, and the rate limit scales inversely with it. That formation rate is about 0.2% of a rounded major merger rate of 1e-4 per Mpc3 per Gyr for massive galaxies (Duncan et al. 2019). Few mergers can make two rings, so this is a weak test. I found no published figure-eight lifetime.

## Completeness

Completeness is the network recall times the share of real figure eights that MER lists as a close pair, which is neither measured nor published. I guessed 0.5 before testing the catalogue step, 0.8 is an upper bound from idealised planted systems, and 0.3 is untested pessimism.

Two injection tests on 745 real DR1 cutouts replaced the MER deblender with a simple peak finder. With Gaussian cores, 82 to 96% of pairs from 0.6 to 2 arcsec were split into two sources, falling below 0.6 arcsec to 69% for flux ratios of 2 to 3. With Sersic cores, with and without rings, 0.90 to 0.99 are recovered from 0.3 to 2 arcsec and 0.20 to 0.48 from 0.2 to 0.5 arcsec. These bound MER from above, so I keep C = 0.5.

MER may lose close pairs. Ulivi et al. (arXiv:2508.19494) report that it is not effective for binary sources below 0.8 arcsec at flux ratios above 2. In a shuffle test on four cones with total fluxes, the catalogue has far fewer pairs below 0.5 arcsec than chance would give. Tests with real Gaia pairs [pending: decision 2] and JWST-resolved COSMOS pairs [pending: decision 6] are not run. A completeness below 0.3 would put the limit above 0.083 per deg2.

## What the search cannot see

The Infinity galaxy itself fails my cuts. The deep MER catalogue lists it as three sources with PSF fluxes of 0.26, 0.50 and 0.16 uJy, 6 to 19 times below my DR1 floor and also below the Q1 floor. On total detection flux they are 7.3, 5.5 and 1.8 uJy. The closest two are 0.299 arcsec apart, just under my window, and the third is still below 3 uJy. So the limit says little about objects this faint, and the share of brighter figure eights is unknown. I have built neither a faint-end nor an image-based search [pending: no decision listed].

The pair list depends on the flux definition. Total flux gives 35,264 unique pairs, about six times as many as PSF flux. Apart from the run test above on its brighter pairs, I have not scored them [pending: decision 12]. Many tight ones may be one galaxy split in two, and I have not measured that share [pending: decision 13]. The DR1 area also counts a field with 78% of PSF fluxes missing as searched, so the DR1 part of the limit is optimistic by an unmeasured amount.

A detection needed two catalogue entries passing the cuts, a logit above 2.2 and two clear rings. A planned X-ray and radio check never ran on a real candidate, and the wide surveys over my DR1 patch are too coarse to separate nuclei about 1.2 arcsec apart.

## Release and venue

The code is under the MIT licence and the text under CC BY 4.0. DR1 data are under CC BY-NC 3.0 IGO. Whether I may publish coordinates and fluxes is open [pending: decision 5]. No candidate table, injection catalogue or archive DOI is released yet [pending: no decision listed]. The planned venue is Research Notes of the AAS [pending: decision 14].

## Acknowledgements

This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026 (https://doi.org/10.57780/esa-d079c51). It also uses Euclid Q1 data, obtained through IRSA. One injection test used GalSim (Rowe et al. 2015).

## References

- Bisigello et al. 2025, Euclid Collaboration, Q1 little red dots, arXiv:2503.15323
- Duncan et al. 2019, ApJ 876, 110, arXiv:1903.12188
- Euclid Collaboration: Aussel et al. 2026a, Q1 overview, A&A 711, A1, arXiv:2503.15302
- Euclid Collaboration: Aussel et al. 2026b, DR1 overview, arXiv:2611.16510
- Euclid Collaboration: Romelli et al. 2026, Q1 MERge, A&A 711, A4, arXiv:2503.15305
- Euclid Collaboration: Tereno et al. 2026, DR1 surveys, arXiv:2611.17040
- Li et al. 2026, ApJ 999, 40, arXiv:2506.10058
- Peyton 2026, The Peyton Survey II and V, not peer reviewed, alphaxiv.org/abs/2612.peyton-survey-2-euclid-ring-galaxies and alphaxiv.org/abs/2612.peyton-survey-5-euclid-ring-galaxies
- Rowe et al. 2015, Astronomy and Computing 10, 121
- Ulivi et al. 2025, arXiv:2508.19494
- van Dokkum et al. 2025a, ApJL 988, L6, arXiv:2506.15618
- van Dokkum et al. 2025b, ApJL 990, L48, arXiv:2506.15619
