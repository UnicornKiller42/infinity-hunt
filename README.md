# The Infinity Hunt

Last year Webb found the Infinity galaxy ([arXiv:2506.15618](https://arxiv.org/abs/2506.15618)), which looks like two galaxies that crashed into each other head-on and left two cores with a ring around each, so that the whole thing looks like a figure eight, and what makes it interesting is that a supermassive black hole sits between the two cores and not inside one of them, which would fit the idea that the collision squeezed the gas so hard that it collapsed straight into a black hole, but so far this is the only object known and it was found by looking at images by eye.

What I want to do here is train a detector on figure-eight collisions, using fake ones that I plant into real images, run it over the public data from Euclid Q1, COSMOS-Web and the Hubble archive, and then check for every collision it finds whether the public X-ray and radio catalogues show a feeding black hole in the gap, so that I can say in the end how often a collision makes a black hole, which would be a new way to build giant black holes if it turns out to be a few, and a hard limit on that idea if it turns out to be none.

There are a few weak spots, because the same object was already published as the "Cosmic Owl" with a different reading, Euclid is less sharp than Webb at that distance, X-rays only work in the deep fields, and the discovery team could of course run this search before me.

The plan is in [docs/PLAN.md](docs/PLAN.md) and the tasks are in the issues.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]" && pytest
```
