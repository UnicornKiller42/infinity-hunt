# Literature round 42 (2026-12-19): merger rate and merger fraction of massive galaxies at z 0.9 to 1.4, and how many near head-on collisions to expect

Question: what do pair fractions, morphological merger fractions and major-merger rates say about massive galaxies at z 0.9 to 1.4, and does that change the expected count of figure-eight systems in my 120 deg2 (the Q1 part of that, about 15 deg2 in my own count, could not be reproduced, see decision 3 in docs/DECISIONS_NEEDED.md), or my conversion from a limit per deg2 to a comoving formation-rate limit (4.84e6 Mpc3 per deg2, 45 Myr)?

Method and limits. Web searches by topic, then the arXiv abstract page for each of the eight papers below. Everything is abstract level; I read no full text. Four further ids appear only in search snippets and are listed at the end as UNVERIFIED. I grepped every id against docs/*.md. All arithmetic marked "my arithmetic" is mine and not in any paper.

## Result in one line

The published numbers agree on the broad picture and disagree on the detail. For massive galaxies near z = 1 the major-merger rate per galaxy is about 0.05 to 0.1 per Gyr, the comoving major-merger rate density is somewhere between about 1e-5 and 1e-4 per Mpc3 per Gyr (the abstracts do not pin the mass range of the upper value), and the conversion from pairs to rates is uncertain by a factor of 2 to 3 from the timescale alone. My limit of 2.3e-7 per Mpc3 per Gyr is then about 0.2 to 2% of the all-merger rate. A near head-on collision with two ringed nuclei is a small share of that, and nobody has published that share. My conversion arithmetic checks out and nothing here changes it. The expected count in 120 deg2 comes out between a few hundredths and a few events, so a null result is what I should expect.

## Papers

1. arXiv:1712.06611, Mantha, McIntosh, Brennan, Ferguson and others 2018, major merging in CANDELS I (abstract page opened; already in LITERATURE.md and RESULTS.md).
   Hosts above 2e10 Msun, major companions with mass ratio under 4:1 at 5 to 50 kpc. The pair fraction rises from about 6% at z = 0 to about 16% at z = 0.8, turns over near z = 1 and falls to about 7% at z = 3. With a constant timescale of 0.65 Gyr and a merger probability of 0.6 the rates disagree with theory above z = 1.5; a timescale that falls as (1+z)^-2 repairs that. Changes my expected count: no. It confirms that the observed pair fraction is flat to falling at z about 1 for massive hosts, so a steep (1+z)^m growth is not supported for the parent mergers, and it confirms the factor of 2 to 3 from the timescale.

2. arXiv:1903.12188, Duncan, Conselice, Mundy, Bell and others 2019, probabilistic pair counts in CANDELS (abstract page opened; already in LITERATURE.md and RESULTS.md).
   Pair fraction scales as (1+z)^m with m = 0.8 +/- 0.2 above 10^10.3 Msun and m = 1.8 +/- 0.2 for 10^9.7 to 10^10.3. Merger rate per galaxy above 10^10.3 Msun is 0.07 +/- 0.01 per Gyr at z below 1. Major mergers are above 1:4 at 5 to 30 kpc. The comoving major-merger rate density stays roughly constant at about 1e-4 per Gyr per Mpc3. Changes my expected count: no. This is the anchor I already use. The abstract does not say which mass range the 1e-4 belongs to, so I treat it as an upper value (UNVERIFIED for the massive subset).

3. arXiv:1705.07986, Mundy, Conselice, Duncan, Almaini and others 2017, close-pair statistics I (abstract page opened; already in LITERATURE.md and RESULTS.md).
   About 350,000 galaxies above 1e10 Msun, 0.005 < z < 3.5. Pair fraction scales roughly as (1+z)^0.8 with no mass dependence. Rates are 2 to 3 times lower than earlier work and depend strongly on timescale and merger probability. About 0.5 major mergers per galaxy at z below 3.5. Changes my expected count: no. It is the source of my lower anchor of 0.05 to 0.1 per Gyr per galaxy.

4. arXiv:1109.3693, Xu, Zhao, Scoville, Capak, Drory and Gao 2012, galaxy pairs in COSMOS (abstract page opened; NEW to our notes).
   Pair fraction index m = 2.2 +/- 0.2 since z = 1, no significant mass dependence. Galaxies of 1e10 to 3e11 Msun have had about 0.5 to 1.5 major mergers since z = 1. Changes my expected count: no, but it is the high end of the per-galaxy rate. About 1 merger per galaxy over the roughly 8 Gyr since z = 1 is about 0.1 per Gyr (my arithmetic), at the top of the range in items 2 and 3.

5. arXiv:2106.04266, Thibert, Sawicki, Goulding, Arnouts, Coupon and Gwyn 2021, merger fraction in CLAUDS+HSC-SSP (abstract page opened; NEW to our notes).
   Morphological (not pair) merger fraction for galaxies above 10^10.5 Msun, 0.25 < z < 1, over about 18.6 deg2. Fraction is 1.0 +/- 0.2% at z = 0 and scales as (1+z)^(2.3 +/- 0.4). About 0.3 major mergers per massive galaxy since z = 1. Changes my expected count: no. It is the only post-merger style number here. Extrapolated to z = 1.15 it gives about 6% (my arithmetic, 1% times 2.15^2.3, and the fit stops at z = 1, so this is an extrapolation). With a visibility time of 0.3 to 0.5 Gyr that is about 0.1 to 0.2 per galaxy per Gyr (my arithmetic, timescale assumed, not taken from the paper). It sits above the pair-based rates, as other work also finds.

6. arXiv:1610.01156, Snyder, Lotz, Rodriguez-Gomez, Guimaraes, Torrey and Hernquist 2017, massive close pairs in Illustris lightcones (abstract page opened; NEW to our notes).
   To match the true merger rate, the observable lifetime of a massive pair must fall roughly as (1+z)^-2. The fraction of massive 4:1 pairs that merge by today is about 0.5 at z = 1 and 0.8 at z = 3. Median time from observed pair to remnant drops by about a factor of 2 from z about 1 to 3. Changes my expected count: no. It says a pair seen at z about 1 may still be 0.5 of the time not a merger, which argues against reading a pair fraction as a collision count.

7. arXiv:1502.01339, Rodriguez-Gomez, Genel, Vogelsberger and others 2015, merger rate in Illustris (abstract page opened; already in LITERATURE.md and RESULTS.md).
   Merger rate per galaxy scales roughly as (1+z)^2.4 to 2.8; the dependence on descendant mass steepens above about 2e11 Msun. Consistent with observations for 1e10 Msun and up, but in tension with close-pair data for 1e11 Msun and up, which show flat or falling evolution. A fitting function is provided. Changes my expected count: no. It is why the m = 0 to 2.8 rows in RESULTS.md are the sensible range for the parent mergers.

8. arXiv:2504.06613, Fuentealba-Fuentes, Davies, Robotham, Cook, Bellstedt, Lagos and others 2025, DEVILS merger rates (abstract page opened; NEW to our notes).
   Galaxies of log M* = 10.66 +/- 0.25, projected separation under 20 h^-1 kpc and velocity separation under 500 km/s. Close-pair fraction about 0.021 at 0.2 < z < 0.34. Fit A(1+z)^m over 0.2 < z < 0.9 gives A = 0.024 +/- 0.001, m = 0.55 +/- 0.22. Changes my expected count: no. Spectroscopic pairs with a weak redshift slope. It stops at z = 0.9, where my window starts, so it does not reach the window.

## Seen only in search snippets (UNVERIFIED, abstract pages not opened)

- arXiv:2606.31140, DEVILS morphological merger fractions against close-pair samples. A snippet says morphological fractions are systematically higher than pair fractions and that a pair timescale of 0.6 to 1 Gyr was used. NEW to our notes.
- arXiv:2105.01675, CANDELS and IllustrisTNG, merger fraction to z about 3. A snippet gives (1+z)^1.87 with a z = 0 value of 0.0193, between pair-based (1.775) and CNN-based (2.82) exponents. NEW to our notes.
- arXiv:2309.13228, TNG100 pair fractions split by mass. A snippet says the high-mass pair fraction is flat or falling above z = 1. NEW to our notes.
- arXiv:2612.03013, a CNN study of observability times in TNG50. The snippet quotes Lotz et al. 2010 for timescales up to 300 Myr at 20% gas fraction and up to 1 Gyr at 50%. NEW to our notes.

## Which ids are new

Checked with grep over docs/*.md.

- NEW: arXiv:1109.3693, arXiv:2106.04266, arXiv:1610.01156, arXiv:2504.06613 (all four opened at abstract level); arXiv:2606.31140, arXiv:2105.01675, arXiv:2309.13228, arXiv:2612.03013 (snippet only).
- Already in docs: arXiv:1712.06611, arXiv:1903.12188, arXiv:1705.07986, arXiv:1502.01339.

## Does any of this change my conversion

I rechecked the conversion by hand.

- Limit per deg2 = 3 / (A x C) = 3 / (120 x 0.5) = 0.05 per deg2.
- Density limit = 0.05 / 4.84e6 = 1.03e-8 per Mpc3.
- Formation-rate limit = 1.03e-8 / 0.045 Gyr = 2.3e-7 per Mpc3 per Gyr.

This matches RESULTS.md. The merger literature enters only as a comparison, not as an input, so nothing changes. One point to keep straight: the 1e-4 in item 2 is a rate density per Gyr already, while RESULTS.md multiplies a per-galaxy rate by a galaxy density of 1e-4 to get 5e-6 to 1e-5. Those are two different anchors, a factor of 10 to 20 apart, and neither abstract tells me which mass cut gives which. I would quote both and call the all-merger rate 1e-5 to 1e-4 per Mpc3 per Gyr.

## Expected count in 120 deg2 (my arithmetic)

Assumptions, all mine except where a paper is named:

- Volume for z 0.9 to 1.4: 120 x 4.84e6 = 5.8e8 Mpc3.
- Major-merger rate density R = 1e-5 to 1e-4 per Mpc3 per Gyr (items 2 and 3, lower and upper).
- Window of 45 Myr = 0.045 Gyr, the age of the Infinity galaxy, not a measured window.
- Merger events that start inside one window: R x V x 0.045 = 2.6e2 (lower R) to 2.6e3 (upper R).
- Share that is near head-on with a ring on each nucleus: f = 1e-4 to 1e-3 of all major mergers. This is a guess and no paper gives it. It comes from an impact parameter under about 0.2 disc radii (about 4% of random impacts), both discs seen within about 30 degrees of face-on (about 1 to 3%), and some need for gas-rich discs. UNVERIFIED as a number.
- Completeness C = 0.5.

Result: 2.6e2 x 1e-4 x 0.5 = 0.013 at the low end, and 2.6e3 x 1e-3 x 0.5 = 1.3 at the high end. So about 0.01 to 1 detectable systems, with 0.1 as a middle guess. My limit corresponds to 3 events, so the all-merger route sits 3 to 300 times below what my search can exclude. That agrees with the line in STATUS.md that the limit is a weak test against the global merger rate, and with the 0.2% I quoted earlier.

One cross-check that does not fit. The Infinity galaxy is one object found by eye in COSMOS-Web, which I remember as about 0.5 deg2 (UNVERIFIED here). One object in 0.5 deg2 is about 2 per deg2, which would be 100 times my pilot limit of 0.05 per deg2 and is far above the estimate above. A single object found after the fact in a small area is not a rate, and the pilot cuts (core brighter than 3 uJy) already exclude the real system, as RESULTS.md says. I take this as a reminder that the faint end is the open question, not as a conflict with the merger rates.

## Not found

- A published fraction of massive mergers at z about 1 that are near head-on, or that make collisional rings. Ring counts exist (Smirnov and Reshetnikov, already in docs) but not as a share of mergers.
- A post-merger fraction for massive galaxies in 0.9 < z < 1.4 specifically. The nearest is item 5, which stops at z = 1.
- A Euclid Q1 or DR1 close-pair fraction. The Euclid merger paper (arXiv:2503.15317, already in docs) is a CNN classification linked to AGN and gives no pair rate.

## Index lines

## Round 42 (2026-12-19): merger rate and merger fraction of massive galaxies at z 0.9 to 1.4

Eight papers read at abstract-page level; four new ids (arXiv:1109.3693, arXiv:2106.04266, arXiv:1610.01156, arXiv:2504.06613), four already in LITERATURE.md (arXiv:1712.06611, arXiv:1903.12188, arXiv:1705.07986, arXiv:1502.01339); four more seen only in snippets and UNVERIFIED (arXiv:2606.31140, arXiv:2105.01675, arXiv:2309.13228, arXiv:2612.03013). Major-merger rate per massive galaxy about 0.05 to 0.1 per Gyr near z = 1, density 1e-5 to 1e-4 per Mpc3 per Gyr, timescale uncertainty a factor of 2 to 3, morphological fractions higher than pair fractions. No published share of near head-on collisions. The conversion (0.05 per deg2, 1.0e-8 per Mpc3, 2.3e-7 per Mpc3 per Gyr) rechecked by hand and unchanged. My arithmetic for 120 deg2: about 0.01 to 1 detectable systems, so a null result is expected. See LITERATURE_ROUND_42.md.
