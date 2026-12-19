# DR1 deep-field area and depth

Written 2026-12-18 from the DR1 overview (arXiv:2611.16510) and the DR1 MER paper (arXiv:2611.17832), read as PDF text. (my arithmetic) marks my own sums; UNVERIFIED marks what I could not confirm.

## Area (overview, Table 3, "Area [deg2]")

- EDFs combined: 77.0 (IE frames) and 76.8 (YE, JE, HE); abstract: "Euclid Deep Fields (77 deg2)" and EWS "1975 deg2". EWS row: 2092.2 (IE) and 1975.4 (NIR).
- EDF-N 24.3 (IE), 19.8 (NIR); EDF-F 13.1 and 13.0; EDF-S 27.8 and 23.2. Footnote a: "the deep area with maximum overlap". The row "Total" gives 65.2 (IE) and 56.0 (NIR), which is lower than 77.0 (see the update "why 65.2 and 77.0 differ" below). The 53 and 63 deg2 figures from earlier notes are not in these two papers (MER Sect. 1 says "approximately 63 deg2" for the EDS).

## Visits and depth

- Overview Sect. 2.3: EDF-N, EDF-S and EDF-F were "visited 11, 10, and 2 times", each pass "having the same depth as a single EWS field". MER Sect. 7.2 repeats 10, 2 and 11 (S, F, N). The overview also says the EDS "gained considerable depth since their first release in Q1", where Q1 had single Wide depth (Q1 overview, as noted in FAINT_END.md). So DR1 is deeper than Q1 in N and S, and little in F.
- IE exposure time per field, MER Table 5 (column "exposure time IE", unit not printed, I read it as seconds): EWS 2274.0, EDF-N 20827.7, EDF-S 20265.2, EDF-F 4018.7. Ratios to EWS are 9.2, 8.9 and 1.8. With depth gain = 1.25 log10(ratio) (my arithmetic, background-limited assumption) that is about 1.2, 1.2 and 0.3 mag over Wide. The same table lists COSMOS at 51853.2 and CDFS at 45847.4.
- VIS 5-sigma depth in AB: neither paper prints a number for the EDFs or the Wide survey in the text I read. MER Sect. 3.5 only defines it (2 arcsec apertures, median of empty apertures) and shows it as a plot (Fig. 9, EDF-N patch 64). UNVERIFIED: I have no per-field figure. The 26.2 median Wide point-source depth in FAINT_END.md is not repeated here.
- ESA page euclid.esac.esa.int/dr/dr1 is a bare directory index (dpdd, expsup, expsup.old) with no numbers. The explanatory supplement sits below it and I did not read it.

## MER deep mode

MER Sect. 2.1.1 and Table 4: the EDFs, COSMOS and CDFS get "MER Deep + Wide", with a separate Deep tiling (tile IDs start 101, Wide 102; 17 arcmin tiles in a 15 arcmin grid). The paper has no statement of a deep-mode depth in magnitudes, only the exposure times above. EDF-F "contains both Deep and Wide tiling data".

## Update: why 65.2 and 77.0 differ (18 Dec)

In the DR1 overview (arXiv:2611.16510, Table 3) the EDFs row gives 77.0 deg² (IE). The three field rows (24.3, 13.1, 27.8) and the Total row (65.2 IE) carry footnote (a), "deep area with maximum overlap". So both numbers describe the same data under two area definitions (read from the table). My reading, not stated in the paper: 77.0 is the full footprint and 65.2 is the maximum-depth core, with the shallower border making up the 11.8 deg² gap. Not checked beyond the table.

## Update: VIS depth (18 Dec)

Neither the DR1 overview (arXiv:2611.16510) nor the MER paper (arXiv:2611.17832) prints a numeric I_E 5σ depth for Wide or the deep fields. MER Sect. 3.5 defines depth from empty 2″ apertures, and Fig. 9 only shows it as a plot (EDF-N patch 64, roughly 24.5 to 25.5 from the tick labels). The overview says each deep pass has the same depth as one Wide field. My gain of about 1.2 mag (EDF-N, EDF-S) and 0.3 mag (EDF-F) comes from the exposure ratios and stays an estimate. The VIS DR1 paper and the ESA explanatory supplement are unread and are the likely place for a real number.

The DR1 VIS paper (arXiv:2611.15890) also prints no I_E 5σ depth for Wide or the deep fields. Its only depth content is Fig. 12 (limiting magnitude against exposure time in the EUDF, empty 0.5″ apertures), with tick labels only. The ESA explanatory supplement was read only as a table of contents. A value of about 26.2 for Wide point sources appears in Q1 papers (arXiv:2502.09802), but I saw it only in search snippets, so it stays unverified.
