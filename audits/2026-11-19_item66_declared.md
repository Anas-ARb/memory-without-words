# Item 66 (OWNER DECISION 19 Nov 10:44; offline, saved logs, 0 EUR, PC light): does the circuit carry a "this recall is incomplete" signal, and can it gate the recall state? Declared before any number

Written 2026-11-19 10:5x PC clock (see AGENT_LOG for the exact time).

## Brain-way lines (owner rule; the reviewer's answers)
1. Region: metamemory: CA1 compares recall with input (mismatch); medial and lateral prefrontal and parietal cortex judge coherence, source and confidence; anterior cingulate flags conflict. Feeling of knowing / tip of the tongue = partial retrieval with a sense that more exists. (Reviewer's attribution; not re-read here.)
2. Separate module: yes; it reads the recall and does not change CA3.
3. If missing: recall happens but nothing flags it as incomplete; gaps are filled without checking (confabulation after frontal damage); our situation.
4. Not 100%: graded and sometimes wrong (false confidence).
5. No scripted rule: features only from quantities the circuit has at recall time (activity, its own baseline, learned weights, training-time statistics); never the true core.

## Data and pairing
- 5 seeds (w1170 s117, s119, s120; w1001 s128, s127). Low state = the saved L1 run; recall state = the Item 64 run (G = 1.5) of the same seed.
- Pairing: trial i is the same trial in both runs if its meta (memory, place, f, rep, drive) and its arrays A, B, core and base are identical; verified per trial, any mismatch is reported and that trial dropped.

## Runtime-available quantities per trial (low state)
- A = cued cells; R = A plus every CA3 cell with count > its own no-cue baseline count (the baseline read is part of the trial); y = counts.
- w = day-5 set-3 weights in units of w_start (the run's saved weights).
- E = expected pattern size learned in training = median number of cells active (rate >= 1 Hz) in the memory's encoding visits (training-time statistic, as Item 65).

## Candidate features (fixed list; none added later)
- F1 size_vs_cue = |R| / |A|.
- F2 size_vs_expected = |R| / E.
- F3 support_mean = mean over r in R of s_r, where s_r = sum of w over synapses from the other cells of R onto r.
- F4 support_cv = standard deviation / mean of s_r over R.
- F5 cue_supported = share of cue cells whose s_r is at least the median of s_r over R.
- F6 count_mean = mean count over the cells of R.
- F7 count_ge2 = share of R cells with count >= 2.

## Targets (scoring only; same functions as k44 / a0.fcheck2_eval.scores)
- completeness = share of B cells with count > baseline; strict = inside / (inside + false) with inside = core cells active (count > 0) or cued, false = non-core cells with count > 0.

## Tests (leave-one-seed-out)
- Trials for COMPLETENESS, PURITY and NULL: all 48 low-state cue trials per seed.
- Single feature: for each held-out seed, on the 4 other seeds pick the feature with the largest |Spearman rho| with the target (pooled over their trials) and fix its sign; on the held-out seed compute rho of the signed feature with the target.
- **COMPLETENESS:** held-out rho > 0 in >= 4 of 5 seeds AND pooled rho (over all held-out trials, each seed scored with its own fold's feature) >= 0.5.
- **PURITY:** the same procedure with strict as the target; pooled rho >= 0.4.
- Combination (reported, no extra line): ordinary least squares on the z-scored 7 features (z-scores from the training seeds), fitted on 4 seeds, rho on the 5th.
- **NULL:** targets permuted within each seed (200 permutations, numpy default_rng(66)), the whole single-feature procedure rerun; the median permuted pooled rho must lie within +-0.10.

## GATE simulation
- Trials: those k44 scores: f = 0.5, drive 0.75 (2 per memory per seed); per seed, recall and strict = mean over each memory's trials, then over the two memories (k44's group()).
- Feature: the fold's COMPLETENESS feature (signed so that higher = more complete). Gate fires ("incomplete") if the signed feature value < theta: then the trial's recall-state result is used, otherwise the low-state result.
- theta: chosen on the 4 training seeds among the 5% quantiles (0.00 to 1.00) of their signed feature values over the gate trials, maximising the number of training seeds that meet the GATE line, ties broken by the higher mean combined strict, then the higher mean combined recall.
- **GATE line:** combined recall >= L1 + 0.05 AND strict >= 0.88 on >= 4 of 5 held-out seeds.
- Also reported: how often the gate fires, and on how many of those trials the low-state recall was already high (>= the median low-state recall over all gate trials of all seeds: "false alarms").

## Reading rule (reviewer, declared)
- GATE passes -> a monitor-gated recall state is feasible; next is the monitor inside the circuit plus a guard check with the state tied to the monitor (reviewer + owner; model change).
- COMPLETENESS passes, GATE fails -> a signal exists but not enough to protect accuracy; combine with the cortex cleaner before the next design.
- Neither -> no usable signal from CA3 activity and weights alone; the monitor needs its own inputs (a CA1-like comparator with the cue).

## Predictions (reviewer's)
| # | Prediction | P |
|---|---|---|
| 1 | COMPLETENESS | 0.55 |
| 2 | PURITY | 0.35 |
| 3 | GATE | 0.25 |
| 4 | null stays within +-0.10 | 0.90 |
