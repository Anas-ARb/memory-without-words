# Item 73B step 1 (reviewer 23 Nov 09:40, APPROVED; PC, 0 EUR, read only): can behavioural tagging help ordinary memories? Declared before any number

Written 2026-11-23 PC clock. Scorer a0/score73b.py written before any output. No code change to the circuit; no pass line (owner's).

## Brain-way lines
1. Region: CA3 (plateau-gated cores), with a salient event supplying the capture signal. 2. Not a separate module: tagging would act on the existing eligibility/plateau step. 3. If missing: ordinary memories near salient events are kept no better than others. 4. Not 100%: only ordinary events inside the window could gain. 5. No script: the window is a time rule from biology (F1471, F1486), not a per-memory flag.

## Counts (fixed now)
- (i) Per world (w1001, w1170), days 1 to 5, visits only (dwell >= 2 min): an ordinary event (any event not bite or danger, one per moment and event) is IN the window if some bite or danger event at any place has time t_s with t_s - 1 h <= t_n <= t_s + 2 h (moment start times). Share = in / all; also by kind (sleep, talk, meal, sale) and excluding events in the same visit as the salient one (the same-visit case is already captured by the existing eligibility gain).
- (ii) Per seed: ordinary (group, place) memories experienced in days 1 to 5, and how many have a reference core of >= 4 cells (the core rule every scorer has used since Item 68e). The "band floor of the formation line" the reviewer names was not found with these searches (audits for "formation line", "band floor", "core floor", "3 to 5% of CA3"); I use 4 cells and also report floors 1, 10 and 20. Seeds: the 5 Item 68 A seeds, plus the 4 Item 70D seeds when their files exist.
- Reviewer's stop: if the in-window share is under 10%, B cannot help and stops.

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | in-window share >= 10% on both worlds (all events) | 0.60 |
| 2 | in-window share >= 10% on both worlds excluding the same visit | 0.40 |
| 3 | over half of experienced ordinary memories have a core >= 4 cells (pooled over the 5 seeds) | 0.55 |
| 4 | talk memories form a core (>= 4) less often than meal and sale (gain 1 vs 2) | 0.70 |

Cost 0 EUR. TODAY 0, CUMULATIVE about 20.62 EUR.
