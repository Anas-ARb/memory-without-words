# Item 67b report (Item 67 wave 2, gate-pct 0.60): (a) PASSES again, 10 of 10; (b) FAILS narrowly, 3 of 5 (s117 recall +0.046, s128 strict 0.864)

Written 2026-11-19 20:57 PC clock. Declaration audits/2026-11-19_item67b_declared.md (b745f3c); same code and scorer as Item 67 (a0/score67.py). Scores audits/scores/2026-11-19/score67b.json. One change after wave 1: gate-pct 0.30 -> 0.60. No third value.

## Cost
- neura-1 (cpx62), 5 jobs, launcher 19:50 to 20:56; job time 1.13 h x 0.2452 EUR/h = **0.28 EUR**. Server deleted 20:56:14; Hetzner list checked empty. Item 67 total 0.28 + 0.28 = 0.56 EUR (cap 1.00).
- **TODAY (19 Nov): 1.08 + 0.28 = 1.36 EUR. CUMULATIVE: about 19.11 + 0.28 = 19.39 EUR.**

## Identity
- Every seed: all arrays equal the saved L1 run except the cue-trial counts; the ordinary G2 equals L1's. Tripwire passed; 0 tracebacks.

## Results per seed (pct 0.60; wave 1 at pct 0.30 in brackets)
| seed | recall gain over L1 | strict | (b) | G2 monitor-driven, bite / danger | cue fire after warm-up | wrong-place fire | false-alarm rate |
|---|---|---|---|---|---|---|---|
| w1170 s117 | +0.046 (+0.010) | 0.925 (0.937) | **no** (recall, short by 0.004) | 0.993 / 1.122 | 0.474 (0.105) | 0.292 | 0.143 |
| w1170 s119 | +0.072 (+0.025) | 0.917 (0.932) | yes | 0.908 / 0.810 | 0.632 (0.263) | 0.250 | 0.250 |
| w1001 s128 | +0.076 (+0.046) | **0.864** (0.916) | **no** (strict) | 0.670 / 1.016 | 0.737 (0.368) | 0.625 | 0.516 |
| w1001 s127 | +0.058 (+0.007) | 0.913 (0.923) | yes | 0.815 / 0.871 | 0.447 (0.105) | 0.458 | 0.130 |
| w1170 s120 | +0.077 (+0.030) | 0.920 (0.949) | yes | 0.836 / 1.088 | 0.737 (0.263) | 0.208 | 0.524 |

## Acceptance (declared, unchanged)
- **(a) 10 of 10 memory-seeds within 1.25: PASS.** Highest: s117 danger 1.122, s120 danger 1.088 (wave 1: 1.039, 0.941). Firing at wrong places rose to 21 to 63% of places, and G2 rose a little but stayed under the line on every memory-seed.
- **(b) 3 of 5 seeds: FAIL** (needs 4). s117 misses the recall line by 0.004 (+0.046 vs +0.05); s128 reaches the recall gain but strict falls to 0.864 (line 0.88).
- **(c)** cue firing after warm-up 0.45 to 0.74 (wave 1: 0.11 to 0.37); false alarms 0.13 to 0.52, highest on s128 and s120.

## Reading rule
- Declared case "(a) passes and (b) fails -> engagement rate is not the only limit; reviewer + Opus helper decide (e.g. shorter warm-up, a monitor with the cue as input)." Applied as written; nothing started, nothing tuned, no third pct.
- What the two waves show, on the same dial: firing more (pct 0.30 -> 0.60) moves recall from +0.007..+0.046 to +0.046..+0.077 and costs strict 0.01 to 0.05; the guard holds at both. The two misses pull opposite ways: s117 needs more engagement, s128 (already-high recall, Opus risk 1) needs less: it fires on 74% of cue recalls with false alarms 0.52, and its strict drops under the line. One fixed percentile cannot satisfy both; this is the Opus "fixed firing rate on an already-complete circuit" risk, now seen.
- Warm-up: 10 of 48 recalls can never be gated, so the gain over 48 is at most 38/48 = 0.79 of the gated gain; on s117 that alone is the size of the miss (0.046 / 0.79 = 0.058 on the gateable recalls).

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | (a) all 10 of 10 | 0.50 | 1 | 0.25 |
| 2 | (b) on >= 4 of 5 seeds | 0.35 | 0 (3 of 5) | 0.1225 |
| 3 | strict >= 0.88 on all 5 seeds | 0.85 | 0 (s128 0.864) | 0.7225 |
| 4 | false-alarm rate above 0.15 on some seed | 0.50 | 1 | 0.25 |
| 5 | wrong-place firing above 0.30 on some seed | 0.70 | 1 (s128 0.625, s127 0.458) | 0.09 |
Mean: (0.25 + 0.1225 + 0.7225 + 0.25 + 0.09) / 5 = 0.287.
