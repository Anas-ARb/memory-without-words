# Item 57 (reviewer for owner, APPROVED 18 Nov 20:25 PC, cap 0.90 EUR hard): one CCX43 run. Declared before booting

Written 2026-11-18 (PC clock, see AGENT_LOG). Follows Item 55 S1 (audits/2026-11-14_item55_s1_report.md: PASS 4 of 4 on w1170 s117, recall 0.504 -> 0.418).

## Server and money
- One CCX43 (neura-x, fsn1, 16 dedicated vCPU, 64 GB, 0.5216 EUR/h; price read from the Hetzner API on 18 Nov), built from plain ubuntu-24.04 by /d/PP/neura-cloud/ccx.sh (the 640 GB cpx62 snapshot does not fit its 360 GB disk). No snapshot is made. Deleted on every exit path; the Hetzner list is checked empty afterwards.
- Expected: boot + guard + uv about 5 min, venv about 3 min, identity check about 5 min, wave about 75 min (PC: 66 to 88 min per job; 15 jobs on 16 cores), fetch and delete about 5 min: about 93 min = 1.55 h x 0.5216 = **about 0.81 EUR**. (The 0.73 EUR estimate given to the owner assumed 1.4 h; this is the fuller count.)
- Money cap: jobkit kills at 0.90 / 0.5216 x 60 = 103.5 min minus 10 min reserve = **93.5 min after the launcher starts**, then fetches and deletes. A slow CCX can hit it: results so far still come home.
- Single-instance lock and live-server refusal (jobkit job_lock). wave_alarm.sh beside the launch. Stop file honored.

## (a) 1% identity check first (on the CCX, before any wave job)
- I1: flag-off L1 1% (w1001 s119, the 47b smoke reference) bit-identical (a0.bitid_cmp) to the cpx62 run results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119.
- I2: --dend-cap 1% (same setup) identical (a0.arm_cmp) to the PC run of Item 55 S0 (shipped as results/dendcap_55_pc/smoke_ddc_119).
- If either differs, even in the last digits: STOP, no wave, server deleted, report (the reviewer decides; comparison arms would need a rerun on the CCX43).

## (b) + (c) the wave: 15 jobs, one round
- 7 seeds (Item 48's): w1001 s119, s127, s128; w1170 s116, s117, s119, s120.
- Per seed: IL + ddc (`--kind r6a --trigger d36a --cf g66 --days 5 --rp --iltd --pc1 --dend-cap`) and L1 + ddc (the Item 55 S1 L1 arguments with `--dg-gate hard:p5:g6`, `--cf g66d50`). 14 jobs.
- Plus se + ddc on w1170 s117 (`--dg-gate hard:p5:g6:se`), replacing the PC run (not run twice). 1 job.

## Tripwires (as before, reviewer Item 57)
- Day 3: CA3 rate L1 + ddc / old L1 (45c job log) < 0.60 on w1001 s127: stop.
- Recruited < 0.40 or strict < 0.88 on the first finished L1 + ddc job, checked in the fixed order of Item 48 (w1001 s119, s127, s128, w1170 s116, s117, s119, s120): stop.
- Danger G2 > 1.4 on w1170 s117, w1170 s119 or w1001 s128 (L1 + ddc vs IL + ddc of the same seed, once both are done): stop.
- Known risk: the old L1 recall on w1170 s116 is 0.404 and on s120 0.486; a drop like s117's (-0.086) would put them under 0.40. Only the first finished job is checked.

## Lines on the 7 seeds (scored on the PC, a0/score57.py, committed before the launch)
- G (guard): G2 <= 1.25 on bite and danger vs IL + ddc on >= 13 of 14 memory-seeds (the old L1: 14 of 14 vs the old IL).
- R3: danger G2 vs IL + ddc <= 1.4 on 7 of 7.
- R2: CA3 day-5 L1 + ddc / old L1 (same seed) within 1/1.5 to 1.5 on 7 of 7.
- R1: recruited >= 0.40 on >= 6 of 7.
- PASS = G and R1 and R2 and R3.
- Recall (the question that decides adoption, reported with the lines): paired d = recruited(L1 + ddc) - recruited(old L1) per seed; mean +- SE (SD / sqrt 7). "Recall lower" if mean < 0 by more than 2 SE. Adoption of --dend-cap needs PASS and recall not lower; otherwise it stays not adopted (no retune either way).
- Beside: se + ddc s117 (recruited, strict, danger G2 vs IL + ddc s117); CCX vs PC for w1170 s117 IL + ddc and L1 + ddc (same commit: identical expected if I1 and I2 hold); branch-spike counts.

## Old L1 on these seeds (45c/47a references, k44 measure)
| seed | recruited | strict | CA3 d5 | G2 bite / danger (vs old IL) |
|---|---|---|---|---|
| w1001 s119 | 0.598 | 0.923 | 0.3415 | 0.886 / 0.848 |
| w1001 s127 | 0.523 | 0.925 | 0.3411 | 0.815 / 0.871 |
| w1001 s128 | 0.658 | 0.925 | 0.3487 | 0.670 / 0.976 |
| w1170 s116 | 0.404 | 0.935 | 0.3254 | 0.630 / 0.834 |
| w1170 s117 | 0.504 | 0.960 | 0.3271 | 0.993 / 1.039 |
| w1170 s119 | 0.538 | 0.951 | 0.3167 | 0.891 / 0.810 |
| w1170 s120 | 0.486 | 0.956 | 0.3397 | 0.836 / 0.909 |
Mean recruited (0.598 + 0.523 + 0.658 + 0.404 + 0.504 + 0.538 + 0.486) / 7 = 3.711 / 7 = 0.530.

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | I1 and I2 hold (CCX bit-identical to cpx62 and PC) | 0.60 |
| 2 | Given 1: every wave job finishes inside the cap | 0.70 |
| 3 | Given 1: a tripwire stops the wave | 0.25 |
| 4 | Given a full wave: PASS (G, R1, R2, R3) | 0.30 |
| 5 | Given a full wave: recall lower (mean d < 0 by > 2 SE) | 0.60 |
| 6 | se + ddc s117 danger G2 <= 1.4 | 0.50 |
Point predictions: mean d about -0.07; guard G2 about 0.85; CA3 ratio about 0.98.
