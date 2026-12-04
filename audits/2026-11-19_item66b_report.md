# Item 66b report (SUPPLEMENTARY to Item 66): GATE-48 on all 48 paired trials per seed passes 3 of 5 (line 4): FAIL. Blocked by w1001 s128 (gain +0.042, the gate rarely fires) and w1170 s120 (the transferred threshold fires too often: strict 0.864, false-alarm rate 0.48)

Written 2026-11-19 10:50 PC clock. Declaration audits/2026-11-19_item66b_declared.md and code a0/gate66b.py (3fcf3f8, before any number). Scores audits/scores/2026-11-19/gate66b.json. The official Item 66 GATE (3 of 5, 4 trials per seed) is unchanged.
Cost: 0 EUR. **TODAY (19 Nov): 0.51 EUR (Item 64; Item 64b reported separately). CUMULATIVE: about 18.54 EUR.**

## GATE-48 (Item 66's feature F4 support_cv and its per-fold thresholds, unchanged; G = 1.5 recall state)
| seed | L1 recall / strict (48 trials) | gated recall / strict (48) | fired | false-alarm rate (fires on above-median trials) | passes | 4-trial values (Item 66) |
|---|---|---|---|---|---|---|
| w1170 s117 | 0.395 / 0.938 | 0.504 / 0.913 | 21 of 48 | 0.000 (of 21) | yes | 0.558 / 0.918 |
| w1170 s119 | 0.427 / 0.934 | 0.559 / 0.910 | 24 of 48 | 0.042 (of 24) | yes | 0.596 / 0.920 |
| w1001 s128 | 0.551 / 0.923 | 0.593 / 0.915 | 7 of 48 | 0.000 (of 31) | **no** (gain +0.042) | 0.658 / 0.926 |
| w1001 s127 | 0.419 / 0.925 | 0.552 / 0.886 | 24 of 48 | 0.174 (of 23) | yes | 0.642 / 0.866 |
| w1170 s120 | 0.388 / 0.951 | 0.555 / 0.864 | 33 of 48 | **0.476** (of 21) | **no** (strict 0.864) | 0.596 / 0.908 |
- Median low-state recall over all 240 trials (the false-alarm cut): 0.439.
- **Line GATE-48 (>= 4 of 5): 3 of 5. FAIL.** Different seeds fail than in the 4-trial test: s127 passes here (0.886), s120 fails here.

## What blocks it (per seed)
- **w1001 s128:** its low-state recall is already high (0.551 over 48 trials), so the monitor says "incomplete" on only 7 of 48 trials; the gated gain is +0.042, just under +0.05. Not excluded.
- **w1170 s120:** the threshold transferred from the other four seeds fits this seed badly: the gate fires on 33 of 48 trials, including 10 of its 21 above-median trials (false-alarm rate 0.476), and the extra recall-state trials bring strict down to 0.864.
- The per-seed thresholds were all close (-0.487 to -0.493 in F4 units), so the misfit is the seed's feature distribution, not a different threshold.

## Reading rule (declared): GATE-48 fails -> report per seed what blocks it; the reviewer uses the Opus helper
- Stated as found: on 3 seeds the gated recall state keeps strict >= 0.88 with gains of +0.11 to +0.13; on 2 seeds one threshold for all seeds is either too strict (s128) or too loose (s120). A per-seed (per-character) calibration of the monitor would be a new design and is not tested here.

## Second row (smaller G): pending Item 64b; added later as a one-line amendment.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | GATE-48 passes | 0.50 | 0 (3 of 5) | 0.25 |
| 2 | no seed has a false-alarm rate above 0.15 | 0.65 | 0 (s127 0.174, s120 0.476) | 0.4225 |
Mean: (0.25 + 0.4225) / 2 = 0.336.

## Amendment (smaller-G row, as declared): GATE-48 with Item 64b's recall state, 4 seeds, line >= 3 of 4
- G = 1.25: 3 of 4 PASS (s117 0.395 -> 0.450 strict 0.928; s119 0.427 -> 0.499 strict 0.925; s127 0.419 -> 0.496 strict 0.907; s128 gain +0.020 fails). G = 1.15: 0 of 4 (gains +0.013 to +0.049, strict 0.91 to 0.93). Details in audits/2026-11-19_item64b_report.md.
