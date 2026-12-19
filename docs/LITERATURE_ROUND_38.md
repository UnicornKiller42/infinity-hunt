# Literature round 38 (2026-12-19): ring-phase lifetime in collision simulations, and Euclid, JWST and ML ring catalogues

Question: do N-body or hydro simulations of head-on and near head-on collisions say how long two cores stay 0.3 to 3 arcsec apart (about 2 to 25 kpc at z around 1) while a ring is visible? And does any Euclid, JWST or HST search, citizen-science project or ML catalogue give ring counts per deg2?

Method and limits. Web searches by topic, then the arXiv abstract page for every paper in the list. Everything is abstract level and I opened no full text. Where a number came only from a search summary, I mark it UNVERIFIED. I grepped every id against docs/*.md.

## Result in one line

No abstract gives the time two cores stay at 2 to 25 kpc while a ring is visible. The simulation abstracts give only the ring lifetime itself: 100 to 200 Myr to look like the Cartwheel, a ring dissolving about 200 Myr after the collision, and about one dynamical time per ring generation. None of this changes the 45 Myr system age or the limit. No catalogue gives a ring count per deg2.

## Papers

1. arXiv:1308.2024, Wu and Jiang, head-on N-body penetrations (abstract page opened; already in LITERATURE.md line 1070).
   Dwarfs falling along the symmetry axis give more than one ring generation, each lasting about one dynamical time. Smaller relative velocity or a heavier dwarf makes a denser ring. Simulated rings that match the observed ones are at an early stage of a generation. Changes the age or limit: no. A double ring is a short-lived state, which fits 45 Myr. One target disc and a dwarf, so there is no second massive nucleus. Note: round 36 said this id was not in LITERATURE.md; that was wrong, it is there.

2. arXiv:0710.5354, Mapelli+ 2008, ring galaxies and giant LSB discs (abstract page opened; already cited).
   The simulated galaxy looks most like the Cartwheel about 100 to 200 Myr after the collision. The ring then keeps expanding and fading, and by 0.5 to 1 Gyr the disc is about 100 kpc across. Changes the age or limit: no. It gives the best-defined visible-ring window I have, 100 to 200 Myr, and 45 Myr sits below it, so the limit stays conservative. The abstract has no nucleus separation.

3. arXiv:1709.02826, Renaud+ 2018, hydro Cartwheel-like collision (abstract page opened; already cited).
   Nearly head-on collision with a small companion. The ring pushes through the disc and drains material to the centre through spokes, and the structure dissolves 200 Myr after the collision. Star formation moves from ring to spokes to nucleus. Changes the age or limit: no. Same order as item 2, and the spoke stage matters for how a ring looks to me.

4. arXiv:1807.06598, Chen+ 2018, off-centre minor collisions, bulge-to-disc ratio (abstract page opened; already cited).
   The ring lifetime correlates with the initial impact velocity perpendicular to the disc, and rings are strongest at small B/D. The abstract gives no numbers. Changes the age or limit: no. It says the lifetime is not one number, so a range is the right way to treat it.

5. arXiv:2103.09873, Inoue, Yoshida and Hernquist 2021, fragmentation of ring galaxies (abstract page opened; NEW to our notes).
   A ring can be gravitationally unstable and fragment into clumps, which evolve into a clumpy galaxy. For a ring galaxy at z = 2.19 the authors find that it would need a high velocity dispersion to stay stable. They suggest that fragmentation may explain why such galaxies are rarely seen at high redshift. Changes the age or limit: possibly in one direction. A gas-rich ring at z around 1 may fragment, so its ring phase may look shorter or clumpier than a local one, and my ring finder could miss it. The abstract gives no timescale, so I cannot say by how much. I read this as a caution against a long visibility window at z around 1 (my reading).

6. arXiv:astro-ph/9806008, Tsuchiya, Korchagin and Wada 1998, plumes in head-on collisions (abstract page opened; NEW to our notes).
   N-body and SPH head-on collisions of gas-rich discs. A plume like the one in the Cartwheel forms only when the intruder has gas and cooling, and its mass is a few percent of the primary's. The abstract gives no timescale. Changes the age or limit: no. It is a reminder that these models use a small intruder, not two equal discs, which is the Infinity case.

7. arXiv:0902.4629, Madore, Nelson and Petrillo 2009, atlas of collisional rings (abstract page opened; already cited).
   127 collisional rings, each with an identified companion. Double or concentric rings such as AM 2136-492 are said to appear "quite rare and/or short-lived". No lifetime, no separation, no sky density. Changes the age or limit: no. It supports a short double-ring phase in words only.

8. arXiv:2609.36096, Sreejith and Nichol 2026, active anomaly detection on Euclid images (abstract page opened this round; already cited, and EUCLID_Q1_RINGS.md holds the full-text reading).
   A hybrid search of 10,000 Euclid images found 799 unusual objects, among them 202 visually classified ring galaxies. The abstract page gives no sky area. From my earlier full-text reading, 7 of these are collisional-ring candidates, there is no double-ring class and no coordinate list. Changes the age or limit: no. Density per deg2: not derivable. The 10,000 images were picked by an anomaly ranking out of about 283,000, so the 202 are a floor and not a rate. As a crude lower bound only: 7 collisional candidates over the roughly 63 deg2 of Q1 is at least 0.1 per deg2 (my arithmetic, not in the paper).

9. arXiv:2210.11428, Krishnakumar and Kalmbach, CNN ring finder (abstract page opened; already cited).
   Trained on 100,000 simulated galaxies; a catalogue of 1,967 manually checked rings and a false-positive rate of 41.1%. No sky area in the abstract. Changes the age or limit: no. It is a ground-based low-redshift sample.

## Catalogue counts that I did not confirm

- The Shimakawa+ deep-learning catalogue for Hyper Suprime-Cam (33,993 ring candidates) came only from a search summary that cited a 2025 DESI ring paper (arXiv:2506.16090). I did not open either page. UNVERIFIED. HSC has no per-deg2 figure in what I saw.
- The ECLIPSE DR1 lens paper (arXiv:2611.15883, abstract page opened) says nothing about collisional rings. A search summary said it flags about 20 ring-like objects with empty centres and a nearby companion; I could not find that in the abstract. UNVERIFIED. Full text needed.
- Euclid Q1 morphology (arXiv:2503.15310, abstract page opened): 378,000 galaxies with Galaxy Zoo and Zoobot classes. The abstract names bars, spirals and mergers and does not mention rings. Whether rings are a class is UNVERIFIED.

## Bearing on the limit and the 45 Myr age

Nothing changes. The simulations I could read put the visible ring at 100 to 200 Myr (item 2) and the structure's dissolution at about 200 Myr (item 3), with about one dynamical time per generation for a multi-ring state (item 1). All are single-target-disc models with a small intruder. The time two massive cores stay 2 to 25 kpc apart with two rings, as in the Infinity galaxy, is not given by any of them. I keep 45 Myr as the age of one system and keep reporting the limit with a lifetime as a free input. Item 5 is the one new caution: clumping at z around 1 could shorten the time a ring is recognisable.

## Not found

- Any simulation abstract that gives separation of the nuclei against time for a two-ringed collision of two comparable massive discs.
- Any HST or JWST ring survey with a count per deg2 at z around 1. Lavery+ 2004 is still the only rate source (see round 37).
- Any ring catalogue from Euclid with a stated sky area and completeness.

## Index lines

## Round 38 (2026-12-19): ring-phase lifetime in collision simulations, Euclid, JWST and ML ring catalogues

Nine papers read at abstract-page level; two are new ids (arXiv:2103.09873, ring fragmentation; arXiv:astro-ph/9806008, plumes in head-on collisions). Simulations give a visible ring of about 100 to 200 Myr and dissolution about 200 Myr after impact, but no core separation against time; no catalogue gives a ring density per deg2. Nothing changes the 45 Myr age or the limit. See LITERATURE_ROUND_38.md.
