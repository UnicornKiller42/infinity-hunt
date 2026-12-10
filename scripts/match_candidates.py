"""Look for X-ray and radio sources in the gap of every candidate with two cores.

Usage: python scripts/match_candidates.py TILE.fits candidates.csv [--out matched.csv]
"""
import argparse
import csv

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

from infinity_hunt.catalogues import cone
from infinity_hunt.crossmatch import gap_sources


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tile")
    ap.add_argument("candidates")
    ap.add_argument("--out", default="matched.csv")
    a = ap.parse_args()

    hdr = fits.getheader(a.tile)
    wcs = WCS(hdr)
    ny, nx = hdr["NAXIS2"], hdr["NAXIS1"]
    ra0, dec0 = wcs.pixel_to_world_values(nx / 2, ny / 2)
    radius = float(np.hypot(nx, ny) / 2 * abs(hdr.get("CD2_2", hdr.get("CDELT2", 3e-4 / 10))) * 3600) * 1.05
    cats = {"xray": cone("cosmos_chandra_2016", float(ra0), float(dec0), radius),
            "radio": cone("cosmos_vla3ghz", float(ra0), float(dec0), radius)}
    print({k: len(v["ra"]) for k, v in cats.items()}, "sources within %.0f arcsec of the tile centre" % radius)

    rows = [r for r in csv.DictReader(open(a.candidates)) if r["core1_x"]]
    out, n_hit = [], {"xray": 0, "radio": 0}
    for r in rows:
        p = [(float(r["core1_x"]), float(r["core1_y"])), (float(r["core2_x"]), float(r["core2_y"]))]
        s = [tuple(map(float, wcs.pixel_to_world_values(*q))) for q in p]
        found = {k: gap_sources(s[0], s[1], c["ra"], c["dec"]) for k, c in cats.items()}
        for k in found:
            n_hit[k] += bool(found[k])
        out.append({**r, "xray_in_gap": len(found["xray"]), "radio_in_gap": len(found["radio"])})
    print(len(rows), "candidates with two cores; with an X-ray source in the gap:", n_hit["xray"],
          "radio:", n_hit["radio"])
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]) if out else [])
        if out:
            w.writeheader(), w.writerows(out)


if __name__ == "__main__":
    main()
