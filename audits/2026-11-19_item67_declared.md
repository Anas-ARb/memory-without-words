# Item 67 (OWNER DECISION 19 Nov ~18:10; model change approved; PC light for the build and identity gate, cloud for the runs, hard cap 1.00 EUR): the monitor-gated recall state inside the circuit. Declared before any code or run

Written 2026-11-19 18:1x PC clock (see AGENT_LOG).

## Brain-way lines (owner rule; reviewer's answers)
1. Regions: a CA1-like size mismatch and parietal-like evidence / evenness read the CA3 recall; a neuromodulator-like state (acetylcholine-style) then raises the recurrent gain; the criterion tracks the circuit's own recent history.
2. Separate module: yes: a monitor plus a state signal; CA3, learning and the guard unchanged.
3. When missing: recall happens but nothing signals incompleteness (the circuit before Items 64 to 66).
4. Not 100%: expected (recall about 0.55 to 0.65, strict near 0.9).
5. No scripted rule: the criterion is a percentile of the circuit's own recall history; no true labels anywhere in the circuit.

## Flags (values fixed by the reviewer before any run; not tuned)
- `--rgate` (store_true) with `--G 1.25`, `--gate-pct 0.30`, `--gate-window 40`, `--gate-warmup 10`. All off by default; with `--rgate` off every path is the existing code, bit-identical to L1. File tag `_rg1.25`.
- `--rmode` (Item 64) stays off in these runs.

## Mechanism (harness side, in a0/cue30.py, on day 5 after learning; no kernel change)
- Recurrent gain: the CA3 E-to-E set-3 weights (indices `r.q6b["s3"]`) multiplied by G for the duration of a stage-2 probe and restored exactly afterwards; nothing else changes (as Item 64).
- Monitor readout (runtime quantities only): recalled set R = cued cells plus every CA3 cell whose count exceeds its own no-cue baseline count (the baseline read at the same CA3 -> CA3i drive, low state). Signal = F4 of Item 66: the coefficient of variation (sd / mean) over r in R of s_r = sum of w / w_start over set-3 synapses from the other cells of R onto r (current day-5 weights). High F4 = uneven support = "incomplete". (The purity feature F1 is not used in the gate.)
- Cue recalls (the 48 cue30 trials, in their fixed order: memory, f, repeat, drive):
  - stage 1 = the cue probe in the low state (L1 unchanged); compute F4.
  - history = the stage-1 F4 values of all earlier cue recalls (stage-1 only; boosted recalls never enter).
  - warm-up: while fewer than 10 recalls are in the history, no gate (state low).
  - gate: fire if F4 >= the 70th percentile (numpy quantile, linear) of the last 40 history values, i.e. the completeness signal (-F4) is in the lowest 30%.
  - if it fires: stage 2 = the same cue probe again (same bursts) with set-3 x G; the recorded counts (`y`) and baseline (`base`) are stage 2's (baseline = the no-cue read with set-3 x G at that drive, computed once per drive); otherwise stage 1's are recorded. Then F4 (stage 1) is appended to the history.
- Wrong places (the guard case; after the 48 cue recalls, history frozen):
  - at every place Q (all 24), stage 1 = the pc1 f = 0 place probe (place input at Q, no cue, low state); the monitor reads R = CA3 cells whose count exceeds the drive-1.0 no-cue baseline; F4 as above.
  - fire if F4 >= the 70th percentile of the last 40 frozen history values; if so stage 2 = the same place probe with set-3 x G. The core mean of each test memory (bite, danger; cores as pc1 / cp_probe reference cores) at Q in the final probe is recorded.
  - the state is driven by this decision only, never forced.

## Identity gate (PC, one light job)
- 1% L1 (w1001 s119) with the flags off: bit-identical to the 47b cloud 1% reference except the world_dir path string (existing ruling). With `--rgate` on at 1%: runs clean (cores are under 4 cells at 1%, so the gate's effect is only exercised at full size; the server gate repeats the flag-off check from the clean export).
- Full size: every array except the cue-trial count arrays (`c*_y`, `c*_base`) must equal the saved L1 run of the seed; the ordinary G2 (pc1) must equal L1's.

## Runs
- One cpx62 (0.2452 EUR/h), 5 jobs: w1170 s117, s119, s120; w1001 s128, s127; no swaps. The saved L1 runs of all 5 seeds exist (score47c RUNS), so no L1 control jobs are needed.
- Expected about 1.2 h incl. boot = about 0.29 EUR; wave job cap 0.50 EUR; at most two waves; item cap 1.00 EUR (counted from 0). Tripwire: stop only on recruited < 0.40 on the first finished job. Server deleted after each wave; Hetzner list checked; TODAY and CUMULATIVE reported.

## Acceptance (reviewer's text, kept)
- **(a) G2 with the monitor driving the state at wrong places, no cue:** G2 = median over the memory's wrong places of the core mean in the final probe, divided by the old IL's ordinary median (as Item 64 G2 b). Pass = every memory-seed <= 1.25. The text says "18 of 18" (9 seeds); with these 5 seeds that is **10 of 10**. The fallback ">= 15 of 18" is reported as **>= 9 of 10** (15/18 scaled and rounded up), as a fallback, not a pass. [Interpretation stated before any number.]
- **(b) over the 48 cue trials:** recall (share of B above baseline) and strict (as k44 / fcheck2) per trial; per seed the mean over each memory's 24 trials, then over the two memories; L1 = the same over the saved L1 run's 48 trials. Pass: recall >= L1 + 0.05 AND strict >= 0.88 on >= 4 of 5 seeds.
- **(c)** per seed: gate firing rate at cue recalls (after warm-up) and at wrong places; false-alarm rate = fires on cue trials whose low-state (stage-1) recall is above the median stage-1 recall of all 240 trials, divided by the number of such trials in the seed.

## Predictions (reviewer's, with the Opus helper)
| # | Prediction | P |
|---|---|---|
| 1 | G2 (a) all memory-seeds within 1.25 | 0.20 |
| 2 | G2 (a) fallback (>= 9 of 10) | 0.30 |
| 3 | line (b) on >= 4 of 5 seeds | 0.30 |
| 4 | s128 misses (b) | 0.75 |
| 5 | wrong-place firing rate > 0.10 on some seed | 0.50 |

## Reading rule (reviewer, declared)
- (a) and (b) pass -> the monitor-gated recall state is the working design (owner decides adoption).
- Only (b) fails on s128 or one seed -> per-seed report; the reviewer decides a wave 2 with ONE declared change.
- (a) fails -> report where the guard breaks (firing rate at wrong places); reviewer + Opus helper decide.
- Opus's risks, reported if seen: fixed firing rate on an already-complete circuit (s128); warm-up has no history; self-reference; off-place episodes; "incomplete memory" vs "no memory here".
