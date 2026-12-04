# Item 68c (reviewer 20 Nov 10:20; PC, 0 EUR, saved Phase A files, no run): replay-count sensitivity of the cortex-like layer. Declared before any number

Written 2026-11-20 10:16 PC clock.

## Rule (fixed now)
- Same layer (presynaptically normalised Hebbian co-activity, one unit per CA3 cell), same threshold 0.5, same event definition (recalled set incl. cue, as the official Item 68 scorer), same measures and G2 as a0/score68.py.
- For a scored cue trial of memory m (bite, danger, or a neutral memory): hold out every trial with the same cue (same memory, f, repeat; all 4 drives), as Item 68. From the remaining cue trials of m, keep only the first k in file order (keep-file order for bite/danger, replay-file order for the neutral memories: f, repeat, drive). Plus all events of the other memories (the other bite/danger memory and the neutral memories, all their trials) and the 24 place probes, as Item 68. k = 1, 2, 4, 8.
- Guard (G2 filled at the wrong places of m): training = the first k cue trials of m in file order (nothing held out: no cue trial is scored there), all other memories' events, the place probes except the probed place.
- Interpretation stated now: the place probes stay in the training as in Item 68 ("the other memories' events as before"); a probe at a memory's own place is also a replay of that memory. REPORTED ONLY (declared now, not a line): k = 2 with the place probes removed from training.

## Line (reviewer's, at k = 2)
- gain >= +0.15 AND strict >= 0.88 on >= 4 of 5 seeds, AND added-core share >= 0.70 (on >= 4 of 5 seeds, as Item 68), AND G2 filled <= 1.25 on 10 of 10.
- Reported only: k = 1, 4, 8; the neutral block (filled strict) at every k.

## Predictions (reviewer's) and scoring
| # | Prediction | P | Scored as |
|---|---|---|---|
| 1 | k = 2 line met | 0.55 | the line above |
| 2 | k = 1 gain >= +0.10 on >= 4 of 5 | 0.40 | gain over gated recall, k = 1 |
| 3 | neutral strict stays below 0.80 on >= 3 of 5 seeds at k = 2 | 0.70 | mean filled strict over the seed's neutral memories < 0.80 |

## Reading (reviewer)
- k = 2 line met -> Item 68d (closed loop, cloud, wave cap 0.33) may launch after its own declaration and identity gate. Not met -> 68d not launched; report.
