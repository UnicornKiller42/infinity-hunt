# The Infinity Hunt

Last year Webb found the Infinity galaxy ([arXiv:2506.15618](https://arxiv.org/abs/2506.15618)). Two galaxies hit each other head-on and left two cores with a ring around each, so it looks like a figure eight, and the two discovery papers disagree on the black hole: paper I puts one supermassive black hole between the cores, in neither of them, while the Cosmic Owl paper puts two AGN, one per nucleus, 1.17 arcsec apart. So far it is the only one known and it was found by eye.

I want to find out if there are more. First I train a detector on figure-eight collisions, with fake ones planted into real images, and run it over Euclid Q1, COSMOS-Web and the Hubble archive. Then I check for every collision it finds if the public X-ray and radio catalogues show a black hole in the gap (or on the nuclei, if the Cosmic Owl reading is right). In the end this gives a rate: a few hits would mean a new way to build giant black holes, and no hits would give an upper limit.

Where it stands: I have scanned about 120 square degrees (105 of Euclid DR1 and 15 of Q1; the Q1 15 is my own count from scan logs that are gone, so it cannot be re-run, see decision 3 in docs/DECISIONS_NEEDED.md) and looked at every flagged pair by eye. I found nothing, so for now there is only a 95% upper limit of about 0.05 per square degree at an assumed completeness of C = 0.5 (0.083 to 0.031 for C = 0.3 to 0.8, a bracket I assume). That number rests on an assumed detection completeness that I have not measured yet, and it only holds for bright cores. On 26 Dec I also found a leak in how the DR1 pilot was scored (docs/RESULTS.md, section 2). The code is fixed, but I have not rescored the pilot yet. The Q1 runs had a related one, which I cannot redo.

Weak spots are that the same object was published as the "Cosmic Owl" with a different reading, that Euclid is less sharp than Webb, that X-rays only work in deep fields and that the discovery team could run this before me.

Plan is in [docs/PLAN.md](docs/PLAN.md), tasks are in the issues.

The MER catalogue flags I use for pair selection are described in [docs/MER_FLAGS.md](docs/MER_FLAGS.md). `scripts/scan_dr1.py` can apply them with `--drop-spurious` and `--drop-dq-mask`, both off by default.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,ml,data]" && pytest
```

The first test ran on one Hubble ACS tile from COSMOS, which has to be downloaded first with `fetch_acs_tile` in `infinity_hunt.cutouts` (it unzips to about 1.7 GB). `scripts/scan_acs.py` trains the network on planted figure-eights, scans the first 4000 rows of the tile by default (`--rows` changes that) and writes the candidates, and `scripts/match_candidates.py` looks for X-ray and radio sources in the gap of every candidate with two cores. Nothing real was found there, and the reported result comes from the Q1 and DR1 pair scans described below. On that single ACS tile the plain scan flags hundreds of ordinary galaxies, and the pair route described below is what brings that down. How far it is lives in [docs/STATUS.md](docs/STATUS.md).

Scanning every pixel does not work from a home connection, so for Euclid I start from the catalogue instead. A figure eight is two cores about an arcsec apart, and the Q1 catalogue has only 100 to 150 such pairs above 1 uJy in 20 arcmin around a field centre (the early single-field tests; the later grid uses circles of 18 arcmin radius). `scripts/scan_pairs.py` takes those pairs, reads a cutout at each by range request, and scores it. With `--mine` it trains with half of the real pairs as negatives and scores the other half, which brings the flagged share down from about 77% to about 6 to 12% in most runs. `scripts/collect_pairs.py` merges many runs and `scripts/pair_montage.py` makes picture sheets of what is flagged, so I can look at all of it by eye. `rate.py` turns the count into an upper limit per square degree.

In more detail: I have scored about 105 square degrees of Euclid DR1 (about 6011 unique close pairs, which is 57 per square degree, and 6929 rows before merging repeats from overlapping tiles, which is 66 per square degree, and 10 unique pairs flagged, 13 rows) and 15 square degrees of Q1, so about 120 square degrees in effect (the Q1 15 is the circle area weighted by the share of pairs that fell inside the image tile I read; the logs behind it are gone, so it cannot be re-run; the circles with a second-pass result union to 26.1 square degrees as plain geometry and the published Q1 area is 63.1, or 57.8 masked, see decision 3 in docs/DECISIONS_NEEDED.md), and none of the flagged pairs is a figure eight. Merging the repeats does not change the 105 square degrees, because that area is already a union of the tiles, and it does not change the limits. The 6011 pairs belong to the PSF-flux pilot, which scored 430 tiles over 105.1 square degrees. A later scan with the total flux found 35264 unique pairs over a tile union of 107.3 square degrees, about 330 per square degree against about 57, so about six times as many. I have not scored the full set. I have only scored a part of it, the 6163 pairs with a faint core of 8 microjansky or more, to test the scoring (28 and 30 Dec), and I have not looked at what it flagged. The 95% upper limit is 0.083, 0.050 and 0.031 figure eights per square degree at a completeness of 0.3, 0.5 and 0.8, and it holds only for systems whose cores are brighter than about 3 microjansky with a flux ratio of at most 3. Those are the cuts of the DR1 pilot. The Q1 runs used looser ones, 1 microjansky and no ratio cut (docs/RESULTS.md, section 1). I have not measured how completely the Euclid MER catalogue lists real close pairs, and my working range of 0.6 to 0.95 for it (not the 0.3 to 0.8 bracket behind the limit, which covers the whole chain and is an assumption that no test has measured, see docs/RESULTS.md, section 3) is my own estimate for equal-flux pairs 0.6 to 2 arcsec apart, not a published number and not for closer or unequal pairs. The Infinity galaxy itself is fainter than these cuts: its three sources sum to about 0.9 microjansky and are individually 0.16 to 0.5 microjansky (PSF column only; on the total detection flux they are 7.3, 5.5 and 1.8 microjansky), and the pair route would see only two of them. So the limit says little about objects as faint as the one known. A GalSim injection into 745 real DR1 cutouts (31 Dec) recovers 0.90 to 0.99 of planted pairs from 0.3 to 2 arcsec with a peak finder, which is only an upper bound for MER, so I keep 0.5. I have not planned the full run over the 1900 square degrees of DR1 or the scan for faint pairs in COSMOS yet, and both wait for a measured completeness for MER. The numbers and the dates are in [docs/STATUS.md](docs/STATUS.md).

Some newer scripts prepare the next steps. The runs they are meant for, items 2, 12, 13 and 16 in [docs/DECISIONS_NEEDED.md](docs/DECISIONS_NEEDED.md), have not been done. The commands for the first three are written out there.

- `scripts/gaia_fetch.py` fetches Gaia pairs and MER sources box by box and runs the pair test of [docs/GAIA_PAIR_TEST_PLAN.md](docs/GAIA_PAIR_TEST_PLAN.md) on them (item 2). With `--plan` it only lists the boxes and sends nothing.
- `scripts/blind_check.py` draws pairs with and without the flag value 512 as unlabelled picture sheets (`make`) and compares my labels afterwards (`score`, item 13).
- `scripts/spurious_check.py` asks the catalogue how many pairs a spurious probability cut of 0.7 would add compared with `spurious_flag = 0` (item 13).
- `scripts/match_positions.py` matches a published position list against my candidate or flagged lists without using the network (item 16). The radius is 5 arcsec unless `--radius` says otherwise, and `--list-ra` and `--list-dec` name the columns of the other list.

`scripts/scan_dr1.py train` also has a few new options for the runs in item 12. `--seeds K` trains K times and averages the logit. `--resume` continues from `<out>.partial` and keeps the finished nets, and it stops if the input or the code behind it has changed. `--dry-run` only prints the pair and background counts and writes nothing. `--recall-sep LO HI` also prints the recall on planted pairs with separations from LO to HI arcsec, without changing the training or the scores.

## Related work

These are the papers that matter most for this project. The full list with notes on what I read and what I did not is in [docs/LITERATURE.md](docs/LITERATURE.md).

- van Dokkum et al. 2025, "The Infinity Galaxy", ApJL 988, L6, [arXiv:2506.15618](https://arxiv.org/abs/2506.15618). The discovery paper and the template for everything planted here.
- van Dokkum et al. 2025, NIRSpec follow-up, ApJL 990, L48, [arXiv:2506.15619](https://arxiv.org/abs/2506.15619). It confirms the gas cloud between the cores and shows that both nuclei can host an AGN too.
- Li et al. 2026, "The Cosmic Owl", ApJ 999, 40, [arXiv:2506.10058](https://arxiv.org/abs/2506.10058). The same object found through Chandra, read as twin collisional rings.
- Euclid Collaboration 2025, Q1 overview, [arXiv:2503.15302](https://arxiv.org/abs/2503.15302), and the MER paper by Romelli et al., [arXiv:2503.15305](https://arxiv.org/abs/2503.15305). The MER paper describes the catalogue whose close pairs I start from. Of the Q1 overview I only read the abstract. For DR1 I rely on its overview, [arXiv:2611.16510](https://arxiv.org/abs/2611.16510), of which I read the text for the area, the tile counts and the release plan.
- Elagali et al. 2018, "Ring galaxies in the EAGLE hydrodynamical simulations", MNRAS 481, 2951, [arXiv:1807.08251](https://arxiv.org/abs/1807.08251), on ring galaxies and how their number changes with redshift in a simulation. Madore, Nelson and Petrillo 2009, ApJS 181, 572, [arXiv:0902.4629](https://arxiv.org/abs/0902.4629), is the catalogue of collisional rings that gives the local rarity. How ring numbers evolve with redshift is not settled, so I do not assume one value.

Everything above was read at the arXiv page, at least the abstract. I left out papers I only know from search summaries, and as far as I know nobody has published a search for twin-ring systems or a rate (a quick check from December 2026, to be repeated before any write-up). On 31 Dec I found an unrefereed, AI-assisted list of ring candidates in Euclid DR1 that includes 11 close double-ring pairs ([docs/LITERATURE_ROUND_74.md](docs/LITERATURE_ROUND_74.md)). I have not matched it against my candidates yet.

## Licence

The code is under the MIT licence (see [LICENSE](LICENSE)). The text in `docs/` and this README is under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), so it may be reused with credit. The Euclid data keep their own terms (DR1 is CC BY-NC 3.0 IGO) and no Euclid pixels are in this repository. Tables I publish from catalogue values follow the answer I get from the Euclid helpdesk.

## Credits

Data:

- Euclid Q1 and DR1 images and catalogues, through IRSA (the Euclid data are from ESA, the archive is at IPAC/Caltech). The DR1 data are under CC BY-NC 3.0 IGO, so no DR1 pixels are in this repository.
- COSMOS Hubble ACS tiles and COSMOS-Web NIRCam mosaics, also through IRSA.
- X-ray and radio catalogues through the VizieR ASU interface on the CfA mirror (`vizier.cfa.harvard.edu`), because the CDS server was not reachable from here.

Software the code uses today (licences checked against the installed package metadata on 2026-12-20: numpy 2.5.5, scipy 1.18.1, astropy 8.0.3, torch 2.15.0, requests 2.34.2):

| Package | Licence |
| --- | --- |
| numpy | BSD-3-Clause (the wheel also bundles 0BSD, MIT, Zlib and CC0-1.0 parts) |
| scipy | BSD-3-Clause |
| astropy | BSD-3-Clause |
| torch | BSD-3-Clause-style (the wheel also bundles Apache-2.0, MIT, BSL-1.0, ISC, Zlib and other parts) |
| requests | Apache-2.0 |

`astroquery`, `pandas`, `fsspec`, `aiohttp`, `torchvision` and `matplotlib` are optional extras in `pyproject.toml` and are not listed here.

Optional, in a separate venv:

- Test objects for the injection tests are planted with GalSim 2.8.5 (GalSim Developers, BSD licence, https://github.com/GalSim-developers/GalSim; Rowe et al. 2015, Astronomy and Computing 10, 121). I do not change GalSim; I only use it to draw synthetic objects. GalSim is optional and lives in its own throw-away venv (`~/.cache/ih-galsim-venv`), not in the main environment. `scripts/inject_galsim.py` imports it only when it is needed. I vetted it first, see [docs/GALSIM_VET.md](docs/GALSIM_VET.md).

SourceXtractor++ (LGPL-3.0) and Zoobot (GPL-3.0 according to the GitHub API, not confirmed in a licence file) are not used in this repository. They are only candidates for the injection tests described in [docs/INJECTION_PLAN.md](docs/INJECTION_PLAN.md).
