# Plan 2: the shortest end-to-end BTSP learning test on D16 (neuro-auditor, plan only)

Neuro-auditor, 2026-10-31. Plan only: nothing built, run or edited except this file. No world-1 sealed recall file was
opened. Literature: PubMed eSummary (PMIDs 28883072, 34882093, 26997481, all matching) and the PMC full text of
Milstein 2021 (PMC8776257, equations 8, 9 and the network-model methods). No email was sent anywhere. Python was used
only on run-file json (results/d17, results/reach_sweep) and for the rule arithmetic, from my scratchpad.

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result. Report-only; licenses nothing (D11)._

Marks: SHOWN (read or recomputed from run files, records or code), ESTIMATE (my arithmetic), NOT VERIFIED.

Owner decision (2026-10-31), verbatim: "[...] 2. The shortest end-to-end learning test on D16 with the unchanged D13
set-4 rule: BTSP at cap 3 on set 1 (departures a and b for this test only), learn an event-place pairing on lived day
1, read fresh on day 2 with D15's battery, seeds 101 to 105. Predict the learned weight reached, the 1-day erosion from
arm N's data, and P(read holds A1). Named checks: ECi and CA3i rates, loop gain on lived set 2, run-file fields. Cost
and predictions for each. I'll choose after reading both."

## Verdict in short

- **A1 is expected to fail** under the reading of departure (b) I recommend (one plateau per ensemble cell per
  event). Learned set-1 weight about 1.94 to 1.98 x w0 at the end of the event window; equivalent level at the day-2
  read about 1.73 to 1.84 x w0 (central 1.78). The measured curve gives a hit of about 0.52 to 0.69. **P(A1 holds)
  under 0.05** (ESTIMATE).
- **Set-4 erosion by the day-2 read is 0 by rule, not 0.18.** Under the unchanged D13 rule, set 4 has gain 0 on lived
  days 1 and 2 and gain 0 in sleep (SHOWN: set 4 is exactly 3.0 mV, sd 0, on days 1 and 2 in every D17 run file). Arm
  N's one lived day of active set 4 costs 18.4% of the increment (SHOWN, recomputed; per-round range -19% to +65%), but
  that only applies to a read taken after day 3. This test does not exercise the erosion at all.
- **One free value decides the outcome: the plateau refractory.** Milstein 2021's network model uses a 300 ms plateau
  then a 500 ms refractory (SHOWN, full text). With a deterministic trigger (departure b), that gives a plateau train
  every 0.8 s while the event lasts. W then reaches about 2.62 x w0, the read sits at about 2.21 to 2.36, and P(A1) is
  about 0.8 to 0.9 (ESTIMATE). This value must be chosen now, on its biology, not on its predicted result. My
  recommendation is one plateau per event, the reading of departure (b) as the options plan wrote it ("at each
  event"). A plateau train in every ensemble cell stacks a third departure on (a) and (b).
- The plan's "one plateau gives 2.41" is withdrawn as a prediction. Integrating Milstein's equation 1 with its
  equations 8 and 9 (ET and IS scaled to peak 1, IS rising during the plateau) gives 2.14 with ET saturated, and 1.94
  to 1.98 with this world's timing. Place input and event start together, so ET is only about 0.14 when the plateau
  begins.
- Cost: about 37 min of PC time on two processes, money 0, plus about 4 to 8 builder hours (ESTIMATE).

## 1. The world: which pairing, and what "read fresh on day 2" means

- **Day-1 events (SHOWN from cpm/world.py code; the actual list is NOT VERIFIED).** The day-1 route is home, then the
  smithy (pid 1, dwell 240 min), 5 to 9 errands, the tavern and home.
  - Natural events per visit, by place kind: tavern meal 0.7, home meal 0.6, smithy sale 0.35, market sale 0.5,
    road/forest/bridge/field/yard bite or danger, and talk:person at 0.35 at each person's 3 places.
  - There are no designed items on day 1 (they start on day 3).
  - Reserved pairs (at most 2 natural occurrences in 48 days) are removed from every day, so the day-1 pairs are the
    common ones.
  - "sleep" is never presented as an event (the sleep moment runs _sleep with no event drive), so it is excluded.
  - D15s showed 11 visit windows on day 1 for every seed (SHOWN). The world log is the same for every circuit seed,
    so the eligible pairs are the same on every seed.
  - **First build step: list the day-1 (place, group) pairs from W.build(1) and commit the list before any circuit
    run.**
- **Pair rule (declared before data; replaces D10's world-blind draw).**
  - True pairs: (P, G) with G presented at a visit to P on lived day 1.
  - Up to 3 rounds per seed, drawn with default_rng(30030 + seed). The ensembles of different rounds must be disjoint.
  - Control P': a day-1 visited place (so it has a CA1 template), overlap with P at most 0.30, and neither G nor G'
    presented at P' on day 1.
  - Control G': ens(G') disjoint from ens(G), and G' not presented at P on day 1. So the control and both cross reads
    are true never-pairs.
  - If no eligible pair exists, the seed faults. Record m, the number of day-1 places at which G was presented. It
    enters the prediction (section 2).
- **Timing of the read.** Live day 1 in full, including its sleep. Then make one lived-time advance to 06:00 on day 2
  (lived decay applied, as _advance does), freeze and read. This is "fresh, after one sleep". Event age at the read is
  about 8 to 24 lived hours.
  - The alternative, a freeze at the end of lived day 2, would add day-2 exposures (the tavern and home meals recur
    daily). It would no longer be a day-1 learning test, so I do not recommend it.
- **What D13's sleep gain 0 (Hengen 2016, PMID 26997481) implies here.**
  - Set 4 does nothing in the night. It also does nothing on waking day 1, because the rule acts from day 3. So the
    read carries no homeostatic erosion and no sleep-dependent homeostatic effect.
  - The only offline changes are pair-STDP sleep replay at half gain on sets 1 to 3 and the lived decay. BTSP has no
    plateau in sleep, because the event cells sit at 0.5 Hz.
  - r0 (days 1 and 2 waking) is never completed in this test. One sleep therefore tests nothing about erosion or the
    r0 window.

## 2. The BTSP rule on set 1 (draft deviation, "D18" for this test only)

Credit: Milstein et al. 2021, eLife 10:e73046 (PMID 34882093), equations 1, 8 and 9 and the network-model methods;
Bittner et al. 2017, Science 357:1033 (PMID 28883072). Reimplemented from the equations; the authors' code is not
opened.

| Item | Value | Fixed how, before data |
|---|---|---|
| Update | dW/dt = (Wmax - W) k+ q+(ET x IS) - W k- q-(ET x IS); q = sigmoid normalised to 0 at 0 and 1 at 1 | Milstein eq. 1 (eq. 16 as printed has k+ twice; eq. 1 has k-) |
| tau_ET, tau_IS | 0.864 s, 0.543 s | Milstein fitted means |
| alpha+, beta+, alpha-, beta- | 0.24, 30.3, 0.09, 2,261 | same |
| k+, k- | 2.27/s, 0.33/s | same |
| ET | one per presynaptic EC cell: tau_ET dET/dt = -ET + lambda_ET R, with lambda_ET such that ET = 1 at the encoder's 40 Hz place rate (MAX_HZ) | Milstein eq. 8, "maximum amplitude of ET does not exceed 1" (SHOWN, full text) |
| IS | one per CA3 cell: tau_IS dIS/dt = -IS + lambda_IS P(t), with peak 1 at the end of a 300 ms plateau | Milstein eq. 9, same wording (SHOWN). Sensitivity: an unscaled IS (peak 0.42) gives net depression (W 0.94), so this scaling is load-bearing |
| Wmax | 3 x w0 on set 1 (departure a, this test only) | Bittner 2017, about 3.1-fold; owner's cap 3 |
| Plateau duration | 300 ms | Bittner 2017 induced; Milstein network model |
| Trigger (departure b) | a CA3 cell starts a plateau when its set-2 input spikes in the last 50 ms reach half its expected count at the event on-rate: 0.5 x n_set2(cell) x ev_on_hz x 0.05 s, about 15 spikes for 15 inputs | From params, not data. Only ensemble cells have set-2 inputs, so non-ensemble cells never plateau. At the 0.5 Hz event-off rate the expected count is 0.375, so there are no plateaus outside events and none in sleep. Predicted plateau fraction per ensemble cell per event about 1.0 |
| Refractory | **(i) recommended: one plateau per cell per visit window** (one per event, as the plan wrote departure (b); Bittner's induction gives one plateau per lap, and a lap is comparable to our 2.6 to 9 s window). (ii) alternative: Milstein's 500 ms refractory | Owner's choice, made now. (ii) is SHOWN in Milstein's network model, but there it pairs with a low stochastic plateau probability (max 0.0075 in eq. 20), not a deterministic trigger |
| CA3i gate (Milstein eq. 20) | left out | Its constants are in Milstein's network units. Departure (b) already fixes p at about 1. CA3i at each plateau is reported |
| Plateau voltage | plasticity signal only, no somatic current | Declared simplification. It keeps spiking unchanged except through the weights |
| ET and IS reset | at every lived-time advance | Minutes of lived gap are far longer than tau_ET (options plan 3.3) |
| Sites | set 1 only. Set 3 and set 2 keep pair STDP | Owner |

**Unchanged and how BTSP meets it.**
- **Pair STDP.** The kernel scales each step by wcap (w += a_plus x wcap x xpre), so raising the set-1 cap to 3 would
  silently make set-1 STDP steps 1.5 times larger. Declare that the pair-STDP step stays a x 2 w0 (the D16 value),
  with only the clip at 3 x w0. _scale also clips at wcap, so the set-1 wcap must be 3 x w0, or the BTSP gain is
  clipped back to 2.
- **Sum conservation** (multiplicative, rate 0.5, after every run() call).
  - BTSP acts inside the visit window, which is one run() call. Scaling acts at its end and converges over the next
    calls (the D3 slots).
  - It multiplies all set-1 inputs of a potentiated cell by about n1 / (n1 + m x 9 x (W - 1)), with n1 = 193 inputs
    and 9 EC(P) inputs per ensemble cell. That gives 193 / 201.5 = 0.958 for m = 1 at W 1.944. So the potentiated
    synapses lose about 4% of their level, unlike D15's plant.
  - Lived decay moves w and w0 linearly toward w0 and keeps the sum at target, so it triggers no further scaling.
- **D15's compensation** is not used (nothing is planted). It held the planted synapses exactly at the level and
  lowered only the others (to 0.931 at 2.41). The lived state is mapped onto D15's levels by drive at cue P:
  - 40 Hz x 9 x W_p + 0.5 Hz x 184 x W_o gives an equivalent level within 0.01 of the scaled W_p (ESTIMATE).
- **The D13 set-4 rule is untouched:** gain 0 on days 1 and 2 and in sleep, r0 window, bounds.
- **Route neighbours.** Inputs of the D3 path places have ET of about 0.14 at plateau onset, which sits in the
  depression band (0.09 < x < 0.24). They end slightly depressed (0.98 to 0.99, ESTIMATE). This differs from the
  options plan 3.6.3, which expected route-neighbour potentiation.

## 3. Predictions (inputs x counts = total)

**3.1 Learned set-1 weight after day 1's exposure** (one exposure per pair; each place is a goal at most once a day,
SHOWN in the _live code). The ET at window onset comes from the D3 slots: P is lit 25 ms per 125 ms cycle, about 8 Hz
for 1 s, so ET0 = 0.2 x (1 - e^(-1/0.864)) = 0.137. The plateau starts 30 to 100 ms into the window.

| Case (cap 3) | W at window end | After sum conservation (m = 1) | Basis |
|---|---|---|---|
| (i) one plateau | 1.944 to 1.979 | 1.862 to 1.893 | numeric integration, ESTIMATE |
| (i), if ET were saturated (input on for seconds before) | 2.14 | 2.04 | not this world's timing |
| (ii) plateau train every 0.8 s, window 3.6 to 8.9 s (5 to 12 plateaus) | 2.62 | 2.435 | ESTIMATE |
| (i) with m = 2 (G at two day-1 places) | 1.944 | 1.944 x 193/210 = 1.787 | ESTIMATE |

Pair STDP inside the window adds an unknown ±0.05 w0 (not computed).

**3.2 Erosion to the day-2 read.**
- **Set 4: 0 by rule** (D13 item 2). SHOWN: set-4 is exactly 3.0 mV with sd 0 on days 1 and 2 in the D17 files.
- **Lived decay** (tau 6 days) over 8 to 24 h keeps f = e^(-age/144 h) of the increment: 0.946 to 0.846, central
  0.895 at 16 h.
- **Arm N's 1-day number, SHOWN (recomputed from per_cell_days_4_5 day 4, the ensemble cells from D15's
  ev_ensembles, x the day-4 CA3i rate x 8 ms, over the harness's measured increment):**
  - mean 18.4% of the increment, per-round range -19.0% to +65.2%, 15 rounds;
  - 59% of the 2-day 31.1%, which recomputes exactly;
  - arm C's day 4 was -2.2%.
  - **This applies only to a read taken during the set-4 period** (learning on day 3 or later). If it did apply, the
    central read would drop to about 1 + 0.877 x 0.895 x 0.816 = 1.64.

**3.3 Equivalent level at the read and P(A1).** Read level = 1 + (scaled W - 1) x f. The hit comes from linear
interpolation on the SHOWN D15/D15s curve (1.61: 0.353, 1.8: 0.62, 1.9: 0.787, 2.02: 0.900, 2.41: 1.000). A1 (rule():
mean >= 0.80 and at least 4 of 5 seeds) held only at 2.02 and 2.41 (SHOWN).

| Case | Read level | Predicted hit (per cue) | P(A1 holds) |
|---|---|---|---|
| (i), m = 1 | 1.73 to 1.84 (central 1.78) | 0.52 to 0.69 (central about 0.60) | under 0.05: at the measured 1.8 only 1 of 5 seeds reached 0.80, and at 1.9 only 3 of 5 |
| (i), m = 2 | about 1.70 | about 0.48 | about 0 |
| (ii), m = 1 | 2.21 to 2.36 | 0.95 to 0.99 | about 0.8 to 0.9 (2.02's rerun P 0.60, 2.41's 0.999, times about 0.9 for differences in the lived state) |

**Said plainly: under (i), A1 is expected to fail.** The 2.02 margin is not reached: the read level sits 0.18 to 0.29
below it. Under (ii) it is expected to hold, but only because the train pushes W past the plan's own single-plateau
equilibrium.

**3.4 Other predictions** (ESTIMATE; a hit is within ±0.15 of the hit and ±0.10 of the level):
- Control and cross false at most 0.033 per seed, and L0 hit at most 0.033 (D15/D17 levels).
- BTSP-off twin hit 0.00 to 0.10, so BTSP against the twin gives an exact McNemar p < 0.05 under both (i) and (ii).
- Plateaus: ensemble cells with at least 1 plateau per event 0.95 to 1.0; non-ensemble plateaus 0.
- Route-neighbour cues read for G about 0; a similar-pair partner of P (if P is in a pair) about 0.3 to 0.4 under (i).

## 4. Design

- **Version.** D16 (77c57dc7) plus a BTSP switch in a new circuit subclass, with a new parameter file and hash (D11).
  Switch off must reproduce D16 bit for bit. World 1, seeds 101 to 105, plasticity on (D13 rule unchanged).
- **Per seed, run twice:**
  - (1) BTSP on: day 1 in full (visits, D3, rehearsal, sleep), advance to day 2 06:00, freeze.
  - (2) BTSP-off twin: the same seed, days and freeze, with pair STDP only. It separates BTSP from pair STDP, which
    L0 cannot do.
- **Read: D15's battery adapted to one lived state.** The learned state is shared by the rounds.
  - Learned state: 3 mapping cues each of P and P' per round, its own 100-cue baseline and G2 set (24 place, no-cue,
    12 repeat), and per round 10 cues of P, 10 of P' and 10 loop-cut cues of P.
  - L0 state: sets 1 to 3 at w0, set 4 kept (it is 3.0). Baseline, G2 set, and 10 P plus 10 P' per round.
  - Twin state: same as the learned state, without mapping.
  - Report-only extras: 10 cues of the last D3 path place before P, and of P's similar partner if it exists.
- **Gated** (a failure stops the run and is reported; nothing is tuned, no rescue seeds):
  - integrity: version refusal unless eci_to_event is false; the switch-off bit identity (seed 101, day 1 state hash
    against the D16 code path); the 2-cell BTSP harness (one plateau with saturated ET reproduces the integrated
    value within 1%); state hashes before and after every probe; set 4 = 3.0 mV exactly at the freeze; no BTSP weight
    above 3 x w0;
  - **ECi day rate** at or under 60 Hz (test 7). Predicted day 1: 11 to 19 Hz (i), 12 to 25 Hz (ii). SHOWN
    plasticity-off day 1: 10.7 to 15.8 Hz;
  - **CA3i day rate** at or under 60 Hz (D13b). Predicted 7.5 to 9 Hz. SHOWN plasticity-off day 1: 7.54 to 7.74 Hz;
  - **loop gain intact/cut** of the ensemble drive at P on the lived set-2 weights, at or under 2.0 (D14 L2).
    Predicted 1.05 to 1.3 (i) and 1.25 to 1.45 (ii). SHOWN with set 2 at w0: 1.11 at 1.8, 1.18 at 1.9, 1.38 at 2.41.
    Sum conservation fixes each ensemble cell's set-2 sum, and all its set-2 inputs come from its own group, so lived
    set 2 can concentrate but not grow;
  - **run-file fields** in every file: params_sha256 (the new file), eci_to_event (false) and n_dropped_eci_to_event
    (SHOWN D15s: 1,933, 1,955, 1,941, 2,006 and 2,057 for seeds 101 to 105).
  - G2 per state counts the round, as in D15.
- **Reported (the outcome; licenses nothing):**
  - A1 by rule(), A2 and A3, labelled "D10-style rule, report-only";
  - BTSP against twin McNemar;
  - per pair: W at window end and at the freeze, m, read level, plateau counts per cell per event, and CA3i and ECi
    during the read cues.
  - Every prediction is scored. Wording: a lived pairing is "detected" or "not detected", never recall.

## 5. Cost (SHOWN inputs, ESTIMATE totals)

- **Inputs:**
  - D15s days 1 to 5: 258 to 278 s per seed on two processes, so one lived day takes about 268 / 5 = 54 s.
  - One D15 state (167 cues) takes about 126 s, so 0.754 s per cue.
  - D17 took about 725 s per job (5 days plus 3 rounds), which is consistent.
  - BTSP kernel overhead: ESTIMATE x 1.1 to 1.3 on its day.
- **Per seed:**

  | Step | Arithmetic | Wall time |
  |---|---|---|
  | BTSP day 1 | 54 x 1.1 to 1.3 | 59 to 70 s |
  | Twin day 1 | | 54 s |
  | Learned state | 245 cues x 0.754 | 185 s |
  | L0 state | 197 x 0.754 | 149 s |
  | Twin state | 227 x 0.754 | 171 s |
  | Extras | 60 x 0.754 | 45 s |
  | **Total** | | **663 to 674 s** |

- **Five seeds:** two processes (3 then 2) 3 x 674 = 2,022 s, about 34 min; one process 3,370 s, about 56 min.
- **Build checks:** switch-off identity 2 x 54 = 108 s, the 2-cell harness (seconds) and a 1% dry run (about 1 min).
- **PC total about 37 min on two processes. Money 0.** Below Normal, AION2 not running, Unreal closed.
- **Build:**
  - a BTSP subclass of D16Circuit (a kernel based on _kernel_d13 plus ET, IS, the trigger counter and the set-1
    update) and a params file;
  - a new harness file reusing d17_harness's live and freeze pattern, reach_check's _enter_state, _cut_cue and row
    logic, and positive_control.rule and Clopper-Pearson;
  - the day-1 pair list.
  - About 4 to 8 builder hours, plus the declaration and the results review (ESTIMATE).

## 6. What it can and cannot claim

- **Can:** whether a lived day-1 event-place pairing, learned by a declared BTSP rule at cap 3 with near-certain
  plateaus, is detected by the route readout on the morning of day 2, against L0, a BTSP-off twin and never-pair
  controls. It also checks that the circuit lands where the arithmetic says (W, level, loop, ECi).
- **Cannot:**
  - aged reads: D17 closed them, and S10c's first step is the declared next step;
  - anything about set-4 erosion or the r0 window (set 4 is inactive by rule through this test);
  - recall (D11; no D10 pass on D16);
  - biological plateau rates (departure b) or caps (departure a);
  - other worlds, one-shot items, or more than the few common day-1 pairs of world 1.
- **A pass under (ii)** would rest on a plateau train in every ensemble cell. A fail under (i) shows that one
  plateau at this world's timing leaves the association below the 2.02 margin even with no erosion.

## 7. What was done right before this plan

- D17 stored per-cell set-4 data per day, which is what made the 1-day erosion recomputable.
- D15s gave a measured hit-vs-level curve, so P(A1) comes from data and not from the Siegert table.
- The run files carry params_sha256, eci_to_event and the dropped count.
