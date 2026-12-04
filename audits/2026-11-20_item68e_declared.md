# Item 68e (reviewer 20 Nov 10:25; PC, 0 EUR, saved Phase A files, no run): the replay supply the logs can justify, and the cortex layer at that count. Declared before any number

Written 2026-11-20 10:19 PC clock.

## (1) Counting natural re-fires (definition fixed now)
- An event re-fires memory m (bite@4 or danger@1) if at least 50% of m's reference core is in the event's recalled set (count above the matching no-cue baseline, plus the event's cue cells).
- Events in the saved Phase A logs, by class:
  - **A (natural: counted for k):** events that are neither a cue test of m nor a place probe: the cue trials of the other high memory and the neutral-memory trials (final pass as recorded).
  - B (reported only): the gated stage-2 passes of m's own cue trials; they are the second pass of a scored test of m, so they are not natural by the reviewer's rule ("NOT scored cue tests").
  - C (reported only, reference): m's own cue trials (scored tests) and the place probes (excluded by the rule).
  - D (reported only): the learning-day visits saved in the keep file (visit_counts): re-exposures to the place during encoding, not replay; counted with the same 50% rule where the per-visit counts allow it.
- Reported per seed and memory: counts per class and the distribution of the re-fired core fraction. If class A is empty, that is stated plainly as the answer.

## (2) Cortex layer at the measured count
- k(m, seed) = the class A count of m in that seed. Training for a scored cue trial of m: the first k cue trials of m in file order excluding the scored cue (as 68c), plus all other memories' events, place probes removed (as the 68c supplementary). Guard G2 filled: the same training (no place probes), as 68c with no place probes. Same layer, threshold 0.5, same measures.
- **Line: gain >= +0.10 AND strict >= 0.88 on >= 4 of 5 seeds at the measured count.** Reported only: the per-memory curve (k = 0, 1, 2, 4, 8, no place probes) and the neutral filled strict.

## Predictions (reviewer's)
| # | Prediction | P | Scored as |
|---|---|---|---|
| 1 | logs contain >= 4 natural re-fires per memory | 0.40 | class A count >= 4 for every memory-seed |
| 2 | line met | 0.20 | the line above |
