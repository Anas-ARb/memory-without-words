# D31 to D33: declarations for the stability package (P-A), R1's reader background and the sensitivity map (neuro-auditor, 2026-11-01)

Text only. Read only, except this file and PIECES.md (notes added to the last column of rows 44, 104 and 105; no new
row). No code, run, config or git change. No world-1 sealed recall file opened. No .env or secret file read. The
project venv was used only to read JSON and for arithmetic; the two papers were fetched from Nature's supplementary
store, Elsevier's supplementary store and the Buzsaki lab's public PDF page, with scripts in my scratchpad. No email
or personal data sent anywhere.

_Stage A0. Mechanism only, synthetic data. Not a Stage A result. These declarations license nothing (D11) and read no
recall score._

Owner decision (2026-11-01), verbatim: "Approve P-A; draft D31 to D33 as declarations, text only. One addition: in M1,
M2 and the confirmation, report per day (report-only, not a read score) the excitatory weight retained by planted or
BTSP-potentiated synapses relative to the day they formed, with the design's predicted -5 to -13% per day as the
prediction to score. No exemption of memory cells from scaling. P-B at the M1 centre only, as designed. Read Isomura
2006 and the Schmidt-Hieber supplement for layer V values before declaring R1."

Base: audits/2026-11-01_stability_package_design.md (commit bf1da84). Where this file and the design differ, this file
wins, and every difference is listed in section 0.2.

Marks: SHOWN (read in a source today, or recomputed from project files), INFERRED, ESTIMATE, NOT VERIFIED.

---

## 0. Before the declarations

### 0.1 Step 1: layer V values (owner: read before declaring R1)

**Isomura et al. 2006 (PIECES row 105).** Full text (article pages 871 to 882) and the Supplemental Data (Elsevier
mmc1.pdf) read today.

| Value | EC layer V | EC layer II / III (for the event cells) | Where |
|---|---|---|---|
| Preparation | rat, sharp electrodes, urethane (with or without ketamine/xylazine), slow oscillation | same | Methods p. 880 to 881; Suppl. Table 1 |
| n | 7 (table); 8 in Fig. 1 | 6 / 13 | Suppl. Table 1; text p. 872 |
| Resting Vm (mean +/- SD) | -65.7 +/- 6.0 mV | -67.5 +/- 5.0 / -66.2 +/- 7.3 mV | Suppl. Table 1, p. 1 |
| Spontaneous rate, hippocampal theta | 3.03 +/- 5.05 Hz | 2.42 +/- 2.38 / 2.56 +/- 2.28 Hz | Suppl. Table 1 |
| Spontaneous rate, non-theta | 3.24 +/- 4.88 Hz | 2.91 +/- 2.37 / 2.67 +/- 3.91 Hz | Suppl. Table 1 |
| Input resistance | 55.3 +/- 7.6 MOhm | 31.6 +/- 8.58 / 59.6 +/- 17.4 MOhm | Suppl. Table 1 |
| Up and Down Vm | all 8 layer V cells bimodal; DOWN to UP shift median about 11 to 12 mV; example cell DOWN about -65, UP about -57 mV | layer II smallest shift | Fig. 1D, 1F, 1G (read off the plots; no printed values) |
| Vm SD outside events | **not given** ("large variance in the UP and small variance in the DOWN states", text p. 873) | not given | |

**Schmidt-Hieber and Hausser 2013 supplement (PIECES row 104).** Supplementary PDF read today; main text not
reachable (paywalled).

| Value | Stellate (layer II) | Putative pyramidal (n 105) | Confirmed pyramidal (n 6; 4 in II/III, **2 in layer V**) | Where |
|---|---|---|---|---|
| Preparation | awake head-fixed mice in VR, whole-cell | same | same | |
| RMP | -62 +/- 1 mV (n 26) | -63 +/- 1 mV | -65 +/- 5 mV | Suppl. Fig. 4 legend, p. 5 |
| Rin | 34 +/- 3 MOhm | 108 +/- 4 MOhm (n 104) | 124 +/- 24 MOhm | same |
| Spontaneous rate | 0.3 +/- 0.1 Hz (n 16) | 3.7 +/- 0.6 Hz (n 33) | 4.9 +/- 1.8 Hz (n 5) | same |
| Out-of-field Vm SD | **not given** | not given | not given | |

- The error convention is not printed in the supplement. Given n 105 and +/- 1 mV, it must be SEM (INFERRED).
- No layer V cell is reported separately: the 2 layer V pyramidal cells are pooled with 4 layer II/III cells.

**What changes in R1 (stated).**

1. **r_spont is revised: centre 1.0 Hz to 1.5 Hz; map 0.5, 1.0, 2.0 Hz to 0.75, 1.5, 3.0 Hz.**
   - Layer V rates are skewed (SD above the mean). A log-normal with Isomura's layer V mean and SD has a median of
     1.56 Hz (theta) and 1.79 Hz (non-theta) (ESTIMATE arithmetic: median = mean / sqrt(1 + CV^2)).
   - The same arithmetic gives 1.73 to 2.26 Hz for layers II and III, and the awake LEC unit medians are 0.8 to 1.6 Hz
     (Soma 2023, row 103). So one centre serves EC5 and the event cells.
   - The high level, 3.0 Hz, sits at the layer V means (Isomura 3.0 to 3.2 Hz anaesthetised; Schmidt-Hieber awake
     pyramidal 3.7 to 4.9 Hz, layers pooled). The low level, 0.75 Hz, sits at Soma's trained LEC median (0.8 Hz).
   - Limits: Isomura's rates are anaesthetised (although Table S1 finds them no different in theta and non-theta
     periods), and n is 7.
2. **sigma is kept: centre 2 mV, map 1, 2, 4 mV. The gap stays marked.** Neither source gives a layer V Vm SD outside
   events. The anaesthetised Up-Down shift (about 11 to 12 mV) would give a two-state SD near 6 mV, but that is a
   sleep-like state and is not used for the waking background.
3. **W9's rate band changes with it** (it was 0.4 to 2.4 Hz, which the 3.0 Hz level would fail by construction): see
   D33 item 5.

### 0.2 Differences from the design, found while drafting (each is in the declarations)

1. **The reader's mean must not be set by scaling the shot noise (design 4.3 corrected).** If H_bg multiplies the
   background excitatory synapses, the fluctuation moves with the mean. At sigma 2 mV the mean shift needed for
   r_spont (about 9 to 10 mV) needs H_bg about 1.9 and raises sigma to 2.5 mV (+27%, over W9's 25%). At sigma 1 mV it
   needs H_bg about 5.5, outside the [0.5, 2] bounds (ESTIMATE arithmetic below). D32 therefore uses a balanced E/I
   Poisson pair for sigma (zero net mean) plus a mean depolarisation D_i, initialised from (sigma, r_spont) by
   Brunel 2000's stationary rate formula and multiplied by H_bg in settling.
2. **M1's base circuit is D21 at D16 sizes, not D13.** R1 acts on EC5 and the event-cell route (D14, D16), and the
   owner's retention report needs BTSP-potentiated synapses. D13 has neither. S10cCircuit at D16 sizes with
   params_d21's values equals D21Circuit (D24 build check, results/s10c_retune/check_build.json, SHOWN).
3. **The product form covers every place the excitatory rules read w0.** The design scaled the sum target, the decay
   target and the cap. BTSP's Wmax term (Wmax x w0) and the pair-STDP step (a x 2 w0) also read w0. Under w = rho x H
   (Toyoizumi 2014), all of them read w0 x H. Otherwise a scaled-down cell would potentiate by the unscaled amount.
4. **Background events are drawn as Poisson counts per step.** The kernel's present drive draws one Bernoulli event
   per step, which caps an aggregate input at 4,000 Hz. The balanced pair at sigma 4 mV needs about 10,100 Hz.
5. **The settling anchors track.** During settling the hand-back anchor w*_k tracks the cell's own set-4 weight in
   the same way as r*_i, and freezes at closure with it. A fixed anchor at the start weight would pull set 4 back
   to the A3 axis level and defeat A3's test.
6. **Nursery weights are carried into life.** L0 and any plant are therefore defined against the closure snapshot.
7. **P-B is run at the M1 centre only** (owner). The design's optional P-B arm in the 48-day run is not run.

Arithmetic for item 1 (ESTIMATE; LIF tau 20 ms, ref 2 ms, threshold -50, reset -62, rest -65; current-based
exponential synapses, tau_e 5 ms, tau_i 8 ms):
- peak PSP per mV of jump: 0.1575 (E), 0.2172 (I); so J_E 0.131 mV is a jump of 0.832, and J_I 0.45 mV a jump of 2.072.
- mean per input spike: 0.832 x 5 ms = 4.16e-3 mV s (E); 2.072 x 8 ms = 1.658e-2 mV s (I).
- variance per input spike (integral of PSP squared): 3.46e-4 mV^2 s (E); 4.91e-3 mV^2 s (I).
- balanced pair (zero net mean): lambda_I = 0.251 x lambda_E; sigma^2 = lambda_E x 1.58e-3. So sigma 1, 2, 4 mV needs
  lambda_E 634, 2,536, 10,145 Hz and lambda_I 159, 636, 2,545 Hz.
- mean depolarisation D0 above rest for r_spont (Brunel 2000 formula, white-noise approximation): at sigma 2 mV,
  D0 9.23, 9.86, 10.63 mV for 0.75, 1.5, 3.0 Hz; at sigma 1 mV, 12.1 to 12.9 mV; at sigma 4 mV, 3.4 to 6.1 mV.

---

## D31 (2026-11-01, before any code or run of it; no recall score): the stability package P-A, one set point per cell, O1 with hand-back, multiplicative synaptic scaling and a settling phase; P-B as a one-line variant at the M1 centre only

Design: audits/2026-11-01_stability_package_design.md, sections 2, 3, 7 and 8; differences in
audits/2026-11-01_d31_d33_declarations.md section 0.2; this entry wins. Owner decision (2026-11-01), verbatim:
"Approve P-A; draft D31 to D33 as declarations, text only. One addition: in M1, M2 and the confirmation, report per day
(report-only, not a read score) the excitatory weight retained by planted or BTSP-potentiated synapses relative to the
day they formed, with the design's predicted -5 to -13% per day as the prediction to score. No exemption of memory
cells from scaling. P-B at the M1 centre only, as designed. Read Isomura 2006 and the Schmidt-Hieber supplement for
layer V values before declaring R1."

Why (design verdict 1, SHOWN there): the S10c dip has two shown parts, a coincidence offset in set 4 (D29 ii) and an
excitatory shift of drive away from non-ensemble cells (D29 twin i, 4 of 4 seeds). O1 removes the first; only a
days-scale per-cell scaling can return drive to cells the excitatory side has taken it from. Two integral homeostats
on one cell must share one set point and need a rule for the E/I split (Cannon and Miller 2017, row 93); P-A's
hand-back is that rule.

**No memory or ensemble cell is exempted from scaling or from O1 (owner).** Every CA3 pyramidal cell, in or out of
any event ensemble, BTSP-potentiated or not, runs the same sensor, set point, O1 and scaling.

1. **Base and version.**
   - The package is built on two bases, each behind switches: D21 at D16 sizes (S10cCircuit with params_d21's
     values and the size fields at 800, 100, 12, 12, 36), for M1 and the 800-cell runs; and B01 at S10c
     (a0/s10c_grid/B01.json, sha256 139aab39...), for M2 and the confirmation.
   - New files only: cpm/circuit_pkg.py (PkgCircuit subclassing S10cCircuit), a0/pkg.py (runner on D27r's runner
     composition, with S10cRunner's slice re-derivation and D24b's runaway stop), and parameter files
     a0/params_pkg_800.json and a0/params_pkg_s10c.json (base plus the package fields). No frozen or earlier version
     file is edited. A new version under D11; its hash is recorded at build.
   - Switches (all absent or false reproduce the base): pkg_o1, pkg_scaling, pkg_handback, pkg_settle (with
     pkg_settle_max_days), r1_background (D32), relay_rule (D32).
2. **One sensor and one set point per CA3 cell (shared by O1 and scaling).**
   - T_w = 72.4 s, the waking plastic time of one lived day (SHOWN, r0's 144,720 ms over 2 days).
   - Sensor rbar_i: after every waking plastic window (visit window, D3 slot, rehearsal) of duration t with n_i spikes,
     rbar_i <- rbar_i + (n_i / t - rbar_i) (1 - exp(-t / T_w)). Frozen in sleep, its settle, probes, guard cues and the
     plasticity-off condition.
   - Set point r*_i: from settling (item 6), frozen at closure.
   - Error e_i = (r*_i - rbar_i) / max(r*_i, r_floor), r_floor = 1 / T_w = 0.0138 Hz (one spike per waking day). A
     declared guard, not a biology value.
3. **Rule I, O1 (replaces D13 item 2's Vogels form on set 4).**
   - At each CA3i spike, for each set-4 synapse k onto CA3 cell i: w_k += eta x 2 tau x (rbar_i - r*_i), eta 0.0616 mV
     (carried), tau 0.020 s; clipped to [0, 15] mV (carried). The quantity 2 tau (rbar_i - r*_i) is held per cell for
     the window, from the rbar_i at the window's start.
   - No update at CA3 (post) spikes and no use of the 20 ms post trace: the coincidence term is removed by
     construction (Vogels 2011's rate term only).
   - Gain 1 in waking plastic time from the first plastic day (settling day S2 and every lived day from day 1); gain 0
     in sleep (Hengen 2016, as D13); off in probes and in the plasticity-off condition. No lived-time decay on set 4
     (as D13).
4. **Rule P-A, the hand-back.**
   - Once per lived day, at the lived-time advance into the next day: for every set-4 synapse,
     w_k <- w*_k + (w_k - w*_k) exp(-1 day / tau_H), then clipped to [0, 15]. tau_H is rule S's (no new value).
   - w*_k: during settling it tracks (item 6.4); at closure it freezes at the synapse's settled weight.
   - **P-B** is this entry with item 4 removed (no hand-back, in settling or life). It is run only at M1's centre
     (D33). Nothing else differs.
5. **Rule S, multiplicative synaptic scaling of sets 1 to 3 onto CA3 (product form).**
   - Once per lived day, at the lived-time advance into the next day: H_i <- clip(H_i x exp(e_i x 1 day / tau_H),
     0.5, 2.0). tau_H centre 2 lived days (map 1 to 4; Turrigiano 1998, Keck 2013, Hengen 2013; Toyoizumi 2014's
     fits 4 to 8 days, of which 8 lies outside the map). H_i starts at 1.0.
   - Every place where the excitatory plastic rules read w0_k reads w0_k x H_post(k) (difference 3): the sum
     conservation target T_i,s = T0_i,s x H_i (s = 1, 2, 3); the lived-time decay target; the caps (w_max_factor x w0
     x H on sets 2 and 3, btsp_wmax x w0 x H on set 1); BTSP's Wmax x w0 term; the pair-STDP step a x 2 w0.
   - Relative weights are kept. Sum conservation (scale_rate 0.5 per window, carried) then moves the weights toward
     the new sums window by window.
   - Scope: the plastic excitatory sets onto CA3 only. DG to CA3 (fixed), CA3 to CA3i, the route and every other
     layer are not scaled (a declared departure from Turrigiano 1998, which scaled all of a cell's inputs).
   - Order at each advance: (1) P-A hand-back; (2) H update; (3) w0_eff, T, caps updated; (4) the existing lived-time
     decay toward w0_eff; (5) D18's BTSP reset. No slow update inside a probe, a guard cue or sleep.
6. **Settling phase (replaces r0's days 1 and 2).**
   1. **When:** before lived day 1 of the scored world. World-1 day numbers, ages, schedules and every test window are
      unchanged.
   2. **Nursery world:** the first world seed from **9001** upward that cpm/world.py builds without raising (D6h
      validity rule 1 only; no item minimums, since nothing is scored). Outside every D6h range (A0 from 11, Stage A
      from 2, hard limit 200). The chosen seed and its schedule hash go into TUNING_LOG before any settling run. It
      is never scored, never tuned on, and the same for every circuit seed.
      - Same encoder and daily schedule form (visit windows, D3 slots, rehearsal, sleep). Events at the nursery
        schedule's times and rate, with the group of each event drawn uniformly from the 9 groups by
        default_rng([circuit seed, 31, nursery day, event index]), independent of place (random pairings).
      - No guard cues and no probes in settling (nothing is read). Daily rates and the item 9 logs are recorded.
   3. **Plastic:** everything plastic in life: sets 1 to 3 (BTSP, the D21 gate, pair STDP), sum conservation,
      lived-time decay, O1, scaling, the R1 background's mean finding (D32). Fast feedback inhibition always on.
   4. **Day S1 is a sensor day:** O1 and scaling at gain 0; at its end rbar_i = r*_i = the cell's day-S1 waking rate,
      and w*_k = the set-4 weight. From day S2: all rules on, and once per day at the advance r*_i <- r*_i + (rbar_i -
      r*_i)(1 - exp(-1 day / tau_H)) and w*_k <- w*_k + (w_k - w*_k)(1 - exp(-1 day / tau_H)).
   5. **Closure:** settling ends on the first day from S3 on that closes the second of two consecutive days which both
      satisfy: median over cells of |delta ln max(r*_i, r_floor)| under 0.06 per day (ESTIMATE from Hengen 2016's about
      15% over 6 days, 0.15 / sqrt(6)); and the population CA3 waking rate changed by under 5% from the previous day.
      If day S8 ends first, settling ends there and the run is flagged "not stationary" (W8 fails; reported, not
      tuned).
   6. **At closure:** r*_i, w*_k and the reader's H_bg (D32) freeze; H_i and every weight carry into lived day 1 as
      they are (difference 6). The nursery's lived time does not count toward world-1 ages; the first world-1 advance
      applies decay as usual.
   7. **Snapshot:** the closure state (weights, H, r*, w*, H_bg, V, traces) is saved per circuit seed with its hash.
      One snapshot serves every arm sharing that circuit seed and point (B and T arms, controls, lesions).
   8. **Replaced:** the r0 window (istdp_r0_days), istdp_from_day 3 (now 1), D13's alpha_i, and D13b's per-cell r0
      logging (now r* logging, item 9).
   9. **L0 and plants:** the L0 lesion resets sets 1 to 3 to the closure snapshot, not to w0. Any plant (D10 form) is
      placed on top of the closure state with levels in units of w0_eff = w0 x H.
7. **Bounds and guards (declared, not biology):** set 4 in [0, 15] mV (carried); H in [0.5, 2.0]; r_floor; the closure
   thresholds; settling at most 8 days. Reported daily: the fractions of set 4 at 0 or 15 mV and of H at 0.5 or 2.0.
8. **Build checks (gated; each failure stops D31 until fixed behaviour-identically; nothing is read or tuned). PC,
   Below Normal, AION2 and Unreal closed, world 1, no truth label joined to any probe; outputs marked "build check,
   not a result".**
   - **(a) All switches off equals the bases, against named files:**
     - (a1) 800-cell path, seed 101, arms B and T: equal to results/d21/98c46746.../w1_s101_B.json and w1_s101_T.json
       (every probe, level, window record and day-1 rate), as D27r check 3.1.3.
     - (a2) 800-cell path, seed 101, day 1 state hash 63f0c662... (results/s10c_retune/check_build.json).
     - (a3) S10c path, B01, seed 101, lived days 1 to 4: day rates, cue means and cues under 5% equal
       results/s10c_retune/cloud/B01_s101_d4_summary.json to every stored digit.
     - (a4) D13's own path is not re-run: the package subclasses S10cCircuit, whose D13 parts were checked by D14 (a),
       D18 and D24 7.2.
   - **(b) Each rule at its neutral setting equals off (bit identical):** scaling switched on with tau_H infinite
     (H stays 1.0, and w0 x 1.0, T0 x 1.0 are exact); the hand-back switched on with tau_H infinite executes no update
     (w* + (w - w*) x 1.0 is not always exactly w in floating point, so the code skips it); settling with 0 days.
     O1 and R1 have no neutral setting; their checks are in (c).
   - **(c) Single-cell and unit checks (seconds each):**
     - O1: a CA3 cell with 120 set-4 inputs at r_I 8 Hz, post Poisson at rbar for 72.4 s: the mean change per synapse
       equals 2 eta tau r_I T_w (rbar - r*) within 5% at rbar/r* 0.8, 1.0 and 1.2; with post spikes locked 5 ms after
       pre spikes, the change equals the uncorrelated case within 5% (no coincidence term).
     - Hand-back: after n days with O1 off, w = w* + (w0 - w*) exp(-n / tau_H) to 1e-12 relative.
     - H: for a fixed sequence of rbar, H equals the closed form clip(prod exp(e_d / tau_H)) to 1e-12; bounds clip.
     - Product form: D19's single-cell harness with H set to 1.3 reproduces D19's anchors in W = w / (w0 H) (2.1386;
       1.9443, 1.9554, 1.9789, 2.0698) to 1e-9; one _scale call moves a cell's set sums to T0 H x 0.5 + sum x 0.5
       before clipping, to 1e-12.
     - Settling bookkeeping: on a synthetic rate series the tracking r* and w*, and the closure day, equal a direct
       computation exactly.
   - **(d) 800-cell settling pilot, seed 101, centre:** settling closes within 8 days. Reported: closure day, r*, H,
     w* and set-4 distributions, the fractions at bounds. A failure to close is a W8 failure at the centre and stops
     D33 (the map does not start).
9. **Logging (replaces D13b's, report-only):** per day and per CA3 cell: rbar, r*, waking rate, H, e; per post cell the
   set-4 mean, inputs at 0, the hand-back amount and the O1 amount of the day; the set-1 to set-3 sums against their
   targets; plus D33 item 7's retention record (owner's addition). No random draw is added by logging.
10. **What it cannot fix:** the reader's ceiling (that is R1, D32), the per-cell drive gap at S10c, and A1. Biology for
    both slow rules is cortex and culture; no in vivo CA3 time course was found. The hand-back is an inference
    (Kuhlman 2013's transient is PV firing, not I to E synapses). Inhibitory cell autonomy is contested (Hartman 2006;
    Joseph and Turrigiano 2017).
11. **Predictions (ESTIMATE, written before any code or run; each scored MATCHED or MISSED; design sections 6.1 to
    6.3):**

    | Measure | Prediction |
    |---|---|
    | Build checks (a) to (c) pass on the first try | P about 0.7 (new composition over two bases) |
    | Settling pilot closes, centre, seed 101 | day S3 to S6, P about 0.8 |
    | 800 cells, centre: CA3 / CA3i, days 1 to 10 | 0.45 to 0.60 Hz / 8 to 12 Hz |
    | 800 cells: set-4 mean drift per day, days 3 to 10 | under 0.02 mV per synapse (D13 0.06 to 0.09 offset; no coincidence term) |
    | 800 cells: cue mean days 1 to 10; day 4 at or above day 2 | inside 6.8 to 9.0%; P about 0.85 |
    | 800 cells: H at a bound by day 10 | under 5% |
    | 800-cell 48-day decision (D13 item 4 items) | pass, P about 0.8; set 4 and H at bounds under 5% on day 38 |
    | S10c centre: set-4 mean drift per day | under 0.03 mV per synapse (from 0.42 to 0.46 fitted) |
    | S10c: cue mean | day 1 9.0 to 10.0%; trough on day 2 or 3 at 7.5 to 8.3%; days 4 to 10 at 7.8 to 9.0% |
    | S10c: gate (c) (day 4 at or above day 2) on all 4 confirmation seeds | P about 0.6 |
    | S10c: day 10 at or above day 2 | P about 0.75 |
    | S10c: CA3 / CA3i | 0.40 to 0.55 Hz / 7 to 11 Hz; test 7 holds, P about 0.85 |
    | S10c: ensemble/other by day 4 | 1.1 to 1.5 (B01 1.60 to 1.96) |
    | P-B at the M1 centre, days 1 to 4 | equal to P-A within the seed spread (cue mean within 0.3 points) |
    | P-B at the M1 centre, days 5 to 10 | mean daily set-4 change at least 1.5 x P-A's; E/I ratio per cell drifts further from its settled value than under P-A |

    P-B's day-38 prediction (set 4 at a bound 5 to 20%) is not testable at the M1 centre's 10 days and is not scored.

Version note: D13, D13b, D24, D27r and D29 records stand as run. D31 amends D13 items 1, 2 (rule, r0, istdp_from_day)
and D13b's logging for package versions only.

---

## D32 (2026-11-01, before any code or run of it; no recall score): R1, an in-vivo-like synaptic background for EC5 and the event cells, settled in D31's settling phase; the relay rule as a map axis at S10c only; D10 on the new reader before any read score; R2 only after

Design: audits/2026-11-01_stability_package_design.md section 4, with section 0.1 (layer V reading) and 0.2 items
1 and 4 of audits/2026-11-01_d31_d33_declarations.md; this entry wins. Owner (2026-11-01), verbatim: "Include R1 in the
stability package design: the reader's in-vivo-like background (EC5 and event cells) is part of the operating point,
settles in the settling phase, and its two background values plus the relay rule are axes of the sensitivity map.
Values from in vivo whole-cell EC data, read before declaration. D10 positive control on the new reader before any read
score. R2 waits until after." and the D31 decision above ("Read Isomura 2006 and the Schmidt-Hieber supplement for
layer V values before declaring R1").

Why: the D27r/D30 review (audits/2026-11-01_d27r_d30_diag_review.md, TUNING_LOG) found the event cells fire mainly when
a 0.5 Hz kick of 12.6 mV meets at least about 2.4 mV of route depolarisation, so the read tops out near 0.80 until the
route alone drives about 12 to 14 mV. The switch point is set by our choices (D16's kick-only event cells, the 1/N relay
of D14 and D23), not by biology.

1. **Removed (switch r1_background on):**
   - Event cells: the ev_off_hz 0.5 Hz kicks of w_ev_in 80 (12.6 mV peak) and the 0.5 mV white noise. The event signal
     (ev_on_hz 40 Hz kicks of w_ev_in during the cell's group's events) is unchanged.
   - EC5(G): the 0.5 mV white noise (EC5 never had kicks). Its EC place input (p 0.08, 4.5), CA1r relay and ECi input
     are unchanged.
   - Noise becomes a per-cell amplitude: 0 for EC5 and event cells, noise_mv (0.5) for every other cell.
2. **Added, per EC5 and event cell i:**
   - **Fluctuation:** a balanced excitatory and inhibitory Poisson background, current-based like every synapse, with
     unitary sizes J_E 0.131 mV (Sayer, Friedlander, Redman 1990, row 39; jump 0.832 mV) and J_I 0.45 mV (Buhl et al.
     1995, row 42; jump 2.072 mV). These are hippocampal stand-ins (no EC unitary found; D14's note stands) and are
     fixed, not map axes.
   - Rates (Campbell's theorem, section 0.2): lambda_E = sigma^2 / 1.58e-3 mV^2 s, lambda_I = 0.251 x lambda_E (zero
     net mean). At sigma 2 mV: 2,536 and 636 Hz. The builder recomputes the constants from the kernel's own PSP
     kernels and logs them.
   - Events per step are Poisson counts (np.random.poisson(lambda x dt)), never one Bernoulli draw (difference 4),
     from the kernel's own generator stream after the existing draws of that cell and step.
   - **Mean:** a resting-level shift D_i = H_bg,i x D0 (mV above v_rest), standing for the mean of the excitatory
     background in the diffusion limit. D0 is the depolarisation at which Brunel 2000's stationary LIF rate formula
     (row 44) gives r_spont at sigma, with the cell's constants (section 0.2: 9.86 mV at the centre).
   - So biology fixes sigma, r_spont and the unitary sizes; each cell finds its mean distance to threshold itself.
3. **The two background values (declared from section 0.1):**

   | Value | Centre | Map (A5, A6) | Source |
   |---|---|---|---|
   | sigma, Vm SD outside events | 2 mV (unchanged) | 1, 2, 4 mV | Domnisoru 2013 awake MEC II/III theta envelope, SD 0.7 to 4.2 mV (row 82). **Gap: no layer V Vm SD found** (Isomura 2006 and the Schmidt-Hieber supplement give none) |
   | r_spont | **1.5 Hz (revised from 1.0)** | **0.75, 1.5, 3.0 Hz (revised from 0.5, 1.0, 2.0)** | Isomura 2006 Suppl. Table 1 layer V (log-normal medians 1.56 to 1.79 Hz; means 3.0 to 3.2) and layers II/III (1.7 to 2.3 Hz); Schmidt-Hieber awake MEC pyramidal means 3.7 to 4.9 Hz; Soma 2023 awake LEC medians 0.8 to 1.6 Hz |

4. **Settling of the reader (in D31's settling phase):**
   - Each EC5 and event cell's sensor is its waking rate outside its own group's event windows, with D31's sensor
     form (T_w, frozen in sleep and probes).
   - H_bg,i <- clip(H_bg,i x exp(((r_spont - rbar_i) / max(r_spont, r_floor)) x 1 day / tau_H), 0.5, 2.0), once per
     day from day S2 (tau_H as D31). H_bg starts at 1.0. The fluctuation pair is never scaled, so sigma is held.
   - At closure H_bg freezes. A declared choice: the reader's calibration does not drift in life. A living reader would
     keep scaling; that is named as a later item.
   - The CA3 rules never touch EC5 or the event cells, and the reader background never touches CA3. A failure can be
     located: CA3 measures (D33 W1 to W7) against reader measures (W9).
5. **The relay rule, axis A7, at S10c only.** Centre: today's w_relay = 15 / (N x 0.1575) (0.794 at N 120; PSP 0.125
   mV). Alternative: 15 / (sqrt(N x 12) x 0.1575) (2.51 at N 120; PSP 0.40 mV), holding the fluctuation from the D16
   size (van Vreeswijk and Sompolinsky's 1/sqrt(K) text NOT VERIFIED). Both relays (CA1r to EC5, EC5 to event cells)
   change together. At N 12 both give 7.94, so the axis is degenerate at 800 cells and is not run there. On the
   1/sqrt point, L1 to L4 and D16's after-discharge form are part of W9.
6. **Build checks (gated, in D31's check run):**
   - Switch off: inside D31 (a).
   - Single cell, threshold removed: Vm mean within 10% of v_rest + D_i and SD within 10% of sigma over 100 s, at sigma
     1, 2 and 4 mV; event counts per second within 2% of lambda_E and lambda_I.
   - Single cell, threshold on: the rate at H_bg 1 within 30% of r_spont (the formula is a white-noise approximation
     for 5 ms synapses); after a single-cell settling with the H_bg rule, within 20% of r_spont at all three r_spont
     levels.
7. **D10 positive control on the new reader, before any read score (D11):**
   - **At 800 cells** (after D33's 48-day decision run, before M2): D10 items 1 to 7 and D11 unchanged, on the D31
     package plus R1 at the centre. Per seed (101 to 110): settling (everything plastic), then the plasticity-off
     condition for lived days 1 to 5, freeze L 5, plants on top of the closure state at each synapse's cap (w_max x w0
     x H), arms A, B and C as D10. Pass rule as D26 item 1 (v): each arm's rule on 101 to 105 and on 106 to 110
     separately.
   - **At S10c** (after D33's confirmation): the same, D26's form (F1 pair rule, 80-cell G2), seeds 101 to 110.
   - **Hold rule:** if arm A fails A2 (false reads above 0.10) or A3 (L0, now the closure snapshot, does not remove the
     planted read), R1 stops and goes to the owner. An arm A failure of A1 is reported as the result; nothing is tuned.
8. **D30-style turn-on on the new reader (report-only, no gate):** S10c centre, seed 101, arm T (BTSP inert, as D27r's
   T): settling, lived day 1, advance to day 2 06:00, freeze; a0/d30_turnon.py's probe set unchanged (drive 0 to 15 Hz
   per ensemble cell, loop cut and intact). Reported: the per-cell switch point (loop-cut hit first at 0.80), c1, c3,
   L1 to L3, the after-discharge form, and the lived read drive of the same frozen state.
9. **Then:** a D27r-style one-day read score on the package plus R1 is a separate entry, declared after items 7 and 8
   are reviewed. **R2 (fix 2) waits until after that read**, under the shared budget.
10. **Predictions (ESTIMATE, before any run):**

    | Measure | Prediction |
    |---|---|
    | Single-cell checks of item 6 pass | P about 0.85 (the threshold-on check at sigma 4 mV is the likeliest miss) |
    | Settled H_bg, event cells / EC5 (centre) | medians 0.8 to 1.2 / 0.5 to 0.9 (EC5 has place and route input on top) |
    | EC5 at H_bg's lower bound | under 25% of cells, P about 0.7 |
    | Event-cell baseline per group per 300 ms read (20 cells at 1.5 Hz) | about 9 spikes; 99th percentile about 17 (Poisson; wider with ECi) |
    | ECi day rate with the new reader (centre) | 10 to 40 Hz, inside test 7 |
    | D10 arm A at 800 cells, both halves | P about 0.7; A2 and A3 hold, P about 0.85 |
    | D10 arm A at S10c, both halves | P about 0.65 |
    | Turn-on: loop-cut hit reaches 0.80 inside the tested range (at or under 6.9 Hz per ensemble cell) | P about 0.5 (D30 without R1: not reached) |
    | Turn-on c1 (hit at drive 0 at or under 0.10) | P about 0.85 |
    | A7 1/sqrt point fails L1 to L4 or the after-discharge form | P about 0.5 |
    | Later read (not scored here): per-cue hit in a D27r-like state | 0.45 to 0.80; P(A1) about 0.3 (the design's R1 estimate stands) |

11. **What it cannot claim:** layer V specificity of sigma (gap), awake layer V rates (Isomura is anaesthetised), EC
    unitary sizes (stand-ins), and any recall or licence before item 7 passes.

---

## D33 (2026-11-01, before any code or run of it; no recall score; nothing scored on recall): the sensitivity map M1 and M2, the 800-cell 48-day decision run, the S10c confirmation, the "works" criteria, the stop rules, costs, and the owner's trace-retention report

Design: audits/2026-11-01_stability_package_design.md section 5 and 8, with audits/2026-11-01_d31_d33_declarations.md
section 0; this entry wins. Owner decision as D31 (verbatim there), including: "One addition: in M1, M2 and the
confirmation, report per day (report-only, not a read score) the excitatory weight retained by planted or
BTSP-potentiated synapses relative to the day they formed, with the design's predicted -5 to -13% per day as the
prediction to score."

1. **Axes and levels (sources in design 2.2, 2.3, 4.2 and section 0.1 here):**

   | Axis | Low | Centre | High | Source |
   |---|---|---|---|---|
   | A1 tau_H (also the P-A hand-back and the settling tracking) | 1 d | 2 d | 4 d | Turrigiano 1998, Keck 2013, Hengen 2013; Toyoizumi 2014 fits |
   | A2 O1 eta factor | 0.5 | 1 | 2 | Peng 2010 (hours) to Xue 2014 (a week) |
   | A3 initial set-4 weight | 1.5 mV | 3.0 | 4.5 | Buhl 1995 450 +/- 238 uV (0.47 to 1.53 x mean) |
   | A4 initial excitatory scale of sets 1 to 3 (w0 x factor) | 0.8 | 1 | 1.25 | Zenke 2015 +/- 20% |
   | A5 reader sigma | 1 mV | 2 | 4 | Domnisoru 2013 theta SD 0.7 to 4.2 mV |
   | A6 reader r_spont | 0.75 Hz | 1.5 | 3.0 | section 0.1 (revised) |
   | A7 relay rule (S10c only) | 1/N (centre) | | 1/sqrt(N x 12) | D32 item 5 |

   A3 and A4 test "each brain finds its own balance": activity should converge, weights need not (Prinz 2004).
2. **M1, 800 cells: D21 at D16 sizes plus D31 (P-A) plus D32 (A7 not run).**
   - Points: centre (1); one-at-a-time over A1 to A6, 2 levels each (12); a 2^(6-2) resolution-IV fraction over A1 to
     A6 at low and high, generators A5 = A1 A2 A3 and A6 = A2 A3 A4 (16); total 29. Plus **P-B at the centre only**
     (1 point, owner): 30 points.
   - Seeds 101 and 102 per point (60 runs). Each run: settling (at most 8 days) plus world-1 lived days 1 to 10, with
     guard cues and day probes as run_lived; condition main; arm B rules (BTSP, the D21 gate). No read battery.
3. **800-cell 48-day decision run (centre, P-A, seed 101):** settling plus world-1 lived days 1 to 48 with the day-38
   probes, D13 item 4's decision items unchanged (the frozen test 7; every day-38 place cue's CA3 fraction inside 5 to
   30%; at most 25% of set-4 weights at 0 or 15 mV on day 38), plus H at a bound at most 25% on day 38. Days 39 to 48
   reported. Runs after M1's centre works. P-B is not run here (owner: "P-B at the M1 centre only").
4. **M2, S10c (B01 plus D31 P-A plus D32):** centre plus one-at-a-time on A1, A2, A5, A6 (2 levels each) and A7 (1
   alternative): 11 points x seeds 101 and 102 = 22 runs. Each: settling plus lived days 1 to 4, guard cues and day
   probes. A3 and A4 are left to M1. **S10c confirmation:** the centre, seeds 101 to 104, settling plus lived days 1
   to 10.
5. **"Works" (declared now; nothing scored on recall; a point works if W1 to W9 hold on both seeds):**

   | Code | Measure | Threshold and source |
   |---|---|---|
   | W1 | test 7 day rates, every layer, every lived day | D24 H1 bands (CA3, CA1, CA1r, EC5, event cells 0.05 to 20 Hz; DG 0.02 to 2; CA3i, CA1i, DGi, ECi 1 to 60) |
   | W2 | no 1 s window above 50 Hz in any excitatory layer; G2 seizure items | D24 H2, H4 (1% of CA3: 8 cells at 800, 80 at S10c); D24b's stop counts as a W2 failure |
   | W3 | G1 per-cue CA3 fraction | every cue 5 to 30%; at most 5 of 24 under 5% a day (D24 H3) |
   | W4 | cue mean across days | 10-day runs: every day of 3 to 10 within +/-20% of the run's own day 5 to 10 mean. M2 (4 days): days 2 to 4 within +/-20% of their own mean. The flatter real series (Karlsson and Frank 2008; Ziv 2013) is reported as the stretch band +/-5% |
   | W5 | recovery | day 4 at or above day 2 (D13b gate (c)); in 10-day runs also day 10 at or above day 2 |
   | W6 | per-cell homeostasis | median abs(rbar_i / r*_i - 1) at most 0.15 on the run's last day (Hengen 2016) |
   | W7 | bounds | set 4 at 0 or 15 mV at most 25% (D13 item 4); H at 0.5 or 2.0 at most 25%; H_bg at a bound at most 25% |
   | W8 | settling | closed by D31's test within 8 days |
   | W9 | reader (every R1 point) | event-cell and EC5 median waking rate outside own events within r_spont +/-25% on every lived day (**revised**: the design's fixed 0.4 to 2.4 Hz band would fail the 3.0 Hz level by construction); measured Vm SD within 25% of sigma (20 cells per layer, a declared 10 s waking stretch per day outside own events, samples within 10 ms after a spike excluded); L1 to L4 and D16's lived after-discharge form; no read scored |

   Reported only: ensemble/other ratio; E/I ratio per cell against its settled value (Xue 2014); set-4 drift per day; H,
   H_bg, r* distributions; overshoot after day 10; item 7's retention record.
6. **The map's claim:** the fraction of points that work and where failures lie (at range edges or inside), with
   marginal points (failing on 1 of 2 seeds) named. The screen aliases two-way interactions in pairs and does not
   resolve three-way ones; degeneracy means it shows a working region, not unique values.
7. **Owner's addition: per-day trace retention (report-only; not a read score; gates nothing).**
   - **Where:** every run of M1, M2 and the confirmation (and reported, unscored, in the 48-day run).
   - **Which synapses (the cohort C(d, e)):** for each lived world-1 event window e = (P, G) on day d in which BTSP
     plateaus occur, the set-1 synapses from EC(P) onto the ens(G) cells that had a plateau in that window, whose
     weight at the end of the window (after that window's sum conservation) is above their weight at its start.
     EC(P) is D18's definition (EC cells whose encoder rate at P is above E.REST_HZ; D18Runner.syn_p_g). A synapse
     belongs only to the first cohort it enters.
   - **Why BTSP-potentiated, not planted:** BTSP is on in every map circuit (D21 rules at 800 cells, B01 at S10c), so
     lived event windows form these synapses every day by the circuit's own rule. A D15-style plant would be an
     intervention whose effect on rates feeds back into the very scaling being measured. The (P, G) of each window is
     the lived schedule, already used by D20 and D21 window records; it is never joined to any probe.
   - **Formation point and daily points:** t_form = the end of the formation day's waking time (after its last plastic
     window, before sleep); then the same point on each later day, until the run ends.
   - **Measures, per cohort and per day:**
     - total retained R(t) = sum over the cohort of w_k(t) / sum of w_k(t_form) (absolute weight, owner's measure);
     - its exact split under the product form: with rho_k = w_k / (w0_k H_post(k)), the scaling part of day n is
       s_n = sum rho_k(n-1) H(n) / sum rho_k(n-1) H(n-1), and the rest (decay, sum conservation, BTSP and STDP) is
       (R(n) / R(n-1)) / s_n;
     - censoring: a cohort is dropped from the day its (P, G) recurs in the lived schedule (re-exposure would
       re-potentiate it); the censoring is reported.
   - **Scored prediction (the owner's, from design 6.2):** the scaling part on the first daily update after formation,
     s_1 - 1, pooled over cohorts formed on lived days 1 to 3 of each run (weighted by cohort weight), lies in
     **-5 to -13% per day**: MATCHED if inside, MISSED otherwise. Scored per study (M1 centre, M2 centre, the
     confirmation), with every point reported.
   - **Reported beside it (my ESTIMATE, also scored):** the total retained on the first day, R(1) - 1, is -10 to -19%
     (decay alone takes -5.1% at W 1.5 and -7.3% at W 1.9 per lived day with tau_forget 6 days: (1 + 0.9 x 0.8465) /
     1.9 = 0.927; combined with -5 to -13% from scaling).
   - **Note on the scored range:** the design derived -13% from rate/r* 1.29 (D29, day 3, r0 from learning days) and
     expected settling with events to lower that ratio. At rate/r* 1.05 to 1.10 the scaling part is -2.5 to -4.9% per
     day (exp(-(ratio - 1) / 2) - 1). So a MISSED on the small side (less loss) is the likelier miss, P(MATCHED)
     about 0.5 (ESTIMATE).
8. **Order and stop rules (nothing tuned between steps; no rescue seeds; any traceback fails the run):**
   1. D31 build checks and D32 checks; any failure stops.
   2. 800-cell settling pilot (D31 8 (d)); not closing stops.
   3. M1. **The centre failing any W on either seed stops the map** (no 48-day run, no M2); reported. Off-centre
      failures are results, reported with the claim.
   4. 800-cell 48-day decision run; a failed decision item stops (D13 item 4's rule); reported.
   5. D32 item 7 D10 at 800 cells; the hold rule stops R1 and goes to the owner.
   6. M2. The centre failing any W on either seed stops; the confirmation is not run.
   7. S10c confirmation: W1 to W9 on all 4 seeds, days 1 to 10. A failure stops; D32's S10c D10 is not run.
   8. D32 item 7 at S10c, then item 8's turn-on (report-only).
   9. Only then a separately declared D27r-style read, then R2.
9. **Predictions (ESTIMATE, before any run):**
   - M1: at least 24 of 29 P-A points work (P about 0.7). Likeliest failures: A1 at 4 days and A2 at 0.5 (W5, slow
     recovery); A5 at 4 mV (W9 or W1 while the reader settles; small D0 makes the rate steep); A6 at 3.0 Hz (ECi
     toward its band edge, W1, P about 0.2). A3 and A4 extremes reach operating points within W1 to W7 within 6
     settling days (P about 0.75).
   - P-B centre works (P about 0.75); see D31 item 11 for its scored differences.
   - M2: at least 8 of 11 work (P about 0.55); the A7 1/sqrt point fails W9 (L1 to L4 or after-discharge) with P
     about 0.5.
   - Confirmation: works on all 4 seeds, P about 0.5 (gate (c) on all 4 P about 0.6 times the other W items).
   - Retention: item 7.
10. **Cost (rates SHOWN; schedule ESTIMATE; R1 factor ESTIMATE):**
    - Rates: 105.85 simulated s per lived day with guard cues and day probes (design, SHOWN); D16-size wall 0.69 s per
      simulated s under 10 jobs (D21: 239 s for 344.7 simulated s, SHOWN); S10c PC 4.011, neura-1 5.054 (D22, SHOWN);
      neura-1 0.2452 EUR/h plus 7 min setup; R1's Poisson draws x 1.10 (ESTIMATE, 1.05 to 1.15; measured in the pilot).
    - Per job memory: 800 cells about 0.25 GB (D27r harness note, SHOWN); S10c 2.17 GB (D22, SHOWN), 2.2 used.
    - Jobs (owner's rule, min(free cores - 4, RAM under 70%)): PC 24 logical cores; 800 cells min(20, floor((22.3 -
      6) / 0.25) = 65) = 20; S10c min(20, floor(16.3 / 2.2) = 7) = 7. neura-1: 10 jobs by RAM. Each re-checked at
      launch with measured memory.
    - **M1:** per lived day 105.85 x 0.69 x 1.10 = 80.3 s; per run 16 days (6 settling at the centre plus 10) x 80.3 =
      1,285 s; 60 runs = 77,127 CPU s = 21.4 CPU-h. At 10 jobs (the measured load) 6 waves = 7,713 s = 2.14 h; at 20
      jobs 3 waves = 1.07 h if the per-job rate holds (unmeasured). With every settling at 8 days: 18 x 80.3 = 1,446 s
      per run, 2.41 h at 10 jobs. Money 0. **PC** (no cloud saving).
    - **Settling pilot:** at most 8 x 80.3 = 642 s = 10.7 min, PC.
    - **48-day decision:** (6 + 48) x 80.3 = 4,338 s = 72 min (75 min with 8 settling days), PC.
    - **D10 at 800 cells (D32 7):** 10 seeds in one wave; settling 6 x 80.3 = 482 s plus D10's 1,566 simulated s
      plasticity off at about 0.3 wall s per simulated s (ESTIMATE, not measured at this size) = about 950 s, about
      16 min PC.
    - **M2:** per job 10 x 105.85 = 1,058.5 simulated s. PC: 1,058.5 x 4.011 x 1.10 = 4,670 s; 22 jobs at 7 = 4
      waves = 18,681 s = 5.19 h. neura-1: 1,058.5 x 5.054 x 1.10 = 5,885 s; 3 waves + 420 s = 18,074 s = 5.02 h, 1.23
      EUR. The cloud saves 10 min (14 min with 8-day settling: 6.23 h against 6.00 h): under 20 min, so **PC**, money 0.
    - **Confirmation:** 16 x 105.85 = 1,693.6 simulated s per job; PC one wave 1,693.6 x 4.011 x 1.10 = 7,472 s =
      2.08 h; neura-1 9,415 + 420 s = 2.73 h, 0.67 EUR. PC is faster: **PC**.
    - **Settling for D10 at S10c (10 seeds, 6 days):** PC 2 waves x 635.1 x 4.011 x 1.10 = 5,604 s = 1.56 h; neura-1
      635.1 x 5.054 x 1.10 + 420 = 3,951 s = 1.10 h, 0.27 EUR. The cloud saves 28 min: **neura-1**.
    - **D10 at S10c (plasticity off, D26's form):** 1.04 h, 0.26 EUR on neura-1 (D26 item 5, SHOWN arithmetic there).
    - **Turn-on (D32 8):** about 21 min PC (design).
    - **Money:** planned cloud 0.27 + 0.26 = 0.53 EUR. Worst case if every PC item moved to the cloud: 1.23 + 0.67 +
      0.53 = 2.43 EUR (the later read, 0.13 EUR, is not in D33). Budget: up to 10 USD total, about 1.34 EUR used;
      at 0.85 to 0.95 EUR per USD (today's rate NOT VERIFIED) 7.16 to 8.16 EUR remain. Fits in either case.
    - **Rules:** PC stages under the PC rules (busy() check: AION2 and Unreal closed; Below Normal; the 70% RAM cap; a
      1% dry run of one job first). Cloud stages under the safety set CS1 to CS8 (D23 item 10), with job_begin limits
      at twice the estimate and DONE files per stage. Each stage's one-line PC-or-cloud estimate is re-checked at
      launch with the pilot's measured rate and memory.
11. **What D33 cannot claim:** recall, A1, a D10 pass, any Stage A result, or that the working region is unique. It is a
    screen on world 1 with 2 seeds per point (4 at the confirmation).

---

## PIECES

No new row. Notes added to the last column of rows 104 (Schmidt-Hieber and Hausser 2013 supplement numbers), 105
(Isomura 2006 Supplementary Table 1 and Fig. 1 values) and 44 (Brunel 2000's stationary rate formula used by D32).
