"""fastcut.read_header on a header block built in memory, with a fake HTTP client (offline)."""
import pathlib

import pytest
from astropy.io import fits

SRC = str(pathlib.Path(__file__).resolve().parents[1] / "src")


@pytest.fixture
def fastcut(monkeypatch):
    """The module, imported with src on the path only for the duration of the test."""
    monkeypatch.syspath_prepend(SRC)
    from infinity_hunt import fastcut as mod
    return mod


class Resp:
    def __init__(self, content, status=200):
        self.content = content
        self.status = status

    def raise_for_status(self):
        if self.status >= 400:
            raise RuntimeError(self.status)


class FakeHttp:
    def __init__(self, content, status=200):
        self.resp = Resp(content, status)
        self.calls = []

    def get(self, url, headers=None, timeout=None):
        self.calls.append((url, headers))
        return self.resp


def header_bytes(extra_cards=0):
    h = fits.Header()
    h["SIMPLE"] = True
    h["BITPIX"] = -32
    h["NAXIS"] = 2
    h["NAXIS1"] = 100
    h["NAXIS2"] = 50
    for i in range(extra_cards):
        h[f"KEY{i}"] = i
    return h.tostring(padding=True).encode("ascii")  # padded to a multiple of 2880 bytes


def test_reads_values_and_offset_for_one_block(fastcut):
    raw = header_bytes()
    assert len(raw) == 2880
    s = FakeHttp(raw + b"\x00" * 1000)  # image bytes follow the header
    header, offset = fastcut.read_header("http://x/t.fits", s)
    assert (header["BITPIX"], header["NAXIS1"], header["NAXIS2"]) == (-32, 100, 50)
    assert offset == 2880


def test_offset_for_two_blocks(fastcut):
    raw = header_bytes(extra_cards=40)  # 5 + 40 + END = 46 cards > 36, so two blocks
    assert len(raw) == 5760
    header, offset = fastcut.read_header("http://x/t.fits", FakeHttp(raw))
    assert offset == 5760
    assert header["KEY39"] == 39


def test_offset_when_end_is_the_last_card_of_a_block(fastcut):
    raw = header_bytes(extra_cards=30)  # 5 + 30 + END = 36 cards, END is the last card of block one
    assert len(raw) == 2880
    _, offset = fastcut.read_header("http://x/t.fits", FakeHttp(raw + b"\x01" * 100))
    assert offset == 2880


def test_requests_the_header_range(fastcut):
    s = FakeHttp(header_bytes())
    fastcut.read_header("http://x/t.fits", s)
    url, headers = s.calls[0]
    assert url == "http://x/t.fits"
    assert headers["Range"] == f"bytes=0-{fastcut.HEADER_CHUNK - 1}"


def test_http_error_is_raised(fastcut):
    with pytest.raises(RuntimeError):
        fastcut.read_header("http://x", FakeHttp(b"", status=503))


def test_header_without_end_card_raises(fastcut):
    raw = b"".join(f"{'COMMENT':<80}".encode() for _ in range(36))
    # read_header finds END with next() and no default, so a header without END raises StopIteration
    with pytest.raises(StopIteration):
        fastcut.read_header("http://x", FakeHttp(raw))
