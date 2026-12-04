# Item 19a: the DG chooses the plateau cells (instructive variant), log-only. Declared before looking (2026-11-09 01:50)

Approved by the review assistant at 01:40. Python only, PC, 0 EUR. **[MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells.]**

## Data and rule

- **Data:** the 18b run (J2: E3, no gate, seed 115). Its DG is fixed (no plastic path into DG, nothing feeding back from CA3), so its per-visit granule counts are what an untrained circuit gives.
- **Event group of each granule cell:** rebuilt from the construction's own draw, rng [circuit seed, 38], one group per cell (E3, k = 1).
  - Check before use: granule cells of group g must be more active in visits with event g than in visits without it (ratio > 2). If not, the rebuild is wrong and nothing is reported.
- **Drive of CA3 cell q from group g in visit v:** the number of active granule cells (>= 1 spike in v) of group g that project to q (mossy wiring).
- **DG-instructed choice:** for each plastic window n and each event group g of that visit, N_ng = the number of cells D36a plateaued for g in that window (the dose is unchanged). The plateau cells are the top N_ng CA3 cells by drive from g, over all CA3 cells. Ties are broken by a fixed jitter, rng [115, 19].
- **Cores:** core(g, P) = the union of the chosen cells over the visits of (g, P). This matches how D50's reference cores take the union of plateaued cells. Since the run uses RP, a cell may be chosen again.

## Lines (each against the D50-schedule cores of the same run, in the same terms)

| # | Line | Rule |
|---|---|---|
| A1 | Test core sizes | bite@4 and danger@1 each within 0.5 x to 2 x their D36a-schedule size |
| A2 | Mixing between memories | mean Jaccard between different memory-place cores <= the D36a value + 0.05 |
| A3 | Shared cells | share of CA3 cells in >= 2 cores <= 1.5 x the D36a value |
| A4 | Memory specificity over visits | mean Jaccard of chosen sets between visits of the same memory >= 2 x that between visits of different memories |

- **Reported beside:** new cells added per visit, for the 4 visits of each test memory. 19b starts only if A1 to A4 pass.

## Predictions

| Prediction | P |
|---|---|
| Group rebuild check passes (ratio > 2) | 0.85 |
| A1 test core sizes in band | 0.60 |
| A2 mixing not worse than D36a + 0.05 | 0.65 |
| A3 shared cells within 1.5 x | 0.55 |
| A4 same-memory visits overlap >= 2 x different | 0.80 |
| All of A1 to A4 pass | 0.30 |

## Result (2026-11-09 02:00, PC, 0 EUR, `a0/dg_instruct.py`, output results/i18/j2/dg_instruct.json)

### Summary

- **19a PASSES all four lines with the declared rule (top-N over all CA3 cells).** DG-chosen cores are memory-specific and stable.
- **Group rebuild check IN:** granule cells of group g are 37.5 to 49.2 x more active in visits with event g (line 2).
- **The DG-chosen cores are smaller and more stable than D36a's,** because the same DG code returns on each visit of a memory:
  - visits add 78 / 11 / 27 / 11 new cells (bite@4), against D36a's 78 / 43 / 65 / 33;
  - same-memory visits overlap 0.42, against D36a's 0.085.
- **Extra check, not declared:** choosing within each group's event ensemble instead, which keeps the harness's hit masks valid, gives cores of 105 and 139. That just misses A1 (floors 110 and 141); A2 to A4 pass.

| Measure | D36a schedule (same run) | DG-chosen, all CA3 (declared) | Line | DG-chosen, within ensemble (extra) |
|---|---|---|---|---|
| Core bite@4 / danger@1 | 219 / 282 | 127 / 159 (0.58 x / 0.56 x) | A1 0.5 to 2 x: IN | 105 / 139: OUT by 5 and 2 cells |
| Mean Jaccard between memory cores | 0.0043 | 0.0271 | A2 <= 0.0543: IN | 0.0342 |
| CA3 cells in >= 2 cores | 2.8% | 3.4% | A3 <= 4.2%: IN | 3.5% |
| CA3 cells in any core | 13.2% | 7.1% | | 5.8% |
| Visit-set Jaccard, same / different memory | 0.085 / 0.004 | 0.424 / 0.029 (14.6 x) | A4 >= 2 x: IN | 0.506 / 0.034 |

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| Group rebuild check passes | 0.85 | TRUE | 0.0225 |
| A1 | 0.60 | TRUE | 0.16 |
| A2 | 0.65 | TRUE | 0.1225 |
| A3 | 0.55 | TRUE | 0.2025 |
| A4 | 0.80 | TRUE | 0.04 |
| All pass | 0.30 | TRUE | 0.49 |

Brier = 1.0375 / 6 = **0.173**.

## 19b needs one design choice first (NEEDS reviewer)

The live run has to pick plateau cells at the start of each visit window. Its DG code is not known until the window has run, but DG has no plastic input and nothing feeds back from CA3, so a weight-restored DG probe of the same place and event just before the window gives it. That probe adds 38 windows x up to 6 s of simulation, about +10% run time.

The scoring tools (D36a log hit masks, reference cores replayed from the log, the cue30 cores, the memory gate's tags, keep) all index plateau cells **within each group's event ensemble**. That leaves two options:

| Option | What changes | 19a status | Risk |
|---|---|---|---|
| (a) All-CA3 choice, as declared and passed | The log stores global cell ids; `cp_probe.reference_cores`, the gate tags (`a0/mg.py`), cue30 and keep read logged cells instead of replaying the ensemble draw. All Python, flag only; off = identical. Plateau cells outside an ensemble get no event (set 2) input. | PASS | Harness edits in about 5 modules, each behind the flag; bit-identity with the flag off is checked |
| (b) Within the ensemble | Only the schedule's pick changes; the hit masks stay valid, and reference cores read the logged hits (one change) | A1 just OUT (105 / 139 vs 110 / 141) | Smaller cores, near the A1 line |

**Recommendation: (a),** because it is the declared rule and it passed. Both are Python-only and PC-only: two 5-day jobs (gate off and gate on) of about 35 min each, run in parallel.
