

def test_ring_frac_range_varies_planted_systems():
    import numpy as np
    from infinity_hunt.synth import random_params
    rng = np.random.default_rng(1)
    fracs = [random_params(rng, (64, 64), ring_frac_range=(0.1, 0.6)).ring_frac for _ in range(50)]
    assert min(fracs) < 0.3 and max(fracs) > 0.4
    assert random_params(rng, (64, 64)).ring_frac == 0.6


def test_flux_range_sets_planted_flux():
    import numpy as np
    from infinity_hunt.synth import make_training_set
    _, y, labs = make_training_set(40, shape=(32, 32), seed=1, flux_range=(5, 8))
    fl = [l["flux"] for l, t in zip(labs, y) if t == 1]
    assert fl and all(5 <= f <= 8 for f in fl)
