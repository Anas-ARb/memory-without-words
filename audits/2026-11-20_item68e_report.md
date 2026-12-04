# Item 68e report (PC, 0 EUR): the logs hold almost no natural re-fires (0 to 5 per memory, 0 on 7 of 10 memory-seeds), and at that count the cortex layer adds +0.000 to +0.083: LINE NOT met (0 of 5)

Written 2026-11-20 10:20 PC clock. Declaration audits/2026-11-20_item68e_declared.md (8984397); scorer a0/score68e.py (committed before any number; one import-order fix before the first output). Scores audits/scores/2026-11-20/score68e.json. 0 EUR. TODAY (20 Nov) 0.27, CUMULATIVE about 20.04 EUR (unchanged).

## (1) Natural re-fires (>= 50% of the memory's core recalled)
| seed | bite: A natural / B own stage-2 / C own cue trials / C place probes / D learning visits | danger: same |
|---|---|---|
| w1170 s117 | **0** / 6 / 20 / 3 / 7 of 49 | **5** / 11 / 23 / 6 / 11 of 49 |
| w1170 s119 | **2** / 6 / 22 / 3 / 11 of 49 | **0** / 12 / 22 / 2 / 10 of 49 |
| w1001 s128 | **0** / 6 / 22 / 4 / 17 of 53 | **2** / 15 / 22 / 6 / 15 of 53 |
| w1001 s127 | **0** / 7 / 20 / 4 / 13 of 53 | **0** / 6 / 21 / 6 / 17 of 53 |
| w1170 s120 | **0** / 5 / 20 / 3 / 11 of 49 | **5** / 17 / 22 / 5 / 9 of 49 |
- **The plain answer: the saved logs hold almost no natural replay.** Class A (events that are neither a test of the memory nor a place probe) re-fires bite 0 to 2 times and danger 0 to 5 times; 7 of 10 memory-seeds have 0 to 2. The danger re-fires come from the neutral sleep trials at the same place (sleep@1, which shares place 1 with danger). Of 72 class-A events per memory, the median re-fired core fraction is 0 to 4%.
- Everything else that re-fires a memory is test design: its own scored cue trials (20 to 23 of 24) and their stage-2 passes (5 to 17), and place probes at its own place (2 to 6).
- D (reported only): learning-day visits re-fire 7 to 17 of 49 to 53 visits at >= 50% of the core (active = rate >= 1 Hz over the visit, the monitor66 rule): these are re-exposures during encoding, not replay. They are the only natural repeated activity in the logs.

## (2) Cortex layer at the measured count (place probes removed from training)
| seed | k used (bite, danger) | gain | strict | added core | G2 filled bite / danger | neutral filled strict |
|---|---|---|---|---|---|---|
| w1170 s117 | 0, 5 | +0.069 | 0.918 | 0.82 | 0.993 / 1.122 | 0.55 |
| w1170 s119 | 2, 0 | +0.083 | 0.887 | 0.53 | 0.976 / 0.810 | 0.60 |
| w1001 s128 | 0, 2 | +0.043 | 0.879 | 0.84 | 0.670 / 1.021 | 0.65 |
| w1001 s127 | 0, 0 | +0.000 | 0.915 | none added | 0.815 / 0.871 | 0.48 |
| w1170 s120 | 0, 5 | +0.055 | 0.929 | 0.86 | 0.853 / 1.088 | 0.64 |
- **LINE (gain >= +0.10 AND strict >= 0.88 on >= 4 of 5): 0 of 5: NOT met.**

## Reported only: the curve with no place probes (gain / strict)
| k | s117 | s119 | s128 | s127 | s120 |
|---|---|---|---|---|---|
| 0 | +0.052 / 0.899 | +0.096 / 0.861 | +0.057 / 0.840 | +0.000 / 0.915 | +0.049 / 0.907 |
| 2 | +0.057 / 0.905 | +0.104 / 0.888 | +0.102 / 0.880 | +0.031 / 0.914 | +0.060 / 0.914 |
| 4 | +0.196 / 0.888 | +0.220 / 0.906 | +0.200 / 0.861 | +0.239 / 0.893 | +0.195 / 0.912 |
| 8 | +0.211 / 0.914 | +0.217 / 0.917 | +0.203 / 0.866 | +0.233 / 0.897 | +0.218 / 0.927 |
- The layer needs about 4 replays of a memory: at 4 or more the gain is +0.20 to +0.24 with strict 0.86 to 0.93; at 2 or fewer it is +0.00 to +0.10. (With the place probes in training, Item 68c, the k = 4 gain was smaller, +0.12 to +0.18: the probes add events that dilute the co-activity ratios.)

## Reading
- The gap filler works once a memory has about 4 or more replays, and the current circuit and test design give it 0 to 5 natural ones. The missing piece is a replay source (sleep or rest reactivation), which the circuit does not have; per the reviewer's text that is a new item for the owner.
- Option 1 status unchanged: the owner decides (the reviewer does not record adoption by ruling).

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | logs contain >= 4 natural re-fires per memory | 0.40 | 0 (3 of 10 memory-seeds) | 0.16 |
| 2 | line met | 0.20 | 0 | 0.04 |
Mean: (0.16 + 0.04) / 2 = 0.10.
