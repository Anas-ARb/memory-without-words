# C test: smaller danger main core under the member gate (2026-11-07)

Arm g66d34: danger gain 3.4 instead of 6.6, member gate (visit-level) as in MG12, cap 12, TC s3, base i, live noise, seed 115, PC, 0 EUR. Cores scored against the arm itself. DIAGNOSTIC, parameter change, off by default. Comparison: MG12 and S12 on the same seed.

## Summary

- **The C lead holds on this seed: danger's G2 drops from 1.39 to 0.83 x (IN), with danger@1 at 34% of its ensemble (was 64%).**
- **Danger's own-other-place false cells halve** (x 0.75: 22 to 10.5), and its cross-place strong-link density falls 59% (0.113 to 0.046).
- **Strict still OUT:** x 0.75 recruited 0.498, strict 0.814, adjusted 0.986. Recruitment drops slightly (0.535 to 0.498) and precision barely moves (0.819 to 0.814).
- **One seed and two memories:** main-core share cannot be separated from salience gain, event or visit count. This test lowered the gain to lower the share, so the two stay tied. Danger's cores at other places shrank too (39, 30, 37 cells against 59 to 79).

## Danger's core and links

| | No gate (S12) | Member gate (MG12) | Member gate + danger gain 3.4 |
|---|---|---|---|
| danger@1 cells, share of the 560-cell ensemble | 358, 64% | 358, 64% | **191, 34%** |
| Danger cross-place strong-link density | | 0.113 | **0.046** |
| Danger shared cells per own-core pair (chance in ensemble) | | 26.2 (26.3) | 7.5 (7.1) |
| Bite cross-place density | | 0.024 | 0.030 |

## Gates and false cells, seed 115

| | No gate | Member gate | + danger gain 3.4 | Line |
|---|---|---|---|---|
| G2 danger | 4.72 x | 1.39 x | **0.83 x** | <= 1.25: IN |
| G2 bite | 3.20 x | 1.05 x | 0.98 x | IN |
| G1 danger / bite | 5.59 / 4.54 | 1.04 / 1.00 | 0.44 / 0.72 | IN |
| Own-other-place false, danger, x 0.75 | 65.5 | 22.0 | **10.5** | |
| Own-other-place false, bite, x 0.75 | 32.5 | 4.0 | 2.5 | |

## Completion, 50% cue, seed 115

| Drive | Arm | Recruited (>= 0.5) | Strict (>= 0.9) | Adjusted (>= 0.9) | False strict / adjusted |
|---|---|---|---|---|---|
| x 1.0 | Member gate | 0.386 OUT | 0.889 OUT | 0.987 IN | 30.3 / 2.0 |
| x 1.0 | + danger gain 3.4 | 0.345 OUT | 0.875 OUT | 0.995 IN | 21.0 / 0.8 |
| x 0.75 | Member gate | 0.535 IN | 0.819 OUT | 0.966 IN | 56.0 / 6.5 |
| x 0.75 | + danger gain 3.4 | 0.498 OUT, near | 0.814 OUT | 0.986 IN | 38.0 / 2.3 |

By memory at x 0.75 with gain 3.4: bite recruited 0.412, danger 0.584. Recruited is measured on each run's own core, so danger's smaller core changes what counts as recruited.

## Predictions

| Prediction | P | Outcome |
|---|---|---|
| Danger G2 <= 1.25 x | 0.5 | **MATCHED**, 0.83 |
| Danger own-other-place false cells cut by half | 0.5 | **MATCHED**, 22 to 10.5 (52%) |
| danger@1 ends between 20 and 40% of its ensemble | 0.7 | **MATCHED**, 34% |
| Danger cross-place density falls by at least half | 0.6 | **MATCHED**, 59% |
| Danger recruited at x 0.75 below 0.4 | 0.5 | did not happen, 0.584 |

## Limits

One seed (G1, G2 and G3 need 4 seeds and all 8 memories to be judged), live noise, two test memories, gain and share tied.
