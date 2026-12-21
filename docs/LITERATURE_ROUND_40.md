# Literature round 40 (2026-12-19): upper limits when the completeness itself is uncertain

Question: my limit is 3 / (A_eff x completeness) with A_eff about 120 deg2 (the Q1 part of that, about 15 deg2 in my own count, could not be reproduced, see decision 3 in docs/DECISIONS_NEEDED.md) and a completeness that I can only bracket between 0.3 and 0.8. Which published methods handle an uncertain detection efficiency (nuisance parameter, Bayesian marginalisation, Cousins-Highland, profile likelihood), do they change the number, and how do rare-object searches in astronomy quote a 95% limit with a completeness bracket?

Method and limits. Web searches by topic, then the arXiv abstract page for every id in the list. Everything is abstract level; I read no full text. Where I saw only a search snippet I say so. Numbers from a snippet alone are marked UNVERIFIED. I grepped every id against docs/*.md. Arithmetic is mine and labelled as such.

## Result in one line

The literature handles an uncertain efficiency in three ways that all agree on direction: the limit gets looser than the one quoted at the best-guess efficiency. For zero events and a flat prior on the completeness between 0.3 and 0.8, marginalising gives about 0.051 to 0.059 deg-2 (my arithmetic), close to the 0.050 I already quote at completeness 0.5, and the worst-case value is 0.083 deg-2 at completeness 0.3. I found no astronomy paper that propagates an efficiency uncertainty into a zero-event limit in a stated way. My limit stays 3 / (A x C) and I would add the marginalised number next to the bracket.

## Papers

1. arXiv:hep-ex/0202013, Conrad, Botner, Hallgren, de los Heros 2003 (Phys. Rev. D 67, 012002), including systematic uncertainties in confidence intervals for Poisson statistics (abstract page opened; NEW to our notes).
   Extends the Cousins-Highland method, which integrates over a prior for the signal efficiency, to uncertainties in background and in signal and background efficiency, inside the Feldman-Cousins ordering. They test coverage and show with a dark-matter search how much the systematics change the limit. Changes my limit: yes, in a defined way. It is the standard recipe for what I want: put a prior on the completeness, average the Poisson probability over it, and read the limit off the averaged probability. The abstract gives no numbers for n = 0 with an efficiency error, so I did the arithmetic myself (see below).

2. arXiv:physics/0302057, Hill 2003 (Phys. Rev. D 67, 118101), comment on item 1 (abstract page opened; NEW).
   For few observed events the Conrad et al. intervals sometimes narrow when the efficiency uncertainty grows. Hill ties this to integrating over the efficiency while maximising the alternative-hypothesis likelihood, and shows that maximising over both restores the expected widening. Changes my limit: it is a warning that a method has to give a looser limit when I admit more uncertainty. My marginalised numbers below do loosen with a wider prior, so I am on the safe side, but I am using the plain Poisson probability and not the Feldman-Cousins ratio ordering that the comment is about.

3. arXiv:physics/0403059, Rolke, Lopez, Conrad 2005 (Nucl. Instrum. Meth. A551, 493), limits and confidence intervals with nuisance parameters, profile likelihood (abstract page opened; NEW).
   Coverage of profile-likelihood intervals is described as surprisingly good over a wide range, especially when the nuisance parameters carry statistical or systematic errors. Programs exist (the abstract does not name them; a search snippet mentions TRolke in ROOT, UNVERIFIED). Changes my limit: not for my case. For n = 0 the profile likelihood in the efficiency sits at the edge of the allowed range, so the profile picks the most favourable efficiency and does not give a usable answer without an external constraint on the efficiency. That reading is mine, not the paper's. Useful as the name of the method I should not use for n = 0.

4. arXiv:physics/0511055, Conrad and Tegenfeldt 2005 (PhyStat2005 proceedings, 4 pages), likelihood-ratio intervals with Bayesian treatment of uncertainties (abstract page opened; NEW).
   Compares integrating in both numerator and denominator of the likelihood ratio with integrating only in the numerator, shows how to combine experiments, and describes a C++ class library. Changes my limit: no. It tells me that the choice of ordering matters at low counts, and it supports quoting the method used.

5. arXiv:2404.17180, Cousins and Wasserman 2024, PHYSTAT informal review, marginalising versus profiling of nuisance parameters (abstract page opened; NEW).
   For regular models with few parameters and large samples the two agree asymptotically. Otherwise they can differ, and the better choice has to be judged case by case by test power or interval length. Part I is a history of the methods in high-energy physics. Changes my limit: no number. Zero events and one nuisance parameter is the opposite of a large-sample case, so marginalising versus profiling does matter here, and this is the reference I would cite for saying so. A search snippet says the 2023 Banff talk notes asymptotic formulae are available for profiling and not for marginalising (UNVERIFIED, snippet only).

6. arXiv:1007.1727, Cowan, Cranmer, Gross, Vitells 2011 (Eur. Phys. J. C 71, 1554), asymptotic formulae for likelihood-based tests (abstract page opened; NEW).
   Closed-form asymptotic distributions for likelihood-ratio statistics with systematic uncertainties, and the Asimov data set for median sensitivity. Changes my limit: no. The formulae are for large samples and do not apply at n = 0. I list it because it is the paper people will name first, and it is the reason profiling is the default in most tools.

7. arXiv:2110.13117, Brown and Batygin 2021, a search for Planet Nine in the ZTF public archive (abstract page opened; NEW).
   No candidates. Known asteroids set the magnitude limit, with a 95% detection efficiency at about V = 20.5 over most of the northern part of the predicted orbit. A synthetic Planet Nine population gives 56% of the predicted parameter space ruled out. The abstract gives no formal uncertainty on the efficiency limit. Changes my limit: no, but it shows the style. The non-detection is turned into an excluded fraction of a model space by injection, and not into a Poisson number with a factor 1/C. A snippet of the text says the calibration is uncertain to a few tenths of a magnitude (UNVERIFIED, snippet only), and I do not know whether that was propagated.

8. arXiv:2203.07642, Belyakov, Bernardinelli, Brown 2022, limits on the detection of Planet Nine in the Dark Energy Survey (abstract page opened; NEW).
   Of 100,000 simulated objects, 11,709 crossed the footprint and 10,187 (87.0%) were recovered. After accounting for what ZTF and DES would already have found, about 5% of the parameter space is ruled out. Changes my limit: no. It is a recovery fraction measured by injection and reported as one number, with no bracket. It is the nearest model for what my own injection run should report.

Also opened, not in the list: arXiv:1611.06050 (Carbone and others 2016, calculating transient rates from surveys, abstract page opened, NEW). It is a Monte Carlo method for surface density and rate across the flux-duration plane; the abstract says nothing on efficiency uncertainty or upper limits, so it does not bear on my question.

Seen only in snippets, not opened: Cousins and Highland 1992, Nucl. Instrum. Meth. A320, 331 (the original method; not on arXiv; a snippet says it integrates over a prior for the nuisance parameter with a Gaussian efficiency error and keeps the signal strength frequentist, UNVERIFIED). arXiv:0804.4482 (a fast-transient survey of the Fornax cluster; a snippet says it squares the single-image efficiency and quotes the N = 3 Gehrels limit, UNVERIFIED, NEW). Gehrels 1986 is already in LITERATURE.md.

## Grep result

All eight ids in the list and arXiv:1611.06050 are absent from docs/*.md, so all are NEW to our notes. arXiv:0804.4482 is also absent. Gehrels 1986 and the Poisson 2.996 convention are already in LITERATURE.md and RESULTS.md.

## Formulas and my arithmetic

The three approaches for n = 0 observed, area A = 120 deg2, rate mu per deg2, completeness e:

- Fixed completeness, what I use now: P(0 | mu) = exp(-mu A e). Setting this to 0.05 gives mu = 2.9957 / (A e).
- Cousins-Highland style: average the zero-event probability over a prior p(e), P(0 | mu) = integral of p(e) exp(-mu A e) de, and set it to 0.05. This is a frequentist limit with a Bayesian average over the nuisance parameter.
- Fully Bayesian: flat prior on mu, posterior proportional to the same averaged P(0 | mu), 95% point of the posterior.

My arithmetic (numerical integration on a grid of 2,001 points, not from any paper):

- Fixed e = 0.3: 0.0832 deg-2 (3.093 from Feldman-Cousins would give 0.0859). Fixed e = 0.55: 0.0454. Fixed e = 0.8: 0.0312.
- Cousins-Highland style, e flat in 0.3 to 0.8: 0.0509 deg-2. With a prior flat in log e over the same range: 0.0552.
- Fully Bayesian with flat prior on mu, e flat in 0.3 to 0.8: 0.0552. Flat in log e: 0.0594.
- A truncated Gaussian for e (centre 0.55, width 0.15, cut to 0.01 to 1): 0.0520 in the Cousins-Highland style.
- Plugging in the mean completeness 0.55 gives 0.0454, which is too optimistic by about 11% against the marginalised 0.0509. The average of exp(-x) is larger than exp of the average (Jensen), so the point value always understates the limit.

So for any prior I would defend on 0.3 to 0.8 the marginalised limit is 0.051 to 0.059 deg-2, which is within about 20% of the 0.050 I already quote at e = 0.5. The worst case is 0.083.

## How astronomy quotes it

From the snippets and abstracts I saw, rare-object searches do one of two things. Either they quote the Gehrels N = 3 limit divided by an efficiency taken as a single number (the Fornax survey snippet; a Palomar Transient Factory snippet says it assumes an efficiency of 1 and notes that a lower real efficiency would raise the rate, UNVERIFIED, not opened), or they convert the non-detection into an excluded fraction of a model space by injection (items 7 and 8). I found none that gives a completeness bracket and a marginalised limit side by side. A search for Euclid strong-lens searches with a 95% upper limit and completeness returned only catalogue papers (Q1 lens discovery engine, arXiv:2503.15324, already in LITERATURE.md); I opened none of the Euclid results and found no upper-limit statement in them. UNVERIFIED whether such a paper exists.

## Bearing on the limit

The formula stays 3 / (A_eff x C). What this round adds is a way to state the uncertainty: report the three fixed-completeness values (0.083, 0.050 and 0.031 deg-2 for 0.3, 0.5 and 0.8, which RESULTS.md already has), and add one marginalised value of about 0.05 to 0.06 deg-2 with the prior named (flat in 0.3 to 0.8). I would not use a profile likelihood at n = 0, and I would say so. None of this removes the need for the injection test, which is what turns the bracket into a measured completeness with its own error. If it returns an error on the completeness, the same integral above takes it directly.

## Not found

- An astronomy paper that propagates an efficiency uncertainty into a zero-event upper limit by marginalisation or by profiling and states the prior used.
- A Euclid or other rare-lens search that quotes a 95% limit together with a completeness bracket.
- Any treatment aimed at n = 0 with an efficiency prior in the statistics papers above; they work with background and counts and I read only their abstracts.

## Index lines

## Round 40 (2026-12-19): upper limits with an uncertain completeness

Eight papers read at abstract-page level plus one extra, all new ids (arXiv:hep-ex/0202013, arXiv:physics/0302057, arXiv:physics/0403059, arXiv:physics/0511055, arXiv:2404.17180, arXiv:1007.1727, arXiv:2110.13117, arXiv:2203.07642; extra arXiv:1611.06050). Cousins-Highland style averaging over a prior on the completeness is the standard fix; profile likelihood does not suit n = 0. My arithmetic for zero events and a flat completeness prior on 0.3 to 0.8: 0.051 to 0.059 per deg2 at 120 deg2 (fixed values 0.083, 0.050, 0.031), so the quoted 0.05 holds and the worst case is 0.083. No astronomy paper found that marginalises over the efficiency in a zero-event limit (UNVERIFIED for Euclid lens searches). See LITERATURE_ROUND_40.md.
