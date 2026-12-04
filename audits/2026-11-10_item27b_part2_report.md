# Item 27b part 2 report: line 8 (update on recall) on the label-free arms

2026-11-10 03:15. Wave i27g on neura-1: the second attempt, on commit 48f87ad9, the code that saved the states. 64 of 64 jobs, 0 tracebacks, 0.22 EUR. The first attempt (i27f) failed on the code mismatch and cost 0.08 EUR. Scores: audits/scores/2026-11-10/item27b_line8.json (scratchpad rcu27.py, adapted from a0/rcu_eval.py).

Design:
- Each job resumes the day-5 save of its own arm.
- One recall, either P (plateau at D36a's chance) or C (the no-plateau control), cued on bite or on danger.
- Seeds 115 to 122.
- "Before" is the save run itself.

## Line 8, K6 (reference arm)

| | P (recall plateau) | C (control) | Line |
|---|---|---|---|
| Cued recruited, before -> after (16 jobs) | 0.623 -> 0.629; change +0.006 (SD 0.011, -0.022 to +0.033) | 0.623 -> 0.625; change +0.002 (SD 0.008) | not lower: **IN** |
| Cued strict after | 0.906 | 0.906 | >= 0.9: **IN** |
| Other memory recruited, change | +0.003 | +0.002 | unchanged: **IN** |
| G2 of the cued memory (seeds 115-120) | **10 of 12 OUT** (s118 danger 1.29, s119 bite 1.27) | 10 of 12 (s117 danger 1.65, s119 bite 1.27) | all IN: **FAIL** |
| Raises per job; plateau cells | 36.4; 11.1 | 0; 0 | reported |

Raises by source, P, all 16 jobs:
- presynaptic cell in the cue: 351;
- presynaptic cell in the uncued core: 209;
- elsewhere: 22;
- postsynaptic cell also in the other core: 356.

**K6: line 8 FAIL on G2.** The other three lines are met. Readings:
- **s119 bite** was already OUT before the recall (1.36 in Item 26's run, which the save run reproduces). The recall lowers it to 1.27 under both P and C, but it stays OUT.
- **s118 danger** goes just OUT under P (1.29). This is the one OUT case the plateau itself causes.
- **The control has an OUT case of its own** (s117 danger 1.65), so a recall episode without plateaus can also move G2.
- **No measurable update:** the recruited gain from P (+0.006) is inside the jobs' spread and close to C's +0.002. As in line 8b, the safe dose gives no measurable update.

## Line 8, K5 (on record)

| | P | C | Line |
|---|---|---|---|
| Cued recruited, before -> after | 0.774 -> 0.775 (+0.001) | 0.774 -> 0.778 (+0.004) | IN |
| Cued strict after | **0.875 OUT** | 0.873 | >= 0.9: **FAIL** |
| G2 of the cued memory | **4 of 12 OUT** (up to 1.98) | 9 of 12 | **FAIL** |
| Raises per job; plateau cells | 62.4; 14.1 | 0; 0 | |

**K5: line 8 FAIL** on strict, which was already 0.873 before the recall, and on G2. The plateau makes G2 worse: 4 of 12 under P against 9 of 12 under C.

## Item 27b summary

| Line | K6 (reference) | K5 |
|---|---|---|
| Flag-off resume identity | PASS (277 of 277) | PASS (277 of 277) |
| Line 9, world 1170 | FAIL on G2 (3 of 8) | FAIL on G2 (2 of 8) and g1 (3 of 4) |
| Line 8, update on recall | FAIL on G2 (10 of 12); no measurable gain | FAIL on strict and G2 (4 of 12) |
| IL 119/120; Items 25/26 G2 re-score | K6 3 of 4 | K5 2 of 4 |

Every K6 failure in 27b is G2, the core firing off its own place. Item 30 targets exactly this; 30a found no single separating factor, so 30b tests the level levers.

## Brier, all 6 predictions

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| Flag-off identical and resume bit-identical on both arms | 0.85 | 1 | 0.023 |
| Line 8 passes on K6 | 0.40 | 0 | 0.160 |
| Line 8 passes on K5 | 0.30 | 0 | 0.090 |
| Line 9 passes on K6 | 0.35 | 0 | 0.123 |
| Line 9 passes on K5 | 0.20 | 0 | 0.040 |
| K6 G2 IN on 119 and 120 (4 of 4) | 0.60 | 0 | 0.360 |

Mean 0.133.

## Cost
Item 27b in total: i27 2.06, i27f 0.08 (failed), i27g 0.22, so 2.36 EUR over three waves, each under its own 2 EUR cap. i27 went 0.06 over its cap because of the pull and snapshot after the cut. Day total 6.00 EUR.

## Status
Item 27b DONE. K6 stays the reference arm. Next: Item 29 (mixed rule, unseen seeds 121 to 124), then 30b.
