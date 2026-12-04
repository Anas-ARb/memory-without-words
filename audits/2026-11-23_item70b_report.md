# Item 70B report (PC, 0 EUR, offline): with re-exposures counted, strong memories get 3 to 4 reactivations in the 5 lived days and the filler adds +0.20 to +0.27. PASS LINE met (thin on strict: s128 0.858)

Written 2026-11-23 PC clock. Declaration audits/2026-11-23_item70b_declared.md (a5efb0a, before any number). Scorer a0/score70b.py. Scores audits/scores/2026-11-23/score70b.json. Run time about 1 s. A separate reading: Item 70A's lines are unchanged (stop met, pass not met).

## Count used (re-exposures + place-cued gated recalls, days 1 to 5)
| seed | bite | danger | neutral (k) |
|---|---|---|---|
| w1170 s117 | 3 | 4 | sleep@1 0, talk:gerd@4 3 |
| w1170 s119 | 3 | 4 | sleep@1 0, talk:nell@1 0 |
| w1001 s128 | 4 | 4 | sleep@4 0, talk:gerd@14 1 |
| w1001 s127 | 4 | 4 | sleep@4 0, talk:gerd@14 1 |
| w1170 s120 | 3 | 4 | sleep@2 0, talk:nell@19 1 |

## Filler at that count (no place probes; every memory trained only on its own count)
| seed | gated (absolute) | filled | gain | strict | added core share | G2 filled bite / danger | neutral filled strict |
|---|---|---|---|---|---|---|---|
| w1170 s117 | 0.441 | 0.639 | **+0.197** | 0.904 | 0.78 | 0.993 / 1.122 | 0.556 |
| w1170 s119 | 0.487 | 0.715 | **+0.228** | 0.916 | 0.87 | 1.010 / 0.810 | 0.641 |
| w1001 s128 | 0.614 | 0.832 | **+0.218** | **0.858 (OUT)** | 0.79 | 0.670 / 1.016 | 0.646 |
| w1001 s127 | 0.469 | 0.738 | **+0.268** | 0.880 | 0.77 | 0.815 / 0.871 | 0.484 |
| w1170 s120 | 0.453 | 0.675 | **+0.222** | 0.926 | 0.90 | 0.845 / 1.088 | 0.643 |
- Beside it (reports, not rerun): k = 4 with place probes in training +0.12 to +0.18 (Item 68c); without +0.20 to +0.24 (Item 68e, other memories on all their trials). Item 70B sits at the no-probe level with 3 to 4 reactivations.
- Absolute: L1 reference 0.395 (w1170 s117, 48 trials, audits/2026-11-19_item64b_report.md); gated 0.44 to 0.61; filled 0.64 to 0.83. Against the owner-confirmed bar for strong memories (>= 0.75, reported only, the bar is the owner's): 1 of 5 seeds (s128 0.832); s127 0.738, s119 0.715 close.
- Ordinary (neutral) memories: k is 0 for every sleep memory and 0 to 3 for talk; filled strict 0.48 to 0.65: the fill stays inaccurate on weak memories (as in Items 68 to 70A).

## Lines
- **Pass** (gain >= +0.12 on >= 4 of 5: 5 of 5; strict >= 0.86 on >= 4 of 5: 4 of 5, s128 0.858 OUT; G2 10 of 10: 10 of 10, max 1.122): **MET**. Margin on strict is thin (one seed out, s127 0.880).
- **Stop** (gain < +0.06 on >= 3 of 5): 0 of 5: not met.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | pass line | 0.40 | yes | 0.3600 |
| 2 | stop line | 0.25 | no | 0.0625 |
| 3 | strict >= 0.86 on >= 4 of 5 | 0.80 | yes (4 of 5) | 0.0400 |
| 4 | G2 10 of 10 | 0.80 | yes | 0.0400 |
| 5 | neutral filled strict < 0.80 on every seed | 0.80 | yes | 0.0400 |
Mean: (0.36 + 0.0625 + 0.04 + 0.04 + 0.04) / 5 = 0.5425 / 5 = **0.109**.

## Limits (stated)
- Offline and open loop: the filler reads saved recall sets; nothing is fed back into the circuit.
- The training samples are the memory's cue-trial recall sets, k of them (the Item 68c/68e/70A method), standing in for the recall that each re-exposure and place cue would produce; the re-exposure patterns themselves were not recorded in that form.
- One place probe (end of day 5) stands for every place-cued visit (Item 70A assumption).
- Only 5 lived days and 5 seeds; strict margin thin on 2 seeds.

## Reading
Counting re-experience as reactivation (as the reviewer ruled legitimate), the lived 5 days already supply about 4 reactivations per strong memory, enough for the filler to add +0.20 to +0.27 at strict 0.86 to 0.93 with the guard intact. Ordinary memories are not helped accurately. Next steps are the reviewer's and owner's (closing the loop into the circuit, the longer lived run, or option B).

## Cost
0 EUR. TODAY (23 Nov) 0, CUMULATIVE about 20.62 EUR. Idle after this report.
