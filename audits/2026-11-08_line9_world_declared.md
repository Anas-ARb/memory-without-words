# Item 13, line 9: the reference arm on a second life. Declared before any run (2026-11-08)

Arm g66d50 with the memory-level gate **[ORACLE]**. Lines as D50.

## Which world, and do bite@4 and danger@1 exist there?

- **World 9003: no.** It has no bite@4 and no danger@1 core. Its nearest are bite@14 (2 visits, days 2 and 4) and danger@22 (1 visit). Place 4 has only 2 visits on days 1 to 4; place 1 has 4.
  - Using 9003 as it is would test weaker memories (1 or 2 visits, against 4), so a failure would be ambiguous.
  - The cue tests also hard-code bite@4 and danger@1 in 5 modules (`cue30`, `pc1`, `bs0`, `cp2`, `tc`).
- **Chosen instead: a new repeat world 1170, built exactly as world 1001 was built from world 1** (`a0/world_repeat2.py`).
  - Base life 170 is the first valid world in a scan of seeds 2 to 399 and 9004 to 9099. 289 valid, 205 rejected by `cpm.world.build`'s own checks.
  - The rule was that place 4 and place 1 are each visited on every day 1 to 4. Hits: 170, 270, 389.
  - bite at place 4 and danger at place 1 are added to every visit of days 1 to 4, as in 1001. Everything else is world 170's own life.
  - w["seed"] = 170, so the D36a pools and draws differ from world 1.
- **So the cue test is unchanged:** bite@4 and danger@1, 4 visits each, no probe code changed.
- **What differs from 1001:**
  - 54 visits (1001: 58); 30 memory-places (32).
  - bite@4 shares 3 visits with talk:gerd (1001: talk:mara once). danger@1 shares visits with sale and talk:nell (1001: sale).
  - The other memories are different: meal@19 has 6 visits, and there are talk:gerd@4, talk:nell@19 and others.
- **Files:** `results/worlds/w1170.pkl` and `w170.pkl`, with manifest entries (sha256 a167d18b... for 1170). The old entries are unchanged.

## Wave (one cpx62, 16 jobs, 20 s stagger, exact stream)

| Arm | Flags | Seeds | Jobs |
|---|---|---|---|
| a: g66d50 | `--cf g66d50 --cap 12 --memory-gate --tc s3 --cue30` | 115 to 122 | 8 |
| c: g1 control | `--cf g1 --cap 12 --ref-arm g66d50` (same probes) | 115 to 118 | 4 |
| i: IL for the gates | `--cf g66`, as `a0/il_cloud.sh` arm a | 115 to 118 | 4 |

- All arms: `--world 1170 --days 5 --rp --iltd --pc1`.
- Expected about 1.0 h (D50: 0.98 h for 16 jobs) x 0.2452 EUR/h = about 0.25 EUR, plus boot. Cap 2 EUR.
- **PC alternative:** 16 jobs, 3 at a time x about 31 min = about 2.8 h, far slower, so the server.
- **Preflight:** 1% smokes from a clean export for arms a, c and i.

## Lines (as D50, `a0/mg12_eval.py` scoring)

- **Strict:** recruited >= 0.5 and precision >= 0.9 at x 0.75, plus g1 quiet (g1 mean recruited <= 0.10 and false <= 20).
- **Adjusted:** same-visit and own-other-place cores excused; recruited >= 0.5, precision >= 0.9, plus G1, G2 (8 of 8, <= 1.25 x IL of world 1170) and G3 provisional, plus g1 quiet.
- **Pass** means the mean over 115 to 118 AND the mean over 119 to 122. Gates are on 115 to 118.
- **Core band:** danger@1 240 to 400 cells (mean over 115 to 118).
- **Near-line rule:** within 2 SD (0.042 recruited) of a line, 2 extra exact noise seeds, at most 16 jobs, about 0.25 EUR.
- **Line 9 passes** if strict and adjusted both pass.
- **Reported beside:** per-memory recruited, and the line-7 split by visit (first visit vs later).
- **If it fails:** report and stop. No tuning.

## Predictions

| Prediction | P |
|---|---|
| No runaway in any of the 16 jobs | 0.85 |
| danger@1 core in 240 to 400 cells | 0.65 |
| g1 quiet | 0.85 |
| G1 and G2 8 of 8 | 0.55 |
| Recruited >= 0.5 on both seed groups | 0.45 |
| Strict precision >= 0.9 on both seed groups | 0.60 |
| Adjusted passes (both groups, with gates) | 0.45 |
| Line 9 passes (strict and adjusted) | 0.25 |
| Recency gradient again (first-visit recruited below visit 4 by more than 0.2) | 0.80 |

## Result (server 17:53 to 18:49, job time 0.98 h x 0.2452 EUR/h = about 0.24 EUR; 16 of 16 jobs, no traceback)

### Summary

- **Line 9 FAILS on the gates (G2 7 of 8), and recall is at the line on seeds 119 to 122 (0.490 against 0.5).** On a second life the reference arm behaves much as on world 1001: recall about 0.5, strict precision above 0.9, g1 quiet. It misses in the same place as line 8: one danger core fires too much away from its place (seed 116, 1.385 x IL, line 1.25). **OUT.**
- **Strict:** seeds 115 to 118 recruited 0.521, strict 0.940 **IN**. Seeds 119 to 122 recruited **0.490 (OUT by 0.010, inside the 0.042 near-line band)**, strict 0.925 **IN**. g1 control recruited 0.026, false 1.25 **IN** (quiet).
- **Adjusted:** precision 0.977 / 0.985 **IN**, but the gates fail: G1 8 of 8 **IN**, **G2 7 of 8 OUT**, G3 provisional **IN**.
- **Near-line extra seeds not run.** The near-line rule exists to settle a line that sits within noise. Here it could settle strict only. Adjusted fails on a gate that is measured on seeds 115 to 118 and that extra seeds do not change, so line 9 fails either way. The extra seeds (16 jobs, about 0.25 EUR) were not spent, and strict stays undecided (NEAR). That is the reviewer's call if wanted.
- **Core band:** danger@1 cores 256 / 232 / 267 / 244, mean 249.8 **IN** (240 to 400).
- **Stopped as the item says;** not tuned.

### Table (x 0.75, f = 0.5; D50 on world 1001 beside it)

| | World 1170, 115 to 118 | World 1170, 119 to 122 | D50 world 1001, 115 to 118 / 119 to 122 |
|---|---|---|---|
| Recruited (line 0.5) | 0.521 IN | 0.490 OUT (near) | 0.511 / 0.519 |
| Recruited range | | 0.37 to 0.65 | |
| Strict precision (line 0.9) | 0.940 IN | 0.925 IN (range 0.86 to 0.97) | 0.923 / 0.931 |
| Adjusted precision | 0.977 IN | 0.985 IN | |
| Both strict, items of 8 | 5 | 2 | |

- **Per memory (all 8 seeds):** bite@4 recruited 0.435, strict 0.957. danger@1 recruited 0.576, strict 0.908. So the bite memory is the weaker one on this life (on 1001 both were near 0.5).
- **G1 ratios (<= 1.25):** 0.875 0.782 / 0.786 0.810 / 0.988 0.696 / 0.873 0.755, all IN.
- **G2 ratios (bite, danger per seed 115 to 118; <= 1.25):** 1.202 0.865 / 0.923 **1.385** / 0.809 0.987 / 0.919 0.783.
- **Recency (line 7 split, visit 1 / 2 / 3 / 4, mean of 8 seeds):** 0.416 / 0.445 / 0.528 / 0.748, a gap of 0.332 (world 1001: 0.340 / 0.372). The recency gradient carries over to the new life.

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| No runaway in any of the 16 jobs | 0.85 | TRUE | 0.0225 |
| danger@1 core in 240 to 400 | 0.65 | TRUE (249.8) | 0.1225 |
| g1 quiet | 0.85 | TRUE | 0.0225 |
| G1 and G2 8 of 8 | 0.55 | FALSE (G2 7 of 8) | 0.3025 |
| Recruited >= 0.5 on both groups | 0.45 | FALSE (0.521, 0.490) | 0.2025 |
| Strict >= 0.9 on both groups | 0.60 | TRUE (0.940, 0.925) | 0.16 |
| Adjusted passes | 0.45 | FALSE | 0.2025 |
| Line 9 passes | 0.25 | FALSE | 0.0625 |
| Recency gap over 0.2 | 0.80 | TRUE (0.332) | 0.04 |

Brier = 1.1375 / 9 = **0.126**.

### What it means

- **The reference arm generalises to a second life about as well as it works on the first:** the same recall level, precision and recency gradient, with a different world seed, different other memories and different visit overlaps. **[ORACLE]** (the memory-level gate is still the modelled top-down signal).
- **The weak point is the same on both lives and in line 8: G2, a danger core active away from its place.** One seed of 4 here; 3 of 4 after the recall update. That points at the danger core's place specificity as the common limit. Hypothesis, not tested.
- Scorer: `a0/w2_eval.py`; output `results/w2_cloud/results/w2/evaluate_w2.json`.
