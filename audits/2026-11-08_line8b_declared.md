# Item 13, line 8b: update on recall with the D36a probability, and with iLTD. Declared before any run (2026-11-08)

Approved by the review assistant at 17:45. It follows line 8, which failed on G2 of the recalled danger core: 2.07 / 1.38 / 1.96 x IL on seeds 115 to 117 (audits/2026-11-08_line8_update_declared.md). The arm is g66d50 with the memory-level gate **[ORACLE]**, on world 1001, seeds 115 to 122, resumed from the saved day-5 state. The flag is `--rcu`; it is off by default, and its A and C modes run exactly as in line 8.

## The two new arms (everything else as line 8 option A: the same cue, R, window, Q6b update and gate)

- **P, plateau at the D36a probability instead of 1.** Each recruited cell i in R plateaus with probability pw_i = 1 - (1 - h_window)^m_i, which equals 1 - exp(-h_s x m_i x t_ref).
  - h_window = 0.145, D36a's calibrated chance per reference window. h_s = 0.02634 /s and t_ref = 5.947 s, both from the D50 log.
  - m_i is D36a's own modulation from the cell's set-2 drive by the cued group (`d36.modulation`, k 2.26, clip 2.24).
  - The draws come from a new stream, rng [seed, 36, 8, g, P].
  - **Why the reference window and not the 0.5 s recall window:** D36a's hazard over 0.5 s gives pw of about 0.013 x m, which is about 2 cells of about 120. That arm would equal option C, which line 8 already ran. The reference window is the per-visit chance D36a calibrates to (measured on the D50 log: mean pw 0.148 per eligible unformed cell, 0.149 hit share).
  - **MODEL-ASSUMPTION:** one recall counts as one visit window. D36a's eligibility and once-per-memory-place rules are not re-applied, as in line 8.
  - Expected plateau cells: about 0.15 to 0.3 x R. m is often above 1 for core cells, since their set-2 drive has grown.
- **I, option A plus iLTD on the recalled cells' inhibition.** Every cell in R plateaus (probability 1, as in A), the Q6b update runs as in A, and then IL's own rule (`a0/iltd.py`, Udakis 2020) is applied once to every set-4 (CA3i to CA3) input of the cells in R:
  - w <- max(0.5 x w_start, w x (1 - 0.32 c)), where c = min(1, r_I / 10 Hz).
  - r_I is the interneuron's spike count over the 500 ms recall window divided by 0.5 s.
  - w_start and the restore decay are IL's own; the set-4-static guard reference is synced exactly as IL syncs it.
  - Why: in encoding, every D36a plateau also gets this iLTD, and line 8 left it out. That omission is the second declared departure of line 8.
  - Expected direction: less inhibition onto the recalled cells. That should raise recall, and it may make G2 worse, not better.
- **No new control.** Line 8's option C (no plateau) is the control for both arms. It moved scores by 0.003 or less with G2 16 of 16, and it is not rerun.

## Jobs (one cpx62, as line 8)

- **Phase 1:** 8 flag-off save jobs (seeds 115 to 122, NEURA_SAVE_STATE=5). The states were deleted after line 8, so they are rebuilt. Each must equal D50 arm a exactly.
- **Phase 2a:** seed 115 flag-off resume, which must be bit-identical to its save run, plus P:bite and I:bite.
- **Phase 2:** the other 30 resumed jobs = 8 seeds x {P, I} x {bite, danger}, minus the two above.
- **Expected:** line 8's rerun took 1.35 h for the same 40 jobs, so 1.35 h x 0.2452 EUR/h = about 0.33 EUR, plus boot. Cap 2 EUR.
- **PC alternative:** 8 x 31 min / 3 parallel = about 83 min of saves, plus 32 x about 6 min / 3 = about 64 min, about 2.5 h in all. The server saves more than 15 min.
- **Preflight:** 1% smokes from a clean export for P and I (save day 1, resume). A resumed job must not write a state.
- **Results fetch:** the fix from line 8 holds. The line 8 rerun (32 of 32 jobs) and line 9 (122 files) both came home complete into `results/<x>_cloud/results/<x>`. The secondary "full" copy step is unchanged and not relied on.

## Checks before scoring

1. Phase 1 equals D50 arm a on 8 of 8 seeds.
2. The flag-off resume equals the save run.
3. For A and C, the code path is unchanged. The only addition is window spike counts, which are summed and not used by A or C.

## Lines (cued memory, x 0.75, f = 0.5, both cues, mean over 115 to 118 AND over 119 to 122), per arm P and I

| # | Line | Rule |
|---|---|---|
| 8a | Recall not lower | recruited >= D50 recruited (same memory, seeds and cues) |
| 8b | Precision kept | strict precision >= 0.9 |
| 8c | Other memories unchanged | G2 8 of 8 for the recalled memory and 8 of 8 for the other memory (each <= 1.25 x IL), and the other memory's recruited and strict within 0.042 of D50 |
| 8d | Control quiet | line 8's option C result (already IN) |

- **An arm passes** if 8a to 8c pass. **Line 8b passes** if either arm passes.
- **Reported beside:**
  - plateau cells and the share of R;
  - raises by source;
  - set-4 change on R (arm I);
  - rep 0 vs rep 1;
  - the visit split;
  - each arm against line 8 option A.
- **If both arms fail:** report and stop. No tuning.

## Predictions

| Prediction | P |
|---|---|
| Phase 1 equals D50 on 8 of 8 | 0.90 |
| P: plateau share of R between 0.10 and 0.40 | 0.70 |
| P: recruited above D50 (8a) | 0.75 |
| P: gain smaller than A's (+0.07) | 0.85 |
| P: G2 of the recalled memory 8 of 8 | 0.60 |
| P passes 8a to 8c | 0.45 |
| I: recruited gain larger than A's | 0.65 |
| I: G2 of the recalled memory 8 of 8 | 0.15 |
| I passes 8a to 8c | 0.10 |
| Line 8b passes (P or I) | 0.47 |

## Result (rerun 20:27 to 21:49, job time 1.32 h, about 0.32 EUR; first attempt also 0.32 EUR, results lost in the copy home and fixed in neura-cloud/jobkit.sh)

### Summary

- **Line 8b PASSES through arm P:** a recall plateau at D36a's own per-visit chance. 8a, 8b and 8c are all IN on both seed groups, and G2 is 16 of 16.
  - **The price:** the recall gain is small. Recruited goes 0.511 -> 0.524 and 0.519 -> 0.525, so +0.013 / +0.006, well inside the 0.042 noise SD. So P updates on recall without harm, but it barely strengthens the memory.
- **Arm I (option A plus iLTD) FAILS on G2:** 9 of 16, with the recalled core up to 3.09 x IL. Recall gains as in A (+0.074 / +0.061) and precision holds. iLTD lowered the recalled cells' inhibitory inputs to 0.85 of their weight, so the cores became more excitable and G2 got worse than A's 13 of 16.
- **Line 8's G2 failure is therefore a dose effect:**
  - every recruited cell plateauing (A: about 60 cells) breaks G2;
  - about 8 of 60 (P, the D36a chance) does not;
  - loosening inhibition on top (I) breaks it more.
  - This agrees with Item 14d's "level, not routing" reading.
- **Checks:**
  - Phase 1 equals D50 arm a on 8 of 8 seeds (274 of 274 items each).
  - The flag-off resume equals the save run (274 of 274).
  - 32 of 32 jobs, no traceback.
  - Every raise has its pre cell in the cued core (P: 613 and 813 raises, 0 elsewhere).

### Table (cued memory, x 0.75, f = 0.5, mean of bite-cued and danger-cued jobs)

| Arm | Seeds | Plateau cells / R | Recruited D50 -> after | Strict D50 -> after | Other memory recruited / strict change | G2 (cued + other, <= 1.25) | Line |
|---|---|---|---|---|---|---|---|
| P | 115 to 118 | 8.0 / 60.2 | 0.511 -> 0.524 IN | 0.923 -> 0.927 IN | +0.002 / -0.003 IN | **16 of 16 IN** | **PASS** |
| P | 119 to 122 | 9.6 / 65.1 | 0.519 -> 0.525 IN | 0.931 -> 0.935 IN | +0.004 / +0.001 IN | (no IL seeds) | **PASS** |
| I | 115 to 118 | 60.2 / 60.2 | 0.511 -> 0.585 IN | 0.923 -> 0.936 IN | -0.000 / -0.022 IN | **9 of 16 OUT** | FAIL |
| I | 119 to 122 | 65.1 / 65.1 | 0.519 -> 0.580 IN | 0.931 -> 0.942 IN | +0.005 / -0.017 IN | | |
| A (line 8) | 115 to 118 | 60 / 60 | 0.511 -> 0.587 | 0.923 -> 0.933 | -0.000 / -0.019 | 13 of 16 | FAIL |

- **G2 of the recalled memory, per job (bite and danger cued, seeds 115 to 118):**
  - P: 0.946 / 1.078 / 0.810 / 0.933 / 0.714 / 0.850 / 0.860 / 0.912, all IN.
  - I: 1.161 / 3.094 / 1.317 / 1.936 / 1.357 / 2.516 / 1.667 / 1.856.
- **Raises:**
  - P: 613 and 813, all with pre in the cued core (79% / 74% in the cue); 36% / 34% land on cells shared with another core.
  - I: 4,919 and 5,342, the same as A (the same plateau set).
- **Recency split (visit 1 / 4), seeds 115 to 118:**
  - P: 0.405 / 0.745 -> 0.415 / 0.772.
  - I: -> 0.469 / 0.834.
  - The gap hardly moves in either arm.

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| Phase 1 equals D50 on 8 of 8 | 0.90 | TRUE | 0.01 |
| P: plateau share of R between 0.10 and 0.40 | 0.70 | TRUE (0.133 / 0.147) | 0.09 |
| P: recruited above D50 (8a) | 0.75 | TRUE (+0.013 / +0.006) | 0.0625 |
| P: gain smaller than A's | 0.85 | TRUE | 0.0225 |
| P: G2 of the recalled memory 8 of 8 | 0.60 | TRUE | 0.16 |
| P passes 8a to 8c | 0.45 | TRUE | 0.3025 |
| I: recruited gain larger than A's | 0.65 | FALSE (+0.074 vs +0.076) | 0.4225 |
| I: G2 of the recalled memory 8 of 8 | 0.15 | FALSE | 0.0225 |
| I passes 8a to 8c | 0.10 | FALSE | 0.01 |
| Line 8b passes (P or I) | 0.47 | TRUE | 0.2809 |

Brier = 1.3834 / 10 = **0.138**.

### What it means

- **Updating on recall at the encoding law's own rate is safe** under the gate assumption **[ORACLE]**. Strengthening on recall at the full rate is what breaks place specificity. The model therefore has a ceiling on reconsolidation-style strengthening that sits near the encoding rate. Hypothesis, not tested: repeated recalls at P would add up toward A's gain and A's G2 problem.
- **iLTD is not the missing piece for recall.** It adds no recall and costs G2.
