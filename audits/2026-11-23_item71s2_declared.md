# Item 71 Stage 2 (reviewer 23 Nov 09:50: BUILD approved, LAUNCH after Item 70D): update a memory, 10 lived days, two-feature gate, test vs control. Declared before any Stage 2 run

Written 2026-11-23 PC clock. Plan audits/2026-11-23_item71_update_plan.md; Stage 1 audits/2026-11-23_item71_stage1_report.md. Scripts a0/i71s2_cloud.sh, neura-cloud/run_i71s2.sh. Harness a0/m2.py, a0/cue30.py M2 block, a0/d45.py (commit 0f6938a).

## Brain-way lines
1. Region: CA3 (plateau-gated cores, set-3), read at recall by the two-feature gate. 2. Not a separate module: a changed event at a known place is learned by the same visit-time rule. 3. If missing: the place keeps only its old memory. 4. Not 100%: the new content may be recalled partly; the old content may weaken. 5. No script: the change comes from the world's own later events, not from a flag on a memory.

## Design
- Seeds: w1170 s117, s119; w1001 s128 (has its IL reference). Design: the Item 67e two-feature gate command (+ --save-replay), --days 10.
- Arm t (NEURA_M2=test): the normal world; after day 10, M2 cue trials (same rule as the neutral block: f 0.3/0.5/0.7, 2 reps, 4 drives) on M2 = (first other event at the test place after day 5, that place).
- Arm c (NEURA_M2=control): the same seeds and schedule, but every M2 event at its place after day 5 is removed. **The control differs from arm t in input only** (those events), nothing else.
- M2 per world: w1170 place 4 (bite): talk:nell (day 6); place 1 (danger): sale (day 8). w1001 place 4 (bite): **danger (day 8, salient: reported separately from the neutral kinds)**; place 1 (danger): meal (day 7).
- M1 = bite@4 and danger@1 (the standing cue trials).

## Checks done before this declaration (PC, 0 EUR)
- Flags off, 1%: bit-identical to 47b's reference (beyond the world_dir string); clean-export preflight passed (0f6938a).
- Test and control at 1% run clean (no cores exist at 1%, so no trials).
- Full scale: the saved s117 state resumed at its own day 5 with the M2 block on (day-0 override): 48 M2 trials, 31 fired, no traceback; every main array (263 keep, 48 cue rows, rates, 320 replay arrays) identical to Item 68 A s117: the block changes nothing else.

## Lines (Item 71 plan, unchanged)
- U1 new content recalled: M2 recruited (mean over its 24 trials, final stage) >= 0.60 for a neutral M2, >= 0.75 for the salient one (w1001 danger@4), arm t.
- U2 old content kept: M1 recruited in arm t >= arm c minus 0.05, per memory and seed, AND strict >= 0.88.
- U3 no wrong-place firing: G2 (core mean at wrong places / IL median) <= 1.25 for every M1 value (2 memories x 3 seeds x 2 arms = 12), fixed. (The plan's "10 of 10" was written for 5 seeds; here all 12 must hold.) G2 for M2 is not computable (no IL reference for M2); reported as not scored.
- Updated = U1 and U2 and U3 on a seed; read-only on fails, no tuning.

## Predictions (plan 1 to 7, unchanged; scored where the design allows)
| # | Statement | P | scored here |
|---|---|---|---|
| 1 | U3 holds on all | 0.35 | yes |
| 2 | U1 on the L1 arm | 0.30 | no (no L1 arm) |
| 3 | U2 M1 kept within 0.05 of control | 0.55 | yes |
| 4 | M2 recalled more than old M1 | 0.70 | yes |
| 5 | the gate adds >= +0.05 on M1 and M2 as in 67e | 0.55 | no (no L1 arm; stage-1 vs final reported) |
| 6 | all of U1 to U3 pass on L1 | 0.12 | no |
| 7 | all pass on the two-feature gate | 0.15 | yes |

## Cost and launch condition
- 6 jobs at once on one cpx62; measured 10-day estimate 2.2 to 2.5 h per job (Stage 1 report) plus boot and fetch: about 2.4 to 2.8 h x 0.2452 = **0.59 to 0.69 EUR**; **wave cap 0.80 EUR (stop-report 0.90)**; JOB_CAP_EUR 0.80. Tripwire only M1 recruited < 0.40 on the first finished job. Hetzner list empty after.
- Launch only after Item 70D has finished and its spend is known; total from the owner's 1.50 must stay under the 1.30 hard stop (Item 70D cap 0.48 + 0.02 lost + 0.80 = 1.30 at the very worst).
