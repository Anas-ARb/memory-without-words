# D18 results review: BTSP end to end, lived day 1, read fresh on day 2 (neuro-auditor)

Neuro-auditor, 2026-11-01. Read only, except this file. No code, run, config or git change. No world-1 sealed recall
file opened. No .env or secret file read. Literature: the PMC full text of Milstein 2021 (PMC8776257) fetched from
Europe PMC with no email or personal data sent. Python was used only on the run json, on cpm.world.build(1) for place
overlaps, and for the rule arithmetic, all from my scratchpad.

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result. Report-only; licenses nothing (D11)._

Run reviewed: results/d18/b208875fe074f9097bc7fcdee79330d3cb2c02ef316dd7adee32f47c6f09894a/ (d18_record.json and the
ten w1_s<seed>_<B|T>.json). Marks: SHOWN (recomputed from run files, code or paper text), ESTIMATE (my arithmetic or
inference), NOT VERIFIED.

## Verdict in short

- **Primary outcome confirmed.** BTSP 146 of 150, twin 0 of 150 on the same cues; c = 146, b = 0; one-sided exact
  McNemar p = 1.12e-44 (SHOWN, recomputed from the probes with my own p99 thresholds). The day-1 pairings are
  detected above the twin.
- **A1 confirmed as reported:** per seed 1.00, 0.967, 1.00, 1.00, 0.90; mean 0.973; 5 of 5; holds (SHOWN).
- **No bug found that inflates W through BTSP.** ET, IS, the units, the trigger, one plateau per window, the 3 x w0
  clip, the 2 x w0 STDP step and the resets all match D18 and Milstein 2021 eq. 1, 8, 9 (SHOWN). The paper's fitted
  values match params_d18.json (SHOWN from the full text).
- **The 0.5 x w0 overshoot is pair STDP, not a late plateau.** One plateau under the declared rule cannot take W above
  2.14 x w0 at any onset time (SHOWN by integration). Measured W at window end is 2.42 to 2.62, so at least 0.28 to
  0.48 x w0 must come from pair STDP in the same window; at the trigger's likely onset the STDP share is about 0.44 to
  0.67 (ESTIMATE). Ensemble cells fired about twice as fast in the BTSP window as in the twin's (42.3 vs 21.0 Hz,
  SHOWN), and the STDP share is about 2.3 times the twin's (ESTIMATE). The builder's "later onset" reading can explain
  at most +0.18 x w0 and is not supported as the main cause.
- **The prediction was wrong, not the build.** The plan set in-window pair STDP at "about +/-0.05, not computed"; the
  twin alone shows +0.16 to +0.30. The level-to-hit mapping held: at the measured levels (2.16 to 2.36) the D15 curve
  predicts about 0.94 to 0.99, and 0.973 was measured.
- **Option (i) held:** every plateau-bearing cell had exactly one plateau per window; a second plateau in one window is
  impossible by construction (section 4).
- **Concerns that limit what D18 can say:** A1 holds only because pair STDP, amplified by BTSP's own first step, carried
  W past the 2.02 margin; ECi during detected cues reached 106.9 Hz (14.7% of read cues above 60 Hz, none in the twin
  or in D15s at 1.8 and 1.9); route-neighbour W was not recorded; the "non-similar route neighbour" read rests on one
  place.

## 1. Violations and concerns by severity

| Sev | Item | Finding | Mark |
|---|---|---|---|
| High (prediction) | W at window end | Plan omitted in-window pair STDP (+/-0.05 assumed); real share about 0.44 to 0.67 x w0 in the BTSP arm | SHOWN bound, ESTIMATE split |
| High (interpretation) | A1 "holds" | Rests on STDP amplification beyond the declared BTSP arithmetic; the BTSP part alone would land near 1.95 at the window end | ESTIMATE |
| Medium | ECi during read cues | mean 38.5, max 106.9 Hz, 14.7% above 60 Hz at detected P cues; twin and L0 1.5 to 1.7 Hz; D15s at 1.8 to 1.9 max 53.6 Hz | SHOWN |
| Medium | Build check | The 2-cell check tests the update helper against itself at a finer dt; it does not exercise the kernel's ET, IS or trigger wiring | SHOWN (code) |
| Medium | Missing record | Route-neighbour set-1 W not recorded; BTSP and STDP increments not recorded separately; plateau onset not recorded | SHOWN |
| Low | Prediction definition | "After sum conservation 1.862 to 1.893" used full convergence; item 6 defines it as after that call's scaling (rate 0.5, factor 0.957 to 0.969 measured) | SHOWN |
| Low | Extras confound | For P 6 and P 8 the similar partner (7, 9) is also the place passed just before P; "route neighbour about 0" rests only on place 2 before the tavern (1 of 50) | SHOWN |
| Low | Controls | cross P' read G 0.067 on seed 105; L0 0.067 on seed 105 (pooled L0 4 of 150) | SHOWN |
| Low | Loop gain | BTSP 1.10 to 1.75 (8 of 15 rounds above 1.3); twin 0.67 to 1.75 is a ratio of near-zero drives, not informative | SHOWN |
| Info | By-construction results | "Non-ensemble plateaus 0" and "max 1 per window" are guaranteed by the code; they are checks, not findings | SHOWN (code) |

## 2. Recomputed outcomes (SHOWN unless marked)

Hit = ev_hz[G] above the state's own p99 of its 100 baseline cues, cue order matched by k.

| Seed | Round P, G (P', G') | BTSP hit | Twin | Cut-loop hit | L0 | W pre-scale | W post-scale | Twin W post | Freeze W = read level | Twin level | Loop gain B / T | Ens rate in window B / T (Hz) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101 | 6, 7 (8, 0) | 1.0 | 0 | 1.0 | 0 | 2.433 | 2.344 | 1.218 | 2.294 | 1.217 | 1.65 / 1.06 | 47.0 / 25.6 |
| 101 | 19, 2 (20, 5) | 1.0 | 0 | 1.0 | 0.1 | 2.487 | 2.381 | 1.256 | 2.284 | 1.232 | 1.51 / 0.84 | 54.6 / 33.8 |
| 101 | 8, 5 (16, 0) | 1.0 | 0 | 1.0 | 0 | 2.500 | 2.423 | 1.241 | 2.247 | 1.182 | 1.75 / 0.88 | 45.9 / 27.3 |
| 102 | 8, 5 (0, 3) | 1.0 | 0 | 1.0 | 0 | 2.451 | 2.363 | 1.181 | 2.188 | 1.157 | 1.44 / 0.75 | 40.7 / 18.8 |
| 102 | 6, 7 (16, 5) | 1.0 | 0 | 1.0 | 0 | 2.542 | 2.459 | 1.158 | 2.345 | 1.133 | 1.22 / 0.90 | 35.6 / 12.4 |
| 102 | 19, 2 (3, 7) | 0.9 | 0 | 0.9 | 0 | 2.589 | 2.498 | 1.294 | 2.358 | 1.262 | 1.13 / 1.00 | 36.9 / 17.1 |
| 103 | 8, 5 (6, 0) | 1.0 | 0 | 1.0 | 0 | 2.420 | 2.333 | 1.203 | 2.160 | 1.167 | 1.12 / 0.67 | 40.8 / 18.0 |
| 103 | 6, 7 (4, 6) | 1.0 | 0 | 0.7 | 0 | 2.420 | 2.341 | 1.187 | 2.235 | 1.168 | 1.13 / 1.12 | 39.1 / 17.6 |
| 103 | 19, 2 (16, 0) | 1.0 | 0 | 1.0 | 0 | 2.544 | 2.449 | 1.218 | 2.324 | 1.205 | 1.36 / 0.90 | 43.9 / 23.9 |
| 104 | 8, 5 (22, 1) | 1.0 | 0 | 1.0 | 0 | 2.500 | 2.411 | 1.275 | 2.267 | 1.233 | 1.40 / 1.36 | 44.3 / 23.7 |
| 104 | 19, 2 (8, 7) | 1.0 | 0 | 1.0 | 0.1 | 2.543 | 2.455 | 1.206 | 2.347 | 1.183 | 1.28 / 0.67 | 35.6 / 15.9 |
| 104 | 6, 7 (0, 4) | 1.0 | 0 | 1.0 | 0 | 2.465 | 2.378 | 1.239 | 2.305 | 1.205 | 1.40 / 1.19 | 43.5 / 22.1 |
| 105 | 8, 5 (20, 0) | 1.0 | 0 | 1.0 | 0 | 2.477 | 2.395 | 1.241 | 2.215 | 1.201 | 1.27 / 1.45 | 45.3 / 22.9 |
| 105 | 6, 7 (19, 6) | 0.7 | 0 | 0.5 | 0.2 | 2.551 | 2.465 | 1.240 | 2.328 | 1.215 | 1.10 / 1.75 | 40.2 / 16.3 |
| 105 | 19, 2 (6, 8) | 1.0 | 0 | 1.0 | 0 | 2.616 | 2.521 | 1.298 | 2.356 | 1.260 | 1.35 / 0.80 | 40.7 / 19.3 |

Ensemble rate in window = templates_ca3[P] (the mean CA3 counts of the day-1 visit windows at P; P is visited once)
over ens(G), divided by window_ms(dwell). Every run is complete, every gate passes, max set-1 W at the freeze 2.858 to
2.862 x w0 (under 3), set 4 exactly 3.0 mV (SHOWN).

Controls (SHOWN): control false 1 of 150 (seed 102, 0.033 seed mean); cross P read G' 1 of 150; cross P' read G 3 of
150 (seed 105 0.067, seed 104 0.033); L0 4 of 150 (seed 105 0.067, seeds 101 and 104 0.033). Under a p99 threshold
about 1% per cue is expected; 4 of 150 has P(X >= 4) about 0.07 under 1% (ESTIMATE), so not alarming.

Extras (SHOWN): place 7 for P 6: 29 of 50; place 9 for P 8: 43 of 50; together 72 of 100 = 0.72. Place 2 before the
tavern: 1 of 50.

Day rates (SHOWN): ECi B 24.1, 17.6, 19.2, 19.0, 20.0 Hz; T 16.0, 11.1, 12.7, 12.2, 12.6. CA3i B 10.1, 9.6, 9.9, 9.9,
9.9; T 9.0004, 8.78, 8.94, 8.87, 8.96.

### Predictions scored (D18 item 7)

| Prediction | Measured | Score | Builder's score |
|---|---|---|---|
| W at window end 1.944 to 1.979 | 2.420 to 2.616 | MISSED | agrees |
| After sum conservation 1.862 to 1.893 | 2.333 to 2.521 (definition differs, see section 1) | MISSED | agrees |
| Read level 1.73 to 1.84 | 2.160 to 2.358 | MISSED | agrees |
| Hit 0.52 to 0.69 | 0.973 | MISSED | agrees |
| A1 fails | holds | MISSED | agrees |
| Control false at most 0.033 per seed | max 0.033 | MATCHED (at the bound) | agrees |
| Cross at most 0.033 per seed | 0.067 (seed 105, P' read G) | MISSED on one seed | agrees |
| L0 at most 0.033 | 0.067 (seed 105) | MISSED on one seed | agrees |
| Twin hit 0.00 to 0.10 | 0.00 | MATCHED | agrees |
| McNemar p < 0.05 | 1.1e-44 | MATCHED | agrees |
| Ensemble plateau fraction 0.95 to 1.0 | 1.0 in all 15 windows | MATCHED | agrees |
| Non-ensemble plateaus 0 | 0 | MATCHED (by construction) | agrees, add "by construction" |
| Route-neighbour read about 0 | 1 of 50 (one place only) | MATCHED, thin | agrees, add "one place" |
| Similar partner 0.3 to 0.4 | 0.72 | MISSED | agrees |
| Route-neighbour W 0.98 to 0.99 | not recorded | NOT MEASURED | agrees |
| ECi day 1 11 to 19 Hz | B in range on seeds 102 and 104 only | MISSED on 3 of 5 | agrees |
| CA3i 7.5 to 9 Hz | B 9.6 to 10.1 | MISSED | agrees (twin seed 101 is 9.0004, just outside; the prediction was for the BTSP arm) |
| Loop gain 1.05 to 1.3 | B 1.10 to 1.75, 8 of 15 above 1.3 | MISSED | agrees |
| PC about 37 min | about 16 min (log; file times 23:50 to 00:01 consistent) | MISSED, cheaper | agrees, NOT VERIFIED by me beyond file times |

The builder's results entry is correct in every number I recomputed.

## 3. Build audit against D18 and Milstein 2021 / Bittner 2017 (SHOWN from cpm/circuit_d18.py and the paper)

- **Parameters.** Milstein's fitted means (full text): tau_ET 863.91 ms, tau_IS 542.76 ms, alpha+ 0.24, beta+ 30.32,
  alpha- 0.09, beta- 2,260.61, k+ 2.27/s, k- 0.33/s, Wmax 4.02. params_d18.json has 0.864 s, 0.543 s, 0.24, 30.3,
  0.09, 2,261, 2.27, 0.33 and Wmax 3 (departure a). Match.
- **Eq. 1.** The code uses k- in the depression term, as eq. 1 does (the methods' eq. 16 prints k+ twice; the plan
  caught this). Milstein integrates per lap and states that continuous updates in 10 ms steps give equivalent results;
  the code integrates continuously at 0.25 ms. Fine.
- **q.** btsp_q is the generalised sigmoid of eq. 10 and 11, 0 at 0 and 1 at 1. Match.
- **ET (eq. 8).** et += dt/tau_et_ms x (rates_in / 40 - et), dt and tau both in ms, rates in Hz, only for EC cells,
  only while plasticity is on. Encoder rates are exactly 40 or 0.5 Hz, so ET is at most 1, as the paper requires.
- **IS (eq. 9).** lam_is = 1 / (1 - e^(-300/543)) = 2.356, so IS peaks at 1 at plateau end. IS is driven only while
  plat_t > 0, so only plateau cells ever have IS above 0.
- **Update scope.** The BTSP loop runs over pl_idx of the plateau cell (its incoming plastic synapses) and skips any
  synapse not in set 1. Non-plateau cells are never touched (their IS is 0).
- **dt.** dt_s = 0.25 / 1000 s, matching k in /s.
- **Trigger.** thr = 0.5 x n_set2 x 40 Hz x 0.05 s = n_set2 arrivals in a 200-step ring (50 ms). Cells with no set-2
  input get thr 0 and are skipped. Counting happens only for enabled set-2 synapses while plastic. Fires only when
  trig = plastic and bins, so only in a visit window (the one bins=True call in _visit; probes run plasticity off).
- **STDP step and clip.** wstep is a copy of the D16 wcap (2 x w0), taken before wcap is raised to 3 x w0 on set 1.
  The STDP lines use wstep for the step and wcap for the clip. _scale clips at the raised wcap. As declared.
- **Resets.** decay() calls reset_btsp() on any lived advance (ET, IS, plat_t, ring, counters, plat_done).
- **Persistence after the window.** The order is advance, D3 slots, visit window. Rehearsal (21:00) and sleep can run
  after a window without an advance in between, but no plateau-bearing window precedes them on day 1 (the event
  windows are followed by later visits, each starting with an advance). Even if it happened, IS left at window end is
  about e^(-4.65/0.543) = 2e-4, giving dW about 1e-5 x w0 per s (ESTIMATE). No leak.
- **Twin.** btsp false returns super().run, the D16 path; switch-off identity passed (SHOWN in TUNING_LOG, not rerun).
- **2-cell check.** Reproduces 2.1386 (my independent integration: 2.1388, SHOWN). But it calls btsp_dw in a Python
  loop and compares it with itself at a finer dt; the kernel's ET, IS, trigger and synapse selection are not exercised.
  It could not have caught a wiring bug. I found none by reading, and the bound in section 5 rules out a BTSP-side
  inflation large enough to matter, but a kernel-level check is still missing.

No bug found. Every inflation route the caller listed was checked and is closed.

## 4. Plateau counts per cell per visit window (owner's question)

- **Saved fields (SHOWN):** for every visit window, n_plateau_cells, n_plateau_non_ensemble, max_plateaus_per_cell,
  and per group frac_ens_plateau. Per-cell counts were not saved. The twin has no plateau fields (no BTSP).
- **Values (SHOWN):** in all 15 event windows (5 seeds x places 8, 6, 19): n_plateau_cells 12, non-ensemble 0, max 1,
  frac_ens_plateau 1.0. In all 40 event-free windows: 0 cells, max 0. Every ensemble has 12 cells and each window
  presents one group.
- **Distribution, derived exactly from those fields:** in each event window, all 12 ensemble cells had exactly 1
  plateau (12 cells with at least 1, maximum 1), and every other CA3 cell had 0. Over the run: 180 plateaus in the
  BTSP arm, all single, none outside an event window. Nothing more is needed to state the distribution; what cannot be
  shown is plateau onset time within the window and the CA3i level at each plateau (not saved).
- **By construction (SHOWN, code):** the trigger requires not plat_done[i] and sets plat_done[i] = True on firing, so
  a second plateau in the same kernel call is impossible. plat_done is cleared only at the start of a call with
  trig = plastic and bins (one visit window) and in reset_btsp (lived advance). A visit window is exactly one such call
  (cpm/run.py _visit). Calls with trig false (D3 slots, rehearsal, sleep, probes) cannot start a plateau.
- **One edge, not reached:** a plateau that started in the last 300 ms of a window would keep plat_t running into the
  next kernel call if no advance came first. That would lengthen one plateau, not add a second, and on day 1 every
  event window is followed by an advance.
- **Plainly: no cell had more than one plateau in any window. The result is under the declared option (i), not (ii).**

## 5. Why W at window end is 2.42 to 2.62, not 1.94 to 1.98

**The BTSP-only ceiling (SHOWN by integrating eq. 1, 8, 9 with the run's values; ET from 0.137 after the D3 slots,
rising at 40 Hz; one 300 ms plateau at onset t):**

| Onset t | 0.03 s | 0.05 s | 0.1 s | 0.2 s | 0.5 s | 1 s | 2 s | ET fixed at 1 |
|---|---|---|---|---|---|---|---|---|
| W, 5 s window | 1.945 | 1.956 | 1.979 | 2.014 | 2.070 | 2.107 | 2.130 | 2.139 |

Window length does not matter for BTSP after about 3 s (5.00 s and 6.93 s give the same value). Starting from a W
already raised to 1.3 by earlier STDP gives only 1.993 (onset 0.05 s). So **one plateau cannot give more than 2.14**
however late it starts.

**What the data show:**
- Window lengths (SHOWN): P 6 5.00 s, P 8 5.09 s, P 19 6.93 s.
- ET at onset: 0.137 + rise; onset itself is not saved. With thr = n_set2 arrivals in 50 ms against an expected 2 x
  n_set2 at 40 Hz, the trigger should fire within roughly 30 to 100 ms of window start (ESTIMATE); the dry run saw
  plateaus in 11 of 12 cells even in a 1% window.
- Pair STDP share in the twin (SHOWN): twin W at window end 1.16 to 1.30 (post-scale; its own scaling factor is about
  0.99, ESTIMATE), so +0.16 to +0.30 from pair STDP alone. The plan assumed +/-0.05.
- Pair STDP share in the BTSP arm: W pre-scale minus the BTSP ceiling is at least 0.28 to 0.48 (SHOWN bound); with
  onset at 30 to 100 ms it is about 0.44 to 0.67 (ESTIMATE). That is about 2.3 times the twin's share (0.54 vs 0.23
  at the means, ESTIMATE).
- Ensemble firing in the window (SHOWN): BTSP 35.6 to 54.6 Hz (mean 42.3) vs twin 12.4 to 33.8 Hz (mean 21.0), ratio
  2.0. Once BTSP has doubled the EC(P) to ensemble weights, the cells fire about twice as often for the remaining 4 to
  7 s of the window. Each post spike adds about 0.032 x w0 of LTP per active input (a+ 0.02 x 2 w0 x xpre 0.8), so a
  doubled post rate gives roughly double the causal STDP gain (ESTIMATE). This is a positive feedback inside one
  window: BTSP first, then Hebbian STDP riding on the stronger drive.
- Window-length effect (SHOWN means): BTSP P 19 (6.93 s) 2.556 vs P 6 (5.00 s) 2.482, +0.074; twin 1.254 vs 1.208,
  +0.046. BTSP is finished by about 3 s, so a process that grows with time in the window is pair STDP.
- Sum conservation: one call at rate 0.5 multiplies by 0.957 to 0.969 (SHOWN), half of the full factor about 0.93 for
  m = 1 at W 2.5 (ESTIMATE). It lowers W; it does not explain the overshoot.
- Freeze: plan arithmetic (full scaling then lived decay f = e^(-12.2/144) = 0.92) gives about 2.16 for seed 101
  round 1; measured 2.29 (ESTIMATE). A remainder of about +0.1 after the window is unexplained; sleep replay STDP at
  half gain and D3 slots are the likely source (NOT VERIFIED).

**Judgement:** the build is right; the prediction is wrong in one input. The plan ignored in-window pair STDP, which
is large in this circuit and doubles once BTSP has acted. Later onset with higher ET can explain at most +0.18 and is
not the main cause. This is inferred from a ceiling and from rates, not measured directly: the BTSP and STDP
increments were not recorded separately.

## 6. The concerns weighed

- **Similar partner 0.72.** Expected generalisation, not false detection. Overlap 6-7 is 0.806 and 8-9 is 0.789 (SHOWN).
  About 80% of P's potentiated inputs are active at the partner, so its equivalent level is about 1 + 0.8 x (L - 1),
  about 1.93 to 2.09 here, where the D15 curve gives about 0.8 to 0.93 (ESTIMATE). The plan's 0.3 to 0.4 was the same
  arithmetic at its own (wrong) level of 1.78. Measured 0.58 and 0.86 sit at or below the linear expectation. A real
  CA3 ensemble taught at one place would also answer at a near-identical place; that is pattern completion working as
  designed. But for P 6 and P 8 the partner is also the place walked just before P, so the similar and route
  readings cannot be separated on those two pairs.
- **ECi during read cues.** The declared gate is the day rate, and it is met (max 24.1 Hz). In spirit the ceiling is
  not met at read: 22 of 150 detected-P cues exceed 60 Hz, max 106.9. ECi in twin and L0 cues is 1.5 to 1.7 Hz, and
  D15s planted reads at 1.8 and 1.9 never exceeded 53.6 Hz (SHOWN), so the high ECi is a cost of reaching level 2.2 to
  2.4 through the loop. Fast-spiking interneurons can briefly exceed 100 Hz in vivo, so 300 ms at 107 Hz is not
  impossible biologically, but it is above what this project chose as its ceiling and it should be reported with any
  claim, not hidden behind the day-rate gate. It also shows that ECi tracks the read: a day-rate gate cannot see it.
- **Loop gain to 1.75.** Under the 2.0 gate; D15 had 1.38 at a planted 2.41, so the lived state, with concentrated set
  2, sits higher. Cut-loop hits stay at 1.0 in 12 of 15 rounds (0.5 to 0.9 in three), so the detection does not rest
  mainly on the loop. The twin's 0.67 to 1.75 is a ratio of near-zero drives and should not be read.
- **L0 and cross 0.067 on seed 105.** Both in the weakest round (seed 105, P 6: hit 0.7, cut 0.5, L0 0.2). Pooled L0
  4 of 150 is near the 1% a p99 threshold allows. Not a sign of a leak through set 4 (set 4 is exactly 3.0 mV). Report
  as missed, do not explain away.
- **Route-neighbour W not recorded.** The plan's 0.98 to 0.99 depression of D3 path inputs is untested. With STDP this
  strong in the window it may not hold. It matters for any later claim that BTSP is place-selective in its weights.

## 7. What D18 shows and does not show

**Shows (report-only):** on world 1, with BTSP on set 1 at cap 3 (departure a), a deterministic event-driven trigger
(departure b) and one plateau per ensemble cell per window (option i), each of the 3 common day-1 event-place pairs is
detected by the route readout at 06:00 on day 2, far above a BTSP-off twin on the same cues, with never-pair controls
at about the p99 false rate. The circuit's level-to-hit mapping from D15 holds for a lived state.

**Does not show:**
- that BTSP alone reaches the readability margin: about half the increment at window end is pair STDP riding on BTSP;
- anything about aged reads or set-4 erosion: set 4 is inactive by rule on days 1 and 2 and the read is one night old;
  D17 closed aged reads and that stays closed;
- anything about the r0 window, one-shot items, other worlds, or pairs beyond 3 common ones; seeds 101 to 105 are the
  seeds seen in every earlier stage;
- biological plateau rates (deterministic trigger) or caps (3 x w0 against Milstein's 4.02 and Bittner's about 3.1);
- recall (D11; no D10 pass on D16).

## 8. The sentence the project may write

"D18 (report-only; licenses nothing under D11; world 1, seeds 101 to 105, set 4 inactive by rule, departures a and b,
one plateau per ensemble cell per visit window): the three day-1 event-place pairings were detected at the day-2
morning read in 146 of 150 cues against 0 of 150 for the BTSP-off twin on the same cues (one-sided exact McNemar
p = 1.1e-44), and A1, reported as a readability bar, held (mean 0.973, 5 of 5) against the predicted failure. The
learned weight overshot the declared BTSP arithmetic (2.42 to 2.62 against 1.94 to 1.98 x w0); one plateau can give at
most 2.14, so about half the increment is pair STDP inside the same window, driven by the doubled ensemble firing after
BTSP. Of 19 scored predictions, 6 matched, 12 missed (the PC-time row missed by being cheaper) and 1 was not measured; ECi reached 107 Hz during detected cues, and the read is
fresh, so nothing is said about aged reads or erosion."

## 9. Next step, and whether a Milstein 2021 reproduction should come next

- **The aged-read path stays closed by D17**, erosion plan 1 is deferred and S10c is held. D18 does not reopen them:
  it never touched set 4.
- **First, close the D18 explanation cheaply** (report-only, owner's call on money and time, about one D18 B arm per
  seed, ESTIMATE about 5 to 8 min PC): a diagnostic arm that records the BTSP and pair-STDP increments on set 1
  separately inside the window, plus plateau onset per cell, CA3i at onset and the route-neighbour W. This needs a new
  version and a declaration; it is not a rescue and changes no D18 number.
- **Milstein 2021 reproduction: yes, but bounded to the single-cell rule, run through the kernel.** Reproduce the
  weight-dependent rule's published behaviour (change in weight against plateau-to-input delay for low, middle and
  high initial weights, with the fitted values and Wmax 4.02, and the single-spike variant with tau_ET 2.5 s and tau_IS
  1.5 s) by driving the real _kernel_d18 with one CA3 cell, controlled inputs and a forced plateau. It costs seconds of
  CPU and no money, closes the weakness of the 2-cell check (which never exercised the kernel), and gives a
  literature anchor for every later BTSP claim. It will not explain the D18 overshoot, which is on the STDP side.
- **Not the full network model** (stochastic plateaus with eq. 20 inhibition, track laps): its constants are in
  Milstein's network units, it does not match this circuit's event-driven design, and it would be a large build for a
  question D18 did not raise.
- **Then the learning-side question D18 exposed:** whether pair STDP on set 1 should be active during a plateau window
  at all, or whether its amplification is the intended Hebbian follow-on. That is a design choice to put to the
  neuro-auditor with the diagnostic numbers in hand, not to tune toward A1.
