# Plan

The question is how often a head-on collision leaves a black hole in the gap between the two cores (the reading of paper I; the Cosmic Owl paper puts two AGN, one per nucleus). For the images I use Euclid Q1, COSMOS-Web and Hubble, for X-rays Chandra, XMM and eROSITA, for radio VLA, LOFAR and ASKAP.

First I plant synthetic figure-eights into real cutouts as positives, and use real cutouts plus hard ones (single rings, mergers, lenses) as negatives. The real Infinity galaxy stays out of the training so I can use it as a check. Then a small CNN, a bigger backbone only if that is not enough. To get the completeness I plant fresh fakes and measure how many get found. The gap test in `crossmatch.py` checks if a source is near the midpoint of the cores and not inside one of them, and `rate.py` turns the counts into a rate with an interval, or an upper limit if there are no hits. All top candidates get looked at by eye.

No rate without the completeness correction, only the X-ray covered sample counts towards a limit, and Euclid is only used for larger systems. This was the original plan. The limit I quote now is not built that way (docs/RESULTS.md, section 3).

Milestones and tasks are on GitHub.
