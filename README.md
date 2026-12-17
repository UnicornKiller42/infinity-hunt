# The Infinity Hunt

Last year Webb found the Infinity galaxy ([arXiv:2506.15618](https://arxiv.org/abs/2506.15618)). Two galaxies hit each other head-on and left two cores with a ring around each, so it looks like a figure eight, and between the cores sits a supermassive black hole that is in neither of them. So far it is the only one known and it was found by eye.

I want to find out if there are more. First I train a detector on figure-eight collisions, with fake ones planted into real images, and run it over Euclid Q1, COSMOS-Web and the Hubble archive. Then I check for every collision it finds if the public X-ray and radio catalogues show a black hole in the gap. In the end this gives a rate, a few hits would mean a new way to build giant black holes and no hits would be a hard limit.

Weak spots are that the same object was published as the "Cosmic Owl" with a different reading, that Euclid is less sharp than Webb, that X-rays only work in deep fields and that the discovery team could run this before me.

Plan is in [docs/PLAN.md](docs/PLAN.md), tasks are in the issues.

The MER catalogue flags I use for pair selection are described in [docs/MER_FLAGS.md](docs/MER_FLAGS.md). `scripts/scan_dr1.py` can apply them with `--drop-spurious` and `--drop-dq-mask`, both off by default.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,ml,data]" && pytest
```

So far everything runs on one Hubble ACS tile from COSMOS, which has to be downloaded first with `fetch_acs_tile` in `infinity_hunt.cutouts` (it unzips to about 1.7 GB). `scripts/scan_acs.py` trains the network on planted figure-eights, scans the tile and writes the candidates, and `scripts/match_candidates.py` looks for X-ray and radio sources in the gap of every candidate with two cores. Nothing real has been found yet and the scan still flags hundreds of ordinary galaxies per tile, how far it is lives in [docs/STATUS.md](docs/STATUS.md).

Scanning every pixel does not work from a home connection, so for Euclid I start from the catalogue instead. A figure eight is two cores about an arcsec apart, and the Q1 catalogue has only 100 to 150 such pairs in 20 arcmin around a field centre. `scripts/scan_pairs.py` takes those pairs, reads a cutout at each by range request, and scores it. With `--mine` it trains with half of the real pairs as negatives and scores the other half, which brings the flagged share down from about 77% to under 10%. `scripts/collect_pairs.py` merges many runs and `scripts/pair_montage.py` makes picture sheets of what is flagged, so I can look at all of it by eye. `rate.py` turns the count into an upper limit per square degree.

Where it stands: the pair scan has been run over circles of 18 arcmin in all three Euclid Deep Fields (EDF-N, EDF-F, EDF-S). On planted systems the net finds 93 to 97%, and it scores the real Infinity galaxy high when I show it to the net the way Euclid would see it. I looked at every flagged pair by eye and none is a figure eight. Every pair was judged once (half of them by a net that trained on the other half and the other way round), which is about 15 square degrees of effective area. I then ran the same chain over a 105 square degree pilot of Euclid DR1 (6929 close pairs, 13 flagged, none is a figure eight). Together that is about 120 square degrees and a 95% upper limit of roughly 0.05 figure eights per square degree, assuming that half of the real ones would make it through the whole chain. This holds only for systems whose cores are brighter than about 3 microjansky with a flux ratio of at most 3. The Infinity galaxy itself is fainter than that in the Euclid catalogue, so the search does not cover objects as faint as the one we know. The catalogue step is the weakest part, because I only estimated how many real figure eights it would list as a close pair. The numbers and the dates are in [docs/STATUS.md](docs/STATUS.md).

## Related work

These are the papers that matter most for this project. The full list with notes on what I read and what I did not is in [docs/LITERATURE.md](docs/LITERATURE.md).

- van Dokkum et al. 2025, "The Infinity Galaxy", ApJL 988, L6, [arXiv:2506.15618](https://arxiv.org/abs/2506.15618). The discovery paper and the template for everything planted here.
- van Dokkum et al. 2025, NIRSpec follow-up, ApJL 990, L48, [arXiv:2506.15619](https://arxiv.org/abs/2506.15619). It confirms the gas cloud between the cores and shows that both nuclei can host an AGN too.
- Li et al. 2026, "The Cosmic Owl", ApJ 999, 40, [arXiv:2506.10058](https://arxiv.org/abs/2506.10058). The same object found through Chandra, read as twin collisional rings.
- Euclid Collaboration 2025, Q1 overview, [arXiv:2503.15302](https://arxiv.org/abs/2503.15302), and the MER paper by Romelli et al., [arXiv:2503.15305](https://arxiv.org/abs/2503.15305). The MER paper describes the catalogue whose close pairs I start from. Of the overview I only read the abstract. For DR1 I rely on its overview, [arXiv:2611.16510](https://arxiv.org/abs/2611.16510), of which I also read only the abstract.
- Elagali et al. 2018, "Ring galaxies in the EAGLE hydrodynamical simulations", MNRAS 481, 2951, [arXiv:1807.08251](https://arxiv.org/abs/1807.08251), on ring galaxies and how their number changes with redshift in a simulation. Madore, Nelson and Petrillo 2009, ApJS 181, 572, [arXiv:0902.4629](https://arxiv.org/abs/0902.4629), is the catalogue of collisional rings that gives the local rarity. How ring numbers evolve with redshift is not settled, so I do not assume one value.

Everything above was read at the arXiv page, at least the abstract. I left out papers I only know from search summaries, and as far as I know nobody has published a search for twin-ring systems or a rate (a quick check from December 2026, to be repeated before any write-up).

## Credits

Data:

- Euclid Q1 and DR1 images and catalogues, through IRSA (the Euclid data are from ESA, the archive is at IPAC/Caltech). Before reusing anything from DR1 I still have to check its data licence, because I have not read it.
- COSMOS Hubble ACS tiles and COSMOS-Web NIRCam mosaics, also through IRSA.
- X-ray and radio catalogues through the VizieR ASU interface on the CfA mirror (`vizier.cfa.harvard.edu`), because the CDS server was not reachable from here.

Software the code uses today (the licences are from my own knowledge of these projects, not checked against the installed versions):

| Package | Licence |
| --- | --- |
| numpy | BSD-3-Clause |
| scipy | BSD-3-Clause |
| astropy | BSD-3-Clause |
| torch | BSD-style |
| requests | Apache-2.0 |

`astroquery`, `pandas`, `fsspec`, `aiohttp`, `torchvision` and `matplotlib` are optional extras in `pyproject.toml` and are not listed here.

Optional, in a separate venv:

- Test objects for the injection tests are planted with GalSim 2.8.5 (GalSim Developers, BSD licence, https://github.com/GalSim-developers/GalSim; Rowe et al. 2015, Astronomy and Computing 10, 121). I do not change GalSim; I only use it to draw synthetic objects. GalSim is optional and lives in its own throw-away venv (`~/.cache/ih-galsim-venv`), not in the main environment. `scripts/inject_galsim.py` imports it only when it is needed. I vetted it first, see [docs/GALSIM_VET.md](docs/GALSIM_VET.md).

SourceXtractor++ (LGPL-3.0) and Zoobot (GPL-3.0 according to the GitHub API, not confirmed in a licence file) are not used in this repository. They are only candidates for the injection tests described in [docs/INJECTION_PLAN.md](docs/INJECTION_PLAN.md).
