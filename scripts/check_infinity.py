"""Cut out the Infinity galaxy from COSMOS-Web and save it, to see what the detector gets as input.

The position is from van Dokkum et al. 2025 (arXiv:2506.15618): 10h00m14.189s +2d13m11.67s.
Usage: python scripts/check_infinity.py [--band f150w] [--size 200] [--out infinity.npy] [--tile A2]
A 200 px cutout takes about 45 s over the network.
"""
import argparse

import numpy as np

from infinity_hunt.cutouts import COSMOS_WEB_TILES, cosmos_web_url, cutouts_from_tile

RA, DEC = 150.059121, 2.219908


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--band", default="f150w")
    ap.add_argument("--size", type=int, default=200)
    ap.add_argument("--out", default="infinity.npy")
    ap.add_argument("--tile", default="A2", help="A2 holds the galaxy, pass 'all' to search every tile")
    a = ap.parse_args()
    for tile in (COSMOS_WEB_TILES if a.tile == "all" else [a.tile]):
        res = cutouts_from_tile(cosmos_web_url(a.band, tile), [(RA, DEC)], a.size, remote=True)[0]
        if res is not None:
            data, _ = res
            print("tile", tile, data.shape, "finite share %.2f" % np.isfinite(data).mean())
            np.save(a.out, data)
            return
    print("no tile covers the position")


if __name__ == "__main__":
    main()
