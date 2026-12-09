# Plan

The question is how often a head-on collision leaves a black hole in the gap between the two cores, and for that I use Euclid Q1, COSMOS-Web and the Hubble archive for the images, Chandra, XMM and eROSITA for X-rays and VLA, LOFAR and ASKAP for radio.

The positives for the detector are synthetic figure-eights planted into real cutouts, the negatives are real cutouts plus hard ones like single rings, mergers and lenses, and the real Infinity galaxy stays out of training so that I can use it as a check. I start with a small CNN and only go to a bigger backbone if that is not enough. To get the completeness I plant fresh fakes again and measure how many the detector finds, and the gap test (`crossmatch.py`) then asks whether a source sits near the midpoint of the cores without being inside either one. The rate (`rate.py`) comes out with a Bayesian interval, or an upper limit if there are no hits, and the top candidates all get looked at by eye before I claim anything.

I don't report a rate without the completeness correction, X-ray coverage is patchy so only the covered sample counts towards a limit, and Euclid is only used for larger systems, where COSMOS-Web tells me how much that loses.

Milestones and tasks live on GitHub.
