# The Infinity Hunt

Last year Webb found the Infinity galaxy ([arXiv:2506.15618](https://arxiv.org/abs/2506.15618)). Two galaxies hit each other head-on and left two cores with a ring around each, so it looks like a figure eight, and between the cores sits a supermassive black hole that is in neither of them. So far it is the only one known and it was found by eye.

I want to find out if there are more. First I train a detector on figure-eight collisions, with fake ones planted into real images, and run it over Euclid Q1, COSMOS-Web and the Hubble archive. Then I check for every collision it finds if the public X-ray and radio catalogues show a black hole in the gap. In the end this gives a rate, a few hits would mean a new way to build giant black holes and no hits would be a hard limit.

Weak spots are that the same object was published as the "Cosmic Owl" with a different reading, that Euclid is less sharp than Webb, that X-rays only work in deep fields and that the discovery team could run this before me.

Plan is in [docs/PLAN.md](docs/PLAN.md), tasks are in the issues.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,ml,data]" && pytest
```

So far everything runs on one Hubble ACS tile from COSMOS, which has to be downloaded first with `fetch_acs_tile` in `infinity_hunt.cutouts` (it unzips to about 1.7 GB). `scripts/scan_acs.py` trains the network on planted figure-eights, scans the tile and writes the candidates, and `scripts/match_candidates.py` looks for X-ray and radio sources in the gap of every candidate with two cores. Nothing real has been found yet and the scan still flags hundreds of ordinary galaxies per tile, how far it is lives in [docs/STATUS.md](docs/STATUS.md).

Scanning every pixel does not work from a home connection, so for Euclid I start from the catalogue instead. A figure eight is two cores about an arcsec apart, and the Q1 catalogue has only 100 to 150 such pairs in 20 arcmin around a field centre. `scripts/scan_pairs.py` takes those pairs, reads a cutout at each by range request, and scores it. With `--mine` it trains with half of the real pairs as negatives and scores the other half, which brings the flagged share down from about 77% to under 10%. `scripts/collect_pairs.py` merges many runs and `scripts/pair_montage.py` makes picture sheets of what is flagged, so I can look at all of it by eye. `rate.py` turns the count into an upper limit per square degree.

Where it stands: the pair scan has been run over circles of 18 arcmin in all three Euclid Deep Fields (EDF-N, EDF-F, EDF-S). On planted systems the net finds 93 to 97%, and it scores the real Infinity galaxy high when I show it to the net the way Euclid would see it. I looked at every flagged pair by eye and none is a figure eight. Every pair was judged once (half of them by a net that trained on the other half and the other way round), which is about 15 square degrees of effective area. I then ran the same chain over a 100 square degree pilot of Euclid DR1 (6929 close pairs, 13 flagged, none is a figure eight). Together that is about 115 square degrees and a 95% upper limit of roughly 0.05 figure eights per square degree, assuming that half of the real ones would make it through the whole chain. The catalogue step is the weakest part, because I only estimated how many real figure eights it would list as a close pair. The numbers and the dates are in [docs/STATUS.md](docs/STATUS.md).
