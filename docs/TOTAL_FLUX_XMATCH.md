# X-ray and radio cross-match of the flagged pairs (leak pretest)

31 Dec 2026. Part of issue 7.

These pairs are unreviewed. I have not looked at any of them by eye. A catalogue match is no detection of a ring, a merger or an AGN pair. The run is also incomplete: 43 of 55 positions were queried.

## What I queried

Positions: every pair with a logit above 2.2 in at least one of the four fixed-scoring runs (`flagged_new.csv` and `flagged_seed1.csv` to `flagged_seed3.csv` in `~/ih-runs/leak_pretest`). That gives 55 unique positions, at RA 37 to 54 and Dec -53 to -43. I went through them in order of the number of runs that flagged them, so all 5 pairs flagged in four runs, all 8 flagged in three and all 10 flagged in two are done. From the 32 flagged in one run, 20 are done.

Each position got a cone search of 30 arcsec radius in:

| Catalogue | Service | Table |
| --- | --- | --- |
| eRASS1 main | HEASARC TAP | `erass1main` |
| Chandra Source Catalog 2.2 | HEASARC TAP | `csc` |
| 5XMM-DR15 | HEASARC TAP | `xmmssc` |
| RACS-low DR1 | CASDA TAP | `AS110.racs_dr1_sources_galacticcut_v2021_08_v02` |
| RACS-mid | CASDA TAP | `AS110.racs_mid_sources_v01` |
| RACS-high | CASDA TAP | `AS110.racs_high_sources_v01` |

I also asked for the source counts of eRASS1 and the three RACS tables in a circle of 3 deg radius around RA 46, Dec -49, and for the Chandra and XMM pointings in a box around the positions. In total this was about 320 requests, with pauses in between. No images or catalogue files were downloaded.

This differs from the plan to use `xmatch_all.lookup_all`:

- VizieR did not answer. The CfA mirror sent a redirect to the same address again and again, and the CDS server showed a "Page unavailable" page. My first pass stopped after three errors per table.
- HEASARC now rejects `FORMAT=csv` ("Unsupported format: csv"), so `tap_lookup.py` as it stands gets no rows from HEASARC. I asked for the default VOTable instead, in a script outside the repo. `tap_lookup.py` has since been fixed to read the VOTable; the numbers here come from the script.

## Coverage

| Survey | At these positions |
| --- | --- |
| eRASS1 (German half) | covered (galactic longitude 253 to 272) |
| RACS-low, mid, high | inside the footprint |
| 5XMM-DR15 | pointed observations only. Of the 55 positions, 3 lie within 15 arcmin of an XMM pointing (numbers 4, 24 and 44 below). I did not check exposure maps. The rest I treat as not covered |
| Chandra Source Catalog | not covered: no Chandra observation is centred within 10 arcmin of any of the 55 positions. An empty answer here says nothing |
| VLASS | not covered (all positions are south of Dec -40) |
| LoTSS, LOFAR deep fields | not covered |
| EMU | not queried, coverage not checked |

## Results

Number of positions with at least one source inside the radius, next to the number expected by chance. The expected number follows `scripts/chance_counterparts.py` (N = n rho pi r^2) with n the positions answered and rho the density I counted: eRASS1 76.8, RACS-low 88.9, RACS-mid 103.9 and RACS-high 84.8 per deg2.

| Catalogue | n | 5 arcsec: found / chance | 10 arcsec | 15 arcsec | 30 arcsec |
| --- | --- | --- | --- | --- | --- |
| eRASS1 | 42 | 2 / 0.02 | 2 / 0.08 | 3 / 0.18 | 6 / 0.70 |
| RACS-low | 43 | 0 / 0.02 | 0 / 0.09 | 0 / 0.21 | 1 / 0.83 |
| RACS-mid | 43 | 0 / 0.03 | 0 / 0.11 | 0 / 0.24 | 0 / 0.97 |
| RACS-high | 43 | 0 / 0.02 | 0 / 0.09 | 0 / 0.20 | 1 / 0.80 |
| 5XMM-DR15 | 43 | 0 | 0 | 0 | 0 |
| Chandra Source Catalog | 42 | 0 | 0 | 0 | 0 |

No chance number is given for XMM and Chandra, because their source density is not uniform and nothing was found.

### eRASS1 sources within 30 arcsec

Numbers are my running numbers. Flux is 0.2 to 2.3 keV in erg/s/cm2. The position error is the catalogue's `ra_pos_err`.

| No. | Pair RA, Dec | Runs | eRASS1 source | Separation (arcsec) | Position error (arcsec) | Flux |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 54.25350, -52.00134 | 4 | 1eRASS J033701.1-520006 | 3.4 | 5.0 | 1.9e-13 |
| 6 | 40.28437, -51.45139 | 3 | 1eRASS J024108.5-512706 | 3.1 | 3.5 | 2.7e-14 |
| 35 | 47.11474, -44.32810 | 1 | 1eRASS J030826.4-441945 | 12.4 | 2.5 | 1.0e-13 |
| 17 | 50.17403, -53.26084 | 2 | 1eRASS J032040.6-531549 | 15.04 | 2.2 | 6.6e-14 |
| 13 | 51.26932, -47.92581 | 3 | 1eRASS J032503.4-475522 | 16.2 | 6.2 | 2.8e-14 |
| 4 | 53.12540, -50.40853 | 4 | 1eRASS J033227.0-502434 | 29.3 | 3.4 | 2.0e-14 |

Only numbers 3 and 6 are matches in a useful sense: the separation is about the size of the position error. The others are several times their position error away and I count them as neighbours, not counterparts.

Two matches where 0.02 are expected is more than chance, on very small numbers. It does not say what the X-ray source is. It could be a foreground star, a galaxy cluster or an AGN next to the pair, and eRASS1 cannot separate the two components of a pair. What I checked afterwards is in the follow-up below.

### Radio

No radio match. The only radio source within 30 arcsec is at number 20 (39.37013, -52.56548, flagged in 2 runs): RACS-low DR1 J023725.6-523351 at 29.6 arcsec (1.6 mJy) and RACS-high1 J023725-52335 at 29.5 arcsec (1.2 mJy). This is too far away to belong to the pair, and about one such neighbour is expected by chance.

A missing counterpart says nothing about a pair and must not lower its rank (`docs/XRAY_RADIO.md`).

## Follow-up of numbers 3 and 6

31 Dec 2026. 15 small queries to HEASARC, IRSA, NED and SIMBAD, no downloads. The result: number 3 is an extended X-ray source without a confirmed identification, and number 6 is a weak point-like source without one. Neither is explained.

| | Number 3 | Number 6 |
| --- | --- | --- |
| eRASS1 source | 1eRASS J033701.1-520006 | 1eRASS J024108.5-512706 |
| Extent (arcsec), extent likelihood | 19.0 +- 5.0, 12.8 | 0, 0 (point-like) |
| Detection likelihood, counts (0.2 to 2.3 keV) | 61, 61 | 8.7, 6 |
| Gaia DR3 within 20 arcsec of the pair | none | none |
| Nearest AllWISE source: distance to X-ray position, W1, W1-W2 | J033701.43-520008.0: 3.0 arcsec, 15.80, 0.50 | J024108.75-512703.1: 3.9 arcsec, 16.24, 0.02 |

- **Number 3.** The eRASS1 catalogue measures it as extended. A galaxy cluster or group is the obvious reading, but that is my inference. NED lists no cluster and no redshift within 90 arcsec. Other AllWISE sources lie 13 and 15 arcsec from the X-ray position, so the infrared counterpart is not unique.
- **Number 6.** It rests on about 6 counts. The extent of 0 does not rule out a faint extended source. NED lists no cluster and no redshift within 90 arcsec.
- **Stars.** Gaia shows no star at either position, so I see no sign of a bright foreground star. A wider Gaia search around number 3 (1 arcmin) does return stars, the nearest about 34 arcsec from the pair.
- **AGN.** Neither AllWISE source reaches W1-W2 of 0.8, a common AGN colour cut. That does not rule out an AGN.

Still unknown:

- Whether number 3 is in the eRASS1 cluster catalogue. I found no table for it on HEASARC, and VizieR had not answered earlier that day.
- The published optical counterparts of the eRASS1 sources, for the same reason.
- Whether the X-rays have anything to do with the pairs, and the redshifts of the pairs.

In 8 further queries I found that VizieR holds the eRASS1 cluster catalogue (`J/A+A/685/A106/emain`) and its optical properties (`J/A+A/688/A210`), but its TAP service timed out on both tries, so I still do not know whether number 3 or 6 is listed there. The SIMBAD mirror at CfA shows no cluster within 1.5 arcmin of either source, only the star HD 16931, 43 arcsec from number 6 and far outside its position error; this says little, because SIMBAD has only 2 objects with an eRASS1 name between RA 50 and 58 and Dec -55 and -49.

## What is missing

Two single answers failed: Chandra Source Catalog for number 22 (broken connection, the position has no Chandra coverage anyway) and eRASS1 for number 42.

These 12 positions were not queried in any catalogue. All were flagged in one run only. The queries were stopped because the fan of my computer turned.

| No. | RA | Dec |
| --- | --- | --- |
| 44 | 53.83699 | -49.75521 |
| 45 | 47.20769 | -43.43787 |
| 46 | 48.68875 | -45.72818 |
| 47 | 48.01125 | -45.75517 |
| 48 | 41.59011 | -45.74962 |
| 49 | 47.19218 | -44.36853 |
| 50 | 48.76954 | -45.64853 |
| 51 | 46.87153 | -43.74975 |
| 52 | 42.90233 | -52.57286 |
| 53 | 47.37020 | -44.44734 |
| 54 | 46.96597 | -44.46309 |
| 55 | 47.73192 | -45.33458 |
