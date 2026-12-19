# EMU project code in CASDA

Answer: the EMU main survey is AS201. AS101 is the EMU Pilot Survey (EMU-PS).

- CASDA TAP (casda.project, checked 18 Dec 2026): AS201 = "EMU", AS101 = "ASKAP Pilot Survey for EMU".
  Related, not EMU main: P977 (Scorpio field), V629 (EMU-VLBI pilot).
- ivoa.obscore obs_collection holds project titles, not codes. Distinct values matching EMU:
  "EMU", "ASKAP Pilot Survey for EMU", the Scorpio and EMU-VLBI titles above.
  So to filter by code, join on casda.project or use the title "EMU".
- Pilot paper (arXiv:2108.00569): gives AS101 for the pilot data (project code AS101, DOIs).
  It does not name the main survey.
- Hopkins et al. 2025 (arXiv:2505.08271): "EMU is identified as project AS201" (WALLABY AS202, POSSUM AS203);
  EMU tiles and Selavy catalogues are listed under Project AS201.
- emu-survey.org: no project code found on the page text fetched (unverified there).
