# X-ray and radio cross-match of the flagged pairs (leak pretest)

31 Dec 2026. Part of issue 7.

These pairs are unreviewed. I have not looked at any of them by eye. A catalogue match is no detection of a ring, a merger or an AGN pair. All 55 positions were queried in all six catalogues.

## What I queried

Positions: every pair with a logit above 2.2 in at least one of the four fixed-scoring runs (`flagged_new.csv` and `flagged_seed1.csv` to `flagged_seed3.csv` in `~/ih-runs/leak_pretest`). That gives 55 unique positions, at RA 37 to 54 and Dec -53 to -43. I went through them in order of the number of runs that flagged them, so all 5 pairs flagged in four runs, all 8 flagged in three and all 10 flagged in two are done. The 32 flagged in one run are done too.

Each position got a cone search of 30 arcsec radius in:

| Catalogue | Service | Table |
| --- | --- | --- |
| eRASS1 main | HEASARC TAP | `erass1main` |
| Chandra Source Catalog 2.2 | HEASARC TAP | `csc` |
| 5XMM-DR15 | HEASARC TAP | `xmmssc` |
| RACS-low DR1 | CASDA TAP | `AS110.racs_dr1_sources_galacticcut_v2021_08_v02` |
| RACS-mid | CASDA TAP | `AS110.racs_mid_sources_v01` |
| RACS-high | CASDA TAP | `AS110.racs_high_sources_v01` |

I also asked for the source counts of eRASS1 and the three RACS tables in a circle of 3 deg radius around RA 46, Dec -49, and for the Chandra and XMM pointings in a box around the positions. In total this was about 400 requests, with pauses in between. No images or catalogue files were downloaded.

This differs from the plan to use `xmatch_all.lookup_all`:

- VizieR did not answer. The CfA mirror sent a redirect to the same address again and again, and the CDS server showed a "Page unavailable" page. My first pass stopped after three errors per table.
- HEASARC now rejects `FORMAT=csv` ("Unsupported format: csv"), so `tap_lookup.py` as it stands gets no rows from HEASARC. I asked for the default VOTable instead, in a script outside the repo. `tap_lookup.py` has since been fixed to read the VOTable; the numbers here come from the script.

## Coverage

| Survey | At these positions |
| --- | --- |
| eRASS1 (German half) | covered (galactic longitude 252 to 272) |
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
| eRASS1 | 55 | 3 / 0.03 | 3 / 0.10 | 4 / 0.23 | 8 / 0.92 |
| RACS-low | 55 | 0 / 0.03 | 0 / 0.12 | 0 / 0.27 | 1 / 1.07 |
| RACS-mid | 55 | 0 / 0.03 | 0 / 0.14 | 0 / 0.31 | 0 / 1.25 |
| RACS-high | 55 | 0 / 0.03 | 0 / 0.11 | 0 / 0.25 | 1 / 1.02 |
| 5XMM-DR15 | 55 | 0 | 0 | 0 | 0 |
| Chandra Source Catalog | 55 | 0 | 0 | 0 | 0 |

No chance number is given for XMM and Chandra, because their source density is not uniform and nothing was found.

### eRASS1 sources within 30 arcsec

Numbers are my running numbers. Flux is 0.2 to 2.3 keV in erg/s/cm2. The position error is the catalogue's `ra_pos_err`.

| No. | Pair RA, Dec | Runs | eRASS1 source | Separation (arcsec) | Position error (arcsec) | Flux |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 54.25350, -52.00134 | 4 | 1eRASS J033701.1-520006 | 3.4 | 5.0 | 1.9e-13 |
| 6 | 40.28437, -51.45139 | 3 | 1eRASS J024108.5-512706 | 3.1 | 3.5 | 2.7e-14 |
| 51 | 46.87153, -43.74975 | 1 | 1eRASS J030729.3-434458 | 1.8 | 4.3 | 3.0e-14 |
| 35 | 47.11474, -44.32810 | 1 | 1eRASS J030826.4-441945 | 12.4 | 2.5 | 1.0e-13 |
| 17 | 50.17403, -53.26084 | 2 | 1eRASS J032040.6-531549 | 15.04 | 2.2 | 6.6e-14 |
| 13 | 51.26932, -47.92581 | 3 | 1eRASS J032503.4-475522 | 16.2 | 6.2 | 2.8e-14 |
| 48 | 41.59011, -45.74962 | 1 | 1eRASS J024623.0-454443 | 21.0 | 9.3 | 1.3e-13 |
| 4 | 53.12540, -50.40853 | 4 | 1eRASS J033227.0-502434 | 29.3 | 3.4 | 2.0e-14 |

Only numbers 3, 6 and 51 are matches in a useful sense: the separation is at most about the size of the position error. The others are more than twice their position error away and I count them as neighbours, not counterparts.

Three matches within 5 arcsec where 0.03 are expected is more than chance, on very small numbers. It does not say what the X-ray source is. It could be a foreground star, a galaxy cluster or an AGN next to the pair, and eRASS1 cannot separate the two components of a pair. What I checked afterwards for these three is in the follow-up below.

### Radio

No radio match. The only radio source within 30 arcsec is at number 20 (39.37013, -52.56548, flagged in 2 runs): RACS-low DR1 J023725.6-523351 at 29.6 arcsec (1.6 mJy) and RACS-high1 J023725-52335 at 29.5 arcsec (1.2 mJy). This is too far away to belong to the pair, and about one such neighbour per RACS table is expected by chance.

A missing counterpart says nothing about a pair and must not lower its rank (`docs/XRAY_RADIO.md`).

## Follow-up of numbers 3, 6 and 51

31 Dec 2026. 15 small queries to HEASARC, IRSA, NED and SIMBAD, no downloads. The result: number 3 is an extended X-ray source without a confirmed identification, and number 6 is a weak point-like source without one. Neither is explained. I followed up number 51 later, with 6 more small queries: it is a weak point-like source as well, and it is not explained either.

| | Number 3 | Number 6 | Number 51 |
| --- | --- | --- | --- |
| eRASS1 source | 1eRASS J033701.1-520006 | 1eRASS J024108.5-512706 | 1eRASS J030729.3-434458 |
| Extent (arcsec), extent likelihood | 19.0 +- 5.0, 12.8 | 0, 0 (point-like) | 0, 0 (point-like) |
| Detection likelihood, counts (0.2 to 2.3 keV) | 61, 61 | 8.7, 6 | 8.9, 7 |
| Gaia DR3 within 20 arcsec of the pair | none | none | one star, 14 arcsec (G 15.2) |
| Nearest AllWISE source: distance to X-ray position, W1, W1-W2 | J033701.43-520008.0: 3.0 arcsec, 15.80, 0.50 | J024108.75-512703.1: 3.9 arcsec, 16.24, 0.02 | J030729.16-434500.2: 2.6 arcsec, 16.11, 0.54 |

- **Number 3.** The eRASS1 catalogue measures it as extended. A galaxy cluster or group is the obvious reading, but that is my inference. NED lists no cluster and no redshift within 90 arcsec. Other AllWISE sources lie 13 and 15 arcsec from the X-ray position, so the infrared counterpart is not unique.
- **Number 6.** It rests on about 6 counts. The extent of 0 does not rule out a faint extended source. NED lists no cluster and no redshift within 90 arcsec.
- **Number 51.** It rests on about 7 counts, so the extent of 0 says little. The nearest AllWISE source lies 1.2 arcsec from the pair position, so it may be the light of the pair itself, but I have not checked that on an image. NED shows no cluster name and no redshift within 90 arcsec (the first query failed on a wrong column name, the second answered). The SIMBAD mirror at CfA returns no object within 90 arcsec.
- **Stars.** Gaia shows no star at any of the three positions, so I see no sign of a bright foreground star on the pair. A wider Gaia search around number 3 (1 arcmin) does return stars, the nearest about 34 arcsec from the pair. Near number 51 there is a star with a clear proper motion (26 mas/yr) and parallax (0.45 mas), 12 arcsec from the X-ray position. That is almost three times the position error of 4.3 arcsec, so I do not count it as the counterpart, though I cannot rule it out.
- **AGN.** None of the three AllWISE sources reaches W1-W2 of 0.8, a common AGN colour cut. That does not rule out an AGN.

Still unknown:

- Whether number 3 is in the eRASS1 cluster catalogue. I found no table for it on HEASARC, and VizieR had not answered earlier that day.
- The published optical counterparts of the eRASS1 sources, for the same reason.
- Whether the X-rays have anything to do with the pairs, and the redshifts of the pairs.

In 8 further queries I found that VizieR holds the eRASS1 cluster catalogue (`J/A+A/685/A106/emain`) and its optical properties (`J/A+A/688/A210`), but its TAP service timed out on both tries, so I still do not know whether number 3 or 6 is listed there. The SIMBAD mirror at CfA shows no cluster within 1.5 arcmin of either source, only the star HD 16931, 43 arcsec from number 6 and far outside its position error; this says little, because SIMBAD has only 2 objects with an eRASS1 name between RA 50 and 58 and Dec -55 and -49.

A later try on 31 Dec for number 3, with small queries only:

- **eRASS1 cluster catalogue.** It failed again. The CDS VizieR server answered with its "Page unavailable" page (on the second try with HTTP 404), the CfA mirror redirected to the same address, the TAP service at CDS and the mirrors `vizier.nao.ac.jp` and `vizier.iucaa.in` gave no answer. I found no eRASS1 cluster table on HEASARC.
- **Other cluster catalogues.** On HEASARC I searched a box of about 0.5 deg to each side of number 3 (RA 53.44 to 55.07, Dec -52.50 to -51.50) in `sptszgalcl` (SPT-SZ), `actszclust` (ACT DR5), `planckeszc` (Planck early SZ) and `mcxc` (a compilation of older X-ray clusters). All four queries answered with no row.

So none of these four lists a cluster near number 3. This does not rule out a cluster or group. I did not check the footprints or masks of these catalogues, and as far as I know the SZ surveys mainly find massive clusters. Whether the eRASS1 cluster catalogue lists number 3 is still unknown.

## What is missing

No position and no catalogue answer is missing. The queries were stopped once after number 43 because the fan of my computer turned, and I ran numbers 44 to 55 later. Three single requests failed at first and were answered when I sent them again: Chandra Source Catalog for number 22, eRASS1 for number 42 and 5XMM-DR15 for number 48.

What has not been done: a look at any pair by eye, and the checks listed as unknown above.
