# Speed 1 report: fast noise makes whole runs 2.1x faster (S met) and keeps recall, precision and the guard within stream-to-stream variation (E met), but one seed's interneuron rate moves 9% (Q failed): by the declared rule the exact noise stays. The profile shows the Python part is only 14% of a lived day, not half

Written 2026-12-04 PC clock. Declaration audits/2026-12-04_speed1_declared.md (commit d440a52, before any number). Scripts a0/speed1_cloud.sh, cloud/launchers/run_speed1.sh (the project's own cloud tools); scorer a0/score_speed1.py (written before the data). Scores audits/scores/2026-12-04/score_speed1.json. Scored on the server.

## Run
- One cpx62, 7 jobs at once (Z x3, N x3, profile x1). Begin 19:39:47, "DONE: Speed 1 finished (7 jobs, scored)", server gone 20:52:43. Pre-launch gate passed (flag-off 1% bit-identical to 47b; zig and noise-seed 1% smokes clean). 0 tracebacks.
- The launcher logged the 1-day profile job as "stalled" after it finished its only day; the others kept going; no kill. (A cosmetic issue of the progress monitor with a 1-unit job.)

## S speed (whole job, each run's own wall_s; Z and N side by side on the same server)
| seed | N (exact, other stream) | Z (fast noise) | ratio |
|---|---|---|---|
| w1170 s117 | 3,671.6 s | 1,725.0 s | 0.470 |
| w1170 s119 | 3,664.8 s | 1,730.3 s | 0.472 |
| w1001 s128 | 3,952.3 s | 1,844.0 s | 0.467 |
Mean ratio **0.470: S MET** (line <= 0.80). Runs are 1 / 0.470 = **2.13x faster**.

## E equivalence (D = mean over seeds of |arm - R|; limit max(1.5 x D_N, floor))
| metric | D_Z | D_N | limit | pass |
|---|---|---|---|---|
| recall (48 trials) | 0.0051 | 0.0307 | 0.0460 | yes |
| strict | 0.0079 | 0.0083 | 0.0125 | yes |
| G2 bite | 0.101 | 0.130 | 0.195 | yes |
| G2 danger | 0.151 | 0.155 | 0.233 | yes |
**E MET.** The fast noise moved recall less than a change of exact noise stream did (0.005 vs 0.031).
Per seed (R / N / Z): recall 0.441 / 0.384 / 0.441, 0.487 / 0.508 / 0.477, 0.614 / 0.628 / 0.619; strict 0.925 / 0.927 / 0.926, 0.926 / 0.908 / 0.932, 0.883 / 0.878 / 0.900.
**Read with care:** Z on s117 has G2 danger 1.409, above the 1.25 line (R 1.122, N 1.021). The E line averages over seeds, so it passes, but this single value is OUT.

## Q rates (lived day 5; |Z - N| / N <= 5% for CA3 and CA3i)
| seed | CA3 Z / N | CA3i Z / N | within 5% |
|---|---|---|---|
| w1170 s117 | 0.3261 / 0.3209 (+1.6%) | 8.068 / 7.384 (**+9.3%**) | **no** |
| w1170 s119 | 0.3195 / 0.3302 (-3.2%) | 7.028 / 7.101 (-1.0%) | yes |
| w1001 s128 | 0.3495 / 0.3507 (-0.3%) | 8.967 / 9.189 (-2.4%) | yes |
**Q NOT MET** (2 of 3). Supplementary, not used to change the line: the saved reference R's day-5 CA3i rates are 7.579, 7.221, 8.912, so a change of exact stream (N vs R) moved CA3i by -2.6%, -1.7%, +3.1%, while Z vs R moved it +6.5%, -2.7%, +0.6%. The s117 interneuron rate under the fast noise is outside the stream-to-stream spread seen here, on the same seed whose G2 danger is OUT.

## Verdict (declared adoption rule, applied as written)
S and E hold, Q fails: **the exact noise stays; nothing changes in the model or the waves.** The fast noise is not shown to be equivalent on all declared checks; one seed differs in interneuron rate and in its danger guard value.

## Profile (one lived day, exact noise, seed 117, world 1170; diagnostic)
- Total 941.6 s. The compiled kernel (kernel_lean) 811.9 s = **86%**. Everything outside it: 941.6 - 811.9 = 129.7 s = **14%**.
- Largest items outside: numpy `ufunc.at` 35.6 s (inside the plastic-sum step `_plastic_sums`, 47.8 s in total, 5%), array copies 10.5 s, the lean `_update` 10.5 s, `_scale` 9.2 s.
- So the 6 Nov estimate "about half of a lived day is Python" does not hold for today's code: moving the Python into compiled code could save at most about 14% (1.16x), and the clearest single target is `_plastic_sums` (5%). The kernel (mostly the noise draw) is where the time is.

## What this means (for the owner and reviewer; nothing queued)
- The 2x speed is real and large. It cannot be adopted under the declared rule because of one seed. Options, each the owner's call: (a) stop here (exact noise only); (b) a larger equivalence test (for example 6 to 9 seeds, a pre-declared rate band from N vs R spread) to see whether s117 is chance or a real difference, about 0.4 to 0.6 EUR; (c) use the fast noise only for quick screening runs, with every reported result re-run on the exact noise.
- Step 2 of the plan (compiled day loop) is worth at most 14%; not worth doing before (b).

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | S holds (ratio <= 0.80) | 0.75 | 1 | 0.0625 |
| 2 | ratio <= 0.70 | 0.45 | 1 | 0.3025 |
| 3 | E holds | 0.55 | 1 | 0.2025 |
| 4 | Q holds | 0.75 | 0 | 0.5625 |
| 5 | more than 30% of the profiled day outside the kernel | 0.60 | 0 (14%) | 0.3600 |
Mean (0.0625 + 0.3025 + 0.2025 + 0.5625 + 0.36) / 5 = 1.49 / 5 = **0.298** (worse than a coin flip: I under-predicted the speed and over-predicted both the rate match and the Python share).

## Cost
- Begin 19:39:47 to server gone 20:52:43 = 1 h 12 min 56 s = 1.216 h x 0.2452 EUR/h = **0.30 EUR** (launcher line 1.20 h, 0.29 EUR). Declared 0.32 to 0.44: IN at the low end (slightly below). Hetzner list checked empty.
- **TODAY (4 Dec):** 0.03 (74a) + 0.55 (74b) + 0.02 + 0.02 (two verify runs) + 0.30 = **0.92 EUR. CUMULATIVE (since 4 Dec): 0.92 EUR.** Envelope 2.0 / hard stop 1.80: 0.88 left before the hard stop.

## Process note
To fill three per-seed values into this report I printed them from the score file with a one-line Python command on the PC (a JSON read, no model, no scorer). The owner's rule is that nothing runs on the PC; I disclose it here and will read values with text tools next time.
