# Item 73B step 1 report (PC, 0 EUR, read only): 21% to 50% of ordinary events fall in the tagging window, so B is not stopped; and 95% of ordinary memories already form a core: their problem is weak recall of formed cores, not formation

Written 2026-11-23 PC clock. Declaration audits/2026-11-23_item73b_declared.md (before any number). Scorer a0/score73b.py. Scores audits/scores/2026-11-23/score73b.json. Run time about 1 s. Item 70D seeds not yet included (their files do not exist yet).

## (i) Ordinary events within 1 h before to 2 h after a bite or danger event (days 1 to 5, visits)
| world | salient events | ordinary events in window, all | excluding the same visit | by kind (all): meal / sale / sleep / talk |
|---|---|---|---|---|
| w1170 | 12 | 13 of 39 = **33%** | 8 of 39 = **21%** | 1/10, 3/3, 0/9, 9/17 |
| w1001 | 13 | 19 of 38 = **50%** | 14 of 38 = **37%** | 5/10, 4/6, 2/7, 8/15 |
- Both worlds are above the reviewer's 10% stop: **B is not stopped by this count.** Talk events (about half in the window) are the kind most often near a salient event; sleep the least (0 to 29%).
- Caveat: the window uses visit start times and the world's own schedule (5 days, 2 worlds); whether the circuit's plateau step could use such a signal is step 2 (not approved).

## (ii) Do ordinary memories form a core at all (days 1 to 5)?
| | experienced (group, place) | core >= 1 | >= 4 (rule used) | >= 10 | >= 20 cells |
|---|---|---|---|---|---|
| pooled, 5 seeds | 122 | 116 | **116 (95%)** | 112 | 83 (68%) |
| meal | 22 | 22 | 22 | 22 | 22 |
| sale | 17 | 17 | 17 | 17 | 17 |
| sleep | 21 | 16 | 16 | 14 | 9 |
| talk | 62 | 61 | 61 | 59 | 35 (56%) |
- Per seed: 23 or 24 of 24 or 25 experienced ordinary memories have a core >= 4 cells.
- **Reading: formation is not the problem.** Almost every ordinary memory forms a core; the gain-1 kinds (talk, sleep) form SMALLER cores (talk 56% and sleep 43% reach 20 cells, against 100% for meal and sale at gain 2). The low ordinary recall (0.19 to 0.27, Items 68 to 70C) is the circuit recalling formed but smaller cores weakly. Tagging (B) in the model would act through the eligibility gain, that is, on core size; whether bigger cores lift recall is untested.
- The reviewer's "band floor of the formation line" was not found (searches listed in the declaration); 4 cells used, other floors shown.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | in-window share >= 10% on both worlds (all) | 0.60 | yes (33%, 50%) | 0.1600 |
| 2 | same, excluding the same visit | 0.40 | yes (21%, 37%) | 0.3600 |
| 3 | over half of experienced ordinary memories form a core >= 4 | 0.55 | yes (95%) | 0.2025 |
| 4 | talk forms a core >= 4 less often than meal and sale | 0.70 | yes, but by one memory (61 of 62 vs 39 of 39) | 0.0900 |
Mean: (0.16 + 0.36 + 0.2025 + 0.09) / 4 = 0.8125 / 4 = **0.203**.

## Cost
0 EUR. TODAY (23 Nov) 0, CUMULATIVE about 20.62 EUR. Step 2 of B (a wave) is not approved; nothing started.
