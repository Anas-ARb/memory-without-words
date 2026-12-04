# Item 67e report (wave 3: two-feature gate in the circuit): (a) PASS 10 of 10; (b) PASS 4 of 5 (s117 misses at +0.046; s128 strict 0.883, just over the line)

Written 2026-11-20 00:34 PC clock. Declaration audits/2026-11-19_item67e_declared.md (d18c45f, before any code or check); pre-launch check a0/pre67e.py (no stop); code and job script a63b07f; scorer a0/score67e.py (official part = a0/score67, unchanged). Scores audits/scores/2026-11-20/score67e.json (+ _official).

## Cost
- neura-1 (cpx62), 5 jobs, launcher 22:16 (19 Nov) to 23:52; job time 1.57 h x 0.2452 EUR/h = **0.38 EUR**. Server deleted 23:52:37; Hetzner list checked empty.
- This server was about 1.38x slower per unit than wave 2 (unit 2 at 1606 s vs about 1140 s). The projection (23:39) came within 4 min of the 0.40 money cap (23:43), so at 22:59 I took over the launcher (SIGKILL by PID, no teardown, money counted from the original start) with cap 0.44 = what Item 67 had left (1.00 - 0.56). The owner then approved raising the Item 67 cap to 1.10 EUR; it was not needed: the jobs finished at 23:50, before the 23:53 cut. The PC memory reaper also killed the wrapper and the alarm at 22:22 (2.9 GB free); the launcher and server ran on.
- **Item 67 total 0.28 + 0.28 + 0.38 = 0.94 EUR (cap 1.00; 1.10 approved, unused). TODAY (19 Nov): 1.36 + 0.38 = 1.74 EUR. 20 Nov: 0 EUR. CUMULATIVE: about 19.39 + 0.38 = 19.77 EUR.**

## Identity and checks
- Every seed: all arrays except the cue-trial counts equal L1; the ordinary G2 equals L1's; 0 tracebacks; tripwire passed.
- Stage-1 F4 readouts equal wave 2's on every trial (the same low-state recalls); the gate fired on 18 / 20 / 23 / 15 / 23 cue recalls (wave 2: 18 / 24 / 28 / 17 / 28), i.e. the F1 ceiling only removed engagements.
- The wrong-place block (places probed, fire decisions, core means) equals wave 2's exactly on every seed, as declared before any number (no cue at wrong places, so the F1 term does not block there). **So (a) here repeats wave 2's guard result; the two-feature gate makes wrong-place firing no rarer.** The reviewer may rule on that declaration.
- The in-circuit cue decisions match the pre-launch offline replay (s128: 23 fires = 0.605 x 38).

## Results per seed (official, 48 cue trials)
| seed | recall L1 -> gated (gain) | strict | (b) | G2 monitor-driven, bite / danger | cue fire after warm-up | wrong-place fire | false-alarm rate |
|---|---|---|---|---|---|---|---|
| w1170 s117 | 0.395 -> 0.441 (+0.046) | 0.925 | **no** (recall) | 0.993 / 1.122 | 0.474 | 0.292 | 0.143 |
| w1170 s119 | 0.427 -> 0.487 (+0.060) | 0.926 | yes | 0.908 / 0.810 | 0.526 | 0.250 | 0.125 |
| w1001 s128 | 0.551 -> 0.614 (+0.063) | 0.883 | yes | 0.670 / 1.016 | 0.605 | 0.625 | 0.355 |
| w1001 s127 | 0.419 -> 0.469 (+0.050) | 0.915 | yes | 0.815 / 0.871 | 0.395 | 0.458 | 0.087 |
| w1170 s120 | 0.388 -> 0.453 (+0.065) | 0.934 | yes | 0.836 / 1.088 | 0.605 | 0.208 | 0.333 |

## Acceptance (declared)
- **(a) 10 of 10 memory-seeds within 1.25: PASS** (identical to wave 2, see checks).
- **(b) recall >= L1 + 0.05 AND strict >= 0.88 on >= 4 of 5: 4 of 5: PASS.** s117 misses on recall (+0.046; identical to wave 2: no engaged recall there was above the F1 ceiling). Two passes are near the line: s128 strict 0.883 (margin 0.003) and s127 gain +0.0506 (unrounded 0.46911 - 0.41852 = 0.05059; margin 0.0006).
- **(c)** firing as in the table; false alarms 0.087 to 0.355, above 0.30 on s128 and s120. SUPPLEMENTARY post-warm-up line (38 trials): 4 of 5 (s128 strict 0.869 fails there; s117 +0.056 passes).

## Reading rule (declared)
- **(a) and (b) pass -> the two-feature gate is the working design; the reviewer writes the adoption note for the owner (adoption is the owner's).** Applied as written.
- For that note, stated plainly: the official pass rests on two margins near the line (s128 strict 0.883; s127 gain +0.0506). On the 38 gateable trials s128's strict is 0.869 (the 10 unboosted warm-up trials keep its 48-trial strict above 0.88). The guard result is wave 2's (F1 cannot block at wrong places). No change made after seeing results.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | (a) 10 of 10 | 0.75 | 1 | 0.0625 |
| 2 | (b) on >= 4 of 5 seeds | 0.50 | 1 | 0.25 |
| 3 | s128 strict >= 0.88 | 0.65 | 1 (0.883) | 0.1225 |
| 4 | s117 gain >= +0.05 over 48 trials | 0.30 | 0 (+0.046) | 0.09 |
| 5 | false-alarm rate <= 0.30 on every seed | 0.50 | 0 (s128 0.355, s120 0.333) | 0.25 |
Mean: (0.0625 + 0.25 + 0.1225 + 0.09 + 0.25) / 5 = 0.155.
