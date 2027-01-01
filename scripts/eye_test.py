"""Blind test of my eye step: planted figure eights mixed with real DR1 pair cutouts. Local files only.

The protocol is at the end of docs/LITERATURE_ROUND_78.md. ``make`` plants 60 figure eights with synth.py into
background cutouts of the collected npz files, spread evenly over the separation bins, adds 240 unplanted
real pairs, repeats 15 pictures of each kind, shuffles all 330 and writes picture sheets that show only a number.
labels.csv gets one line per picture for me to fill in. key.csv says what a number is and stays closed until the
labels are done. ``score`` then prints the share of planted pictures that I found, with Wilson 95% intervals per
separation, peak and ring share bin, the share of fillers I found and the share of repeats with the same grade.

Brightness: each plant gets the central peak, in noise sigmas of its own picture, of a real pair that is on
the sheets. The targets are evenly spaced quantiles of those real peaks, so the two distributions agree, except
that the very brightest real peaks are out of a plant's reach and get the next fainter one. The recall therefore
refers to figure eights as bright as typical real pairs, not to the training flux range (100 to 1000 noise sigma
per core), which the protocol named. The peak bins of ``score`` are thirds of the planted pictures.

Sharpness: plants are blurred to 0.20 arcsec FWHM, about that of the VIS mosaics (docs/RESULTS.md section 4), not to
the 0.35 of synth.inject's default. --psf-fwhm overrides it. Both cores carry the same flux unless --core-ratio-range
is given.

The criterion, fixed before any sheet is made: a figure eight has two compact cores, each with ring-like light
around it, and the two rings touch or cross between the cores. Grades:
  A  both rings are clear and they meet
  B  two cores, one clear ring and signs of the second
  C  an arc or halo that a merger or spiral arm could explain
  X  none of this
"Found" means A or B.

Usage:
  python scripts/eye_test.py make --dir ~/ih-runs/dr1_total/npz --out ~/ih-runs/eye_test
  python scripts/eye_test.py score --out ~/ih-runs/eye_test
"""
import argparse
import csv
import glob
import os

import numpy as np

from blind_check import cutouts, load
from gaia_pair_test import wilson
from infinity_hunt.synth import inject, random_params
from inject_completeness import robust_sigma, usable
from pair_montage import panel_image

GRADES = ("A", "B", "C", "X")
FOUND = ("A", "B")
SEP_EDGES = (3.0, 7.25, 11.5, 15.75, 20.0)  # px, 0.1 arcsec each
RING_EDGES = (0.1, 0.27, 0.43, 0.6)  # share of a core's flux in the ring, drawn freely, only used by score
PER_SHEET, COLS = 40, 8
PIXEL_ARCSEC = 0.1
PSF_FWHM = 0.20  # arcsec, about the VIS mosaics
KEY_COLS = ["number", "kind", "repeat_of", "sep_px", "peak_snr", "ring_frac", "file", "row"]


def backgrounds(npz_dir, n, rng):
    """n different usable bg cutouts as (file, row, cutout, noise sigma), drawn over all tiles."""
    files = sorted(glob.glob(os.path.join(os.path.expanduser(npz_dir), "*.npz")))
    pool = []
    for path in files:
        with np.load(path) as z:
            pool += [(path, i) for i in range(len(z["bg"]))]
    out, path, bg = [], None, None
    for k in rng.permutation(len(pool)):
        if len(out) == n:
            break
        p, i = pool[k]
        if p != path:
            with np.load(p) as z:
                path, bg = p, z["bg"]
        if usable(bg[i]) and robust_sigma(bg[i]) > 0:
            out.append((p, i, bg[i].copy(), robust_sigma(bg[i])))
    if len(out) < n:
        raise SystemExit(f"need {n} usable backgrounds, found {len(out)}")
    return out


def central_peak(img):
    """Highest pixel of the central 24 x 24 above the median, in noise sigmas of the whole picture."""
    h, w = img.shape
    core = img[h // 2 - 12 : h // 2 + 12, w // 2 - 12 : w // 2 + 12]
    return float((np.nanmax(core) - np.nanmedian(img)) / robust_sigma(img))


def plant(bgs, peaks, rng, psf_fwhm=PSF_FWHM, core_ratio_range=None):
    """One planted picture per background, the same number per separation bin, as bright as one of ``peaks``."""
    cells = list(zip(SEP_EDGES, SEP_EDGES[1:]))
    if len(bgs) % len(cells):
        raise SystemExit(f"the number of plants must be a multiple of {len(cells)}")
    peaks = np.asarray(peaks, float)
    left = list(np.quantile(peaks, (np.arange(len(bgs)) + 0.5) / len(bgs), method="nearest"))
    own, targets = [central_peak(b[2]) for b in bgs], {}
    for k in sorted(range(len(bgs)), key=lambda k: -own[k]):  # a plant can only add light, so bright skies pick first
        above = [j for j, t in enumerate(left) if t > own[k]]
        if not above:
            raise SystemExit(f"no real peak left above the background {bgs[k][0]} row {bgs[k][1]}")
        targets[k] = left.pop(int(rng.choice(above)))
    psf_sigma = psf_fwhm / PIXEL_ARCSEC / (2 * np.sqrt(2 * np.log(2)))  # FWHM in arcsec -> sigma in px
    out = []
    for k, (path, row, bg, _) in enumerate(bgs):
        p = random_params(rng, bg.shape, (1.0, 1.0), (RING_EDGES[0], RING_EDGES[-1]),
                          sep_range=cells[k % len(cells)], core_ratio_range=core_ratio_range)
        # fast_cutouts puts the midpoint of a real pair within half a pixel of index size // 2
        p.cx, p.cy = (n // 2 + rng.uniform(-0.5, 0.5) for n in bg.shape[::-1])
        light = inject(np.zeros(bg.shape), p, psf_sigma)[0]
        target, lo, hi = float(targets[k]), 0.0, 1.0
        while central_peak(bg + hi * light) < target:
            lo, hi = hi, 2 * hi
            if hi > 2.0**24:
                # the peak in units of the picture's own noise levels off, so I take the next fainter real pair
                fainter = peaks[(peaks < target) & (peaks > own[k])]  # never an empty plant
                if not len(fainter):
                    raise SystemExit(f"no real peak is within reach on the background {path} row {row}")
                target, lo, hi = float(fainter.max()), 0.0, 1.0
        for _step in range(40):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if central_peak(bg + mid * light) < target else (lo, mid)
        img = (bg + hi * light).astype(np.float32)
        out.append({"kind": "plant", "sep_px": p.separation, "peak_snr": central_peak(img), "ring_frac": p.ring_frac,
                    "file": path, "row": row, "image": img})
    return out


def fillers(npz_dir, n, rng):
    """n real pairs without anything planted, from the usable cutouts of the pairs that pass mask 1421."""
    _, where = load(npz_dir)
    order, out = [int(i) for i in rng.permutation(len(where))], []
    for start in range(0, len(order), 2 * n):
        cuts = cutouts(where, order[start : start + 2 * n])
        # the backgrounds pass the same filter, so a blank or cut-off picture would always be a filler
        out += [{"kind": "filler", "sep_px": "", "peak_snr": "", "ring_frac": "",
                 "file": where[i][0], "row": where[i][1], "image": cuts[i]}
                for i in order[start : start + 2 * n] if usable(cuts[i]) and robust_sigma(cuts[i]) > 0]
        if len(out) >= n:
            return out[:n]
    raise SystemExit(f"need {n} usable real pairs, found {len(out)}")


def mix(planted, real, repeats, rng):
    """Shuffle both sets with ``repeats`` of each shown twice; the later showing points at the earlier one."""
    items = planted + real
    for group in (planted, real):
        items += [group[k] for k in rng.choice(len(group), repeats, replace=False)]
    first, out = {}, []
    for number, k in enumerate(rng.permutation(len(items)), 1):
        item = items[k]
        source = (item["kind"], item["file"], item["row"])
        out.append({**item, "number": number, "repeat_of": first.get(source, "")})
        first.setdefault(source, number)
    return out


def draw(npz_dir, plants=60, real=240, repeats=15, seed=1, psf_fwhm=PSF_FWHM, core_ratio_range=None):
    """All pictures in the order of their numbers."""
    rng = np.random.default_rng(seed)
    pairs = fillers(npz_dir, real, rng)
    planted = plant(backgrounds(npz_dir, plants, rng), [central_peak(i["image"]) for i in pairs], rng,
                    psf_fwhm, core_ratio_range)
    return mix(planted, pairs, repeats, rng)


def write_sheets(items, out):
    """Numbered sheets with the stretch and panel size of pair_montage.py."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    rows = PER_SHEET // COLS
    for s in range(0, len(items), PER_SHEET):
        fig, ax = plt.subplots(rows, COLS, figsize=(2 * COLS, 2.15 * rows))
        for x in ax.ravel():
            x.axis("off")
        for x, item in zip(ax.ravel(), items[s : s + PER_SHEET]):
            x.imshow(panel_image(item["image"]), origin="lower", cmap="gray")
            x.set_title(str(item["number"]), fontsize=7)
        plt.tight_layout()
        plt.savefig(os.path.join(out, f"sheet_{s // PER_SHEET + 1:02d}.png"), dpi=70)
        plt.close(fig)


def cmd_make(a):
    out = os.path.expanduser(a.out)
    if os.path.exists(out):
        raise SystemExit(f"{out} exists; I do not write into an earlier test, choose another --out")
    items = draw(a.dir, seed=a.seed, psf_fwhm=a.psf_fwhm, core_ratio_range=a.core_ratio_range)
    os.makedirs(out)
    write_sheets(items, out)
    with open(os.path.join(out, "labels.csv"), "w", newline="") as f:
        csv.writer(f).writerows([["number", "label"]] + [[i["number"], ""] for i in items])
    with open(os.path.join(out, "key.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, KEY_COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(items)
    print(f"{len(items)} pictures -> {out}; grade them in labels.csv ({', '.join(GRADES)}), then run score")


def share(k, n):
    """'k/n = 0.50, 95% 0.24 to 0.76' with the Wilson interval."""
    if n == 0:
        return "0/0"
    lo, hi = wilson(k, n)
    return f"{k}/{n} = {k / n:.2f}, 95% {lo:.2f} to {hi:.2f}"


def cmd_score(a):
    out = os.path.expanduser(a.out)
    with open(os.path.join(out, "labels.csv"), newline="") as f:
        labels = {r["number"]: (r["label"] or "").strip().upper() for r in csv.DictReader(f)}
    with open(os.path.join(out, "key.csv"), newline="") as f:
        key = list(csv.DictReader(f))
    bad = [r["number"] for r in key if labels.get(r["number"]) not in GRADES]
    if bad:
        raise SystemExit(f"{len(bad)} pictures lack a grade of {', '.join(GRADES)}, first: {' '.join(bad[:10])}")
    # repeats only measure my consistency, every picture counts once with its first grade
    planted = [r for r in key if r["kind"] == "plant" and not r["repeat_of"]]
    real = [r for r in key if r["kind"] == "filler" and not r["repeat_of"]]

    def found(rows, grades=FOUND):
        return share(sum(labels[r["number"]] in grades for r in rows), len(rows))

    print(f"planted, A or B (E): {found(planted)}")
    print(f"planted, A alone:    {found(planted, ('A',))}")
    peak_edges = np.quantile([float(r["peak_snr"]) for r in planted] or [0.0], np.linspace(0, 1, 4))
    for title, col, edges in (("separation px", "sep_px", SEP_EDGES), ("central peak, sigma", "peak_snr", peak_edges),
                              ("ring share", "ring_frac", RING_EDGES)):
        print(f"by {title}:")
        for i, (lo, hi) in enumerate(zip(edges, edges[1:])):
            last = i == len(edges) - 2
            rows = [r for r in planted if lo <= float(r[col]) and (float(r[col]) < hi or last)]
            print(f"  {lo:g} to {hi:g}: {found(rows)}")
    print(f"fillers, A or B:     {found(real)}")
    again = [r for r in key if r["repeat_of"]]
    same = sum(labels[r["number"]] == labels[r["repeat_of"]] for r in again)
    print(f"repeats with the same grade: {share(same, len(again))}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("make")
    p.add_argument("--dir", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--psf-fwhm", type=float, default=PSF_FWHM, help="blur of the plants in arcsec")
    p.add_argument("--core-ratio-range", type=float, nargs=2, metavar=("LO", "HI"),
                   help="flux ratio of the brighter to the fainter core, 1 <= LO <= HI")
    p.set_defaults(fn=cmd_make)
    p = sub.add_parser("score")
    p.add_argument("--out", required=True)
    p.set_defaults(fn=cmd_score)
    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
