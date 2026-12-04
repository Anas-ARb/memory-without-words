# Item 67d (reviewer 19 Nov ~21:30; offline, 0 EUR, saved logs, no run, no circuit change; SUPPLEMENTARY pre-test for a possible wave 3): a two-feature gate (F4 percentile AND an F1 ceiling). Declared before any number

Written 2026-11-19 21:03 PC clock. Supplementary: designed after seeing Items 67 to 67c. Official results unchanged.

## Brain-way lines
1. Region: CA1-like size mismatch (F1, recalled-set size vs cue) plus parietal-like evenness of evidence (F4) read the CA3 recall; an acetylcholine-like state raises the recurrent gain.
2. Separate module: yes, the same monitor plus state signal; CA3, learning and the guard unchanged.
3. When missing: recall happens with nothing signalling incompleteness (before Items 64 to 66).
4. Not 100%: expected.
5. No labels: the F4 criterion is a percentile of the circuit's own history; the F1 ceiling comes from other circuits' (seeds') readouts, never from true memory labels.
- Why an upper limit on recalled-set size is brain-plausible: inhibition scales with activity, so an already large recall is not boosted further.

## Data (as Item 66b)
- 4 seeds: w1170 s117, s119; w1001 s128, s127. **w1170 s120 excluded: it has no paired Item 64b G = 1.25 run.**
- Stage 1 (low state) = the saved L1 trial of the seed (the same counts the in-circuit stage 1 produced). Boosted outcome = the paired Item 64b G = 1.25 trial (results/i64b_cloud/results/i64b/g1.25), via a0/monitor66.seed_rows. Trials not paired are dropped and counted; the trial order is the cue30 loop order.
- F4 (support cv) and F1 (recalled-set size / cue size; recalled = y > base plus the cue) from the stage-1 trial, as monitor66.
- Checks reported before the result: (i) F4 here equals the in-circuit gate log F4 of Item 67b (max abs difference); (ii) the F4-only simulation at p 0.60 reproduces the Item 67b in-circuit fire decisions trial by trial; (iii) on fired trials the 64b boosted counts equal the 67b stage-2 counts.

## Rule (fixed now; no other value)
- F4 criterion (as Item 67): history = the stage-1 F4 of all earlier cue trials of the seed (every trial, fired or not); warm-up: no gate while fewer than 10 are in the history; fires if F4 >= numpy quantile (linear) of the last 40 history values at 1 - 0.60 = 0.40.
- F1 ceiling: c(seed) = 1.25 x the median of the stage-1 F1 values of all trials (48 each) of the OTHER three seeds, pooled (leave-one-seed-out). Engage only if F1 < c.
- Two-feature gate: engage = F4 criterion AND F1 < c. F4-only gate (comparison): engage = F4 criterion.
- Gated trial value: boosted (64b) recall and strict if engaged, else the L1 values.

## Scoring
- Post-warm-up trials = history >= 10 (38 per seed if none dropped). Per seed: mean over each memory's trials, then over the two memories; gain = gated - L1 on the same trials. Also reported over all 48.
- Firing rate = engaged / post-warm-up trials. False-alarm rate = engaged on post-warm-up trials whose stage-1 recall is above the median stage-1 recall of all post-warm-up trials of the 4 seeds, divided by the number of such trials in the seed (same median for both gates).
- **LINE (b), supplementary: over the post-warm-up trials, gain >= +0.05 AND strict >= 0.88 on >= 3 of 4 seeds, AND false-alarm rate <= 0.30 on every seed.**

## Predictions (reviewer's) and scoring
| # | Prediction | P | Scored as |
|---|---|---|---|
| 1 | line (b) passes | 0.35 | as above, two-feature gate |
| 2 | s128 strict >= 0.88 under the two-feature gate | 0.50 | post-warm-up strict |
| 3 | s117 recall gain stays >= +0.05 | 0.45 | post-warm-up gain, two-feature gate |

## Reading rule (reviewer)
- (b) passes -> the reviewer shows the owner a wave 3 (in-circuit two-feature gate, about 0.28 EUR); the owner decides. (b) fails -> pct 0.60 F4-only stays the best in-circuit gate; report.
