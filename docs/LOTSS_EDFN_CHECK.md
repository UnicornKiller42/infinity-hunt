# LoTSS and EDF-North (RA 269.7, Dec +66): check of 18 Dec 2026

Closes open item 1 in RADIO_OPEN_ITEMS.md. Only text pages and one 60 kB
coverage file were read; no images or mosaics were downloaded.

## DR2: probably not covered

- DR2 release page, https://lofar-surveys.org/dr2_release.html: it lists 799
  mosaics with centre RA/Dec. Centres at Dec +60 and above reach only
  RA 259.5 (P259+68, centre 259.491, +67.765). No mosaic is centred
  between RA 260 and 270 above Dec +60.
- The nearest centre to EDF-N is P259+68, 4.4 degrees away. The next ones are
  P254+65 (6.4 deg) and P252+68 (6.9 deg).
- DR2 coverage file (MOC), https://lofar-surveys.org/public/DR2/catalogues/dr2-moc.moc:
  I decoded it by hand (no extra software). The point RA 259.5, Dec +67.8 is
  inside; RA 269.7, Dec +66 is not. The closest covered cell centre I found
  was about 2.5 deg away. This is my own quick decoding, so treat it as
  likely, not certain.
- Verdict: EDF-N is outside DR2, with the edge about 10 degrees of RA
  (about 4 deg on the sky) to the west.

## DR3: checked later, see LOTSS_DR3_CHECK.md (probably inside)

- Release page, https://lofar-surveys.org/dr3.html: says 120-168 MHz images
  cover 88% of the northern sky, 13.7 million sources, paper Shimwell et al.
  2026. The page gives no RA/Dec limits and no mention of EDF-N.
- 88% of the northern sky makes coverage plausible at Dec +66. At the time of this note I
  had not read a DR3 mosaic list or coverage file; LOTSS_DR3_CHECK.md then did, and found
  EDF-N probably inside (coverage files only, not a pixel-level check).
- Best source to settle it: the DR3 mosaic table and HiPS viewer on
  the DR3 page, or the DR3 paper's coverage figure. Check P269+66 or the
  nearest tile there.

## Note

The earlier remark that the 13h block ends near RA 17h30m is not what the
tile list shows at Dec +66: the DR2 edge there is near RA 17h20m (about 260 deg).

## Update: dedicated LOFAR deep field (19 Dec)

EDF-North has its own LOFAR deep field: 144 MHz, 72 h, 6″ resolution, central rms about 32 µJy/beam over the inner 10 deg² (arXiv:2312.06247, and lofar-surveys.org/deepfields_public_edfn.html). I first had this from search summaries; the last paragraph of this section is checked against the paper and the survey page. A source like the Infinity galaxy (about 23 mJy at 144 MHz) would be a very strong detection there, by my arithmetic. The roughly 400 h data (expected rms about 12 µJy) is not shown as released.

Other coverage, partly from memory: a GMRT 610 MHz map over 1.94 deg² (arXiv:2411.03869, 5σ about 28 µJy, abstract read only), and VLASS at roughly 5 to 8σ for such a source (marginal to detected, my estimate). NVSS, WENSS and FIRST would not see it. I found no VLA, e-MERLIN or Apertif campaign in two searches. Every detection figure here is my estimate, not a published result.

Checked against the paper and the survey page: about 70 h over 9 nights, central rms 32 µJy/beam (36 before the flux-scale fix, about 45 at 1.8 deg from the centre), 6″ resolution. The catalogue covers a circle of radius 1.784 deg (the inner 10 deg²) around RA 269.73, Dec +66.02, and the image is about 9 × 9 deg². Images and catalogues (v3.1 and v4.1) are public on the survey page. The paper describes the Euclid field as 20 deg² at the same centre, so the 10 deg² catalogue does not cover the whole deep core (my inference). The wider image has higher noise. The paper gives no median rms for this field.
