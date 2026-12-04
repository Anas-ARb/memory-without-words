# Item 67c report (SUPPLEMENTARY, offline, 0 EUR): over the 38 gateable recalls, pct 0.60 passes the supplementary line 4 of 5 (s128 strict 0.846 fails); every engaged recall raised recall; false alarms differ from other engaged recalls mostly by a larger recalled set (F1)

Written 2026-11-19 21:01 PC clock. Declaration audits/2026-11-19_item67c_declared.md (db2316f, before any number); scorer a0/score67c.py; scores audits/scores/2026-11-19/score67c.json. No run, 0 EUR. **Supplementary, added after seeing Item 67 / 67b; the official (b) stays as scored: wave 1 0 of 5, wave 2 3 of 5.**
- TODAY (19 Nov): 1.36 EUR (unchanged). CUMULATIVE: about 19.39 EUR.
- Data check: all 48 trials matched on every seed and wave (0 mismatched); 38 post-warm-up trials each.

## 1. Post-warm-up re-score (38 trials; SUPPLEMENTARY LINE gain >= +0.05 AND strict >= 0.88 on >= 4 of 5)
| seed | pct 0.30: gain / strict / fires / false alarms | passes | pct 0.60: gain / strict / fires / false alarms | passes |
|---|---|---|---|---|
| w1170 s117 | +0.011 / 0.940 / 0.105 / 0.000 | no | +0.056 / 0.926 / 0.474 / 0.118 | yes |
| w1170 s119 | +0.029 / 0.937 / 0.263 / 0.000 | no | +0.086 / 0.922 / 0.632 / 0.300 | yes |
| w1001 s128 | +0.052 / 0.911 / 0.368 / 0.167 | yes | +0.088 / **0.846** / 0.737 / 0.625 | **no** (strict) |
| w1001 s127 | +0.010 / 0.924 / 0.105 / 0.000 | no | +0.076 / 0.910 / 0.447 / 0.059 | yes |
| w1170 s120 | +0.035 / 0.949 / 0.263 / 0.000 | no | +0.089 / 0.920 / 0.737 / 0.588 | yes |
- **pct 0.30: 1 of 5, OUT. pct 0.60: 4 of 5, IN (supplementary only).** Median stage-1 recall for the false-alarm cut: 0.467 (both waves; stage 1 is the same low-state recall).
- Removing warm-up lifts the gain by about 48/38 = 1.26x (s117 +0.046 -> +0.056), enough to put s117 over +0.05; s128 fails on strict either way.

## 2. The engagement dial in one table (official 48-trial gain; strict loss = L1 strict - gated strict)
| seed | gain 0.30 -> 0.60 | strict loss 0.30 -> 0.60 | wrong-place firing 0.30 -> 0.60 | highest monitor-driven G2 0.30 -> 0.60 (line 1.25) |
|---|---|---|---|---|
| w1170 s117 | +0.010 -> +0.046 | 0.001 -> 0.013 | 0.04 -> 0.29 | 1.039 -> 1.122 |
| w1170 s119 | +0.025 -> +0.072 | 0.002 -> 0.017 | 0.17 -> 0.25 | 0.891 -> 0.908 |
| w1001 s128 | +0.047 -> +0.076 | 0.007 -> **0.060** | 0.42 -> 0.63 | 0.996 -> 1.016 |
| w1001 s127 | +0.008 -> +0.058 | 0.001 -> 0.012 | 0.25 -> 0.46 | 0.819 -> 0.871 |
| w1170 s120 | +0.030 -> +0.077 | 0.003 -> 0.032 | 0.08 -> 0.21 | 0.941 -> 1.088 |
- Reading: doubling engagement roughly doubles to quintuples the gain; the strict cost is small (0.012 to 0.032) except on s128 (0.060), the seed whose low-state recall is already the highest (L1 0.551). The guard moves little.

## 3. Useful engaged recalls vs false alarms (F4 and F1 of Item 66; report only)
- **Every engaged recall raised recall** (both waves, all seeds: useful = fired; "fired_neither" = 0). So every declared false alarm is also a useful recall: all false alarms are inside the useful set (overlap = all of them). The cost of a false alarm is strict, not recall.
| wave | seed | useful engaged: n / F4 med / F1 med | false alarms: n / F4 med / F1 med |
|---|---|---|---|
| 0.30 | s117 / s119 / s127 / s120 | 4, 10, 4, 10 / 0.58, 0.57, 0.63, 0.59 / 1.14, 1.16, 1.20, 1.17 | 0 on each |
| 0.30 | s128 | 14 / 0.486 / 1.27 | 4 / 0.453 / 1.84 |
| 0.60 | s117 | 18 / 0.524 / 1.19 | 2 / 0.475 / 1.40 |
| 0.60 | s119 | 24 / 0.520 / 1.28 | 6 / 0.490 / 1.94 |
| 0.60 | s128 | 28 / 0.444 / 1.49 | 15 / 0.434 / 1.80 |
| 0.60 | s127 | 17 / 0.544 / 1.22 | 1 / 0.472 / 1.31 |
| 0.60 | s120 | 28 / 0.533 / 1.32 | 10 / 0.508 / 1.67 |
- Pooled F4: false alarms median 0.467 (n 38) vs useful engaged 0.527 (n 157 recalls, the false alarms included).
- What separates them, per seed: false alarms have a **larger recalled set relative to the cue (F1 1.31 to 1.94 vs 1.14 to 1.49 for useful engaged recalls)**, on every seed with false alarms; F4 is only slightly lower (by 0.01 to 0.07). F1 is the Item 66 purity feature, which the gate does not use. Report only; no design proposed by the agent.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | SUPPLEMENTARY LINE at pct 0.60 passes | 0.40 | 1 (4 of 5) | 0.36 |
| 2 | s128 still under strict 0.88 post-warm-up | 0.70 | 1 (0.846) | 0.09 |
| 3 | false-alarm recalls have lower F4 than useful engaged recalls | 0.35 | 1 (0.467 vs 0.527) | 0.4225 |
Mean: (0.36 + 0.09 + 0.4225) / 3 = 0.291.
