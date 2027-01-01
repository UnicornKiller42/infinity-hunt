"""Pair scan over Euclid DR1 wide-survey tiles: collect cutouts per tile, then train once and score every pair.

Usage:
  python scripts/scan_dr1.py list  --ra 46.68 --dec -49.35 --radius 5.6 --out /tmp/dr1/tiles.csv
  python scripts/scan_dr1.py collect --tiles /tmp/dr1/tiles.csv --dir /tmp/dr1 [--max-tiles 50]
  python scripts/scan_dr1.py train --dir /tmp/dr1 --out /tmp/dr1/flagged.csv

``collect`` is resumable (one .npz per tile): it takes the catalogue sources of the tile with a VIS flux of
at least 3 uJy, keeps pairs 0.3 to 2 arcsec apart with a flux ratio of at most 3, reads their cutouts and 12
plain background cutouts with the fast range reader. ``train`` normalises each tile by its own background
noise, trains on planted figure eights plus half of the real pairs as negatives and scores the other half,
then swaps, so every pair is judged by a net that did not train on it. Pairs whose cutouts overlap are kept in the
same half. ``--seeds K`` repeats this K times with
new seeds for the planted training images and the net start; ``logit`` is then the mean over the runs and the
columns ``runs_flagged`` (runs with a logit above 2.2) and ``logit_max`` are added at the end.

The printed recall is measured on planted systems with separations of about 0.64 to 2.6 arcsec. With
``--recall-sep 0.3 2`` I also print the recall of the same net on a second planted set with separations drawn
from that range. Training, scores and the output file are not changed by it.

``--plant-blur``, ``--plant-ratio``, ``--plant-sep`` and ``--plant-oversample`` change what is planted, for training
and for the printed recall, so the scores change too. All are off by default.

One ``--dir`` holds tiles of one flux column only; both commands stop on a mix. ``collect`` exits with code 1 if
any tile failed. It also stops early, with a message, when 3 tiles in a row fail with a server error (HTTP 500 or
above), a connection error or a timeout. With ``--async`` the catalogue query runs as a TAP job that is polled
instead of one long request; a job that is not done after 30 minutes is aborted, counts as a timeout and is not
retried in the same run. ``train`` does not replace an existing ``--out`` unless ``--overwrite`` is given. While it runs,
it keeps the scores of every finished run in ``<out>.partial`` and removes that file once ``--out`` is written.
With ``--resume`` I read ``<out>.partial`` and train only the nets that are not finished yet (without such a
file the run starts from the beginning). It stops if the pairs, backgrounds, flux range, synth.py or model.py
or planting options
changed, which it knows from ``<out>.partial.key``. ``--dry-run`` only loads and filters, prints the counts and writes nothing.
"""
import argparse
import csv
import glob
import hashlib
import os
import tempfile
import time
import urllib.error

import numpy as np

from infinity_hunt.catalogues import JobTimeout, split_halves

SIZE = 64
PIXEL_ARCSEC = 0.1
DEFAULT_SEP_MIN_ARCSEC = 0.64  # smallest separation that random_params plants by default (4 px x 1.6)
CATALOGUE = "euclid_dr1_mer_catalogue_wide_survey"
COLLECTION = "euclid_dr1_wide_DpdMerBksMosaic"
FLAGS = ("spurious_flag", "det_quality_flag", "deblended_flag")
FLUX_COL = "flux_vis_psf"
FLUX_COLS = ("flux_vis_psf", "flux_detection_total")
QUERY_RADIUS_DEG = 0.40  # catalogue cone around each tile centre
META_COLS = 11  # ra, dec, sep, flux1, flux2, spur1, spur2, dq1, dq2, db1, db2 (old files: first 5 only)

# DET_QUALITY_FLAG bit VALUES (not bit numbers), see docs/MER_FLAGS.md. Bit 2 (blended) and 512 (extended object
# area) are deliberately not here: a blended pair is how a real double looks, 512 is only a caution for the check.
DQ_DROP_DEFAULT = 1 | 4 | 8 | 128 | 256 | 1024
# 1 close neighbours/bad pixels, 4 saturated, 8 near border, 128 VIS bright-star mask, 256 NIR bright-star mask,
# 1024 skipped by deblending


def parse_dq_mask(v):
    """--drop-dq-mask argument: a non-negative integer bitmask, or the word 'default' for DQ_DROP_DEFAULT."""
    if isinstance(v, str) and v.strip().lower() == "default":
        return DQ_DROP_DEFAULT
    if isinstance(v, bool):
        raise ValueError(f"invalid dq mask {v!r}")
    try:
        m = int(v, 0) if isinstance(v, str) else int(v)
    except (TypeError, ValueError):
        raise ValueError(f"invalid dq mask {v!r}: need a non-negative integer or 'default'") from None
    if isinstance(v, float) and m != v or m < 0:
        raise ValueError(f"invalid dq mask {v!r}: need a non-negative integer or 'default'")
    return m


def dq_drop(dq1, dq2, mask):
    """Boolean array, True where (dq1 | dq2) & mask != 0. NaN dq (old files without flags) is never dropped."""
    mask = parse_dq_mask(mask)
    d1, d2 = np.atleast_1d(np.asarray(dq1, float)), np.atleast_1d(np.asarray(dq2, float))
    if mask == 0:
        return np.zeros(np.broadcast(d1, d2).shape, bool)
    i1 = np.where(np.isfinite(d1), d1, 0).astype(np.int64)
    i2 = np.where(np.isfinite(d2), d2, 0).astype(np.int64)
    return ((i1 | i2) & mask) != 0


def tile_list(ra, dec, radius):
    from astroquery.ipac.irsa import Irsa
    import astropy.units as u
    from astropy.coordinates import SkyCoord

    t = Irsa.query_sia(pos=(SkyCoord(ra * u.deg, dec * u.deg), radius * u.deg), collection=COLLECTION)
    t = t[(t["instrument_name"] == "VIS") & (t["dataproduct_subtype"] == "science")]
    return [(str(r["obs_id"]), float(r["s_ra"]), float(r["s_dec"]), str(r["access_url"])) for r in t]


def catalogue(ra, dec, radius_deg, min_flux, flux_col=FLUX_COL, skip_slow_retry=False, use_async=False):
    from infinity_hunt.catalogues import _fetch, _fetch_async

    if flux_col not in FLUX_COLS:
        raise ValueError(f"flux_col must be one of {FLUX_COLS}, got {flux_col!r}")
    # vis_det and spurious_flag exist in the DR1 wide MER table (checked with a TAP_SCHEMA query, 21 Dec 2026)
    extra = " AND vis_det=1 AND spurious_flag=0" if flux_col == "flux_detection_total" else ""
    q = (f"SELECT ra,dec,{flux_col},spurious_flag,det_quality_flag,deblended_flag FROM {CATALOGUE} WHERE {flux_col}>={min_flux}{extra} AND "
         f"CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},{radius_deg}))=1")
    text = _fetch_async(q) if use_async else _fetch(q, skip_slow_retry=skip_slow_retry)
    reader = csv.DictReader(text.splitlines())
    missing = {"ra", "dec", flux_col} - set(reader.fieldnames or [])
    if missing:  # a wrong header is an error, not a tile without sources
        raise ValueError(f"{CATALOGUE}: answer lacks columns {sorted(missing)}: {text[:300]!r}")
    rows = list(reader)

    def num(r, k):
        try:
            return float(r[k])
        except (TypeError, ValueError, KeyError):
            return float("nan")

    ra, dec, flux = (np.array([num(r, k) for r in rows]) for k in ("ra", "dec", flux_col))
    flags = np.array([[num(r, k) for k in FLAGS] for r in rows]).reshape(-1, 3)
    ok = np.isfinite(flux)  # NaN fluxes are returned by the table; drop them here
    return ra[ok], dec[ok], flux[ok], flags[ok]


def collect_tile(obs_id, ra0, dec0, url, out_dir, min_flux=3.0, n_bg=12, flux_col=FLUX_COL, use_async=False):
    from infinity_hunt.catalogues import close_pairs
    from infinity_hunt.fastcut import fast_cutouts, random_sky_positions

    ra, dec, flux, *rest = catalogue(ra0, dec0, QUERY_RADIUS_DEG, min_flux, flux_col,
                                skip_slow_retry=True,  # collect_with_retry retries
                                **({"use_async": True} if use_async else {}))
    flags = rest[0] if rest else np.full((len(ra), 3), np.nan)
    pairs = [p for p in close_pairs(ra, dec, 0.3, 2.0, flux=flux, min_flux=min_flux)
             if max(flux[p[0]], flux[p[1]]) / min(flux[p[0]], flux[p[1]]) <= 3.0]
    cuts = fast_cutouts(url, [(p[3], p[4]) for p in pairs], SIZE) if pairs else []
    keep = [(p, c[0]) for p, c in zip(pairs, cuts) if c is not None and np.isfinite(c[0]).mean() > 0.95]
    bgc = fast_cutouts(url, random_sky_positions(url, n_bg + 6, SIZE, seed=1), SIZE)
    bg = [c[0] for c in bgc if c is not None and np.mean(~np.isfinite(c[0]) | (c[0] == 0)) < 0.05][:n_bg]
    meta = np.array([[p[3], p[4], p[2], flux[p[0]], flux[p[1]], flags[p[0], 0], flags[p[1], 0],
                      flags[p[0], 1], flags[p[1], 1], flags[p[0], 2], flags[p[1], 2]]
                     for p, _ in keep]).reshape(-1, META_COLS)
    path = os.path.join(out_dir, f"{obs_id}.npz")
    tmp = f"{path}.{os.getpid()}.tmp"  # not *.npz, so a killed run leaves nothing that is taken for a tile
    try:
        with open(tmp, "wb") as f:
            np.savez_compressed(f, meta=meta,
                                pairs=np.stack([c for _, c in keep]) if keep else np.zeros((0, SIZE, SIZE), np.float32),
                                bg=np.stack(bg) if bg else np.zeros((0, SIZE, SIZE), np.float32),
                                flux_col=np.array(flux_col))
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    return len(keep), len(bg)


def cmd_list(a):
    rows = tile_list(a.ra, a.dec, a.radius)
    with open(a.out, "w", newline="") as f:
        csv.writer(f).writerows(rows)
    print(len(rows), "tiles ->", a.out)


RETRY_WAITS = (5, 20, 60)  # seconds to wait before retry 1, 2 and 3
TRANSIENT_HTTP = (429, 500, 502, 503, 504)
MAX_OUTAGE_FAILURES = 3  # collect stops after this many tiles in a row failed, see is_outage_error


def _sleep(seconds):
    time.sleep(seconds)  # looked up at call time so tests can swap it out


def is_transient(e):
    """True for errors that usually go away if the request is repeated a bit later."""
    import requests  # the image header and row reads use it, the catalogue query uses urllib

    if isinstance(e, JobTimeout):  # it has had its whole time limit already
        return False
    if isinstance(e, requests.HTTPError):  # a response with an error status is falsy, so compare with None
        return e.response is not None and e.response.status_code in TRANSIENT_HTTP
    if isinstance(e, (requests.ConnectionError, requests.Timeout, requests.exceptions.ChunkedEncodingError)):
        return True
    if isinstance(e, urllib.error.HTTPError):  # check first, it is a URLError too
        return e.code in TRANSIENT_HTTP
    return isinstance(e, (urllib.error.URLError, TimeoutError))


def is_outage_error(e):
    """True for errors that point to the server or the connection being down, from urllib (catalogue query) or
    requests (image reads): an HTTP status of 500 or above, a failed connection or a timeout."""
    import requests

    if isinstance(e, requests.HTTPError):
        return e.response is not None and e.response.status_code >= 500
    if isinstance(e, urllib.error.HTTPError):  # check first, it is a URLError too
        return e.code >= 500
    return isinstance(e, (urllib.error.URLError, TimeoutError, requests.ConnectionError, requests.Timeout))


def collect_with_retry(args, retries=3, waits=RETRY_WAITS, wait=None, on_retry=None):
    """Call collect_tile(*args); retry transient errors up to `retries` times.

    Returns (n, nb, retries_used). Anything else, or the last error, is raised.
    """
    wait = wait or _sleep
    for tries in range(retries + 1):
        try:
            return (*collect_tile(*args[0], **args[1]), tries)
        except Exception as e:
            if tries >= retries or not is_transient(e):
                raise
            w = waits[min(tries, len(waits) - 1)]
            if on_retry:
                on_retry(tries + 1, w, e)
            wait(w)


def file_flux_col(z):
    """Flux column of a loaded tile file. Files without the entry are older than --flux-col and hold PSF pairs."""
    return str(z["flux_col"]) if "flux_col" in z.files else FLUX_COL


def check_flux_col(path, found, wanted):
    if found != wanted:
        raise SystemExit(f"{path} was collected with flux column {found}, not {wanted}; "
                         "use a separate --dir for each flux column")


def cmd_collect(a):
    os.makedirs(a.dir, exist_ok=True)
    rows = list(csv.reader(open(a.tiles)))[: a.max_tiles][a.shard :: a.shards]
    flux_col = getattr(a, "flux_col", FLUX_COL)
    opts = {"flux_col": flux_col, **({"use_async": True} if getattr(a, "use_async", False) else {})}
    unreadable = {}
    for path in sorted(glob.glob(os.path.join(a.dir, "*.npz"))):  # all of them, train reads them all
        try:
            with np.load(path) as z:
                found = file_flux_col(z)
        except Exception as e:
            unreadable[path] = e
            continue
        check_flux_col(path, found, flux_col)
    failed = []
    outage_failures = 0  # in a row
    for k, (obs_id, ra0, dec0, url) in enumerate(rows):
        path = os.path.join(a.dir, f"{obs_id}.npz")
        if os.path.exists(path):
            outage_failures = 0  # on a rerun, failures on both sides of it are not in a row
            if path in unreadable:
                print(f"{k + 1}/{len(rows)} {obs_id}: failed, {path} cannot be read "
                      f"({type(unreadable[path]).__name__}); delete it to collect the tile again", flush=True)
                failed.append(obs_id)
            continue
        try:
            tag = f"{k + 1}/{len(rows)} {obs_id}"
            n, nb, used = collect_with_retry(
                ((obs_id, float(ra0), float(dec0), url, a.dir), opts),
                retries=getattr(a, "retries", 3),
                on_retry=lambda i, w, e: print(f"{tag}: {type(e).__name__} {e}, retry {i} in {w}s", flush=True))
            print(f"{tag}: {n} pairs, {nb} backgrounds" + (f" after {used} retries" if used else ""), flush=True)
            outage_failures = 0
        except Exception as e:  # a failed tile is retried on the next run
            print(f"{k + 1}/{len(rows)} {obs_id}: failed {type(e).__name__} {e}", flush=True)
            failed.append(obs_id)
            outage_failures = outage_failures + 1 if is_outage_error(e) else 0
            if outage_failures >= MAX_OUTAGE_FAILURES:
                left = sum(not os.path.exists(os.path.join(a.dir, f"{r[0]}.npz")) for r in rows[k + 1:])
                print(f"stopping: {outage_failures} tiles in a row failed with a server or connection error, the "
                      f"server or the connection seems to be down; {left} tiles not tried. Finished tiles are kept, "
                      "run collect again later and it skips them.", flush=True)
                break
    if failed:
        print(f"{len(failed)} of {len(rows)} tiles failed: {' '.join(failed)} (run collect again for them)", flush=True)
        raise SystemExit(1)


def _flag(v):
    return int(v) if np.isfinite(v) else ""


def flux_bins(lo, hi, n=5):
    """n log-spaced bin edges from lo to hi (the planted flux range)."""
    return np.geomspace(lo, hi, n + 1)


def recall_by_flux(logits, y, labels, lo, hi, n=5, thr=2.2):
    """Recall of the planted systems per log-spaced flux bin: list of (bin_lo, bin_hi, recall, n_planted)."""
    edges = flux_bins(lo, hi, n)
    idx = [i for i in range(len(y)) if y[i] == 1 and labels is not None and labels[i] is not None]
    fl = np.array([labels[i]["flux"] for i in idx], float)
    lg = np.asarray(logits)[idx] if idx else np.array([])
    out = []
    for k, (a, b) in enumerate(zip(edges[:-1], edges[1:])):
        m = (fl >= a) & ((fl < b) if k < n - 1 else (fl <= b))
        out.append((float(a), float(b), float(np.mean(lg[m] > thr)) if m.any() else float("nan"), int(m.sum())))
    return out


def dedup_rows(rows, tol_arcsec=0.2, sep_tol_arcsec=0.02, flux_rtol=1e-3):
    """Drop rows (ra, dec, sep, flux1, flux2, logit at index 5) that repeat the same pair seen in overlapping
    tiles: midpoint within tol_arcsec AND the same separation AND the same two fluxes (flux_rtol, either order).
    close_pairs scales RA with cos(dec) of the tile median, so two tiles measure one pair slightly differently.
    The allowed difference is sep_tol_arcsec plus sep * tan(|dec|) * the largest offset between two such medians
    (four query radii: each median is at most two radii from the pair). Pairs sharing one source (A-B and A-C) differ in separation or flux and are
    kept. A row is dropped only for a direct match with a better kept row (no chaining). A NaN logit ranks
    lowest; ties keep the first row. Input order is preserved."""
    n = len(rows)
    if n < 2:
        return list(rows)
    from scipy.spatial import cKDTree

    ra, dec = np.radians([float(r[0]) for r in rows]), np.radians([float(r[1]) for r in rows])
    xyz = np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], axis=1)
    tree = cKDTree(xyz)
    radius = 2 * np.sin(np.radians(tol_arcsec / 3600) / 2)
    sep = np.array([float(r[2]) for r in rows])
    fl = np.sort(np.array([[float(r[3]), float(r[4])] for r in rows]), axis=1)
    lg = np.array([float(r[5]) for r in rows])
    # per arcsec of separation: how much two tile medians can change it at this declination
    spread = np.tan(np.abs(dec)) * np.radians(4 * QUERY_RADIUS_DEG)
    order = sorted(range(n), key=lambda i: (np.inf if np.isnan(lg[i]) else -lg[i], i))  # best first, NaN last
    kept, is_kept = [], np.zeros(n, bool)
    for i in order:
        dup = False
        for j in tree.query_ball_point(xyz[i], radius):
            if is_kept[j] and abs(sep[i] - sep[j]) <= sep_tol_arcsec + max(sep[i], sep[j]) * spread[i] \
                    and np.allclose(fl[i], fl[j], rtol=flux_rtol, atol=0.0, equal_nan=True):
                dup = True
                break
        if not dup:
            kept.append(i)
            is_kept[i] = True
    return [rows[i] for i in sorted(kept)]


def prepare_out(out, partial, overwrite, resume=False):
    """Stop before any training if the results could not be written or would replace earlier ones."""
    folder = os.path.dirname(os.path.abspath(out))
    try:
        os.makedirs(folder, exist_ok=True)
        with tempfile.TemporaryFile(dir=folder):
            pass
    except OSError as e:
        raise SystemExit(f"cannot write {out}: {e}") from None
    if os.path.isdir(out):
        raise SystemExit(f"cannot write {out}: it is a folder")
    for path in (out,) if resume else (out, partial):
        if not overwrite and os.path.exists(path):
            raise SystemExit(f"{path} exists; choose another --out or give --overwrite")


PARTIAL_HEADER = ["half", "run", "ra", "dec", "sep_arcsec", "flux1", "flux2", "logit"]


def planting_options(a):
    """Keyword arguments for make_training_set from the --plant-* options; empty if none is given."""
    blur, ratio, sep = (getattr(a, k, None) for k in ("plant_blur", "plant_ratio", "plant_sep"))
    over = getattr(a, "plant_oversample", None)
    kw = {}
    if over is not None:
        if over < 1:
            raise SystemExit(f"need a --plant-oversample of at least 1, got {over}")
        if over > 1:  # 1 is the default rendering, so it keeps the default resume key
            kw["bulge_oversample"] = int(over)
    if blur is not None:
        if not 0 < blur < np.inf:
            raise SystemExit(f"need a --plant-blur above 0, got {blur}")
        kw["psf_sigma"] = blur / PIXEL_ARCSEC / (2 * np.sqrt(2 * np.log(2)))  # FWHM in arcsec -> sigma in px
    if ratio is not None:
        if not 1 <= ratio[0] <= ratio[1] < np.inf:
            raise SystemExit(f"need 1 <= LO <= HI for --plant-ratio, got {ratio[0]} and {ratio[1]}")
        kw["core_ratio_range"] = tuple(float(v) for v in ratio)
    if sep is not None:
        if not 0 < sep[0] <= sep[1] < np.inf:
            raise SystemExit(f"need 0 < LO <= HI for --plant-sep, got {sep[0]} and {sep[1]}")
        kw["sep_range"] = tuple(v / PIXEL_ARCSEC for v in sep)
    return kw


def run_key(meta, pairs, bg, flux_range, half_of, planting=None):
    """Fingerprint of the data, the split, the planted flux range and the planting and model code."""
    from infinity_hunt import model, synth

    h = hashlib.sha256(repr((flux_range, meta.shape, pairs.shape, bg.shape)).encode())
    for module in (synth, model):
        with open(module.__file__, "rb") as f:
            h.update(f.read())
    for x in (meta[:, :5], pairs, bg, half_of):
        h.update(np.ascontiguousarray(x).data)
    if planting:  # left out when empty, so a default run hashes the same input as without this argument
        h.update(repr(sorted((k, np.asarray(v).tolist()) for k, v in planting.items())).encode())
    return h.hexdigest()


def read_partial(partial, key, sizes):
    """Logits of the finished runs in an earlier .partial file, as {(half, run): list}.

    Stops when the file belongs to other input. A run that was cut off while being written is left out."""
    try:
        with open(partial + ".key") as f:
            old = f.read().strip()
    except OSError:
        old = None
    if old != key:
        raise SystemExit(f"cannot resume from {partial}: the pairs, backgrounds, training options or code differ "
                         "from that run (or its .key file is missing); choose another --out")
    with open(partial, newline="") as f:
        text = f.read()
    lines = text[: text.rfind("\n") + 1].splitlines()  # a last line without an end was cut off
    runs = {}
    for r in csv.reader(lines[1:]):
        runs.setdefault((int(r[0]), int(r[1])), []).append(float(r[7]))
    return {k: v for k, v in runs.items() if len(v) == sizes[k[0]]}


def cmd_train(a):
    from infinity_hunt.model import score, train
    from infinity_hunt.synth import make_training_set

    seeds = getattr(a, "seeds", 1)
    if seeds < 1:
        raise SystemExit(f"need --seeds of at least 1, got {seeds}")
    recall_sep = getattr(a, "recall_sep", None)
    if recall_sep is not None and not 0 < recall_sep[0] <= recall_sep[1] < np.inf:
        raise SystemExit(f"need 0 < LO <= HI for --recall-sep, got {recall_sep[0]} and {recall_sep[1]}")
    planting = planting_options(a)
    partial = a.out + ".partial"
    resume, dry_run = getattr(a, "resume", False), getattr(a, "dry_run", False)
    if resume and getattr(a, "overwrite", False):
        raise SystemExit("--resume and --overwrite exclude each other")
    if not dry_run:
        prepare_out(a.out, partial, getattr(a, "overwrite", False), resume)
    meta, pairs, bg = [], [], []
    n_files = 0
    skipped, skipped_pairs = 0, 0
    flux_col = None
    for path in sorted(glob.glob(os.path.join(a.dir, "*.npz"))):
        n_files += 1
        z = np.load(path)
        flux_col = flux_col or file_flux_col(z)
        check_flux_col(path, file_flux_col(z), flux_col)
        if len(z["bg"]) < 5:
            skipped, skipped_pairs = skipped + 1, skipped_pairs + len(z["pairs"])
            continue
        sigma = 1.4826 * np.nanmedian(np.abs(z["bg"] - np.nanmedian(z["bg"])))  # NaN pixels are ignored
        if not sigma > 0:
            skipped, skipped_pairs = skipped + 1, skipped_pairs + len(z["pairs"])
            continue
        m = np.asarray(z["meta"], float).reshape(-1, np.shape(z["meta"])[-1])
        if m.shape[1] < META_COLS:  # old 5-column file: flags unknown
            m = np.hstack([m, np.full((len(m), META_COLS - m.shape[1]), np.nan)])
        meta.append(m), pairs.append(np.nan_to_num(z["pairs"] / sigma, nan=0.0, posinf=0.0, neginf=0.0)),
        bg.append(np.nan_to_num(z["bg"] / sigma, nan=0.0, posinf=0.0, neginf=0.0))  # NaN pixel -> 0 = background
    if not meta:
        raise ValueError(f"no pairs remain after filters: 0 of {n_files} tile files in {a.dir} usable "
                         "(need >= 5 backgrounds and non-zero sigma)")
    if skipped:
        print(f"leaving out {skipped} of {n_files} tile files with {skipped_pairs} pairs "
              "(fewer than 5 backgrounds or zero noise)", flush=True)
    meta, pairs, bg = np.concatenate(meta), np.concatenate(pairs), np.concatenate(bg)
    n_before = len(pairs)
    want_drop = getattr(a, "drop_spurious", False) or getattr(a, "drop_dq_mask", 0)
    if want_drop and not np.isfinite(meta[:, 5:META_COLS]).any():
        print("WARNING: --drop-spurious/--drop-dq-mask had no effect: the loaded files carry no flag "
              "columns (old 5-column files padded with NaN); re-run fetch to get flags", flush=True)
    if getattr(a, "drop_spurious", False):
        keep = ~((meta[:, 5] == 1) | (meta[:, 6] == 1))
        print(f"dropping {int((~keep).sum())} pairs with a spurious member", flush=True)
        meta, pairs = meta[keep], pairs[keep]
    dq_mask = parse_dq_mask(getattr(a, "drop_dq_mask", 0))
    if dq_mask:
        drop = dq_drop(meta[:, 7], meta[:, 8], dq_mask)
        print(f"dropping {int(drop.sum())} pairs with a det_quality_flag member matching mask {dq_mask}", flush=True)
        meta, pairs = meta[~drop], pairs[~drop]
    if not len(pairs):
        raise ValueError(f"no pairs remain after filters: {n_before} pairs loaded from {n_files} tile files, "
                         "0 left after --drop-spurious/--drop-dq-mask")
    # overlapping tiles repeat pairs; merge them before the split, or one copy trains the net that scores the other
    uniq = [r[6] for r in dedup_rows([[*meta[i, :5], 0.0, i] for i in range(len(meta))])]
    meta, pairs = meta[uniq], pairs[uniq]
    flags_known = bool(np.isfinite(meta[:, 5:7]).any())
    half_of = split_halves(meta[:, 0], meta[:, 1])
    print(len(pairs), "pairs,", len(bg), "backgrounds", flush=True)
    if dry_run:
        print("dry run: nothing trained, nothing written")
        return
    n_train = int(0.8 * len(bg))
    fmin, fmax = float(getattr(a, "flux_min", 100)), float(getattr(a, "flux_max", 1000))
    if not 0 < fmin < fmax:
        raise SystemExit(f"need 0 < --flux-min < --flux-max, got {fmin} and {fmax}")
    rows = []
    key = run_key(meta, pairs, bg, (fmin, fmax), half_of, planting)
    done = {}
    if resume and os.path.exists(partial):
        done = read_partial(partial, key, [int(np.sum(half_of != h)) for h in (0, 1)])
    # I write the key first and rewrite the finished runs, which drops a half-written one
    with open(partial + ".key", "w") as f:
        f.write(key + "\n")
    with open(partial + ".tmp", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(PARTIAL_HEADER)
        for (half, k), values in done.items():
            w.writerows([half, k, *meta[i, :5], v] for i, v in zip(np.flatnonzero(half_of != half), values))
    os.replace(partial + ".tmp", partial)
    for half in (0, 1):
        neg = pairs[half_of == half]
        idx = np.flatnonzero(half_of != half)
        runs = []  # one row of logits for the scored half per seed
        for k in range(seeds):
            if (half, k) in done:
                print(f"net {half} run {k}: taken from {partial}", flush=True)
                runs.append(done[half, k])
                continue
            # run 0 keeps the single-run seeds; later runs step by 100 so they stay clear of the test seeds 10, 11
            X, y, _ = make_training_set(4000, shape=(SIZE, SIZE), backgrounds=bg[:n_train], seed=half + 100 * k,
                                        flux_range=(fmin, fmax), ring_frac_range=(0.1, 0.6), **planting)
            X = np.concatenate([X, neg, neg, neg])
            y = np.concatenate([y, np.zeros(3 * len(neg), int)])
            net = train(X, y, epochs=30, **({"seed": k} if k else {}))
            Xt, yt, lab_t = make_training_set(300, shape=(SIZE, SIZE), backgrounds=bg[n_train:], seed=10 + half,
                                              flux_range=(fmin, fmax), ring_frac_range=(0.1, 0.6), **planting)
            lt = score(net, Xt, logit=True)
            name = f"net {half}" + (f" run {k}" if seeds > 1 else "")
            print(f"{name}: recall on planted {np.mean(lt[yt == 1] > 2.2):.2f}, flagged plain backgrounds "
                  f"{np.mean(lt[yt == 0] > 2.2):.2f}", flush=True)
            for b_lo, b_hi, rec_, n_ in recall_by_flux(lt, yt, lab_t, fmin, fmax):
                print(f"  flux {b_lo:.3g} to {b_hi:.3g}: recall {rec_:.2f} (n={n_})", flush=True)
            if recall_sep is not None:
                # same seed as the test set above, so only the separations of the planted systems differ
                Xs, ys, lab_s = make_training_set(300, shape=(SIZE, SIZE), backgrounds=bg[n_train:], seed=10 + half,
                                                  flux_range=(fmin, fmax), ring_frac_range=(0.1, 0.6),
                                                  **{**planting,
                                                     "sep_range": tuple(v / PIXEL_ARCSEC for v in recall_sep)})
                found = score(net, Xs, logit=True)[ys == 1] > 2.2
                sep = np.array([lab["separation"] for lab, v in zip(lab_s, ys) if v == 1]) * PIXEL_ARCSEC
                close = sep < DEFAULT_SEP_MIN_ARCSEC
                print(f"  separation {recall_sep[0]:g} to {recall_sep[1]:g} arcsec: recall {found.mean():.2f} "
                      f"(n={len(found)})", flush=True)
                if close.any():
                    print(f"    below {DEFAULT_SEP_MIN_ARCSEC} arcsec: recall {found[close].mean():.2f} "
                          f"(n={int(close.sum())})", flush=True)
            runs.append([float(v) for v in score(net, pairs[idx], logit=True)])
            with open(partial, "a", newline="") as f:
                csv.writer(f).writerows([half, k, *meta[i, :5], v] for i, v in zip(idx, runs[-1]))
        for i, ls in zip(idx, zip(*runs)):
            row = [*meta[i, :5], round(float(np.mean(ls)), 3)]
            row += [_flag(meta[i, 5]), _flag(meta[i, 6])] if flags_known else []
            if seeds > 1:  # count on the rounded value, the same number a single run would write
                each = [round(v, 3) for v in ls]
                row += [sum(v > 2.2 for v in each), float(np.max(each))]
            rows.append(row)
    n_scored = len(rows)
    rows.sort(key=lambda r: -r[5])
    with open(a.out + ".tmp", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ra", "dec", "sep_arcsec", "flux1", "flux2", "logit"] + (["spur1", "spur2"] if flags_known else [])
                   + (["runs_flagged", "logit_max"] if seeds > 1 else []))
        w.writerows(rows)
    os.replace(a.out + ".tmp", a.out)
    os.remove(partial)
    os.remove(partial + ".key")
    print(f"{n_scored} scored, {sum(r[5] > 2.2 for r in rows)} above a logit of 2.2 -> {a.out}")
    print(f"{len(rows)} unique pairs after merging repeats from overlapping tiles")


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
    p.add_argument("--flux-col", choices=FLUX_COLS, default=FLUX_COL,
                   help="flux column for the cut and the ratio (flux_detection_total also needs vis_det=1, spurious_flag=0); "
                        "one --dir takes one column only")
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1, help="run several copies, each takes every n-th tile")
    p.add_argument("--retries", type=int, default=3,
                   help="retries per tile on a 429/5xx or timeout, waiting 5, 20, 60 s; 0 = skip the tile at once")
    p.add_argument("--async", dest="use_async", action="store_true",
                   help="I run the catalogue query as a TAP async job, looking every 10 s and giving up on a tile "
                        "after 30 minutes (default: TAP sync)")
    p.set_defaults(fn=cmd_collect)
    p = sub.add_parser("train")
    p.add_argument("--dir", required=True)
    p.add_argument("--out", default="flagged.csv")
    p.add_argument("--overwrite", action="store_true", help="replace an existing --out and its .partial file")
    p.add_argument("--resume", action="store_true",
                   help="continue from <out>.partial if it exists and matches the input; keeps finished nets")
    p.add_argument("--dry-run", action="store_true", help="print the pair counts after all filters and stop")
    p.add_argument("--drop-spurious", action="store_true", help="skip pairs where either member has spurious_flag == 1")
    p.add_argument("--drop-dq-mask", type=parse_dq_mask, default=0, metavar="MASK",
                   help="drop pairs where (dq1 | dq2) & MASK != 0; MASK is an integer of det_quality_flag values or "
                        "'default' (1|4|8|128|256|1024 = %d); 0 = off" % DQ_DROP_DEFAULT)
    p.add_argument("--flux-min", type=float, default=100, help="lowest planted flux per core, in noise sigma units")
    p.add_argument("--flux-max", type=float, default=1000, help="highest planted flux per core, in noise sigma units")
    p.add_argument("--seeds", type=int, default=1, metavar="K",
                   help="I train K times with different seeds; logit is then the mean and I add the columns "
                        "runs_flagged and logit_max (default 1)")
    p.add_argument("--recall-sep", type=float, nargs=2, default=None, metavar=("LO", "HI"),
                   help="I also print the recall on planted systems with separations from LO to HI arcsec, "
                        "for example 0.3 2 (default off)")
    p.add_argument("--plant-blur", type=float, default=None, metavar="FWHM",
                   help="blur of the planted systems as FWHM in arcsec, for example 0.20 (default: a sigma of "
                        "1.5 px, about 0.35 arcsec)")
    p.add_argument("--plant-ratio", type=float, nargs=2, default=None, metavar=("LO", "HI"),
                   help="flux ratio of the brighter to the fainter planted core, drawn from LO to HI, "
                        "for example 1 3 (default: equal cores)")
    p.add_argument("--plant-sep", type=float, nargs=2, default=None, metavar=("LO", "HI"),
                   help="separation of the planted cores, drawn from LO to HI arcsec, for example 0.3 2 "
                        "(default: 1.6 to 2.6 ring radii)")
    p.add_argument("--plant-oversample", type=int, default=None, metavar="N",
                   help="render the bulges of the planted systems on an N times finer grid and sum them into "
                        "pixels, for example 6 with a sharp --plant-blur (default: 1, sampled at pixel centres)")
    p.set_defaults(fn=cmd_train)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
