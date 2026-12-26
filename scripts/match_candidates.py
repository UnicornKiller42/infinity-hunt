"""Look for X-ray and radio sources in the gap of every candidate with two cores.

Usage: python scripts/match_candidates.py TILE.fits candidates.csv [--out matched.csv]

candidates.csv is the output of scan_acs.py, where core1_x to core2_y are pixels of TILE.fits. The output of
scan_pairs.py is refused, because its core positions are pixels of a 64 px cutout. Only the two COSMOS
tables are asked. A candidate outside COSMOS gets "not covered" instead of a count.
"""
import argparse
import csv

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

from infinity_hunt.catalogues import cone
from infinity_hunt.crossmatch import gap_sources
from infinity_hunt.vizier import field_of


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tile")
    ap.add_argument("candidates")
    ap.add_argument("--out", default="matched.csv")
    a = ap.parse_args()

    reader = csv.DictReader(open(a.candidates))
    missing = {"x", "y", "core1_x", "core1_y", "core2_x", "core2_y"} - set(reader.fieldnames or [])
    if missing:
        raise SystemExit(f"{a.candidates} lacks the columns {', '.join(sorted(missing))}. I need the output of "
                         "scan_acs.py, where core positions are tile pixels. In scan_pairs.py output they are "
                         "cutout pixels, so for those rows use infinity_hunt.xmatch_all.lookup_all(ra, dec, radius).")
    rows = [r for r in reader if r["core1_x"]]

    hdr = fits.getheader(a.tile)
    wcs = WCS(hdr)
    sky, covered = [], []
    for r in rows:
        p = [(float(r["core1_x"]), float(r["core1_y"])), (float(r["core2_x"]), float(r["core2_y"]))]
        s = [tuple(map(float, wcs.pixel_to_world_values(*q))) for q in p]
        sky.append(s)
        covered.append(field_of(*s[0]) == "cosmos")

    cats = {}
    if any(covered):
        ny, nx = hdr["NAXIS2"], hdr["NAXIS1"]
        ra0, dec0 = wcs.pixel_to_world_values(nx / 2, ny / 2)
        radius = float(np.hypot(nx, ny) / 2 * abs(hdr.get("CD2_2", hdr.get("CDELT2", 3e-4 / 10))) * 3600) * 1.05
        cats = {"xray": cone("cosmos_chandra_2016", float(ra0), float(dec0), radius),
                "radio": cone("cosmos_vla3ghz", float(ra0), float(dec0), radius)}
        print({k: len(v["ra"]) for k, v in cats.items()}, "sources within %.0f arcsec of the tile centre" % radius)

    out, n_hit = [], {"xray": 0, "radio": 0}
    for r, s, inside in zip(rows, sky, covered):
        counts = {"xray": "not covered", "radio": "not covered"}
        if inside:
            for k, c in cats.items():
                counts[k] = len(gap_sources(s[0], s[1], c["ra"], c["dec"]))
                n_hit[k] += bool(counts[k])
        out.append({**r, "xray_in_gap": counts["xray"], "radio_in_gap": counts["radio"]})
    print(len(rows), "candidates with two cores;", len(rows) - sum(covered), "outside COSMOS, X-ray and radio not covered")
    if any(covered):
        print("of the", sum(covered), "inside COSMOS, with an X-ray source in the gap:", n_hit["xray"],
              "radio:", n_hit["radio"])
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]) if out else [])
        if out:
            w.writeheader(), w.writerows(out)


if __name__ == "__main__":
    main()
