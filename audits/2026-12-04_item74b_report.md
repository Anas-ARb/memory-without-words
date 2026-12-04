# Item 74 Step 1 + (b) report: stopping inhibitory LTD after day 5 raises inhibition onto the bite core and cuts wrong cells (3 of 3), but trades recall for precision: L1 fails (1 of 3), L2 fails (0 of 3), L3 holds; "supported" NO. Day-10 IL reference made; the Item 71 day-10 guard "failures" were mostly the 5-day reference

Written 2026-12-04 PC clock. Declaration audits/2026-12-04_item74b_declared.md (commit b25cefb, before any number). Scripts a0/i74b_cloud.sh, neura-cloud/run_i74b.sh; scorer a0/score74b.py (committed before the data). Scores audits/scores/2026-12-04/score74b.json (copied from results/i74b_cloud/results/i74b/score74b.json). Scored on the server (owner rule: nothing on the PC).

## Run
- One cpx62, 6 jobs at once, 10 lived days. Launcher begin 17:12:35, server up 17:15:50, STATUS "DONE: Item 74 Step 1 + (b) finished (6 jobs, scored)" at 19:23 (131 min after begin), 0 tracebacks, pre-launch gate passed (flag-off 1% bit-identical to 47b except world_dir; switch-on smoke recorded stop_day 0).
- The projection after the first unit (18:46, 0.43 EUR) was low: the switch (il5) jobs run the cue stage as well and were slower per day than the reference jobs. No stall, no cap kill.
- Switch acted as declared: on every il5 run the iltd summary shows stop_day 5 and 37 to 42 skipped plateau windows; iLTD updates 289,700 to 295,609 vs 614,472 to 644,249 with the switch off.

## Step 1: day-10 IL reference (median core_Q at f = 0, bite / danger)
| seed | day 5 | day 10 |
|---|---|---|
| w1170 s117 | 0.199 / 0.349 | 0.454 / 0.394 |
| w1170 s119 | 0.236 / 0.359 | 0.375 / 0.419 |
| w1001 s128 | 0.286 / 0.345 | 0.530 / 0.365 |
The bite reference roughly doubles from day 5 to day 10 (x 2.28, 1.59, 1.85); danger rises little (x 1.13, 1.17, 1.06). So G2 at day 10 must use the day-10 reference.

## Item 71 control re-read against the day-10 reference (bite / danger G2, line 1.25)
- off (Item 71 control): 0.919 / 1.210, 1.464 / 0.914, 0.861 / 0.485. Bite within 1.25 on 2 of 3 (s119 1.46 OUT); danger 3 of 3 IN.
- Item 71 test arm: 0.819 / 0.993, 1.346 / 1.201, 0.756 / 0.514. Bite 2 of 3 (s119 1.35 OUT); danger 3 of 3 IN.
- Read: the Item 71 statement "the guard fails in both arms at day 10" (bite G2 1.40 to 2.32 against the 5-day reference) came mostly from the 5-day reference. Against the day-10 reference only s119 bite is OUT, in both arms. The precision loss (strict) from day 5 to day 10 is unchanged by this re-read; it does not use the reference.

## (b) switch on (iLTD stops after day 5) vs off (Item 71 control), bite
| seed | recruited off -> on | strict off -> on | wrong cells per trial off -> on | inhibition onto core off -> on | G2 (day-10 ref) on |
|---|---|---|---|---|---|
| w1170 s117 | 0.511 -> 0.454 (-0.057) | 0.875 -> 0.893 (+0.017) | 34.1 -> 27.8 (-18%) | 500 -> 665 | 0.523 |
| w1170 s119 | 0.615 -> 0.562 (-0.054) | 0.814 -> 0.835 (+0.021) | 79.0 -> 62.5 (-21%) | 506 -> 661 | 1.030 |
| w1001 s128 | 0.710 -> 0.641 (-0.069) | 0.735 -> 0.798 (+0.063) | 112.6 -> 71.0 (-37%) | 493 -> 658 | 0.455 |
Danger (reported separately as declared): recruited 0.475 -> 0.463, 0.443 -> 0.424, 0.525 -> 0.481; strict 0.888 -> 0.908, 0.866 -> 0.871, 0.839 -> 0.904; G2 on 0.948, 1.139, 0.415.
Arithmetic, wrong cells: (34.08 - 27.79) / 34.08 = 18.5%; (79.04 - 62.46) / 79.04 = 21.0%; (112.63 - 71.04) / 112.63 = 36.9%.

## Lines (declared, unchanged)
- **M (switch acted): inhibition onto the bite core higher with the switch on, 3 of 3: MET** (+33%, +31%, +34%).
- **L1 precision (bite strict >= off + 0.03 on >= 2 of 3): NOT MET**, 1 of 3 (s128 +0.063; s117 +0.017, s119 +0.021).
- **L2 recall kept (bite recruited >= off - 0.03 on 3 of 3): NOT MET**, 0 of 3 (drops 0.054 to 0.069).
- **L3 guard (every G2 <= 1.25 against the day-10 reference): MET**, 6 of 6 (max 1.139).
- **"Supported" (L1 and L2 and L3): NO.**

## Reading
- The cause is confirmed in direction, not as a fix: weakened inhibition does carry part of the precision loss (inhibition back up -> 18 to 37% fewer wrong cells, precision up on 3 of 3), but simply keeping inhibition high also costs recall on every seed. Inhibition acts as a single precision-recall dial here, so a day-based stop is not a solution (as declared in brain-way line 5, it was a diagnostic).
- What a real fix would need, stated as a question for the reviewer, not a plan: inhibition that is selective (onto cells outside the core, not onto the core itself). With the switch on, inhibition rose about equally onto the core (500 -> 665, 506 -> 661, 493 -> 658: +33%, +31%, +34%) and onto the wrong cells (502 -> 724, 507 -> 700, 520 -> 699: +44%, +38%, +34%), which is why recall fell with precision.
- Nothing retuned; no line moved.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | M: inhibition onto the bite core higher with the switch on, 3 of 3 | 0.85 | 1 | 0.0225 |
| 2 | bite wrong cells per trial lower with the switch on, 3 of 3 | 0.55 | 1 | 0.2025 |
| 3 | L1 holds | 0.45 | 0 | 0.2025 |
| 4 | L2 holds | 0.70 | 0 | 0.4900 |
| 5 | L3 holds | 0.35 | 1 | 0.4225 |
| 6 | "supported" | 0.25 | 0 | 0.0625 |
| 7 | IL reference bite day 10 > day 5 on 3 of 3 | 0.60 | 1 | 0.1600 |
| 8 | Item 71 control bite G2 <= 1.25 vs the day-10 reference on >= 2 of 3 | 0.45 | 1 | 0.3025 |
Mean: (0.0225 + 0.2025 + 0.2025 + 0.49 + 0.4225 + 0.0625 + 0.16 + 0.3025) / 8 = 1.865 / 8 = **0.233** (worse than my recent average; the big misses were L2 at 0.70 and L3 at 0.35: I expected recall to hold and the guard to fail, and it was the other way round).

## Cost
- Launcher begin 17:12:35 to "server gone" 19:26:28 = 2 h 13 min 53 s = 2.231 h x 0.2452 EUR/h = **0.55 EUR** (the launcher line says 2.18 h / 0.54 EUR from whole minutes; I use the longer span). Server deleted 19:26:27; Hetzner list checked empty. **IN** the declared 0.65 to 0.75 range? No: cheaper (OUT, below); cap 1.00 not reached.
- **TODAY (4 Dec): 0.03 (Step 0a) + 0.55 = 0.58 EUR. CUMULATIVE (since 4 Dec, owner reset): 0.58 EUR.** Owner envelope 2.0 EUR (hard stop 1.80): 0.58 used, 1.22 left before the hard stop.
