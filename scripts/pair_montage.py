"""Picture sheets of flagged Euclid pairs, read from the tiles by range request.

Usage: python scripts/pair_montage.py flagged.csv [--per-sheet 40] [--out sheet]   (writes sheet_1.png, sheet_2.png, ...)
Each panel is 64 px (6.4 arcsec) with the CSV row number (and logit rank), the logit and the ring coverage.
"""
import argparse
import csv
import multiprocessing as mp

import numpy as np


def _read_one(ra, dec, dr1=False):
    """Runs in a child process: look up the tile and cut one 64 px panel."""
    from infinity_hunt.cutouts import cutouts_from_tile, euclid_vis_tiles

    if dr1:
        from infinity_hunt.fastcut import fast_cutouts

        for url in euclid_vis_tiles(ra, dec, collection="euclid_dr1_wide_DpdMerBksMosaic"):
            cut = fast_cutouts(url, [(ra, dec)], 64)[0]
            if cut is not None:
                return cut[0]
        return None
    urls = euclid_vis_tiles(ra, dec)
    if not urls:
        return None
    cut = cutouts_from_tile(urls[0], [(ra, dec)], 64, remote=True)[0]
    return None if cut is None else cut[0]


_POOL = None
_OLD_COLUMNS = ["ra", "dec", "sep_arcsec", "flux1", "flux2", "logit"]


def _flag(v):
    """True when a spur cell holds 1 (also 1.0 or True); empty or unknown is False."""
    try:
        return float(str(v).strip()) == 1.0
    except ValueError:
        return str(v).strip().lower() == "true"


def _logit(r):
    """Logit of a row as a finite float, or None when empty, missing or unparsable."""
    try:
        v = float(str(r.get("logit", "")).strip())
    except (TypeError, ValueError):
        return None
    return v if np.isfinite(v) else None


def parse_rows(lines):
    """Read flagged-CSV lines into dicts by column name, sorted by descending logit.

    Works for the Q1 CSVs (with a ring column), the six-column DR1 CSV and the one with spur1, spur2
    (empty cells = unknown). Header names are matched case-insensitively (keys come back lower-case).
    A file without a header row falls back to the old six positions.
    Each row gets a boolean ``spur`` (True when spur1 or spur2 is 1) and ``row``, its 0-based index among
    the CSV data rows before sorting. Rows whose logit is empty, missing or unparsable are skipped.
    """
    lines = [ln for ln in lines if ln.strip()]
    if not lines:
        return []
    first = [c.strip().lstrip("\ufeff").lower() for c in next(csv.reader([lines[0]]))]
    if "logit" in first and "ra" in first:
        rows = [{(k or "").strip().lstrip("\ufeff").lower(): v for k, v in r.items()} for r in csv.DictReader(lines)]
    else:
        rows = [dict(zip(_OLD_COLUMNS, r)) for r in csv.reader(lines)]
    out = []
    for i, r in enumerate(rows):
        r["row"] = i
        r["spur"] = _flag(r.get("spur1", "")) or _flag(r.get("spur2", ""))
        v = _logit(r)
        if v is None:
            continue
        out.append((v, r))
    out.sort(key=lambda t: -t[0])
    return [r for _, r in out]


def panel_image(d):
    """Stretch one cutout for display; NaN pixels do not blank the panel."""
    d = np.asarray(d, dtype=float)
    med = np.nanmedian(d)
    if not np.isfinite(med):
        med = 0.0
    sig = 1.4826 * np.nanmedian(np.abs(d - med)) + 1e-12
    if not np.isfinite(sig):
        sig = 1e-12
    return np.nan_to_num(np.arcsinh((d - med) / sig / 3), nan=0.0, posinf=0.0, neginf=0.0)


def read_panel(ra, dec, seconds=240, tries=3, dr1=False):
    """Read one panel in a child process that is killed after ``seconds``.

    The remote reads once hung for hours and once grew to 36 GB in a single process, so no read runs
    in this one: a stuck or fat child is terminated and its memory goes back to the system.
    """
    global _POOL
    for attempt in range(tries):
        if _POOL is None:
            _POOL = mp.get_context("spawn").Pool(1, maxtasksperchild=5)
        try:
            return _POOL.apply_async(_read_one, (ra, dec, dr1)).get(timeout=seconds)
        except Exception as e:
            print("retry", type(e).__name__, flush=True)
            _POOL.terminate()
            _POOL = None
    return None


def main():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--per-sheet", type=int, default=40)
    ap.add_argument("--out", default="sheet")
    ap.add_argument("--dr1", action="store_true", help="the pairs are in Euclid DR1 instead of Q1")
    a = ap.parse_args()

    with open(a.csv) as f:
        rows = parse_rows(f.read().splitlines())
    panels = []
    for rank, r in enumerate(rows):
        try:
            ra, dec = float(r["ra"]), float(r["dec"])
        except (TypeError, ValueError):
            continue
        d = read_panel(ra, dec, dr1=a.dr1)
        if d is not None:
            panels.append((rank, r, d))
    cols = 8
    for s in range(0, len(panels), a.per_sheet):
        chunk = panels[s : s + a.per_sheet]
        n = (len(chunk) + cols - 1) // cols
        fig, ax = plt.subplots(n, cols, figsize=(2 * cols, 2.15 * n))
        ax = np.atleast_1d(ax).ravel()
        for x in ax:
            x.axis("off")
        for x, (rank, r, d) in zip(ax, chunk):
            x.imshow(panel_image(d), origin="lower", cmap="gray")
            x.set_title(f"#{r['row']} (rank {rank}) {float(r['logit']):.1f} r{r.get('ring', '')}{' S' if r.get('spur') else ''}", fontsize=7)
        plt.tight_layout()
        plt.savefig(f"{a.out}_{s // a.per_sheet + 1}.png", dpi=70)
        plt.close(fig)
        print("wrote", f"{a.out}_{s // a.per_sheet + 1}.png")


if __name__ == "__main__":
    main()
