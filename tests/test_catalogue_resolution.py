import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from catalogue_resolution import resolved_share


def test_most_bright_planted_systems_are_resolved_pairs():
    two, win, both = resolved_share(n=150)
    assert 0.8 < two <= 1.0
    assert 0.7 < win <= 1.0
    assert both <= min(two, win)
