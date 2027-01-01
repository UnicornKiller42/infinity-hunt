# Literature round 80 (2027-01-01): matching planted objects to real data

Question: how do recent CNN searches for rare galaxies and lenses make their injected or simulated training objects match the real images, and what do they say about mismatches? This is for item 19 in DECISIONS_NEEDED.md.

Method and limits. I checked docs/ first. My first reading went through a fetch tool that summarises pages. I then checked the statements about the seven papers below against the text of their arXiv HTML pages, with the tags stripped. I read the passages behind each statement, not the whole papers, and I did not inspect the figures. For things a paper does not say, such as shifts in the DR1 networks, I searched its text for the obvious words. I ran no code on images. Bottrell and others (2019) is older than the rest and is about galaxy mergers.

## What the papers do

- **Euclid Q1 lens search, model paper (arXiv:2503.15326).** Simulated arcs are painted onto real galaxies (Sect. 2.2.1). The simulations include the telescope PSF, and one set uses the local PSF and then adds Poisson noise (Sect. 2.2.1). All data sets were offered in the same six combinations of bands and scalings, and each model chose among them (Sect. 2.2). Augmentation differs between models. It includes rotations and flips, and also shifts or off-centre crops (Sects. 3.2.2, 4.1 and 4.5). One model also zooms from 0.75 to 1.3 (Sect. 4.1). The paper says the simulations could bias the models towards large Einstein radii, and it names other possible causes of that difference (Sect. 2.2.1).
- **Euclid DR1 lens networks (arXiv:2611.17420).** The cluster simulations add arcs to real HST images, which are then converted with PSF matching, resampling and noise adjusted to the Wide Survey depth (Sect. 2.1.1). Training has two stages (Sect. 3.4). The first uses simulated lenses with real non-lenses, and flips both classes in the same way. The second fine-tunes on real data only, where positives get all eight rotations and reflections and negatives only flips. I found no mention of shifts.
- **Euclid Q1 secondary nuclei, CNN test (arXiv:2511.02988, Sect. 5.3).** A nucleus is modelled as a Gaussian of 1 pixel sigma, convolved with the VIS PSF and added to real VIS images of early-type galaxies. Separations are 0.1 to 1.5 arcsec and I_E runs from 24.1 to 20.5. These mocks are used to estimate completeness, not to train the network. I saw no statement on flux calibration, noise, centring or augmentation.

## What they report about mismatches

- **PSF.** Li and others, KiDS lenses (arXiv:2110.01905, Sect. IV.2), compare simulated arcs whose PSF width is drawn from the observed seeing distribution with arcs that all get one average PSF per band. This is not matched to each galaxy, and the lens galaxies keep their real PSF. On simulated test data the two give nearly the same result. On 179 high quality candidates from earlier KiDS searches, the average PSF changes little for the one-band network, but strongly lowers completeness for the three-band network. No number for this loss is given in the text.
- **Realism in general.** Bottrell and others (arXiv:1910.07031) find that networks trained on idealised images do only slightly better than random on fully realistic ones (Sect. 3.1.5). Realistic noise and resolution alone were not enough; neighbouring sources were needed too (Sect. 3.1.4). They conclude that networks should see sky, resolution and crowding in training (Sect. 5).
- **Faint arcs.** Euclid Preparation XXXIII (arXiv:2307.08736, Sect. 4.5) finds that performance falls as the share of low S/N lenses rises. Networks trained on a selection of clearer lenses miss many of the fainter ones (Sect. 4.6). The selections are set by the number of source pixels, not by a magnitude cut.
- **Simulated against real.** Lines and others (arXiv:2512.05899) put part of their gap down to simulations that are too idealised, with more high S/N and complete rings than in real lenses (Sect. 4.6). The headline numbers of that paper are already in my notes.

I found no paper that measures the cost of a PSF that is too broad by a given factor on VIS, or of a centring offset. I also found none that calibrates injected fluxes to a MER PSF flux.

## Suggestions for item 19 (these are my suggestions, not taken from a paper)

1. Make the change to about 0.20 arcsec FWHM and use the oversampled bulges. A measured MER PSF would be better than a Gaussian if it is easy to get.
2. Score the old and the new network on both planted sets, 0.35 and 0.20 arcsec. A test set made with the same blur as the training set cannot show the mismatch.
3. Also compare how the two networks score the same real pairs and look-alikes. The KiDS result suggests that simulated tests can hide a PSF effect.
4. Set the planted total fluxes from the flux_detection_total values of real pairs, through the mosaic zero point, and report recall in flux bins down to the faint end. Do not treat flux_vis_psf as a total flux.
5. Fix flux ratio and separation with the existing flags, and add flips, 90 degree rotations and shifts. No source gives the size of the gain, so I expect nothing from it in advance.
6. Keep backgrounds with real neighbours and the same normalisation for training and scoring.

## Index lines

- LITERATURE_ROUND_80: lens searches paint objects onto real images with the VIS or local PSF and augment with rotations and flips, some also with shifts (arXiv:2503.15326, 2611.17420); a KiDS test (arXiv:2110.01905, Sect. IV.2) shows that using one average PSF instead of the spread of real seeing can be invisible on simulated test data and matter on real candidates (three bands, not one); no paper prices a too-broad VIS blur, so item 19 should cross-test both blurs and the same real pairs.
