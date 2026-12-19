# X-ray luminosity check: Infinity galaxy vs Cosmic Owl

Read on 2026-12-18 from the arXiv HTML pages (2506.15618, 2506.15619, 2506.10058). Arithmetic is mine unless marked.

## What each number is

| | Infinity galaxy (paper II, 2506.15619) | Cosmic Owl (Li et al., 2506.10058) |
|---|---|---|
| Quoted | L_X about 1.5e43 erg/s | f = 9.33e-15 erg/s/cm2, L = 6.74e43 erg/s |
| Band | Paper II does not say. Paper I (2506.15618) says rest-frame 2-10 keV | 0.5-10 keV, no frame stated |
| Frame | Rest-frame (paper I) | Not stated; it matches 4 pi d_L^2 f (observed band, my check: 7.4e43 with my d_L) |
| Spectrum | Gamma = 1.8 power law (paper I) | Not stated |
| Absorption | None stated | None stated |
| Data | Chandra COSMOS, 162 ks after the correction | Chandra COSMOS Legacy, cid_1139, 182.6 ks |

Paper II only says that paper I used 16 ks instead of 162 ks, and gives 1.5e43 in the text. It does not restate band or flux. That the 1.5e43 is the paper I rest-frame 2-10 keV value rescaled is my inference, not stated.

## Same footing (rest-frame 2-10 keV, Gamma = 1.8, z = 1.14, no absorption correction)

- Owl: 0.5-10 keV flux to rest 2-10 keV gives about 3.7e43 (my arithmetic, assumes Gamma = 1.8, which the Owl paper does not give).
- Infinity: paper I flux 4.1e-14 (0.5-7 keV, 16 ks) divided by 10 for the exposure fix is about 4e-15 (UNVERIFIED, the fixed flux is not printed). That gives about 1.9e43 in rest 2-10 keV, close to the printed 1.5e43.
- So the two differ by a factor of about 2 to 2.5, not 4.5. The two papers describe one source and handle the same Chandra catalogue differently, and the Owl flux is about twice the Infinity flux even in raw terms. Exposure, aperture and band choices could all contribute (UNVERIFIED which).
- The Cosmic Owl is the Infinity galaxy itself (same position, z = 1.14), so the gap is between the methods of two papers, not between two systems.

## Is rank_bonus 1e43 sensible?

- Yes for both, as a rest-frame 2-10 keV threshold: Infinity (1.5e43) and Owl (3.7e43) are both above it.
- Margin is thin for Infinity (factor 1.5). Absorption is not corrected in either, so a true nucleus could be higher, but the number also relies on Gamma = 1.8.
- Keep `lum_erg_s` strictly rest-frame 2-10 keV. If I pass a flux in erg/s/cm2, `xmatch_all.py` now converts it from the survey's observed band to rest-frame 2-10 keV (gamma 1.8, z = 1.14, factors about 0.82 for eRASS1, 1.35 for Chandra COSMOS and 0.41 for XMM-SSC); a match can carry its own `band_kev`, and a flux from an unknown survey gets no conversion. A raw 0.5-10 keV observed luminosity (like the Owl 6.74e43) would overstate by about 2 times.
- Still open: read the Owl paper's last 46k characters (not read) and check Civano+2016 for the catalogue luminosity of cid_1139.
