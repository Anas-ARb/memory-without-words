# Item 70D report (cloud + offline): on 9 seeds the filler's gain holds everywhere (9 of 9 >= +0.12), but strict >= 0.86 holds on only 6 of 9: robustness line NOT met (stop line not met either); guard 18 of 18

Written 2026-11-23 PC clock. Declaration audits/2026-11-23_item70d_declared.md (920330c). Cloud scripts a0/i70d_cloud.sh, neura-cloud/run_i70d.sh; scorer a0/score70d.py (reproduces Item 70B exactly on the 5 earlier seeds). Scores audits/scores/2026-11-23/score70d.json.

## Run
- Attempt 1 (09:30): aborted by MY launcher bug (the start check still looked for the Item 68 A script name); 0.08 h = **0.02 EUR**; server deleted.
- Attempt 2 (09:49 to about 11:05, commit 0f6938a after a clean-export preflight): pre-launch gate passed, tripwire passed (first job recruited 0.447), 4 of 4 jobs DONE, no traceback. Job time 1.22 h x 0.2452 = **0.30 EUR**; server deleted 11:05:00; Hetzner list checked empty.
- The 4 seeds are NOT new brains: w1001 s119, s125, s126 and w1170 s116 were reference seeds of earlier waves (s119 on w1001 is the pre-launch smoke seed); none was used to set the gate or the filler.

## Results (Item 70B method: re-exposures + place-cued recalls, no place probes)
| seed | group | k bite / danger | gated | filled | gain | strict | G2 filled bite / danger | neutral strict (no rule / k >= 3 rule) |
|---|---|---|---|---|---|---|---|---|
| w1170 s117 | 68 A | 3 / 4 | 0.441 | 0.639 | +0.197 | 0.904 | 0.993 / 1.122 | 0.556 / 0.579 |
| w1170 s119 | 68 A | 3 / 4 | 0.487 | 0.715 | +0.228 | 0.916 | 1.010 / 0.810 | 0.641 / 0.643 |
| w1001 s128 | 68 A | 4 / 4 | 0.614 | 0.832 | +0.218 | **0.858 OUT** | 0.670 / 1.016 | 0.646 / 0.650 |
| w1001 s127 | 68 A | 4 / 4 | 0.469 | 0.738 | +0.268 | 0.880 | 0.815 / 0.871 | 0.484 / 0.548 |
| w1170 s120 | 68 A | 3 / 4 | 0.453 | 0.675 | +0.222 | 0.926 | 0.845 / 1.088 | 0.643 / 0.645 |
| w1001 s119 | 70D | 4 / 4 | 0.555 | 0.786 | +0.231 | **0.857 OUT** | 0.886 / 0.911 | 0.463 / 0.517 |
| w1001 s125 | 70D | 4 / 4 | 0.482 | 0.738 | +0.256 | **0.838 OUT** | 0.834 / **1.235** | 0.742 / 0.742 |
| w1001 s126 | 70D | 4 / 4 | 0.501 | 0.765 | +0.264 | 0.882 | 0.656 / 0.662 | 0.540 / 0.563 |
| w1170 s116 | 70D | 3 / 4 | 0.396 | 0.627 | +0.231 | 0.913 | 0.630 / 0.834 | 0.644 / 0.644 |
- The 4 further seeds alone: gain 4 of 4, strict 2 of 4 (s119 0.857, s125 0.838 out). Ordinary gated recall on them 0.11 to 0.25 (as before).
- G2 18 of 18 within 1.25, but the highest (s125 danger 1.235) is close to the line.
- Pattern: all three strict misses are on world 1001 (s128, s119, s125), where both strong memories get 4 reactivations; world 1170 seeds (k 3 / 4) are 0.904 to 0.926. Reported, not tested.

## Lines (declared)
- **Robustness pass** (gain >= +0.12 on >= 8 of 9 AND strict >= 0.86 on >= 8 of 9): gain 9 of 9, strict **6 of 9**: **NOT met**.
- **Stop** (strict < 0.86 on >= 4 of 9): 3 of 9: not met. So the filler is not shown robust on precision; per the reviewer's 70C rule a precision fix would come before any in-circuit use, but the stop line itself is not crossed.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | wave inside 0.40 EUR, no tripwire | 0.85 | yes | 0.0225 |
| 2 | further seeds: gain >= +0.12 on >= 3 of 4 | 0.65 | yes (4 of 4) | 0.1225 |
| 3 | further seeds: strict >= 0.86 on >= 3 of 4 | 0.60 | no (2 of 4) | 0.3600 |
| 4 | robustness pass on 9 | 0.35 | no | 0.1225 |
| 5 | robustness stop on 9 | 0.20 | no | 0.0400 |
| 6 | G2 within 1.25 on all 18 | 0.65 | yes | 0.1225 |
Mean: (0.0225 + 0.1225 + 0.36 + 0.1225 + 0.04 + 0.1225) / 6 = 0.79 / 6 = **0.132**.

## Cost
Item 70D: 0.02 (attempt 1, my bug) + 0.30 = **0.32 EUR** (wave cap 0.40: IN). TODAY (23 Nov) 0.32 EUR; CUMULATIVE about 20.62 + 0.32 = **20.94 EUR**. Owner cap 1.50: 0.32 spent; Item 71 Stage 2 (cap 0.80) launches now: worst case 1.12, under the 1.30 hard stop.
