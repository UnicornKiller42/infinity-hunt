"""Score cutouts at close pairs of Euclid catalogue sources, instead of scanning every pixel of a tile.

Usage: python scripts/scan_pairs.py --ra 269.7 --dec 66.0 --radius 6 [--min-flux 5] [--out pairs.csv]

The radius is in arcmin. Pairs are catalogue sources 0.3 to 2 arcsec apart. For each pair the VIS cutout
is read by range request, divided by the background noise and scored. Rows are written as
ra, dec, sep_arcsec, logit, core1_x, core1_y, core2_x, core2_y, ring, sorted by logit.
"""
import argparse
import csv

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

from infinity_hunt.catalogues import _fetch, close_pairs, split_halves
from infinity_hunt.cores import find_cores
from infinity_hunt.cutouts import cutouts_from_tile, euclid_vis_tiles
from infinity_hunt.model import score, train
from infinity_hunt.negatives import random_cutouts, noise_sigma
from infinity_hunt.ring import ring_coverage
from infinity_hunt.synth import make_training_set

SIZE = 64


def retry(fn, *args, tries=4, **kw):
    """Remote reads time out now and then (fsspec FSTimeoutError), a second try nearly always works."""
    for k in range(tries):
        try:
            return fn(*args, **kw)
        except Exception as e:
            if k == tries - 1:
                raise
            print("retry", type(e).__name__)
CATALOGUE = "euclid_q1_mer_catalogue"


def catalogue(ra, dec, radius_arcmin):
    q = (f"SELECT ra,dec,flux_vis_psf FROM {CATALOGUE} WHERE CONTAINS(POINT('ICRS',ra,dec),"
         f"CIRCLE('ICRS',{ra},{dec},{radius_arcmin / 60}))=1 ORDER BY ra, dec")  # same order in both passes
    rows = list(csv.DictReader(_fetch(q).splitlines()))
    return (np.array([float(r["ra"]) for r in rows]), np.array([float(r["dec"]) for r in rows]),
            np.array([float(r["flux_vis_psf"] or "nan") for r in rows]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ra", type=float, required=True)
    ap.add_argument("--dec", type=float, required=True)
    ap.add_argument("--radius", type=float, default=6.0, help="arcmin")
    ap.add_argument("--min-flux", type=float, default=5.0, help="VIS PSF flux in uJy, drops faint sources")
    ap.add_argument("--max-pairs", type=int, default=400)
    ap.add_argument("--backgrounds", type=int, default=150, help="real cutouts for training, each costs a few seconds")
    ap.add_argument("--ring-frac-min", type=float, default=0.6, help="lowest share of core flux in the ring for planted systems (0.6 = fixed, 0.1 = bright cores)")
    ap.add_argument("--flux-max", type=float, default=1000.0, help="top of the planted flux range, in noise units per core")
    ap.add_argument("--score-npy", help="a .npy cutout of the real Infinity galaxy, scored after training as Euclid would see it")
    ap.add_argument("--npy-pixscale", type=float, default=0.03, help="arcsec per pixel of --score-npy")
    ap.add_argument("--mine-offset", type=int, default=0, choices=(0, 1), help="which half is the negatives, 0 or 1; run both to judge every pair")
    ap.add_argument("--mine", action="store_true", help="train with half of the pairs as negatives, score the others")
    ap.add_argument("--out", default="pairs.csv")
    a = ap.parse_args()

    ra, dec, flux = catalogue(a.ra, a.dec, a.radius)
    flux = np.nan_to_num(flux, nan=0.0)
    all_pairs = close_pairs(ra, dec, 0.3, 2.0, flux=flux, min_flux=a.min_flux)
    pairs = all_pairs[: a.max_pairs]
    print(f"{len(ra)} sources, {len(pairs)} pairs")
    if len(all_pairs) > len(pairs):
        print(f"pairs truncated: kept {len(pairs)} of {len(all_pairs)}")
    tile = euclid_vis_tiles(a.ra, a.dec)[0]

    bg, _ = retry(random_cutouts, tile, a.backgrounds, SIZE, seed=0, remote=True)
    sigma = noise_sigma(bg)
    n_train = int(0.8 * len(bg))  # the rest of the backgrounds judge the recall on planted systems
    X, y, _ = make_training_set(4000, shape=(SIZE, SIZE), backgrounds=bg[:n_train] / sigma, seed=0, flux_range=(100, a.flux_max), ring_frac_range=(a.ring_frac_min, 0.6))
    cuts = retry(cutouts_from_tile, tile, [(p[3], p[4]) for p in pairs], SIZE, remote=True)
    # split before dropping failed cutouts, so the two passes always agree on the halves
    halves = split_halves([p[3] for p in pairs], [p[4] for p in pairs])
    ok = [(p, c[0] / sigma, h) for p, c, h in zip(pairs, cuts, halves) if c is not None]
    if a.mine:
        # real close pairs are almost never figure eights, so they are the best negatives, judged on the other half
        neg = np.stack([im for _, im, h in ok if h == a.mine_offset])
        ok = [o for o in ok if o[2] != a.mine_offset]
        X = np.concatenate([X, neg, neg, neg])
        y = np.concatenate([y, np.zeros(3 * len(neg), int)])
        print(f"mining with {len(neg)} real pairs as negatives, scoring {len(ok)} others")
    net = train(X, y, epochs=30)
    Xt, yt, _ = make_training_set(300, shape=(SIZE, SIZE), backgrounds=bg[n_train:] / sigma, seed=1,
                                  flux_range=(100, a.flux_max), ring_frac_range=(a.ring_frac_min, 0.6))
    lt = score(net, Xt, logit=True)
    print(f"recall on planted systems {np.mean(lt[yt == 1] > 2.2):.2f}, flagged plain backgrounds {np.mean(lt[yt == 0] > 2.2):.2f}")

    from infinity_hunt.completeness import recall_curve

    held = bg[n_train:] / sigma
    for key, bins in (("separation", [3, 8, 14, 20, 30]), ("flux", [100, 200, 400, 1000])):
        curve = recall_curve(lambda x: score(net, x, logit=True), held, bins, key=key, n_per_bin=100, threshold=2.2,
                             flux_range=(100, a.flux_max), ring_frac_range=(a.ring_frac_min, 0.6))
        print("recall by " + key + ": " + ", ".join(f"{c['lo']:g}-{c['hi']:g}: {c['recall']:.2f}" for c in curve), flush=True)

    if a.score_npy:
        from infinity_hunt.resample import euclid_view

        real = np.load(a.score_npy)
        for total in (200, 500, 1000, 3000):
            lg = [float(score(net, euclid_view(real, a.npy_pixscale, total, SIZE, rng=np.random.default_rng(k))[None], logit=True)[0])
                  for k in range(10)]
            print(f"Infinity galaxy at a total flux of {total}: logit {np.mean(lg):.1f} (min {np.min(lg):.1f}), "
                  f"{np.mean(np.array(lg) > 2.2):.0%} of 10 noise draws above 2.2", flush=True)

    rows = []
    for p, img, _ in ok:
        lg = float(score(net, img[None], logit=True)[0])
        cores = find_cores(img)
        k = cores or [(None, None), (None, None)]
        ring = round(ring_coverage(img, *cores), 2) if cores else None
        rows.append([p[3], p[4], round(p[2], 2), round(lg, 3), *k[0], *k[1], ring])
    rows.sort(key=lambda r: -r[3])
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ra", "dec", "sep_arcsec", "logit", "core1_x", "core1_y", "core2_x", "core2_y", "ring"])
        w.writerows(rows)
    print(f"{len(rows)} scored, {sum(r[3] > 2.2 for r in rows)} above a logit of 2.2 -> {a.out}")


if __name__ == "__main__":
    main()
