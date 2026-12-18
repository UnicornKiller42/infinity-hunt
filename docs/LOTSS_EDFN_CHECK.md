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

## DR3: not checked at the position

- Release page, https://lofar-surveys.org/dr3.html: says 120-168 MHz images
  cover 88% of the northern sky, 13.7 million sources, paper Shimwell et al.
  2026. The page gives no RA/Dec limits and no mention of EDF-N.
- 88% of the northern sky makes coverage plausible at Dec +66, but this is
  UNVERIFIED. I did not find or read a DR3 mosaic list or coverage file.
- Best source to settle it: the DR3 mosaic table and HiPS viewer on
  the DR3 page, or the DR3 paper's coverage figure. Check P269+66 or the
  nearest tile there.

## Note

The earlier remark that the 13h block ends near RA 17h30m is not what the
tile list shows at Dec +66: the DR2 edge there is near RA 17h20m (about 260 deg).
