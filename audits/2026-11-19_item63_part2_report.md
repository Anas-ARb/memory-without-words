# Item 63 part 2 report: the reading REPLICATES on 5 seeds by the declared lines (P2a, P2b, P2c each 5 of 5); the rise ratio is baseline-sensitive (reviewer's note), shown beside

Written 2026-11-19 04:5x PC clock. Declaration audits/2026-11-19_item63_declared.md (cad815c, before the first part-2 run); scorer a0/score63p2.py (256c6ad, before any part-2 result). Scores audits/scores/2026-11-19/score63p2.json.
Cost: 0 EUR (PC). **TODAY (19 Nov): 0 EUR. CUMULATIVE: about 18.03 EUR (unchanged).**

## Runs
- 8 PC jobs (L1 and se with --probecells on w1170 s119, w1001 s128, w1001 s127, w1170 s120), 3 at a time, 02:04 to 04:44 (2 h 40 min), all rc 0, no traceback. results/pcl_63_pc. With w1170 s117 from Item 61: 5 seeds.
- Identity: all arrays identical to the saved runs in all 10 comparisons; the only JSON differences are last-digit rounding in derived summaries (set4_mean_per_post, rates w_min / w_max_ratio, set4 min / sd; e.g. 0.999084000956636 vs 0.9990840009566357), the class ruled on 19 Nov. G2 values recomputed from the new runs equal the saved ones.

## Lines (danger memory; holds if true in >= 4 of 5 seeds)
| seed | G2 danger L1 -> se (P2a) | seed share of the excess (P2b < 0.50) | rise ratio L1 -> se (P2c, Item 62 c baseline) | far-places ratio L1 -> se (beside, not a line) |
|---|---|---|---|---|
| w1170 s117 | 1.039 -> 1.476 | 0.338 | 0.163 -> 0.211 | 0.097 -> 0.133 |
| w1170 s119 | 0.810 -> 1.422 | 0.305 | 0.147 -> 0.222 | 0.073 -> 0.071 |
| w1001 s128 | 0.976 -> 1.585 | 0.457 | 0.102 -> 0.148 | 0.125 -> 0.183 |
| w1001 s127 | 0.871 -> 1.047 | 0.462 | 0.127 -> 0.171 | 0.140 -> 0.204 |
| w1170 s120 | 0.909 -> 1.062 | 0.374 | 0.143 -> 0.144 | 0.142 -> 0.143 |
- **P2a (se raises danger G2): 5 of 5. HOLDS.**
- **P2b (seed cells carry under half of the excess): 5 of 5 (0.31 to 0.46). HOLDS.**
- **P2c (rise ratio higher under se): 5 of 5. HOLDS** (w1170 s120 only just: 0.144 vs 0.143).
- **Replicates (all three): YES.**
- Beside the lines, per the reviewer's 19 Nov note that the rise ratio depends on the baseline: with the far-places baseline (Item 63b's definition), se is above L1 in 3 of 5 seeds, about equal in w1170 s120 (0.143 vs 0.142, counted as above by the number), and slightly below in w1170 s119 (0.071 vs 0.073). The P2c result should therefore be read as baseline-dependent, as Item 63b found on s117.
- Coverage of the shared cells (arm core with L1's core): 0.84 to 0.90.

## What replicates and what does not (for the judgment step)
- Robust across 5 seeds: se raises the danger memory's wrong-place firing (G2) on every seed; most of the excess (54 to 70%) is outside the seed cells.
- Baseline-dependent: the size and even the sign of the non-seed "rise" under se (Item 62 c ratio): clearly up with the no-cue baseline, mixed with the far-places baseline.
- Not tested across seeds here: the dose-response shape (Item 63b, one seed: FLAT) and completion (Item 61, one seed: curves differ).

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 4 | part 2: the reading replicates (P2a, P2b, P2c all hold) | 0.35 | 1 | 0.65^2 = 0.4225 |
Item 63 overall (4 scored): (0.36 + 0.2025 + 0.16 + 0.4225) / 4 = 1.145 / 4 = 0.286.
