"""Baseline detector: a small CNN that scores a cutout for 'figure-eight collision'."""
from __future__ import annotations

import warnings

import numpy as np


def normalise(x: np.ndarray) -> np.ndarray:
    """Per-image robust scaling plus asinh, so bright and faint systems look alike."""
    x = np.asarray(x, dtype=np.float32)
    # NaN/inf pixels are ignored for the median and MAD and come out as 0 (the background level), so one bad
    # pixel cannot turn the whole image into NaN.
    bad = ~np.isfinite(x)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)  # an all-NaN image
        xn = np.where(bad, np.nan, x)
        med = np.nanmedian(xn, axis=(-2, -1), keepdims=True)
        mad = np.nanmedian(np.abs(xn - med), axis=(-2, -1), keepdims=True) * 1.4826 + 1e-6
    out = np.arcsinh((x - med) / mad)
    return np.where(bad | ~np.isfinite(out), 0.0, out).astype(np.float32)


def build_cnn():
    import torch.nn as nn

    def block(i, o):
        return nn.Sequential(nn.Conv2d(i, o, 3, padding=1), nn.BatchNorm2d(o), nn.ReLU(), nn.MaxPool2d(2))

    return nn.Sequential(
        block(1, 16), block(16, 32), block(32, 64), block(64, 64),
        nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Dropout(0.3), nn.Linear(64, 1),
    )


def train(X, y, epochs: int = 8, lr: float = 2e-3, batch: int = 64, seed: int = 0, device: str = "cpu"):
    import torch

    torch.manual_seed(seed)
    net = build_cnn().to(device)
    opt = torch.optim.Adam(net.parameters(), lr=lr)
    loss_fn = torch.nn.BCEWithLogitsLoss()
    Xt = torch.from_numpy(normalise(X))[:, None].to(device)
    yt = torch.from_numpy(np.asarray(y, dtype=np.float32)).to(device)
    n = len(Xt)
    for _ in range(epochs):
        net.train()
        perm = torch.randperm(n)
        for i in range(0, n, batch):
            idx = perm[i : i + batch]
            opt.zero_grad()
            loss = loss_fn(net(Xt[idx]).squeeze(1), yt[idx])
            loss.backward()
            opt.step()
    _refresh_batchnorm(net, Xt, batch, seed)
    return net


def _refresh_batchnorm(net, Xt, batch: int, seed: int = 0):
    """Recompute the BatchNorm running statistics over the whole training set.

    The running averages kept during training were far off for these inputs: the net separated
    the classes in train mode but scored everything 1.00 in eval mode.
    The set is shuffled first, so that the negatives appended at its end do not form batches of one class.
    The shuffle has its own generator and leaves the global torch stream alone.
    """
    import torch

    bns = [m for m in net.modules() if isinstance(m, torch.nn.BatchNorm2d)]
    for m in bns:
        m.reset_running_stats()
        m.momentum = None  # plain average over the batches
    net.train()
    perm = torch.randperm(len(Xt), generator=torch.Generator().manual_seed(seed))
    with torch.no_grad():
        for i in range(0, len(Xt), batch):
            net(Xt[perm[i : i + batch]])
    for m in bns:
        m.momentum = 0.1


def score(net, X, device: str = "cpu", logit: bool = False, batch: int = 512) -> np.ndarray:
    """Probability that each cutout is a figure eight, or the raw logit, which doesn't saturate at 1.000."""
    import torch

    net.eval()
    with torch.no_grad():
        t = torch.from_numpy(normalise(X))[:, None].to(device)
        # in pieces: one pass over 16,000 cutouts would need several GB for the first layer alone
        out = torch.cat([net(t[i : i + batch]).squeeze(1) for i in range(0, max(len(t), 1), batch)])
        return (out if logit else torch.sigmoid(out)).cpu().numpy()


def auc(y, s) -> float:
    from scipy.stats import rankdata

    y = np.asarray(y)
    r = rankdata(s)
    n1, n0 = (y == 1).sum(), (y == 0).sum()
    return float((r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))
