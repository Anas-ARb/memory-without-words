# Stage A0 plan: memory in connections (learn a few lived days, freeze, test recall)

Neuro-auditor, 2026-10-31. Plan only. Nothing run, no code, config, brain or git state changed. Inputs read:
README.md, TESTS_DECLARED.md (frozen, ff5082e), REPORT.md, DEVIATIONS.md (D1 to D5b), TUNING_LOG.md (to the D5 record
of 2026-10-31), audits/2026-10-30_d5_plan.md, audits/2026-10-31_d5_runaway_auditor.md, cpm/ (circuit.py, encoder.py,
world.py, run.py, tests.py), report_stage_a.py, run_all.py, results_pipeline_check_d4b.log (the D4b 48-day daily lines),
results/d5/pilot_pc.json and results/d5_cloud2/results/d5/pilot.json (speed). Paper checked on Europe PMC by PMID and
its full text read from the PMC author manuscript (PMC9885000) via the NCBI BioC service; the two code repositories
checked through the GitHub API. No key used, no email or personal data sent to any service.

## Verdict in short

- **Circuit: the project's own D4b circuit (cpm, numba, 4,446 cells), as built at commit ab6f156, not ca3net.** It
  is the only circuit that has event cells, DG, CA1, the place and event readouts and the frozen tests already wired
  (cpm/run.py, cpm/tests.py), and it stayed inside the frozen test 7 limits on every one of 48 days on world 1. ca3net
  has no event cells, no place selectivity (cue minus background 1.2 points on day 0) and its learning on day 1 was
  chance coincidences of background spikes, so a frozen ca3net would store noise.
- **Learning: 5 lived days, then freeze after day 5's sleep.** The reason is arithmetic, not taste: D4b's excitability
  rule moves at most 1.5 mV a day toward a 5 mV bound, so no cell can reach the bound before the 4th daily update; the
  measured fraction at the bound was 0, 0, 0, 1.6%, 3.5% on days 1 to 5, then 21.7% on day 6 and 30.6% on day 7 (over
  the 25% STOP). Day 5 is the last day with a wide margin. Lived-time decay (tau 6 days) keeps a day-1 item at
  exp(-4/6) = 0.51 of its learned change at a day-5 freeze, so every learning day still counts.
- **What A0 tests:** that what-where memory formed by online plasticity in a spiking circuit is carried by its synapse
  strengths: recall from place to event and event to place, completion, and its loss when the learned weights are
  reset or shuffled, each beside a no-learning control with the same circuit, cues and seeds.
- **What A0 does not test:** test 7 (stability over 48 lived days). A0 does not pass it, replace it or soften it. D4b
  remains a design that fails test 7's decision rules by day 7 (bound) and day 38 (per cue). A0 is a snapshot of a
  circuit that cannot keep learning.
- **Precondition:** the owner's standing rule "No recall score is computed until a design passes test 7" (D4b
  condition 2, TUNING_LOG) must be amended in writing for A0 only, before any A0 code runs.
- **Correction to the task text:** "D5 was healthy on day 1" is not supported. Arm C ran away on day 1; in arm A on
  day 1 95.5% of PCs fired in an average visit window and the weight growth matched the closed form for background
  coincidences (D5 review, section 1.2). D5 never had a healthy learning day.
- **Milstein, Tran, Ng and Soltesz 2023: not an online-learning CA3.** Verified in the full text: "here we did not
  simulate these dynamic processes explicitly, we implemented the structured connectivity that is the end result".
  Weights are imposed, not learned. No licence on either code repository. Not a candidate for A0 or for online
  learning; useful only as a precedent for the weight-shuffle control and for activity targets (section 4).
- **Cost:** 62 runs x about 975 simulated s = 60,450 simulated s; at 0.51 to 1.0 wall s per simulated s and 15 jobs
  in parallel on cpx62: about 1.1 to 1.9 h of server time, 0.27 to 0.47 EUR (section 5).

## 1. Stage A0 design

### 1.1 Which circuit, and why

| Candidate | Event cells, DG, CA1, readouts | Stable while learning | Place selectivity shown | Verdict |
|---|---|---|---|---|
| D4b (cpm, in house, 4,446 cells, LIF, 0.25 ms) | all present, frozen tests wired | inside frozen t7 limits all 48 days on world 1; bound STOP crossed on day 7; per-cue 4.875% on day 38 | 2-day smoke: place-cue CA3 mean 7.83%, lowest 5.50% | **use** |
| ca3net (D5, 8,150 cells, AdEx, 0.1 ms) | none of them; DG, CA1, events would have to be built | RUNAWAY on day 1 (C) and day 2 (A, B) | no: cue minus background 1.2 points | reject for A0 |
| ca3net with its published offline matrix, frozen | none; its stored memory is a linear track learned offline from imposed trains, not our lived days | stable frozen within 0.9x to 1.5x | not on our input | reject: nothing of our world is in its weights |
| Milstein 2023 network | none; weights imposed, no learning | fixed weights only | yes, on its own track | reject (section 4) |

D4b's learning rule, as built (cpm/circuit.py default_params): pair STDP on three plastic sets (1 EC to CA3, 2 event to
CA3, 3 CA3 to CA3), a_plus 0.020 and a_minus 0.021 times each synapse's cap, cap = 2 x its starting weight, so one
near-coincident pair moves a weight by up to 0.02 x 2 = 4% of its start; per-cell sum conservation pulls each set's sum
halfway back to its start after every window (scale_rate 0.5); lived-time decay toward the start with tau 6 lived days;
the D4/D4b per-cell excitability rule (set point 0.10, step cap 1.5 mV a day, bound 5 mV). An association can form
within one visit window (seconds of coincident place and event input), which is what the one-shot tests need; long
learning is not needed for acquisition.

How a memory is laid down in this circuit (from the code, D2 as amended by D4): during a visit with an event, the place
input drives a CA3 place assembly while the event cells drive their 12-cell CA3 ensemble. The binding can be stored in
two learned sets: EC to CA3 synapses landing on the ensemble cells (set 1) and recurrent synapses from the place
assembly onto the ensemble (set 3). Event to CA3 (set 2) is the route from event cue to CA3 (test 2). Recall goes back
to the event cells through the fixed return path. This matters for the lesions (1.6).

### 1.2 How many lived days, and why 5

D4b daily lines (results_pipeline_check_d4b.log, world 1, seed 101):

| Day | CA3 Hz | CA3i Hz | weights at cap | CA3 silent in every bin | CA3 cells at the theta bound |
|---|---|---|---|---|---|
| 1 | 0.484 | 8.9 | 0 | 7.1% | 0 |
| 2 | 0.516 | 10.6 | 0 | 14.6% | 0 |
| 3 | 0.565 | 12.4 | 0 | 17.6% | 0 |
| 4 | 0.580 | 13.4 | 0 | 32.6% | 1.6% |
| 5 | 0.630 | 14.5 | 0 | 16.9% | 3.5% |
| 6 | 0.632 | 14.8 | 0 | 23.9% | 21.7% |
| 7 | 0.661 | 15.8 | 0 | 18.1% | 30.6% (over the 25% STOP) |

Reasons for 5:
1. **By construction of the homeostat.** Step cap 1.5 mV a day against a 5 mV bound: after 3 updates a cell is at most
   4.5 mV; the 4th update (end of day 4) is the first that can reach the bound. Days 1 to 3 cannot show a bound
   problem; days 4 and 5 show it starting (1.6%, 3.5%); day 6 jumps to 21.7%. Day 5 is the last day with a margin of
   more than 20 points to the 25% STOP.
2. **Decay.** With tau 6 lived days, a day-1 item at a day-5 freeze keeps exp(-4/6) = 0.51 of its change; at day 7 it
   would keep exp(-6/6) = 0.37. Five days keep every learned item above half strength, so the bin 3 to 7 days is still
   a fair read.
3. **Items.** Designed items start on day 3 (cpm/world.py, the four 14-day arms on days 3 to 24). A freeze on day 3
   would leave about 5 designed items per world; day 5 gives about 16 (estimate: 120 items spread over 22 days x 3
   days). Section 2.1 has the counts.
4. **What it does not rest on.** It does not rest on ca3net (D5 never had a healthy day) and it does not rest on any
   recall number (none has ever been computed).

Caution: these are world 1 numbers. Worlds differ, so the stop rule (section 3.2) applies per run.

### 1.3 The freeze

- **When:** after day 5's sleep and its end-of-day excitability update (the normal day order of cpm/run.py), before
  that day's probes.
- **What is frozen:** every plastic weight (sets 1, 2, 3), the per-cell theta, the sum-conservation targets. From that
  point: plasticity off (STDP and sum conservation; cpm only calls the sum rule when plastic), no excitability update,
  no lived-time decay (no lived time passes in the battery; decay is also switched off explicitly), no rehearsal, no
  sleep. Lived experience ends.
- **Proof of the freeze:** sha256 of the plastic weight vector and of theta written at the freeze; the same hash
  checked after every probe state and at the end of the battery. Any change fails the run as a harness fault.
- **Battery at the freeze (all weight-restored as section 2 of TESTS_DECLARED already requires):** the day-38/48
  battery of cpm/run.py (100 baseline cues, 24 place cues, 9 event cues, a no-cue window, pair repeats, DG-lesion pair
  cues, graded set, 6 never-visited places, 30 half cues, 30 half cues with the recurrent lesion), then the A0 lesion
  states of 1.6, each with its own 100-cue baseline drawn in that state (section 4 of TESTS_DECLARED: the baseline is
  "drawn in the same network state").

### 1.4 Frozen tests that apply unchanged (thresholds as in TESTS_DECLARED.md section 5)

| Test | Applies | Change in what is cued (deviation D6) |
|---|---|---|
| 1 Place to event | yes: hit rate >= 0.80 in the 0 to 2 day bin, false recall <= 0.10 | probed once at the freeze, not on days 39 to 48; the 8 to 14 day bin does not exist; "falls with age" reported only (bins 0 to 2 and 3 to 7) |
| 1b One-shot pairs | yes: >= 0.60 | the items are the designed items formed on days 3 to 5 that have had no rehearsal re-cue before the freeze (unrehearsed and heavy arms, plus rehearsed arms whose first re-cue is after the freeze); age 0 to 2 days, not "next day" |
| 2 Event to place | yes: accuracy >= 0.70 AND >= chance + 0.40 | one cue per event group at the freeze |
| 3 Separation | yes, reported against its thresholds, beside the control | at the freeze instead of day 48 |
| 4 Completion | yes: r >= 0.80, >= 0.81, trained minus novel >= 0.10 | at the freeze; "trained" = visited by day 5 |
| 6b Lures | yes: <= 0.25 | at the freeze |
| 8a DG lesion | yes | at the freeze |
| 8b Recurrent lesion | yes: r drops >= 0.15 and ends <= 0.71 | at the freeze |
| 8c Event plasticity off | yes, its own run | off from day 1 instead of day 39; pairs formed in days 1 to 5 |
| 5.1 Controls | plasticity off, shuffled labels, base-rate predictor | as frozen; the plasticity-off control at all 5 seeds (D6c) |
| 5, 5b, 5c, 6, 6a | no | they need 14 lived days of forgetting or sleep comparisons; not testable in A0 |
| 7 | no (only as a guard during days 1 to 5) | see 1.7 |
| 9 | reported, not a pass | |

The Stage A pass rule stays: a threshold holds in at least 4 of the 5 A0 worlds and on the mean over all 5. Every table
carries "mechanism only, synthetic data" and the plasticity-off value beside every recall number.

### 1.5 Deviations to write before any A0 code (D6 family)

- **D6 (A0 protocol).** Learning on days 1 to 5 only, freeze, one battery. Tests of 1.4 with the changes listed there.
  The owner's rule "No recall score until a design passes test 7" is amended for A0 only, by the owner, in writing.
  A0 results are never reported as Stage A results or as progress on test 7.
- **D6a (circuit).** D4b exactly as built at commit ab6f156 (the builder confirms cpm/circuit.py and cpm/run.py
  unchanged since, or lists the diff); its default_params written to a frozen parameter file whose sha256 goes in the
  report. D4b failed its own 48-day decision; it is used here only for days 1 to 5, where it was inside every limit.
  No constant changes for A0, before or after any A0 run.
- **D6b (worlds).** A0 uses fresh worlds 7 to 11, generated once after D6a's hash is logged. Worlds 2 to 6 stay
  ungenerated and untouched for the real Stage A, so A0 cannot leak test-world information into a later circuit.
  World 1 (tuning world) gets the pipeline run of section 5.
- **D6c (control at every seed).** The plasticity-off control runs at circuit seeds 101 to 105 (frozen: 101 only), so
  every recall number has a paired control with the same circuit and cues. Plasticity off also leaves theta at 0
  (cpm: the excitability rule is off with plasticity off), which is why lesion L0 (1.6) exists.
- **D6d (truth of (home, sleep)).** cpm/run.py runs the home "sleep" moment as the sleep phase and never drives the
  sleep event cells, yet cpm/tests.py truth() counts (home, sleep) as a true pair every day. That pair can never be
  learned, so it is excluded from the truth of tests 1 and 2 in every A0 condition alike. This is also a defect of the
  frozen Stage A scorer and must get its own deviation there before Stage A runs (finding F-A0-1 below). Designed
  sleep items at other places are real events and stay.
- **D6e (A0 lesions L0, L1, L2 of 1.6)**, each with its own 100-cue baseline.
- **D6f (guards G1, G2 and the stop rule of section 3)**, including the new daily weight-restored place cues on days 1
  to 5 (they shift the circuit's random stream, identically in main and control; no learning from them).

### 1.6 Lesions at the freeze (acute, weights restored after each)

| Lesion | What is done | Prediction and threshold | Core |
|---|---|---|---|
| **L0 reset** | every plastic weight set back to its start value w0; theta kept as learned | test 1 hit (0 to 2 d) <= control hit + 0.10; test 2 accuracy <= control + 0.10; test 4 trained minus novel < 0.10 | yes: this is the claim |
| **L2 shuffle** | within each plastic set, the learned changes (w - w0) permuted across synapses (same distribution and sum, structure gone) | same thresholds as L0 | yes: rules out a global gain change |
| L1 theta reset | theta set to 0 for every CA3 cell, weights kept | reported; prediction: hit stays within 0.10 of intact (theta is homeostatic, not associative). If hit falls by more than 0.10, the claim becomes "synapses plus intrinsic excitability" and is reported as such | no |
| L0 per set | reset of set 1, set 2, set 3 one at a time | reported; prediction: set 1 or set 3 reset lowers test 1, set 2 reset lowers test 2 (the binding route of 1.1) | no |
| 8b (frozen) | CA3 recurrent synapses off | r drops >= 0.15 and ends <= 0.71 | yes |
| 8b on recall | the same lesion on the 24 place cues, own baseline | reported; prediction: partial loss only, because set 1 onto the ensemble also stores the binding | no |
| 8a (frozen) | DG to CA3 off | as frozen | no |
| 8c (frozen, own run) | event to CA3 plasticity off from day 1 | as frozen; prediction written now: likely FAILS, because sets 1 and 3 onto the ensemble cells can still bind place to event with set 2 fixed. A fail here is reported as a structural property of D2/D4, not explained away | no |

Core verdict of A0 (declared now): guards G1 and G2 pass, tests 1, 2 and 4 pass, the plasticity-off control fails
tests 1, 2 and 4 as frozen, L0 and L2 pass, 8b passes. Everything else is reported against its own threshold.

### 1.7 A0 and test 7, honestly

- Test 7 asks whether memory can live in a circuit that keeps learning for 48 days. A0 asks whether memory formed by
  online plasticity is stored in synapse strengths at all. Different claims.
- A0 can show: after 5 lived days of online learning in a circuit inside its physiological limits, cue-driven recall
  in both directions and completion exist, are absent without learning, vanish when only the learned weight changes
  are removed or scrambled, and beat a base-rate predictor. That is the core of "memory is in the connections".
- A0 cannot show: stability over lived weeks (test 7), forgetting, rehearsal, interference or sleep effects (5, 5b, 5c,
  6, 6a), recall of pairs formed while the circuit has been running for weeks, anything on real game data (Stage C),
  or that D4b is a usable Stage A circuit. It does not lift test 7 for D4b or for any design, and it does not let the
  test 7 decision rules be read more kindly later.
- A pass would mean the storage claim holds and the open problem is purely online stability. A fail with guards
  passing would mean the storage claim itself fails in this circuit, which is worth more than another stability run.

## 2. Thresholds and statistics, declared before any run

### 2.1 Items (estimates; the count step of section 5 replaces them before any circuit runs)

Estimates for one world at a day-5 freeze, from cpm/world.py constants (not from a run): about 10 visits a day (world 1
measured 11, 10, 10, 8, 12), about 4.5 natural events a day (smithy sale 0.35, tavern meal 0.7, home meal 0.6, talk
0.35 at 12 person-place ties, errand events about 0.16 per errand), about 16 designed items by day 5.

| Item set | Per run (estimate) | Declared minimum per world | If short |
|---|---|---|---|
| true place-event pairs, age 0 to 2 d (test 1 hit) | about 19 | 15 | test 1 not testable in that world |
| true pairs, age 3 to 7 d | about 12 | none (reported) | |
| never-true pairs (false recall) | about 180 | 100 | not testable |
| one-shot designed items (1b) | about 10 | 8 | not testable |
| event groups with a true place (test 2) | 7 to 8 (sleep only if designed elsewhere) | 6 | not testable |
| visited places (test 4 trained) | 20 to 24 | 18 | not testable |
| lure cases (6b, 8a) | unknown | 10 | not testable |

A test not testable in 2 or more of the 5 worlds is "not testable" overall, never a pass.

### 2.2 Seeds and replication

- Worlds 7 to 11 (independent). Circuit seeds 101 to 105 per world for main and for the plasticity-off control
  (paired seed by seed). Shuffled labels and 8c at seed 101. One probe per item per state (as frozen); circuit seeds are
  the repeat unit, worlds the independent unit.
- 25 main runs, 25 control runs, 5 shuffle, 5 8c, plus 2 pipeline runs on world 1 = 62 runs.

### 2.3 Thresholds

| # | Measure | Threshold (pass) | Reason |
|---|---|---|---|
| A0-1a | test 1 hit, age 0 to 2 d | >= 0.80 (4 of 5 worlds and mean) | frozen test 1 |
| A0-1b | test 1 false recall | <= 0.10 | frozen test 1; equals the shuffled-label tolerance |
| A0-1c | learned hit minus control hit (paired) | >= 0.30, pooled sign-flip p < 0.05, hierarchical bootstrap 95% CI lower bound >= 0.15 | 0.30 is the frozen size of a real memory effect (test 5 and 5c day 14); the CI floor is half of it |
| A0-1d | control: hit minus false | <= 0.10 | frozen 5.1 (plasticity off must fail) |
| A0-1e | circuit hit minus base-rate predictor hit at equal false recall | >= 0.20 | frozen 5.1 |
| A0-1f | 1b one-shot items | >= 0.60 | frozen 1b |
| A0-2a | test 2 accuracy | >= 0.70 AND >= chance + 0.40 (chance = true places / 24) | frozen test 2 |
| A0-2b | control test 2 accuracy | <= chance + 0.10 | frozen shuffle tolerance applied to the control |
| A0-4a | test 4 trained r | >= 0.80 and >= 0.81, trained minus novel >= 0.10 | frozen test 4 (half cue input correlation about 0.71) |
| A0-4b | control trained minus novel | < 0.10 | frozen 5.1 (test 4 trained vs novel fails without learning) |
| A0-L0 | weights reset: hit minus control hit; accuracy minus control | <= 0.10 each (4 of 5 worlds) and pooled one-sided 95% upper bound <= 0.10 | "removing the learned weights removes the memory"; 0.10 is the frozen chance tolerance |
| A0-L2 | weight changes shuffled: same as L0 | as L0 | a gain change without structure must not recall |
| A0-8b | recurrent lesion on test 4 | r drops >= 0.15 and ends <= 0.71 | frozen 8b |
| reported | L1, per-set resets, 8b on recall, 8a, 8c, 3, 6b, falls with age | against their own frozen thresholds where they have one | not core |

### 2.4 Tests and power (alpha 0.05 two-sided, power 0.80, z 1.96 and 0.8416)

- **Paired binary (tests 1, 1b, 2, L0, L2): exact McNemar per world on item x seed pairs, reported; the pooled decision
  by a stratified sign-flip permutation (10,000, items paired within world and seed) and a hierarchical bootstrap
  (10,000; resample worlds, then seeds, then items) for the interval.** Sample size for McNemar (Connor 1987):
  n = (1.96 sqrt(psi) + 0.8416 sqrt(psi - delta^2))^2 / delta^2, psi = discordant fraction, delta = difference.
  - Test 1, delta 0.30, psi 0.40 (5% of items recalled by the control only): (1.96 x 0.632 + 0.8416 x 0.557)^2 / 0.09
    = (1.240 + 0.469)^2 / 0.09 = 2.918 / 0.09 = 32.4, so 33 items.
  - Per world, if the 5 seeds were fully correlated, n is the 19 items: smallest detectable delta about 0.39 (n 19 needs
    delta near 0.40: (1.96 x 0.707 + 0.8416 x 0.583)^2 / 0.16 = 22). If the seeds are independent, n = 95: smallest
    delta about 0.13. Pooled over 5 worlds, n is at least 5 x 19 = 95 independent items: smallest delta about 0.13 to
    0.14, far below the 0.30 margin. Power for the declared margin is above 0.99 pooled (n 95 against the 33 needed).
  - Test 2, pooled at least 5 x 7 = 35 group cues: delta 0.30 needs 33 (above), so the smallest detectable difference
    is about 0.29; expected learned minus control is about 0.50 (0.70 against a chance of 0.10 to 0.20).
  - L0 and L2 are "no more than 0.10 above control": with a true difference of 0, psi about 0.10 and n 95 pooled, the
    standard error is sqrt(0.10 / 95) = 0.032, the one-sided 95% upper bound is about 1.645 x 0.032 = 0.053, and the
    chance to land under 0.10 is P(Z < 0.10 / 0.032 - 1.645) = P(Z < 1.48) = 0.93.
  - False recall: about 180 never-true pairs per run; binomial SE at 0.10 = sqrt(0.09 / 180) = 0.022 per run.
- **Continuous (test 4 r, 8b): paired sign-flip on per-place r (learned vs control, intact vs lesion).** Smallest
  detectable standardised difference d = (1.96 + 0.8416) / sqrt(n): per world n about 22, d = 0.60; pooled n about 110,
  d = 0.27. The SD of the per-place r differences is unknown; the world-1 pipeline run measures it and it is reported,
  no threshold changes.
- The frozen thresholds (4 of 5 worlds and mean) stay the pass rule; the tests above are added so a pass cannot come
  from noise and a fail is not just low power.

## 3. Guards from the D5 review

### 3.1 G2: sparseness and selectivity before any recall is scored (at the freeze, and in every lesion state)

The scorer computes G2 first. If G2 fails in a run, that run's recall is "not shown" (counted as a fail, not dropped).
G2 applies to the control too, so a silent control cannot fake a "control fails".

| Guard | Limit | Why |
|---|---|---|
| CA3 active per place cue | every cue inside 5 to 30% (per cue, the test 7 reading for CA3) | sparse code; D4b's lowest was 5.50% on day 2 and 4.875% on day 38, so this is a real risk |
| DG active, mean over cues | 2 to 10% | frozen test 7 |
| background | no-cue CA3 active fraction <= 0.5 x mean place-cue fraction, AND mean cue minus no-cue >= 2.5 points | at least half the active cells must be cue-driven; 2.5 points is half the 5% floor. D5 had 1.2 points and a ratio of 1.09, which this would refuse |
| place selectivity | mean CA3 overlap of place pairs with input overlap <= 0.30 at least 0.30 below the mean same-place overlap (repeat cue) | a seizure or a background state makes every cue look alike (D5 day 2: every cue equalled no cue) |
| no seizure | no 1 s window above 50 Hz in any excitatory layer during the battery; CA3 interneurons <= 60 Hz; at most 1% of CA3 cells above 100 Hz in any read window | the D5 clique fired at 167 Hz while the cue rule still passed (D5 review F4) |
| event cells not globally on | at most 5% of place cues with 5 or more of the 9 groups above threshold | recall must be specific, not every group at once |
| baseline floor | each group's 99th percentile reported; if it is 0 Hz the group's false recall is reported beside its hit rate | 20 cells x 0.3 s: one stray spike is 0.167 Hz; a zero threshold makes any spike a "recall" |
| freeze hash | weights and theta unchanged through the battery | a probe must not learn |

### 3.2 G1 and the stop rule during the learning days

Every lived day 1 to 5, per run (main and every control):
- the frozen test 7 limits on the day's rates (excitatory 0.05 to 20 Hz, DG 0.02 to 2 Hz, interneurons 1 to 60 Hz), no
  1 s window above 50 Hz, no silent layer with input on, all weights in [0, cap], at most 20% at cap;
- the D4b bound rule: at most 25% of CA3 cells at the theta bound;
- new daily weight-restored cues (24 places and one no-cue window, learning off): every cue's CA3 fraction inside 5
  to 30%, and the background rule of G2;
- report only: CA3 silent-in-every-bin fraction, fraction of CA3 cells above 100 Hz, weight histogram per set.

Stop rule (declared now, decided on stability, never on recall):
- A G1 failure on day d stops that run's learning. If d is 4 or 5, the run is frozen from its saved end-of-day d - 1
  state (the driver saves weights and theta after every day's sleep) and analysed at that L, flagged in every table.
  If d is 1 to 3, the run is "unstable during learning" and counts as a fail of A0 for that seed.
- A world in which 2 or more of its 5 main seeds stop before day 3 fails A0.
- If the world-1 pipeline run trips G1 or G2 at all: stop before any A0 world is generated and report. Nothing is
  tuned; any fix is a new design with its own deviation.

## 4. Milstein, Tran, Ng and Soltesz 2023 as a candidate circuit

**Verified** (Europe PMC record PMID 35907087; full text, PMC9885000, an author manuscript; GitHub API):
- Title: "Offline memory replay in recurrent neuronal networks emerges from constraints on online dynamics."
- Authors: Milstein AD, Tran S, Ng G, Soltesz I. J Physiol 2023;601(15):3241-3264. doi 10.1113/JP283216.
- What it is: a recurrent spiking E/I network meant as CA3, Izhikevich cells (intrinsically bursting E cells with spike
  rate adaptation, fast-spiking I cells) in NEURON, conductance synapses with a 1 ms delay, driven by 1,000 feedforward
  place-tuned inputs on a circular track crossed in 3 s.
- **What it learns: nothing.** Quote: "While here we did not simulate these dynamic processes explicitly, we
  implemented the structured connectivity that is the end result of these processes by increasing the strengths of
  synaptic connections between excitatory cells that share overlapping selectivity". E to E and FF to E weights are
  log-normal plus an additive increase set by place-field distance, symmetric.
- **How it stays stable online: it does not learn online.** Stability comes from fixed weights found by a
  multi-objective population search (50 iterations of 600 models; 30,000 variants per configuration) against targets
  for sparsity, rates, selectivity and theta/gamma. Replay in both directions emerges from rate adaptation plus the
  structured symmetric weights. Controls in the paper: random and shuffled E to E weights (replay lost).
- Code: github.com/neurosutras/optimize_simple_network (last push 2022-09-15) and github.com/neurosutras/nested.
  **GitHub reports no licence for either**, so no reuse rights: ideas and equations with citation only, no code.
- Cell counts: FF 1,000 is in the paper. E 1,000 and I 200 come from the repository file
  config/simulate_simple_network_J_config.yaml (pop_sizes). **Not verified** that this config is the published model,
  and not found in the paper text I read.
- Not verified: the rates in the figures, the time step, the supplementary figures.
- The premise in the task ("online-learned CA3 with replay") is not supported by the paper. Europe PMC lists the
  licence as CC BY while the PMC copy is an author manuscript; noted as found.

What it gives:
- A0: nothing as a circuit (no learning, no events, wrong simulator, no licence). One idea: its structured vs shuffled
  weight comparison is a published precedent for A0's L2 shuffle lesion.
- A later online stage: activity targets (sparsity, selectivity, rhythm) and evidence that symmetric weights plus
  adaptation are enough for bidirectional replay. It says nothing about how such weights could be learned and kept,
  which is exactly the open problem.

Weaknesses: no plasticity at all; weights hand-structured from known place fields (the answer is built in); one 1-D
track; parameters fitted to targets with a wide degenerate family, so its "constraints" are partly the search's;
small network; NEURON plus mod files; no licence. Grade: model paper, relevant to replay, not to learning or online
stability.

## 5. Cost, time and order of work

### 5.1 Simulated seconds per run

| Part | Arithmetic | Simulated s |
|---|---|---|
| Days 1 to 5 as D4b (visits, D3, rehearsal, sleep, item probes) | measured on world 1, end of day 5 | 487.8 |
| Daily guard cues | 5 days x 25 windows x 0.5 s | 62.5 |
| Frozen battery | 100 + 24 + 9 + 1 + 12 + 12 + 5 + 6 + 30 + 30 = 229 windows x 0.5 s | 114.5 |
| L0, L1, L2 | 3 states x (100 baseline + 24 + 9 + 30 half) = 3 x 163 x 0.5 s | 244.5 |
| 8b on recall | (100 + 24) x 0.5 s | 62 |
| Total | | about 971, call it 975 |

Per-set resets (reported) add 3 x (100 + 24 + 9) x 0.5 = 199.5 s if run; included in the upper estimate below as part
of the 1.0 wall s figure, or dropped first if time is short.

### 5.2 Wall time and cost on cpx62 (16 vCPU, 0.2452 EUR/h)

- D4b speed, measured: 3,344.6 wall s / 6,541.6 simulated s = 0.511 wall s per simulated s (one core, owner PC).
- PC to cloud per core, from the ca3net pilots: 3.105 (PC) vs 3.043 (cloud) wall s per simulated s, ratio 0.98, so the
  same 0.51 is assumed; 1.0 is the upper bound for shared vCPU contention with 15 jobs.
- Per run: 975 x 0.51 = 497 s (8.3 min) to 975 x 1.0 = 975 s (16.3 min).
- Runs: 62 (2 pipeline + 60). Core time: 62 x 975 = 60,450 simulated s, x 0.51 to 1.0 = 30,830 to 60,450 core s = 8.6
  to 16.8 core h.
- Parallel 15 (one core free): pipeline wave 1 x 8.3 to 16.3 min; then 60 / 15 = 4 waves x 8.3 to 16.3 min = 33 to 65
  min; setup, sync and numba compile about 15 min. Total 8.3 + 33 + 15 = 56 min to 16.3 + 65 + 15 = 96 min; with a
  margin for a fifth partial wave, 1.1 to 1.9 h.
- Cost: 1.1 to 1.9 h x 0.2452 EUR/h = 0.27 to 0.47 EUR. No API money.
- RAM: D4b peak 311 MB; 15 jobs about 15 x 0.4 GB = 6 GB of 30 GB.
- For comparison only, if ca3net were used: 975 x 2.93 = 2,857 s (0.79 h) per run; 62 runs in 5 waves of 15 = 4.0 h,
  about 1.0 EUR, plus building DG, CA1 and event cells into it first. Not recommended (section 1.1).

### 5.3 Order of work

1. Owner: approve A0 and amend "no recall score until test 7 passes" for A0 only; confirm worlds 7 to 11.
2. Write and commit D6 to D6f and a TUNING_LOG entry with this file's thresholds, verbatim, before any A0 code.
   Freeze D4b's parameter file and log its sha256.
3. Build (the builder, not the auditor): a freeze_after_day option in the driver, the daily guard cues, the battery at
   the freeze, lesion states L0, L1, L2 and per-set resets each with its own baseline, the freeze hash, the guard
   evaluator that runs before the scorer, the D6d truth rule, an A0 scorer that reuses cpm/tests.py functions with the
   freeze day.
4. Build checks on the PC: L0 equals w0 exactly; L2 keeps each set's histogram and sum; plasticity-off weights equal
   w0 at the freeze; the freeze hash is unchanged after the battery; a 1%-duration dry run of every condition.
5. Count step on worlds 7 to 11 (world log only, no circuit): the item counts of 2.1 against the minimums; commit.
6. Cloud wave 1: world 1 main and control, seed 101. Show guards and counts only; recall written to a sealed file
   whose sha256 is logged and which is opened only with the A0 results. G1 or G2 failing stops everything (3.2).
7. Cloud waves 2 to 5: the 60 A0 runs. Then cloud down.
8. Score: guards, then recall, with the control beside every number; the core verdict of 1.6; everything labelled
   "mechanism only, synthetic data".
9. Neuro-auditor review of the results before any claim is written.

## Findings from this review

| # | Severity | Finding | Kind |
|---|---|---|---|
| F-A0-1 | High (scorer) | (home, sleep) is counted as a true pair every day by tests.py truth(), but run.py never drives the sleep event cells at home; test 1 counts a sure miss per place probe and test 2's sleep cue has an unlearnable target. Affects the frozen Stage A scorer too | confirmed in code |
| F-A0-2 | High (claim) | "Milstein 2023: online-learned CA3" is not supported; its weights are imposed | confirmed in full text |
| F-A0-3 | Medium (claim) | "D5 was healthy on day 1" is not supported (arm C ran away on day 1; arm A day 1 was background-driven) | confirmed from the D5 review |
| F-A0-4 | Medium (design) | Plasticity off also removes theta, so control vs learned differ in two stores; L0 is needed to put the memory in the synapses | confirmed in code |
| F-A0-5 | Medium (design) | Frozen 8c is likely to fail in D4/D2's wiring (binding through sets 1 and 3 onto ensemble cells) | inferred from the wiring |
| F-A0-6 | Medium (protocol) | A0 on worlds 2 to 6 would spend the test worlds; use 7 to 11 | protocol |
| F-A0-7 | Low (readout) | event-group baseline thresholds are quantised (0.167 Hz per spike); a zero threshold inflates both hits and false recall | inferred from the readout |

## What is right already
- The probes are weight-restored, the baseline is drawn in the same state, and the plasticity-off, shuffled-label and
  base-rate controls exist in code, so A0 is mostly a change of schedule, not a new circuit.
- D4b's daily log makes the choice of 5 days checkable from data, not a guess.
- Every recall threshold A0 needs is already frozen; A0 adds lesions and guards, not easier numbers.
