# Item 13, line 8: update on recall, options A and C. Declared before any scored run (2026-11-08)

Approved by the review assistant at 12:55: option A plus option C as the control. Arm g66d50 with the memory-level gate **[ORACLE]**, world 1001, seeds 115 to 122, resumed from the saved day-5 state. Flag `--rcu`, `a0/rcu.py`, Python only, off by default.

## What one recall does (both options)

- **When:** on day 5, right after the lived day and before that day's guard probes. So every day-5 measurement (guard probes, g1, cue30, PC1, keep) sees the updated network, and the D50 scoring and gates apply unchanged.
- **Cue:** cue30's own rep-0 cue at f = 0.5 for one test memory (bite@4 or danger@1). Same subset A, CA3 to CA3i at x 0.75, upper burst schedule (`a0/bs0.py`).
- **Recruited cells R:** a read with plasticity off (`bs0.probe`, circuit fully restored) against the no-cue baseline at the same drive. R = uncued core cells that fire above baseline, exactly as cue30 scores.
- **Recall window:** the same cue again (200 ms pre + 300 ms read), kernel plasticity on, CA3 raster recorded. The dynamic state is restored afterwards as in `bs0.probe`; the weights are kept. CA3 to CA3i is restored exactly, since the x 0.75 drive is a probe setting.
- **Option A [ORACLE], MODEL-ASSUMPTION:**
  - Every cell in R gets one 300 ms plateau at the read onset.
  - Q6b's own update (`q6b._update`: same rule, threshold, cap and depotentiation) runs once on the recorded window.
  - The memory-level gate for the cued memory only: a raise needs a pre cell in the cued core.
  - Two declared departures from encoding:
    - D36a's own law would give no plateau here, because a cell plateaus at most once per memory-place (`~formed`, `a0/d36.py`). So the recall plateau is a new rule: every recruited cell plateaus with probability 1, an upper bound.
    - The recall plateau drives the Q6b update on CA3 to CA3 inputs only. iLTD on the cell's inhibitory inputs is not applied, because it acts only inside a scheduled `c.run` window.
- **Option C (control):** the same window with no plateau. It measures what plasticity-on kernel time alone does.

## Jobs

- **Phase 1:** 8 flag-off jobs (seeds 115 to 122) with `NEURA_SAVE_STATE=5`. Each must equal D50 arm a (bit identity, flag off).
- **Phase 2:** 32 resumed jobs = 8 seeds x {A, C} x {bite, danger}. One memory is recalled per job, and the other test memory is the "other memory" check.
- **Seed 115 phase 1 on the PC** (about 31 min) to test option A at full scale before any server time.
- **Then seeds 116 to 122 and all of phase 2 on one cpx62:** about 45 min + 15 min x 0.2452 EUR/h = about 0.25 EUR.
  - On the PC the rest would be 7 / 3 rounds x 31 min + 32 / 3 x about 6 min = about 160 min. The server saves far more than 15 min.

## Checks before scoring

1. **Flag off:** phase-1 outputs equal D50's on all 8 seeds. Arrays and keep.json exactly; run json floats within 1e-12 relative (PC vs server rounding, as seen in Item 10).
2. **Resume with the flag off equals the save run** (`a0/ckpt.py`; 1% smoke: 30 of 30 items identical).
3. **Option C:** raised = 0 from Q6b (no plateau). Any set-3 weight change is from kernel time and is reported.

## Lines (cued memory, x 0.75, f = 0.5, both cues, mean over 115 to 118 AND 119 to 122)

| # | Line | Rule |
|---|---|---|
| 8a | Recall not lower | Option A recruited >= D50 recruited (the same memory, seeds and cues) |
| 8b | Precision kept | Option A strict precision >= 0.9 |
| 8c | Other memories unchanged | G2 8 of 8 (<= 1.25 x IL), and the other test memory's recruited and strict precision within 2 noise SD (0.042) of D50 |
| 8d | Control is quiet | Option C recruited within 0.042 of D50, and Q6b raised = 0 |

- **Line 8 passes** if 8a to 8d all pass.
- **Reported beside:**
  - raises by source (pre in the cue A, in the uncued core, elsewhere) and raises onto cells shared with another memory's core;
  - the line-7 split after recall (visit 1 vs visit 4 recruited);
  - rep 0 (same cue as the update) and rep 1 (a different cue) separately.

## Predictions

| Prediction | P |
|---|---|
| Phase 1 equals D50 on 8 of 8 seeds | 0.90 |
| Option C changes no recall score by more than 0.01 | 0.85 |
| 8a: option A recruited above D50 | 0.85 |
| 8b: option A strict precision >= 0.9 | 0.55 |
| 8c: other memory within 0.042 and G2 8 of 8 | 0.60 |
| Rep 0 (the same cue) gains more than rep 1 | 0.80 |
| Recency bias deepens: the visit-4 minus visit-1 gap is larger after recall | 0.60 |
| All raises have pre in the cued core (gate) | 0.95 |
| Line 8 passes | 0.35 |

## Result (server rerun 16:10 to 17:39, 1.35 h, about 0.33 EUR; first attempt 0.35 EUR lost in the fetch, see OWNER_QUEUE)

### Summary

- **Line 8 FAILS, on one condition only: G2 for the recalled memory.** Recall with plasticity on (option A) makes the memory easier to recall, and precision stays above 0.9. But a recalled danger core then fires more at places that are not its own: 2.07 / 1.38 / 1.96 x IL on seeds 115 / 116 / 117 (line 1.25). Seed 118 gives 1.18. **OUT.**
- **8a recall not lower:** recruited 0.511 -> 0.587 (seeds 115 to 118) and 0.519 -> 0.581 (119 to 122). **IN.**
- **8b precision kept:** strict 0.923 -> 0.933 and 0.931 -> 0.941. **IN.**
- **8c other memories:** the other test memory's recruited moves by -0.000 / -0.003 and strict precision by -0.019 / -0.018 (allowed 0.042), and its G2 stays at 0.72 to 0.95. **IN.** But G2 over all 16 memory-seeds is 13 of 16, which fails the declared "G2 8 of 8". All 3 misses are danger, recalled.
- **8d control:** option C moves recruited by +0.003 / +0.001 and strict by +0.002 / +0.002, with no Q6b raise. G2 is 16 of 16. **IN.**
- **Stopped as the item says;** not tuned.
- **Checks:**
  - Phase 1 equals D50 arm a on 8 of 8 seeds (274 of 274 items each, exact).
  - The flag-off resume equals the save run (274 of 274).
  - No traceback; 32 of 32 jobs.

### Table (cued memory, x 0.75, f = 0.5, mean of bite-cued and danger-cued jobs)

| Option | Seeds | Recruited before -> after | Strict before -> after | Rep 0 (same cue) | Rep 1 (other cue) | G2 (cued + other, <= 1.25) |
|---|---|---|---|---|---|---|
| A | 115 to 118 | 0.511 -> 0.587 | 0.923 -> 0.933 | 0.488 -> 0.582 | 0.534 -> 0.591 | 13 of 16 |
| A | 119 to 122 | 0.519 -> 0.581 | 0.931 -> 0.941 | 0.535 -> 0.600 | 0.502 -> 0.563 | (no IL seeds) |
| C | 115 to 118 | 0.511 -> 0.514 | 0.923 -> 0.925 | 0.488 -> 0.492 | 0.534 -> 0.535 | 16 of 16 |
| C | 119 to 122 | 0.519 -> 0.520 | 0.931 -> 0.933 | 0.535 -> 0.537 | 0.502 -> 0.503 | |

**G2 of the recalled memory under option A (D50 before: bite 0.73 to 0.89, danger 0.84 to 0.90):**

| Seed | bite recalled | danger recalled |
|---|---|---|
| 115 | 1.214 | **2.072** |
| 116 | 1.048 | **1.376** |
| 117 | 1.036 | **1.957** |
| 118 | 1.000 | 1.182 |

**Raises (option A, all jobs):**
- 4,919 (seeds 115 to 118) and 5,342 (119 to 122) set-3 inputs raised, none lowered.
- Every raise has its pre cell in the cued core: 77% in the cue, 23% in the uncued core, 0 elsewhere. That is what the gate allows.
- 34% of the raises land on cells that are also in another memory's core (1,676 and 1,824).
- Option C: 0 raises. Kernel time alone changes about 410,000 set-3 weights per job by up to about 1.4 (the per-cell sum normalisation), with no effect on the scores beyond 0.003.

**Recency (line 7 split, cued memory, visit 1 / 2 / 3 / 4):**
- Seeds 115 to 118: 0.405 / 0.438 / 0.576 / 0.745 -> 0.467 / 0.499 / 0.666 / 0.833. Gap 0.340 -> 0.366.
- Seeds 119 to 122: 0.404 / 0.429 / 0.550 / 0.776 -> 0.460 / 0.493 / 0.639 / 0.825. Gap 0.372 -> 0.365.
- So every visit gains about 0.06 to 0.09. The recency gap is almost unchanged (+0.026 and -0.007).

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| Phase 1 equals D50 on 8 of 8 | 0.90 | TRUE | 0.01 |
| Option C changes no recall score by more than 0.01 | 0.85 | TRUE | 0.0225 |
| 8a: option A recruited above D50 | 0.85 | TRUE | 0.0225 |
| 8b: option A strict >= 0.9 | 0.55 | TRUE | 0.2025 |
| 8c: other memory within 0.042 and G2 8 of 8 | 0.60 | FALSE (G2) | 0.36 |
| Rep 0 gains more than rep 1 | 0.80 | TRUE (both groups) | 0.04 |
| Recency gap larger after recall | 0.60 | TRUE on the pooled mean by 0.01 only (one group up, one down) | 0.16 |
| All raises have pre in the cued core | 0.95 | TRUE | 0.0025 |
| Line 8 passes | 0.35 | FALSE | 0.1225 |

Brier = 0.9425 / 9 = **0.105**.

### What it means

- **Updating on recall works for recall itself:** about +0.07 recruited, precision unchanged or better, other memories untouched. Under the gate assumption, the network strengthens what it recalls without cross-writing. **[ORACLE]**
- **The cost is place specificity:** a strengthened core, danger above all, becomes active at other places. That is the G2 guard firing. Hypothesis, not tested: the upper-bound rule (every recruited cell plateaus, with no iLTD on that cell's inhibition) makes the core too self-exciting.
- **Possible next (owner's call, not run):** recall plateaus with the D36a probability instead of 1, or with iLTD applied too. Either would be a new declaration.
