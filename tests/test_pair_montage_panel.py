"""pair_montage.read_panel with a fake process pool and a synthetic cutout (offline, no child process)."""
import importlib.util
import pathlib

import numpy as np

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "pair_montage.py"
spec = importlib.util.spec_from_file_location("pair_montage_panel_t", PATH)
pm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pm)


class Result:
    def __init__(self, fn, args):
        self.fn, self.args = fn, args

    def get(self, timeout=None):
        return self.fn(*self.args)


class FakePool:
    """Runs the job in this process; ``fn`` replaces the child-side reader."""
    made = []

    def __init__(self, fn):
        self.fn, self.terminated = fn, False
        FakePool.made.append(self)

    def apply_async(self, f, args):
        return Result(self.fn, args)

    def terminate(self):
        self.terminated = True


def install(monkeypatch, fns):
    """Each new pool takes the next reader from ``fns``; the reader gets (ra, dec, dr1)."""
    FakePool.made = []
    it = iter(fns)

    class Ctx:
        def Pool(self, n, maxtasksperchild=None):
            return FakePool(next(it))

    monkeypatch.setattr(pm.mp, "get_context", lambda name: Ctx())
    monkeypatch.setattr(pm, "_POOL", None)


def test_returns_the_cutout(monkeypatch):
    cut = np.arange(64 * 64, dtype=float).reshape(64, 64)
    seen = []
    install(monkeypatch, [lambda ra, dec, dr1: seen.append((ra, dec, dr1)) or cut])
    out = pm.read_panel(150.1, 2.2, dr1=True)
    assert out is cut and out.shape == (64, 64)
    assert seen == [(150.1, 2.2, True)]


def test_none_from_child_is_passed_on(monkeypatch):
    install(monkeypatch, [lambda ra, dec, dr1: None])
    assert pm.read_panel(1.0, 2.0) is None


def test_failed_read_is_retried_with_a_fresh_pool(monkeypatch, capsys):
    def boom(ra, dec, dr1):
        raise TimeoutError

    cut = np.ones((64, 64))
    install(monkeypatch, [boom, lambda ra, dec, dr1: cut])
    assert pm.read_panel(1.0, 2.0, tries=3) is cut
    assert len(FakePool.made) == 2 and FakePool.made[0].terminated
    assert "retry TimeoutError" in capsys.readouterr().out


def test_gives_up_after_all_tries(monkeypatch):
    def boom(ra, dec, dr1):
        raise RuntimeError

    install(monkeypatch, [boom, boom])
    assert pm.read_panel(1.0, 2.0, tries=2) is None
    assert all(p.terminated for p in FakePool.made)
    assert pm._POOL is None


def test_panel_image_of_the_cutout_is_finite_even_with_nan():
    cut = np.random.default_rng(0).normal(size=(64, 64))
    cut[3, 3] = np.nan
    img = pm.panel_image(cut)
    assert img.shape == (64, 64) and np.isfinite(img).all()
    assert img.std() > 0  # not a constant image
