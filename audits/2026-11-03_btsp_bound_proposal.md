# Proposal (not declared, not built): a bound on BTSP plateau firing (2026-11-03)

Sources: `audits/2026-11-03_plateau_bound_literature.md` (full texts read, tags below), `audits/2026-11-03_plateau_trigger.md` (the code), `audits/2026-11-03_redistribution_diagnostic_result.md` (the cause: continued BTSP).

## Why

In the R6a form the plateau trigger is D18's threshold: every event-ensemble cell whose event inputs reach half their expected count gets a plateau in every event window, every day, with no fall-off (`cpm/circuit_d18.py` lines 141, 177, 218). The same ~13% of CA3 cells are re-potentiated on every event visit and end with about two thirds of all spikes. Real CA1 stops forming new fields as an environment becomes familiar, and two mechanisms are proposed for that.

## Correction to an earlier record

The Priestley 2022 figure used earlier ("about 60% on first exposure, under 40% over 3 days") is the **share of new fields classed BTSP-like** (Fig. 5E, VERIFIED), not a per-cell plateau or new-field probability. Plateau probability itself is not measured there. What it does measure: new fields accumulate roughly exponentially over trials, with tau 3.9 trials in a familiar and 6.4 trials in a novel environment (VERIFIED).

## The two candidate terms (equations and sources)

**B1. Familiarity fall-off (per cell and memory).** When a cell's threshold is crossed in a window with event g, the plateau fires with probability

    P_fire = exp(-n_cg / tau_f)

where n_cg is the number of plateaus cell c has already had with event g on (counted by the new HN1 counter) and tau_f = 4 visits.
- **Source of the shape and tau:** Priestley 2022, new fields accumulate exponentially over trials, tau 3.9 (familiar) to 6.4 (novel) trials (VERIFIED). **Mapping (MINE, not in the paper):** an exponential accumulation of fields over trials means the per-trial chance of a new field falls as exp(-n / tau); applying it per cell and memory, with one event visit as one trial, is my reading.
- The first plateau is untouched (n = 0 gives P = 1), so day-1 learning is unchanged.

**B2. Inhibition gate from the growing representation (per memory, Milstein 2021).**

    R_g = (cells of ensemble g already potentiated) / (size of ensemble g)
    P_fire = p_max x (1 - R_g / alpha)   if R_g < alpha,   0 otherwise

- **Source:** Milstein 2021 Methods, "Goal-directed spatial learning model", Eq. 19: one inhibitory element R_INH = lambda x (summed CA1 rates), lambda set so R_INH = 1 when fields tile the track; Eq. 20: plateau probability is a descending sigmoid of R_INH below the target alpha_basal = 0.5 and 0 above it (VERIFIED). Grienberger and Magee 2022: a cell plateaus when its EC3 input minus feedforward inhibition crosses a threshold; EC3 activity stays steady while new-field formation falls (Fig. 6a) (VERIFIED); feedback-inhibition gating is their proposal, not a measurement.
- **Departures (MINE):** R_g counts potentiated ensemble cells instead of summed rates (the model's "growing representation" for one memory); the sigmoid's slope is NOT VERIFIED (only in Milstein's code), so a linear ramp to 0 at alpha stands in; alpha = 0.5 from Milstein; p_max = 1 keeps the first plateaus as now. "Potentiated" = the cell's set-1 sum at least 2% above its target (the measured N-arm tail reached +7.9%).

## Test design (declared diagnostic under D45, report only)

- **Form:** D47 R6a, 4 days, HN1 with the plateau counter, seeds 115 to 118.
- **Arms:** ON-C (current base, rerun with the counter, so plateau counts exist for the control), B1, B2. Reused: ON, B, F, N (no counts).
- **Build:** harness first, so the model and version hash stay unchanged for the test: before each plastic visit window, the harness sets the threshold to 0 for the blocked cells for that window only (the threshold is a circuit array, `c.thr`) and restores it after; draws from default_rng([seed, 37, window index]). If a bound is adopted, it moves into the circuit as a declared model change with a new version hash.
- **Checks:** unblocked cells' thresholds unchanged; a blocked cell has no plateau in that window (counter); first plateaus (n = 0) never blocked in B1; R_g logged per window in B2.
- **Outputs per arm and day:** plateaus per day, plateau cells, the share of day 2 to 4 plateau cells with a day-1 plateau, ensemble share of spikes, top 1% share, p95/p5, ensemble/other, cue mean, gate (c), set-1 p5/p50/p95, CA3 peak 1-s rate.

## Time and cost (measured times)

- BTSP-on R6a 4-day job: 56 to 61 min on cpx62 (option A at 8 parallel, arm N at 4). At most 8 per wave (option A ran 8; per-job RAM for this form is not measured, so 8 is the proven ceiling).
- **Option 1 (recommended): 12 jobs (ON-C, B1, B2 x 4 seeds), 8 + 4 in two rounds:** about 2 x 60 min + about 10 min boot and smoke + 3 min teardown = about 2.2 h x 0.2452 = **about 0.54 EUR**.
- **Option 2: 8 jobs (B1, B2) in one wave:** about 1.1 h, **about 0.27 EUR**, but no plateau counts for the control.
- Build: about 1 h of harness code, a 1% smoke on the PC (about 2 min).

## Predictions (MINE, on record if approved)

| ID | Prediction | P |
|---|---|---|
| P-B1a | B1: day-4 ensemble/other at or below 1.4 on all 4 seeds | 0.5 |
| P-B1b | B1: day-2 cue mean within 5% of ON on all 4 (day-1 learning unharmed) | 0.7 |
| P-B2a | B2: day-4 ensemble/other at or below 1.4 on all 4 | 0.45 |
| P-B12 | Gate (c) passes on at least 2 of 4 in B1 or in B2 | 0.4 |
| P-ONC | ON-C: plateaus on days 2 to 4 sit on cells that had a day-1 plateau for at least 60% of plateau cells | 0.6 |

## What each outcome means

- **B1 or B2 brings days 3 and 4 into the hc-3 range (p95/p5 at most 58) and holds the cue mean:** declare that term as a model change, built into the circuit with a new version hash.
- **Both reduce but do not remove it:** combine B1 and B2 (one more wave).
- **Neither changes it:** the problem is not repeat plateaus but per-plateau size; look at the rule's step size (btsp_kp, km) against Milstein's measured amplitudes.
- **Day-1 learning hurt (P-B1b fails):** the bound acts too early; raise tau_f or alpha.

## Fit with Q6b (Li 2024) and the two triggers

- **Q6b** adds plateau-gated symmetric BTSP on set 3 (CA3 to CA3), where Li 2024 places CA3 BTSP. It would share the same plateaus. Without a bound, set-3 BTSP would re-potentiate the same cells on every event visit, the path that ran away before D47. So the bound is a prerequisite for Q6b, and it should be designed on the shared trigger. The rule's shape, window and CA3 plateau rates still wait for the owner's Li 2024 PDF (STAR Methods).
- **Two triggers exist:** the R6a form uses the D18 threshold trigger; the T1-S and step-4 runs use the D36a scheduler (one plateau per memory and place, then "formed"). The test above targets the D18 trigger. In D36a, B1 would replace the one-shot "formed" cut-off with the graded exp(-n / tau_f). **Owner decision needed:** which trigger is the base going forward, so the bound is built once.
