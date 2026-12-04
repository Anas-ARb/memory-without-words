# Queue item 2: cost to a memory's own repeats, and a stronger reuse run (2026-11-08)

Task: `audits/OWNER_QUEUE.md` Item 2 (approved by the review assistant 01:15). Limits: PC, 0 EUR, log-only, plus one logging run behind a flag that is off by default. No model change.

## Part A: cost to own repeats by day (declared before running)

**Measure:** the same label-free anti-tag as Item 1 (block a raise if the pre cell's earlier plateaus, weighted exp(-dt / N), sum to at least 0.5), at N = 12, 24 and 48 h.
- **Reported per lived day (1 to 5):** the share of own-memory raises blocked (same_memory_core) and the share of false raises blocked (own other place, other core, same-visit), each with counts.
- **Runs:** w1c seeds 115 to 117 (world 1001), world 9003 seed 116, and the reuse B = 4 run, seed 116.
- **Effect on recruited:** the step 1a estimator's recruited for the same rules (w1c, x 0.75, already computed in Item 1: 0.682 none, 0.668 / 0.637 / 0.468 at 12 / 24 / 48 h), plus the reuse run's estimate. This is a whole-run figure, not per day, because the estimator works on the final weights.
- **Tool:** `a0/id_repeat.py`. Under 1 min.

| Prediction | P |
|---|---|
| At N = 48 h, own blocked rises from day 2 to day 5 on all three w1c seeds | 0.85 |
| At N = 24 h, own blocked on day 5 above 20% (w1c mean) | 0.55 |
| World 9003 own blocked below world 1001 (w1c s116) on every day 2 to 5 at N = 48 h | 0.75 |
| Day 1 own blocked under 5% at every N (no earlier days to repeat) | 0.80 |

## Part A result (2.7 s)

**Summary:**
- **The cost to own repeats is set by the repeat interval, not by the day.** In world 1001, bite and danger repeat every day on days 1 to 4. At N = 48 h, a cell's plateau from the day before still weighs exp(-24 / 48) = 0.61, over the 0.5 threshold. So on day 2, 63 to 66% of own-memory raises are blocked. At N = 24 h the same plateau weighs exp(-1) = 0.37, under the threshold, so only 8% are blocked on day 2.
- **Over all days:** own blocked is 4% / 13 to 14% / 44 to 48% at N = 12 / 24 / 48 h on the three w1c seeds. False blocked is 27 to 28% / 44 to 47% / 74 to 76%.
- **Recruited follows:** the step 1a estimate at x 0.75 is 0.682 (no rule), then 0.668 / 0.637 / 0.468 at 12 / 24 / 48 h (w1c mean). At 48 h it is under the 0.5 line. The reuse run gives 0.716 then 0.700 / 0.670 / 0.508.
- **World 9003, a life with fewer repeats, pays less:** 18% of own raises are blocked at 48 h, against 44 to 48%. But it also blocks fewer false raises (53% against 74 to 76%).
- **So any window long enough to block most false inputs also blocks a memory's own day-to-day repeats.** There is no N where false inputs are mostly blocked and own repeats mostly kept.

**Own blocked / false blocked, by day (w1c seeds 115 / 116 / 117):**

| N | Day 1 | Day 2 | Day 3 | Day 4 | Day 5 | All days |
|---|---|---|---|---|---|---|
| 12 h | 1.8 / 0.9 / 0.4% own; 18 to 21% false | 4.0 / 6.9 / 7.3%; 32 to 34% | 5.6 / 5.0 / 5.3%; 37% | 2.3 / 2.4 / 2.0%; 25 to 32% | 6.2 / 7.5 / 6.9%; 19 to 20% | 3.7 / 4.0 / 3.9%; 27 to 28% |
| 24 h | 1.9 / 1.0 / 0.5%; 21 to 23% | 8.1 / 8.3 / 8.0%; 39 to 43% | 18 / 13 / 17%; 55 to 60% | 25 / 27 / 30%; 59 to 63% | 11 / 12 / 12%; 28 to 30% | 14 / 13 / 14%; 44 to 47% |
| 48 h | 1.9 / 1.0 / 0.5%; 21 to 23% | 66 / 63 / 66%; 70 to 74% | 56 / 50 / 51%; 79 to 83% | 70 / 64 / 71%; 90 to 91% | 40 / 39 / 43%; 68 to 72% | 48 / 44 / 46%; 74 to 76% |

**Other runs, N = 48 h, own / false blocked by day 1 to 5:**
- World 9003 s116: 0.8 / 14 / 50 / 16 / 33% own; 13 / 43 / 52 / 49 / 76% false. All days: 18% / 53%.
- Reuse B = 4 s116: 2.1 / 65 / 56 / 72 / 52% own; 23 / 78 / 85 / 93 / 73% false. All days: 51% / 79%.

**Prediction scores (Part A):**

| Prediction | P | Outcome |
|---|---|---|
| N = 48 h own blocked rises from day 2 to day 5 on all w1c seeds | 0.85 | MISS (it peaks on days 2 and 4, then falls on day 5: 66% to 40%; the repeats stop after day 4) |
| N = 24 h day 5 own blocked above 20% | 0.55 | MISS (11 to 12%) |
| World 9003 below world 1001 on every day 2 to 5 at 48 h | 0.75 | HIT (day 3 only just: 49.7% vs 49.8%) |
| Day 1 own blocked under 5% at every N | 0.80 | HIT (0.5 to 2.1%) |

## Part B: stronger reuse run (declared before running)

**Target (review assistant):** own inputs from earlier-plateau cells rise at least 1.5 x, from 62.8% (w1c s116) to at least 94.2%.

**Sizing (offline replay of the w1c s116 schedule log, with its logged draws and plateau probabilities, at each B):** plateau-cell reuse in the replay is 19.3% at B = 0, 25.5% at B = 4, 35.2% at 16, 41.7% at 64, 49.2% at 256, 53.0% at 1,000, and 62.8% at B = 10^6. With tau 120 h instead of 6 h it is still 63.0%. The replay's B = 4 step (x 1.32) is close to the real run's (x 1.23), so the replay is usable for sizing.
- **The ceiling is set by the schedule's rules, not by B.** A cell plateaus at most once per memory and place, and only inside the memory's own ensemble, and every memory's first encodings must use fresh cells.
- **Mapping to the target measure:** in the two real runs, the fresh share of own inputs is about 0.53 x the fresh share of plateau cells. At the ceiling that gives own inputs from earlier-plateau cells of about 83% (DERIVED), about 1.3 x, under the 1.5 x target.
- **So the 1.5 x target needs more than the logging flag:** it would mean lifting `~formed` or the ensemble restriction, which changes the schedule's rules. That part is set to NEEDS-OWNER.

**What runs (within the flag):** the strongest test the flag allows, B = 10^6 (in effect "reuse whenever a recently plateaued cell is eligible"), tau 6 h as declared, seed 116, world 1001, logger only. Same kill line: label-free anti-tag AUC under 0.6 (N = 3 h, across-visit) means the rule reads the schedule and is killed. Expected about 30 min on the PC (12 GB free; one job about 1.7 GB).
- **Side effect, stated now:** in the replay, plateaus per run rise from about 1,441 to 3,127 (2.2 x), so this run also changes how much potentiation happens. A kill here would mean "reads the schedule" or "breaks under heavy reuse". A survival would be the stronger result.

| Prediction | P |
|---|---|
| Achieved own-input reuse ratio between 1.15 and 1.45 | 0.70 |
| Achieved ratio at least 1.5 | 0.05 |
| Label-free anti-tag AUC under 0.6 (killed) | 0.40 |
| Run completes without traceback | 0.90 |

## Part B result: STOPPED by the runaway guard (seed 116, B = 10^6, 01:13 to 01:33, 0 EUR)

**Summary:**
- **The run did not finish.** The runaway guard (a0/d27r.py) stopped it on day 3 at 277.6 s of simulated time, with the readout layer ca1r at 56.9 Hz over 1 s. Days 1 and 2 finished: CA3 0.43 and 0.58 Hz, against 0.42 and 0.42 in the unbiased run (w1c s116), so day 2 was already 39% hotter.
- **No keep file was written, so there is no anti-tag AUC from this run.** The kill line could not be applied.
- **Why:** forcing reuse whenever a recently plateaued cell is eligible roughly doubles the number of plateaus (2.2 x in the replay), so potentiation grows until activity runs away. This was the declared side effect ("breaks under heavy reuse").
- **Where Part B stands:**
  - The 1.5 x reuse target is above what the logging flag can reach (ceiling about 1.3 x).
  - The strongest flag setting breaks the network.
  - Two choices remain, and both need the owner: an intermediate B (the replay gives about 1.2 to 1.25 x at B = 256 to 1,000, also with more plateaus, 1.6 to 1.7 x), or a change to the schedule's rules (lift `~formed` or the ensemble restriction).

| Prediction | P | Outcome |
|---|---|---|
| Achieved own-input reuse ratio between 1.15 and 1.45 | 0.70 | not measured (run stopped) |
| Achieved ratio at least 1.5 | 0.05 | not measured |
| Label-free anti-tag AUC under 0.6 (killed) | 0.40 | not measured |
| Run completes without traceback | 0.90 | MISS (runaway guard on day 3) |

The run log is kept at results/w1d/rb1e6.log.
