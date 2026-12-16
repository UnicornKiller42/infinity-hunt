import re
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

from infinity_hunt.fastcut import fast_cutouts


def _fits_bytes(tmp_path):
    rng = np.random.default_rng(0)
    img = rng.normal(0, 1, (300, 400)).astype(np.float32)
    w = WCS(naxis=2)
    w.wcs.ctype = ["RA---TAN", "DEC--TAN"]
    w.wcs.crval = [10.0, 20.0]
    w.wcs.crpix = [200, 150]
    w.wcs.cdelt = [-0.1 / 3600, 0.1 / 3600]
    path = tmp_path / "t.fits"
    fits.PrimaryHDU(img, header=w.to_header()).writeto(path)
    return img, path.read_bytes()


def _serve(blob):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            m = re.match(r"bytes=(\d+)-(\d+)", self.headers["Range"])
            a, b = int(m[1]), min(int(m[2]), len(blob) - 1)
            self.send_response(206)
            self.send_header("Content-Length", str(b - a + 1))
            self.end_headers()
            self.wfile.write(blob[a : b + 1])

    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def test_fast_cutouts_match_the_array_and_skip_edges(tmp_path):
    img, blob = _fits_bytes(tmp_path)
    srv = _serve(blob)
    try:
        url = f"http://127.0.0.1:{srv.server_port}/t.fits"
        out = fast_cutouts(url, [(10.0, 20.0), (10.0 + 0.0009, 20.0), (10.5, 20.0)], size_px=32, workers=4)
    finally:
        srv.shutdown()
    assert out[2] is None  # far outside
    for data, _ in out[:2]:
        assert data.shape == (32, 32)
    # the first position is the reference pixel (200, 150) one-based, so index (199, 149) zero-based
    assert np.array_equal(out[0][0], img[149 - 16 : 149 + 16, 199 - 16 : 199 + 16])
