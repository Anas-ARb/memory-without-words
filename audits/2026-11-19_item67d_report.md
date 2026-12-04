# Item 67d report (SUPPLEMENTARY, offline, 0 EUR): the two-feature gate (F4 percentile AND F1 ceiling) meets gain and strict on 4 of 4 seeds and lifts s128 strict 0.846 -> 0.884, but LINE (b) FAILS on its false-alarm clause: s128 0.333 (line 0.30)

Written 2026-11-19 21:04 PC clock. Declaration audits/2026-11-19_item67d_declared.md (f7812ad, before any number); scorer a0/score67d.py; scores audits/scores/2026-11-19/score67d.json. No run, 0 EUR. Supplementary, designed after seeing Items 67 to 67c; official results unchanged.
- TODAY (19 Nov): 1.36 EUR (unchanged). CUMULATIVE: about 19.39 EUR.
- s120 excluded (no Item 64b G = 1.25 pair), as declared.

## Checks (before the result)
- 0 trials dropped on every seed (48 of 48 paired).
- (i) F4 from the saved arrays equals the in-circuit gate log F4 of Item 67b: max abs difference 4.9e-7 to 5.0e-7 (log rounding to 6 decimals).
- (ii) the F4-only simulation at p 0.60 reproduces the Item 67b in-circuit fire decisions on every trial of all 4 seeds.
- (iii) on every fired trial the Item 64b boosted counts equal the Item 67b stage-2 counts.
- So this offline gate is the in-circuit gate exactly, apart from the F1 term.

## Results (38 post-warm-up trials; side by side; F1 ceiling c = 1.25 x the other seeds' median F1)
| seed | c | two-feature: gain / strict / fires / false alarms | meets gain+strict | F4-only (pct 0.60): gain / strict / fires / false alarms |
|---|---|---|---|---|
| w1170 s117 | 1.878 | +0.056 / 0.926 / 0.474 / 0.125 | yes | identical (no engaged trial above c) |
| w1170 s119 | 1.846 | +0.075 / 0.930 / 0.526 / 0.158 | yes | +0.086 / 0.922 / 0.632 / 0.263 |
| w1001 s128 | 1.828 | +0.063 / **0.884** / 0.500 / **0.333** (8 of 24) | yes | +0.088 / 0.846 / 0.737 / 0.625 |
| w1001 s127 | 1.833 | +0.073 / 0.911 / 0.421 / 0.059 | yes | +0.076 / 0.910 / 0.447 / 0.059 |
- Over all 48 trials (warm-up unboosted), two-feature: gain +0.046 / +0.060 / +0.052 / +0.054; strict 0.925 / 0.926 / 0.898 / 0.914.
- Median stage-1 recall for the false-alarm cut: 0.474 (4 seeds, post-warm-up).

## LINE (b), supplementary
- gain >= +0.05 AND strict >= 0.88 post-warm-up: **4 of 4 seeds (needs 3): IN.**
- false-alarm rate <= 0.30 on every seed: **s128 0.333: OUT** (8 fires on 24 high-recall trials; 7 would have been 0.292).
- **LINE (b): FAIL.** (F4-only on the same trials: 3 of 4 meet gain+strict; false alarms 0.625 on s128 and 0.263 on s119.)

## Reading
- Declared rule: (b) fails -> pct 0.60 F4-only stays the best in-circuit gate; reported; the reviewer asks the owner whether to adopt it as v1. Applied as written; no change to c, p or the line.
- Facts for that decision, reported not redefined: the F1 ceiling does what Item 67c pointed to. It cuts s128's false alarms by about half (0.625 -> 0.333) and lifts its strict over the line (0.846 -> 0.884) at a gain cost of 0.025, and costs s119 0.011 gain; s117 and s127 are almost untouched. The single miss is one trial over the false-alarm clause on one seed.
- Every engaged recall still raised recall (as Item 67c); the false-alarm clause counts engagements on already-good recalls, whose cost shows in strict, which here stays over 0.88.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | line (b) passes | 0.35 | 0 | 0.1225 |
| 2 | s128 strict >= 0.88 under the two-feature gate | 0.50 | 1 (0.884) | 0.25 |
| 3 | s117 recall gain stays >= +0.05 | 0.45 | 1 (+0.056) | 0.3025 |
Mean: (0.1225 + 0.25 + 0.3025) / 3 = 0.225.
