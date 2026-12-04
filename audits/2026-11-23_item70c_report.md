# Item 70C report (PC, 0 EUR, offline, read only): no new seeds exist to test robustness; the count rule shows ordinary memories are imprecise BEFORE any fill; theta 0.6 trades gain for strict

Written 2026-11-23 PC clock. Declaration audits/2026-11-23_item70c_declared.md (10ba633, before any number). Scorer a0/score70c.py. Scores audits/scores/2026-11-23/score70c.json. Run time a few seconds. Nothing adopted.

## (1) Robustness: NOT testable from saved files
- Only the 5 Item 68 A seeds have the replay files the filler needs (stated in the declaration before any number). The robustness line on those 5 repeats Item 70B: gain >= +0.12 on 5 of 5 (100%), strict >= 0.86 on 4 of 5 (80%, s128 0.858 out): **pass by the letter, but NOT new evidence**. Stop (strict out on > 40%): 1 of 5 (20%), not met.
- New seeds need new runs (PC: about 1.5 to 2 h and about 3 GB per seed, 0 EUR; or a cloud wave with a cap). Not started: the reviewer's or owner's call.

## (2) Ordinary (neutral) memories: count rule (fill only if >= 3 reactivations) vs no rule
| seed | neutral k | gated recall | filled recall, no rule / rule | neutral strict, no rule / rule |
|---|---|---|---|---|
| w1170 s117 | sleep@1 0, talk:gerd@4 3 | 0.259 | 0.266 / 0.266 | 0.556 / 0.579 |
| w1170 s119 | 0, 0 | 0.223 | 0.223 / 0.223 | 0.641 / 0.643 |
| w1001 s128 | 0, 1 | 0.198 | 0.226 / 0.198 | 0.646 / 0.650 |
| w1001 s127 | 0, 1 | 0.192 | 0.209 / 0.192 | 0.484 / 0.548 |
| w1170 s120 | 0, 1 | 0.232 | 0.232 / 0.232 | 0.643 / 0.645 |
- The finding: with the rule, 4 of 5 seeds have NO neutral memory filled, so their "rule" strict (0.55 to 0.65) is the strict of the circuit's own gated recall of ordinary memories. **The imprecision of ordinary memories comes from the gated circuit's recall itself, not from the filler**; the filler adds only 0.00 to 0.03 recall to them at the lived count.
- Ordinary recall stays at 0.19 to 0.27 with or without the rule (bar 0.60, owner's: far below). The rule does what the owner's design rule says (ordinary memories stay gappy) but changes little here because the lived count already gives them almost no fill.

## (3) Threshold sensitivity (read only, once; not a tuning result)
| theta | gain per seed (s117, s119, s128, s127, s120) | strict per seed | strict >= 0.86 | G2 max |
|---|---|---|---|---|
| 0.4 | +0.219, +0.233, +0.218, +0.281, +0.235 | 0.900, 0.912, 0.853, 0.876, 0.923 | 4 of 5 | 1.122 |
| 0.5 (declared) | +0.197, +0.228, +0.218, +0.268, +0.222 | 0.904, 0.916, 0.858, 0.880, 0.926 | 4 of 5 | 1.122 |
| 0.6 | +0.112, +0.197, +0.190, +0.217, +0.138 | 0.916, 0.926, 0.868, 0.907, 0.932 | 5 of 5 | 1.122 |
- Strict moves little with theta (0.85 to 0.93 across all three); a higher theta buys about +0.01 to +0.03 strict for -0.02 to -0.09 gain (s117 falls below +0.12 at 0.6). G2 10 of 10 at every theta. Neutral strict 0.45 to 0.65 at every theta. Theta 0.5 stays as declared.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | robustness pass on the 5 seeds | 0.95 | yes (repeat of 70B) | 0.0025 |
| 2 | rule: neutral strict >= 0.80 on >= 4 of 5 | 0.55 | no (0.55 to 0.65) | 0.3025 |
| 3 | rule lowers neutral recall by > 0.05 on >= 4 of 5 | 0.65 | no (at most 0.028) | 0.4225 |
| 4 | theta 0.6: strict >= 0.86 on 5 of 5 | 0.60 | yes | 0.1600 |
| 5 | theta 0.6: gain >= +0.12 on >= 4 of 5 | 0.55 | yes (4 of 5) | 0.2025 |
| 6 | theta 0.4: strict >= 0.86 on <= 3 of 5 | 0.55 | no (4 of 5) | 0.3025 |
Mean: (0.0025 + 0.3025 + 0.4225 + 0.16 + 0.2025 + 0.3025) / 6 = 1.3925 / 6 = **0.232**.

## Reading
- Robustness beyond the 5 seeds is untested; it needs new runs.
- Ordinary memories: the problem is upstream (the gated circuit recalls them at 0.19 to 0.27 with strict 0.55 to 0.65); no fill rule can fix that.
- The filler on strong memories is not threshold-fragile: strict 0.85 to 0.93 and G2 10 of 10 at 0.4 to 0.6.

## Cost
0 EUR. TODAY (23 Nov) 0, CUMULATIVE about 20.62 EUR. Idle after this report.
