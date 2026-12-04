# Learning side first: why D4b learning sparsens the code, one combined stability design, and the CA3 scale question

Neuro-auditor, 2026-10-31. Plan only. Read only, except this file. No run, no code edit, no git command that changes
state. Neither world-1 sealed recall file was opened (results/a0b/sealed/ and the attempt-1 sealed file were not
touched). The D10 run now on the PC was not touched, and results/positive_control/ and results/positive_control_logs/
were not read. No email, key or personal data was sent to any service; no web call was made. No published code was
read or copied for this plan: the rules below are reimplemented from the papers' equations as already transcribed in
audits/2026-10-31_stable_online_learning_code.md, with credit (no GPL code from pub2015orchestrated or Auryn, nothing
from the unlicensed ModelDB 257609).

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7._

Inputs: audits/2026-10-31_stable_online_learning_code.md; D:/PP/cell-place-memory/audits/2026-10-31_d4b_zero_weight_check.md;
audits/2026-10-31_readout_fix_plan_and_trace_measure.md; audits/2026-10-31_a0b_silent_readout_diagnosis.md;
audits/2026-10-31_a0b_results_review.md; audits/2026-10-30_d4b_design.md; DEVIATIONS.md (D2, D4, D4b, D5, D5a, D5v, D6 to
D12); TUNING_LOG.md; TESTS_DECLARED.md; cpm/circuit.py; cpm/run.py; vendor/ca3net (sizes as recorded in D5 and D5a).

New read-only arithmetic on existing run files, no truth label joined to any probe (scripts in the session scratchpad,
not in results/):
- d4b_days.py: the daily records, theta_day38 and theta_final of D4b's 48-day run
  (D:/PP/cell-place-memory/results/pipeline_check/w1_s101_main_d4b.json);
- a0b_dissect.py: in the 25 main, 25 plasticity-off and 5 evoff1 (8c) A0b files of worlds 12, 14, 18, 19, 22
  (D:/PP/cell-place-memory/results/a0b_cloud/results/a0b/, not sealed/): CA3 activity on the 24 place cues in every
  lesion state, split into ensemble cells and other cells, theta at the freeze, daily rates;
- scale_calc.py: synapse counts, convergence, drive, cost and memory arithmetic.

Marks: SHOWN (read from run files or code), INFERRED (my reasoning from shown data), ESTIMATE (my arithmetic), NOT
VERIFIED (a source cited from memory in this session; to be checked before any declaration).

## Verdict in short

- **Mechanism (SHOWN by lesion dissection, no truth used).** The main runs' deficit against the control has two
  separable parts.
  - **Global part, carried by the learned set-1 weights.** Resetting set 1 alone raises CA3 per-cue activity from
    7.6% to 12.7%; resetting set 2 or set 3 changes nothing. With learned weights and theta at 0 (L1), ensemble cells
    and other cells are active about equally (5.8% and 6.3%), against 10.6% and 10.7% in the control.
  - **Ensemble-specific part, carried by the excitability rule theta.** At the day-5 freeze, ensemble cells have
    theta -0.71 mV and 9.4% of them sit at -5 mV. Other cells have +2.16 mV, with 1.8% at -5 mV. In the intact state,
    ensemble cells are half as active as others (4.0% against 8.2%); with weights reset and theta kept (L0), a third as
    active (4.2% against 13.9%). The 8c runs (set-2 plasticity off) show the same theta pattern. So the cause is the
    fixed event drive acting through theta, not set-2 learning.
  - **Why this happens (INFERRED).** Ensemble cells fire about 13 Hz during their group's event visits. The D4b rule
    counts every visit bin against one common set point (0.10), so their pbar runs above it and theta pushes them
    down. That lowers exactly their near-threshold place responses. It is the D4 "two input regimes under one gain"
    problem, back at the level of single cells.
- **Why it sparsens over days (SHOWN trajectory, INFERRED cause).**
  - Hebbian set-1 learning under sum conservation concentrates weight: mean CA3 rate goes 0.48 to 0.70 Hz while
    participation stays flat or falls.
  - The winners drive the feedback-only interneurons up: CA3i 8.9 to 18 to 19 Hz. The extra shared inhibition is
    0.72 mV per Hz of CA3i, about +6 to +7.6 mV by days 8 to 20.
  - That is more than the theta bound of 5 mV, so 34 to 44% of cells end up at +5 mV.
  - The code settles on a plateau by about day 14, it does not keep collapsing. On that plateau the weakest place cues
    sit at the 5% floor (4.4 to 5.1% on days 38 to 48).
  - Weights near 0 recover (zero-weight check), so dead synapses are not the cause.
- **Design chosen: per-cell Vogels iSTDP at CA3i to CA3 with each cell's own set point, replacing theta.**
  - Values: eta 0.0616 mV per unit trace (2.05% of the 3.0 mV start, as LKD's 1/48.7); tau 20 ms (D4b's existing
    traces); target r0_i = cell i's own mean rate over lived days 1 and 2; bounds [0, 15 mV] (Vogels floor 0; ceiling
    5 x start, LKD's 243/48.7).
  - D4b's excitatory rule and sum conservation stay unchanged. The sum conservation is the heterosynaptic term (LKD's
    normalisation, Zenke's beta role). No new heterosynaptic term.
  - **No nonzero excitatory floor:** weights recover, and a floor would cut the learned contrast that carries
    selectivity.
  - **Zenke's delta is rejected by arithmetic.** In D4b's nearly balanced pair rule, a delta small enough to keep the
    code sparse is inert (6.3e-5 mV per spike). One big enough to matter puts the low fixed point at about 5 to 7 Hz,
    which ends sparseness. Even with Zenke's triplet LTP, lived-time decay limits delta's lift to 1.7 to 3.4 mV,
    against the 3.9 to 7.6 mV needed.
  - **iSTDP with one common r0 (LKD as published) is rejected** because a common per-cell target is the shown cause of
    the ensemble penalty.
- **Predictions, declared before any run.**
  - Test 7 rates within limits; CA3i 7 to 12 Hz.
  - Per-cue CA3 mean 7 to 9%, minimum 5.0 to 6.5% (a knife edge: P(all day-38 cues >= 5%) about 0.6).
  - Ensemble-to-other participation ratio 0.85 to 1.0 (D4b 0.49).
  - Main never-true 0.8 to 1.1 cells and main true pairs (0 to 2 days) 1.1 to 1.6, against control never-true 1.28:
    the sign of main true minus control never-true is uncertain.
  - Selectivity margin 0.6 to 0.85.
- **It cannot fix:**
  - the silent readouts (the route is held);
  - the size of the association: about 0.3 cells of 12, and even all-cap learning drives an ensemble to only about
    4.7 Hz per cell, against about 9 Hz for the held route's turn-on;
  - completion through K = 80 recurrents;
  - DG's zero per-cue margin.
- **Scale: not now.**
  - At 8,000 CA3 cells a 1.5% ensemble is 120 cells and each CA1 cell gets 12 ensemble inputs instead of 1.2 (P(0)
    0.28 to 3e-6). The current 9 mV happens to be the biological-equivalent weight at K = 800 (9.3 to 20.3 mV).
  - With the weight compensation needed to keep D4b's tuned E/I balance (w x 1/10), every mean drive is unchanged
    (0.70 mV per CA1 cell at 13 Hz), and so is every mean-field learning effect (theta penalty, shared inhibition).
  - Without compensation the place-cue CA3 drive onto CA1 rises from about 2.4 to 24 mV: a new regime and a full
    re-tune.
  - What scale does buy: the per-cue sampling SD drops from 0.9 to 0.29 points (the per-cue 5% knife edge), and the
    recurrent association SNR rises from 2.6 to 8.2 (completion, tests 2 and 4). That is the case for scale later,
    with its own deviation.
- **Cost on neura-1** (0.2452 EUR/h; synapse-scaled planning numbers, cell-scaled lower bounds in brackets):

| Scale | Synapses | 48-day seed-1 run | 60-run A0 wave | RAM per process |
|---|---|---|---|---|
| D4b (800 CA3) | 0.84 M | 1.11 h, 0.27 EUR (PC measured 0.93 h, free) | 0.65 h on 15 workers, 0.16 EUR (session measured 1.02 h, 0.25 EUR) | 0.28 to 0.31 GB measured |
| S10c, CA3 region x10 (8,000 + 1,000 CA3i) | 13.0 M | 17.1 h, 4.19 EUR [3.1 h, 0.76] | 12.5 to 21.5 h on 12 to 7 workers, 3.07 to 5.26 EUR [2.3 to 3.9 h] | 2.2 to 3.7 GB |
| S10a, all x10, EC kept | 27.6 M | 36.3 h, 8.90 EUR [7.8 h, 1.92] | 35.5 to 79.8 h on 9 to 4 workers, 8.70 to 19.57 EUR | 3.3 to 7.0 GB |
| S10e, all x10 incl. EC | 84.0 M | 110.4 h, 27.07 EUR [10.7 h, 2.62] | 108 to 486 h on 9 to 2 workers (RAM allows 1 to 3) | 8.5 to 19.8 GB |

## 1. Why D4b learning puts main true pairs below the control's never-true pairs

### 1.1 Dissection by lesion state (SHOWN; A0b, 25 main and 25 control runs, day-5 freeze, mean over the 24 place cues)

| State | CA3 active per cue | Ensemble cells active per group (of 12) | Other cells active | Ensemble cells active | Ensemble / other |
|---|---|---|---|---|---|
| Control (w0, theta 0) | 10.69% | 1.279 | 10.70% | 10.60% | 0.99 |
| Main intact | 7.63% | 0.479 | 8.16% | 4.04% | 0.49 |
| L1: theta set to 0, weights kept | 6.23% | 0.705 | 6.29% | 5.84% | 0.93 |
| L0: weights reset to w0, theta kept | 12.67% | 0.491 | 13.93% | 4.20% | 0.30 |
| L0_s1: set 1 reset only | 12.72% | 0.473 | 14.01% | 4.06% | 0.29 |
| L0_s2: set 2 reset only | 7.57% | 0.479 | 8.09% | 4.04% | 0.50 |
| L0_s3: set 3 reset only | 7.59% | 0.484 | 8.11% | 4.08% | 0.50 |
| 8c (set-2 plasticity off from day 1), 5 runs | 7.50% | 0.496 | 7.98% | 4.21% | 0.53 |

Theta at the freeze (SHOWN; theta_final):

| | Ensemble cells mean | Other cells mean | Ensemble at -5 | Other at -5 | Ensemble at +5 | Other at +5 |
|---|---|---|---|---|---|---|
| Main (25) | -0.71 mV | +2.16 mV | 9.4% | 1.8% | 0.0% | 1.6% |
| 8c (5) | -0.75 mV | +2.20 mV | 12.6% | 1.8% | 0.0% | 1.5% |
| Day 38 of the 48-day D4b run (world 1) | +1.26 mV | +1.69 mV (all cells) | 13.6% | 7.5% (all) | 32.0% | 36.6% (all) |

On event cues the cue's own ensemble fires 10.05 of 12 cells in main runs, 11.44 in controls and 9.29 in 8c runs
(SHOWN): the same direction.

What this shows:
- The global loss is in set 1 (EC to CA3). Resetting set 1 restores per-cue activity above the control's level (12.7%,
  because theta stays positive for most cells); resetting set 2 or 3 does nothing.
- Learned weights lower ensemble cells and other cells alike (L1 ratio 0.93).
- The ensemble-specific loss is theta: ensemble cells are pushed down while others are pushed up. With theta removed
  (L1) the ensemble/other ratio returns to 0.93. With weights removed and theta kept (L0) it falls to 0.30.
- 8c rules out set-2 learning as the cause: the fixed event drive alone produces the theta gap.
- The ensemble loss is not additive. Intact (0.48) is about the theta-only value (0.49), because in L0 the other cells
  fire much more and their feedback inhibition lands on the ensemble cells too.

Decomposition of 1.28 to 0.48 cells (ratio 0.375), from the table (ESTIMATE): learned weights at theta 0 take it to
0.71 (x 0.55); theta then takes it to 0.48 (x 0.68).

### 1.2 Why theta penalises ensemble cells (INFERRED, with arithmetic)

- **The rule.** The D4b rule (cpm/run.py lines 108 to 111; circuit.py lines 221 to 231) counts every whole 300 ms
  visit bin, event visits included, against one common set point of 0.10.
- **Ensemble cells sit above it.** During their group's event visits they fire about 13 Hz (diagnosis section 1:
  15 inputs x 35 Hz x 4.5 mV x 5 ms), so they hold at least one spike in nearly every bin of those visits.
- **Size of the excess.** The theta difference at day 5 is -0.71 - 2.16 = -2.87 mV over 5 daily updates. At a gain
  of 10 mV per unit error, that is a mean pbar excess of about 0.057 for ensemble cells (ESTIMATE). That fits an event
  presence in about 6% of each group's visit bins.
- **What the push-down costs.** The resting shift falls on all of the cell's inputs, but it removes near-threshold
  responses (place cues) far more than strongly suprathreshold ones (events at 40 Hz drive). This is why the
  ensemble's place response drops by half while its event response drops only from 11.4 to 10.1 cells.
- **Consequence.** Any per-cell rate rule with one common target, whatever it measures (bins, spikes, or
  inhibition-coincident spikes as in Vogels iSTDP), sees the event-driven firing and pushes these cells down.

### 1.3 Why the code sparsens over days (SHOWN trajectory from the D4b 48-day run; cause INFERRED)

| Day | CA3 Hz | CA3i Hz | Bin fraction mean | CA3 silent in every bin | Theta mean | At +5 | At -5 | Smallest plastic w |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.48 | 8.9 | 0.078 | 7.1% | 0.24 | 0% | 0% | 0.128 |
| 5 | 0.63 | 14.5 | 0.061 | 16.9% | 1.67 | 1.3% | 2.3% | 0.0046 |
| 8 | 0.69 | 17.2 | 0.075 | 15.4% | 2.21 | 34.4% | 4.5% | 0.012 |
| 16 | 0.71 | 18.1 | 0.077 | 19.5% | 2.24 | 43.5% | 6.1% | 0.011 |
| 20 | 0.74 | 19.4 | 0.077 | 20.3% | 2.13 | 41.9% | 5.9% | 0.0049 |
| 38 | 0.70 | 17.7 | 0.076 | 15.1% | 1.69 | 36.5% | 7.4% | 0.0063 |
| 48 | 0.67 | 16.7 | 0.085 | 23.1% | 1.60 | 33.3% | 6.4% | 0.041 |

A0b's 25 main runs show the same start (days 1 to 5: CA3 0.47 to 0.61 Hz, CA3i 9.2 to 14.1 Hz, silent 13.5% to 17.4%)
against the control's 0.42 to 0.46 Hz, 7.9 to 8.7 Hz and 5.6 to 8.7%.

The chain (INFERRED; every link has a shown number):
1. **Set-1 STDP concentrates weight.** Under each cell's fixed input sum, STDP moves weight onto the EC inputs active
   when the cell fired. The cell becomes more selective: in world 1 the selectivity margin went 0.50 to 0.84, and the
   set-1 reset returned it to 0.49 (TUNING_LOG). Test 4's learned gain went 0.26 to 0.55. So the sparsening is the
   other face of the learned place code, both carried by set 1.
2. **Winners fire more.** The mean rate rises 46% (0.48 to 0.70 Hz) while the bin fraction stays at 0.06 to 0.085, so
   firing concentrates in fewer cells.
3. **Feedback inhibition rises for every cell.**
   - Mean inhibition on a CA3 cell is 30 inputs x 3.0 mV x 8 ms x r = 0.72 mV per Hz of CA3i (ESTIMATE).
   - Control 8.7 Hz gives 6.3 mV. Main day 5 at 14.1 Hz gives 10.2 mV (+3.9). Day 20 at 19.4 Hz gives 14.0 mV (+7.6
     against the control level).
   - The CA3i to CA3 weight is fixed and not selective, so cells whose inputs did not concentrate lose drive against a
     rising shared threshold.
4. **Theta cannot catch up.** It rises for the losers at most 1.5 mV a day up to +5 mV. +5 is less than the +6 to +7.6
   mV of extra inhibition, so 34 to 44% of cells reach the bound by days 8 to 16 (D4b's STOP, 43.9% on day 38). The
   population bin fraction never reaches the 0.10 set point (0.06 to 0.085 on all 48 days), so the rule is never
   satisfied on average and theta's mean climbs.
5. **A plateau, not a collapse.** Lived-time decay (tau 6 days) and the per-synapse cap (2 x w0) bound the
   concentration, so rates and CA3i level off by about day 14. The per-cue minimum then sits at the 5% floor (4.875%
   on day 38; 4.4 to 5.1% on days 39 to 48).
6. **Synapses at 0 are not the cause.** w_min touches about 0 on 7 days and is back to at least 0.035 the next day
   (zero-weight check). Fewer than 0.008% of plastic weights reach the cap on any day.

This is the failure shape that Litwin-Kumar and Doiron's iSTDP ablation shows (winner-take-all through shared
inhibition, Fig 3). It also resembles Zenke's delta ablation (about one third of cells quiescent, Supp Fig 5b). D4b's
own design warned of it (d4b_design section 4: "the fall comes from awake learning").

## 2. One combined learning-side design

### 2.1 Candidates weighed against the evidence

| Element | Evidence for | Evidence against (data and arithmetic here) | Decision |
|---|---|---|---|
| Nonzero excitatory floor (LKD: 0.65 x start) | LKD uses bounds in every working run; it blocks "driven to 0, stays 0" | That path is not active in D4b: weights at about 0 recover within a day (zero-weight check; recovery through additive STDP and decay toward w0). A floor at 0.65 x w0 cuts D4b's depression range by 65%, and the learned contrast it would cut is what carries selectivity (0.50 to 0.84) and test 4's gain. Silent synapses (weight 0) are real in hippocampus (NOT VERIFIED here: Isaac 1995, Liao 1995) | **Not adopted.** Floor stays 0. Add a report-only per-day histogram per set (20 bins) and the count below 0.05 x w0, so a pile at 0 would show |
| Zenke's delta, D4b's pair rule unchanged | The one ablation with the same shape (Supp Fig 5b) | Section 2.2: in D4b's pair rule the low fixed point is r* = delta / ((a_minus - a_plus) x wcap x tau). Net uncorrelated LTD is only 0.001, so delta 6.3e-5 mV is inert, and Zenke's relative size (2e-4 x w0) puts r* at about 5 Hz: about 78% bin participation, sparseness lost | **Rejected by arithmetic** |
| Zenke's delta with Zenke's triplet LTP (his rule core) | Zenke: components work together; triplet LTP makes the low fixed point stable and sparse | Under lived-time compression a place is presented about 3 to 6 simulated s per lived day, and decay is 6 lived days, so the steady lift is 1.7 to 3.4 mV of drive, against 3.9 to 7.6 mV needed. It also replaces D4b's pair LTP, which would change every learned effect (place code, association, completion) at once | **Not adopted** (too weak for the cause; too large a change) |
| Zenke's heterosynaptic term beta | Necessary in Zenke (beta 0: runaway) | D4b already has sum conservation, which plays that role (LKD normalisation; owner 2026-10-29: part of the plasticity rule). No runaway in 48 days. The design adds no excitatory load | **No new term.** Sum conservation unchanged |
| Vogels iSTDP at CA3i to CA3, one common r0 (LKD as published) | LKD Fig 3: necessary against winner-take-all. It acts on the shown cause (shared inhibition) and has room: inhibition can fall from 10 to 14 mV to 0 (theta: 5 mV) | A common per-cell target is the shown cause of the ensemble penalty (1.1, 1.2). Spike-counting is stronger than theta's saturating bin count, so the penalty would be predicted to be at least as large (ensemble/other <= 0.5). That keeps main true pairs below control | **Rejected** for the owner's target |
| **Vogels iSTDP at CA3i to CA3, each cell's own set point** | Keeps LKD's remedy for shared inhibition. Removes the common target. Biology: firing-rate homeostasis returns individual neurons to their own baseline rates (Hengen et al. 2016, PMID 26997481; the "own baseline" claim is NOT VERIFIED in this session and must be checked before declaration). CA3 rates are skewed, so a common target is unbiological (NOT VERIFIED here: Mizuseki and Buzsaki 2013) | New plastic set outside section 7's three learning sets (needs the deviation to treat it as the homeostasis rule). The baseline is taken after 2 days that already include learning. A group rare on days 1 and 2 but frequent later is still penalised | **Adopted**, replacing the D4b theta rule (D4's "one CA3 homeostasis rule" kept: still one rule) |

### 2.2 The delta arithmetic (why it is rejected), in D4b units

D4b pair rule (circuit.py lines 351 to 362):
- at a pre spike: w -= a_minus x wcap x y_post;
- at a post spike: w += a_plus x wcap x x_pre;
- traces increment by 1 and decay with tau 20 ms.

For independent Poisson firing the drift is wcap x tau x r_pre x r_post x (a_plus - a_minus) = -0.001 x wcap x tau x
r_pre x r_post. Adding delta per pre spike gives a fixed point r_post* = delta / (0.001 x wcap x tau).

- **Zenke's own value re-derived.** His delta equals B x tau x r* with B 1e-3, tau 20 ms and r* 1 Hz, which gives
  2e-5, exactly the published value. This holds because his LTP is triplet, negligible at low rates.
- **D4b with an r* of 0.351 Hz** (the rate giving at least one spike in 10% of 300 ms bins, D4's declared target):
  - net-coefficient form: delta_1 = 0.001 x 9 x 0.02 x 0.351 = 6.3e-5 mV per spike;
  - lift for a silent cell: 6.3e-5 x 40 Hz x 3 s = 7.6e-3 mV per lived day per active synapse, against a decay pull
    of 17% of the deviation per day. Inert.
- **Zenke-sized delta** (a_minus form, 0.021 x 9 x 0.02 x 0.351 = 1.33e-3 mV; relative 2.95e-4 per spike, Zenke's
  being 2e-4):
  - the true D4b fixed point is 1.33e-3 / 1.8e-4 = 7.4 Hz;
  - bin participation would be 1 - exp(-0.3 x 7.4) = 89%, far above test 7's 30%.
- **With triplet LTP** (where the a_minus form is right):
  - the steady lift under decay is drift x tau_forget = (1.33e-3 x 40 Hz x 3 to 6 s) x 6 days = 0.96 to 1.9 mV per
    active synapse;
  - with 9 active inputs at 40 Hz x 5 ms, that is 1.7 to 3.4 mV of drive, against 3.9 mV (day 5) to 7.6 mV (day 20)
    of extra inhibition. Too weak.

### 2.3 The chosen design and every value

Rule (Vogels, Sprekeler, Zenke, Clopath, Gerstner 2011, Science 334:1569, PMID 22075724; as used at I to E by
Litwin-Kumar and Doiron 2014, Nat Commun 5:5319, PMID 25395015), reimplemented from the equations, for each CA3i to CA3
synapse j to i:
- at a CA3i spike: w += eta x (y_i - alpha_i);
- at a CA3 spike: w += eta x x_j;
- clipped to [w_min_I, w_max_I], with alpha_i = 2 x r0_i x tau_y.

| Value | D4b units | Derivation and source |
|---|---|---|
| tau_y | 20 ms | Vogels 2011 and LKD Table 4 (20 ms). D4b's traces xpre and ypost already decay with tau_plus = tau_minus = 20 ms, so no new state is needed |
| eta | 0.0616 mV per unit trace | LKD: eta 1 pA on a start of 48.7 pA = 2.05% per unit trace (D5v: 1.5%). 2.05% x the D4b start of 3.0 mV |
| r0_i | cell i's own mean rate over all plastic simulated time of lived days 1 and 2 (visits, D3 slots, rehearsal, sleep; sleep at the plasticity gain of 0.5), frozen from then on | Own set point (Hengen 2016, to verify). Two days because D4 used a 2-day mean, and so that most event groups have occurred at least once. A cell silent on days 1 and 2 has r0_i = 0 and stays a silent cell (Thompson and Best 1989, PMID 2746333, as cited in D4b) |
| Rule active | from lived day 3 | Days 1 and 2 measure the baseline. Day 1 is then bit-identical to D4b's day 1 (a build check) |
| w_min_I | 0 | Vogels/D5v clip at 0. Losers need inhibition below the start: they must lose 3.9 to 7.6 mV of the 10 to 14 mV they get, a factor of 0.46 to 0.63 of start (ESTIMATE). LKD's floor (= start) cannot give that |
| w_max_I | 15 mV | 5 x start, LKD's ratio 243/48.7 |
| Speed | ESTIMATE: drift per synapse 2 x eta x r_I x tau x (r - r0) = 0.0246 mV/s per Hz of error at r_I 10 Hz; about 85 effective plastic s per lived day, so 2.1 mV per synapse per day per Hz; on the cell, 30 x 2.1 x 10 Hz x 8 ms = 5.0 mV of inhibition per day per Hz of rate error | A loser 0.3 Hz below baseline regains about 1.5 mV a day, so it recovers within 2 to 4 lived days (homeostatic recovery in vivo takes days, Hengen 2013 and 2016). Fast relative to STDP's net drift, as LKD's Discussion requires |
| Sleep, probes, control | gain x 0.5 in sleep like the other sets; off in probes and in the plasticity-off control | So the plasticity-off control is unchanged: the 25 A0b control files can serve as controls after a determinism check |
| Lived-time decay | none on these weights | D5v precedent. Decay would undo the homeostasis between visits |
| Theta (D4/D4b) | retired: theta fixed at 0 | Its common set point is the shown ensemble penalty, and its bound is the shown D4b failure. iSTDP becomes the one CA3 rate rule |
| Excitatory rule | unchanged: pair STDP a_plus 0.020, a_minus 0.021, tau 20 ms, cap 2 x w0, floor 0, sum conservation (scale_rate 0.5 after every window), decay tau 6 lived days | Keeps every A0b-known learned effect, so the comparison with A0b isolates the rate rule |
| Lesions | L0 keeps the iSTDP weights (as it kept theta); L1 becomes "reset CA3i to CA3 to 3.0 mV" | The homeostatic state is not the memory. L1 then tests that claim |
| Interneurons | CA3i unchanged: feedback-driven at -65 mV (D4b); no new interneuron group | Owner rule (b), 2026-10-31 |

Biological checks (INFERRED):
- Basket-to-pyramidal plasticity in hippocampus has weak direct evidence (TUNING_LOG F7: Udakis 2020 found PV iLTD in
  CA1). The rule stands for homeostatic regulation of inhibition onto each cell, not for a specific measured synapse
  type. That is a declared modelling choice, as theta was.
- Own set points preserve the skew of CA3 rates (the day-2 distribution) instead of forcing one rate. LKD's network
  also ended with a distribution (1.7 Hz mean against a 3 Hz target, because of bounds).

### 2.4 Declared predictions (before any run; nothing is tuned in response)

| Measure | Where | D4b reference | Predicted | Failure means |
|---|---|---|---|---|
| Day 1 records | world 1, seed 101 | CA3 0.484 Hz, CA3i 8.945 Hz | identical (bit-exact) | harness fault |
| CA3 mean rate, days 3 to 48 | world 1, 48 days | 0.58 to 0.74 Hz | 0.40 to 0.60 Hz (within 20% of the days 1 to 2 mean) | report |
| CA3i | same | 13 to 19 Hz | 7 to 12 Hz | report; > 60 Hz is a test 7 failure |
| Test 7 frozen limits, days 1 to 48 | same | pass on days 1 to 38 | pass (rates far inside) | stop, report |
| CA3 per cue on the day-38 probes, every cue | same | mean 6.8%, min 4.875% | mean 7 to 9%, min 5.0 to 6.5%; P(all >= 5%) about 0.6, the knife edge of section 3.4 | decision fail, report |
| Per-cue minimum, days 39 to 48 (reported) | same | 4.4 to 5.1% | 5.0 to 6.5%, no downward trend after day 5 | report |
| CA3i to CA3 weights at 0 or at 15 mV, day 38 (replaces the theta bound STOP, same 25%) | same | (theta: 43.9% at bound) | under 5% | decision fail at > 25% |
| Excitatory weights at cap | same | <= 0.008% | <= 1% (test 7: <= 20%) | test 7 |
| Ensemble/other participation on the 24 daily guard cues (truth-free) | world 1 days 2 to 48; A0 worlds at day 5 | 0.49 (A0b day 5) | 0.85 to 1.0 | the mechanism claim fails; report |
| CA3 silent in every visit bin | world 1 | 15 to 40% | 8 to 15% | report |
| Ensemble cells active at true pairs aged 0 to 2 days (T02) and never-true (N), D12's measure | A0 worlds, day-5 freeze, 25 main runs against the 25 A0b controls | main N 0.44, T02 0.75; control N 1.28 | main N 0.8 to 1.1; T02 1.1 to 1.6; T02(main) - N(control) -0.2 to +0.3 (sign uncertain); T02 - N within main 0.2 to 0.5 | reported as found; nothing tuned |
| Selectivity margin (G2 item) | world 1 guard; A0 worlds | 0.84 (world 1 main) | 0.60 to 0.85, at least 0.30 | G2 |
| Test 4 learned gain (r trained - novel) | A0 worlds | 0.19 | 0.15 to 0.30 | report |

Arithmetic behind the T02 range (ESTIMATE):
- N = 12 x (ensemble/other ratio) x per-cue participation = 12 x 0.93 x 7 to 10% = 0.8 to 1.1.
- If A0b's within-main ratio holds (0.75 / 0.44 = 1.70): T02 = 1.3 to 1.9. If the A0b increment is additive (+0.31):
  T02 = 1.1 to 1.4.
- Main T02 above control N (1.28) needs a per-cue participation of at least about 7 to 8%. That is the predicted range,
  hence "uncertain".

### 2.5 What this design cannot fix

1. **The readouts.** Both are silent by design (diagnosis), the route is held, and D10 is the readout's own gate. No
   recall can be scored on this design until a readout passes D10 on it (D11).
2. **The size of the association.**
   - A0b's trace is about 0.3 of 12 ensemble cells, about 0.04% of CA3 (readout plan section 8).
   - The D4b ceiling: with every plastic weight at cap and theta +5, a place cue drove one ensemble to 28 spikes per
     500 ms, about 4.7 Hz per cell (diagnosis replay). The held route turns on at about 9 Hz per cell (110 spikes/s
     over 12 cells).
   - Per cell: 9 active EC inputs at the 9 mV cap give 16.2 mV of mean drive, against a 15 mV gap plus about 12 mV of
     cue-time inhibition (CA3i 16.6 Hz).
   - A rate rule can remove the penalties; it cannot raise this ceiling.
3. **Completion and test 2's event-to-place direction.** Both run through set 3 with K = 80 (1.2 inputs from a 12-cell
   ensemble per target). 8b showed the recurrents carry no completion (drop 0.004).
4. **The D2/D4 two-regime structure.** A group that is rare on days 1 and 2 and frequent later is still pushed down
   (its own set point is low). Reported per group.
5. **The per-cue floor's granularity.** One cell is 0.125% of CA3; the sampling SD of a per-cue fraction at 7% is 0.9
   points (section 3.4).
6. **DG's zero per-cue margin** (one cue at exactly 2.00%; pre-D4 tuning).
7. **Generality.** LKD and Zenke are cortex-style models; neither is shown for CA3 tissue.

## 3. Scale: the D4b CA3 (800) against a larger CA3 (8,000 as in ca3net)

### 3.1 Variants (ESTIMATE; synapse counts from default_params, p kept fixed)

| Variant | EC | DG / DGi | CA3 / CA3i | CA1 / CA1i | Ensemble | Cells | Synapses | Plastic |
|---|---|---|---|---|---|---|---|---|
| D4b | 1,284 | 1,600 / 80 | 800 / 100 | 400 / 50 | 12 | 4,494 | 843,492 | 219,620 |
| S10c: CA3 region x10 | 1,284 | 1,600 / 80 | 8,000 / 1,000 | 400 / 50 | 120 | 12,594 | 12,991,512 (x15.4) | 7,956,200 |
| S10a: all x10, EC kept (encoder frozen) | 1,284 | 16,000 / 800 | 8,000 / 1,000 | 4,000 / 500 | 120 | 31,764 | 27,622,920 (x32.7) | 7,956,200 |
| S10e: all x10, EC x10 (each encoder cell replicated) | 12,840 | 16,000 / 800 | 8,000 / 1,000 | 4,000 / 500 | 120 | 43,320 | 84,016,200 (x99.6) | 21,823,400 |

- CA3i kept at D4b's 1:8 ratio (ca3net's 150 basket cells are 1:53), feedback-driven by the D4b rule.
- Event groups kept at 20 cells.
- The CA3 to CA1 convergence depends only on CA3 size and p, so S10c already gives the full convergence effect. S10a
  and S10e add only DG and CA1 size.

### 3.2 Convergence, ensemble size and drive (ESTIMATE)

| | D4b (800) | 8,000, weight kept 9 mV | 8,000, weight compensated (0.9 mV) |
|---|---|---|---|
| One model CA3 cell stands for (one side / both sides) | 256 / 512 real cells | 25.6 / 51 | 25.6 / 51 |
| Ensemble at 1.5% | 12 cells | 120 | 120 |
| Ensemble inputs per CA1 cell (p 0.10) | 1.2 (CV 0.91; P(0) 0.28) | 12 (CV 0.29; P(0) 3e-6) | 12 |
| Full synchronous volley, peak per CA1 cell | 1.7 mV | 17.0 mV (above the 15 mV gap) | 1.7 mV |
| Mean drive at 13 Hz | 0.70 mV | 7.0 mV (the biological low end is 7.2 mV) | 0.70 mV |
| Biological-equivalent weight (10,883 to 23,914 Schaffer connections / K x 0.68 mV) | 92.5 to 203 mV at K 80 | 9.3 to 20.3 mV at K 800: the present 9 mV | |
| Whole-CA3 place-cue drive on a CA1 cell (K x 7.6% active x about 8.7 Hz x w x 5 ms) | about 2.4 mV | about 24 mV: CA1 saturates without new inhibition | about 2.4 mV |
| Place-assembly inputs per ensemble cell (set 3) | 6.1 +/- 2.3 | 61 +/- 7.4 | 61 +/- 7.4 |
| SNR of a cap-strength set-3 association against count noise | 2.6 | 8.2 | 8.2 |
| Sampling SD of a per-cue CA3 fraction at 7% | 0.90 points | 0.29 | 0.29 |

Sources and caveats:
- Bezaire and Soltesz 2013, Sayer 1990 and Sorra and Harris 1993 as verified in the readout plan.
- The 8.7 Hz in-cue rate is an ESTIMATE from A0b's 2.6 spikes per active ensemble cell per 300 ms.
- van Albada, Helias and Diesmann 2015 (PMID 26325661): weight scaling keeps mean activity only over a limited range.

### 3.3 Do the readout and the learning problems shrink with scale? (ESTIMATE)

- **The readout, mean drive.** Mean drive from a population fraction f is f x K x w x r.
  - Scaling CA3 by 10 with w x 1/10 (the only way to keep D4b's tuned E/I balance) leaves it unchanged: 0.70 mV per
    CA1 cell.
  - Keeping w = 9 mV gives the biological drive (7 mV), but also 10 times the whole place-cue drive (about 24 mV). That
    is a new balanced regime, with every inhibitory weight and rest level to re-tune on world 1 (TESTS_DECLARED
    section 3) and a new frozen parameter file. It is not a scale-up of D4b.
  - The readout plan's in-register route already gives the target cells the biological convergence at D4b size.
- **The readout, count noise.** Scale removes it: P(0) goes from 0.28 to 3e-6, and the per-target CV from 0.91 to
  0.29.
- **The learning, mean field.** Both shown mechanisms are mean-field, so scale-invariant:
  - the theta (or any common-target) ensemble penalty is per cell; every ensemble cell still gets 15 event inputs at
    4.5 mV;
  - winner-take-more through shared inhibition depends on K_I x w_I x r_I, kept constant under compensation. LKD saw
    winner-take-all at 4,000 E cells.
  - **Neither shrinks with scale.**
- **What scale does help.**
  - The per-cue 5% floor knife edge: sampling SD 0.9 to 0.29 points. The expected minimum over 24 cues moves from
    about mean - 1.8 to mean - 0.6 points, if the cue spread were sampling only. D4b's range (4.875% to 11.5%) shows
    real place differences as well.
  - The reliability of recurrent association and completion (SNR 2.6 to 8.2; tests 2, 4, 8b).
  - Recurrent in-degree: 80 now, 800 at 8,000, against about 12,000 recurrent collaterals per real CA3 cell (NOT
    VERIFIED here: Amaral et al. 1990; Treves and Rolls 1994). Capacity and completion grow with that number (Treves
    and Rolls, NOT VERIFIED here).
- **Recommendation.**
  - Fix the learning side at D4b size first. It costs under 1 EUR and runs mostly on the PC.
  - Declare scale (S10c) as its own later deviation, triggered by completion or readout reliability, not by the
    sparsening.
  - The last scale-up (D5, ca3net at 8,000) ran away with online STDP. Any scale-up brings a physiology re-tune
    (TUNING_LOG's D4b tuning took a day of runs).

### 3.4 What changes in the frozen tests and section 7 at 8,000 (each needs an owner-approved deviation like D5a)

- **Section 7 cell limit.** 2,000 to 6,000 now. D5a raised it to 12,000 for ca3net. S10c needs about 12,600 (or CA3i
  reduced to fit 12,000); S10a about 31,800; S10e about 43,300.
- **Test 9.** 2 h and 2 GB per 48-day run on one core.
  - Time: S10c needs 3.1 to 17.1 h on one cloud core, S10a 7.8 to 36.3 h. Fail, as D5a already foresaw.
  - RAM: S10c needs 2.2 to 3.7 GB, so it likely fails the 2 GB. S10a and S10e fail.
  - D5a's rule: a breach is reported as a test 9 failure unless the owner decides otherwise.
- **D2/D4 ensemble size.** EV_ENS 12 to 120 (still 1.5%). Set-2 count 1,620 to 16,200. The held route's register size
  is re-derived.
- **Weights.** A declared compensation rule (w x K_old / K_new per connection) or a new tuning round (TESTS_DECLARED
  section 3; world 1, days 1 to 38 only, new frozen file and hash).
- **Test 7 and the guards.** The fractions are unchanged: 5% of 8,000 is 400 cells, and A0b's 3% item is 240. G2's
  "1% of CA3 above 100 Hz" is 80 cells.
- **New version.** D10 and D11 apply: the new version needs its own D10 pass before any recall score.
- **Encoder (section 1.3, frozen).** It is untouched in S10c and S10a. S10e replicates EC cells, which changes the input
  layer but not the encoder code.
- **Build memory.** The current _connect draws a dense float64 matrix per block. At 8,000 CA3 cells that is 512 MB for
  CA3 to CA3 alone, and the sleep spike record is 80,000 steps x 8,000 = 640 MB per sleep. Both need chunking: a code
  change, behaviour-identical, checked by hash on D4b.

## 4. Cost on neura-1 (cpx62, 16 vCPU, 30 GB, 0.2452 EUR/h)

Inputs (measured):
- D4b on the cloud: 0.61 wall s per simulated s per process, with 15 concurrent workers.
- A0b's 60-run wave: 53,900 simulated s in about 39 min on 15 workers. The ideal is 53,900 x 0.61 / 15 = 2,192 s =
  36.5 min, so the tail factor is 1.068.
- The 48-day run is 6,542 simulated s.
- D4b peak RSS is 284 to 311 MB in main runs; 650 MB in one plasticity-off file (unexplained; kept as an upper note).

Scaling (instructed): wall s per simulated s = 0.61 x synapse ratio. The kernel also loops over every cell three
times per step and draws one normal per cell per step, so the true factor lies between the cell ratio (lower bound,
brackets) and the synapse ratio. A 1-day timing pilot (about 96 simulated s) must measure it before any committed run.

| Item | D4b | S10c (x15.40 syn, x2.80 cells) | S10a (x32.75, x7.07) | S10e (x99.61, x9.64) |
|---|---|---|---|---|
| Wall s per simulated s | 0.61 | 9.40 [1.71] | 19.98 [4.31] | 60.76 [5.88] |
| 48-day seed-1 run: 6,542 x rate | 3,991 s = 1.11 h | 61,464 s = 17.07 h [3.11 h] | 130,686 s = 36.30 h [7.84 h] | 397,487 s = 110.4 h [10.7 h] |
| EUR if the server runs for it alone (h x 0.2452) | 0.27 (PC: 3,345 s measured, 0 EUR) | 4.19 [0.76] | 8.90 [1.92] | 27.07 [2.62] |
| 60-run wave, process seconds: 53,900 x rate | 32,879 | 506,404 [92,140] | 1,076,731 [232,392] | 3,274,920 [316,938] |
| RAM per process (lower: arrays 70 B/syn + 0.12 GB + densest build draw + sleep record; upper: measured 226 B/syn) | 0.26 to 0.37 GB (measured 0.28 to 0.31) | 2.25 to 3.70 GB | 3.27 to 7.00 GB | 8.49 to 19.75 GB |
| Workers that fit in 28 GB | 15 | 7 to 12 | 3 to 8 | 1 to 3 |
| Wave wall time: process s / workers x 1.068 | 0.65 h on 15 | 12.5 h on 12 to 21.5 h on 7 [2.3 to 3.9 h] | 35.5 h on 9 to 79.8 h on 4 [7.7 to 17.2 h] | 107.9 h on 9 to 485.6 h on 2 |
| Wave EUR | 0.16 (session incl. setup measured 1.02 h: 0.25) | 3.07 to 5.26 [0.56 to 0.96] | 8.70 to 19.57 [1.88 to 4.22] | 26.5 to 119 |

The recommended design at D4b size:
- iSTDP adds one plastic set of 24,000 synapses: updates at each CA3i spike (already looped for transmission) and 30
  more per CA3 spike. ESTIMATE +3 to 8%, so 0.64 wall s per simulated s.
- Build checks and a 4-day smoke on 2 seeds: about 2 x 400 simulated s x 0.47 = 6 min on the PC, free.
- 48-day seed-1 decision run: about 3,345 s x 1.05 = 59 min on the PC (free), or 1.17 h on neura-1 (0.29 EUR if
  alone).
- A0c wave:
  - runs: 25 main runs plus one plasticity-off determinism rerun (the other 24 A0b controls are reused, since the
    control is unchanged), optionally the 5 8c runs;
  - simulated time: 25 x 1,190 + 630 + 5 x 1,190 = 36,330 s;
  - wall time: 36,330 x 0.64 / 15 x 1.068 = 28 min, 0.11 EUR, about 0.2 EUR with setup.
- **Learning step total:** about 0.3 to 0.5 EUR on neura-1, or 0 EUR on the PC (the A0c wave in 2 processes would take
  about 36,330 x 0.47 / 2 = 2.4 h).

## 5. Draft deviation text (not declared) and the order of work

> ## D13 (draft 2026-10-31; not declared; before any code or run of it; no recall score): per-cell inhibitory homeostasis at CA3 interneuron to CA3 synapses with each cell's own set point, replacing the D4/D4b excitability rule
>
> Why: the A0b dissection (audits/2026-10-31_learning_side_plan_and_scale.md, section 1) found that D4b's learning
> puts main true pairs (0.75 ensemble cells) below control never-true pairs (1.28) through two shown parts: learned
> set-1 weights lower CA3 participation for all cells (set-1 reset 7.6% to 12.7% per cue; L1 ensemble/other 0.93), and
> the excitability rule pushes event-driven ensemble cells down (theta -0.71 mV against +2.16 mV; ensemble/other 0.49
> intact, 0.93 with theta at 0; same in 8c). Over 48 days, feedback inhibition rises by 6 to 7.6 mV (CA3i 8.9 to 19 Hz),
> more than theta's 5 mV bound (43.9% of cells at the bound on day 38). Owner decisions 2026-10-31, verbatim
> (TUNING_LOG): "(a) the return-route deviation (plan section 9) is HELD; the learning side comes first, because main
> true pairs (0.75 ensemble cells) fall below control never-true pairs (1.28). (b) For any new interneuron group (for
> example deep-EC interneurons), interneurons are feedback-driven by the D4b rule, no exemption; a test 7 floor
> failure is reported as the result. (c) The neuro-auditor plans (plan only) a learning-side design addressing the
> sparsening (Zenke 2015 / Litwin-Kumar and Doiron 2014 rules) and assesses a larger CA3 scale, with neura-1 costs
> for both scales."
>
> 1. Removed: the D4/D4b CA3 excitability rule (theta fixed at 0; the theta-bound STOP of D4b item 4 is replaced by
>    item 4 below). D4's "one CA3 homeostasis rule" is kept: the rule below is the only CA3 rate rule.
> 2. Added: CA3i to CA3 synapses (p 0.30, start 3.0 mV, about 24,000) become plastic set 4, the homeostasis rule (not
>    a learning set). Rule (Vogels et al. 2011, Science 334:1569, PMID 22075724; as used at I to E by Litwin-Kumar and
>    Doiron 2014, Nat Commun 5:5319, PMID 25395015; reimplemented from the papers' equations, no code taken): at each
>    CA3i spike, w += eta (y_post - alpha_i); at each CA3 spike, w += eta x_pre; clipped to [0, 15 mV]; traces are
>    D4b's existing 20 ms traces. eta 0.0616 mV (2.05% of start, LKD 1/48.7); alpha_i = 2 r0_i x 0.020 s; r0_i =
>    cell i's mean rate over all plastic simulated time of lived days 1 and 2 (sleep at the plasticity gain), frozen;
>    the rule acts from lived day 3; gain 0.5 in sleep; off in probes and in the plasticity-off control; no lived-time
>    decay. Own set points: Hengen et al. 2016 (PMID 26997481), the claim checked in the paper before this entry is
>    committed. Declared modelling choices: the own set point, its 2-day window, the floor 0, the ceiling 5 x start,
>    and that a homeostatic inhibitory set stands for regulation of inhibition onto each cell rather than a measured
>    basket-cell rule (TUNING_LOG F7).
> 3. Unchanged: every excitatory value (pair STDP, caps, floor 0, sum conservation, lived-time decay), CA3i at -65 mV
>    driven by CA3 (D4b), all populations and sizes, the encoder, the readouts (section 4), every threshold. Not
>    adopted, with reasons in the plan: a nonzero excitatory floor (the zero-weight check shows recovery), Zenke's
>    transmitter-induced term (inert or non-sparse with D4b's pair rule; too weak under lived-time decay with a triplet
>    rule), a new heterosynaptic term (sum conservation holds that role), iSTDP with one common target (the shown cause
>    of the ensemble penalty). Section 7 is read as: learning on sets 1 to 3 only; set 4 is the homeostasis (owner to
>    confirm this reading).
> 4. Decision items, world 1, circuit seed 101, lived days 1 to 38 and the day-38 probes (days 39 to 48 reported):
>    the frozen test 7; every day-38 place cue's CA3 fraction inside 5 to 30%; at most 25% of set-4 weights at 0 or at
>    15 mV on day 38. A failure stops the design and is reported; nothing is tuned.
> 5. Lesions: L0 resets sets 1 to 3 and keeps set 4 (as it kept theta); L1 becomes "set 4 reset to 3.0 mV".
> 6. Report-only additions: per-day histograms per plastic set (20 bins) and the count of weights below 0.05 w0; the
>    ensemble/other participation ratio on the 24 daily guard cues (no truth used); per-cell rate minus r0_i; set-4
>    weight distribution; per-group ensemble ratio.
> 7. Predictions, written before any run (plan section 2.4): day 1 identical to D4b; CA3 0.40 to 0.60 Hz; CA3i 7 to
>    12 Hz; day-38 per-cue mean 7 to 9% and minimum 5.0 to 6.5% (P(pass) about 0.6); set-4 at a bound under 5%;
>    ensemble/other 0.85 to 1.0; at the A0 freeze, main never-true 0.8 to 1.1 cells, main true (0 to 2 days) 1.1 to
>    1.6, the difference from control never-true -0.2 to +0.3 (sign uncertain); selectivity margin 0.60 to 0.85.
> 8. What it cannot fix (plan section 2.5): the silent readouts, the association's size and the D4b drive ceiling,
>    recurrent completion at K = 80, groups rare on days 1 and 2, the per-cue granularity, DG's per-cue margin.
> 9. Next steps named in advance, by failure mode only: per-cue below 5% with set-4 weights at 0 for the losing cells
>    (inhibition exhausted) points to the excitatory side (a separate deviation); CA3i above 60 Hz or set-4 at 15 mV
>    for more than 25% points to the winners' excitatory growth (heterosynaptic control, a separate deviation);
>    ensemble/other below 0.85 points to the own-set-point window. None is run without its own entry.
> 10. Version: a new circuit version (D11): new parameter file and hash; the frozen A0 files (D6a) are not edited (new
>    code behind a switch whose default reproduces D4b bit-for-bit, checked).

Order of work (each step declared or checked before the next; no run before step 3):
1. **Before declaration.**
   - Verify the Hengen 2016 "own baseline" claim in the paper (paper-lookup).
   - The owner rules on section 7's reading (set 4 as homeostasis) and on retiring theta.
   - Compute D12 as declared on the A0b files (its MDE of 0.19 to 0.22 cells sets what the A0c ensemble measure can
     resolve).
   - The D10 run finishes untouched; its review is separate.
2. **Commit D13 and a TUNING_LOG entry with the predictions,** then the code (new switch; default = D4b; frozen A0
   files unchanged).
3. **Build checks on the PC** (Below Normal; AION2 and Unreal closed):
   - (a) switch off: D4b days 1 to 2 bit-identical (CA3 0.484/0.516 Hz, CA3i 8.945/10.63 Hz);
   - (b) plasticity-off: bit-identical to A0b w12_s101_plastoff days 1 to 5 (G1 records), which licenses reusing the
     A0b controls;
   - (c) day 1 with the switch on equals D4b day 1;
   - (d) a 2-cell harness: the Vogels drift sign and size against 2 x eta x r_I x tau x (r - r0);
   - (e) set-4 bounds and the sleep gain; probe hashes unchanged; sum conservation within 1e-9;
   - (f) L1 resets set 4 exactly.
4. **4-day smoke,** world 1, seeds 101 and 102:
   - gates: test 7 rates and every guard cue at or above 5% on days 3 and 4; the ensemble/other ratio reported;
   - a failure stops and is reported.
5. **48-day seed-1 decision run** (PC, about 1 h; or neura-1). Decision by item 4 only.
6. **If it passes: A0c on the D6h worlds** (12, 14, 18, 19, 22; 25 main runs; A0b controls reused after check 3b).
   - Declare A0c first as its own deviation: G1/G2 as A0b, D12's measure as the outcome (exploratory status stated),
     no recall score (D11).
   - Run on neura-1 under the existing cloud safety.
7. **The neuro-auditor reviews before any statement.** Only then: the held route (its loop-stability check) on this
   version, and D10 on this version.

## 6. Confirmed against inferred

- **Confirmed** (run files and code):
  - the lesion-state dissection of section 1.1;
  - theta at the freeze for ensemble against other cells;
  - the daily trajectory of the 48-day run;
  - the A0b daily rates;
  - w_min recovery;
  - the cap fractions;
  - the pair-rule form and constants (circuit.py);
  - that probes and the control run without plasticity;
  - synapse counts from default_params.
- **Inferred:**
  - the causal chain of 1.3 (concentration, winners, shared inhibition, bound);
  - that theta's event-bin count causes the ensemble penalty (supported by 8c and L1, not by a run with theta measuring
    only event-free bins);
  - every prediction of 2.4;
  - the iSTDP speed;
  - the delta lift under decay;
  - the scale arguments (mean-field invariance under compensation).
- **Estimates:**
  - inhibition per Hz (0.72 mV);
  - the in-cue rate 8.7 Hz;
  - drive and SNR figures;
  - all cost and RAM figures. RAM bounds are calibrated only on D4b; the 650 MB control file is unexplained.
- **Not verified in this session:**
  - Hengen 2016 "own baseline";
  - Mizuseki and Buzsaki 2013 (skewed rates);
  - Isaac 1995 and Liao 1995 (silent synapses);
  - Amaral et al. 1990 and Treves and Rolls 1994 (recurrent collateral counts, capacity);
  - Pfister and Gerstner 2006 (triplet values; only the form was used here).
  Every other source is as verified in the earlier audits cited.

## 7. What was done right

- The zero-weight check tested the earlier review's inference before any design used it, and overturned it. That
  changed this plan's floor decision.
- A0b's lesion states (L0, L1, per-set resets, 8c) were declared for the storage claim. They made this mechanism
  dissection possible without any truth label or new run.
- The route was held instead of tuned to see a trace that sits below the control.

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7._
