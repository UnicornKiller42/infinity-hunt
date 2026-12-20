# Literature round 62 (2026-12-19): how artefacts make fake close pairs or fake figure-eight shapes in Euclid VIS/MER data

Question: which instrument and pipeline artefacts in Euclid VIS and MER can produce a fake close pair or a fake figure-eight (spikes, ghosts, cosmic rays, persistence, detector edges, tile seams, over-deblended galaxies), what do the MER flags (spurious_flag, DEBLENDED_FLAG, DET_QUALITY_FLAG) catch, and are there published fractions? I grepped docs/LITERATURE.md, docs/MER_DEBLENDING_LIMITS.md and docs/MER_FLAGS.md first, so this round only adds what they do not already hold.

Method and limits. I downloaded four PDFs, converted them to text and searched the text for the topics above, then read the passages around the hits. I did not read any of them end to end. Abstract pages and web-search summaries are marked as such. I ran no catalogue query and edited no existing file. Anything I could not open at the source is marked UNVERIFIED.

## Result in one line

The papers I read document spikes, ghosts, cosmic rays, bad pixels and over-deblending as known sources of false detections, and they say how each is flagged. They give no rate of fake close pairs. The only numbers that bear on false sources are a 1.6% cosmic-ray pixel fraction, a masked area of 1 to 15% of a tile, a design target of under 1% false detections, and one wide-versus-deep tile where about 16% of the wide objects had no deep counterpart. None of these is a pair statistic.

## What I had already

Already in the docs, so not repeated: the Q1 MER spurious classifier (430,000 training sources, 90% of true spurious caught and 0.13% of real flagged at 0.5), the 0.7 advice from the DR1 paper, the DET_QUALITY_FLAG bit table, the over-deblended spirals in Q1 Fig. 5, the wide-over, deep-under deblending remark (arXiv:2611.17832), and my own 20,000-row IRSA count in MER_FLAGS.md (33 to 38% spurious among rows in the bright-star-mask bits). The VIS paper arXiv:2503.15303 is cited in several rounds, but none of them has the cosmic-ray or ghost numbers below.

## References

1. McCracken and others (Euclid Collaboration) 2025, "Euclid Quick Data Release (Q1). VIS processing and data products", arXiv:2503.15303 (PDF text searched, passages read: Sects. 2.1, 3.7, 4.7 and the flag list in the appendix; not read end to end).
   Cosmic rays: LACosmic is used to flag them. The earliest images showed many cosmic rays that were only partly flagged, and on-orbit shapes differ from the pre-launch expectation, with many "fat" ones. In nominal VIS images about 1.6% of pixels are flagged as cosmic rays. The authors built simulated images from real cosmic rays in dark frames and used ROC curves to tune the parameters. I did not read the final TPR and FPR.
   Ghosts: light reflected at the back surface of the dichroic gives out-of-focus ghosts of bright stars (I_E below 14). The attenuation is about 1e-6 over the ghost area and the ghost sits a few hundred pixels from its star. A model predicts the position and brightness, and the pixels are flagged. The paper says no attempt is made to model or subtract the ghosts. The example ghost in Fig. 14 is about 3000 to 4000 ADU above the background (for a star with I_E = 5.5).
   Blooming: charge overflows into neighbouring pixels of the same column below full well in the thick CCDs, with a threshold set per quadrant.
   Pixel flags: the appendix example lists the bit names INVALID, HOT, COLD, SAT, COSMIC, GHOST, BAD_COLUMN, BAD_CLUSTER, CR_REGION, OVRCOL, CHARINJ, SATXTALKGHOST, ADCMAX and NO_DATA. So ghosts, charge injection lines and saturation crosstalk ghosts have their own pixel-level flags in the VIS frames.
   Charge transfer inefficiency: no correction in Q1. The stated effect for a bright star at the end of May 2024 is a flux loss of about 3e-4 and a spurious astrometric shift of about 2e-3 pixel, so it moves centroids by far less than a close-pair separation.
   Persistence: I found no statement on VIS persistence in the passages I read (UNVERIFIED that none exists elsewhere in the paper).
   What it means for me: a cosmic-ray residue or a ghost can appear as a second compact source only if the VIS cosmic-ray and ghost pixel flags fail, and MER then sees only the stacked image. The ghost is faint and several hundred pixels from its star, so as a fake partner at 0.3 to 2 arcsec it is not a likely route. A partly flagged fat cosmic ray in a single frame, surviving the stack, is more plausible, but I have no number for how often. In a stack of several dithers a cosmic ray hits a given sky position rarely, and I did not read how many exposures are combined per position in the wide survey.

2. Romelli and others (Euclid Collaboration) 2025, "Euclid Quick Data Release (Q1): from images to multiwavelength catalogues: the Euclid MERge processing function", arXiv:2503.15305 (PDF text searched, Sects. 4.3, 8.2, 8.3 read).
   Design target: the detection parameters were calibrated on simulated images "to produce a rate of false detections < 1%". That is a design aim on simulations, not a measured rate in the data.
   Deblending: two DENCLUE parameters were tuned on the True Universe simulation to minimise the total number of over- and under-deblended sources against a ground-truth segmentation. The paper gives no residual rate of over-deblended sources.
   Bright stars: for each Gaia star the mask is a disc, three rectangles for the diffraction spikes and a rectangle for VIS blooming, with sizes that scale with brightness. Sources inside are flagged in DET_QUALITY_FLAG in two bits. The paper states that stars with their spikes and blooming "are difficult to handle in the detection, deblending, and photometry".
   Fig. 5: a galaxy near two bright stars has its segmentation map disturbed by a spike, which pulls an unrelated nearby source into the galaxy's segment. The paper counts this as a deblending failure, so a spike can produce a fake neighbour inside one segment, not only separate fake sources.
   Tile borders: the tiles overlap to avoid border problems, and objects are kept by their distance to the tile border. I did not read the exact rule, and the DR1 release note on duplicates (about 1e-5, already in LITERATURE.md) is the only number I have for seam duplicates.
   What it means for me: the star mask covers the spike regions I would worry about, but only for Gaia stars inside its size model, and the mask size is a simple geometric shape.

3. Kuemmel and others (Euclid Collaboration) 2026, "Euclid Data Release 1 (DR1): The MERge processing", arXiv:2611.17832 (PDF text searched, Sects. 2.7, 2.8 and 5.1 read; I did not read it end to end).
   Masked area: bright star masks cover about 1 to 5% of a wide-survey tile depending on Galactic latitude. In the deeper fields, where several roll angles put spikes at different angles, the masked area grows to 2 to 10% in EDF-S and 3 to 15% in EDF-N. The text says a close look shows these spike signatures are not all equally real, which I did not follow up.
   Wide versus deep comparison (Sect. 5.1, one wide tile in EDF-S): of 114,810 wide objects, 96,704 have a deep counterpart within 0.3 arcsec. That leaves 18,106 unmatched, which is 15.8% (my arithmetic). Of the unmatched, 54% are VIS-detected and 46% are NIR-detected, while only about 20% of all objects are NIR-detected. That puts about 9,800 unmatched VIS objects, about 8.5% of the wide list, again by my arithmetic. The paper attributes the unmatched objects to a short list: false detections along wide-survey diffraction spikes (these are marked in DET_QUALITY_FLAG), different S/N between wide and deep that changes the deblending, diffuse NIR features that the deep data do not confirm, and cosmic rays or bad pixels in the NIR images that were not recognised and give sharp-edged false NIR detections.
   Over-deblending: the text says the wide-versus-deep matching points to over-deblending in the wide data and under-deblending in the deep data, and that a smaller deblender scale factor would split more small features and could over-deblend others. It adds that "the number of isolated false VIS detections is small". It gives no number for that.
   Caveat for the 16%: one tile, wide against deep, and an unmatched wide object is not automatically an artefact, since the deep image can be deeper in a different way or deblended differently. I would not quote 16% as a false-source fraction.
   What it means for me: the paper itself shows that in the wide data a first source of fake VIS objects is the spike, and a second is the deblending split. It does not say how many of the fake VIS objects have a real neighbour within 2 arcsec.

4. Euclid Collaboration 2024, "Euclid. II. The VIS instrument", Cropper and others, arXiv:2405.13492 (abstract page only, opened).
   The abstract mentions control and calibration of observational biases and says nothing on cosmic rays, persistence or ghosts. I did not open the PDF. UNVERIFIED whether the full text has a section on these. It is the reference that the Q1 papers cite for the VIS ghost, as I understand a search summary, UNVERIFIED.

## Seen only in search summaries, not opened

- arXiv:2612.13845, Pontinen, Granvik and others, "Euclid: Asteroid and comet detections from the Euclid Ecliptic Survey". I downloaded the PDF but the text extraction returned nothing. A search summary says a visual review found 22 false positives, made from diffraction-spike segments or from moving ghosts or reflections. UNVERIFIED. If right, it shows spikes cut into pieces can look like separate compact sources to a detector, which is the same path a figure-eight impostor would take.
- arXiv:2611.16766, "Euclid Data Release 1 (DR1). Persistence in NISP detectors", and arXiv:2611.16119, "DR1 near-infrared processing and data products". Search summaries only. They concern the NISP infrared detectors, not VIS. The second is said to report better persistence masking than Q1 and sometimes over-masking. UNVERIFIED. For me this matters only for NIR-only MER sources, which my VIS-based pair search does not use.
- arXiv:2610.29682, Q1 XLV, intracluster light processing. A search summary says VIS persistence is negligible. UNVERIFIED, and I did not see the sentence myself.
- The NISP optical ghosts paper ("Euclid VI", A&A 707, A226): a search summary only, and I did not get its arXiv id. NIR only.
- arXiv:1902.00044 (Euclid preparation IV) is already in LITERATURE.md, with the remark that strong deblending picks up star-forming regions as galaxies. I did not reopen it.

## What the flags are documented to catch

Put together from items 1 to 3 and from MER_FLAGS.md:

- DET_QUALITY_FLAG: bright-star mask bits (VIS and NIR separately) for spikes, saturated centres and blooming; bit for saturated sources; bit for sources near a tile border; bit for sources inside an extended object area; bit for sources skipped by the deblender; and bits for blended or contaminated sources. The DR1 paper confirms that spike false detections are meant to be marked this way. It does not say the marking is complete.
- DEBLENDED_FLAG: only says the source came from a blended parent. It cannot tell a real double from a split single galaxy, and the papers I read do not test it that way.
- spurious_flag: a random forest trained on simulated sources whose labels come from matching the True Universe catalogue (within 0.2 arcsec real, no match within 0.8 arcsec spurious). Its training truth contains no spikes from real optics, no real ghosts and no real cosmic-ray residue, as far as I can tell from the description, which is a simulation of pre-launch design. So its recall on real spike debris is not something the papers measured. This is my reading and I did not check the simulation paper (Serrano 2024, not opened).
- Nothing in the papers flags "this source is a fragment of a clumpy disk". The closest is the extended-object-area bit (512), which MER_FLAGS.md already treats as a warning and not a rejection.

## Not found

- Any published rate of fake close pairs, or of over-deblended sources, at 0.3 to 2 arcsec separation. The Q1 and DR1 papers state only the design target (under 1% false detections on simulations) and the qualitative remarks above.
- Any paper that splits bright H II regions or clumps in a disk into several MER sources and counts them. Only the spiral-arm case in Q1 Fig. 5 appeared.
- Any statement on detector edges or readout-register effects creating pairs, apart from the CTI numbers in item 1 (small) and the border bit in DET_QUALITY_FLAG.
- A VIS persistence statement that I could read myself.
- Tile-seam duplicates beyond the 1e-5 figure already in LITERATURE.md.

## Consequences for the figure-eight search

- Spike debris and the spike-pulled fake neighbour in a segment (item 2, Fig. 5) are the best documented artefact route, and the two star-mask bits are the matching cut. My own IRSA count already shows 33 to 38% spurious in those bits, so dropping them is consistent with both the papers and my count.
- A pair inside one over-deblended extended galaxy remains the hardest case, since neither flag is built to catch it. For a figure-eight candidate the visual check has to ask whether the two lobes are two sources or one galaxy split by the deblender. That is a grading rule, not something a flag can do.
- A fake pair from a ghost or a cosmic ray looks unlikely at 0.3 to 2 arcsec from the documents I read: ghosts lie hundreds of pixels from their star, and the cosmic-ray pixels are flagged before the stack. I cannot put a number on the cosmic-ray residue.
- I would not quote the 16% unmatched share as a false-source rate in the writeup. It can go in as a one-tile example of how wide and deep MER disagree.

## Grep results, which ids are new

Checked against docs/*.md:

- Already in docs: arXiv:2503.15303, arXiv:2503.15305, arXiv:2611.17832, arXiv:1902.00044.
- New this round, abstract page opened: arXiv:2405.13492 (lighter than a full read). New this round, PDF text searched: nothing new in id terms, but the passages in items 1 to 3 are new to the docs (cosmic-ray fraction, ghost properties, pixel flag names, CTI numbers, masked-area ranges, the wide-versus-deep unmatched counts, the under-1% design target).
- New, search summary only: arXiv:2612.13845, arXiv:2611.16766, arXiv:2611.16119, arXiv:2610.29682.

## Index lines

## Round 62 (2026-12-19): artefacts that fake close pairs or figure-eight shapes in Euclid VIS/MER data

Four entries read at passage level from PDF text (arXiv:2503.15303, arXiv:2503.15305, arXiv:2611.17832) or abstract level (arXiv:2405.13492), plus four search-summary items marked UNVERIFIED (arXiv:2612.13845, arXiv:2611.16766, arXiv:2611.16119, arXiv:2610.29682). New numbers: about 1.6% of VIS pixels flagged as cosmic rays in nominal images; VIS dichroic ghosts for stars with I_E below 14, attenuation about 1e-6, offset a few hundred pixels, not subtracted; bright-star masks cover 1 to 5% of a wide tile and up to 10% (EDF-S) or 15% (EDF-N) in the deep fields; MER detection tuned to under 1% false detections on simulations; in one wide tile 18,106 of 114,810 objects (15.8%, my arithmetic) have no deep counterpart within 0.3 arcsec, 54% of them VIS-detected, caused by spikes, deblending differences, diffuse NIR features and unflagged cosmic rays or bad pixels. Not found: any published rate of fake pairs or over-deblended sources at 0.3 to 2 arcsec, any count of split H II regions, any VIS persistence statement I could read.
