# Infinity galaxy: component separation check

**1. From the offsets (docs/RESULTS.md and docs/FAINT_END.md, both opened).**
The MER deep-mode sources sit 0.17, 0.40 and 1.05 arcsec from the centre. Offsets alone fix only a range for each pair: 0.17 and 0.40 are 0.23 to 0.57 apart, 0.17 and 1.05 are 0.88 to 1.22 apart, and 0.40 and 1.05 are 0.65 to 1.45 apart. The 1.4 arcsec for the outer pair is only possible if they lie almost on opposite sides of the centre. Neither doc gives position angles or RA/Dec of the three rows, so I cannot confirm 1.4 from them. It was probably computed from the catalogue positions, and that step is not documented.

**2. Paper (arXiv:2506.15618, abstract and HTML opened via WebFetch).**
- Redshift z = 1.14 (spectroscopic 1.1403).
- Projected separation of the two nuclei: 10 kpc. No arcsec value given.
- Deprojected: about 15 kpc.
- No ring size is stated; [O II] emission at 1 to 2 arcsec is tied to the rings.
- Paper I puts the black hole between the nuclei. The Cosmic Owl paper instead gives two AGN, one per nucleus, 1.17 arcsec apart, which is close to the 1.4 arcsec of the MER outer pair. No third-source offset is given.

Scale, computed with astropy (venv): Planck18 gives 8.45 kpc/arcsec at z = 1.14, and H0 = 70, Om0 = 0.3 gives 8.23. So 10 kpc is 1.18 arcsec (Planck18) or 1.22 arcsec (H70). 1.4 arcsec is 11.8 kpc.

**3. Verdict.**
The paper supports about 1.2 arcsec for the two nuclei, but that is projected nucleus to nucleus. The 1.4 arcsec is the MER outer pair, and that is a different measurement. The gap is 17 percent. I cannot tell whether the two MER outer sources are the two nuclei. A deblended catalogue position can be offset from the nucleus, and the ring is also resolved.

Still unverified:
- The 1.4 value from actual catalogue RA/Dec.
- Whether the MER sources match the nuclei.
- The paper's own arcsec figure (snippet and page give kpc only).

I would say "about 1.2 to 1.4 arcsec" until the positions are checked.
