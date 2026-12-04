# Item 74 (c) (owner 4 Dec: approved): are bite and danger re-experienced after day 5? Declared before reading the event lists

Written 2026-12-04 PC clock. 0 EUR, text read only (the `events` list in each saved `_keep.json`; no computation run). Group ids follow the gains order in `_keep_replay.json`: 0 bite, 1 sale, 2 meal, 3 sleep, 4 danger, 5 talk:nell, 6 talk:gerd, 7 talk:osric, 8 talk:mara (checked: w1170 place 4 has groups [0, 6] and place 1 has [4] on days 1 to 4, matching bite@4 and danger@1).

## Brain-way lines
1. Region: the world input that drives CA3 plateaus (re-exposure). 2. Separate module: none (read only). 3. If missing: n/a. 4. Not 100%: tests whether disuse explains danger's weakening. 5. No script: events come from the world generator.

## What is read
Per day-10 control file (w1170 s117, w1170 s119, w1001 s128): number of bite events and danger events on days 6 to 10, at the memory's place and anywhere; same for days 1 to 5.

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | danger has 0 events at its place on days 6 to 10 in all 3 control runs | 0.60 |
| 2 | bite has >= 2 events (anywhere) on days 6 to 10 in all 3 control runs | 0.65 |

## Reading rule
P1 and P2 both hold: the two erosion routes of Step 0a match use (bite, re-exposed: spreading) and disuse (danger: core weakening by restore decay and weight normalisation). Otherwise report as found.
