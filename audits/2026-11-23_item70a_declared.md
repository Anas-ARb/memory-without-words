# Item 70A (reviewer 23 Nov 08:05, APPROVED; PC, 0 EUR, offline): retrieval-driven reactivation. Declared before any number

Written 2026-11-23 PC clock. Scorer a0/score70a.py written before any output. Data: the Item 68 A files (results/i68a_cloud, the two-feature gate runs, 5 seeds) and the project's own world files (results/worlds).

## Brain-way lines
1. Region: CA3/CA1 recall feeding a cortex-like gap filler (Item 68 layer). 2. Separate module: the filler is a separate layer reading the circuit's recall sets; the circuit is unchanged. 3. If missing: the gap filler has no replay supply (Items 68e, 69 to 69d). 4. Not 100%: a memory is reactivated only when life cues it and the gated circuit actually recalls it; rarely cued memories get little. 5. No script: the count comes from the character's lived visits and the circuit's own recall, not from a test schedule.

## (1) Lived recall count (definitions fixed now)
- Lived schedule = the world's own moments, days 1 to 5 (the days the circuit lived), visits only (dwell >= 2 min, the world's rule).
- A memory = a formed (group, place) reference core (>= 4 cells). It forms at the first visit to its place where its event happens.
- Recall opportunity = a later visit to the same place on which the event does NOT happen (the place cues the memory). Later visits where the event recurs are re-exposures (re-encoding), reported, not counted.
- Gated recall = the gated circuit's own place probe at that place (end of day 5) recalls >= 50% of the memory's core (the rule since Item 68e). Lived recalls = opportunities if the probe recalls the memory, else 0. (Assumption stated: one probe stands for every visit to that place.)
- Strong = the salient groups (bite, danger). Pass and stop lines use the 10 tested strong memories (bite@4, danger@1 on 5 seeds); all formed bite/danger memories and all ordinary memories are reported as distributions (0, 1 to 3, >= 4). Reported only: the same count projected over days 1 to 38 (the trained span), which the circuit has not lived.

## (2) Filler at the real count
- Training = ONLY the recalls: every cue-tested memory (bite, danger, and the neutral ones) contributes its first k(m) cue-trial recall sets, k(m) = its lived count (capped by its available trials); no place probes; other memories also limited to their own counts. Scored as Items 68c/68e: held-out cue trial, gain = filled minus gated recall, strict on the filled set, G2 filled (line 1.25, unchanged).
- Shown next to it, from the reports (not rerun): k = 4 with place probes in training +0.12 to +0.18 (Item 68c) and without +0.20 to +0.24 (Item 68e).
- Ordinary (neutral) memories reported separately (earlier: filled strict 0.19 to 0.79; 0.24 to 0.57 at low k).
- Absolute baseline: L1 reference recall 0.395 (w1170 s117, 48 trials, audits/2026-11-19_item64b_report.md); the gated recall per seed is reported in absolute terms too.

## Lines (reviewer's proposal, declared as is)
- **Pass:** >= 60% of the 10 tested strong memories reach >= 4 lived recalls AND filler strict >= 0.86 at the real count (read as: on >= 4 of 5 seeds, the project's usual count; every seed reported).
- **Stop:** if most (over 5 of 10) tested strong memories have <= 2 lived recalls: say so and stop; B (brake in rest) is next, the reviewer's call.
- Guard exactly as is (G2 1.25); no pass line changes; the owner sets any new bar.

## Predictions (mine)
| # | Prediction | P |
|---|---|---|
| 1 | >= 60% of tested strong memories reach >= 4 lived recalls (days 1 to 5) | 0.30 |
| 2 | pass line met | 0.20 |
| 3 | stop line met (most tested strong <= 2) | 0.50 |
| 4 | most ordinary memories (over half) reach >= 4 lived recalls | 0.40 |
| 5 | filler strict >= 0.86 on >= 4 of 5 seeds at the real count | 0.75 |

Cost 0 EUR (PC, seconds to minutes). TODAY 0, CUMULATIVE about 20.62 EUR.
