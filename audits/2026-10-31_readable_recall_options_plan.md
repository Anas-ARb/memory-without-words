# Readable recall: ranking the set-1 sparsening fix against BTSP-style association strength (plan only)

Neuro-auditor, 2026-10-31. Plan only. Read only, except this file. No run, no code edit, no git command that changes
state. Neither world-1 sealed recall file was opened. No email or personal data was sent to any service. Literature
calls were PubMed eSearch/eSummary/eFetch, PMC eFetch, Europe PMC search and the bioRxiv API (queries only; no
Unpaywall). No published model code was read or copied; the BTSP rule below is written from the papers' equations
(Milstein et al. 2021, Materials and methods, equations 10 to 16, and Bittner et al. 2017), with credit. The code link
in Milstein 2021 (github.com/neurosutras/BTSP) was not opened.

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7._

Inputs: DEVIATIONS.md (D4, D4b, D10, D11, D12, D13, D13b, A0c); TUNING_LOG.md (D10 result, D12 result, D13 decision
PASS, A0c result and wording correction, both watch items); audits/2026-10-31_a0c_results_review.md,
2026-10-31_d13_decision_review.md, 2026-10-31_d10_result_review.md, 2026-10-31_readout_fix_plan_and_trace_measure.md,
2026-10-31_learning_side_plan_and_scale.md, 2026-10-31_a0b_silent_readout_diagnosis.md; cpm/circuit.py,
cpm/circuit_d13.py, cpm/run.py, cpm/encoder.py, cpm/world.py.
New read-only arithmetic (session scratchpad, not results): the per-round planted ensemble spikes in
results/positive_control/697c5a79.../d10_record.json; a truth-free count of ensemble spikes per (place cue, group) in
the 25 A0c main files and the 25 A0b control files; a Siegert estimate and the Milstein rule arithmetic. No truth label
was joined to any probe for this plan.

Marks: SHOWN (read from run files, records or code), INFERRED (my reasoning from shown data), ESTIMATE (my arithmetic),
NOT VERIFIED (not checked in a source).

## Verdict in short

- **Readable recall needs the held route in every path.** Without it, even a cap-strength hand plant is read at 0.627
  (D10 arm A, D4b). Neither learning option can be scored (D11) until a readout passes D10 on its version. With the
  route, a cap-strength plant is predicted to pass D10 arm A (below). That pass does not depend on either option.
- **The premise needs one correction.** The "4.7 Hz per cell at all-cap" figure is not the ceiling of a selective
  association. It came from a replay with every plastic weight at cap and theta +5 mV everywhere, which raises
  inhibition for all cells. The selective cap plant of D10 (the pair's synapses at cap, the rest sum-compensated)
  drove the ensemble to **50.9 spikes per 300 ms = 170 spikes/s = 14.1 Hz per cell** (15 rounds, range 74 to 271/s;
  SHOWN). That is above the route's turn-on (100 to 110/s, about 9 Hz per cell). The weight cap is not what limits
  learning. The limit is how much of the cap pair STDP actually reaches: about +0.45 ensemble spikes/s above the
  never-true level in A0c (D12's summed-spike T 0.134 spikes per 300 ms). That is about 0.3% of the room the cap
  allows.
- **Option 1 (set-1 sparsening) cannot reach readable recall at this scale.** Its best case lifts true pairs from
  about 7 to 9 to about 8 to 12 ensemble spikes/s, still 9 to 14 times below the turn-on. It is a fidelity and
  stability fix. Its outcome is the A3 interval.
- **Option 2 (BTSP) is the only one that changes the size by the factor needed, and only under three declared
  departures together:**
  - (a) a set-1 cap of about 3 x w0. Bittner 2017 measured about 3.1-fold potentiation, and the Milstein 2021 fit
    gives Wmax 4.02 x baseline. At the present 2 x w0 cap, the BTSP equilibrium is 1.64 x w0, about 9 Hz per cell.
    That is predicted to fail test 1's 0.80: P about 0.09 even if every ensemble cell plateaus.
  - (b) plateaus in nearly every event-driven ensemble cell at each event (per ensemble cell p >= 0.8; this is 1.5%
    of CA3 per event).
  - (c) a resolution of the D13 set-4 erosion. Set 4 pulls every cell back to the rate it had on days 1 and 2, and
    so would remove an association formed later. The A0c P13 miss is the evidence (pairs from days 1 and 2 kept
    0.72 cells; recent ones 0.26).
- **On BTSP's own biology the site is wrong for our scale.** CA3 BTSP was shown at recurrent CA3 synapses (set 3),
  not DG (Li et al. 2024). In our 800-cell CA3, set 3 carries about 0.3 mV of drive at cap (7 place-assembly inputs
  per ensemble cell, K = 80). That is about 1/27 of set 1's +8.1 mV, and no rule at set 3 can reach the turn-on.
  BTSP on set 1 is a declared substitution forced by the downscale.
- **Honest verdict.** With biologically grounded values (cap 2 x w0, plateaus in a few % of cells per experience,
  BTSP at recurrent synapses, own set points frozen on days 1 and 2), **neither option reaches readable recall at
  D4b/D13 size.** The CA3 association is bounded by the downscale: K = 80, 1.2 ensemble inputs per target, 7
  place-assembly inputs per ensemble cell. Readable recall here needs either the three departures above, all
  declared as modelling choices, or the S10c scale step. At S10c, BTSP at set 3, where Li 2024 puts it, plus
  recurrent completion could carry an association seeded in a biological fraction of cells.
- **Ranking by time to readable recall:**
  1. Option 2 as the staged combination "held route, then a planted reach check, then BTSP on set 1 with cap 3 x w0
     and event-gated plateaus".
  2. The same plus option 1, only if the raised cap deepens the sparsening (A3).
  3. Option 1 alone, which never reaches readable recall here.

  The first lived wave of rank 1 has my ESTIMATE of P(A0-1a passes) of about 0.2 to 0.35. The main reasons are
  set-4 erosion, the loop stability of the route, and false recall from overlapping places and route neighbours.

## 1. What "readable" means here, in numbers

| Quantity | Value | Source |
|---|---|---|
| Held route turn-on (event group P(>= 2 spikes in 300 ms)) | 0.04 at 60/s, 0.66 at 90/s, 0.83 at 110/s, 1.00 at 130/s ensemble spikes | readout plan section 5 (ESTIMATE, Siegert, not calibrated on route layers) |
| Turn-on per ensemble cell | 110 / 12 = 9.2 Hz | arithmetic |
| D10 arm A pass (A1) | planted hit >= 0.80, mean of 5 seeds AND >= 4 of 5 | D10 item 7 |
| Lived recall (A0-1a) | test 1 hit >= 0.80 at age 0 to 2 days, 4 of 5 worlds and mean; 1b one-shot >= 0.60 | TUNING_LOG A0 table |
| Control never-true, A0b control intact | 1.95 spikes per 300 ms per group = 6.5/s; p99 8; max 17 | SHOWN (truth free, 5,616 items) |
| A0c main intact, all (place, group) items | 2.80 per 300 ms = 9.3/s; p99 18 (60/s); max 34 (113/s); 3 of 5,400 items at >= 33 (110/s) | SHOWN (truth free) |
| A0c main L0 / L0_s1 / L1 | 6.4/s / 6.5/s / 8.2/s | SHOWN |
| D10 cap plant (S1 + S3f + S3b at cap), planted state | 50.9 +/- 15.0 spikes per 300 ms; 170/s; 14.1 Hz per cell; L0 2.2 per 300 ms | SHOWN (d10_record.json, 15 rounds) |
| Learned trace, A0c | T 0.260 cells [-0.032, 0.541]; summed spikes T 0.134 per 300 ms (0.45/s) | SHOWN (A0c review, a0c_trace.json) |

So a true pair must move from about 7 to 10 ensemble spikes/s to at least 110/s, an 11- to 16-fold increase. The
D10 plant shows the circuit can hold such a state (170/s). The question is which rule could reach it from lived
experience.

## 2. Option 1: the set-1 sparsening

### 2.1 Evidence (SHOWN, A0c review section 6)
- Per-cue CA3 mean, A0c main: intact 7.96%. Set-1 reset (L0_s1) 10.80%. L0 10.81%. Set-2 and set-3 resets 7.91%.
  A0b control intact 10.69%.
- Resetting set 1 alone brings participation back to the control level; the other sets do nothing to it.
  Ensemble/other falls from 1.20 (intact) to 0.96 (L0_s1).
- A3 (main N minus control N) = -0.210 [-0.425, +0.009]. The point estimate is negative but the interval reaches
  above 0, and two of five worlds show no loss (12 -0.47, 18 -0.50, 14 -0.20, 22 0.00, 19 +0.12). **A3 is not shown
  to be reliably negative.**
- Under D13, CA3i no longer climbs (8.26 Hz on day 38 against 17.7 under D4b), so the remaining sparsening is
  excitatory. Pair STDP under each cell's fixed set-1 sum concentrates weight onto the inputs of a few places. This
  is the same change that carries the learned place code: test 4's gain and the selectivity margin, both removed by
  L0_s1 (INFERRED, as in the learning plan section 1.3).

### 2.2 Mechanism candidates (for a later design; none chosen here)
- Weight-dependent (soft-bound) STDP gives unimodal, weakly competitive weight distributions instead of the
  concentration that additive STDP with hard bounds produces. Sources: van Rossum, Bi and Turrigiano 2000 (abstract);
  Gutig et al. 2003, where the weight dependence trades stability against sensitivity to input correlations
  (abstract).
- Cost of either: it replaces D4b's pair-rule core. Every learned effect (place code, test 4 gain, the 0.26-cell
  trace) changes at once.

### 2.3 Predicted effect on ensemble drive (ESTIMATE)
- Best case, A3 goes to 0 (main N = control N = 1.279 cells) and the relative trace T stays at 0.26:
  - main true pairs about 1.54 cells x about 1.6 spikes per active cell = 2.5 spikes per 300 ms, about 8/s;
  - per cell about 0.7 Hz.
- Realistic case: softer competition also weakens the place-specific concentration that carries T (section 2.1).
  T falls, and true pairs stay at about 7 to 12/s.
- Against the route's turn-on (110/s): 9 to 16 times short, so P(>= 2 event spikes) = 0.00. Against D10 arm A: no
  effect (D10 plants by hand). Against A0-1a: hit about 0, the same as control.
- One positive point: a steep threshold readout is indifferent to A3's sign, because both main and control sit at
  about 0 hits. Option 1 is therefore not a precondition for readability. It matters for fidelity (the control-level
  base) and for the later learned-minus-control margin.

### 2.4 What must be declared, built and checked
- Declare: a new deviation with the rule's form and source, a switch whose default reproduces 80c1c1fa bit for bit,
  and the outcome below.
- Build: a plasticity-only change, so the plasticity-off circuit is unchanged and the A0b controls can be reused
  after an A0c item 3 style integrity check.
- Check:
  - D13 item 4 decision items on a 48-day world-1 run: the frozen test 7, every day-38 cue in 5 to 30%, set 4 at a
    bound at most 25%;
  - a 4-day smoke on 2 fresh seeds;
  - G1 and G2 on the A0 worlds.
- **Outcome, declared up front: the A3 interval** (A0c item 7 method, worlds 12, 14, 18, 19, 22, seeds 101 to 105,
  the same bootstrap). Reading rules:
  - "sparsening reduced" only if the point estimate is >= -0.05 cells AND the lower bound is > -0.21 (the A0c
    point);
  - "sparsening removed" cannot be claimed at this power: A0c's half-width is 0.22 cells and is driven by 5 world
    clusters;
  - T, A1, A2, the per-cue mean and the L0_s1 / intact ratio are reported beside it, and no recall is scored (D11).

### 2.5 Cost (measured inputs)
- PC: 4-day smoke on 2 seeds, 2 x about 400 simulated s x 0.485 wall s per simulated s = 388 s, about 6.5 min.
  48-day decision run: the D13 one took 3,465 s of wall time (58 min, measured). 0 EUR.
- neura-1 wave: A0c measured 0.62 h x 0.2452 EUR/h = 0.15 EUR (25 main runs, 5 integrity reruns).
- Total about 1.1 h of PC and 0.15 EUR, plus declaration and review time.

### 2.6 Risks
- The 5% floor margin is 7 cells on day 38, and day 43 sat at exactly 5.00%. Softer competition raises participation,
  so it should help the floor (INFERRED).
- It interacts with the r0-window watch item: A0c's Told > T02 shows set 4 shaping which pairs keep activation. A
  set-1 change moves the day 1 and 2 rates, and so moves r0.
- The silent tail (206 of 800 cells silent on day 48) is set-4 and low-r0 driven. Option 1 is not expected to
  change it.

## 3. Option 2: association strength by BTSP

### 3.1 Sources, verified

| Source | What it supports | Level |
|---|---|---|
| Bittner, Milstein, Grienberger, Romani, Magee 2017, Science 357:1033-1036, doi 10.1126/science.aan3846, PMID 28883072, PMC7289271 | One-trial place fields from potentiation of inputs seconds before and after a plateau. Slice: 5 pairings give about 3.12-fold potentiation at dt 0, kernel tau_b 1.31 +/- 0.22 s (pre before plateau) and tau_f 0.69 +/- 0.11 s (after). Natural plateaus about 205 to 265 ms; induced 300 ms. In vivo Vm ramp about 6.2 mV. Model local signal tau rise 213 ms, decay 1,196 ms; global (plateau) signal rise 102 ms, decay 455 ms | full text (PMC) |
| Milstein, Li, Bittner, Grienberger, Soltesz, Magee, Romani 2021, eLife 10:e73046, doi 10.7554/eLife.73046, PMID 34882093, PMC8776257 | Bidirectional, weight-dependent BTSP: dW/dt = (Wmax - W) k+ q+(ET x IS) - W k- q-(ET x IS), with q a normalised sigmoid (equations 10 to 16; a two-state kinetic model). Fitted means: tau_ET 864 ms, tau_IS 543 ms, alpha+ 0.24, beta+ 30.3, alpha- 0.09, beta- 2,261, k+ 2.27/s, k- 0.33/s, Wmax 4.02 (baseline 1). Changes reach inputs up to about 6 s from a plateau. Network model: plateau probability falls with feedback inhibition; a goal input raises it | full text (Europe PMC). Equation 16 as printed has k+ in both terms; equation 1 has k-; I use equation 1 |
| Li, Briguglio, Romani, Magee 2024, Cell 187:6804-6819.e21, "Mechanisms of memory-supporting neuronal dynamics in hippocampal area CA3", doi 10.1016/j.cell.2024.09.041, PMID 39454575 (erratum PMID 39864437) | CA3 place fields come from a **symmetric** BTSP at recurrent CA3-CA3 synapses, not at DG synapses. EC (not DG) input is needed to move the activity with the animal. A model with BTSP and an updating input gives attractor dynamics | abstract (no open full text) |
| The same work as bioRxiv 10.1101/2023.05.30.542781 v1 (licence "cc_no"; read, not reused) | Natural long plateaus in 14 of 185 principal cells. Induced plateaus (1 nA, 500 ms, mean 5.8 trials) gave bidirectional Vm plasticity in 66 of 78 cells, extending symmetrically about 10 s. Inhibiting CA3 input cut the potentiation | preprint full text; may differ from the published version |
| Grienberger, Magee 2022, Nature 611:554-562, doi 10.1038/s41586-022-05378-6, PMID 36323779, PMC9668747 | EC layer 3 input gives an instructive signal that directs BTSP. Inhibiting EC3 removed the learning-related over-representation | abstract (full text available, not needed) |
| Bittner et al. 2015, Nat Neurosci 18:1133, PMID 26167906 | CA1 plateaus come from properly timed EC plus CA3 input (conjunction) | abstract |
| Priestley, Bowler, Rolotti, Fusi, Losonczy 2022, Neuron 110:1978, PMID 35447088 | BTSP signatures are enriched in novel contexts and decay with experience (novelty raises the effective learning rate) | abstract |
| Sheffield, Adoff, Dombeck 2017, Neuron 96:490, PMID 29024668 | Widespread dendritic regenerative events at place field formation in novelty, decreasing with experience, likely helped by reduced dendritic inhibition | abstract |
| Cohen, Bolstad, Lee 2017, eLife 6:e23040, PMID 28742496 | Sudden input increases in novel environments; complex spikes were not necessary for field formation there (a caution: plateaus are not the only route) | abstract |
| van Rossum, Bi, Turrigiano 2000, J Neurosci 20:8812, PMID 11102489; Gutig, Aharonov, Rotter, Sompolinsky 2003, J Neurosci 23:3697, PMID 12736341 | Weight-dependent STDP and stability against competition (option 1) | abstract |

NOT VERIFIED: a per-event (per traversal) plateau probability for CA3 or CA1 cells. Neuromodulatory gating of
plateaus (for example dopamine or noradrenaline at novelty) was not checked and is not used below.

### 3.2 Where plateau signals come from, and how they map onto our world with no per-scenario rule
- **Biology:**
  - instructive input to distal dendrites: EC3 in CA1 (Grienberger and Magee 2022), and EC plus CA3 conjunction
    (Bittner 2015);
  - reduced dendritic inhibition in novelty (Sheffield 2017);
  - a novelty-raised learning rate (Priestley 2022);
  - plateau probability falling as population activity and feedback inhibition rise (Milstein 2021, network
    model);
  - in CA3, EC input is needed for updating (Li 2024), but the CA3 plateau trigger itself is NOT VERIFIED.
- **Our circuit's counterparts:**
  - the event cells stand for LEC superficial item cells (readout plan section 2.3), and the place input stands for
    EC spatial input;
  - during a lived event, a group's 20 cells drive its 12 ensemble cells through set 2 (15 inputs x 35 Hz x 4.5 mV
    x 5 ms = 11.8 mV mean, about 13 Hz firing; diagnosis), while the place input is on.
- **Proposed general rule (one rule for every CA3 cell, every group, every place; no event identity):**
  - Trigger: a CA3 cell starts a plateau when its excitatory drive from the event pathway, integrated over 50 ms,
    exceeds theta_p while place input is present (conjunction, Bittner 2015).
  - Gate: plateau probability falls with the local CA3i rate in the last 100 ms (the Milstein 2021 eq. 20 form, a
    descending sigmoid).
  - Duration: 300 ms (Bittner 2017).
  - Refractory: a declared period. No source gives one.
- **Novelty needs no extra term.** The weight dependence of Milstein's rule stops change once inputs reach W_eq.
- **Which cells plateau.** Only the event-driven ensemble cells clear theta_p (drive 11.8 mV against about 2 mV for
  other cells). So per event about 12 of 800 = 1.5% of CA3 plateau. That is inside the few-% range seen in vivo
  (14 of 185 = 7.6% in the preprint, over a session).
- **The ensemble cells plateau almost every time.** That is the departure (b). It reads the D4 ensemble as the cells
  the event recruits, rather than as a random 1.5% of which a few % plateau. It must be declared as a modelling
  choice. If a biological per-cell rate is used instead (each model cell standing for a pool, so a mean change
  p_real x dW), the association is about 0.08 x the one-plateau change per event (section 3.4, row 1), and the
  option fails.

### 3.3 The rule and its time constants in our units
- **Time base.** The circuit's simulated time is physiological (DT 0.25 ms, tau_e 5 ms), so the BTSP kernel runs in
  simulated seconds. A visit is a 1 + log2(1 + dwell) s window, 2.6 s at 2 min and 6.0 s at 30 min (run.py). Lived
  gaps between moments are not simulated (only decay is applied), but xpre and ypost carry over. So declare: ET and
  IS are reset whenever lived time advances (_advance with t > t_last). Minutes of lived time exceed tau_ET by
  orders of magnitude.
- **ET.** One trace per presynaptic cell (Milstein: ET depends only on local synaptic activation). A low-pass of the
  spikes with tau_ET 0.864 s, normalised to 1 at the 40 Hz place-rate steady state (my normalisation, NOT VERIFIED
  against theirs).
- **IS.** One per postsynaptic CA3 cell, rising during the 300 ms plateau, decaying with tau_IS 0.543 s, normalised
  to 1 at plateau end.
- **Update** (Milstein eq. 1, in units of w0): dW/dt = (Wmax - W) k+ q+(ET x IS) - W k- q-(ET x IS). The fitted
  values are alpha+ 0.24, beta+ 30.3, alpha- 0.09, beta- 2,261, k+ 2.27/s and k- 0.33/s. W = 1 is w0, and Wmax is
  the cap factor.
- **Where it applies:** set 1, the departure, plus set 3 for fidelity (Li 2024). Pair STDP, sum conservation (rate
  0.5 per window) and lived-time decay (tau 6 days) stay unchanged.
- **The CA3 kernel shape is left out.** Li's CA3 kernel is symmetric and about 10 s wide (preprint, no tau given).
  With Milstein's saturating ET this only widens eligibility, so the Milstein fit is used for both sets.
- **One plateau, input active throughout (ET about 1). ESTIMATE:**
  - Q+ = 0.30 + 0.543 ln(1/0.24) = 1.07 s; Q- = 0.30 + 0.543 ln(1/0.09) = 1.61 s;
  - W_eq = Wmax x k+Q+ / (k+Q+ + k-Q-) = 0.82 x Wmax;
  - one plateau moves W 1 - e^-(2.43 + 0.53) = 0.949 of the way to W_eq.

  | Wmax (cap factor) | W_eq | After one plateau | Basis |
  |---|---|---|---|
  | 2.0 (now) | 1.64 w0 = 7.4 mV | 1.61 w0 | frozen cap |
  | 3.0 (departure a) | 2.46 w0 = 11.1 mV | 2.41 w0 | Bittner 3.12-fold |
  | 4.02 (Milstein fit) | 3.30 w0 | 3.18 w0 | not proposed: too far beyond the D10 plant |

  Repeated plateaus do not exceed W_eq (bidirectional rule).
- **Decay.** Lived-time decay at age 2 days keeps f = e^(-2/6) = 0.72 of the change. Cap 3: 1 + 1.41 x 0.72 =
  2.02 w0, about the D10 plant's S1 level. Cap 2: 1.46 w0.

### 3.4 Predicted association size (ESTIMATE; drive in mV per ensemble cell, rate by interpolation between the two measured anchors 0.54 Hz at w0 and 14.1 Hz at the cap plant)
- **Set 1 is where the drive is.**
  - 9 EC(P) inputs per ensemble cell (60 x 0.15) at 40 Hz: the increment is 9 x 0.04 x (W - 1) x 4.5 x 5 mV.
  - Sum compensation of the other 184 inputs, which run at about 0.5 Hz, costs about 0.1 mV.
- **Set 3 cannot carry it at K = 80.**
  - A(P) gives about 7 inputs per ensemble cell at about 8.7 Hz in-cue. The increment is 7 x 0.0087 x (W - 1) x
    1.0 x 5 mV: 0.30 mV at cap 2 and 0.70 mV at W 3.3.
  - That raises an ensemble cell from 0.54 to about 0.7 to 0.9 Hz, so the ensemble sits at 8 to 11/s.
  - Readable recall through set 3 is impossible at this size. This is the downscale bound.

| Case (set 1; all 12 ensemble cells plateau unless stated) | S1 weight | Drive increment | Hz per cell | Ensemble spikes/s | Route P(>= 2) |
|---|---|---|---|---|---|
| Biological per-cell rate as a mean change (p_real 0.076, one event) | 1.05 w0 | 0.4 mV | about 0.9 | about 11 | 0.00 |
| Same, after 5 co-occurrences (1 - 0.924^5 = 0.33 of the way) | 1.21 w0 | 1.7 mV | about 3.4 | about 41 | 0.00 |
| Cap 2, one plateau, fresh | 1.61 w0 | 5.0 mV | about 8.8 | about 106 | about 0.80 |
| Cap 2, age 2 days | 1.46 w0 | 3.7 mV | about 6.8 | about 82 | about 0.50 |
| Cap 3, fresh | 2.41 w0 | 11.4 mV | about 19.7 | about 236 | 1.00 |
| Cap 3, age 2 days | 2.02 w0 | 8.3 mV | about 14.1 | about 170 | 1.00 |

- **Partial recruitment** (plateau probability p per ensemble cell): the number of plateaued cells k must satisfy
  k x r_hi + (12 - k) x 0.54 >= 110.
  - Cap 3 at age 2 days (r_hi 14.1): k >= 8, so P(k >= 8) = 0.06 at p 0.4, 0.44 at p 0.6, 0.72 at p 0.7 and 0.93
    at p 0.8.
  - Cap 2 fresh (r_hi 8.8 to 10): k >= 11, so P = 0.28 even at p 0.8.
- **Mapped onto D10-style pass rules** (the 15 measured plant rounds rescaled to each level, 10 cues per round,
  20,000 draws):
  - P(mean >= 0.80 and >= 4 of 5 seeds) = 0.00 at cap 2 and age 2 days;
  - 0.09 at cap 2 fresh;
  - 0.89 at cap 3 and age 2 days;
  - about 1.0 at cap 3 fresh.
- **Limits of the interpolation.** A Siegert estimate calibrated to the 0.54 Hz base overpredicts the plant (32.8
  against 14.1 Hz measured). The rates above therefore use the two measured anchors and the plant's round-to-round
  spread (SD 15 spikes per 300 ms). They are ESTIMATES.

### 3.5 BTSP plus the held route on D10 arm A, fresh seeds 106 to 110
- **D10 plants by hand at "the cap of the learning rule"** (D10 item 2). BTSP enters D10 only through that cap and
  through the version hash. What D10 arm A tests is the route.
- **Cap 2 (D10 as now):**
  - the 15 measured rounds give per-seed route hits 1.00, 1.00, 0.95, 1.00 and 0.75 (seed 105 has a round at 74/s,
    giving 0.34);
  - mean 0.94, 4 of 5 seeds pass, so A1 is predicted PASS on 101 to 105;
  - on fresh seeds (rounds resampled): P(A1 passes) about 0.76 to 0.89;
  - A2 and A3 follow (the route is off at 6.5/s, and the L0 plant is at 2.2 per 300 ms);
  - **but a pass at cap 2 would not license readable lived recall.** The rule's own ceiling (1.64 w0) is below the
    plant (2.0), so D10's "at or above learning, never below" holds, but lived pairs are predicted at 82 to 106/s.
- **Cap 3:** the plant becomes stronger (S1 at 13.5 mV), every resampled round sits above 130/s, and P(A1 passes)
  is about 0.95 or more by the same arithmetic.
- **Conditions on both:** route loop stability, and G2's "at most 1% of CA3 above 100 Hz". The 12 ensemble cells
  are 1.5%, so a runaway fails the arm. The readout plan's mean-field iteration found the loop bistable without the
  brake (runaway at 130 and 180/s). The ECi brake is unproven, so I do not put a number on this risk.
- **Because the plateau threshold theta_p and the route values are chosen on seed-101 data,** D10 on the combined
  version must use seeds 101 to 105 and 106 to 110 (D10 item 8).

### 3.6 The interactions that can sink it (ESTIMATE unless SHOWN)
1. **Set-4 erosion (the r0-window watch item, now blocking for option 2).**
   - D13 freezes each cell's set point from days 1 and 2. A BTSP-potentiated ensemble cell fires more on visits to
     its true places, about 9 to 15 extra Hz for perhaps 4 to 18 s of about 85 waking plastic s a day.
   - That is a rate error of about 0.4 to 3 Hz. At 5.0 mV of set-4 inhibition per day per Hz (learning plan
     section 2.3), that adds 2 to 15 mV a day.
   - Set 4 settles only when the cell's mean rate is back at r0. The near-threshold place response pays most, as
     with theta.
   - Against the cap-3, 2-day increment of 8.3 mV, my ESTIMATE is a loss of 30 to 70% by age 2 days. That would put
     the cap-3 case back at about 6 to 10 Hz per cell, which is borderline.
   - Supporting evidence (SHOWN): A0c P13. Pairs lived inside the r0 window kept 0.72 cells against 0.26 for pairs
     lived under set 4.
2. **False recall from overlapping places.**
   - Same-kind places share 12 of 60 active EC cells. Each ensemble cell then gets about 1.8 potentiated inputs from
     P', adding about 2.3 mV, about 3 Hz and about 36/s, so the route stays off.
   - The designed similar pairs at overlap 0.80 inherit about 80% of the increment and would read as true.
   - Test 1 false recall must stay <= 0.10 over about 180 never-true pairs per world. The similar-pair partners of
     true places are about 5 to 10 of them, so this is borderline. Report test 8a and 6b lures.
3. **Route-neighbour false recall from the D3 slots.**
   - D3 replays the walked path for about 1 s just before the visit window (8 cycles of 125 ms). With tau_ET 0.86 s,
     those places' inputs are still eligible when the event-driven plateau starts.
   - Inputs of the places walked through just before the event place would be potentiated. In vivo this gives
     predictive fields (Bittner 2017), but test 1 counts it as false recall.
   - This must be reported, not removed by a special case.
4. **Pair STDP at a higher cap.** Raising the set-1 cap to 3 x w0 also gives pair STDP more room to concentrate
   weight, which deepens the option-1 sparsening. This is the reason for rank 2.
5. **Test 7 and guards.**
   - Weights at cap: about 108 synapses per true pair at W_eq (2.46 w0, under a 3 x cap), times about 50 pairs a
     world, is about 5,400 of 219,620 = 2.5%. That is under test 7's 20%.
   - Per-cue floor: the margin is 7 cells on day 38. BTSP adds place-cue firing only in ensemble cells (+12 cells on
     a true place's cue), so it helps the floor slightly. Sum compensation (about 3% on other inputs of those cells)
     and set 4 take it back.
   - Silent tail: unchanged (it is in low-r0 cells outside ensembles).
   - CA3 above 100 Hz: under 1% unless the route loop runs away.

### 3.7 What must be declared, built and checked (option 2, staged)
1. **The route.** The route deviation (readout plan section 9 draft) is owner-held. It is needed in every path to
   readable recall. Declare it with its build checks (a) to (d), including the loop and after-discharge checks.
2. **A planted reach check** (a declared, report-only D10 extension on the route version; it licenses nothing):
   - S1-only plants at 1.46, 1.61, 2.02 and 2.41 w0 with S3 at w0; 3 rounds per seed, seeds 101 to 105;
   - outcome: the route hit per level against the predictions of section 3.4 (0.50, 0.80, 1.00 and 1.00 per round
     mean).
   - This settles, before any BTSP code exists, whether a BTSP-sized association is readable and whether set 3
     matters.
3. **BTSP deviation** (new version; a switch whose default reproduces 80c1c1fa):
   - the plateau rule (theta_p, the CA3i gate, 300 ms, the refractory period), ET per pre cell, IS per post cell,
     equation 1 with the Milstein means, the cap 3 x w0 on set 1, and the ET reset at lived gaps;
   - credit to Milstein 2021 and Bittner 2017; sets 1 and 3 only.
   - Build checks: a 2-cell harness (one plateau gives 1 + (W_eq - 1) x 0.949 within 1%); the plateau count per cell
     per event and per CA3 cell per day recorded; plasticity-off identical to the route version's control; probe
     hashes unchanged.
4. **Smoke and stability:**
   - a 4-day smoke on 2 fresh seeds (test 7 rates, CA3i at most 60 Hz, set 4 at a bound at most 25%);
   - a 48-day world-1 decision run under D13 item 4 plus G2's 1% item;
   - report-only per day: the set-4 input on plateaued cells and their own-place cue response (the erosion check of
     3.6.1).
5. **D10 on the combined version, seeds 101 to 110, all arms.** Arm A licenses tests 1 and 1b (D11).
6. **Lived wave** on the A0 worlds 12, 14, 18, 19 and 22, seeds 101 to 105. Fresh plasticity-off controls are needed:
   the route changes the plasticity-off circuit, so the A0b controls cannot be reused.
7. **Outcomes, declared up front:**
   - primary A0-1a, with A0-1b, A0-1c, A0-1d and L0 as frozen;
   - report-only: D12's summed-spike T in absolute spikes/s against 110/s, A3 with its interval (the option-1
     trigger), route-neighbour and similar-pair false recall, and the per-age erosion.
   - Predictions written before the run (ESTIMATES): reach check as in step 2; A0-1a hit 0.4 to 0.85, P(pass) 0.2
     to 0.35; false recall 0.03 to 0.12.

### 3.8 Cost (measured speeds: PC 0.485 wall s per simulated s (D13); cloud 0.61; route about +6% synapses and BTSP about +3 to 5% (ESTIMATES), so x 1.06 to 1.1)
| Step | Arithmetic | Time | Money |
|---|---|---|---|
| Route build checks, 2 lived days | about 220 sim s x 0.485 x 1.06 | about 2 min PC | 0 |
| Reach check, 5 seeds | per seed 540 s lived + 12 states x (68.5 + 10) s = 1,482 s; x 5 = 7,410 x 0.485 x 1.06 | 3,810 s = 64 min PC (32 min on 2 processes) | 0 |
| BTSP smoke, 4 days x 2 seeds | 2 x 400 x 0.485 x 1.1 | about 7 min PC | 0 |
| 48-day decision run | 7,142 sim s (D13 measured) x 0.485 x 1.1 | about 64 min PC | 0 |
| D10, seeds 101 to 110 | 10 x 1,566 = 15,660 sim s x 0.485 x 1.1 | 2.3 h PC (1.2 h on 2 processes); or neura-1 about 0.7 h with setup | 0 PC; 0.17 EUR cloud |
| Lived wave | 25 x 1,193 + 25 x 632.5 = 45,638 sim s x 0.61 x 1.1 = 30,623 process s / 15 x 1.068 = 2,180 s, + 24 min setup | about 1.0 h neura-1 | 0.25 EUR |
| **Total** | | about 4.5 h PC (one process) + 1.0 to 1.7 h neura-1 | **0.25 to 0.42 EUR** |

PC rules for every PC step: one or two processes at Below Normal, AION2 not running, Unreal closed. Peak RAM under
0.7 GB per process (D13 349 MB measured).

## 4. Ranking by time to readable recall

| Rank | Path | Reaches the 110/s turn-on by arithmetic? | Main blocker | Compute to the first scoreable answer |
|---|---|---|---|---|
| 1 | Held route, then the reach check, then BTSP on set 1 (cap 3 x w0, event-gated plateaus) | yes at cap 3 (170 to 236/s for all 12 cells; P(k >= 8) 0.93 at p 0.8); no at cap 2 (82 to 106/s) | set-4 erosion; loop stability; similar-pair and route-neighbour false recall; the plateau-rate departure | about 4.5 h PC + about 1 h cloud, 0.25 to 0.42 EUR |
| 2 | Rank 1 plus an option-1 change | as rank 1 | only if the raised cap makes A3 worse; changes the pair-rule core | + about 1.1 h PC, + 0.15 EUR |
| 3 | Option 1 alone | no: about 8 to 12/s, 9 to 16 times short | size, not sign | about 1.1 h PC, 0.15 EUR, and never readable |

Reasons for the order:
- Only BTSP changes the per-pair weight change by the factor needed (one plateau gives +1.4 w0 at cap 3, against
  pair STDP's about 0.3% of the room).
- The reach check costs about 1 PC hour and answers the go or no-go question before any BTSP build.
- Option 1 is the cheapest step but does not move toward readability. Its value is fidelity, and the A3 interval
  says whether it is even needed.
- **First steps are the same either way:** the owner un-holds the route, and the reach check runs on it.

## 5. If the owner does not accept the departures: what readable recall then requires
- **What blocks it with biological values.** Cap 2 x w0, a few % of cells plateauing per experience, BTSP at the
  recurrent synapses, and own set points frozen on days 1 and 2 give about 11 to 41/s (section 3.4, rows 1 and 2).
  The downscale bounds the CA3 association: K = 80 recurrents, 7 place-assembly inputs per ensemble cell, 1.2
  ensemble inputs per target. Neither option reaches readable recall at D4b/D13 size.
- **The biological route to recall** is a few BTSP-seeded cells plus recurrent completion of the rest of the
  assembly (Li 2024: BTSP at recurrents produces attractors). Completion is absent here (8b drop 0.004).
- **The S10c step is what would then be required:**
  - CA3 x 10: 120-cell ensembles, K = 800, 61 place-assembly inputs per ensemble cell, recurrent SNR 8.2;
  - set-3 BTSP at cap 2 then adds about 61 x 0.0087 x 1 x 5 = 2.65 mV per ensemble cell before compensation,
    about 5.3 mV at cap 3. That is comparable to the set-1 effect now, at the synapse biology names;
  - plus BTSP, the route re-derived for a 120-cell register, and a physiology re-tune.
  - Cost (learning plan section 4): a 48-day run 3.1 to 17.1 h (0.76 to 4.19 EUR); a 60-run wave 2.3 to 21.5 h
    (0.56 to 5.26 EUR); RAM 2.2 to 3.7 GB per process; a test 9 breach and a cell-limit amendment (about 12,600
    cells).
  - First a 1-day timing pilot (about 96 simulated s) measures the real factor.

## 6. Confirmed, inferred, estimated
- **Confirmed (SHOWN or verified):**
  - D10 plant ensemble spikes per round;
  - the A0c and control truth-free ensemble spike distributions;
  - the L0_s1 numbers and the A3 interval;
  - the circuit constants (set-1 cap 2 x w0, 9 EC(P) inputs per ensemble cell, set 3 at 1 to 2 mV with p 0.10,
    sum conservation, decay tau 6 days, xpre and ypost carried across windows);
  - the Bittner 2017 and Milstein 2021 values (full text), the Li 2024 abstract, and the preprint's CA3 details.
- **Inferred:**
  - the excitatory cause of the D13 sparsening;
  - the event pathway as the plateau trigger in CA3;
  - the reading of the ensemble as the recruited cells;
  - the set-4 erosion mechanism.
- **Estimated:**
  - every rate between the two measured anchors;
  - the route table (Siegert, from the readout plan);
  - the Milstein W_eq with saturated ET and my normalisation;
  - the erosion size, the false-recall sizes, all probabilities, and the cost multipliers for the route and BTSP.
- **Not verified:** a per-event plateau rate; the CA3 plateau trigger; neuromodulatory gating; whether the Cell
  version keeps the preprint's numbers.

## 7. What was done right
- A0c reported the A3 interval honestly, not just its sign. The lesion states (L0_s1 against L0_s2 and L0_s3) gave a
  truth-free dissection of where the sparsening lives.
- D10 recorded the planted ensemble spikes per cue. That number is what corrects the 4.7 Hz premise.
- The route stays held rather than tuned to see a trace that is far below any biological detection level.

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7._
