

def test_ring_frac_range_varies_planted_systems():
    import numpy as np
    from infinity_hunt.synth import random_params
    rng = np.random.default_rng(1)
    fracs = [random_params(rng, (64, 64), ring_frac_range=(0.1, 0.6)).ring_frac for _ in range(50)]
    assert min(fracs) < 0.3 and max(fracs) > 0.4
    assert random_params(rng, (64, 64)).ring_frac == 0.6
