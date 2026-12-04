# Stability package redesign entry: draft for the owner (text only)

Date: 2026-11-02. Neuro-auditor. Nothing was run or built, and no code, record or parameter file was edited. The only
work done was scratch arithmetic on stored result files plus a small noise calculation in my own scratchpad (not a
model run).
Privacy: no .env or secret file was read. No email or personal data was sent anywhere.

Tags: SHOWN [file] = in a stored record; DERIVED = arithmetic on shown numbers, with the working given; VERIFIED = I
read it in the code or a verified literature report today; NOT VERIFIED; OWNER-READ; ESTIMATE = a forecast, inputs
stated; MINE = my own reasoning or scratch calculation. Predictions are numbered N1 to N22, each with P.

Inputs: audits/2026-11-02_package_redesign_literature.md (LIT), audits/2026-11-02_set4_vogels_literature.md (SET4),
audits/2026-11-02_d42_report.md (D42R), audits/2026-11-02_r7_r10_plan_draft.md (PLAN), DEVIATIONS D31 to D35, D42
and its addenda, RESEARCH_QUEUE Q1, Q3, Q4, Q7, Q8, results/d42/settle_s101.json (R10), results/d42/hp.json (R9),
results/d42_cloud/results/d42/fg.json and the f2_* files (R7/R8), a0/pkg.py, a0/d42.py.

---

## 0. Verdict in six lines

1. **The way r* is settled is the cause of its motion.** r* has nothing to return to, and each day it follows one
   noisy, fast sensor reading (section 1). The motion floor is above the 0.06 closure bound even for cells whose true
   rate never changes (0.09, MINE). In the model it is 0.15 to 0.22 (SHOWN), because the reading is also bursty
   and depends on context.
2. **A second, systematic fault.** The controllers zero the time average of ln rbar, but r* tracks rbar
   arithmetically. For bursty cells this pushes rate and r* up together at about 6% a day, and it pulls set 4 down
   (section 1.4, MINE, consistent with four stored numbers).
3. **The common mode is slow.** The whole-population loop runs at about 0.12 per day (an 8.6-day time constant). With
   the hand-back it runs at about 0.033 per day (about 30 days) (DERIVED from R7, section 2.0). An 8-day settling
   window cannot close this mode under the current design, and Option A would not fix it.
4. **Recommendation: Option B, staged.** (i) A fixed per-cell set point, measured in the controller's own statistic.
   (ii) Per-cell excitatory scaling S only, with no per-cell O1 and no hand-back. (iii) One circuit-level inhibitory
   controller on the population error, with its gain from R7's common-mode measurement (G_I,pop 0.363, about 0.15 of
   the single-cell value), tau_I 1 day. Options A (one master regulator) and C (split statistics, in-event control,
   calcium-like sensor) are kept as alternatives.
5. **Checks:** build identity, the gain derivation, a single-cell (h'')-type check gated on 2 pairs with paired
   statistics, and an R10-type pilot on seed 101 (gated), with seed 103 report-only. The daily per-cell record is
   saved in every pilot (owner ruling).
6. **Cost and time:** PC only, 0 EUR. Compute and checks 39 to 43 min, reviews 15 to 30 min, build 60 to 90 min, entry
   text 10 to 15 min, so **about 2.1 to 3.0 h** in all (section 5). Four owner decisions are in section 6.

---

## 1. Why r* moves about 15% a day in R10

### 1.1 What the code does (VERIFIED, a0/pkg.py, read today)

- **Sensor** (`_run`, lines about 395 to 401). After every waking plastic window of length t:
  - rbar_i <- rbar_i + (n_i / t - rbar_i)(1 - exp(-t / T_s)), with T_s = 0.25 x T_w = 18.1 s of waking time
    (D34 item 2).
  - One lived day has about 73 s of waking plastic time. DERIVED: waking_o1_s 513.3 s over 7 rule days = 73.3 s
    (SHOWN settle_s101.json). So rbar weights roughly the last quarter of the waking day.
- **Set point, day S1** (`boundary`, day 1). r*_i = rbar_i = the cell's whole-day S1 waking rate (count over time),
  and w* = the set-4 weights.
- **Set point, every later settling day** (`boundary`, `track`). At the day advance:
  - r*_i <- r*_i + (rbar_i - r*_i)(1 - exp(-1 / tau_H)), with tau_H 2, so gain g = 0.393 (DERIVED).
  - rbar_i is the sensor value at the end of the day's last waking window, a snapshot.
  - w* tracks w the same way.
  - r* is frozen only at closure.
- **Controllers** (D34, D35). Each integrates the held error per window.
  - S: ln H += kappa_S (t / T_w)(ln r* - ln rbar).
  - O1: ln w4 changes by lambda e at each CA3i spike, with e = ln rbar - ln r*.
  - Both zero the time-weighted mean of ln rbar - ln r*. They do not zero the gap between the mean rate and r*.
- **Closure statistic** (`boundary`). Median over cells of |ln r*(after) - ln r*(before)|. I rebuilt it from the
  stored per-cell e_log as ln(1 + g(exp(-e) - 1)) and got 0.219, 0.179, 0.181, 0.171, 0.158, 0.144, 0.151 (MINE),
  against the stored 0.221, 0.179, 0.181, 0.172, 0.160, 0.145, 0.153 (SHOWN settle_s101.json hist). The match is
  exact to rounding, so the motion is fully explained by the end-of-day gap e between r* and the snapshot rbar.

### 1.2 Why it does not converge (MINE, with numbers)

1. **No anchor.** Under tracking, every r* is a rest point as long as the controllers bring rate to it. Nothing pulls
   r* back toward any earlier value, so each day's sensor error moves r* by g x e and the move is kept. The set point
   wanders like a random walk. Its per-day step shrinks only if the sensor error shrinks.
2. **The tracked input is noisy.** The per-cell end-of-day error ln r* - ln rbar has a median |e| of 0.60, 0.48, 0.49,
   0.45, 0.42, 0.36, 0.40 on days 2 to 8, and an SD of 0.93 to 0.66 (DERIVED from boundaries[].e_log).
   - Poisson alone. I simulated stationary Poisson cells with a fixed rate distribution matched to R10 day 2 (rbar
     5th/50th/95th 0.02/0.29/1.85 Hz, SHOWN), 4 s windows, T_s 18.1 s and this tracking rule. That gives a median |e|
     of 0.12 and a median |delta ln r*| of 0.087 to 0.097 a day (MINE, scratch rstar_noise.py).
   - So **even cells whose true rate never changes stay above the 0.06 bound.**
   - The model's |e| is 3 to 5 times the Poisson value (0.36 to 0.60 against 0.12). The extra spread is non-Poisson:
     the last 18 s of each nursery day falls on a different event context (each day's event groups are drawn anew,
     D31 item 6.2), plus real plastic change.
   - The day-to-day correlation of per-cell e is -0.08 to -0.23 (DERIVED). The sign is what a tracker chasing noise
     gives; a slow drift that r* was following would give a positive correlation.
3. **The closure bound tests the sensor, not settledness.** The bound 0.06 = 0.15 / sqrt(6) was read from Hengen 2016
   (SHOWN D31 item 6.5). The tracker's floor is about g x the median |e| (0.393 x 0.38 = 0.15, DERIVED). To get under
   0.06 the median |e| would have to fall below about 0.15, which Poisson noise from one 18-s window already nearly
   uses up.

### 1.3 Biology, kept separate (LIT, VERIFIED there)

- **Hengen 2016**, rat V1, in vivo.
  - Each neuron returned to "within (on average) ~15% of their baseline, measured 6 days earlier". Controls deviated
    the same amount (p = 0.72). Rank order was restored (p = 0.99).
  - How set points are built is printed as an open question.
- **Mizuseki and Buzsaki 2013.** Per-cell log rates correlate across states within a session. CA3: SWS against REM
  0.82, RUN against IMM 0.89, maze A against B 0.59. The rate is "relatively 'fixed'". These are hours, not days.
- **O'Leary 2014** (model). The target is a ratio of fixed rate constants, Catgt = beta_T / alpha_T, and is not
  measured from activity.
- **Styr 2019.** Set points and compensation are "separately regulated"; the set point moves with metabolic state,
  not with recent rate.
- **Keck 2017** (review). Adjusting the set point "too quickly" would shrink the coding range.
- **No printed mechanism sets r* by tracking recent rate** (LIT JUDGEMENT). The closest match to an r* that moves is
  single units in culture (Slomowitz 2015: Spearman 0.8 over 2 days, only 23% unchanged), not in vivo cells.
- **Model against Hengen** (MINE, correcting LIT's linear figure). The steps are nearly uncorrelated, so 6 days of
  steps of about 0.15 accumulate to about 0.15 x sqrt(6) = 0.37 (DERIVED). That is about 2.4 times Hengen's 15%. If
  the motion were directional, the gap would grow toward 0.9.

### 1.4 A systematic drift on top (MINE; consistent with the data, not directly measured)

- **The two statistics differ.** S and O1 drive the time average of ln rbar (18-s sensor) to ln r*. r*, however, is
  a whole-day arithmetic rate on S1 and then follows the arithmetic snapshot rbar.
- **Jensen gap.** For a bursty cell, the time average of ln rbar lies below ln(mean rate) (Cannon and Miller 2017:
  <f(r)> is not f(<r>) for nonlinear f, SET4 VERIFIED). The controllers then see "too slow", lower set 4 and raise H.
  The mean rate rises and r* follows: a ratchet.
- **Data that fit:**
  - Ensemble time-weighted e median -0.19 (SHOWN o1_weighting_log).
  - The set-4 median falls every day: 0.957 to 0.841 (SHOWN). H p50 rises 1.008 to 1.060 (SHOWN).
  - r* p95 rises 1.576 to 2.292 Hz over days 2 to 8, ln 1.454 / 6 = 0.062 per day (DERIVED).
  - Ensemble waking rate rises 1.020 to 1.412 Hz, ln 1.384 / 6 = 0.054 per day (DERIVED). The two rates match.
  - The reader (fixed set point r_spont 1.5 Hz, the same log controller) settled (|delta ln H_bg| 0.012 to 0.027) but
    its layer means sit 39% and 29% above target (SHOWN, P24). That is the same gap, with no tracking to ratchet it.
- **Not measured.** Per-cell time averages of ln rbar against the day-mean rate were not saved. Section 4 adds that
  log.

### 1.5 Plain answer

**Yes, the settling design itself is the cause.** r* chases an 18-s end-of-day snapshot and has no anchor. S and O1
are not the main source of the motion: they pull rbar toward r*. They do take part in the ratchet of 1.4, because
they zero a different statistic from the one r* tracks. Freezing r* (or giving it a fixed constant) removes the
motion by construction. Defining r* in the controllers' own statistic removes the ratchet.

---

## 2. Redesign options (three; each from verified literature and measured model facts)

### 2.0 Measured facts every option must face

| Fact | Value | Tag |
|---|---|---|
| Single-cell G_S 10th/50th/90th | 6.90 / 9.97 / 13.68 (G_ref,S 13.68) | SHOWN fg.json |
| Single-cell G_I (normalised) 10th/50th/90th | 1.24 / 2.36 / 4.36 (G_ref,I 4.36); r_I,ref 9.75 Hz | SHOWN fg.json |
| Common-mode G_I, per-cell median | 0.346 (refs), 0.366 (held 103); 0.346 / 2.357 = 0.15 of single-cell | SHOWN fg.json; DERIVED ratio |
| Population G_I,pop (mean over 800 cells of per-cell log secants, i4cm+-) | 0.365, 0.361 (refs; mean 0.363), 0.396 (103) | DERIVED from f2_*_i4cmp_i4cmm.json, floor 7.3 counts |
| Population G_S,pop (same, all+-) | 0.884, 0.902, 0.895 (mean of refs 0.89) | DERIVED from f2_*_allp_allm.json |
| kappa_S, kappa_O1 per day | 1 / (13.68 x 2) = 0.0365; 1 / (4.36 x 1) = 0.229 | DERIVED (SHOWN hp.json kappa_s 0.0365) |
| **Common-mode loop now** | 0.0365 x 0.89 + 0.229 x 0.363 = 0.033 + 0.083 = **0.116 per day (8.6 d)**. The hand-back returns O1's part at tau_H 2 d, so in the long run S's 0.033 per day (about 30 d) carries the mode | DERIVED, MINE |
| Biology for population return | Hengen 2013/2016: about 3 to 4 d from nadir; Torrado Pacheco 2021: about 2 d; pFS about 1 d | LIT VERIFIED |
| R9 starvation | ln H paired half-difference 0.0706 (day 2) to 0.0344 (day 8): ln(2.05) / 6 = 0.12 per day. O1 and hand-back of opposite sign every day (H+: +0.68, +0.14, +0.10 mV; -0.27, -0.22, -0.17 mV) | SHOWN hp.json; DERIVED rate |
| R10 no closure, set 4 drifting down | set-4 p50 0.957 to 0.841 by S8; CA3 0.425 to 0.508 Hz | SHOWN |
| Q7a (no package) | Vogels r_eff / r0 median 0.21 to 0.51 on retained cells (biased sample) | SHOWN D42R |
| Ensemble members at 800 cells | 103 of 800 CA3 cells (13%) | SHOWN f2 "ens" |

Q7a's consequence, common to all options: set 4 must not regain a Vogels term with a per-cell r0 as a homeostat. In
every option the Vogels path stays overwritten, as now (PLAN 1.1, VERIFIED).

### Option A: fixed set point plus one master regulator per cell (O'Leary 2014; Hengen 2016)

- **Mechanism:**
  - r*_i is fixed after a sensing period (see 2.4).
  - One integrator per cell: m_i += kappa_m (t / T_w)(ln r*_i - ln max(rbar_i, floor)).
  - Two slaved effectors: ln H_i = m_i and ln(w4 factor_i) = -beta m_i.
  - No hand-back, no w*.
  - O'Leary prints that "a single master regulator pathway is preferable", and that two regulators with different
    targets wind up (LIT VERIFIED).
- **Parameters:**
  - beta is a declared split. Nothing in print gives it: Joseph and Turrigiano find no inhibitory change, while Xue
    2014 finds IPSCs at 27% after Kir2.1 and 2.2 to 2.7-fold after NaChBac. At beta 1, p90 of (G_S + G_I) is 17.11
    (DERIVED from 158 ref cells).
  - kappa_m = 1 / (17.11 x 2) = 0.0292 per day.
- **What it fixes:**
  - R9 starvation: one state, so no line of fixed points and no hand-back to undo it.
  - r* motion: frozen.
  - The ratchet, if r* uses the controller's own statistic.
- **What it does not fix:**
  - The common mode becomes 0.0292 x (0.89 + 0.363) = 0.037 per day, about 27 days (DERIVED). That is worse than now,
    and about 7 to 13 times slower than Hengen's 2 to 4 days.
  - Anti-windup is needed: stop integrating while H is at a bound.
- **Cannot claim:** a printed master pathway that includes inhibition. CaMKIV links excitatory scaling and intrinsic
  excitability, not inhibition (Joseph and Turrigiano 2017).

### Option B: fixed set point, per-cell S, circuit-level inhibitory controller (Hartman 2006; Joseph and Turrigiano 2017; Hengen 2013; Ma 2019)

- **Mechanism:**
  - r*_i is fixed (2.4).
  - S per cell, unchanged in form and gain (D34 item 3, kappa_S 0.0365). Cell-autonomous excitatory scaling through
    somatic Ca2+ and CaMKIV is supported: Ibata 2008 (abstract), Goold and Nicoll 2010 (CA1, 0.48 AMPAR at 24 h).
  - **Per-cell O1, the hand-back and w* are removed.**
  - One population inhibitory factor: per waking window, E_pop = the mean over CA3 cells of (ln max(rbar_i, floor) -
    ln max(r*_i, floor)), held for the window. At the window's end every set-4 weight is updated:
    w4 <- clip(w4 x exp(kappa_pop (t / T_w) E_pop), 0, 15).
  - E_pop is the exact average of S's own errors, so where every cell sits at r*, E_pop = 0 too. There is no target
    mismatch and so no wind-up.
- **Parameters:**
  - kappa_pop = 1 / (G_I,pop x tau_I) = 1 / (0.363 x 1) = 2.75 per day (DERIVED). This is the owner's common-mode
    input: R7 reports 0.15 of single-cell, and the population mean secant is 0.363.
  - tau_I 1 day: pFS back by MD2 (Hengen 2013); inhibition recovers 24 h ahead of excitation (Ma 2019) (LIT VERIFIED).
- **Arithmetic:**
  - Population loop: 2.75 x 0.363 + 0.033 = **1.03 per day** (1.12 on held-out 103, from 0.396 / 0.363 x 1 + 0.033;
    DERIVED).
  - No-resonance bound 2 per day: inside. Sampled margin 1.03 x 8.91 / 72.4 = 0.127, against 0.25: inside (DERIVED).
  - Differential modes are carried by S alone: K = G_S,i / 27.4, median 0.36 and p90 0.50 per day, a time constant of
    2.7 days at the median (DERIVED). That is inside the biological 2 to 4 days.
  - A steady plastic drift of about 2.6% a day (R10 CA3 0.425 to 0.508 over 7 days, ln 1.195 / 7 = 0.025, DERIVED)
    would leave an offset of about 0.025 / 1.03 = 2.5% (MINE, ramp lag of an integral loop).
- **What it fixes:**
  - R9 starvation: no per-cell second integrator.
  - The per-cell line of fixed points (Cannon and Miller: one controller per cell).
  - r* motion and the ratchet (2.4).
  - The slow common mode (8.6 to 30 days becomes about 1 day).
  - The set-4 drift: set 4 can move only as one common factor.
- **Risks:**
  - At the population level, S's mean and the inhibitory factor null the same error, so the population E/I split has a
    neutral line. It is driven only by S's common mode (0.033 per day), so it drifts slowly. Report mean ln H daily.
  - Every set-4 synapse stays equal, because they start at 3.0 mV (SHOWN 1.000/1.000/1.000). There is no per-cell
    inhibitory differentiation.
  - Peng 2010's asymmetry (per-cell upregulation within 4 h, 1.21 at 4 h and 1.28 at 12 h) is **not** added in stage
    1. A half-wave per-cell integrator on noisy e ratchets upward: with E[max(0, e)] about 0.4 x SD and SD 0.3 to 0.5,
    the drift is about 0.12 to 0.2 x kappa_up per day (MINE). It would need its own leak or target and its own literature
    check.
- **Cannot claim:**
  - CA3 data (NOT FOUND in LIT).
  - A printed sensor for the network signal (NOT FOUND).
  - Xue 2014's in vivo per-cell matching, which contradicts a purely circuit-level form.
  - The population error as a printed quantity (design choice).

### Option C: controllers on different statistics (Cannon and Miller 2017; Lakhani 2024; Ma 2019; Liu 1998)

- **Mechanism:**
  - Slow per-cell S on the cell's mean rate. Its sensor is a DC-like day integral (Liu's D sensor "monitors ... the
    long-term average").
  - A second controller on a different statistic, the in-event rate. Lakhani's SRWB recovered over about 3 to 9 h in
    culture and under 1 to 2 h in spinal cord, while the overall rate did not recover. It acts over hours, **not within
    one event** (LIT VERIFIED).
  - The second controller's sensor would be calcium-like and nonlinear, as in Liu's F and S sensors (tau 0.5/1.5 ms,
    50/60 ms) or Zenke 2015's quartic burst term. Its effector would be set 4 during events, or a per-cell
    excitability term.
  - The two targets are fixed at sensing. Theorem 2 needs different curvature or statistics and a sign condition. The
    fixed point then pins both statistics.
- **Parameters:**
  - Mapping 1 waking day = 72.4 s, about 16 waking h (D34 mapping, MINE): 3 to 9 h is 72.4 x 3 / 16 = 13.6 s to
    72.4 x 9 / 16 = 40.7 s of waking plastic time (DERIVED).
  - The 2x2 cross gains (H and w4 onto mean and in-event rate) are not measured. A new R7-type run is needed:
    about 54 min and 0.22 EUR on neura-1 (SHOWN D42R R7 session cost).
- **What it fixes:** the line of fixed points and the starvation, with no tie-break, if the gain matrix is well
  conditioned.
- **Risks:**
  - The in-event rate exists only for 103 of 800 cells (13%, SHOWN), so it is undefined for 87%.
  - For ensemble cells the in-event and mean rates move together, so the matrix may be near singular: the slow mode
    returns.
  - Liu's three-sensor model failed in 10% of runs. O'Leary warns windup "can still occur" with several signals.
  - It does not address the common mode.
- **Cannot claim:** Lakhani's sensor and effector, which are not identified ("It remains unclear how the increase in
  SRWB is sensed"); hippocampal or in vivo data; CA3.

### 2.4 The set-point question (applies to A, B and C)

| Choice | What it gives | Arithmetic (MINE, scratch, stationary Poisson cells) | Literature |
|---|---|---|---|
| **Frozen after a fixed sensing period, in the controller's own statistic** (recommended): r*_i = exp(time-weighted mean of ln max(rbar_i, floor)) over the sensing day's waking windows | No motion; no Jensen ratchet; the fixed point is the sensing state | 1 sensing day: median |ln r* / r_true| 0.105 for cells above 0.1 Hz (73% of cells); 3 days 0.071; 6 days 0.048 | Hengen 2016 (return to own baseline, about 15%); O'Leary (fixed constants); Styr (separate from compensation) |
| Slow per-cell constant: r* tracks the day-mean count with tau 6 days | Median |delta ln r*| 0.022 to 0.029 a day (passes 0.06); about 0.06 over 6 days as a walk | as left | No printed tracking mechanism; Keck warns against fast re-setting; Styr allows slow metabolic tuning |
| Current tracking of an 18-s snapshot | 0.087 to 0.097 a day even for stationary cells; 0.15 to 0.22 measured | as left | none |

- **Sensing day.** rbar starts at 0 on S1 (VERIFIED: np.zeros) and warms up with T_s 18.1 s, so S1's time average
  of ln rbar is biased low.
  - The S1 bias left after excluding the first 2 T_s: about -(T_s / 36.2)(e^-2 - e^-4) = -0.059 (DERIVED), on only
    36 s of data.
  - Proposal: **S1 is a warm-up day and S2 the sensing day**, both with the slow rules at gain 0. The rules then run
    from S3, and settling is still at most S8 (decision 2).

---

## 3. Recommendation: Option B, staged

1. **Stage 1 (this entry): Option B with the frozen set point measured on S2.** It uses gains already measured
   (G_S from R7 unchanged; G_I,pop computed by the analysis from the stored R7 files, no new simulation). Each piece
   has a verified source. It is the only option of the three whose arithmetic fixes all four measured failures:
   - R9 starvation;
   - R10 r* motion;
   - the R10 ratchet and set-4 drift;
   - the slow common mode, 30 days down to about 1.
2. **Stage 2 (own entry, only if stage 1 passes and the owner wants per-cell E/I matching):** Xue 2014's per-cell PV
   matching, or Peng's upward asymmetry, with a leak or target. Literature step on its windup first.
3. **Stage 3 (own entry, later):** Option C's in-event controller with a calcium-like sensor, if the ensemble cells'
   burst statistics drift while their mean holds. This needs the 2x2 gain run first. Q1's deliverable maps here.

Why not A: it fixes starvation, but its common mode would run at about 27 days (DERIVED), the measured failure Harnack
2015 predicts for strong recurrence ("the stronger the network recurrence, the slower the homeostasis has to be").
Why not C first: 87% of cells lack the statistic, the gains are unmeasured, and the printed sensor and effector are
unknown.

---

## 4. Checks and pilot for Option B (base: D42, 800 cells, D37, r_on 2.804, a0/params_d42_800.json; new switch pkg_v2 and a new parameter file written by the analysis)

**4.0 Gain derivation (analysis only, PC, seconds).** G_I,pop = the mean over the two reference seeds (101, 102) of
the mean over 800 CA3 cells of (ln max(n+, f) - ln max(n-, f)) / 0.2 from f2_*_i4cmp_i4cmm.json, with f = the count
floor (ms / 1000 / T_w). Seed 103 is held out and reported. The value is written to a new file
a0/params_redesign_800.json. params_d42_800.json is untouched.

**4.1 Build checks (gated; a fail stops and comes to the owner; "build check, not a result"):**
- check-gen (the kernel should be untouched: set 4 keeps o1_on with o1d = 1.0 exactly, so the Vogels path stays
  overwritten and w x 1.0 = w; the population factor is applied by the runner at window end).
- Switch-off identity: pkg_v2 off, D42 composition, 800 cells, seed 101, one plastic day equals D37's state hash
  05f01d09, V hash 2de13089 and 512,974 spikes (SHOWN D42R).
- D42 package replay: pkg_v2 off with the D42 package on reproduces R10's S1 and S2 daily records
  (settle_s101.json daily[0:2]) to every stored digit.
- Neutral settings: kappa_pop 0 leaves set 4 bit-unchanged while plastic (Vogels still overwritten); kappa_S 0 leaves
  H bit-unchanged; settling 0 days equals off.
- Unit checks: the population update against its closed form to 1e-12; r* from the S2 log-average against a direct
  computation; the new closure function on a synthetic series.
- D37 C2 holds in every run call.

**4.2 Single-cell check (h''), PC:**
- **Harness.** D34 (h) cell with 60 set-4 inputs at 3.0 mV, Poisson CA3i at r_I,ref, calibrated to 0.5 Hz (seed
  191,000). S on. Set 4 fixed: in a one-cell harness a population factor would be per-cell O1 again, so it is off.
- **First, measure the harness cell's G_S,cell:** a +-0.1 secant, R 8, 300 s each, seeds from 190,000.
- **Two kappa variants:**
  - (law) kappa_S = 1 / (G_S,cell x 2), which tests D34's law "a cell at G_ref returns e-fold in tau_rec": **gated**;
  - (net) kappa_S 0.0365: report-only.
- **Pairs.** H exp(+-0.1) at w4 3.0, and w4 x exp(+-0.1) at H 1. Noise blocks from 192,000, own read seeds from
  194,000. 8 days, rules from day 2, reads of 300 s on days 6 and 8.
- **Gated: the first pair of each type (4 runs).** Pass per pair:
  - (i) the pair's geometric-mean day-6 read within 20% of 0.5 Hz;
  - (ii) the paired log-read half-difference |ln(r+ / r-)| / 2 under ln 1.2 = 0.182;
  - (iii) paired overshoot of ln H at most 25% of its start;
  - (iv) ln H never at a bound.
- **Why paired statistics (owner's read-noise point):**
  - R9's settled w4 reads give a per-run SD of about 11.5% (SD of 0.517, 0.463, 0.583, 0.493, 0.403, 0.417, 0.483,
    0.467 Hz, DERIVED). The Poisson part is 8% (150 spikes). The rest is controller wander (stationary SD of ln H
    0.008 to 0.010 x G, SHOWN).
  - A per-run 20% band passes about 0.90 per run even when settled, so 0.90^4 = 0.66 over 4 runs. The paired forms
    have SD 0.115 / sqrt(2) = 0.081.
- **Report-only:** 5 more pairs per type, the (net) variant on the same seeds, and daily ln H, rate, reads.

**4.3 Settling pilot (R10 type), PC:**
- **Design.** Nursery 9003, centre. S1 warm-up, S2 sensing (slow rules at gain 0), r* frozen at the end of S2. S, the
  population controller and R1 from S3. At most S8. D24b runaway stop.
- **Seeds.** 101 gated, 103 report-only, run in parallel.
- **Closure (decision 3):** the first day from S4 that closes the second of two consecutive days, each with:
  - |E_pop,day| (time-weighted day mean) under 0.06;
  - median over cells of |delta ln H| under 0.06;
  - population CA3 rate change under 5% (unchanged);
  - reader median |delta ln H_bg| under 0.06 (unchanged).
  - No closure by S8 is a W8 failure and stops D33.
- **Saved (owner ruling):** the full daily per-cell record out["pkg"]["daily"] (rbar, r*, waking rate, H, the set-4
  mean per post, the population factor's daily amount per post). Added: per cell per day, the time-weighted mean of
  ln max(rbar, floor) and the day-mean rate, which measures the Jensen gap of 1.4 directly.
- **Report-only:** distributions as in R10, mean ln H and the population factor by day, the ensemble/other ratio, T1
  under D39 after closure (no claim, D41 item 4).

---

## 5. Predictions and costs

### 5.1 Predictions (ESTIMATE unless tagged; each scored MATCHED or MISSED; a miss triggers the literature step)

| # | Check | Prediction | P |
|---|---|---|---|
| N1 | 4.1 all build checks pass first try | yes | 0.8 |
| N2 | 4.0 G_I,pop (refs) | 0.36 +- 0.02 (scratch 0.363) | 0.9 |
| N3 | 4.0 held-out 103 K_pop = kappa_pop x G_I,pop(103) + 0.033 | 0.8 to 1.25 (scratch 1.12) | 0.85 |
| N4 | 4.2 G_S,cell | 5 to 16 | 0.7 |
| N5 | 4.2 (law) gated pairs both pass | yes. Residual after 5 rule days at K 0.5: exp(-2.5) = 0.082 x about 0.6 to 0.76 = 0.05 to 0.06 in ln, against a 0.182 bound (DERIVED) | 0.75 |
| N6 | 4.2 (law) report-only pairs passing | at least 8 of 10 | 0.6 |
| N7 | 4.2 (net) H pair passes | no, if G_S,cell < 10. K = 0.0365 x G_S,cell; at 7.6 that is 0.28, leaving exp(-1.4) = 0.25, so 0.19 in ln (DERIVED) | 0.65 (fail) |
| N8 | 4.2 paired overshoot 0, ln H never at a bound | yes | 0.9 |
| N9 | 4.3 seed 101 closes by S8 | yes | 0.6 |
| N10 | 4.3 seed 101 closes S4 to S6 | yes | 0.4 |
| N11 | 4.3 CA3 rate at closure (or S8) within +-10% of its S2 rate | yes (ramp lag about 2.5%, MINE) | 0.7 |
| N12 | 4.3 population set-4 factor at S8 | 0.75 to 1.33, above 1 (plastic drive is upward) | 0.7; above 1: 0.6 |
| N13 | 4.3 H 5th/95th at S8 within 0.8 to 1.25; H at bounds under 5% | yes | 0.8 |
| N14 | 4.3 mean ln H drift S3 to S8 (neutral line) | under 0.05 | 0.7 |
| N15 | 4.3 ensemble/other ratio at S8 within +-15% of S2's | yes (R10: ensemble +48%, others +10%, under the old design) | 0.5 |
| N16 | 4.3 Jensen gap, median over ensemble cells of ln(day-mean rate) - time-mean ln rbar | at least 0.15; larger than for other cells | 0.65; 0.75 |
| N17 | 4.3 reader layer means at S8 (unchanged reader) | still 20% to 45% above r_spont (same gap) | 0.7 |
| N18 | 4.3 seed 103 closes by S8 (report-only) | yes | 0.55 |
| N19 | 4.3 daily per-cell record saved and complete for every settling day | yes | 0.95 |
| N20 | 4.3 runaway stop not triggered | yes | 0.9 |
| N21 | Stage 1 passes overall (N1, N5, N9) | yes | about 0.45 (0.8 x 0.75 x 0.6 = 0.36 if independent; they are positively correlated) |
| N22 | Under the old design, frozen r* alone with per-cell O1 and the hand-back kept would still miss R9 | yes (starvation is structural, PLAN 1.3) | 0.8 |

### 5.2 Costs and machines (arithmetic; PC rules: 800-cell jobs about 330 MB each, SHOWN memory; one S10c job at a time does not bind here)

| Step | Arithmetic | Machine | Wall | Money |
|---|---|---|---|---|
| Entry text into DEVIATIONS (after approval) | ESTIMATE | builder | 10 to 15 min | 0 |
| Build (runner switch, population factor, S2 sensing, closure, logs, units) | ESTIMATE | PC | 60 to 90 min | 0 |
| 4.0 gain derivation | 6 file reads | PC | under 1 min | 0 |
| 4.1 checks | 4 one-day runs at 66 to 102 s (SHOWN PLAN) plus a 2-day replay at 999 / 8 = 125 s per day, so 250 s (DERIVED from R10 999 s); in parallel x1.2 (ESTIMATE): 250 x 1.2 = 300 s, plus check-gen and units about 60 s | PC | about 5 to 6 min | 0 |
| 4.2 single cell | R9: 24 runs x (8 x 72.4 + 2 x 300 + 2) = 24 x 1,181 = 28,344 sim s in 450 s on 8 processes, so 63 sim s per wall s (DERIVED). G measure: 2 x 8 x 300 = 4,800 sim s / 63 = 76 s. Two variants x 24 runs: 2 x 450 = 900 s. Total 976 s | PC, 8 processes | about 16 min | 0 |
| 4.3 pilot | 999 s per seed (SHOWN R10), 2 seeds in parallel x1.0 to 1.2: 999 to 1,199 s | PC, 2 processes | 17 to 20 min | 0 |
| Reviews | 3 stops x 5 to 10 min | auditor | 15 to 30 min | 0 |

- **Totals:**
  - Compute and checks: lower 1 + 5 + 16 + 17 = 39 min, upper 1 + 6 + 16 + 20 = 43 min.
  - With reviews: 39 + 15 = 54 to 43 + 30 = 73 min. With the build and entry text: 54 + 60 + 10 = 124 to
    73 + 90 + 15 = 178 min, about **2.1 to 3.0 h** (DERIVED).
  - **0 EUR.**
- **Cloud rule:**
  - The pilot is 2 single-threaded jobs, so neura-1 gives no speed-up.
  - The single-cell step would fall from 16 min to about 16 x 8 / 16 = 8 min, plus 7 setup and 2 guard, so it saves
    nothing.
  - Under the 20-minute rule this is PC. The owner's "long runs on the server" rule is for long runs; 20 min is the
    size R10 ran on the PC.
  - If the owner still wants the pilot on neura-1: 7 + 2 + 17 to 20 = 26 to 29 min x 0.2452 / 60 = **0.11 to 0.12 EUR**
    (DERIVED). Under 1 EUR.
- **Durations after approval:**

| Step | Duration |
|---|---|
| Entry text | 10 to 15 min |
| Build | 60 to 90 min |
| 4.0 + 4.1 | 6 to 7 min |
| Review 1 | 5 to 10 min |
| 4.2 | about 16 min |
| Review 2 | 5 to 10 min |
| 4.3 | 17 to 20 min |
| Report | 5 to 10 min |
| **Chain** | **2.1 to 3.0 h** |

Chain arithmetic: lower 10 + 60 + 6 + 5 + 16 + 5 + 17 + 5 = 124 min; upper 15 + 90 + 7 + 10 + 16 + 10 + 20 + 10 =
178 min (DERIVED).

Then, per the owner's order: the D40 lesion suite draft (Q8).

---

## 6. Open decisions for the owner (four)

| # | Decision | Options | Recommendation |
|---|---|---|---|
| 1 | Which option for stage 1 | A master regulator; **B** circuit-level inhibition with per-cell S; C split statistics | **B**. It is the only one whose arithmetic fixes starvation, r* motion, the ratchet and the slow common mode with gains already measured. A leaves the common mode at about 27 days. C lacks the statistic for 87% of cells and its gains are unmeasured |
| 2 | How r* is fixed | (a) frozen after S2, in the controllers' own log-average statistic, with S1 as warm-up; (b) frozen after S1 (warm-up bias about -0.06, MINE); (c) a slow per-cell constant, tau 6 days on day-mean counts | **(a)**. It has no motion, no ratchet and no warm-up bias. It matches Hengen's return to own baseline and O'Leary's fixed target. Cost: one rule-free nursery day, so 6 rule days within S8 |
| 3 | The closure rule with a frozen r* (a gate change) | replace median |delta ln r*| < 0.06 with |E_pop,day| < 0.06 and median |delta ln H| < 0.06, keeping the 5% rate and H_bg rules and the S8 limit; or keep the old rule (trivially met with a frozen r*) | **Replace.** The old statistic measures sensor noise, and with a frozen r* it measures nothing. Same 0.06 number, same Hengen origin |
| 4 | Which single-cell variant gates | (law) kappa from the harness cell's measured G; (net) the network kappa 0.0365 (R9 form) | **(law) gated, (net) report-only.** D34 declared the law at G_ref. A cell below p90 is slower by design, which R9 mixed with the law. The paired statistics keep read noise from failing a settled cell (0.90^4 = 0.66 per-run against about 0.95 per gated pair) |

---

## 7. What this entry cannot claim

- **CA3-specific values.** Every time constant is borrowed from cortex or culture. Per-cell, multi-day CA3 set-point
  precision is NOT FOUND (LIT).
- **That the population error is a printed signal.** No sensor for it is printed (LIT 5, NOT FOUND).
- **Measured mechanisms.** The Jensen ratchet (1.4) and the non-Poisson share of the sensor error (1.2) are MINE and
  consistent with the data, not measured. N16 and N17 test them.
- **The noise figures.** The scratch numbers (0.09 floor, 0.105 one-day precision) come from stationary Poisson cells
  with a matched rate distribution, not from the model.
- **Gains away from the S1 operating point.** They hold only near it (D34 item 9).
- **Xue 2014's per-cell inhibitory matching.** It is absent by construction in stage 1.
