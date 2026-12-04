# Item 70A report (PC, 0 EUR, offline): in the 5 lived days a strong memory gets 0 or 1 place-cued recalls. STOP LINE met (10 of 10 tested strong memories have <= 2); pass line NOT met

Written 2026-11-23 PC clock. Declaration audits/2026-11-23_item70a_declared.md (ae0a8f4, before any number). Scorer a0/score70a.py. Scores audits/scores/2026-11-23/score70a.json. Run time 0.9 s.

## (1) Lived recall count (days 1 to 5; recall opportunity = later visit to the memory's place without its event; counted if the gated place probe recalls >= 50% of the core)
| memory-seed group | n | 0 | 1 to 3 | >= 4 |
|---|---|---|---|---|
| tested strong (bite@4, danger@1, 5 seeds) | 10 | 3 | 7 | **0** |
| all formed bite/danger memories | 32 | 25 | 7 | 0 |
| ordinary (all other formed memories) | 116 | 94 | 17 | 5 |

- Why so few: the test memories' places are visited about 4 to 5 times in 5 days, and the event recurs on 3 of the later visits (re-exposures, not counted), leaving 0 or 1 visit where the place alone cues the memory. The gated circuit does recall the memory when cued there: own-place probe core fraction 0.63 to 0.83 (all 10 >= 0.50).
- Reported only, not used by the lines: (a) counting re-exposures as reactivations too would give 3 to 4 per tested strong memory; (b) projected over days 1 to 38 (not lived by the circuit; assumes the day-5 probe holds), every tested strong memory reaches >= 4 (danger@1 34, bite@4 4 to 5) and 65 of 116 ordinary memories do.

## (2) Filler trained only on the lived recalls (k used: bite 0 or 1, danger 1, neutral 0 or 1)
| seed | gated recall (absolute) | filled | gain | strict | G2 filled bite / danger | neutral filled strict |
|---|---|---|---|---|---|---|
| w1170 s117 | 0.441 | 0.514 | +0.073 | 0.921 | 0.993 / 1.122 | 0.572 |
| w1170 s119 | 0.487 | 0.525 | +0.038 | 0.926 | 0.916 / 0.810 | 0.643 |
| w1001 s128 | 0.614 | 0.678 | +0.064 | 0.882 | 0.670 / 1.016 | 0.650 |
| w1001 s127 | 0.469 | 0.482 | +0.013 | 0.914 | 0.815 / 0.871 | 0.548 |
| w1170 s120 | 0.453 | 0.480 | +0.027 | 0.934 | 0.836 / 1.088 | 0.645 |
- Strict >= 0.86 on 5 of 5; G2 10 of 10 within 1.25. Gain +0.013 to +0.073 (the k 0 to 2 range of Item 68e).
- For comparison (from the reports, not rerun): at k = 4 the gain is +0.12 to +0.18 with place probes in training (Item 68c) and +0.20 to +0.24 without (Item 68e). Neither count is reached in the lived 5 days.
- Ordinary (neutral) memories: filled strict 0.55 to 0.65 (earlier 0.19 to 0.79; 0.24 to 0.57 at low k): the fill still adds many non-core cells to weak memories.
- Absolute baseline: L1 reference recall 0.395 (w1170 s117, 48 trials, audits/2026-11-19_item64b_report.md); the gated recall above is 0.44 to 0.61.

## Lines
- **Pass** (>= 60% of tested strong memories at >= 4 lived recalls AND strict >= 0.86 on >= 4 of 5): 0% and 5 of 5: **NOT met**.
- **Stop** (most tested strong memories at <= 2): 10 of 10: **MET. Stopped as declared**; B (brake in rest) is next, the reviewer's call.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | >= 60% of tested strong reach >= 4 | 0.30 | no (0%) | 0.0900 |
| 2 | pass line | 0.20 | no | 0.0400 |
| 3 | stop line | 0.50 | yes | 0.2500 |
| 4 | most ordinary reach >= 4 | 0.40 | no (5 of 116) | 0.1600 |
| 5 | strict >= 0.86 on >= 4 of 5 | 0.75 | yes (5 of 5) | 0.0625 |
Mean: (0.09 + 0.04 + 0.25 + 0.16 + 0.0625) / 5 = 0.6025 / 5 = **0.121**.

## Reading
- Recall-driven reactivation is accurate (strict 0.88 to 0.93, guard intact) but, over the 5 days the circuit lives, life cues a strong memory only 0 or 1 times beyond its re-exposures, so the filler adds little. The count is limited by the 5-day study horizon: over the 38 trained days the same rule would give >= 4 for every tested strong memory, but that needs a longer lived run (not done; a new item with a cost) and assumes recall holds.
- Not done (would change the declared rule): counting re-exposures, or the 38-day projection, toward the line.

## Cost
0 EUR. TODAY (23 Nov) 0, CUMULATIVE about 20.62 EUR.
