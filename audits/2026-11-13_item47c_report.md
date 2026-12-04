# Item 47c report: the se gate on 9 seeds

Declared in audits/2026-11-13_item47c_declared.md, amended to the reviewer's approval before any run. Scorer a0/score47c.py (dry-run on a mock before results). Output audits/scores/2026-11-13/score47c.json. Wave commit a714f3e, one server, 7 jobs, 00:30 to 01:31 PC clock. The 1% gate was bit-identical to 47b in both arms. Tripwires quiet (day-3 CA3 ratio 1.02; first job recruited 0.592, strict 0.925).

## Result: recall generalizes; the place guard does not (C3 FAILS)

9 seeds: w1001 119, 125, 126 (se from 47b), w1001 127, 128 and w1170 116, 117, 119, 120 (47c). Paired se minus reference, mean +- SE.

| Line | Measure | Ref | se | Diff | Pass line | Verdict |
|---|---|---|---|---|---|---|
| C1 | recruited | 0.532 | 0.662 | **+0.130 +- 0.015**, up on **9 of 9** | > 2 SE and >= 7 of 9 | **PASS (IN)** |
| C2 | strict, mean | 0.932 | **0.923** | -0.008 +- 0.004 | >= 0.90 | **PASS (IN)** |
| C3 | G2 core off-place / IL | 18 of 18 | **12 of 18** | | >= 15 of 18 | **FAIL (OUT)** |
| C4 | g1 control w1001 s127 | | recruited 0.031, false_strict 2.25 | | <= 0.10 and <= 20 | **PASS (IN)** |
| K watch | CA3 d5 se/ref - 1 | | **+2.3% +- 0.8%** | | within +-5% | **PASS (IN)** |
| K watch | CA3i d5 ratio, every seed | | 1.07 to 1.19 | | in [0.5, 2] | **PASS (IN)** |

- **By world (recruited ref -> se, strict se):**
  - w1001 (5 seeds): 0.571 -> **0.711** (+0.140 +- 0.012), strict 0.913.
  - w1170 (4 seeds): 0.483 -> **0.602** (+0.119 +- 0.030), strict 0.937.
  - **World 1170 now clears the 0.5 line** (old limit 0.483). **IN.**
- **G2 memory-seeds above 1.25 (6):**
  - w1001: s119 danger 1.462, s127 bite 1.449, s128 danger 1.585;
  - w1170: s116 danger 1.335, s117 danger 1.476, s119 danger 1.422.
  - 5 of the 6 are the danger memory. The reference had all 18 in range. G1 (CA1r off-place) stays in range on 18 of 18.
- **Beside:**
  - false_strict 15.0 -> 18.0 (+3.0 +- 0.9, up);
  - dg_d5 and ca3_bin_d5 unchanged;
  - strict drops a little in w1170 (-0.014 +- 0.004) but stays at 0.937.
- **Reading:**
  - The waiver strengthens wiring inside each engram, and recall rises on every seed.
  - But the strengthened core also fires more when the cue is at another place, mostly for danger.
  - The waiver itself never crosses places. So the extra off-place firing comes from the stronger recurrent core, which spreads activity once any part of it is driven off-place.

## Brier

| # | Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|---|
| 1 | 1% gate passes | 0.95 | yes | 0.0025 |
| 2 | No tripwire | 0.85 | yes | 0.0225 |
| 3 | C1 | 0.85 | yes | 0.0225 |
| 4 | C2 | 0.60 | yes | 0.1600 |
| 5 | C3 (>= 15 of 18) | 0.70 | no | 0.4900 |
| 6 | K watch | 0.85 | yes | 0.0225 |
| 7 | C1 to C4 all pass | 0.35 | no | 0.1225 |
| 8 | w1170 diff >= +0.10 | 0.60 | yes (+0.119) | 0.1600 |
| 9 | C4 | 0.85 | yes | 0.0225 |
| 10 | w1170 se recruited >= 0.50 | 0.55 | yes (0.602) | 0.2025 |

Sum 1.2275 / 10 = **Brier 0.123**. The miss was C3: I read 47b's 5 of 6 as "at the floor, likely holds" when it was the first sign of a G2 cost.

## Cost

| Part | Arithmetic | EUR |
|---|---|---|
| 47c wave | server about 00:26 to 01:34 = 1.13 h x 0.2452 | **0.28** (cap 0.45, IN) |
| 00:21 refused launch | no server | 0.00 |

- **TODAY (13 Nov):** 0.26 + 0.28 = **0.54 EUR**.
- **CUMULATIVE** since 11 Nov: about 16.37 + 0.28 = **16.65 EUR**.

## Next (declared rule (5): C3 fails while recall holds)
- No retuning of se.
- ONE fix, written and declared before it runs, run once at cap 0.40. It targets off-place spread, for example: both cells in the same engram AND a minimum co-tag margin, so only pairs that co-plateaued strongly at that place are waived.
- Per the research-before-fixing rule, the fix is checked first against how place specificity is kept in recurrent CA3 attractors (fact library, then a Sonnet lookup).
- Reported, not acted on: the 0 EUR rescoring of older limits (step 6) waits until an arm passes all lines.
