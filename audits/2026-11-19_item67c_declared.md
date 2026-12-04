# Item 67c (reviewer 19 Nov ~21:15; offline, 0 EUR, saved logs of Item 67 and 67b, no new run): SUPPLEMENTARY post-warm-up re-score, dial table, useful vs false-alarm recalls. Declared before any number

Written 2026-11-19 21:00 PC clock. **Supplementary, added after seeing the Item 67 / 67b results. The official (b) results stay as scored (wave 1: 0 of 5; wave 2: 3 of 5).**

## Data
- Waves: pct 0.30 = results/i67_cloud/results/i67; pct 0.60 = results/i67b_cloud/results/i67b; L1 = the saved L1 run per seed (score47c RUNS). 5 seeds: w1170 s117, s119, s120; w1001 s128, s127.
- Gate log (cue30 rgate "cue") entries matched to the kept trials by order, with (memory, f, drive) checked equal on each; a mismatch drops the trial and is counted.

## 1. Post-warm-up re-score
- Post-warm-up trials = the cue trials whose gate log has n_hist >= 10 (the gateable ones; 38 of 48 if no trial is missing; the count is reported).
- Recall and strict per trial as score67 (k44); per seed: mean over each memory's post-warm-up trials, then over the two memories; L1 the same over the same trials.
- **SUPPLEMENTARY LINE: gain >= +0.05 AND strict >= 0.88 on >= 4 of 5 seeds**, at each pct.
- Firing rate = fired / post-warm-up trials. False-alarm rate = fires on post-warm-up trials whose stage-1 recall is above the median stage-1 recall of all post-warm-up trials of the 5 seeds in that wave, divided by the number of such trials in the seed.

## 2. Dial table (pct 0.30 vs 0.60, per seed)
- Recall gain over 48 and over the post-warm-up trials; strict loss (L1 strict - gated strict, 48 trials); wrong-place firing rate; highest monitor-driven G2.

## 3. Useful engaged recalls vs false alarms (report only; F4 and F1 of Item 66, no new feature)
- Useful engaged = fired post-warm-up trial whose gated recall exceeds the L1 recall of the same trial. False alarm = fired post-warm-up trial whose stage-1 recall is above the wave median (as in 1). A trial can be both; the overlap is reported.
- F4 = the stage-1 support cv from the gate log; F1 = recalled-set size / cue size computed from the L1 trial as monitor66 (recalled = y > base, plus the cue). Per seed and wave: count and median F4, median F1 for each set.

## Predictions (reviewer's) and how they are scored
| # | Prediction | P | Scored as |
|---|---|---|---|
| 1 | SUPPLEMENTARY LINE at pct 0.60 passes | 0.40 | >= 4 of 5 seeds at pct 0.60 |
| 2 | s128 still under strict 0.88 post-warm-up | 0.70 | s128 post-warm-up strict at pct 0.60 < 0.88 |
| 3 | false-alarm recalls have a lower F4 spread than the useful engaged recalls | 0.35 | pooled over 5 seeds and both waves: median F4 of false alarms < median F4 of useful engaged recalls |
