"""X-ray and radio sources around a position, from the COSMOS catalogues at IRSA.

astroquery fails on these tables (the VOTable has a precision astropy rejects), so this asks the TAP
service for CSV directly.
"""
from __future__ import annotations

import csv
import io
import time
from http.client import HTTPException
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urljoin
from urllib.request import HTTPRedirectHandler, build_opener, urlopen
from xml.etree import ElementTree

import numpy as np

TAP_SYNC = "https://irsa.ipac.caltech.edu/TAP/sync"
TAP_ASYNC = "https://irsa.ipac.caltech.edu/TAP/async"
XRAY = "cosmos_chandra_2016"
RADIO = "cosmos_vla3ghz"
SLOW_SECONDS = 120  # with skip_slow_retry, a server error or timeout that takes longer than this is not retried here
POLL_SECONDS = 10  # wait between two looks at an async job
ASYNC_LIMIT_SECONDS = 1800  # longest I wait for one async job


def _fetch(query: str, skip_slow_retry: bool = False) -> str:
    """CSV text of one TAP query, tried up to 4 times.

    A caller with its own retry loop sets ``skip_slow_retry``, so that a slow server error or timeout is raised
    at once."""
    url = TAP_SYNC + "?" + urlencode({"QUERY": query, "LANG": "ADQL", "FORMAT": "csv"})
    for attempt in range(4):
        start = time.monotonic()
        try:
            with urlopen(url, timeout=600) as r:
                return _check_csv(r.read().decode())
        except (TimeoutError, OSError) as e:
            # IRSA is sometimes slow for minutes, a retry usually works
            if isinstance(e, HTTPError):
                outage = e.code >= 500
            else:  # urlopen wraps a timeout while connecting in a URLError
                outage = isinstance(e, TimeoutError) or isinstance(getattr(e, "reason", None), TimeoutError)
            slow = outage and time.monotonic() - start > SLOW_SECONDS
            # each slow one costs minutes, so a caller that retries itself does not want both multiplied
            if attempt == 3 or (skip_slow_retry and slow):
                raise


class JobTimeout(TimeoutError):
    """An async job that did not finish within my time limit."""


def _check_csv(text: str) -> str:
    if not text.strip() or text.lstrip().startswith(("<", "#")):  # empty or an error page instead of CSV
        raise OSError(f"no CSV in the answer: {text[:300]!r}")
    return text


class _KeepRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None  # the 303 then arrives as an HTTPError that carries the job URL


_submit = build_opener(_KeepRedirect).open


def _create_job(query: str) -> str:
    """Start ``query`` as a UWS job and return its URL. The redirect is not followed here, so a failed first look
    at the job does not lose it."""
    body = urlencode({"QUERY": query, "LANG": "ADQL", "FORMAT": "csv", "PHASE": "RUN"}).encode()
    try:
        with _submit(TAP_ASYNC, data=body, timeout=60) as r:
            text = r.read(300)
    except HTTPError as e:
        if e.code == 303 and e.headers.get("Location"):
            return urljoin(TAP_ASYNC, e.headers["Location"]).rstrip("/")
        raise
    except (URLError, TimeoutError):
        raise
    except (OSError, HTTPException) as e:  # a dropped connection, in a form that is retried and counted
        raise URLError(e) from e
    raise URLError(f"no job was created, the answer to the query did not redirect: {text!r}")


def _job_status(raw: bytes):
    """Phase and error message of a UWS job document."""
    xml = ElementTree.fromstring(raw)
    phase = (xml.findtext("{*}phase") or "").strip()
    if not phase:
        raise OSError(f"no job phase in the answer: {raw[:300]!r}")
    return phase, (xml.findtext("{*}errorSummary/{*}message") or "").strip()


def _fetch_async(query: str, poll: float = POLL_SECONDS, limit: float = ASYNC_LIMIT_SECONDS) -> str:
    """CSV text of one TAP query run as a UWS job.

    A failed request on the job is repeated on the same job until ``limit`` seconds have passed. A job that the
    server gave up on raises TimeoutError, any other failed job OSError. A job without a result after ``limit``
    seconds is aborted and raises JobTimeout."""
    start = time.monotonic()
    job = _create_job(query)

    def left():
        return limit - (time.monotonic() - start)

    def request(url, parse, data=None, cap=60):
        while True:
            try:
                with urlopen(url, data=data, timeout=min(cap, max(left(), 60))) as r:
                    return parse(r.read())
            except (OSError, HTTPException, ElementTree.ParseError, UnicodeDecodeError) as e:
                if isinstance(e, HTTPError) and e.code != 429 and e.code < 500:
                    raise
                if left() <= 0:
                    raise JobTimeout(f"job {job} gave no usable answer within {limit:g} s, last: {e}") from e
                time.sleep(min(poll, left()))

    try:
        started = False
        while True:
            phase, message = request(job, _job_status)
            if phase in ("COMPLETED", "ERROR", "ABORTED", "ARCHIVED"):
                break
            if phase == "PENDING" and not started:
                request(job + "/phase", len, data=b"PHASE=RUN")
                started = True
            if left() <= 0:
                raise JobTimeout(f"job {job} still {phase} after {limit:g} s")
            time.sleep(min(poll, left()))
        if phase == "COMPLETED":
            return request(job + "/results/result", lambda raw: _check_csv(raw.decode()), cap=600)
    except Exception:
        try:
            urlopen(job + "/phase", data=b"PHASE=ABORT", timeout=60).close()
        except (OSError, HTTPException):
            pass  # the server drops old jobs on its own
        raise
    # the server ends a job that runs too long as ABORTED, or as ERROR with a message saying so
    timed_out = phase == "ABORTED" or "timed out" in message.lower()
    raise (TimeoutError if timed_out else OSError)(f"job {job} ended as {phase} {message}")


def cone(catalog: str, ra: float, dec: float, radius_arcsec: float) -> dict[str, np.ndarray]:
    """All rows of ``catalog`` within ``radius_arcsec`` of (ra, dec), as a dict of columns (ra, dec as floats)."""
    q = (f"SELECT * FROM {catalog} WHERE CONTAINS(POINT('ICRS',ra,dec),"
         f"CIRCLE('ICRS',{ra},{dec},{radius_arcsec / 3600}))=1")
    text = _fetch(q)
    reader = csv.DictReader(io.StringIO(text))
    if not {"ra", "dec"} <= set(reader.fieldnames or []):  # no header means an error, not zero sources
        raise ValueError(f"{catalog}: answer lacks ra/dec columns: {text[:300]!r}")
    rows = list(reader)
    cols = rows[0].keys() if rows else ["ra", "dec"]
    out = {c: np.array([r[c] for r in rows]) for c in cols}
    for c in ("ra", "dec"):
        out[c] = out[c].astype(float)
    return out


def xray_and_radio(ra: float, dec: float, radius_arcsec: float) -> dict[str, dict[str, np.ndarray]]:
    """Chandra and VLA 3 GHz sources around a position."""
    return {"xray": cone(XRAY, ra, dec, radius_arcsec), "radio": cone(RADIO, ra, dec, radius_arcsec)}


def close_pairs(ra, dec, min_sep_arcsec: float = 0.3, max_sep_arcsec: float = 2.0, flux=None, min_flux: float = 0.0):
    """Pairs of catalogue sources whose separation lies in a range, as (i, j, sep_arcsec, mid_ra, mid_dec).

    A figure eight is two cores about an arcsec apart, so these are the only places a cutout is worth
    fetching, which is far cheaper than scanning every pixel of a tile. ``flux`` and ``min_flux`` drop faint
    sources first. Uses a flat approximation around the median position, fine for a patch of a few arcmin.
    """
    from scipy.spatial import cKDTree

    ra, dec = np.asarray(ra, float), np.asarray(dec, float)
    keep = np.arange(len(ra)) if flux is None else np.nonzero(np.asarray(flux, float) >= min_flux)[0]
    if len(keep) < 2:
        return []
    # Unwrap RA around the first kept source so pairs straddling RA = 0/360 stay together; sources within
    # 180 deg of it are untouched, so away from the wrap the numbers equal the plain formula bit for bit.
    d = ra - ra[keep][0]
    ra = ra + 360.0 * (d < -180.0) - 360.0 * (d > 180.0)
    ra0, dec0 = np.median(ra[keep]), np.median(dec[keep])
    k = np.cos(np.radians(dec0)) * 3600
    xy = np.stack([(ra[keep] - ra0) * k, (dec[keep] - dec0) * 3600], axis=1)
    out = []
    for a, b in cKDTree(xy).query_pairs(max_sep_arcsec):
        sep = float(np.hypot(*(xy[a] - xy[b])))
        if sep >= min_sep_arcsec:
            i, j = int(keep[a]), int(keep[b])
            mid = float((ra[i] + ra[j]) / 2)
            if not 0.0 <= mid < 360.0:  # only wrapped or out-of-range input is touched
                mid %= 360.0
            out.append((i, j, sep, mid, float((dec[i] + dec[j]) / 2)))
    return out


def split_halves(ra, dec, size_arcsec: float = 6.4):
    """Half (0 or 1) of every pair. Pairs whose cutouts overlap stay in the same half.

    Two cutouts overlap when the midpoints are less than one cutout side apart in RA and in Dec. Such pairs,
    including A-B and A-C with a shared source, are joined into groups (connected components). The groups are
    dealt out in input order to the half with fewer pairs, so pairs without a neighbour alternate as before.
    The default side is 6.4 arcsec, which is 64 VIS pixels."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    from scipy.spatial import cKDTree

    ra, dec = np.asarray(ra, float), np.asarray(dec, float)
    n = len(ra)
    if not n:
        return np.zeros(0, int)
    r, d = np.radians(ra), np.radians(dec)
    xyz = np.stack([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)], axis=1)
    # 1.5 sides covers the diagonal of the square that I test next
    i, j = cKDTree(xyz).query_pairs(np.radians(1.5 * size_arcsec / 3600), output_type="ndarray").T
    dx = ((ra[j] - ra[i] + 180) % 360 - 180) * np.cos((d[i] + d[j]) / 2) * 3600
    dy = (dec[j] - dec[i]) * 3600
    near = (np.abs(dx) < size_arcsec) & (np.abs(dy) < size_arcsec)
    _, group = connected_components(coo_matrix((np.ones(near.sum()), (i[near], j[near])), (n, n)), directed=False)
    size = np.bincount(group)
    of_group, count = {}, [0, 0]
    for g in group:
        if g not in of_group:
            of_group[g] = int(count[1] < count[0])
            count[of_group[g]] += size[g]
    return np.array([of_group[g] for g in group])
