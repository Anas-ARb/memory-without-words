# Item 74 (c) report (0 EUR, text read): danger never returns to its place after day 4; bite returns to its place twice and happens at 5 other places. Both predictions hold

Written 2026-12-04 PC clock. Declaration audits/2026-12-04_item74c_declared.md (committed before reading). Source: the `events` list of each day-10 control `_keep.json` (each event also appears in the `visits` list; counted once). w1170 s117 and s119 share the same world, so their lists are identical.

## Events after day 5 (days 6 to 10)
| run | danger at its place (1) | danger elsewhere | bite at its place (4) | bite elsewhere |
|---|---|---|---|---|
| w1170 s117 / s119 | **0** (last on day 4) | 6: place 22 d6, 12 d7, 12 d8, 2 d8, 15 d8, 12 d9 | 2: d8, d10 | 5: place 6 d6, 10 d7, 7 d8, 8 d9, 6 d10 |
| w1001 s128 | **0** (last on day 4) | 4: place 19 d6, 18 d7, 5 d9, 22 d9 | 2: d8, d10 | 8: place 5 d6, 5 d8, 6 d8, 21 d8, 5 d9, 6 d9, 21 d9, 21 d10 |
Days 1 to 4: danger at place 1 and bite at place 4 every day in all runs (as designed).

## Predictions
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | danger 0 events at its place on days 6 to 10, all 3 | 0.60 | yes | 0.1600 |
| 2 | bite >= 2 events on days 6 to 10, all 3 | 0.65 | yes (7, 7, 10) | 0.1225 |
Mean (0.16 + 0.1225) / 2 = **0.141**.

## Reading (declared rule: both hold)
- The two erosion routes of Step 0a match **use and disuse**: danger's place-1 core is never re-experienced after day 4 and weakens (internal weights down 11 to 15%) under the 6-day restore decay and the conserved weight sum; bite is re-experienced at its place on days 8 and 10 and its core grows and spreads.
- Stated, not tested: danger and bite also happen at other places after day 5 (danger 4 to 6 times, bite 5 to 8 times). Because the event part of a memory is shared across places (CF event ensemble), events at other places may be what pulls new cells into the bite core and drains weight from the place-1 danger core. The IL switch test (b) checks the inhibition side of the bite route.

## Cost
0 EUR. TODAY 0.03, CUMULATIVE about 21.63 EUR.
