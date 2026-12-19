# Literature round 39 (2026-12-19): radio and X-ray properties of colliding pairs and ring galaxies, and 2026 Infinity follow-up

Question: what do the radio (steep spectrum, LOFAR, MeerKAT, ASKAP, VLASS) and X-ray (eROSITA, Chandra) papers say about merging pairs and ring galaxies at z 0.5 to 1.5, so that I can judge which fraction of figure-eight collisions would appear in EMU, LoTSS and eRASS1 at the depths I use? And has anyone published a 2026 follow-up on the Infinity galaxy?

Method and limits. Web searches by topic, then the arXiv abstract page for every paper in the list. Everything is abstract level; I opened no full text. Numbers that came only from a search summary are marked UNVERIFIED. I grepped every id against docs/*.md. Arithmetic is mine and is labelled as such.

## Result in one line

No paper gives the fraction of ring galaxies or colliding pairs at z 0.5 to 1.5 that is detected in LoTSS, EMU or eRASS1, and none gives a radio or X-ray detection rate for ring systems at all. What exists is the merger rate among AGN, which is the wrong direction for my question. The detection fraction therefore stays a free input. The one number I can say is for eRASS1: it cannot see anything below about 3.5e44 erg/s at z around 1.1, so the fraction is close to zero for AGN of Infinity luminosity. The 45 Myr age and the limit do not change.

## Papers

1. arXiv:2511.02970, Magliocchetti, La Marca, Bisigello and others, Euclid Q1 close encounters and radio activity (abstract page opened; already in LITERATURE.md).
   About half of the AGN with extended or complex radio emission sit in merging systems, against about 15% in isolated hosts. For P(144 MHz) above 1e24 W/Hz/sr at z below 1 it is about 60% against 10%. The trend fades at 1 < z < 2, where only bright, extended radio AGN still prefer mergers. The abstract gives no flux limit. Changes the detection fractions: no. It is the share of radio AGN that are mergers, not the share of mergers that are radio sources. It does tell me that at z above 1 the merger preference needs a bright extended source, which is a caution against assuming any radio boost for my targets.

2. arXiv:1505.07419, Chiaberge, Gilli, Lotz and Norman 2015, Radio Loud AGNs are Mergers (abstract page opened; already cited).
   92% of radio-loud galaxies at z above 1 are in recent or ongoing mergers, against about 38% for matched radio-quiet AGN and for non-active galaxies. No dependence on redshift or AGN power is stated. Changes the detection fractions: no. Same direction problem as item 1. It does mean that a radio-loud AGN is very likely a merger, so a radio hit is a fair ranking bonus, which is what `rank_bonus` already uses.

3. arXiv:2401.17277, Bickley, Ellison, Salvato and others 2024, X-ray AGN with eROSITA and mergers (abstract page opened; NEW to our notes).
   X-ray AGN are about 2.0 times as likely to be post-mergers as controls, and post-mergers are about 1.8 times as likely to host an X-ray AGN. The authors suggest the AGN fraction rises in the pair phase, that pairs within about 20 kpc are heavily obscured, and that obscuration often clears after coalescence. The sample is 923 post-mergers and 4,565 SDSS pairs; the abstract page gives no redshift range, so I take it to be low redshift (my reading, from the SDSS sample; UNVERIFIED). Changes the detection fractions: yes, in one direction. A figure-eight pair at 1 to 25 kpc separation sits in the phase where the nucleus would be most obscured, so the soft eRASS1 band would be hit hardest. This supports keeping an X-ray miss neutral. It adds a second factor of about 2 to the ones I already carry (round 12).

4. arXiv:1209.5393, Treister, Schawinski, Urry and Simmons 2012, Major mergers only trigger the most luminous AGN (abstract page opened; NEW to our notes).
   The merger fraction among AGN rises with bolometric luminosity, from about 1e43 to 5e46 erg/s, at all redshifts from 0 to 3. About 50% of AGN by mass but only about 10% by number are in major mergers, and these are the luminous ones. Changes the detection fractions: yes. It says luminous AGN are where mergers are common, and eRASS1 only sees L_X above about 3.5e44 erg/s at z around 1.1 (round 8). So a eRASS1 source would be a quasar that happens to be in a merger. Few figure-eight collisions would be quasars, so the eRASS1 fraction among collisions is small, and I cannot give a number.

5. arXiv:2301.06186, Li, Nair, Irwin, Ellison and others 2023, AGN in post-merger remnants (abstract page opened; NEW to our notes).
   79 post-mergers with deep Chandra or XMM data at 0.02 < z < 0.06. The X-ray AGN fraction is 55.7 ± 5.6% against 23.6 ± 2.8% for controls, down to about 10^40.5 erg/s. The multiwavelength fraction is 76.6% against 39.1%. Changes the detection fractions: no for z around 1. This is a local, deep-Chandra result. It shows what a deep detection would look like, and it is very far from the 5e-14 depth of eRASS1. At 10^40.5 erg/s the same source at z = 1.1 would be near 1e-17 erg/s/cm2 (my arithmetic, 4 pi D_L^2 of about 6.9e57 cm2), so far below any survey I use.

6. arXiv:1407.7369, Nikiel-Wroczynski and others 2014, radio emission of the tight pair Arp 143 (abstract page opened; NEW to our notes).
   The collisional ring of NGC 2445 has steep-spectrum non-thermal emission from 234 MHz to 15 GHz, with fields up to 12 microgauss in the north-west ring. The spectral age of the ring is larger than the age from H-alpha regions, which the authors read as a different origin for part of the radio emission. The core is young. The abstract gives no spectral index value and no flux. Changes the detection fractions: no. It is one nearby ring. It supports a steep spectrum, which favours LoTSS (144 MHz) and EMU (944 MHz) over VLASS (3 GHz) for rings, but a nearby ring tells me nothing about the flux at z around 1.

7. arXiv:astro-ph/0309253, Gao, Wang, Appleton and Lucas 2003, X-ray sources in the Cartwheel (abstract page opened; NEW to our notes).
   More than 20 ULXs above about 3e39 erg/s, over a dozen in the outer ring, and one hyperluminous source above about 1e41 erg/s (0.5 to 10 keV, isotropic). Changes the detection fractions: it sharpens one statement. Round 12 said ring ULXs are at 1e39 to 1e40 erg/s and cannot be seen at z around 1. The brightest Cartwheel source is 1e41, so I should write "up to 1e41". At z = 1.1 that is about 1.4e-17 erg/s/cm2 (my arithmetic), a factor of about 15 below Chandra COSMOS and of 3,500 below eRASS1. The statement that a detection means an AGN and not a ring starburst still holds in eRASS1 and 4XMM, and is only marginal in the deepest Chandra fields.

8. arXiv:2506.15619, van Dokkum, Brammer, Jennings, Pasha and Baggen, further evidence for direct collapse in the Infinity galaxy (abstract page opened; already in LITERATURE.md and several notes).
   New JWST NIRSpec IFU data (DDT, taken 23 May 2025) show a photo-ionised gas cloud between the nuclei with an AGN-like source in its centre, within about 50 km/s of the gas velocity. Both nuclei show very broad H-alpha (FWHM about 3000 km/s), so there are three active black holes. This rules out a recoil origin. The abstract mentions no X-ray or radio data. Submitted 18 June 2025, revised 13 August 2025. Changes the detection fractions: it confirms that each nucleus is an AGN, so for a candidate I should expect two or three AGN in 1.2 arcsec, which raises the chance of an X-ray or radio hit above that of a plain merger. It is one object.

Also opened this round, not in the list: arXiv:2309.03252 (Walsh and Burke-Spolaor 2023, NEW). 14 new radio AGN in 28 post-mergers, 12 of them (86%) radio-quiet at 10 GHz. Radio-quiet is the norm after a merger, which fits the neutral miss rule. arXiv:2601.14913 (Thykkathu and others, 21 Jan 2026, NEW) is the MIGHTEE radio luminosity function of star-forming galaxies over about 4 deg2 to z around 4.5; it has no merger content and I use it only as a reminder that star-forming galaxies dominate the microjansky sky.

## My detection arithmetic (not from any paper)

- Infinity galaxy, from XRAY_RADIO.md: 23.4 mJy at 144 MHz and 1.5 mJy at 1.4 GHz, spectral index 1.3. Extrapolated to 944 MHz it is about 2 mJy, which is about 70 times the 30 microjansky EMU pilot noise and about 4 times the LoTSS five sigma if I take 0.5 mJy from my memory of the LoTSS rms (UNVERIFIED; I did not check LoTSS depth this round). So an Infinity twin would be seen in EMU and LoTSS, but as one blended source of 5 to 10 arcsec, not as a pair.
- The EMU five-sigma limit of about 150 microjansky at z = 1.14 corresponds to about 1e24 W/Hz (rest, spectral index around 1). Anything above that is a radio AGN. Star formation of 100 solar masses per year would give about 1e23 W/Hz by the usual relation (UNVERIFIED, from memory), so a ring starburst alone would stay below EMU.
- eRASS1: 5e-14 erg/s/cm2 gives about 3.5e44 erg/s at z = 1.1. The Infinity galaxy at 1.5e43 sits a factor of 20 below. Fraction of figure-eight collisions seen in eRASS1: close to zero unless the source is a quasar.
- So the fraction in EMU or LoTSS is bounded above by the share of collisions that host a radio AGN above 1e24 W/Hz, and I have no paper for that share. The single calibration point is 1 of 1 and says nothing about the rate. The merger excesses I can cite are factors of 2 (X-ray, items 3 and 4) and of 2 to 3 for radio (item 1), none of them an absolute fraction.

## Bearing on the limit

Nothing changes. The detection fractions I use as free inputs stay free. What I add is a firmer reading of items 3 and 4: because the X-ray AGN fraction rises in mergers but luminous AGN are needed for eRASS1, the eRASS1 column should be reported as an add-on with a fraction of order zero to a few percent (my estimate, UNVERIFIED as a number), and EMU and LoTSS as the only surveys that would plausibly flag a twin.

## 2026 papers on the Infinity galaxy

I found none. Two searches (one extended) returned only the 2025 papers (arXiv:2506.15618, arXiv:2506.15619), NASA and Yale press from July 2025, and some 2026 news that quoted the authors saying the new data strengthen the case for a newborn black hole. I could not tie that news to a 2026 arXiv paper. UNVERIFIED whether one exists. One search hit, arXiv:2603.21976 (Observations of Early Black Holes Before and After JWST), is a review of a different topic; I saw only the title in a snippet and did not open it. It is NEW to our notes and not relevant until opened. The earlier note of mine on Mezcua and others (arXiv:2604.13170, in LITERATURE.md) is about dual fractions in low-mass hosts, not about Infinity.

## Not found

- Any detection fraction in LoTSS, EMU, VLASS or eRASS1 for ring galaxies or colliding pairs at z 0.5 to 1.5.
- Any radio spectral index for a ring galaxy at z above 0.1.
- Any ASKAP or MeerKAT paper on rings or ongoing collisions (a MIGHTEE search returned only luminosity-function papers).
- A radio or X-ray count for a second Infinity-like object.

## Index lines

## Round 39 (2026-12-19): radio and X-ray properties of colliding pairs and rings, 2026 Infinity follow-up

Eight papers read at abstract-page level plus two extras; five new ids in the list (arXiv:2401.17277, arXiv:1209.5393, arXiv:2301.06186, arXiv:1407.7369, arXiv:astro-ph/0309253) and two new extras (arXiv:2309.03252, arXiv:2601.14913). None gives a radio or X-ray detection rate for rings or pairs at z 0.5 to 1.5; they give only merger excesses of about 2 among AGN. eRASS1 sees only L_X above about 3.5e44 erg/s, so the fraction there is near zero; EMU and LoTSS would flag an Infinity twin as one blended source. No 2026 Infinity follow-up found (UNVERIFIED). Nothing changes the 45 Myr age or the limit. See LITERATURE_ROUND_39.md.
