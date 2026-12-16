"""Pair scan over Euclid DR1 wide-survey tiles: collect cutouts per tile, then train once and score every pair.

Usage:
  python scripts/scan_dr1.py list  --ra 46.68 --dec -49.35 --radius 5.6 --out /tmp/dr1/tiles.csv
  python scripts/scan_dr1.py collect --tiles /tmp/dr1/tiles.csv --dir /tmp/dr1 [--max-tiles 50]
  python scripts/scan_dr1.py train --dir /tmp/dr1 --out /tmp/dr1/flagged.csv

``collect`` is resumable (one .npz per tile): it takes the catalogue sources of the tile with a VIS flux of
at least 3 uJy, keeps pairs 0.3 to 2 arcsec apart with a flux ratio of at most 3, reads their cutouts and 12
plain background cutouts with the fast range reader. ``train`` normalises each tile by its own background
noise, trains on planted figure eights plus half of the real pairs as negatives and scores the other half,
then swaps, so every pair is judged by a net that did not train on it.
"""
import argparse
import csv
import glob
import os

import numpy as np

SIZE = 64
CATALOGUE = "euclid_dr1_mer_catalogue_wide_survey"
COLLECTION = "euclid_dr1_wide_DpdMerBksMosaic"


def tile_list(ra, dec, radius):
    from astroquery.ipac.irsa import Irsa
    import astropy.units as u
    from astropy.coordinates import SkyCoord

    t = Irsa.query_sia(pos=(SkyCoord(ra * u.deg, dec * u.deg), radius * u.deg), collection=COLLECTION)
    t = t[(t["instrument_name"] == "VIS") & (t["dataproduct_subtype"] == "science")]
    return [(str(r["obs_id"]), float(r["s_ra"]), float(r["s_dec"]), str(r["access_url"])) for r in t]


def catalogue(ra, dec, radius_deg, min_flux):
    from infinity_hunt.catalogues import _fetch

    q = (f"SELECT ra,dec,flux_vis_psf FROM {CATALOGUE} WHERE flux_vis_psf>={min_flux} AND "
         f"CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},{radius_deg}))=1")
    rows = list(csv.DictReader(_fetch(q).splitlines()))
    return (np.array([float(r["ra"]) for r in rows]), np.array([float(r["dec"]) for r in rows]),
            np.array([float(r["flux_vis_psf"]) for r in rows]))


def collect_tile(obs_id, ra0, dec0, url, out_dir, min_flux=3.0, n_bg=12):
    from infinity_hunt.catalogues import close_pairs
    from infinity_hunt.fastcut import fast_cutouts, random_sky_positions

    ra, dec, flux = catalogue(ra0, dec0, 0.40, min_flux)
    pairs = [p for p in close_pairs(ra, dec, 0.3, 2.0, flux=flux, min_flux=min_flux)
             if max(flux[p[0]], flux[p[1]]) / min(flux[p[0]], flux[p[1]]) <= 3.0]
    cuts = fast_cutouts(url, [(p[3], p[4]) for p in pairs], SIZE) if pairs else []
    keep = [(p, c[0]) for p, c in zip(pairs, cuts) if c is not None and np.isfinite(c[0]).mean() > 0.95]
    bgc = fast_cutouts(url, random_sky_positions(url, n_bg + 6, SIZE, seed=1), SIZE)
    bg = [c[0] for c in bgc if c is not None and np.mean(~np.isfinite(c[0]) | (c[0] == 0)) < 0.05][:n_bg]
    meta = np.array([[p[3], p[4], p[2], flux[p[0]], flux[p[1]]] for p, _ in keep]).reshape(-1, 5)
    np.savez_compressed(os.path.join(out_dir, f"{obs_id}.npz"), meta=meta,
                        pairs=np.stack([c for _, c in keep]) if keep else np.zeros((0, SIZE, SIZE), np.float32),
                        bg=np.stack(bg) if bg else np.zeros((0, SIZE, SIZE), np.float32))
    return len(keep), len(bg)


def cmd_list(a):
    rows = tile_list(a.ra, a.dec, a.radius)
    with open(a.out, "w", newline="") as f:
        csv.writer(f).writerows(rows)
    print(len(rows), "tiles ->", a.out)


def cmd_collect(a):
    os.makedirs(a.dir, exist_ok=True)
    rows = list(csv.reader(open(a.tiles)))[: a.max_tiles][a.shard :: a.shards]
    for k, (obs_id, ra0, dec0, url) in enumerate(rows):
        if os.path.exists(os.path.join(a.dir, f"{obs_id}.npz")):
            continue
        try:
            n, nb = collect_tile(obs_id, float(ra0), float(dec0), url, a.dir)
            print(f"{k + 1}/{len(rows)} {obs_id}: {n} pairs, {nb} backgrounds", flush=True)
        except Exception as e:  # a failed tile is retried on the next run
            print(f"{k + 1}/{len(rows)} {obs_id}: failed {type(e).__name__} {e}", flush=True)


def cmd_train(a):
    from infinity_hunt.model import score, train
    from infinity_hunt.synth import make_training_set

    meta, pairs, bg = [], [], []
    for path in sorted(glob.glob(os.path.join(a.dir, "*.npz"))):
        z = np.load(path)
        if len(z["bg"]) < 5:
            continue
        sigma = 1.4826 * np.median(np.abs(z["bg"] - np.median(z["bg"])))
        if not sigma > 0:
            continue
        meta.append(z["meta"]), pairs.append(z["pairs"] / sigma), bg.append(z["bg"] / sigma)
    meta, pairs, bg = np.concatenate(meta), np.concatenate(pairs), np.concatenate(bg)
    print(len(pairs), "pairs,", len(bg), "backgrounds", flush=True)
    n_train = int(0.8 * len(bg))
    rows = []
    for half in (0, 1):
        neg = pairs[half::2]
        X, y, _ = make_training_set(4000, shape=(SIZE, SIZE), backgrounds=bg[:n_train], seed=half,
                                    flux_range=(100, 1000), ring_frac_range=(0.1, 0.6))
        X = np.concatenate([X, neg, neg, neg])
        y = np.concatenate([y, np.zeros(3 * len(neg), int)])
        net = train(X, y, epochs=30)
        Xt, yt, _ = make_training_set(300, shape=(SIZE, SIZE), backgrounds=bg[n_train:], seed=10 + half,
                                      flux_range=(100, 1000), ring_frac_range=(0.1, 0.6))
        lt = score(net, Xt, logit=True)
        print(f"net {half}: recall on planted {np.mean(lt[yt == 1] > 2.2):.2f}, flagged plain backgrounds "
              f"{np.mean(lt[yt == 0] > 2.2):.2f}", flush=True)
        idx = np.arange(len(pairs))[(1 - half)::2]
        lg = score(net, pairs[idx], logit=True)
        rows += [[*meta[i], round(float(l), 3)] for i, l in zip(idx, lg)]
    rows.sort(key=lambda r: -r[-1])
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ra", "dec", "sep_arcsec", "flux1", "flux2", "logit"])
        w.writerows(rows)
    print(f"{len(rows)} scored, {sum(r[-1] > 2.2 for r in rows)} above a logit of 2.2 -> {a.out}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("list")
    p.add_argument("--ra", type=float, required=True)
    p.add_argument("--dec", type=float, required=True)
    p.add_argument("--radius", type=float, default=5.6, help="degrees")
    p.add_argument("--out", default="tiles.csv")
    p.set_defaults(fn=cmd_list)
    p = sub.add_parser("collect")
    p.add_argument("--tiles", required=True)
    p.add_argument("--dir", required=True)
    p.add_argument("--max-tiles", type=int, default=100000)
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1, help="run several copies, each takes every n-th tile")
    p.set_defaults(fn=cmd_collect)
    p = sub.add_parser("train")
    p.add_argument("--dir", required=True)
    p.add_argument("--out", default="flagged.csv")
    p.set_defaults(fn=cmd_train)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
