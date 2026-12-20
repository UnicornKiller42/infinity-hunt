# Literature round 66 (2026-12-20): noise and blending bias on the flux ratio of two close sources near the 3 uJy floor

Question: our pair route keeps two MER sources when each has at least 3 uJy and the flux ratio is at most 3. How do noise and blending move a true pair across those two cuts? What is flux boosting near a detection limit, how does a ratio of two noisy fluxes behave, how do deblended neighbours share flux, and do pair-fraction papers cut on flux ratio or on mass ratio, and what do they do about the scatter? And how many true 1:3 pairs survive at 3 uJy?

Method and limits. Web searches, then the arXiv abstract page or an HTML page through the fetch tool, which summarises. "Abstract opened" means I saw the abstract through that summary; "snippet" means a search-result summary only. One PDF came back as binary and I did not read it. I read no paper in full. I ran no code and edited no existing file. I grepped every id against docs/*.md before listing it as new. Anything I could not confirm at the source is marked UNVERIFIED. The numbers in the estimate section are my own arithmetic.

## Result in one line

Near 3 uJy the flux boosting itself is small if the VIS noise per source is a few hundredths of a uJy, and the ratio cut loses about 1% of true pairs with a flat ratio distribution. If the real error per source is about 0.3 uJy (which deblending errors could produce), the loss rises to about 6% from noise, and flux sharing between the two components matters more than the noise: a 5% leak from the bright core into the faint one moves the effective ratio cut from 3 to about 3.75. The published pair studies I found mostly cut on stellar-mass ratio, not on flux ratio, and none of the ones I opened propagates flux scatter into the ratio cut.

## References

1. arXiv:astro-ph/9711154, Hogg and Turner 1998, "A maximum-likelihood method for improving faint source flux and color estimates" (abstract opened; NEW).
   Flux estimates of faint sources are biased high because faint sources outnumber bright ones. The correction depends on the signal-to-noise ratio and on the slope of the number-flux relation, and they say sources found at S/N of four or less are practically useless. The formulae were not in the text I saw (UNVERIFIED), so the Eddington expression below is my own derivation.
   What it means for me: boosting is a statement about S/N at the floor. At 3 uJy it only matters if my per-source error is a sizeable fraction of 3 uJy.

2. Eddington 1913, Monthly Notices 73, 359, "On a formula for correcting statistics for the effects of a known error of observation" (not opened, no arXiv id; named by Hogg and Turner; UNVERIFIED).
   The original number-count correction. I use only its leading term, derived in the estimate section.

3. Eddington bias in surveys that use deboosting, seen as search snippets only: arXiv:1803.00157 (GOODS-ALMA), arXiv:1403.5307 (ATLAS 1.4 GHz DR2), arXiv:2011.08829 (LoTSS Deep) (snippets; NEW; not opened, no claim beyond "they apply deboosting").
   The snippets say the boost depends on detection S/N, the noise distribution and the slope of the differential counts, which matches the formula below.

4. Ratio of two noisy fluxes: Hinkley 1969, Biometrika 56, 635, "On the ratio of two correlated normal random variables", and Marsaglia 1965, JASA 60, 193 (neither opened, no arXiv id, cited from memory; UNVERIFIED).
   The ratio of two Gaussians has no finite mean and heavy tails, and it is well approximated by a Gaussian only when the denominator has a small relative error. I did not check the papers. The expansion I use (first order in sigma over flux) is textbook error propagation and does not depend on them.

5. arXiv:1409.2885, Zhang and others (Dark Energy Survey), "Crowded Cluster Cores: Algorithms for Deblending in Dark Energy Survey Images" (snippet only; NEW; author list UNVERIFIED).
   The snippet says artificially blended objects had their brightness overestimated, often by as much as 0.5 mag, without a deblending step, and that deblending improved it. It tells me that the sign of the flux error depends on whether the pipeline splits the blend; I cannot say what MER does.

6. arXiv:2212.02667, Lee and others (PHANGS-JWST treasury) (snippet only; NEW). The snippet says that crowding and the photometric bias it causes were not quantified yet. I did not find a blended-pair flux-ratio test there.

7. arXiv:1712.06611, Mantha and others 2018 (already in docs: LITERATURE.md, LITERATURE_ROUND_42.md and 54; search snippet only this round).
   The snippet says major companions are 1 <= M1/M2 <= 4 and that the fraction depends on whether the cut is on stellar-mass ratio or on F160W flux ratio. That is the closest item to my question and I did not open it this round, so I cannot say how they treat scatter (UNVERIFIED; earlier rounds may have more).

8. arXiv:1001.0566, De Propris and others 2010, "An upper limit to the dry merger rate at <z> about 0.55" (abstract opened; NEW).
   Close pairs of luminous red galaxies in 2SLAQ with a luminosity ratio of 1:4 or greater. This is a flux-type cut, not a mass cut. The abstract says nothing about photometric error in the ratio; the PDF came back as binary, so I do not know (UNVERIFIED).

9. arXiv:1108.2508, Lotz and others 2011, "The major and minor galaxy merger rates at z < 1.5" (abstract opened; NEW).
   Calibrates close-pair, G-M20 and asymmetry observability timescales on simulations. The abstract speaks of mass ratio and puts minor mergers at about 1:4 to 1:10, so the major cut is on mass ratio. The abstract has nothing on scatter. The simulation calibration is where the ratio scatter would enter, but I did not read that part (UNVERIFIED).

10. arXiv:2407.09472, Duan and others 2024 (JWST pair fractions at z 4.5 to 11.5) (HTML page, first 100,000 of about 250,000 characters read; already in docs).
    Major pair means stellar mass ratio of at least 1/4. They set a minimum flux error of 10% in the SED fits, use full photometric-redshift posteriors for each pair, and correct incompleteness by thinning a complete low-redshift sample and fitting pair fraction against completeness. They discard bins below about 20% completeness. The bootstrap errors do not include the uncertainty in the completeness correction. So the scatter is carried by the mass estimate and the redshift posterior, not by a separate ratio-scatter term.

11. arXiv:2502.01721, Puskas and others 2025, "Constraining the major merger history of z about 3-9 galaxies using JADES" (abstract opened; NEW).
    Major companions with mass ratio of at least 1/4 and projected separation 5 to 30 kpc, selected with redshift posteriors. Mass cut again. I did not read how photometric error enters the ratio.

12. arXiv:1711.00423, Ventou and others 2019 (MUSE HUDF pair fractions) (snippet only; NEW; first author UNVERIFIED).
    The snippet says the trend is unchanged if the mass-ratio limit is 1:3 or 1:4, and the fraction changes by about 3% between 1:6 and 1:3. This is the only number I found on how sensitive a pair fraction is to moving the ratio cut, and it is a mass cut.

## What the literature says, in short

- Flux boosting: sources near a threshold are scattered up more than down because faint sources are more numerous, and the size scales with (sigma/S)^2 times a count-slope factor. This is a count effect and a flux effect on single sources.
- Ratio of two noisy fluxes: the mean is biased up and the tails are heavy, so the median and the first-order width are what I should quote. I have no paper that I opened on this; it is standard statistics.
- Flux sharing in blends: the sign depends on the pipeline. The DES snippet gives an overestimate without deblending; a deblender that splits shares flux between the two, which moves the measured ratio toward 1.
- Pair studies: the ones I opened or saw cut on stellar-mass ratio (Lotz, Duan, Puskas, Ventou), with Mantha on both and De Propris on luminosity. None of those I opened treats flux scatter in the cut explicitly; they use posteriors, a minimum flux error, or a completeness correction by thinning.

## Estimate: how many true 1:3 pairs pass 3 uJy and ratio 3

Assumed noise (MY ASSUMPTION, not from a source): the error on each core's MER flux is sigma = 0.05 uJy as the baseline. I got this from the survey target I_E = 24.5 at 10 sigma for an extended source, which is 0.55 uJy, so about 0.055 uJy per sigma. I treat it as the flux error and I know that depth is quoted in 2 arcsec apertures, not for a deblended component (docs/LITERATURE.md, R3.1). As a pessimistic case I use sigma = 0.3 uJy per core, to stand in for deblending errors. Neither number is measured; FAINT_END.md step 3 (read the noise of a few tiles) would replace them.

Formulas, first order in sigma/flux, independent Gaussian errors:

- Ratio R = f1/f2, with true ratio R0 and faint flux f2, bright flux f1 = R0 f2.
- Relative error of the ratio: sigma_R / R0 = sqrt( (sigma/f1)^2 + (sigma/f2)^2 ).
- Median of R is R0 to first order. The mean is R0 (1 + sigma^2/f2^2), so the mean is biased up and the median is better.
- A pair with true ratio R0 passes the cut R <= 3 with probability Phi((3 - R0) / sigma_R).
- If the true ratios are flat in R between 1 and 3 (my assumption), the fraction lost is the integral of Phi(-x/sigma_R) over x from 0 up, divided by 2: loss = 0.399 sigma_R / 2 = 0.2 sigma_R.
- Pairs exactly at the floor (f2 = 3) pass the floor cut with probability one half; for a population with counts dN/dS proportional to S^-q (q about 2.5, my assumption), the net Eddington excess above the floor is about 0.5 (sigma/S)^2 q (q - 1), which adds pairs, it does not remove them.

Numbers, worst place for the ratio (f2 = 3 uJy, f1 = 9 uJy, R0 = 3):

| noise per core | sigma_R at R0=3 | ratio loss (flat R) | Eddington excess at 3 uJy | true R0=3 pair passes ratio |
|---|---|---|---|---|
| 0.05 uJy | 3 x 0.0176 = 0.053 | 0.2 x 0.053 = 1.1% | 0.5 x (0.05/3)^2 x 3.75 = 0.05% | 50% |
| 0.3 uJy | 3 x 0.105 = 0.32 | 0.2 x 0.32 = 6.3% | 0.5 x (0.3/3)^2 x 3.75 = 1.9% | 50% |

Reading: with the baseline noise, about 99% of true pairs with ratio between 1 and 3 and cores above 3 uJy pass; noise on its own does not matter. A pair sitting exactly on the cut (true ratio 3, or f2 exactly 3 uJy) passes half the time whatever the noise, and that is only a few percent of the sample when the noise is small. At 0.3 uJy per core about 6% are lost at the ratio edge, and about 2% more get in at the floor from boosting, so the two roughly offset in the total count but they change which pairs are in the list.

Flux sharing (toy case, my own algebra, no source): if the deblender moves a fraction e of the bright core's flux into the faint one, the measured ratio is (1 - e) R0 / (1 + e R0). Setting it equal to 3 gives R0 = 3 / (1 - 4e) for the cut at 3. For e = 0.02, 0.05 and 0.10 that is R0 = 3.26, 3.75 and 5.0. So sharing of a few percent between two cores 1 arcsec apart lets pairs of true ratio 3.3 to 3.8 pass the ratio cut and also raises the faint core above the floor, while the opposite sign (a deblender that gives the faint core too little) would remove true 1:3 pairs. With e = 0.05 and R0 = 2.5 the measured ratio is 2.5 x 0.95 / 1.125 = 2.11, so no true pair of ratio below 3 is lost on this side. I do not know the size or sign of e for MER; it can be measured with docs/INJECTION_PLAN.md's SourceXtractor++ stand-in run, which I would extend to log injected against recovered flux per core.

Count consequence for the pilot: the pair catalogue at 3 uJy has about 106,000 pairs over full DR1 (docs/FAINT_END.md, my arithmetic there). With the baseline noise, noise moves about 1% of true in-range pairs out of the list; at 0.3 uJy about 6%. Both are below the factor of two in the completeness C that the limit already carries (DECISIONS_NEEDED.md), so I do not need a correction term, but I should write the assumed noise next to it.

## Not found

- A paper that propagates flux scatter into a flux-ratio major-merger cut. Mass-ratio papers fold it into mass posteriors.
- Any measurement of how MER's ASTErIsM deblender shares flux between two blended cores, including the sign of the error.
- The formulae in Hogg and Turner (not in the text I saw).
- The text of De Propris (PDF returned as binary).

## Index lines

## Round 66 (2026-12-20): noise and blending bias on the flux ratio of a close pair near the 3 uJy floor

Twelve entries, abstract or snippet level, no full texts. Opened: arXiv:astro-ph/9711154, arXiv:1001.0566, arXiv:1108.2508, arXiv:2502.01721, arXiv:2407.09472 (first 100,000 characters). Snippet only: arXiv:1803.00157, arXiv:1403.5307, arXiv:2011.08829, arXiv:1409.2885, arXiv:2212.02667, arXiv:1711.00423, arXiv:1712.06611 (already in docs). Pair studies mostly cut on stellar-mass ratio and none propagates flux scatter into the ratio cut. Estimate with sigma 0.05 uJy (my assumption): about 1% of true pairs lost at the ratio edge; at 0.3 uJy about 6%; a 5% flux leak between cores moves the effective ratio cut from 3 to about 3.75.
