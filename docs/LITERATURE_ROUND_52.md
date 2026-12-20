# Literature round 52 (2026-12-19): how many galaxy collisions are close to head-on, and does any simulation say how many make rings

Question: what share of major mergers at z about 1 has a pericentre small compared with the disc size and a near face-on geometry, according to merger-orbit distributions from cosmological simulations (Illustris, TNG, EAGLE, Horizon-AGN)? And has anyone published a ring-galaxy abundance per merger? This is for the head-on share f that I guessed at 1e-4 to 1e-3 in LITERATURE_ROUND_42.md.

Method and limits. Web searches by topic, then the arXiv abstract page for each id below. For Wetzel (arXiv:1001.4792) I also converted the PDF to text and read the lines on pericentre. The fetch tool summarises pages, so "abstract opened" means I saw the abstract text through the summary; "snippet" means a search-result summary only. Nothing was run and I edited no existing file. I grepped every id against docs/*.md. The arithmetic near the end is mine and rests on stated assumptions. Anything I could not confirm at the source is marked UNVERIFIED.

## Result in one line

No cosmological-simulation paper that I found gives the share of major mergers that is near head-on, and none gives a ring count per merger. What exists are halo-scale pericentre distributions (Wetzel; Khochfar and Burkert; Jiang and others) and TNG orbit reconstructions without a head-on fraction in the abstract. Put together by my arithmetic, a pericentre below 0.2 disc radii is about 2 to 5% of orbits, and the twin-ring share f comes out at about 1e-4 to 1e-3. That agrees with my guess, so f does not change.

## Papers

1. arXiv:1001.4792, Wetzel 2010 (MNRAS), "On the Orbits of Infalling Satellite Halos" (abstract page opened; PDF read as text for the pericentre lines).
   Cosmological N-body run, satellites at the moment they merge into a host halo. Pericentre falls exponentially with radius, with a median r_peri/Rvir = 0.21 (point-particle potential; the PDF says the median rises to 0.32 for an NFW host). Mean circularity 0.52. Orbits are more radial and plunge deeper for more massive hosts and at higher redshift. Satellite mass matters little. Changes f: no, but it is my only usable pericentre distribution, and it is for halos, not galaxy discs.

2. arXiv:1409.1179, Jiang, Cole, Sawala and Frenk 2015 (MNRAS), "Orbital parameters of infalling satellite haloes in the hierarchical LCDM model" (abstract page opened).
   Hosts of 1e12 to 1e14 Msun. Satellites that are a larger fraction of the host mass come in on more eccentric, more radial orbits; more massive hosts accrete on slightly more radial orbits. The abstract has no numbers and says a correlated two-parameter fit is needed. Changes f: no. It tells me that major-merger (large mass ratio) orbits are the more radial ones, so the pericentre share I use for the median satellite is, if anything, a lower bound.

3. arXiv:astro-ph/0309611, Khochfar and Burkert 2006 (A&A), "Orbital Parameters of Merging Dark Matter Halos" (abstract page opened; v3 of September 2005).
   Major mergers (mass ratio up to 4:1) in a cosmological run. Almost half the encounters are nearly parabolic (e about 1). Halo spin planes and orbital planes are uncorrelated, and the pericentric argument is random. The abstract says that 50% of typical pericentre distances are larger than half the virial radii, "much larger than" what merger simulations usually assume, and circularity peaks near 0.5. Changes f: it pushes the pericentre share down. Per a search snippet (not checked), Benson's follow-up says the first version left out Hubble-flow velocities, so I use this paper only as the pessimistic end.

4. arXiv:astro-ph/0407428, Benson 2005 (MNRAS 358, 551), "Orbital Parameters of Infalling Dark Matter Substructures" (abstract page opened).
   Radial and tangential velocity distributions at infall, with a fitting formula; infall directions of nearby satellite pairs correlate (filaments); weak link between infall direction and host spin. No numbers in the abstract. Changes f: no. The orbital-plane and filament result is the only hint that approach directions are not fully random.

5. arXiv:2402.17889, Patton and others 2024, "Interacting galaxies in the IllustrisTNG simulations VI: Reconstructed orbits, close encounters and mergers" (abstract page opened).
   Stellar mass above 1e10 Msun, 0 <= z < 1, snapshots about 162 Myr apart, orbits interpolated kinematically. Nearly 90% of the closest pairs (below 25 kpc) had a pericentre within the past 1 Gyr; about 85% will merge within 1 Gyr; about 3% are flybys. A search snippet adds that the median pericentre drops by about 60% from one encounter to the next (UNVERIFIED on the page). Changes f: no number for head-on share, but it supports the picture that the first passage is wide and later ones are tighter, so a ring needs the first or second pass to be very close.

6. arXiv:2105.09722, Zeng, Wang and Gao 2021 (MNRAS 507, 3301), "Formation of massive disk galaxies in the IllustrisTNG simulation" (abstract page opened).
   83 massive disc galaxies at z = 0; 347 major mergers sorted by orbit type (a search snippet gives the 347, UNVERIFIED on the page). Spiral-in orbits mostly leave discs; head-on collisions mostly give ellipticals; a snippet says almost every remnant with B/T below 0.4 had a mean collision angle above about 50 degrees. The abstract gives no share of head-on orbits and does not define the angle (UNVERIFIED). Changes f: no number, but this is the right paper to open for the share. A full-text read would settle it.

7. arXiv:2511.17060, Pu, Wang, Zeng and Xie (v1 Nov 2025, v2 May 2026), "Comparing galaxy merger orbits in hydrodynamical simulation and in dark-matter-only simulation" (abstract page opened).
   TNG100 against its dark-matter-only twin. Orbits are similar just after infall and both become more head-on later; in the last 2 Gyr before merger the collision angle is about 6 to 10 degrees smaller with baryons. No head-on fraction, pericentre or inclination in the abstract. Changes f: no. It tells me that the hydrodynamics changes angles by only a few degrees, so dark-matter orbit statistics are not badly off.

8. arXiv:1807.08251, Elagali and others 2018 (MNRAS), "Ring galaxies in the EAGLE hydrodynamical simulations" (abstract page opened).
   EAGLE Ref-L100N1504: 83% of ring galaxies have an interaction origin, 17% are long-lived barred rings; the number density is in "broad agreement" with observations, no value in the abstract. Earlier rounds already recorded 55 rings and a lifetime of about 700 Myr. No per-merger abundance. Changes f: no. A search summary also says Illustris had far too many rings and that TNG has fewer.

Also seen, relevant but not counted above:

- arXiv:1502.07747, Snyder and others 2015, "Galaxy Morphology and Star Formation in the Illustris Simulation at z=0" (abstract page opened). A large share of Illustris galaxies at 10^10.5 to 10^11 Msun show ring-like features; the abstract gives no cause. This means Illustris ring counts cannot be used for collisional rings. UNVERIFIED that these are collisional.
- arXiv:2605.12599, Leonova and others 2026, "One Merge to Rule Them All" (Horizon-AGN pairs, merger rates, black-hole mergers; abstract page opened). The abstract has no orbit, pericentre or impact-parameter result. I found no Horizon-AGN paper on merger orbits.
- arXiv:1111.0028, Mapelli and Mayer 2012 (abstract page opened). Empty-ring galaxies form from off-centre collisions, even at small inclination angles; the ring can be an arc depending mainly on the impact parameter. This is why I do not treat 0.2 disc radii as a sharp edge. No quantitative cut in the abstract.
- arXiv:2501.14031, Patton and others, TNG paper VIII (snippet only, UNVERIFIED): the pericentre distribution of its pair set peaks at 0 to 50 kpc and falls off to 500 kpc. This is for pairs in general, not major mergers, so I do not use it.

## Grep results, which ids are new

Checked against docs/*.md:

- Already in docs: arXiv:1807.08251 (LITERATURE.md, LITERATURE_ROUND_37.md, RESULTS.md), arXiv:1111.0028 (LITERATURE.md).
- Mentioned in one file only: arXiv:2411.15682 and arXiv:2511.03127 (LITERATURE.md); I did not use them here (TNG50 ringed and polar-ring catalogues, no merger-orbit content seen).
- New this round, abstract page opened: arXiv:1001.4792, arXiv:1409.1179, arXiv:astro-ph/0309611, arXiv:astro-ph/0407428, arXiv:2402.17889, arXiv:2105.09722, arXiv:2511.17060, arXiv:1502.07747, arXiv:2605.12599.
- New this round, snippet only: arXiv:2501.14031.

## My arithmetic for f (not from any paper)

Assumptions, all mine except where a paper is named:

- Pericentre distribution: exponential in r_peri/Rvir, as in Wetzel. Optimistic case: median 0.21, so mean 0.21 / ln 2 = 0.30. Pessimistic case: median 0.5 (the Khochfar and Burkert wording), mean 0.72.
- Host halo of 1e12 Msun at z = 1. I take Rvir = about 140 kpc (my scaling of the z = 0 value of about 210 kpc by E(z)^(-2/3) with E = 1.76, UNVERIFIED). Disc radius 10 kpc. Near head-on means b < 0.2 disc radii = 2 kpc = 0.014 Rvir.
- Share with b below that: 1 - exp(-0.014/0.30) = 4.6% (optimistic), 1 - exp(-0.014/0.72) = 1.9% (pessimistic). So about 2 to 5%.
- Orientation: a disc makes a clean ring when its spin axis lies within theta of the relative velocity, either sense. Share of random orientations is 1 - cos(theta). At 30 degrees that is 13% for one disc and 1.8% for both discs (independent axes). At 45 degrees it is 29% for one disc and 8.6% for both. Detecting the ring also needs a viewing angle that is not edge-on, which I leave out here.
- Gas-rich discs at z about 1: 0.3 for the pair (my guess, UNVERIFIED).

Twin ring (both discs): 0.02 to 0.046 x 0.018 x 0.3 = 1.1e-4 to 2.5e-4 at 30 degrees; 0.02 to 0.046 x 0.086 x 0.3 = 5e-4 to 1.2e-3 at 45 degrees. So f is about 1e-4 to 1e-3, the same as my guess in LITERATURE_ROUND_42.md.

Single ring (one disc, 30 degrees): 0.02 to 0.046 x 0.134 x 0.3 = 8e-4 to 1.8e-3. This is a few times f for twin rings and is the right scale for the ordinary Cartwheel-type systems.

Weak points: (a) Wetzel's and Khochfar's numbers are for halos at first infall, not for galaxy cores after dynamical friction, and a tight first pass is not the only way to get a ring; (b) both are mostly minor-merger weighted, while Jiang says larger mass ratios are more radial, which would raise the 2 to 5%; (c) the independence of the two spin axes is assumed, and the Benson and Khochfar results say planes are at most weakly correlated; (d) Mapelli and Mayer show rings from off-centre hits, so the true share could be a few times higher; (e) the Zeng and Pu result that orbits get more head-on late means the final approach is tighter than the first, which is not a ring geometry at all.

## What I did not find

- Any published share of major mergers that is near head-on, or a ring count per merger, from Illustris, TNG, EAGLE or Horizon-AGN. The Zeng et al. 2021 text may have the orbit-type split; I did not read it.
- Any inclination distribution of merging disc spins relative to the orbit in a cosmological run. Only Khochfar and Burkert say planes are uncorrelated (dark-matter halos, not discs).
- A Horizon-AGN orbit paper.

## Index lines

Round 52 (2026-12-19): head-on share f of major mergers from simulated merger-orbit distributions. Eight entries plus four side notes, all at abstract-page level (Wetzel's PDF also read as text for the pericentre lines), one snippet (arXiv:2501.14031). New ids: arXiv:1001.4792, arXiv:1409.1179, arXiv:astro-ph/0309611, arXiv:astro-ph/0407428, arXiv:2402.17889, arXiv:2105.09722, arXiv:2511.17060, arXiv:1502.07747, arXiv:2605.12599; already in docs: arXiv:1807.08251, arXiv:1111.0028. Numbers: halo-infall pericentre median 0.21 Rvir (Wetzel), nearly half of major-merger encounters parabolic and median pericentre above 0.5 Rvir (Khochfar and Burkert, early version caveat), TNG pairs: about 90% of pairs under 25 kpc had a pericentre within 1 Gyr, 85% merge within 1 Gyr. No paper gives a head-on share or rings per merger. My arithmetic: b below 0.2 disc radii is 2 to 5% of orbits; with both spin axes within 30 to 45 degrees of the orbit and a gas-rich pair factor of 0.3, twin-ring f is 1e-4 to 1e-3 (single ring 8e-4 to 1.8e-3). Does not change f; the guess stands, UNVERIFIED as a measured number.
