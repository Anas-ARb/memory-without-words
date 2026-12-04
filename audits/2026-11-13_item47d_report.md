# Item 47d report: se plus overlap depression (`sd50`, reviewer candidate (c)), the ONE fix

Declared in audits/2026-11-13_item47d_declared.md before any run. Scorer a0/score47d.py (dry-run on a mock before results). Output audits/scores/2026-11-13/score47d.json.
- Wave commit 6cdd2ae: 8 jobs on one server, 02:16 to 03:12, plus 1 PC job (w1170 s120).
- The 1% gate was identical to 47b in both arms.
- Tripwires and the reviewer's early stop were quiet:
  - day-3 CA3 ratio 1.014;
  - first job recruited 0.691, strict 0.931;
  - danger G2 on s119 0.892 and s128 0.961, so no stop.

## Result: recall kept in full, the place guard still FAILS (D3 13 of 18). Gate work stops (reviewer rule (5))

| Line | Measure | Ref | se (47b/c) | sd50 | Diff sd50 - ref | Pass line | Verdict |
|---|---|---|---|---|---|---|---|
| D1 | recruited | 0.532 | 0.662 | **0.664** | +0.132 +- 0.013, up on **9 of 9** | > 2 SE and >= 7 of 9 | **PASS (IN)** |
| D2 | strict | 0.932 | 0.923 | **0.929** | -0.003 +- 0.007 | >= 0.90 | **PASS (IN)** |
| D3 | G2 core off-place / IL | 18 of 18 | 12 of 18 | **13 of 18** | | >= 15 of 18 | **FAIL (OUT)** |
| D4 | w1170 recruited | 0.483 | 0.602 | **0.603** | +0.120 +- 0.015 | >= 0.50 | **PASS (IN)** |
| K watch | CA3 d5 / ref - 1; CA3i ratio | | | +1.9% +- 0.6%; 1.04 to 1.14 | | +-5%; [0.5, 2] | **PASS (IN)** |

- **Recall kept:** (sd50 - ref) / (se - ref) = **1.07 +- 0.11**. The fix costs no recall.
- **G2 above 1.25 (5):**
  - w1001 s127 danger 1.329;
  - w1170 s117 danger 1.639, s119 bite 1.265, s119 danger 1.486, s120 danger 1.445.
  - 4 of the 5 are danger. The w1001 s119 and s128 danger values that failed in 47c are now in range (0.892, 0.961).
- **The fix acted, but narrowly:** 151 to 1074 depressed synapses per seed, against 12 500 to 17 800 passed raises (about 1 to 7%). false_strict 18.0 (se) -> 16.5 (ref 15.0).

## What the 18 G2 values say (0 EUR analysis of the 47c and 47d score files)

| Arm | Mean G2 | SD across memory-seeds | In range |
|---|---|---|---|
| reference | 0.835 | 0.153 | 18 of 18 |
| se | 1.103 | 0.294 | 12 of 18 |
| sd50 | 1.083 | 0.259 | 13 of 18 |

- **sd50 minus se, per memory-seed: -0.020 +- 0.069** (mean +- SE, n = 18). The fix did **not** lower G2 on average.
  - The change per memory-seed has an SD of 0.29, moving both ways (s119 danger -0.57, s120 danger +0.38).
  - So 13 vs 12 of 18 is noise. The fix moved which memory-seeds fail, not how many.
- **se's real cost:** it raises the mean core off-place gain by about +0.27 (0.835 -> 1.10) and doubles its spread.
- **What the guard needs, under this noise** (normal model, pooled SD 0.235, 18 memory-seeds):

| Arm mean G2 | P(memory-seed in range) | P(>= 15 of 18) |
|---|---|---|
| 0.90 | 0.93 | 0.97 |
| 0.95 | 0.90 | 0.90 |
| 1.00 | 0.86 | 0.75 |
| 1.10 (se, sd50) | 0.74 | 0.27 |

  - A learning-side arm needs its mean G2 back to about **0.95 or lower**, cutting at least 0.15 of se's +0.27, to pass reliably.
  - Gate-side changes that touch a few % of raises cannot do that. They shuffle the per-memory values (SD 0.29) without moving the mean.
- **Reading:**
  - The off-place spread is a property of the whole strengthened core's gain, not of a few bridge synapses.
  - This supports the research's main point: gain limits work; pairing rules do not.

## Brier

| # | Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|---|
| 1 | PC code checks pass | 0.85 | yes | 0.0225 |
| 2 | No tripwire or early stop | 0.75 | yes | 0.0625 |
| 3 | D1 | 0.70 | yes | 0.0900 |
| 4 | D2 | 0.75 | yes | 0.0625 |
| 5 | D3 | 0.40 | no | 0.1600 |
| 6 | D4 | 0.50 | yes | 0.2500 |
| 7 | K watch | 0.90 | yes | 0.0100 |
| 8 | D1 to D4 all pass | 0.20 | no | 0.0400 |
| 9 | Recall kept >= 0.5 | 0.50 | yes (1.07) | 0.2500 |

Sum 0.9475 / 9 = **Brier 0.105**.

## Cost

| Part | Arithmetic | EUR |
|---|---|---|
| 47d wave | server about 02:11 to 03:14 = 1.05 h x 0.2452 (launcher: 1.02 h, 0.25) | **0.26** (cap 0.40, IN) |
| PC job w1170 s120 | PC | 0.00 |

- **TODAY (13 Nov):** 0.54 + 0.26 = **0.80 EUR**.
- **CUMULATIVE** since 11 Nov: about 16.65 + 0.26 = **16.91 EUR**.

## Rule (5): gate work stops. ONE proposal for what the guard needs (0 EUR, not run, for the reviewer)
- **Proposal: a recall-side gain limit, global CA3 feedback inhibition on the se arm.** One knob, the existing `--w-ca3i-ca3` (now 6.0), raised once to a value chosen BEFORE any run by a declared rule.
  - **Why this one:** the analysis above shows the guard needs the core's mean off-place gain back to about 0.95 (from 1.10). Uniform or divisive feedback inhibition is the gain limit in all three working models the research found (Li 2024, Solstad 2014, Milstein 2021).
  - It acts on the whole core's gain at recall, which is what se raised. It is the opposite end of the 47a drive look, where weaker CA3 -> CA3i drive bought recall with precision.
- **Expected trade:** recall falls back part of the way. Success is G2 >= 15 of 18 with recruited still > ref by 2 SE.
  - The 47a drive table suggests the two move together. Whether a value exists that gives both is not known, and only a run can tell.
- **How the value would be picked (declared rule, no tuning on results):**
  - choose the w-ca3i-ca3 value whose CA3 day-5 rate on the reference arm equals the reference's minus se's +2% CA3 rise; or
  - two values bracketing it, as two arms in one wave of 2 x 9 jobs (two servers, about 0.55 EUR). That needs a new cap from the owner.
- **Stated plainly:**
  - This is a model change, not a gate change, so it needs the owner's or reviewer's approval.
  - Nothing is run.
  - se and sd50 stay NOT adopted.
