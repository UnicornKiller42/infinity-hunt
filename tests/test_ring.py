import numpy as np

from infinity_hunt import synth
from infinity_hunt.cores import find_cores
from infinity_hunt.ring import ring_coverage


def _coverages(kind, n=30):
    rng = np.random.default_rng(0)
    out = []
    for _ in range(n):
        if kind is None:
            p = synth.random_params(rng, (64, 64))
        else:
            p = synth.hard_negative_params(rng, (64, 64), kind)
        p.flux = rng.uniform(300, 1000)
        img = synth.inject(rng.normal(0, 1, (64, 64)), p)[0]
        cores = find_cores(img)
        if cores is not None:
            out.append(ring_coverage(img, *cores))
    return np.array(out)


def test_planted_figure_eights_have_more_ring_than_ringless_pairs():
    eights, plain = _coverages(None), _coverages("ringless_pair")
    assert len(eights) > 20 and len(plain) > 10
    assert np.median(eights) > np.median(plain) + 0.2
