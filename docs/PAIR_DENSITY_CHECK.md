# Pair density check (57 per deg2, DR1 pilot)

**Note (22 Dec).** The comparison with the random expectation below is only a rough size check. The shuffle test (docs/PAIR_SHUFFLE.md, round 132) puts the chance count at about half of the observed pairs at 1 to 2 arcsec (observed/shuffled 1.83 and 1.92), so most of the 57 per deg2 is chance pairs plus clustering, and the real Gaia pairs are only about 27 per deg2 (round 131).

Question: is about 57 unique MER pairs per deg2 (0.3 to 2 arcsec, both at least 3 uJy, flux ratio at most 3) plausible?

**Source numbers**
- Galaxy counts: arXiv:2503.15303 (Q1 VIS paper, Fig. 21) is reported to give about 30 per arcmin2 at I_E < 24.5, i.e. about 1.1e5 per deg2. I only saw this through a search summary, not the page. Unverified.
- Clustering: arXiv:0704.2545 (McCracken et al., COSMOS, ACS) gives w(1 arcmin) about 0.014 and slope -0.47 for 24 < i < 25 (read from the paper). They say ACS amplitudes are higher than ground-based ones at about 1 arcsec, but give no number there. No published pair count for 0.3 to 2 arcsec was found.

**Estimate (my own arithmetic, not from a paper; old estimate with 3e4)**
- 3 uJy is I_E = 23.9 - 2.5 log10(3) = 22.7, 1.8 mag above 24.5. With an assumed count slope of 0.25 to 0.3 dex per mag, n(>3 uJy) is about 3e4 per deg2 (range 2.5e4 to 4e4; too high, measured 1.0e4, see the updates below).
- Annulus 0.3 to 2 arcsec: pi (4 - 0.09) = 12.3 arcsec2 = 9.5e-7 deg2.
- Random unordered pairs: N = 0.5 x n^2 x area = 0.5 x 9e8 x 9.5e-7 = about 430 per deg2.
- Flux ratio at most 3, for cumulative counts N(>S) proportional to S^-0.75 (assumed): 1 - 3^-0.75 = 0.56, so about 240 per deg2.
- Clustering factor (1 + w) is about 1.1 from the power law extrapolated to 1 arcsec (rough), more if the ACS excess is real. Total expected: about 250 per deg2, plausible range 150 to 400.

**Verdict**
Superseded by the updates below: with the measured source density of 1e4 per deg2 (not 3e4) the random expectation is 24 to 32 per deg2, so 57 is about twice the random expectation, not four times below it. The original text follows. 57 is about 4 times below this estimate (2.6 to 7 times across the range), so it is outside a factor of 2. It is low rather than high, so it does not suggest contamination. Likely reasons, none tested: the cut uses flux_vis_psf, which underestimates extended galaxies, so fewer sources pass 3 uJy than my n assumes; MER merges or drops close companions; the count slope and the 24.5 density are uncertain. Next step: count catalogue sources above 3 uJy per deg2 in the same tiles and rerun the formula with that n.

## Update: source density measured (18 Dec)

The 3e4 sources per deg² assumed above is too high. The earlier catalogue query in 8 cones (`/private/tmp/dr1/density_check.txt`) gives about 1.0e4 per deg² above 3 µJy in 7 normal cones (9.5e3 to 1.08e4). One cone (RA 49.0, Dec -45.4) has 2.75e4, mostly spurious detections.

With n = 1e4 and the old assumed flux-ratio factor of 0.56 (not measured), a random-position estimate gives about 27 pairs per deg², against 57 found. So the scan finds about twice the random expectation, not four times less. If 1e4 is right, the scan finds about twice the random expectation; the source density itself is still open (see the caveat and follow-up below). This does not say anything about completeness. A measured flux-ratio factor needs the source flux list, which means a new catalogue query.

## Update: flux-ratio factor (18 Dec)

I found no Euclid I_E count slope, so I used the HST ACS I-band slope dlogN/dm = 0.33 (Benitez et al. 2004, arXiv:astro-ph/0309077, seen only in a search snippet) and varied it over an assumed 0.25 to 0.40. The share of random pairs with flux ratio up to 3 is then 0.50 to 0.67 (0.60 at 0.33), so the 0.56 used above is fine. With n = 1e4 per deg² and the 0.3 to 2 arcsec annulus, the random expectation is 24 to 32 pairs per deg², against 57 found, about twice as many.

Caveat: the Euclid Q1 counts quoted in a snippet (about 30 per arcmin² at I_E = 24.5, arXiv:2503.15303) imply about 2.8e4 per deg² above 3 µJy, not 1e4. Pairs scale with n², so this would change the comparison a lot. The density needs a clean check before I claim anything.

Follow-up on the density gap: 3 µJy is I_E = 22.70 (AB zero point 23.9), and 30 per arcmin² at 24.5 scaled down with slope 0.33 gives 2.75e4 per deg², so the Q1 figure already used the right magnitude. The factor 2.7 gap to the measured 1e4 is real. The measurement (`/private/tmp/dr1/density_check.py`) counted `flux_vis_psf` >= 3 µJy in 0.25 deg cones, with no spurious or point-like cut and no area correction for the 21 to 25 % NaN rows. Possible causes, untested: PSF flux under-measures extended galaxies, and the Q1 count is an unverified snippet. A single re-query of one cone with a total-flux column would settle it. That is a small network query, so it waits for tomorrow. Until then the pair-excess factor of about 2 is uncertain, and I do not draw conclusions from it.
