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
