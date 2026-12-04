# D13 48-day decision run: neuro-auditor review (read only)

Date: 2026-10-31. Run: `results/d13/80c1c1fa.../decision_w1_s101.json` and `.verdict.json`, log
`results/d13b_logs/decision_101.log`. Code `a0/d13.py`, `cpm/circuit_d13.py` at 92b81d3. Comparison: D4b
`D:\PP\cell-place-memory\results\pipeline_check\w1_s101_main_d4b.json` and `.t7.json`.
No run, no code edit, no state-changing git command. No sealed recall file was opened. No recall quantity was computed
(the run file holds event and item probes; none were read for a score).

## Verdict

**PASS on all three D13 item 4 decision items, confirmed by independent recomputation.** Five of the seven checkable
item 7 predictions hit. Two missed: set 4 at a bound (6.83% against under 5%) and ensemble/other (1.44 against 0.85 to
1.0). Compared with D4b, D13 fixes the two things that failed D4b: the bound fraction and the day-38 per-cue floor. It
also stops the CA3i rise. The margin on the per-cue floor is thin (7 cells), and days 39 to 48 show a slow tail
drift (more set-4 weights at 0, more silent CA3 cells). No item 9 failure mode is near.

## 1. Integrity

| Check | Result |
|---|---|
| Version | I rebuilt `version()` from the six files on disk. It gives 80c1c1fa..., which equals the run's `a0.d13_version` and the verdict's `version`. `git diff 92b81d3 HEAD -- cpm a0 tune` is empty (0ea3a28 changed only TUNING_LOG). Params sha256 ce6552a0... matches. |
| 48 days complete | 48 rate records (days 1 to 48), 48 daily reports, 24 place probes on each of days 38 to 48. Log ends `decision_pass: true`, `exit 0`. No error, traceback or warning text. sim 7142 s, wall 3465 s, peak 349 MB. |
| Days 1 to 4 = D13b smoke s101 | Rates, G1 records, daily reports (per-cell arrays included), probes (114) and r0 are all equal to `smoke_w1_s101.json` (80c1c1fa). Rates and probes also equal the original D13 smoke (d8b96d72). |
| Day 1 = D4b | All seven layer rates are identical. Day 2 differs, as expected: theta is gone, while D4b's theta acts after day 1. |

## 2. Decision items (D13 item 4), recomputed

| Item | Rule | Recomputed | Verdict |
|---|---|---|---|
| Frozen test 7, days 1 to 38 and day-38 probes | Rates: CA3, CA1, ev 0.05 to 20 Hz; DG 0.02 to 2; DGi, CA3i, CA1i 1 to 60; w_max_frac at most 0.20; mean DG active 2 to 10%, mean CA3 active 5 to 30%. D4b extras: no 1 s bin above 50 Hz, no silent layer in a visit window or a day-38 cue, plastic weights within [0, w_max]. | 0 violations, 0 extras. CA3 0.452 to 0.527 Hz; CA3i 7.76 to 10.78; DGi 1.66 to 2.01; CA1i 8.16 to 10.76; ev 0.28 to 4.68; w_max_frac at most 0.0002; max 1 s bin 11.8 Hz; DG active 3.02%, CA3 active 7.49%. | PASS |
| Every day-38 place cue's CA3 fraction in 5 to 30% | 24 of 24 cues | min 5.875% (cue 2, 47 of 800 cells), mean 7.495%, max 9.75% (cue 17); none outside | PASS |
| Set 4 at 0 or 15 mV on day 38, at most 25% | n = 24,137 | at 0: 6.78%; at 15 mV: 0.05%; total 6.83%. The per-cell zero counts sum to the same 6.78%. | PASS |

Note: set 4 is outside `plastic > 0`, so test 7's w_max_frac and [0, w_max] checks do not cover it. Set 4 is held in
[0, 15] by the kernel clip, and the daily min and max confirm 0.0 and 15.0. This is a reading, not a breach.

## 3. Item 7 predictions

| Prediction | Outcome | |
|---|---|---|
| Day 1 identical to D4b | identical | hit |
| CA3 0.40 to 0.60 Hz | 0.452 to 0.527 (days 1 to 38) | hit |
| CA3i 7 to 12 Hz | 7.76 to 10.78 | hit |
| Day-38 per-cue mean 7 to 9% | 7.49% | hit |
| Day-38 per-cue min 5.0 to 6.5% | 5.875% | hit |
| Set 4 at a bound under 5% | 6.83% on day 38 (10.08% on day 48) | **miss** (more weights at 0 than expected) |
| Ensemble/other 0.85 to 1.0 | 1.44 on day 38. Days 3 to 38 range 0.67 to 1.64; days 39 to 48 range 1.18 to 1.37 | **miss** (already recorded at the smoke; noisy) |
| Freeze predictions (main never-true, main true, difference from control, selectivity margin) | not assessable: they need recall scoring, which needs a D10 record | not tested |

## 4. Against D4b (same world, same seed, 48 days)

| Measure | D4b | D13 |
|---|---|---|
| Bound fraction, day 38 | theta 43.9% (days 7/20/48: 30.6/47.8/39.6%), FAIL | set 4 6.83% (day 48: 10.08%) |
| Day-38 per-cue min | 4.875% (cue 23), FAIL | 5.875% |
| Per-cue min, days 38 to 48 | 4.37 to 5.12%; a cue under 5% on 9 of 11 days (up to 6 cues, day 43) | 5.00 to 6.00%; none under 5% |
| Per-cue mean, days 38 to 48 | 6.8 to 7.0% | 7.3 to 7.8% |
| CA3i | 8.95 to max 19.42; 17.74 on day 38 | 8.95 to max 10.78 (day 2); 8.26 on day 38; 7.88 on day 48 |
| CA3 rate, day 38 | 0.70 Hz | 0.48 Hz |
| CA3 cells silent in all visit bins, days 38/48 | 15.1% / 23.1% | 17.5% / 31.9% |

What changed: the per-cell inhibitory rule holds feedback inhibition near its start instead of letting it climb. The
bound saturation of D4b's theta is gone, and the cue floor moved up by about 1 point. The silent-cell tail is no
better than D4b's and is worse by day 48.

## 5. Risks (days 39 to 48 and set 4; reported only, nothing decided on them)

- **Thin floor.** Day 38 min is 47 cells against a floor of 40. Day 43 reaches exactly 5.00% (cue 11, 40 cells), a
  pass only because the rule is inclusive. Other seeds or worlds could fall below it. The smoke already showed day-2
  and day-3 cues under 5% on 3 of 4 seeds.
- **Set 4 at 0 is rising.** 5.2% (day 30), 6.8% (day 38), 9.6% (day 48). That is about 0.24 points a day over days
  30 to 48. A linear extrapolation (an inference) reaches 25% near day 110, far beyond 48 days. The zeros are spread
  across posts (median 1 input at 0 per post, max 18 to 24; correlation with r0 is 0.06 to 0.09).
- **Silent tail grows.** CA3 cells with no waking spike in a day: 40 (day 20), 114 (day 38), 206 (day 48). They are
  mostly low-set-point cells: median r0 0.035 Hz, 64% under 0.06 Hz. Only 3 are silent on every day from 39 to 48.
  The median rate minus r0 drifts from -0.005 (day 20) to -0.041 Hz (day 48). Cells under half their r0 keep set-4
  input near the population mean (4.9 against 5.3 mV), so inhibition onto them is not exhausted. Inference: alpha is
  proportional to r0, so the restoring force is weakest for the cells with the lowest set points. This is a built-in
  limit of own set points measured over 2 days, not a fault.
- **Item 9 modes.** (1) Per-cue under 5% with set 4 at 0 for the losing cells: absent (no cue under 5%; losers'
  inhibition not at 0). (2) CA3i above 60 Hz or set 4 at 15 mV over 25%: far (10.8 Hz max; 0.5% at 15 mV max). (3)
  Ensemble/other under 0.85: seen only on days 6 and 8 to 11 (0.67 to 0.82), never after day 11. Per-group ratios on
  day 38 range from 0.19 to 3.45, so the population ratio hides uneven groups. None of the three is approaching on
  these data.

## 6. What it licenses and what it cannot claim

Licenses, in the approved order (plan section 5, steps 6 and 7):

1. Declare A0c as its own deviation before any code or run. It covers the D6h worlds 12, 14, 18, 19 and 22, with
   G1/G2 as in A0b, D12's measure as the exploratory outcome, no recall score, and the A0b controls reused only after
   check 3b. It runs on neura-1 under the existing cloud safety.
2. D13 needs its own D10 record (positive control on 80c1c1fa) before any recall score. The scorer fix in 92b81d3
   (`require_run_version`) refuses any run whose version differs from the D10 record, so D4b's 697c5a79 licence cannot
   leak to D13. The held return route comes after this review, on this version.

Cannot claim:

- that D13 is stable in general. This is one circuit seed, on the tuning world (world 1), which the designers had
  already seen.
- that it passes the smoke as first declared. The D13b gate was a correction made after the smoke result; D13
  stays FAILED at its original smoke gate.
- anything about recall, memory, or the freeze predictions.
- any test 7 result for Stage A (D6 stands).

Sentence the project may write:

"On circuit version 80c1c1fa (D13, code 92b81d3), one 48-day run on world 1 with circuit seed 101 passed the declared
D13 item 4 decision. There was no frozen test 7 violation on days 1 to 38. Every day-38 place cue's CA3 active
fraction was inside 5 to 30% (minimum 5.875%, mean 7.49%), and 6.83% of set-4 weights were at a bound on day 38
(limit 25%). This is a stability result for one seed on the tuning world, reached after a smoke gate corrected post
hoc (D13b; D13 stays FAILED at its original smoke gate); no recall was scored and none is claimed."
