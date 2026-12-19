# Radio footprints: two open items checked

Checked 18 Dec 2026 against the paper pages. Follow-up to RADIO_FOOTPRINTS.md.
No data were downloaded.

## 1. Does LoTSS-DR2 cover EDF-North (RA 17h59m, Dec +66)?

Source: Shimwell et al. 2022, https://arxiv.org/abs/2202.11733
(HTML text read at https://arxiv.org/html/2202.11733, Section 2 and the
Figure 1 and 2 captions; also https://lofar-surveys.org/dr2_release.html).

- The paper gives centres and areas only, not RA/Dec edges:
  - 13h region (called RA-13): centre about 12h45m +44d30m, 4178 deg2,
    626 pointings.
  - 0h region (called RA-1): centre about 1h00m +28d00m, 1457 deg2,
    215 pointings.
- The edges are only shown in the coverage figures (Figure 1 and 2), which I
  could not read as text. So I cannot state the RA/Dec extent from the paper.
- Note: the text says median rms 74 uJy/beam (RA-13) and 106 uJy/beam
  (RA-1) in the Figure 2 caption. RADIO_FOOTPRINTS.md says 83 uJy/beam;
  this should be checked against the paper's own overall figure.
- Verdict from the paper text alone: unverified. The coverage file later settled it: EDF-N is probably outside DR2 (LOTSS_EDFN_CHECK.md), and probably inside DR3 (LOTSS_DR3_CHECK.md). The old remark "13h block ends near RA 17h30m"
  is from memory and is not supported by the paper text. Dec +66 is
  well above both centres, which makes coverage unlikely, but a box limit
  cannot be ruled out without the mosaic grid or the figure.
- To settle it: look at Figure 1 of the paper, or the DR2 mosaic list on
  https://lofar-surveys.org, for tiles near RA 269.7, Dec +66.

- EDF-North also has its own LOFAR deep field at 144 MHz (arXiv:2312.06247, inner 10 deg2 catalogue, public; see LOTSS_EDFN_CHECK.md), so LoTSS-DR2 is not the only LOFAR route there.
- EDF-Fornax has no released EMU tile nearby (about 6 to 7 deg away, tile half-width unverified; EMU_TILES_CHECK.md). arXiv:2511.22732 mentions EMU overlap with "Euclid Deep Field South"; which field it means is unchecked.

## 2. Declination limit of RACS-high

Source: https://arxiv.org/abs/2501.04978 (abstract).

- The abstract says the 1493 images cover the sky up to declination
  about +48 degrees. In plain terms: everything south of roughly Dec +48
  is imaged, nothing north of it.
- Both southern Euclid fields (Dec -28 and -48) are therefore inside the
  RACS-high sky. EDF-North (Dec +66) is outside.
- Verified: the +48 limit (from the abstract). Not verified: whether the
  image edge is the same as the catalogue edge, and the 36,000 deg2 area
  in RADIO_FOOTPRINTS.md (that is a rough estimate, not a quoted value; the
  abstract page gave no area).
- Whether individual tiles over Fornax and South are free of gaps was
  not tested.
