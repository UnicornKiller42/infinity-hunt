from infinity_hunt.candidates import merge_hits


def test_merge_groups_neighbours_and_keeps_the_best():
    hits = [
        {"x": 100, "y": 100, "score": 0.7},
        {"x": 110, "y": 100, "score": 0.9},
        {"x": 105, "y": 108, "score": 0.6},
        {"x": 500, "y": 500, "score": 0.8},
    ]
    out = merge_hits(hits, 30)
    assert [c["score"] for c in out] == [0.9, 0.8]
    assert out[0]["n_windows"] == 3 and out[1]["n_windows"] == 1


def test_merge_empty():
    assert merge_hits([], 10) == []
