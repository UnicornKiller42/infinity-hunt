# Literature round 41 (2026-12-19): machine-learning searches in Euclid for rare morphologies, and what they say about the human workload per deg2

Question: what have the Euclid Q1 and DR1 machine-learning searches for mergers, lenses, ring galaxies, double nuclei and odd objects found, do any of them use close-pair or double-nucleus detection, and which published false-positive rates and inspection counts let me estimate how many candidates per deg2 need a human look?

Method and limits. Web searches by topic, then the arXiv abstract page for every id in the list. Everything is abstract level; I read no full text this round. Where an item rests on a search snippet only I say so, and numbers from a snippet alone are marked UNVERIFIED. I grepped every id against docs/*.md. All per-deg2 figures are my own division of numbers in the abstracts and are labelled as such.

## Result in one line

The only published Euclid searches that come near my case are the dual-AGN CNN (arXiv:2508.19494) and the secondary-nuclei search (arXiv:2511.02988), and neither is aimed at two ringed nuclei. The lens searches give the best workload numbers: the final A/B density is about 7.5 to 7.9 per deg2 (my division), but the human load is much larger, because the best CNN needs a person to grade about 64 objects per deg2 to find about 7 lenses (my division). No paper gives a false-positive rate for a pair or ring search. For my own planning I would budget 10 to 60 objects per deg2 for a first human look if my detector behaves like a lens CNN, and I would measure it, not assume it. My limit of 3 / (A x C) does not change.

## Papers

1. arXiv:2508.19494, Ulivi, Mannucci, Scialpi, Marconcini, Cresci, Marconi and others 2025, a CNN search for dual and lensed AGN at sub-arcsec separations (abstract page opened; already in LITERATURE.md).
   The network finds close companions to known quasars down to about 0.15 arcsec. It was run on about 6,000 Q1 quasars. About 0.25% are dual-AGN candidates near 0.4 arcsec (about 3 kpc at z = 1). Most candidates above 0.5 arcsec are probably stars, and the contamination below 0.5 arcsec is estimated under 20%. The abstract gives no area, no absolute counts and no inspection numbers; 0.25% of 6,000 is about 15 objects, which is my arithmetic. Changes my approach or limit: no. This is the closest published double-nucleus detector and it works on cutouts centred on a known bright source. My search has no such list. The contamination figure of 20% is for a very bright, point-like pair and will not carry over to faint extended nuclei.

2. arXiv:2511.02988, Fabricius, Saglia, Balzer, Ecker, Thomas, Bender and others 2025, secondary nuclei in early-type galaxies (abstract page opened; already in LITERATURE.md).
   A preliminary sample of 666 candidate systems in 504 hosts. Most lie at 3 to 15 kpc projected separation; 44 are below 2 kpc, and the authors argue these are unlikely to be chance alignments. They say CNNs could find multiple nuclei in DR1, which they describe as about thirty times larger than Q1. The abstract does not give the area or say how the candidates were inspected. If the area is the 63 deg2 of Q1 (UNVERIFIED, not stated), then 666 systems would be about 10 per deg2 (my division). Changes my approach or limit: no. It is a published count of double-nucleus candidates, so it is a reality check for my pair counts, but it is built on early-type hosts and secondary nuclei, not on two ringed nuclei.

3. arXiv:2503.15317, La Marca and the Euclid Collaboration 2025, Q1 galaxy mergers and AGN (abstract page opened; already in LITERATURE.md).
   CNNs trained on simulations classify galaxies at z = 0.5 to 2 with stellar mass above 10^9.8 Msun as mergers or non-mergers. AGN fractions are 2 to 6 times higher in mergers than in controls. The abstract gives no purity, completeness or counts. A search snippet says a public merger catalogue with one probability per source is on Zenodo, and that its completeness and purity depend on redshift, mass and threshold (UNVERIFIED, snippet only). Changes my approach or limit: no. It would be the obvious public cross-match for my candidate list, but a merger score is for any merger and does not single out head-on collisions.

4. arXiv:2503.15310, Walmsley, Huertas-Company, Quilley, Masters and the Euclid Collaboration 2025, first visual morphology catalogue (abstract page opened; already in LITERATURE.md).
   378,000 Q1 galaxies that are bright (I_E below 20.5) or extended (area of 700 pixels or more), classified by Zoobot fine-tuned on a one-month Galaxy Zoo campaign, with ongoing mergers among the features. That is about 6,000 galaxies per deg2 over 63 deg2 (my division). The abstract gives no merger fraction and no volunteer count. Changes my approach or limit: no. It sets the scale of the parent sample a human-trained model has seen, and it tells me volunteers labelled a few thousand objects per month, not the whole catalogue.

5. arXiv:2512.05899, Lines, Collett, Holloway and the Euclid Collaboration 2025, machine-learning lens detection on real Q1 data (abstract page opened; already in LITERATURE.md).
   A network trained on simulations reaches 92% completeness at 100% purity on simulated lenses, but on real Q1 data only 50% completeness at 24% purity. Adding real lenses and real false positives to the training set raises the expected completeness by 25 to 30 points. This is the best published false-positive number I found. At 24% purity, a person looks at about 4 objects per true lens. With about 7.9 lenses per deg2 (item 7) and 50% completeness, that is about 12 candidates per deg2 to look at (my arithmetic, one-step and rough). Changes my approach or limit: yes, in planning. It shows that a detector tuned on simulated rings will probably lose half its completeness and most of its purity on real data. I should state my completeness bracket of 0.3 to 0.8 as a simulation-to-sky gap and I should make the injection test use real Euclid backgrounds and real impostors.

6. arXiv:2604.06648, Xu, Chen, Li, Cooray and the Euclid Collaboration 2026, AgileLens, a CNN pipeline for strong lenses in Q1 (abstract page opened; NEW to our notes).
   After three rounds of fine-tuning, human grading of the top 4,000 CNN-ranked candidates gave 441 grade A/B, of which 311 were already in the Q1 catalogue and 130 were new (9 A, 121 B). The model recovers 740 of 905 known candidate lenses (81.8%) within its top 20,000. Each training iteration took about a week for a small team. Divided by 63 deg2 (my arithmetic): 4,000 graded is about 64 per deg2 for 7.0 A/B per deg2, a precision of 11% on the graded list, and the top 20,000 is about 320 per deg2 for 82% completeness. Changes my approach or limit: yes, in planning. This is the cleanest published inspection load: for a lens CNN, the human cost per true candidate is about 9 objects, and the cost of the last 18% of completeness is about five times the graded list. It also says the next step is calibrating the selection function by injection, which is what I am doing.

7. arXiv:2611.15883, Lines and the Euclid Collaboration 2026, ECLIPSE A, DR1 strong lens catalogue (abstract page opened; already in LITERATURE.md).
   15,072 high-confidence candidates over 2,000 deg2 (6,073 grade A, 8,999 grade B), plus 9,010 grade C published with them. 68 million sources passed the selection out of about 900 million. Five ML models were combined, with about 7,000 citizen scientists and 67 experts. Per deg2 (my division): 7.5 A/B, about 12 with C, and about 34,000 sources screened by machines. The abstract does not give the number of objects people inspected, or a false-positive count, or the number of ring-like objects. An earlier search snippet (UNVERIFIED) says about 20 ring-like objects with empty centres and a nearby companion were flagged as probable collisional rings; I have not seen that in the abstract. Changes my approach or limit: no. It confirms that A/B density is about 7.5 per deg2 at DR1 scale, and that the human work is done by thousands of volunteers, not by one person. My list must be small enough for one person.

8. arXiv:2503.15312, Siudek, Huertas-Company, Smith, Martinez-Solaeche, Lanusse and the Euclid Collaboration 2025, multi-modal foundation model for Q1 (abstract page opened; already in LITERATURE.md).
   AstroPT trained on about 300,000 images with SEDs. Embeddings isolate outliers, and adding SEDs helps find anomalies such as ringed or interacting galaxies. The abstract gives no outlier counts or false-positive rate. Changes my approach or limit: no. It is the only Q1 odd-object paper I opened that names rings, but it gives no rate I can use for the human load.

Extra, read in this round and already known: arXiv:2609.36096 (Sreejith and Nichol 2026, abstract page opened; already in LITERATURE.md, EUCLID_Q1_RINGS.md). The abstract gives the best odd-object precision: among the first 100 objects inspected, PineForest recovered 70 merging or disturbed galaxies, against 29 for Astronomaly. A hybrid search of 10,000 images gave 799 unusual objects (8%, my division). Nothing new for the limit.

## Which ids are new

Checked with grep over docs/*.md.

- NEW: arXiv:2604.06648.
- Already in docs: arXiv:2508.19494, arXiv:2511.02988, arXiv:2503.15317, arXiv:2503.15310, arXiv:2512.05899, arXiv:2611.15883, arXiv:2503.15312, arXiv:2609.36096.
- Also seen, not used: arXiv:2503.15324 (SLDE A, 497 lenses in 63 deg2, 250 grade A; already in LITERATURE.md), arXiv:2604.13170 (already in docs), arXiv:2604.21977 (AstroVink, a title in a search result only; UNVERIFIED and not opened).

## Estimate for my workload

My own arithmetic, with the inputs above and nothing more.

- The lens case sets a floor: about 7.5 to 7.9 final candidates per deg2.
- The human load before the final list is 12 per deg2 (Lines purity, with completeness 0.5) to 64 per deg2 (AgileLens graded list). Over my 120 deg2 (the Q1 part of that, about 15 deg2 in my own count, could not be reproduced, see decision 3 in docs/DECISIONS_NEEDED.md) that is about 1,400 to 7,700 objects for a first look.
- My target is about 1,000 times rarer than a lens, so a detector with a similar precision would leave only a few objects. The load will not come from true targets. It will come from the false positives of a pair detector, and no paper tells me that rate for pairs. The only pair-type number is the under 20% contamination in item 1, which holds only below 0.5 arcsec around bright quasars.
- So the planning figure is a range, and the injection test with real impostors is what turns it into a number.

## Not found

- A published false-positive rate for a ring-pair or double-nucleus detector run on blind Euclid imagery.
- A Euclid paper that states how many objects humans looked at for a merger or ring search, as opposed to lenses.
- A Euclid collisional-ring catalogue made with a classifier (a search result said none is known, UNVERIFIED).

## Index lines

## Round 41 (2026-12-19): Euclid machine-learning searches for rare morphologies and the inspection load

Eight papers read at abstract-page level plus one extra; one new id (arXiv:2604.06648), seven already in LITERATURE.md (arXiv:2508.19494, arXiv:2511.02988, arXiv:2503.15317, arXiv:2503.15310, arXiv:2512.05899, arXiv:2611.15883, arXiv:2503.15312; extra arXiv:2609.36096). Closest to my case: the dual-AGN CNN and the secondary-nuclei search; no published pair or ring false-positive rate. Lens searches give the workload: about 7.5 to 7.9 A/B per deg2 (my division), a first-look load of 12 to 64 objects per deg2, a sim-to-sky purity drop to 24% at 50% completeness. Planning range 1,400 to 7,700 objects over 120 deg2, to be measured by injection with real impostors. The limit 3 / (A x C) is unchanged. See LITERATURE_ROUND_41.md.
