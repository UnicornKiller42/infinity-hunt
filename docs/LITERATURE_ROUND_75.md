# Literature round 75 (2026-12-31): is there a visibility time for two rings at once?

Question: has anyone published how long collisional rings, and in particular two rings from one head-on collision, stay visible? This matters because my rate limit uses 45 Myr, the Infinity galaxy's time since collision.

Method and limits. I first grepped docs/ for lifetime, timescale and visibility, and checked new names and ids against docs/ before counting them as new. I ran web searches and opened HTML pages only. The fetch tool summarises pages, so "page opened" means I saw the page through that summary. I ran no code.

## Result in one line

I still found no visibility time for two rings, but there is a simulation with rings in both galaxies that I had missed (Vollmer and others 2012, on the Taffy galaxies); it gives the time the rings appear and no time they vanish, so the rate limit does not change.

## References

1. B. Vollmer, J. Braine and M. Soida, "A dynamical model for the Taffy galaxies UGC 12914/5", arXiv:1209.6052 (abs page and HTML opened; NEW; the abs page says accepted by A&A, DOI 10.1051/0004-6361/201219668; the journal page refused the fetch, so I did not see it). The reference list in the summaries was not consistent about further authors, so I name only these three.
   A head-on collision of two gas-rich discs with a mass ratio of 2.3, sticky-particle gas, collisionless stars and halos. Sec. 3.1 says both galaxies develop stellar and gaseous rings from 20 Myr after impact; Sec. 3.3 says prominent rings after 30 Myr. The collision rate curves run to 50 Myr. The text I saw gives no time at which the rings fade, and does not say how they look at 50 Myr. The best fit puts the Taffy impact 23 to 24 Myr ago. For the real galaxies, the only ring mentioned is in UGC 12914 (Sec. 4.1); I saw none for UGC 12915.
   What it changes: round 5 said there is no published simulation of two ringed discs, and round 27 said all the simulations model one ring on a primary disc. Both statements are too strong. This is a comparable-mass run with two ringed discs, although not equal masses and not built to measure ring visibility.

## What it means for the rate limit

The density limit in docs/NOTE_DRAFT.md is 1.0e-8 per Mpc3, and the formation rate is that density divided by the visible time (1.04e-8 in the unrounded form used in docs/LITERATURE.md).

| visible time | rate limit (per Mpc3 per Gyr) | share of a major merger rate of 1e-4 |
|---|---|---|
| 30 Myr | 1.04e-8 / 0.030 = 3.5e-7 | 0.35% |
| 45 Myr (current) | 1.04e-8 / 0.045 = 2.3e-7 | 0.23% |

The 30 Myr row is only an illustration: rings from 20 Myr, counted up to the last time the paper covers, 50 Myr. It is not a measured window, because nothing says the rings are gone at 50 Myr. If they appear at 20 to 30 Myr, a 45 Myr window means they last until 65 to 75 Myr after impact. The paper neither supports nor rules that out.

So the headline stays at 45 Myr and 2.3e-7. The sentence "I found no published figure-eight lifetime" in the note is still correct. If the note mentions simulations, one sentence would do: a model of the Taffy galaxies has rings in both discs from 20 to 30 Myr after impact but does not say how long they last (Vollmer et al. 2012).

## Seen and not useful for the lifetime

- T. Yeager and C. Struck, arXiv:2001.03795 and arXiv:1903.12323 (HTML opened; NEW ids). Taffy-type splash bridge models. I saw a ring described in one galaxy only, and no ring lifetime.
- Khoperskov and others, arXiv:2502.16642 (HTML opened; NEW id). Models of two colliding spirals; no rings described and no ring lifetime.
- Guo and others 2022, ApJ 926, 224 (journal HTML opened; NEW). Head-on hits of clumpy discs by a satellite; the 0.4 to 0.6 Gyr given there is the life of the clumpy state, not of a ring.
- The "few hundred Myr" ring lifetime in the Cosmic Owl paper is already in docs (from Struck 2010).

## Index lines

- LITERATURE_ROUND_75: no published visibility time for two rings; Vollmer, Braine and Soida 2012 (arXiv:1209.6052, Taffy model, mass ratio 2.3) has rings in both galaxies from 20 to 30 Myr, followed to 50 Myr, with no end time. Rate limit unchanged at 2.3e-7 per Mpc3 per Gyr for 45 Myr.
