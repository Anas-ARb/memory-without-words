# D24 stop review: why the S10c cue mean dips on day 3, and at most two fix options (2026-11-01)

Text only. Read-only review by the neuro-auditor; no code edit, no run, no git change. Numbers are SHOWN (computed here
from the run files, scripts not kept in the repo) or ESTIMATE (arithmetic or judgement). No recall probe, A1, hit,
D10 or D15 number, and no truth label was read. No world-1 sealed recall file was opened.

Owner decision (2026-11-01), verbatim: "Option 3: run D27r now ... In parallel, the auditor reviews the D24 stop and
proposes at most two fix options, judged on biology, with the set-point window (frozen from higher day-1/2 activity at
S10c) examined first, then the relative speed of excitation vs inhibition. No new grid until I approve."

Files read: DEVIATIONS.md (D13, D13b, D17, D18, D21, D24 as revised by D24a-rev, D24b); TUNING_LOG.md (D22, D24 run,
D13 comparison); results/s10c_retune/cloud/ (STATUS, select_stage_A.json, select_stage_B.json, confirm_B01.json,
confirm_B02.json, all summaries); the confirmation run files
D:\PP\cell-place-memory\results\s10c_retune_cloud\results\s10c_retune\confirm\B0{1,2}_s10{1..4}_d4.json (per-cell r0,
waking rate, set-4 mean per post cell per day; raw guard-cue probes); results/d13/80c1c1fa.../smoke_w1_s101..104.json
and decision_w1_s101.json (800 cells); results/d17/77c57dc7.../w1_s10*_N.json (800 cells, D16, excitation frozen);
cpm/circuit_d13.py and a0/d13.py (the set-4 rule and r0). Literature: audits/2026-11-01_sparsening_scale_literature.md
(PIECES rows 46 to 67) plus five papers checked today (PIECES rows 68 to 72).

---

## Verdict

1. The stop is correct. All eight confirmation runs fail gate (c) and only gate (c); D24 item 8 was applied as
   declared. No harness fault found.
2. The set-point window is NOT the cause (SHOWN). At S10c the cells' waking rate on day 1 equals day 2 (ratio 1.007
   to 1.017), so r0 sits on the day-2 rate (day-2 rate / r0 0.991 to 0.996). The higher day-1 cue mean (9.4 to 10.3%)
   does not appear in the waking rates the rule uses. Where r0 does sit high (non-ensemble cells, 6 to 9% above their
   day-2 rate), the rule's own rate term would REMOVE inhibition from them, not add it.
3. The dip is carried by non-ensemble cells, mostly those with high r0 (SHOWN). They fire 19 to 24% below their own
   set point on day 3 and still gain 16 to 39% set-4 weight on day 3 (34 to 53% by day 4). Ensemble cells rise.
4. The cause in the rule (SHOWN as a number, mechanism ESTIMATE): per cell, set-4 change against rate error has the
   slope the Vogels rate term predicts at both sizes. The difference is the offset at zero error: +0.42 to +0.46 mV per
   synapse per day at S10c (seed 101 of B01: +1.09) against +0.06 to +0.09 at 800 cells. That offset is the rule's
   spike-coincidence term. It moves the rule's effective target for non-ensemble cells to about 0.56 to 0.60 x r0 at
   S10c, against 0.94 to 0.96 x r0 at 800 cells.
5. Relative speed: inhibition now outruns excitation, it does not lag (SHOWN). The trouble is its direction, not its
   speed: it drives the cue mean down.
6. Options, ranked: O1, a per-cell inhibitory homeostasis that senses the cell's slow rate (Vogels' rate term without
   its millisecond coincidence term); O2, a per-cell normalised step (predicted to slow the dip, not stop it; not
   recommended). Gate (c) is sound at scale for what it was meant to show; it is not relaxed here.

| Severity | Finding | Section |
|---|---|---|
| High | Set 4 adds inhibition to cells firing below their own set point at S10c (coincidence offset 5 to 7 x the 800-cell value) | 2, 3 |
| High | The day-3 dip is in non-ensemble, high-r0 cells; ensemble/other rises to 1.6 to 2.0 | 2 |
| Medium | D13 item 9's failure table did not foresee this mode (set-4 weights rising, not at 0, on losing cells) | 2 |
| Medium | The stage-B fallback (B02) shares the stage-A CA3 loop with B01, so it could not test the CA3 failure independently | 1 |
| Medium | The 800-vs-S10c comparison changes more than size (BTSP set 1 with the D21 gate, the D14/D16 route, recurrent in-degree 800 at w 1.7, CA3i convergence 320 at 2 mV) | 5 |
| Low | B01 seed 101 is an outlier (set-4 +36% on day 3, CA3 0.333 Hz on day 4); unexplained | 1 |
| Low | Gate (c) reads the guard-cue fraction, the rule regulates waking rate; at 800 cells the two moved in opposite directions | 4 |

---

## 1. The stop

### 1.1 Gates recomputed from the summaries and the raw probes (SHOWN)

Per-cue means recomputed from the raw guard_place probes (fraction of 8,000 CA3 cells with at least one spike, 24
cues per day) equal the summary values to the last digit in all 8 runs.

| Run | Cue mean day 1 / 2 / 3 / 4 (%) | Day 4 minus day 2 | (a) rates days 3, 4 | (b) CA3i day 4 (Hz); set 4 at a bound | (c) | Cues under 5%, days 1 to 4 |
|---|---|---|---|---|---|---|
| B01 s101 | 9.83 / 8.01 / 6.54 / 6.94 | -1.07 | pass | 6.96; 0.16% | fail | 0, 1, 1, 1 |
| B01 s102 | 9.46 / 8.27 / 7.39 / 7.68 | -0.59 | pass | 8.49; 0.19% | fail | 0, 1, 1, 0 |
| B01 s103 | 9.35 / 7.83 / 7.14 / 7.60 | -0.23 | pass | 8.54; 0.19% | fail | 0, 1, 1, 0 |
| B01 s104 | 9.63 / 8.25 / 7.39 / 7.66 | -0.59 | pass | 8.62; 0.18% | fail | 0, 0, 1, 0 |
| B02 s101 | 9.61 / 8.00 / 7.23 / 7.45 | -0.55 | pass | 8.01; 0.20% | fail | 0, 0, 2, 1 |
| B02 s102 | 9.99 / 8.13 / 7.26 / 7.42 | -0.71 | pass | 8.26; 0.16% | fail | 0, 0, 2, 0 |
| B02 s103 | 10.28 / 8.11 / 7.16 / 7.57 | -0.54 | pass | 8.16; 0.20% | fail | 0, 0, 1, 0 |
| B02 s104 | 9.81 / 8.07 / 7.15 / 7.77 | -0.30 | pass | 8.67; 0.17% | fail | 0, 0, 0, 0 |

H1 to H5 pass on all four days of all eight runs. Every day-4 minus day-2 difference is negative (-0.23 to -1.07
points), including the fresh seeds 103 and 104, so the verdict does not hang on noise or on the grid seeds.

### 1.2 D24 item 8 as declared (SHOWN)

- Item 4: confirmation of the stage-B winner (B01), then "the second-ranked stage-B candidate once": the stage-B
  ranking is B01, B02, B04, B03, B06 (select_stage_B.json); B02 was run. Item 8: "If both ranked candidates fail,
  stop." STATUS reads "STOP: both ranked candidates failed confirmation (B01, B02)".
- No frozen file: a0/params_s10c.json does not exist (only params_s10c_base.json). No V_S10c; no D25 to D28 run found.
- Stage A: A01 and A07 were D24b stops (CA1r or CA1 over 50 Hz in the first window), counted as over-active as
  D24b states; five candidates failed on the under-active side; five passed, so no second grid was owed.

### 1.3 Harness and selection

- Reproducibility (SHOWN): days 1 and 2 of the confirmation runs equal the grid runs on seeds 101 and 102 (cue means
  and CA3 rates identical; parameter hashes 139aab39 for B01, 453ced8f for B02).
- The rule is implemented as declared (SHOWN, section 2.3): the per-cell slope of set-4 change on rate error matches
  the Vogels rate term 2 eta tau r_CA3i T at 800 cells (fit 1.86 to 1.98 mV per Hz per day against 1.88 to 1.91).
  r0 uses waking plastic time only (144,720 ms over days 1 and 2; the 2,000 ms of sleep is excluded).
- Selection property, not a breach: stage B varies only CA1 values on stage A's winner, so B01 and B02 share the
  same CA3 loop (A08). A CA3 failure in B01 was close to certain to repeat in B02 (their day-4 cue means differ by at
  most 0.5 points). Also, set 4 is off on days 1 and 2, so no grid run could see the set-4 behaviour that failed. Both
  follow from the declared design.
- Outlier: B01 seed 101 gained +1.08 mV per set-4 synapse on day 3 (36%; 98.5% of cells gained) against +0.38 to
  +0.43 in the other seven runs; B02 seed 101 (same circuit seed, CA1 inhibition x 3) is normal. Not explained by
  these files. Reported only.

---

## 2. The set-point window first

### 2.1 r0 against the waking rates (SHOWN)

Ranges over the 8 S10c runs and the 4 D13 smokes at 800 cells (the 48-day run's days 1 to 4 equal smoke s101).

| Measure | S10c (8,000 CA3) | 800 cells (D13) |
|---|---|---|
| Mean r0 (Hz) | 0.510 to 0.521 | 0.617 to 0.642 |
| Waking rate day 1 / day 2 | 1.007 to 1.017 | 0.881 to 0.912 |
| Waking rate / r0, day 2 | 0.991 to 0.996 | 1.048 to 1.066 |
| Waking rate / r0, day 3 | 0.926 to 0.971 | 1.041 to 1.050 |
| Waking rate / r0, day 4 | 0.844 to 0.891 | 1.025 to 1.039 |
| Cells above their r0 on day 3 | 24 to 30% | 41 to 44% |
| Cue mean day 1 / day 2 (%) | 9.35 to 10.28 / 7.83 to 8.27 | 7.91 to 8.52 / 6.68 to 7.23 |
| Non-ensemble cells: r0 / day-2 rate | 1.06 to 1.09 | 0.93 to 0.96 |

Answer to the owner's question:

- Day-1 activity is higher at S10c only in the guard-cue fraction, not in the waking rate that sets r0. At both sizes
  the cue fraction and the waking rate move apart (at 800 cells the cue mean falls 15% from day 1 to day 2 while the
  waking rate rises 10 to 14%).
- By the rule's sign, an r0 that sits high would make set 4 remove inhibition (w += eta (y - alpha) at interneuron
  spikes is negative when the cell fires below r0). So a high window can only push rates up. The day-3 dip would need
  a low r0. Neither holds on the population: at S10c r0 sits on the day-2 rate.
- For non-ensemble cells at S10c, r0 sits 6 to 9% above their day-2 rate (their rate already fell 10 to 14% from day 1
  to day 2 with set 4 off). The rate term then says: less inhibition. It got more. At 800 cells the window bias went
  the other way (r0 4 to 7% below day 2, which favours more inhibition), and the circuit still recovered.
- Arithmetic of the window's size (ESTIMATE): a 6 to 9% r0 offset on cells at about 0.36 Hz is 0.02 to 0.03 Hz. Times
  the fitted slope (about 1.4 mV per Hz per day), that is under 0.05 mV per synapse per day. The measured offset is
  0.42 to 0.46. The window cannot be the main term, and a day-2-only window (r0 about 0.36 for these cells) would lower
  their target and make the dip worse.

### 2.2 Which cells carry the dip (SHOWN)

Participation = each cell's fraction of the 24 guard cues in which it fired; group contribution = sum over its cells
/ 8,000, so the groups add to the cue mean. "High r0" = above the median r0.

| S10c group (8 runs) | n | Participation day 2 / 3 / 4 | Share of the day 2 to 3 drop | Waking rate day 3 / r0 | Set-4 mean day 3 / 4 (mV) |
|---|---|---|---|---|---|
| Ensemble cells | 1,013 to 1,024 | 0.091 to 0.098 / 0.101 to 0.110 / 0.110 to 0.121 | -9 to -28% (they rise) | 1.26 to 1.30 | 3.96 to 4.60 / 4.63 to 4.94 |
| Non-ensemble cells | 6,976 to 6,987 | 0.076 to 0.081 / 0.060 to 0.069 / 0.062 to 0.072 | 110 to 128% | 0.74 to 0.80 | 3.29 to 4.00 / 3.61 to 4.19 |
| Non-ensemble, high r0 | 3,212 to 3,255 | 0.121 to 0.126 / 0.096 to 0.105 / 0.092 to 0.099 | 73 to 120% | 0.76 to 0.81 | 3.48 to 4.17 / 4.03 to 4.58 |
| Non-ensemble, low r0 | 3,732 to 3,767 | 0.038 to 0.042 / 0.029 to 0.039 / 0.036 to 0.049 | 8 to 35% | 0.65 to 0.77 | 3.12 to 3.86 / 3.20 to 3.85 |

- The cells with the most place-cue response that are not in an event ensemble lose the most, keep falling on day 4,
  fire 19 to 24% below their own set point on day 3, and gain set-4 weight anyway.
- Ensemble/other rises from 1.16 to 1.25 (day 2) to 1.59 to 1.96 (day 4). At 800 cells the day 2 to 3 change is
  within -0.16 to +0.19 points and the day 2 to 4 recovery is carried 74 to 86% by non-ensemble cells; high-r0
  non-ensemble cells there fire at their r0 on day 3 (1.007 to 1.137 Hz against 1.012 to 1.139).
- This mode is not in D13 item 9's table: it named "set-4 weights at 0 for the losing cells" (excitatory side) and
  "ensemble/other below 0.85" (set-point window). Here the losing cells' set-4 weights rise and ensemble/other is high.

### 2.3 Where the extra inhibition comes from (number SHOWN; mechanism ESTIMATE)

Rate form of the declared rule (Vogels 2011, the rule in cpm/circuit_d13.py): at an interneuron spike w += eta
(y_i - alpha_i), at a CA3 spike w += eta x_j, traces with tau 20 ms, alpha_i = 2 r0_i tau. With uncorrelated spikes
the daily change is dw = 2 eta tau r_CA3i T (r_i - r0_i), T = 72.4 s of waking plastic time per day. Spike
coincidences between cell i and its interneuron inputs within about 20 ms add a positive term at any rate. Per run, a
straight-line fit of each cell's set-4 change (mean over its inputs) on its day rate minus r0:

| Fit, day 2 to 3 | S10c | 800 cells |
|---|---|---|
| Slope (mV per Hz per day) | 1.16 to 1.29 (B01 s101 0.97) | 1.86 to 1.98 |
| Rate-term theory 2 eta tau r_CA3i T | 1.39 to 1.46 | 1.88 to 1.91 |
| Offset at zero error (mV per synapse per day) | 0.42 to 0.46 (B01 s101 1.09) | 0.06 to 0.09 |
| Zero-change point, below r0 | 0.33 to 0.39 Hz (B01 s101 1.13) | 0.03 to 0.05 Hz |
| Non-ensemble offset | 0.36 to 0.42 (B01 s101 1.04) | 0.05 to 0.06 |
| Day 3 to 4 offset | 0.32 to 0.49 | 0.13 to 0.15 |

- Effective target for non-ensemble cells (ESTIMATE, mean-field with a symmetric coincidence factor c: target = r0 /
  c, c - 1 = offset / (theory slope x r0)): c 1.67 to 1.80 at S10c (seed 101 of B01: 2.95), target 0.56 to 0.60 x r0;
  c 1.04 to 1.07 at 800 cells, target 0.94 to 0.96 x r0. For ensemble cells c is about 1.22 at S10c, which is why
  non-ensemble cells carry the dip and ensemble/other climbs.
- What makes the coincidence term larger at S10c is not measured: the files hold no spike times. Candidates, by
  inference only: much stronger recurrent CA3 coupling (in-degree 800 at w 1.7 against 80 at 1.0), so CA3 cells and
  the interneurons they drive fire in shared population events, and the symmetric iSTDP window counts the feedback
  order (cell fires, interneuron fires) as potentiation; slow within-day covariance of CA3i and cell rates may add.
  At 800 cells with D16's route and excitation frozen (D17 arm N), the day-3 set-4 rise is +0.09 to +0.11 mV mean
  (SHOWN), close to D13's, so the route alone at 800 cells does not make it.
- Biology check: the coincidence part is real biology in cortex (D'amour and Froemke 2015: pairing potentiates
  inhibitory inputs "irrespective of precise temporal order within ~10 ms", mouse auditory cortex L5 slices, row 70).
  Vogels' own supplement says the target is reached when spike-spike correlations can be neglected (row 9, prior audit
  1.1). In this circuit at S10c they cannot.

---

## 3. Relative speed of excitation and inhibition

### 3.1 Inhibition per cell per day (SHOWN unless marked)

| Day 2 to 3 | S10c (K_in about 120) | 800 cells (K_in about 30) | Ratio |
|---|---|---|---|
| Set-4 change per synapse | +0.38 to +0.43 mV (12.5 to 14.2%); B01 s101 +1.08 (36%) | +0.12 to +0.14 mV (4.1 to 4.7%) | about 3 |
| Cells gaining | 72 to 78% (B01 s101 98.5%) | 42 to 45% | |
| Summed change per cell | 45 to 51 mV (B01 s101 129) | 3.7 to 4.3 mV | 11 to 13 |
| As inhibitory push, K dw r_CA3i x 8 ms (D24a-rev convention; ESTIMATE) | 2.9 to 3.2 mV (B01 s101 8.1) | 0.31 to 0.36 mV | about 9 |
| Restoring gain per cell, fitted slope x K | 139 to 154 mV per Hz per day | 56 to 59 | about 2.5 |
| Day 3 to 4, per synapse | +0.21 to +0.40 mV | +0.16 to +0.19 mV | |

- The K_in factor of 4 (D24a-rev item 5, prior audit section 4) is there, but per-synapse change is also 3 x larger,
  and that part is the coincidence offset, not K.
- CA3i fell from 11.8 to 12.5 Hz (day 1) to 9.4 to 10.0 (day 2) to 7.8 to 8.2 Hz (day 3) at S10c; at 800 cells it
  rose to 10.5 to 11.2. The day-mean inhibitory push on non-ensemble cells at S10c therefore barely moves from day 2
  to 3 (ESTIMATE: 120 x 3.0 x 9.5 x 8 ms = 27 mV to 120 x 3.3 x 7.9 x 8 ms = 25 mV). The weights that grow are the
  ones from interneurons that fire with the cell (that is what the coincidence term selects), so inhibition at the
  moments the cell would fire rises more than the day mean shows (inference from the rule's form).

### 3.2 Excitation per day

- Mean excitatory weights are held by sum conservation (SHOWN): set-1 mean w / cap 0.3304 to 0.3326 at S10c and
  0.4937 to 0.4961 at 800 cells over days 1 to 4; sets 2 and 3 move under 1%. Per-cell excitatory redistribution is
  not logged, so it is read through rates with set 4 off (days 1 to 2, SHOWN):
  - S10c: non-ensemble cells -10 to -14% per day (0.404 to 0.413 Hz to 0.346 to 0.367), ensemble cells +20 to +27%.
  - 800 cells: non-ensemble cells +7 to +15% per day, ensemble cells +5 to +20%.
- So at S10c excitation already moves drive from non-ensemble to ensemble cells during days 1 and 2 (BTSP set 1 at
  cap 3 with the D21 gate, the larger ensembles and the stronger recurrent set are all different from D13), while at
  800 cells every group gains rate and only the cue fraction sparsens.

### 3.3 Answer

- Inhibition now outruns excitation (per-synapse 12 to 14% per day against excitatory means fixed and a rate shift of
  10 to 14% per day in the losing group). The literature's stability condition, inhibition faster than excitation
  (Vogels 2011; Zenke 2013; Weber and Sprekeler 2018, rows 9, 46, 52), is met.
- The direction is wrong for the losing cells: the coincidence offset adds inhibition to non-ensemble cells that sit
  below r0, on top of the excitatory shift away from them, so it pushes the cue mean down. Slowing inhibition would
  slow the push but leave its target where it is (section 4, O2).

---

## 4. Fix options (at most two, ranked; no new grid; nothing run)

Common rules for both: declared before any run; free values fixed now from the circuit or the literature, none chosen
to pass gate (c) or A1; D13's decision items and D24's gates unchanged; a new deviation each.

### O1 (recommended): per-cell inhibitory homeostasis sensed from the cell's slow rate

- Mechanism: keep D13's set 4, eta, tau, alpha_i = 2 r0_i tau, r0 window, bounds, start day 3 and sleep gain 0. Replace
  the 20 ms post trace by a slow per-cell rate sensor and drop the post-spike term: at each CA3i spike onto cell i,
  w += eta (2 tau rbar_i - alpha_i). rbar_i is an exponential running mean of cell i's waking rate, time constant one
  lived waking day (72.4 s of waking plastic time, SHOWN from r0's 144,720 ms over two days), frozen in sleep and
  probes, started at r0_i on day 3. Mean daily change: 2 eta tau r_CA3i T (rbar_i - r0_i), exactly D13's rate term,
  without the coincidence term.
- Biology and sources:
  - Xue, Atallah and Scanziani 2014 (row 68, full text): in mouse V1 L2/3, PV inhibition onto each pyramidal cell
    follows that cell's own activity; lowering one cell's excitability (Kir2.1, about one week) cut its PV IPSCs to
    31% of neighbours', raising it (mNaChBac) gave 2.2 x; SOM inhibition did not change.
  - Peng et al. 2010 (row 69, abstract): in hippocampal cultures, raising one neuron's spiking raised its inhibitory
    inputs cell-autonomously within 4 h, via retrograde BDNF.
  - Hengen 2013 and 2016 (row 10): set point regained over days, in wake.
  - Landau et al. 2016 (row 49): in a spiking network with in-degrees of hundreds, a postsynaptic-rate inhibitory rule
    restored per-cell balance.
  - Against: D'amour and Froemke 2015 (row 70) shows coincidence iSTDP exists in cortex; removing it here is a
    modelling choice tied to D13's declared role (rate homeostasis, not co-tuning). Joseph and Turrigiano 2017 (row
    71, abstract) found inhibitory scaling in cortical culture is not driven by the cell-autonomous CaMKIV sensor;
    the sensor is unknown.
  - None of these is CA3, and none separates a rate sensor from a coincidence sensor directly.
- Free value: one, the sensor time constant, fixed at one lived waking day (D13's own unit for r0). Reasons: it is
  much longer than any population event (100 ms bins, 300 ms guard reads, a visit window), so 20 ms and event
  coincidences average out, and it sits between Peng's hours and Hengen's days. No other value is set.
- Predictions (ESTIMATE):
  - S10c: offset under 0.05 mV per synapse per day (from 0.42 to 0.46). Non-ensemble cells below r0 lose 0.05 to 0.15
    mV per synapse per day; ensemble cells above r0 still gain. Cue mean day 2 unchanged (set 4 is off; 7.8 to 8.3%),
    day 3 7.5 to 8.2%, day 4 7.9 to 8.8%. Ensemble/other day 4 1.2 to 1.5. Gate (c) on all four seeds: P about 0.5.
    The main unknown is how far the excitatory shift away from non-ensemble cells (-10 to -14% per day on days 1 and 2)
    continues on days 3 and 4; no set-4-off arm exists at S10c to measure it.
  - 800 cells: the offset of 0.06 to 0.09 goes. With day-3 errors of +0.03 Hz (SHOWN) the day-3 rise falls from +0.12
    to +0.14 mV to about +0.05 to +0.06. Day-4 cue mean 8.0 to 8.5%, so gate (c) still passes (P about 0.9). D13's
    day-38 items: per-cue inside 5 to 30% P about 0.8; set 4 at a bound far under 25%.
- New deviation: yes. It changes D13 item 2's rule form at every size, so it is a new circuit version (D11). D13's
  record stands as run. The 800-cell D13 checks must be re-run, because D13's decision items passed under the old
  form.
- Optional additions (owner's choice, not fixes):
  - (i) a set-4-off twin at S10c for days 3 and 4: gives the excitatory-only trajectory, which decides whether any
    inhibitory rule can recover by day 4;
  - (ii) on the current rule, one S10c seed, days 1 to 3, logging per cell the two halves of each set-4 update (at
    CA3i spikes and at CA3 spikes) in the way D20 split its terms: SHOWS the coincidence share before O1 is built.

### O2 (second, not recommended): per-cell normalised set-4 step

- Mechanism: eta_S10c = eta x 30 / 120 (= p_ca3i_ca3 x n_CA3i at D13 over the same at S10c). Each cell's total
  inhibitory change per unit error is then held across convergence. At 800 cells the factor is exactly 1, so D13 is
  bit-identical there.
- Sources: Zenke and Gerstner 2017 (row 47): large networks usually scale learning rates with the inverse number of
  synapses (Hebbian side, generic). Akil et al. 2021 (row 50) normalise iSTDP by 1/sqrt N through the weight scale.
  A cell-level signal shared over its inputs (Peng 2010) would give 1/K per synapse, but that is my inference, not
  shown. NOT FOUND: any iSTDP paper that prescribes eta in proportion to 1/K (prior audit, section 4).
- Free value: none new (30 and 120 are the declared in-degrees).
- Predictions (ESTIMATE): per-synapse offset about 0.10 to 0.12 mV per day. The target is unchanged (0.56 to 0.60 x r0
  for non-ensemble cells), so the dip is slowed, not stopped. Cue mean day 3 7.6 to 8.0%, day 4 7.4 to 8.0%. Gate (c)
  on all four seeds: P about 0.15. Over 38 days the circuit tends to the same lower point, so the day-38 floor risk
  stays. It also makes inhibition slower relative to excitation, against the condition in rows 9, 46 and 52.
- New deviation: yes (a carried value changed; D24 item 8).

### Costs (rates SHOWN from the run files and D22; totals ESTIMATE)

| Item | neura-1 | PC, one job at a time |
|---|---|---|
| S10c, 4 seeds x 423.4 simulated s | one wave of 4: 1,997 to 2,439 s = 33 to 41 min, plus 7 min setup; about 48 min x 0.2452 EUR/h = 0.20 EUR | 4 x 423.4 s x 4.011 = 6,793 s = 113 min |
| 800-cell D13 smoke, 4 seeds | (PC) | 4 x 207 s = 828 s = 14 min |
| 800-cell 48-day decision run, seed 101 | (PC) | 3,465 s = 58 min |
| Optional S10c set-4-off twin | +48 min, 0.20 EUR | +113 min |
| Optional diagnostic (ii), 1 seed, days 1 to 3 (about 318 s simulated) | (PC) | 318 x 4.011 = 1,275 s = 21 min |

- O1 is the S10c wave plus both 800-cell checks: 48 min cloud plus 72 min PC, or 113 + 14 + 58 = 185 min on the PC
  alone.
- O2 is the S10c wave plus a bit-identity build check at 800 cells (about 2 min, D24 item 7): 48 min cloud or 115 min
  PC.

### Is gate (c) sound at scale?

- Yes, for its declared purpose ("the rule ends the sparsening"). At S10c the sparsening plainly does not end: all
  eight runs, both fresh seeds included, are 0.23 to 1.07 points below day 2 on day 4, and the per-cell data show why.
  Relaxing it would hide a real failure. Not proposed.
- Two limits to record, without changing the gate:
  - it reads the guard-cue fraction, while set 4 regulates waking rate. At 800 cells the cue mean rose 0.9 to 1.2
    points from day 2 to day 4 while the waking rate fell 1.8 to 3.1% (SHOWN), so the 800-cell pass is not a direct
    readout of the rule's target;
  - it is a speed test as well as an endpoint test: two lived days after the rule starts, with no margin. At 800 cells
    day 4 (8.21%) was above days 5 to 10 (7.6 to 8.0%) in the 48-day run, so the gate compared a high point there.
  - A slow rule that recovers by day 6 would fail it. Under the current rule this is not the issue: the target itself
    is below r0.

---

## 5. What this review cannot claim

- The coincidence mechanism is inferred. The offset is SHOWN; that it comes from spike coincidences within about
  20 ms (rather than slow within-day covariance of interneuron and cell rates) is not, because no spike times were
  saved. Diagnostic (ii) would show it.
- Size is not isolated. S10c differs from D13 at 800 cells in set 1 (BTSP at cap 3 with the D21 gate against pair
  STDP), the D14/D16 route, the recurrent set (in-degree 800 at w 1.7), CA3i convergence (320 at 2 mV against 160),
  DG out-degree and ensemble size. The D17 arm-N mean says the route alone at 800 cells does not make the offset;
  BTSP and the recurrent set are not separated.
- How much of the day-3 dip is set 4 and how much is continued excitatory redistribution cannot be split without a
  set-4-off arm at S10c.
- All option predictions are ESTIMATE; nothing was run. P values are judgement.
- One world (world 1), lived days 1 to 4, 4 circuit seeds per candidate, two candidates sharing one CA3 loop.
- The biology for O1 is cortex (Xue 2014, mouse V1, juvenile) and culture (Peng 2010, hippocampal); no CA3 study
  separates a rate sensor from a coincidence sensor. Peng, Joseph and Turrigiano, and D'amour and Froemke were read as
  abstracts only.
- Nothing here bears on recall, A1, D10 or any Stage A result. No daily in vivo CA3 active-fraction series for days 1
  to 4 exists in what was searched (prior audit, section 3), so no claim is made that a day-3 dip is or is not
  biological.

## PIECES rows added (68 to 72)

68 Xue, Atallah, Scanziani 2014; 69 Peng et al. 2010; 70 D'amour and Froemke 2015; 71 Joseph and Turrigiano 2017;
72 Kilman, van Rossum, Turrigiano 2002 (slow, activity-dependent inhibition over 2 days; network-wide manipulation;
background for O1's time scale only).
