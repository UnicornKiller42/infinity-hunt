# Referee review of NOTE_DRAFT.md

The hand arithmetic holds: 2.9957 / (120 x 0.5) = 0.050, the other table entries follow, and Planck18 at z = 0.9 to 1.4 gives 1.0e-8 per Mpc3 and 2.3e-7 per Mpc3 per Gyr. The problems are in the inputs, listed by severity.

1. **C is not measured.** Upper bounds cannot justify "so I keep C = 0.5". Calling 0.8 an upper bound also fails, since 0.90 to 0.94 splitting times 0.95 recall exceeds it. Fix: call the result a conditional sensitivity, not a 95% limit, and give 3.0/(AC). Measuring C needs a new run.

2. **The DR1 scoring looks unreliable.** It flags 0.17% of real pairs (10/6011), Q1 about 10% (500/5204), and DR1 blank sky 3 to 6%. Recall on isolated planted systems may not transfer. Fix: rescore with several seeds and inject at real pair positions. New run.

3. **The Q1 area is doubtful.** 5204 pairs in 15 deg2 is 347 per deg2, against 57 in DR1 (cuts differ). The halving and possible overlap counting are not explained. Fix: quote the reproducible DR1-only limit (0.057 at C = 0.5) as primary. Recovering Q1 needs a new run.

4. **The limit's range is too broad.** Recall is unmeasured below 0.64 arcsec, and splitting is only 0.20 to 0.48 below 0.5 arcsec. Fix: raise the lower edge or give C by separation. New run.

5. **The rate assumes too much.** No reason is given for z = 0.9 to 1.4, or for detectability across it. 45 Myr is not a visibility time. The 0.2% comparison assumes matching galaxy masses. Fix: drop the comparison, or state all assumptions beside it. No new run.

6. **Human and selection losses are missing from C.** Eye review was unblinded, has no stated criterion and no measured recall. Cutout failures, masks and the NaN field are ignored. Fix: define the criterion, blind-test planted systems (new run), subtract masked area.

7. **Readers cannot reproduce the method.** Missing: definition of "figure eight", network and training set, planted flux range in uJy, the three-to-one mined negatives, PSF and band. Jargon is unexplained. Fix: add one method paragraph and a figure of planted and flagged examples. No new run.

8. **Injection summaries mix setups.** The Gaussian figures used an old classification rule; 0.90 to 0.99 merges grid runs (0.90 to 0.94) with the compact preset (0.99). Fix: one table of GalSim results. No new run.

9. **The shuffle statement is thin.** It used total flux. Fix: say so and give the counts, 4 against 21.9. No new run.

10. **Draft state.** "Pending" markers, the open release and unmatched Peyton candidates block submission. Fix: resolve them. No new run.

11. **The template is outside the search.** Fix: say so early in the abstract and narrow the title to bright pairs. No new run.
