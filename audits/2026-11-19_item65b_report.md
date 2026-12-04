# Item 65b report: both output rules FAIL MAIN and SECONDARY (0 of 5); controls clean. The training episodes are the limit: over half of each encoding-visit pattern is non-memory cells, and the memory's own visits overlap too little for the layer to learn what to remove

Written 2026-11-19 10:44 PC clock. Declaration audits/2026-11-19_item65b_declared.md (c56b7b8); code a0/cortex65b.py (b904c11), both before any number. Scores audits/scores/2026-11-19/cortex65b.json. One low-priority PC process.
Cost: 0 EUR. **TODAY (19 Nov): 0.51 EUR (Item 64; Item 64b reported separately). CUMULATIVE: about 18.54 EUR.**

## Results (recall / strict per seed; L1 reference: 0.504 / 0.960, 0.538 / 0.951, 0.658 / 0.925, 0.523 / 0.925, 0.486 / 0.956)
| seed | MAIN input (Item 64) | V1 clean-only on MAIN | V2 size-matched on MAIN | V1 on L1 | V2 on L1 | V2 shuffled | V2 random |
|---|---|---|---|---|---|---|---|
| w1170 s117 | 0.698 / 0.820 | 0.698 / 0.820 | 0.708 / 0.726 | 0.504 / 0.961 | 0.598 / 0.818 | 0.017 / 0.333 | 0.034 / 0.339 |
| w1170 s119 | 0.756 / 0.834 | 0.757 / 0.834 | 0.662 / 0.698 | 0.538 / 0.950 | 0.593 / 0.799 | 0.030 / 0.336 | 0.036 / 0.336 |
| w1001 s128 | 0.872 / 0.813 | 0.872 / 0.813 | 0.704 / 0.658 | 0.658 / 0.926 | 0.654 / 0.774 | 0.047 / 0.320 | 0.014 / 0.308 |
| w1001 s127 | 0.746 / 0.811 | 0.746 / 0.811 | 0.715 / 0.704 | 0.523 / 0.925 | 0.650 / 0.825 | 0.025 / 0.326 | 0.009 / 0.322 |
| w1170 s120 | 0.715 / 0.857 | 0.715 / 0.857 | 0.723 / 0.757 | 0.486 / 0.957 | 0.633 / 0.856 | 0.019 / 0.341 | 0.033 / 0.346 |

## Lines (unchanged from Item 65)
- **V1 MAIN 0 of 5, V1 SECONDARY 0 of 5. FAIL.** **V2 MAIN 0 of 5, V2 SECONDARY 0 of 5. FAIL.** Controls: shuffled 0, random 0 for both variants: CLEAN. (V1's controls equal its MAIN output because V1 removed nothing; they do not pass.)

## Why V1 removed nothing (q* = 0 on every seed and memory)
- The cleanup strength was learned, as declared, by leave-one-out denoising on the memory's own encoding visits. On w1170 s117 the held-out Jaccard falls from q = 0 upwards for both memories (bite 0.666 at q = 0 down to 0.455 at q = 0.5; danger 0.667 down to 0.478), so the rule picks q* = 0.
- Cause: the memory's encoding visits are too different from each other to predict a left-out one (pairwise Jaccard of the visits 0.12 to 0.56; 226 to 807 active cells per visit). The learned field cannot tell the injected random cells from a visit's own true but unique cells, so any removal costs more true cells than false ones. The rule behaved correctly; the training episodes carry too little of the memory to learn from.

## What V2 did (means per trial, MAIN input)
| seed | removed | of removed, non-core | added | of added, core |
|---|---|---|---|---|
| w1170 s117 | 63.0 | 0.69 | 100.3 | 0.22 |
| w1170 s119 | 59.5 | 0.65 | 95.8 | 0.09 |
| w1001 s128 | 69.8 | 0.63 | 107.5 | 0.05 |
| w1001 s127 | 50.3 | 0.68 | 85.0 | 0.14 |
| w1170 s120 | 45.3 | 0.69 | 80.5 | 0.19 |
- Removal is again right about 2 times in 3, but the replacements are mostly non-core (5 to 22% core), so strict falls to 0.66 to 0.76. The output is slightly larger than the input because the cued cells stay on top of the k winners (as declared).

## Training-pattern content (declared report; core labels used only here)
- Share of each encoding-visit training pattern that is outside the memory's true core: **0.51 to 0.56** (per seed: 0.549, 0.533, 0.533, 0.562, 0.511). More than half of what the cortex learns from is the place and other activity, not the memory; with the saved logs these cells cannot be separated from the memory's own cells without using the labels.

## Reading rule (declared): neither passes, controls clean -> the whole-visit training pattern is the limit
- Next (the reviewer's step): save replay-like memory activity (a save-only change) so a cortex-like layer can learn from the memory's own reactivations, then the Opus helper. Nothing started.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | V1 MAIN | 0.35 | 0 | 0.1225 |
| 2 | V2 MAIN | 0.30 | 0 | 0.09 |
| 3 | either variant SECONDARY | 0.20 | 0 | 0.04 |
| 4 | a control passes MAIN on >= 2 seeds | 0.10 | 0 | 0.01 |
Mean: (0.1225 + 0.09 + 0.04 + 0.01) / 4 = 0.066.
