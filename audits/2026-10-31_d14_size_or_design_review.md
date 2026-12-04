# D14 failure: small numbers or design? (read-only review)

Neuro-auditor, 2026-10-31. Read only: no project run, no code or config edit, no git change. Neither world-1 sealed
recall file was opened. D14 stays recorded as FAILED at its build checks (TUNING_LOG, c8438bf).

Inputs read: DEVIATIONS.md D14 and D15; TUNING_LOG last entries; results/d14_checks/ (check_a, check_b with the
turn-on rows, check_d, the logs, and the probe records of b_w1_s101_plastoff.json); cpm/circuit_route.py,
cpm/circuit_d13.py (kernel), cpm/run.py (D3 slots), a0/route.py, a0/params_d14.json; the route and reach
declarations (sections 1 and 3), the readable recall options plan, the learning-side plan section 3, the readout fix
plan sections 4 and 5.

Arithmetic aid: a scratch copy of the loop-cut chain (ensemble, CA1r, EC5, event group, ECi) with the kernel's own
equations (dt 0.25 ms, tau_e 5, tau_i 8, tau_pyr 20, tau_int 10, gap 15 mV, reset -62, noise 0.5 mV, 80 mV event
kicks at 0.5 Hz, hit = at least 2 group spikes in the last 300 ms). Its place backgrounds were calibrated to D14
check (b)'s 100 baseline cues ONLY (CA1r 0.95 Hz and 20% of cells active per read, data 0.98 Hz and 19%; EC5 0.16 Hz,
58% of registers silent per read, data 0.15 Hz and 60%; ECi 1.4 Hz, data 1.47 Hz; baseline hit 0.5%). It was not
fitted to the turn-on rows. 500 cues per point. It is not a project result. Its absolute curve sits about one drive
level to the right of the data (hit 0.14 and 0.34 at 110 and 155/s, measured 0.31 and 0.64 pooled), so only its
relative comparisons are used below.

## Verdict in short

- **Mainly design, not size (confidence about 0.75).** Both failures have causes that 120-cell registers would not
  remove.
- **The turn-on.** The last stage is the bottleneck. EC5 to the event cells has a rate gain of about 0.02 (EC5 at
  8.7 Hz gives the event cells about 0.2 Hz). The event cells fire almost only when one of their own 0.5 Hz
  background kicks lands on EC5 depolarization, and the ECi brake closes that window as the drive rises. A read of
  20 cells x 0.5 Hz x 0.3 s carries 3.0 kicks on average, and P(Poisson(3) >= 2) = **0.801**. So even perfect
  gating of kicks only just reaches the 0.80 gate.
- **What scale does in the model.** With registers of 120 and weights compensated, the foot of the curve gets
  steeper: the local gain exponent near onset goes from about 2.3 to about 6. But the curve also moves 20 to 45
  spikes/s to the right, and it levels off at hit **0.70 to 0.73**. It never reaches 0.80 up to 260/s. At 12 cells
  the count noise was *helping* the chain, not flattening it.
- **The lived after-discharge.** It is not caused by the route. Group 2's event cells were quiet in both failing
  windows (1 and 2 spikes from 20 cells in 1 s). The window is a D3 theta-sequence replay with place input on for
  about 80% of the time, so the ensemble was most likely re-driven by its own just-strengthened place synapses.
  Scale keeps the per-cell rates, so the check would fail more reliably, not less.
- **One correction, D16 (text in section 4):** ECi inhibits EC5 only and no longer the event cells. No new value is
  introduced. In the model the hit goes from 0.14 to 0.40 at 110/s and from 0.34 to 0.82 at 155/s, with turn-on
  about 153/s against none before. Corrected for the model's offset, the predicted turn-on is about 110 to 155/s.
  D16 also carries the lived after-discharge comparison against a route-off twin, labelled as written after the D14
  failure.
- **S10c is not the answer to D14.** It stays a separate choice, justified by CA3 completion (arm B) and recurrent
  SNR, not by the route.

## Violations and problems by severity

| # | Severity | What | Evidence | Mechanism |
|---|---|---|---|---|
| 1 | High (design) | The event stage carries no rate. Hits ride on the 0.5 Hz background kicks. The kick ceiling 0.801 equals the gate | check_b c rows; model full12 ev_mean 1.24 per read at 155/s, below the 3.0 kicks | relay rule "a full synchronous volley just reaches threshold" applied to a target with no conjunctive (place) input; the test drive is asynchronous Poisson |
| 2 | High (design) | The ECi brake on the event cells removes most of the remaining gain | model: hit 0.14 to 0.63 at 110/s and 0.34 to 0.94 at 155/s with ECi removed; with ECi kept on EC5 only, 0.40 and 0.82 | brake of 10.8 x 11.4 Hz x 3 mV x 8 ms = 2.95 mV at 155/s against a kick deficit of 2.4 mV (15 - 12.6) |
| 3 | Medium (check design) | The lived after-discharge form measured D3 replay with place input on, against windows that replay other places | cpm/run.py _d3 (8 cycles x 125 ms, 25 ms per place, up to 4 places, place on); check_d: event cells 0.05 and 0.10 Hz | baseline confounded by place identity and fresh learning |
| 4 | Medium (prediction) | The plan's table had no brake and assumed unity gain at the last stage. The declaration said the brake "can only raise" the turn-on; in fact it removed the 0.80 point altogether | readout plan section 5 "route as in 4.1 without the brake" | the main estimate never modelled the brake's effect on the readout |
| 5 | Low (sampling) | 18 cues per row: wide intervals, and the non-monotonic rows are within noise | 13/18 = 0.72 [0.47, 0.90]; pooled 156/s 23/36 = 0.64 [0.46, 0.79]; 110/s 11/36 = 0.31 [0.16, 0.48] | check size |

## 1. The turn-on, decomposed

### 1.1 What was measured (SHOWN, check_b.json)
- Hit by realized ensemble rate, loop cut / intact: 6/s 0.06/0.00; 33 0.06/0.00; 48 0.00/0.06; 73 0.17/0.11;
  89 0.33/0.06; 110 0.22/0.39; 155 0.72/0.56.
- Pooled over cut and intact (L2 shows no amplification, 0.95 to 1.09): 110/s 0.31 [0.16, 0.48]; 156/s 0.64 [0.46,
  0.79]. The 0.80 gate lies above the pooled upper bound at 156/s, so the miss of c2 is real, not 18-cue luck.
- The baseline 99th percentile is 1 spike per group per read (0.1667 to 0.1683 Hz x 20 cells x 0.3 s), so hit means
  at least 2 group spikes.
- The best cue reached, at most, CA1r about 24 Hz in the driven register and EC5 about 17 Hz. These come from the
  per-segment layer maxima: (3.52 x 108 - 96 x 0.98) / 12 and (2.04 x 108 - 96 x 0.18) / 12. The declaration
  predicted about 23 Hz and 29 Hz at 156/s. **So CA1r behaves as derived. The loss starts at EC5 and is largest at
  the event cells.**

### 1.2 Stage arithmetic at 110 and 155 spikes/s (12-cell registers)
Mean drive is rate x w x tau_e. The shot SD is sqrt(rate x w^2 x 0.5 mV^2 ms) (kernel integral of the squared PSP
for tau_m 20 and tau_s 5).

| Stage | 110/s | 155/s | Note |
|---|---|---|---|
| CA1r: ensemble input mean / shared SD | 0.110 x 9.3 x 5 = 5.1 mV / 2.2 mV | 7.2 / 2.6 mV | all 12 CA1r cells see the SAME 12 ensemble spikes (p 1.0), so this noise is common to the register |
| CA1r: place input (calibrated) | 19.3 inputs x 8.7 Hz x 9 x 5 = 7.6 mV, minus CA1i 1.6 = 6.0 mV | same | matches the plan's 7.2 mV |
| CA1r rate (model) | 8.2 Hz | 14.7 Hz | data best cue about 24 Hz |
| EC5: CA1r input mean | 12 x 8.2 x 7.94 x 5 ms = 3.9 mV | 7.0 mV | plus EC place input, minus ECi |
| EC5 rate (model) | 3.8 Hz | 8.7 Hz | gain about 0.5 to 0.6 against CA1r |
| Event cells: EC5 input mean | 12 x 3.8 x 7.94 x 5 ms = 1.8 mV | 4.1 mV | the event cells have NO place input |
| Event cells: ECi brake | 10.8 x 5.5 Hz x 3 x 8 ms = 1.4 mV | 10.8 x 11.4 x 3 x 8 ms = 2.95 mV | ECi rises with the output |
| Net mean | +0.4 mV | +1.2 mV | a kick peaks at 80 x 0.1575 = 12.6 mV; it spikes only if the rest of V adds 2.4 mV |
| Event spikes per read (model) | 0.57 | 1.24 | against 3.0 kicks; self-driven firing needs (15 + 2.95) / (7.94 x 5 ms) = 452/s, i.e. EC5 at 38 Hz per cell |

### 1.3 Which part of the slope is small-number noise (model variants, hit per cue)

| Variant | 73/s | 110/s | 155/s | 200/s | 260/s | R20 | R80 | R80 / R20 |
|---|---|---|---|---|---|---|---|---|
| D14 as built (12) | 0.03 | 0.14 | 0.34 | 0.56 | 0.82 | 124 | 256 | 2.06 |
| No quenched place heterogeneity (12) | 0.02 | 0.10 | 0.37 | 0.58 | 0.84 | about 125 | about 250 | 2.0 |
| 120-cell registers, weights x 12/120 (mean kept) | 0.00 | 0.01 | 0.26 | 0.65 | 0.72 | 145 | not reached | none |
| 480-cell registers, compensated | 0.01 | 0.01 | 0.16 | 0.73 | n/a | 158 | not reached by 200 | none |
| No ECi at all (12) | 0.22 | 0.63 | 0.94 | 1.00 | 1.00 | 70 | 135 | 1.93 |
| ECi on EC5 only, not on event cells (12) | 0.09 | 0.40 | 0.82 | 0.96 | 1.00 | 90 | 153 | 1.70 |
| Same, 120-cell registers | 0.00 | 0.01 | 0.46 | 0.83 | 0.93 | 129 | 197 | 1.52 |
| Direct ens-to-event path restored (12; reference only, anatomically wrong) | 0.18 | 0.51 | 0.86 | 0.97 | 1.00 | 72 | 145 | 2.0 |

Reading:
- **The output count rule sets the width.** With the event count Poisson of mean mu, the hit goes from 0.2 to 0.8 as
  mu goes from 0.82 to 3.0, a factor of 3.7. In the as-built chain mu grows as about R^2.3 (0.57, 1.24, 2.15, 4.13
  at 110, 155, 200, 260/s), so R80 / R20 = 3.7^(1/2.3) = 1.77 from the output stage alone. The model gives 2.06; the
  rest is the kick ceiling. The 2-spike rule on a 20-cell group is a small-number effect, but it belongs to the
  event group, which S10c keeps at 20 cells.
- **Register count noise is not what flattens the curve.**
  - The register's shared noise CV at 110/s is 1/sqrt(33 spikes per read) = 0.17 at 12 cells and 0.055 at 120.
  - With the mean subthreshold, that shared noise is what carries spikes through (stochastic facilitation).
    Removing it (120 or 480 cells, compensated) lowers CA1r from 8.2 to 6.5 Hz and EC5 from 3.8 to 1.3 Hz at 110/s.
  - The foot becomes steeper (mu exponent about 6 between 110 and 155/s), but later and capped.
  - Quenched place heterogeneity contributes nothing measurable (rows 1 and 2).
- **Mean drive at the last stage dominates.** Removing only the ECi output onto the event cells moves the hit from
  0.34 to 0.82 at 155/s. Removing the whole brake moves it to 0.94. That is about 0.5 of hit at the operating point,
  against at most about 0.1 that could be credited to register size, and with the wrong sign.
- **The removed direct path.** It is not the cause of the shape, but it explains part of the halving of event-cell
  rates in the lived days (0.41 against 0.84 Hz, check_d). The other part is the brake.
- **Uncompensated 120-cell registers** (weights kept at 9.3 and 7.94 mV) give the CA1r stage 1.32 / 1000 x 9.3 x 5 =
  61 mV of mean drive at the same per-cell ensemble rate. That saturates the route at any recall level, so it is a
  different circuit, not a sharper version of this one.

**Plainly: design dominates.** About two thirds or more of the shortfall at 155/s is the last stage's mean drive
(no place input on the event cells, a coincidence-tuned 7.94 mV relay, the ECi brake on the event cells). Register
size changes the shape a little and moves the curve the wrong way.

## 2. The lived after-discharge in group 2

- **SHOWN.**
  - Fails: ensemble 1.75 and 2.92 Hz, which over the 1.0 s window (8 x 125 ms) is 21 and 35 spikes from 12 cells.
    The limit is 1.286 Hz = 2 x 0.643, and the free-window mean is 7.7 spikes.
  - Event cells in the same windows: 0.05 and 0.10 Hz, which is 1 and 2 spikes from 20 cells.
  - The quiet-tail probe form passed 126 of 126, with the ensemble at 0 Hz in the tails.
  - L4 holds (0 CA3 cells above 100 Hz).
  - Group 2 shares 1 cell with group 0 and none with the others.
- **Not the route.** CA1r and EC5 project to CA3 only through the event cells and set 2. One or two event spikes,
  with about 15 set-2 inputs per ensemble cell at 4.5 mV, cannot produce 21 to 35 ensemble spikes. Event-cell drive
  does not persist either: tau_e 5 ms and tau 20 ms are gone within tens of ms, against a 1 s window.
- **Not count noise either.** P(at least 21 | Poisson 7.7) = 6e-5, and P(at least 35) = 6e-13.
- **Most likely cause (INFERRED).**
  - The window is cpm/run.py _d3: the path just walked is replayed with place input on, 25 ms per place, up to
    4 places per 125 ms cycle, so 80% of the window has place input on.
  - After an event visit, the replayed places include the event's place. There, EC(P) to ens(G) and the recurrent
    synapses were just strengthened by pair STDP while set 2 drove ens(G) at about 13 Hz (A0b diagnosis).
  - The "free" baseline replays other places with no fresh association.
  - So the check flagged learning-driven reactivation during replay. This is D13 behaviour, present with the route
    off.
- **Scale.** Mean-field: per-cell rates are kept. At 120 cells the count CV drops from 0.36 to 0.11, so the same
  effect would fail more reliably. Scale does not change it.
- **Cheapest decisive test.** The same lived days 1 to 2, seed 101, D14 code with the switch off, with the same D3
  recorder: about 220 simulated s x 0.485 = 107 s on the PC. If group 2's ensemble shows about 1.7 to 2.9 Hz in the
  same windows, the route is cleared.

## 3. What the four partial results say about size

- **For size:**
  - D4b's per-cue 5% floor margin: the sampling SD of the per-cue CA3 fraction is 0.90 points at 800 cells against
    0.29 at 8,000 (learning plan 3.2). That is a real small-number effect, although D4b's 4.9 to 11.5% spread also
    shows true place differences.
  - Arm B (CA3 completion): recurrent SNR 2.6 against 8.2.
- **Against size:**
  - D10's 0.627 was gated by the same event-cell background kicks: 2.3 event spikes per cue from about 50 ensemble
    spikes. That is the same last-stage design as D14, not CA3 size.
  - The A0c set-1 sparsening is mean-field and scale-invariant (learning plan 3.3).
  - D5's 8,000-cell ca3net ran away under online STDP. Scale brings its own re-tune.
  - For D14, the model shows scale moving the turn-on the wrong way.
- **Summary.** There is no single common cause. Two threads run through the four: the 20-cell event-group readout
  fired by 0.5 Hz kicks with a 2-spike rule (D10, D14), and per-cue sampling at 800 cells (D4b's floor, arm B). S10c
  addresses the second, not the first.

## 4. The single correction: D16 (draft text, not declared)

**D16 (draft; before any code or run of it; no recall score): the EC interneurons of the route inhibit deep-layer
cells only, on D14.**

Why: the D14 build checks (c2 FAIL; TUNING_LOG c8438bf) and this review (audits/2026-10-31_d14_size_or_design_review.md).
- The event cells have no place input, so they fire only when a 0.5 Hz background kick (12.6 mV peak) meets at least
  2.4 mV of route depolarization.
- The ECi output onto them (10.8 inputs x 3 mV x 8 ms x rate; 2.95 mV at 11 Hz) closes that window as the drive
  rises.
- The support D14 cited for ECi (Rozov et al. 2020) is for local fast-spiking cells in the deep layers. ECi
  inhibiting the superficial event cells was a declared modelling choice, and D16 withdraws it. Under D13 the event
  cells had no interneuron input. Any later superficial interneuron group would be its own entry under the D4b rule.
- Written after seeing D14's failure; D14 stays FAILED.

1. Base: D14 version baae5e34, params 793fcee0. The only change is that the ECi to event-cell synapses (D14 item 3,
   ECi outputs to the event cells, p 0.30, 3.0 mV) are not added. The draw for them is still made from
   default_rng([seed, 14]) and discarded, so every other route synapse and every new cell's initial V stay bit
   identical to D14. ECi keeps every input (EC, EC5, event cells; the D4b rule, rest -65 mV) and its output onto
   EC5. No value is added or changed.
2. Build checks: D14 item 7 (a) to (d), the loop check and the probe after-discharge, unchanged, with one amendment
   to the lived after-discharge form, labelled "amended after D14's failure". The route-on rate is compared with a
   route-off twin (same seed, world, days, D3 windows; D14 code with the switch off). Fail if, in any after-event
   window, the ensemble of a just-active group fires above max(2 x the twin's rate in the same window, 1 Hz per
   cell). D14's original form is also computed and reported, not gated.
3. Predictions (ESTIMATE; from the scratch chain, shifted by its measured offset of about one drive level):
   - loop-cut hit 0.40 to 0.70 at 110/s and 0.85 to 1.00 at 156/s;
   - turn-on 110 to 155/s, P(c2) about 0.7; c1 and c3 hold, P about 0.9 each;
   - event spikes per read about 12 at 156/s (model), against about 1 to 3 in D14;
   - loop: set-2 feedback at 156/s about 15 x 2 Hz x 4.5 mV x 5 ms = 0.7 mV per ensemble cell, so L2 1.0 to 1.2 and
     P(L1 to L4 hold) about 0.7. The loop is the likeliest failure again, and its named next step is unchanged (the
     cholinergic gate);
   - ECi day rate 7 to 12 Hz (no ceiling risk);
   - lived event-cell rate on day 1 0.5 to 0.9 Hz;
   - amended lived after-discharge holds, P about 0.8; D14's original form still fails on group 2, P about 0.7.
4. Cost: D14's checks 1,660 simulated s x 0.485 x 1.06 = 853 s, plus the route-off twin 220 x 0.485 = 107 s, about
   960 s = 16 min on one PC process. Money 0. Then, if it passes, D15 as declared, with the version name changed.

Rejected alternative: re-deriving the EC5 to event weight for unity rate gain (about 15 / (12 x 20 Hz x 5 ms) =
12.5 mV). It adds a new free value chosen at an operating point, and it raises the loop risk more.

## 5. If the owner still wants S10c (for completeness; costs from the route declarations section 3)
- **Order of work.**
  1. Scale, cell-limit and test 9 amendments declared.
  2. Chunked build, behaviour-identical by hash on D13 (PC, free, about 107 s).
  3. Timing pilot: 1 lived day x 2 conditions, PC free or 0.11 to 0.16 EUR.
  4. Re-tune with every inhibitory value re-derived: 0.15 to 1.1 EUR.
  5. Route re-derived for 120-cell registers (w31 = 0.93 mV in-register, relays 15 / (n x 0.1575), cell count about
     15,024, so a limit of 15,500), with the D14 checks at scale: 0.2 to 1.06 EUR.
  6. 48-day decision run: 0.88 to 4.85 EUR.
  7. D10, seeds 101 to 110: 0.24 to 1.1 EUR.
- **Total** 1.6 to 8.3 EUR and 1 to 3 days.
- **Caveat.** On this review's model, the scaled route without D16's change still levels off at hit 0.70 to 0.73,
  so the event-stage fix is needed either way.

## 6. Confirmed, inferred, estimated
- **Confirmed by reading:**
  - every SHOWN figure above;
  - the hit rule (strict above a 1-spike 99th percentile);
  - the event kicks (ev_off_hz 0.5, w_ev_in 80);
  - ECi's outputs onto the event cells (circuit_route.py step 6);
  - D3 replay with place input on (run.py _d3), 1.0 s per window;
  - the lived form measured over the whole D3 window (route.py _d3);
  - the ensemble overlaps (one shared cell between groups 2 and 0).
- **Inferred:** the replay cause of the lived failure; no D3 per-group record exists for D13.
- **Estimated:** every model number, the predictions and P values.

## 7. What was done right
- Checks (a) and (b) passed exactly, and the separate generator kept D13 bit identical.
- The loop stayed bounded (L1 0, L2 at most 1.09), and the probe after-discharge passed 126 of 126.
- No floor was missed. The checks stopped where declared, nothing was tuned, and the code was committed as it ran.
