# Item 61 round 1 report: identity gate FAILED by its letter (last-digit float rounding in one JSON summary field, PC vs cloud); no scoring, waiting for a ruling

Written 2026-11-19 00:5x PC clock. Declaration audits/2026-11-18_item61_declared.md. Scorer a0/score61.py (committed 76250eb before the result). Gate output audits/scores/2026-11-19/score61.json.
Cost: 0 EUR (PC). **TODAY (19 Nov): 0 EUR. CUMULATIVE: about 18.03 EUR (unchanged).**

## Round 1 run
- w1170 s117, --probecells: L1 (l_117), se (se_117), se + hb (sehb_117). PC, 3 jobs, 23:42 to 00:52 (70 min), all rc 0, no traceback. results/pcl_61_pc.

## Identity gate (declared: "any difference: stop and report, no scoring")
| run | compared with | arrays (274) | G2 bite / danger (saved -> new) | JSON |
|---|---|---|---|---|
| L1 + pcl (PC) | 45c ref_L1w_117 (cloud) | all identical | 0.993 / 1.039 -> 0.993 / 1.039 | 1 field differs (below) |
| se + pcl (PC) | 47c se_L1w_117 (cloud) | all identical | 1.104 / 1.476 -> 1.104 / 1.476 | same field differs |
| se + hb + pcl (PC) | Item 58 se_hb_117 (PC, flag off) | all identical | 1.007 / 2.307 -> 1.007 / 2.307 | **fully identical** |

- The only difference: `run.json` -> `d13/daily[d]/per_cell/set4_mean_per_post` (a reported mean of set-4 weights per CA3 cell). Per day 63 to 354 of 8000 values differ; largest absolute difference 2.7e-15, largest relative 6.7e-16 (one unit in the last place). Same size in both PC-vs-cloud pairs.
- Reading: the simulation is bit-identical (every saved array, the set-4 weights themselves included, and every spike count and G2 number). The summary mean differs only in its summation order between the cloud's Linux build and the PC. The PC-vs-PC pair (flag ON vs flag OFF, se + hb) is identical in everything, this field included, so `--probecells` changed nothing.
- My planning error: the declared gate compares PC runs against CLOUD runs for L1 and se. Earlier PC-vs-cloud checks were at 1%, where this field happened to match; the declaration did not anticipate this field. I am not changing the rule after seeing it.

## What I did and did not do
- Did NOT score Curve B, GAP, BRIDGE or any prediction (declared stop).
- Did NOT start round 2.
- The saved data are complete (per-cell probe counts are present in all three new runs), so scoring can run at once if the reviewer rules the gate passed.

## Decision needed (reviewer)
1. Rule the gate passed (arrays, spike counts and G2 identical; the only difference is last-digit rounding in a derived JSON summary between machines, and the PC-vs-PC pair is fully identical), then I score round 1 as declared. Or
2. Keep the letter of the gate: rerun L1 and se with the flag OFF on the PC as their identity references (2 PC jobs, about 70 min, 0 EUR) and compare PC with PC; then score.
