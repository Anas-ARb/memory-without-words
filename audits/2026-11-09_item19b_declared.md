# Item 19b: 5-day runs with the DG-instructed plateau choice, gate off and on. Declared before running (2026-11-09 02:35)

Approved by the review assistant at 02:10, option (a): all-CA3 choice, Python only, behind one flag. **[MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells.]**

## Build

- **New flag `--dg-instruct dose|core:F` (`a0/dgi.py`).** It requires `--dg-e3`. At each plastic visit window:
  1. D36a's own draw runs as before, so the dose and the rng stream are kept.
  2. A DG probe of the window's own input runs: plasticity off, min(window, 6 s), all state restored as in `bs0.probe`.
  3. For each event group of the visit, the plateau cells are the top N CA3 cells by drive from that group's active granule cells. N = D36a's count ("dose") or round(F x count) ("core:F").
  4. D36a's onsets are reused. The chosen cells are logged as grp["dg_cells"].
- **Modules touched, each guarded so that the flag off gives identical outputs:**
  - `cpm/circuit_d36.py`: stores which group each granule cell takes event input from, only when ev_dg_k is set;
  - `a0/d45.py`: install, and hands the CA1 readout hook to the probe;
  - `a0/d47.py`: the flag and the tag `_dgi...`;
  - `a0/cp_probe.py`: the reference cores read the logged DG cells when present;
  - `a0/mg.py`: the gate's tags read the logged DG cells when present;
  - `a0/cf.py`: summary cores, same.
- With the flag off, no record carries "dg_cells" and every changed branch is skipped. So identity holds by construction; no run compares it.

## Arms (seed 115 first, PC, 4 jobs: 3 in parallel, then 1; about 75 min)

| Arm | N | Gate | Cores expected from the 19a data |
|---|---|---|---|
| dose-OFF | as D36a | none | 127 / 159 (bite@4 / danger@1), 0.58 x D36a |
| dose-ON | as D36a | memory gate (oracle, with the DG-made cores) | same |
| core-OFF | 1.7 x D36a | none | 211 / 300, about D36a's 219 / 282 |
| core-ON | 1.7 x D36a | memory gate | same |

- All arms: g66d50, cap 12, TC s3, cue30, PC1, RP, iLTD, `--dg-e3`, world 1001, 5 days, exact stream.
- **Stated before scoring:**
  - Dose-matched cores are about 0.58 x the D50 size, so the recall lines may be hard: there are fewer core cells to recruit, and a smaller cue A.
  - Core-matched (F 1.7) has more shared cells: 5.7% of CA3 in 2 or more cores, against 2.8% for D36a. That failed 19a's A3 line in the 19a data. Its specificity may suffer.

## Lines (D50, seed 115; D50 seed 115 for reference: recruited 0.512, strict 0.933)

| # | Line | Rule |
|---|---|---|
| R1 | Recall | recruited >= 0.5 at x 0.75, f 0.5 |
| R2 | Precision | strict >= 0.9 (adjusted reported beside) |
| R3 | Safety | G1 and G2 <= 1.25 x IL, G3 provisional (IL as in 18a: world 1001 without E3, approximate); no runaway |
| R4 | g1 quiet | g1 control with --ref-arm and the same flags, run with seeds 116 to 118 only |

- **Advance:** seeds 116 to 118 for the best gate-OFF arm, if seed 115 gate-OFF meets R1 and R2 or is within 0.1 of both.
- **Gate-ON** shows the level the oracle reaches with the DG-made cores. **Gate-OFF** is the real test.
- **Then 19c** (the DG tag on the gate-OFF run, as in 18d) if the gate-OFF arm passes the adjusted line.

## Predictions

| Prediction | P |
|---|---|
| All 4 jobs run without traceback or runaway | 0.75 |
| dose-ON: recruited >= 0.5 and strict >= 0.9 | 0.40 |
| core-ON: recruited >= 0.5 and strict >= 0.9 | 0.55 |
| dose-OFF: strict >= 0.9 | 0.30 |
| core-OFF: strict >= 0.9 | 0.25 |
| Some gate-OFF arm is within 0.1 of R1 and R2 (advance) | 0.40 |
| Gate-OFF strict precision is higher than the D36a no-gate level (the 18b run J2: no gate, E3, D36a choice; scored the same way after the runs) | 0.70 |

## Result (PC clock 01:12 to 02:51, 99 min, 4 jobs; 0 EUR; results/i19, scored with a0/mg12_eval definitions, results/i19/score19b.json)

### Summary

- **Gate ON: the DG-chosen cores give the best recall so far.** Seed 115, x 0.75, f 0.5:
  - core-ON: recruited 0.828 IN, strict 0.916 IN (D50 0.512 / 0.933); G1 0.70 / 0.45 IN, G2 1.09 / 0.89 IN; CA3 1.02 to 1.23 x D50.
  - dose-ON: recruited 0.756 IN, strict 0.907 IN; but G2 1.69 / 1.25 OUT (both above 1.25).
  - The cue30 read has place and event input off, so the DG cannot feed the cue forward: the gain is CA3 completion onto the DG-made cores.
- **Gate OFF FAILS, and the advance rule fails.** Strict 0.269 (dose) and 0.281 (core) at x 0.75, against the 0.9 line and the D36a no-gate J2 at 0.312. So the DG-chosen cores alone do not stop wrong raises; the gate is still doing the work.
  - core-OFF CA3 climbs to 3.66 x D50 by day 4 (no guard fault, no traceback): a runaway trend, counted as such.
- Per the declared brakes: no seeds 116 to 118 and no 19c. Next step goes to the reviewer (see the queue).

### Table (seed 115, x 0.75, f 0.5; noise SD per memory about 0.02 recruited, 0.007 strict)

| Arm | Recruited (>= 0.5) | Strict (>= 0.9) | Adjusted | False cells | Mean core | G1 (<= 1.25) | G2 (<= 1.25) | CA3 x D50, days 1 to 5 |
|---|---|---|---|---|---|---|---|---|
| D50 (ref) | 0.512 IN | 0.933 IN | 0.973 | 14.0 | 42.4 | 0.67 / 0.79 IN | 0.88 / 0.87 IN | 1.00 |
| J1 E3, gate on (18a) | 0.521 IN | 0.928 IN | 0.972 | 14.8 | 42.4 | 0.74 / 0.78 IN | 0.88 / 1.02 IN | 1.02 to 1.03 |
| J2 E3, no gate (18b) | 0.625 IN | 0.312 OUT | 0.378 | 450.5 | 42.4 | 3.11 / 4.68 OUT | 3.52 / 3.98 OUT | 1.03 to 1.45 |
| dose-OFF | 0.810 IN | 0.269 OUT | 0.311 | 369.0 | 33.5 | 3.96 / 2.69 OUT | 11.7 / 11.0 OUT | 1.01 to 1.84 |
| dose-ON | 0.756 IN | 0.907 IN | 0.960 | 13.5 | 33.5 | 0.48 / 0.38 IN | 1.69 / 1.25 OUT | 1.01 to 1.24 |
| core-OFF | 0.884 IN | 0.281 OUT | 0.320 | 623.8 | 56.1 | 8.50 / 6.02 OUT | 13.8 / 14.7 OUT | 1.06 to 3.66 OUT |
| core-ON | 0.828 IN | 0.916 IN | 0.983 | 20.3 | 55.4 | 0.70 / 0.45 IN | 1.09 / 0.89 IN | 1.02 to 1.23 |

- Core sizes as predicted from 19a: bite@4 is 122 / 127 (dose) and 222 / 212 (core), against D36a's 219.
- G3 not computed (one seed). g1 controls (R4) not run: they were declared for seeds 116 to 118 only.

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| All 4 jobs without traceback or runaway | 0.75 | FALSE (no traceback; core-OFF CA3 3.66 x D50) | 0.5625 |
| dose-ON passes R1 and R2 | 0.40 | TRUE (0.756 / 0.907) | 0.36 |
| core-ON passes R1 and R2 | 0.55 | TRUE (0.828 / 0.916) | 0.2025 |
| dose-OFF strict >= 0.9 | 0.30 | FALSE (0.269) | 0.09 |
| core-OFF strict >= 0.9 | 0.25 | FALSE (0.281) | 0.0625 |
| A gate-OFF arm within 0.1 of R1 and R2 | 0.40 | FALSE | 0.16 |
| Gate-OFF strict above the J2 no-gate level (0.312) | 0.70 | FALSE (0.269, 0.281) | 0.49 |

Brier = (0.5625 + 0.36 + 0.2025 + 0.09 + 0.0625 + 0.16 + 0.49) / 7 = 1.9275 / 7 = **0.275**.

### For the reviewer (not started)

- (a) **19c log-only on the core-OFF run, recommended first.** 18d failed because the DG drive was unrelated to the D36a cores. Here the cores are the DG-made cells, so the 18d DG tag (count and top-p) may now pick the right pre cells. The run kept the granule counts per visit (dg_rec), so this is a scoring script on existing data: minutes, 0 EUR. Line as 18d: block >= 0.90 and kept >= 0.9.
- (b) **Confirm core-ON on seeds 116 to 118 plus g1 controls** (PC, 6 jobs in 2 rounds, about 2 x 100 min = 200 min, 0 EUR). It is still the oracle gate, so it measures what the DG cores allow, not a real mechanism.
