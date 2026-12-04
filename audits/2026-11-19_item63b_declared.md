# Item 63b (reviewer APPROVED 19 Nov ~03:20; PC only, 0 EUR, saved logs of w1170 s117, no new run): dose-response of the danger-core rise on direct place drive. Declared before any number

Written 2026-11-19 02:1x PC clock. Data results/pcl_61_pc (L1, se, se + hb, sd50, ii6.25), danger memory.
**Same-seed note: all of Item 63b is one seed (w1170 s117) and one danger memory; no line is closed on it.**

## 1. Dose-response
- Pairs: (non-seed core cell, wrong place Q) of the arm's own danger core (seed = >= 1 Hz in L1 real visits to Q, as before), cells with in-place rise > 0 (Item 62 c rule).
- Drive proxy of a pair: the cell's L1 real-visit rate at Q (Hz).
- Bins: pairs ranked by the drive proxy, ties broken by a fixed random order (numpy default_rng(63)), split into 4 bins of equal pair count (bin 1 lowest). About 45% of non-seed pairs have zero visit firing, so bins 1 and 2 may both be zero-drive; the drive range of each bin is reported.
- Per bin: mean over pairs of (count at Q - baseline) / in-place rise (Item 62 c's per-pair ratio, drive-1.0 baseline).
- **Line: DOSE-RESPONSE if the top bin's mean rise >= 2 x the bottom bin's in >= 3 of 4 failing arms (se, se + hb, sd50, ii6.25); FLAT otherwise.** If the bottom bin's mean is <= 0 and the top bin's is > 0, that arm counts as meeting 2 x.
- Added rise: on the cells the arm core shares with L1's core, per pair (arm ratio - L1 ratio), binned by the same procedure over those shared pairs. Report per bin the mean and the share of the summed added rise. "Mostly in the high bins" = bins 3 and 4 hold > 50% of the summed added rise (prediction 2 is scored on se).

## 2. Baseline check (Opus point d)
- Alternative baseline: per cell, its mean f = 0 probe count at the memory's far places = the wrong places in the top quarter by Euclidean distance (world `places` xy) to the nearest of the memory's own places (at least 4 places). Item 62 c's median ratio is recomputed with this baseline, over the wrong places that are not far places.
- Report only whether the median ratio moves by more than 0.05 from Item 62 c in any arm.

## Reading rule (reviewer, declared)
- DOSE-RESPONSE and added rise in the high bins -> feedforward place drive amplified by recurrence; next piece would damp amplification of place-driven partial rises (threshold side, Item 64 candidate).
- FLAT -> a core-wide excitability offset independent of place drive; Item 64 (uniform threshold lift) is the natural test.

## Predictions (reviewer's)
| # | Prediction | P |
|---|---|---|
| 1 | DOSE-RESPONSE | 0.60 |
| 2 | se's added rise sits mostly in the top two bins | 0.55 |
| 3 | median ratio moves < 0.05 under the other baseline (all arms) | 0.65 |
