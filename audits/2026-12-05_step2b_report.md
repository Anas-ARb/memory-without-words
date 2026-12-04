# Step 2B report: UNINFORMATIVE by the declared rule (the control did not reproduce the runaway), and adaptation did not bound rest activity (B1 failed: at every b_a > 0 almost every block ran away). Not supported

Written 2026-12-05 PC clock. Declaration audits/2026-12-04_step2b_declared.md (commit cea3806, before any number). Scripts a0/step2b_cloud.sh, cloud/launchers/run_step2b.sh; scorer a0/score_step2b.py (written before the data). Scores audits/scores/2026-12-05/score_step2b.json. All runs use the fast noise.

## Run
Begin 23:25:49, "DONE: Step 2B finished (2 states, 8 rungs, scored)", server gone 00:04:43 (38 min). Gate passed (flag-off 1% bit-identical to 47b; fast-noise smoke clean). 0 tracebacks. The PC watcher's outer shell was stopped by Claude Code for low PC memory at about 23:45; the launcher itself kept running and fetched and deleted as designed.

## Table (R = blocks of 5 ending in a 100% bin; Nb = bins in (10%, 30%]; rep_b = replay bins in bounded bins, bite / danger; "no band" = calibration did not reach the band in 60 steps)
| seed | b_a (mV) | A kicks: R, Nb, rep_b | B synaptic: R, Nb, rep_b |
|---|---|---|---|
| 117 | 0 | no band | 0, 5, 0 / 5 |
| 117 | 3.525 | 5, 5, 0 / 4 | 5, 5, 0 / 5 |
| 117 | 7.05 | 5, 5, 2 / 4 | 5, 5, 0 / 5 |
| 117 | 14.1 | 5, 0, 0 / 0 | 5, 5, 0 / 5 |
| 119 | 0 | 2, 0, 0 / 0 | no band |
| 119 | 3.525 | 5, 0, 0 / 0 | no band |
| 119 | 7.05 | 5, 3, 1 / 3 | no band |
| 119 | 14.1 | 5, 1, 0 / 1 | no band |

## Lines (declared, unchanged)
- **B0 control (b_a = 0, some variant, R >= 4 on both seeds): NOT MET.** s117 B stayed bounded (R 0); s119 A ran away in 2 of 5. By the declared rule the test is **uninformative** as a test of the fix.
- **B1 bounded (b_a > 0, R <= 1 on both seeds): NOT MET** (R = 5 in every b_a > 0 arm that reached the band). B2, B3: not reached. **"Supported": NO.**
- P5 (runaway does not rise from b_a 0 to 14.1 in variant A on both seeds): not met (s117 A had no band at 0; s119 A rose 2 to 5).

## Read with care (not used to change any line)
- Calibration ended at similar settings in every arm (CA3 inhibition 0.07 to 0.10 of normal, excitability +2.5 to +3.5 mV), so adaptation was not simply cancelled by the calibration. With adaptation on, 20 s blocks ran away where the b_a = 0 arm of s117 B did not.
- The fast-noise day-5 states behave differently from the Item 69 exact-noise states (where every measured block ran away): the control here is partly bounded. A comparison with Item 69 would mix noise types (not allowed); the result stands only for these states.
- One possible reading (not tested): spike-triggered adaptation on top of strong disinhibition synchronises cells (all recover together after the adaptation decays), which favours all-or-none events. Ecker et al. 2022 needed adaptation to make replay move, not to end it, and named short-term depression or a second interneuron type for termination.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | B0 holds | 0.80 | 0 | 0.6400 |
| 2 | B1 holds | 0.40 | 0 | 0.1600 |
| 3 | B1 and B2 | 0.30 | 0 | 0.0900 |
| 4 | "supported" | 0.15 | 0 | 0.0225 |
| 5 | P5 | 0.55 | 0 | 0.3025 |
Mean (0.64 + 0.16 + 0.09 + 0.0225 + 0.3025) / 5 = 1.215 / 5 = **0.243**.

## Cost
Begin 23:25:49 to server gone 00:04:43 = 38 min 54 s = 0.648 h x 0.2452 EUR/h = **0.16 EUR** (declared 0.20 to 0.27: below; cap 0.45). Hetzner list checked empty.
**TODAY (5 Dec): 0.16 EUR. CUMULATIVE (since 4 Dec): 1.20 + 0.16 = 1.36 EUR.** Envelope 2.0 / hard stop 1.80: 0.44 left before the hard stop.

## Next (for the reviewer; nothing queued)
Adaptation alone, as built, does not bound rest replay. Candidates named by the sources: short-term depression at a CCK-like brake (Musset 2026, research plan Step 2B second part), or a second interneuron population (Ecker 2022 Discussion). A first step at 0 EUR: check whether the control's behaviour on fast-noise states is stable (it differs from Item 69), before any new mechanism.
