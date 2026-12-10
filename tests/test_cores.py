import numpy as np

from infinity_hunt import synth
from infinity_hunt.cores import find_cores


def test_find_cores_recovers_planted_cores():
    rng = np.random.default_rng(0)
    ok = 0
    for _ in range(40):
        p = synth.random_params(rng, (64, 64))
        p.flux = rng.uniform(300, 1000)
        img = synth.inject(rng.normal(0, 1, (64, 64)), p)[0]
        found = find_cores(img)
        if found is None:
            continue
        t1, t2 = synth.core_centres(p)
        d = lambda a, b: np.hypot(a[0] - b[0], a[1] - b[1])
        ok += min(max(d(found[0], t1), d(found[1], t2)), max(d(found[0], t2), d(found[1], t1))) < 3
    assert ok >= 34


def test_find_cores_none_on_noise():
    assert find_cores(np.random.default_rng(1).normal(0, 1, (64, 64))) is None
