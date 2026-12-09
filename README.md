# The Infinity Hunt

Webb found the Infinity galaxy in 2025 ([arXiv:2506.15618](https://arxiv.org/abs/2506.15618)). Two galaxies crashed head-on, each core got a ring, so it looks like a figure eight. A supermassive black hole sits between the cores, in neither of them. The count is one, found by eye. Nobody has looked for a second.

So I'm looking.

1. Train a detector on figure-eight collisions (fake ones planted into real images) and run it over Euclid Q1, COSMOS-Web and the Hubble archive.
2. For every collision it finds, check public X-ray and radio catalogues for a black hole in the gap.
3. Turn the counts into a rate. A few hits would be a new way to build giant black holes. No hits is a hard limit.

Weak spots: the "Cosmic Owl" paper reads the same object differently, Euclid is less sharp than Webb, X-rays only work in deep fields, and the discovery team could do this first.

Plan is in [docs/PLAN.md](docs/PLAN.md), work is tracked in the issues.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]" && pytest
```
