# Literature round 78: grading criteria and completeness of the eye step

Written 2026-12-31 for point 6 of docs/NOTE_REVIEW.md. I first read abstract and HTML pages as digests. On 2026-12-31 I checked the quoted numbers and attributions again against the text of those pages. "Confirmed" below means that I found the statement in the source text. This was a short search, not a systematic review.

## Strong lenses

**Euclid Early Release Observations lens search** ([arXiv:2408.06217](https://arxiv.org/html/2408.06217)).

- Grades are A (sure lens, clear features, no more information needed), B (probable, needs more information), C (features that can be explained without lensing) and X (not a lens). Confirmed.
- 41 experts in two independent teams of 22 and 19, inspecting 12,086 cutouts. Confirmed.
- A source is a non-lens if more than half vote against it. Otherwise the majority among A, B and C decides. Confirmed.
- Six mock lenses were mixed in without telling the graders. My search of the page found no recovery fraction for them. Confirmed.
- Team 1 found almost twice as many A and B candidates as Team 2. Confirmed.

**Euclid DR1 lens catalogue** ([arXiv:2611.15883](https://arxiv.org/html/2611.15883)).

- Grades A, B, C and X are defined in words, without numerical cuts. Confirmed.
- Citizens saw each object first (6 to 25 per object), then experts graded candidates (ten per candidate on average). Confirmed.
- Simulated lenses with S/N of about 10 or less typically had a cumulative recovery probability below 20%. A simulated lens counted as selected only with a final grade of A or B. Confirmed.
- For the search as a whole, completeness is 0.81 (+0.09, -0.17) for grade A and 0.43 (+0.07, -0.08) for A plus B. Confirmed.
- Of 549 known lenses in the footprint, 428 (78%) were recovered: 290 of 303 "sure" ones and 138 of 246 "possible" ones. Many losses happened at the citizen step. Confirmed.

**Rojas et al., a test of the graders themselves** ([arXiv:2301.03670](https://ar5iv.labs.arxiv.org/html/2301.03670)).

- 55 people graded a set of about 1,500 images with simulated lenses, known lenses, non-lenses and unlabelled objects. Confirmed.
- Four grades by stated confidence: certain (above 90%), probable (50 to 90%), probably not (2 to 50%) and very unlikely (below 1%). They are scored 1, 2/3, 1/3 and 0. Confirmed.
- Lenses with an Einstein radius below about 1.2 times the seeing, or arc S/N below about 25, are rarely recovered. About 20% are recovered at arc S/N 4 to 10. Confirmed.
- 105 duplicated images tested self-consistency. 73% of repeats got the same grade, and about 25% moved by one step (15% up, 10% down). Confirmed.
- The authors advise at least 6 independent graders. Some reach about 60% completeness at high purity, and others find about half as many lenses. Confirmed.

**Space Warps I** ([arXiv:1504.06148](https://arxiv.org/abs/1504.06148); abstract only). Simulated lenses and lens-free images were inserted into the stream at random, with feedback to the volunteers. From their performance on these, the stage 2 sample is expected to be over 90% complete and 30% pure. Confirmed.

## Ring galaxies

I found no ring search in what I read that measures the completeness of its visual step.

- A deep-learning ring search ([arXiv:2404.04484](https://arxiv.org/html/2404.04484v2)) describes a ring as a ring shaped pattern in the light distribution. It gives no visual checklist and no number of inspectors. The authors removed 37 ringed and 797 non-ringed galaxies by eye. Their 89% ring recall is for the network on a test set, not for a person. Confirmed.

I did not open the Galaxy Zoo ring catalogue or the polar-ring catalogues, so I cannot say what they did.

## Mergers

- Blumenthal et al. ([arXiv:1912.04371](https://arxiv.org/abs/1912.04371); abstract only) made mock SDSS g images of 446 simulated galaxy pairs. The visual signs were a close neighbour, stellar debris, disturbed discs and tidal features. These identify interacting galaxies about 45% of the time (38 identified and 47 missed interacting pairs). The abstract does not give the number of classifiers. Confirmed.
- Martin et al. 2022 ([arXiv:2203.07675](https://ar5iv.labs.arxiv.org/html/2203.07675)) shared about 8,000 mock images among 45 expert classifiers, so that each was classified by at least two people. About 600 of them were classified five times. Confirmed.

## What I take from this

The common tools are a written grade scale, mocks mixed in without labels, several independent graders and repeated images. My eye step has one grader and, so far, no written scale and no mocks. None of the numbers above transfers to my case. They are for other objects, images and people.

## Protocol for a blind test of my eye step

No network access and no CNN run should be needed. `~/ih-runs/dr1_total/npz` holds 462 local tile files, and `scan_dr1.py` stores `pairs` and `bg` cutouts in such files. I did not open them to check their contents. `scripts/blind_check.py` already makes numbered sheets with a closed key, so it is a good starting point. The planting script still has to be written.

1. **Fix the criterion before making any sheet.** A figure eight has two compact cores, each with ring-like light around it, and the two rings touch or cross between the cores.
2. **Fix the grades.** A: both rings are clear and they meet. B: two cores, one clear ring and signs of the second. C: an arc or halo that a merger or spiral arm could explain. X: none of this. "Found" means A or B. I report A alone as well.
3. **Plant 60 figure eights** into `bg` cutouts with `synth.py`. Use separations of 3 to 20 pixels (0.3 to 2 arcsec), flux per core of 100 to 1000 noise sigma and ring shares of 0.1 to 0.6. Scale the flux by the noise of each cutout. Draw them evenly over the separation and flux bins. The script blurs the plants to 0.20 arcsec FWHM, about that of the VIS mosaics, not to the 0.35 of the `synth.py` default.
4. **Add 240 unplanted real pairs** from `pairs` as fillers, and repeat 30 images (15 planted, 15 fillers) to test my consistency. That gives 330 pictures.
5. **Make the sheets look like the real review.** Same 64 pixel cutouts, stretch (`panel_image`) and panel size. Show only a random number, with no logit or ring value. A script with a fixed seed writes the key, and I do not open it, or look at planted examples first, until all labels are filled in.
6. **Grade in one or two sittings** and record the time. If I can, I ask two or more other people to grade the same sheets alone with the same written criterion.
7. **Score once.** E is the share of the 60 planted images graded A or B, with a Wilson 95% interval, also by separation, flux and ring share. I also report the share of fillers graded A or B and the share of repeats with the same grade. The criterion does not change after unblinding.
8. **Use it in the limit.** Multiply the completeness C by E, using the lower end of the interval for a cautious value.

With 60 of 60 found, the one-sided 95% lower bound on E is 0.95 (0.05 to the power 1/60). Bins with about 15 objects will only show large effects.

Limits of the test:

- It measures my eye on `synth.py` shapes, not on real figure eights.
- I know that plants are present, and 20% of the pictures are planted. I expect this to make me more alert than in the real review, so E is probably optimistic.
- It tests my eye now, not on the days of the original review.
- The original review saw only pairs that the network flagged. Without a network run, the plants are not filtered that way, so E is not conditional on a flag.
