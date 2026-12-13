import numpy as np

from infinity_hunt import completeness


def test_recall_curve_follows_a_flux_cut():
    bg = np.random.default_rng(0).normal(0, 1, (5, 64, 64))
    # a fake detector that only sees bright systems
    score_fn = lambda X: (X.sum(axis=(1, 2)) > 250).astype(float)
    res = completeness.recall_curve(score_fn, bg, bins=[1, 30, 150, 200], key="flux", n_per_bin=40)
    assert res[0]["recall"] < 0.1 and res[2]["recall"] > 0.8
    assert res[1]["n"] == 40


def test_recall_curve_takes_a_ring_share_range():
    import numpy as np
    from infinity_hunt.completeness import recall_curve
    bgs = np.zeros((4, 32, 32))
    out = recall_curve(lambda x: np.ones(len(x)), bgs, [3, 8, 14], n_per_bin=5, ring_frac_range=(0.1, 0.6))
    assert [o["recall"] for o in out] == [1.0, 1.0]
