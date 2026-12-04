# Item 74 Step 0a report (cloud, 0.03 EUR): day-10 wrong cells are mostly NOT other memories' cells; bite and danger erode differently. Declared reading: P1 and P4 fail, so ask the reviewer before Step 2A

Written 2026-12-04 PC clock. Declaration audits/2026-12-04_item74a_declared.md (07745e7, before any number). Scorer a0/score74a.py, cloud script a0/i74a_cloud.sh, launcher neura-cloud/run_i74a.sh. Scores audits/scores/2026-12-04/score74a.json.

## Run
- One cpx62, up 16:44:51, deleted 16:51:42 (6.85 min = 0.114 h x 0.2452 = **0.03 EUR**, cap 0.15: IN). Scorer 2.0 s, peak 310 MB. STATUS OK, no traceback. Hetzner list checked empty.
- 36 files shipped (171 MB). Wiring identical day 5 vs day 10 on all seeds and arms (same_wiring true 6 of 6). Mean set-3 weight is constant (2.98234 to 2.98248 everywhere): the sum normalisation holds, so weights are redistributed, not added.

## Results (day 5 -> day 10 control; per seed w1170 s117 / w1170 s119 / w1001 s128)
| Measure | bite | danger |
|---|---|---|
| core size | 228 -> 276 / 247 -> 295 / 224 -> 254 (grows 13 to 21%; Jaccard 0.83 to 0.88) | 309 / 287 / 291 unchanged (Jaccard 1.0) |
| mean weight within core | 8.15 -> 9.36 / 9.58 -> 10.84 / 12.70 -> 12.75 (up) | 8.95 -> 7.93 / 8.64 -> 7.54 / 10.24 -> 8.67 (down 11 to 15%) |
| wrong cells per trial | 13.0 -> 34.1 / 11.7 -> 79.0 / 35.1 -> 112.6 | 28.7 -> 31.6 / 25.5 -> 37.9 / 43.3 -> 68.0 |
| share of wrong cells in another known core (d10) | 0.10 / 0.11 / 0.04 | 0.17 / 0.36 / 0.17 |
| input from the cued core onto wrong cells | 75 -> 136 / 99 -> 132 / 105 -> 145 (up 34 to 81%) | 152 -> 125 / 154 -> 123 / 135 -> 111 (down 18 to 20%) |
| same, onto silent non-core cells (d10) | 47 / 50 / 44 | 53 / 49 / 49 |
| inhibition (set 4) onto wrong cells | 565 -> 502 / 517 -> 507 / 607 -> 520 (down 2 to 14%) | 520 -> 509 / 543 -> 510 / 558 -> 540 (down 2 to 6%) |
| inhibition onto core cells | 573 -> 500 / 569 -> 506 / 542 -> 493 (down 9 to 13%) | 531 -> 563 / 551 -> 574 / 531 -> 575 (up 4 to 8%) |
- Potentiated set-3 synapses (w >= 1.5 x start): 3,772 -> 4,307 (+14.2%), 3,677 -> 4,484 (+21.9%), 4,598 -> 5,383 (+17.1%).
- Test arm (d10t) is close to the control on every measure (the update event does not change the picture).
- Wrong cells receive about 2.4 to 3.3 times the core input of silent non-core cells at day 10 (e.g. bite s117: 136 / 47 = 2.9).

## Predictions (declared, unchanged)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | potentiated count +20% on 3 of 3 | 0.60 | no (+14.2, +21.9, +17.1%: 1 of 3) | 0.3600 |
| 2 | wrong cells up on 3 of 3 | 0.85 | yes (both memories, all seeds) | 0.0225 |
| 3 | >= 50% of wrong cells in another memory's core | 0.50 | no (mean 0.158) | 0.2500 |
| 4 | core input onto wrong cells up on 3 of 3 | 0.65 | no (bite up 3 of 3, danger down 3 of 3) | 0.4225 |
| 5 | inhibition lags excitation on >= 2 of 3 | 0.55 | no (0: holds for bite on 3 of 3, fails for danger) | 0.3025 |
Mean: (0.36 + 0.0225 + 0.25 + 0.4225 + 0.3025) / 5 = 1.3575 / 5 = **0.272**.

## Reading (by the declared rule, then what the numbers show)
- **Declared rule: P1 and P4 fail, so Step 2A is NOT supported as declared; ask the reviewer before 2A.** P3 fails too: only 16% of the day-10 wrong cells are in another known memory's core, so the overlap case that Kania 2026 addresses is not the main source here. Caveat: "known cores" are only the 4 memories cued in each file (2 strong, 2 neutral), so 16% is a lower bound.
- **Bite (still re-experienced after day 5):** the core grows, its internal weights rise, its weights onto fringe cells rise (+34 to +81%), and inhibition onto bite and its fringe FALLS 9 to 14%. The base includes the IL rule (plateau-gated iLTD at CA3i to CA3), which depresses inhibition onto active cells; over days 6 to 10 it keeps lowering inhibition where bite is active. Fringe cells strongly driven by the core, with less inhibition, join the recall. This is a candidate, not a tested cause.
- **Danger (core unchanged):** internal weights fall 11 to 15% while total weight is conserved, and inhibition onto the core rises 4 to 8%. Its wrong cells rise less (except w1001) and get less core input. Danger erodes by its own core weakening, not by spreading.
- **So the 10-day precision loss has two different routes in this circuit**, neither of which is mainly "other memories bleeding in". The verified literature item that fits the bite route best is not Kania but the interaction of iLTD with ongoing plateaus (our own IL rule, Udakis 2020) together with fringe growth under weight normalisation.

## Cost
0.03 EUR. TODAY (4 Dec) 0.03 EUR; CUMULATIVE about 21.60 + 0.03 = **21.63 EUR**. 23 Nov envelope: 0.98 + 0.03 = 1.01 of 1.50. A trivial `python -c "print('x')"` was run on the PC by mistake while reading the result (no data, under 1 s); nothing else ran on the PC.

## Open for the reviewer / owner
1. Step 2A as planned (Kania I-to-E + I-to-I) is not supported by this diagnostic. Options to rule on: (a) keep 2A anyway as a mechanism test; (b) replace it by a test of the IL rule over 10 days (IL floor or restore change, or IL off after day 5, read against the day-10 reference); (c) look first at why danger's core weakens (no re-exposure after day 5? one more 0 EUR read of the event log).
2. Step 1 (day-10 IL reference, cap 0.70) is still needed for any 10-day guard reading, whichever option.
