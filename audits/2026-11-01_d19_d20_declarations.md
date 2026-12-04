# D19 and D20 declarations, ready to paste into DEVIATIONS.md (neuro-auditor, text only)

Neuro-auditor, 2026-11-01, on stage-a0 at 8300dc2. Text only: nothing built, run or edited except this file. No world-1
sealed recall file opened. No .env or secret file read. Literature: Milstein et al. 2021 eLife 10:e73046 (PMID
34882093), full text PMC8776257 fetched from Europe PMC (XML) and Figures 3, 5 and 6 from PMC, with no email or
personal data sent. Python (the build venv, from my scratchpad) was used only to integrate eq. 1, 8 to 13 for the
targets below and to read wall times from the D18 run files. The design question (pair STDP on set 1 during a plateau
window) is not answered here.

Marks: SHOWN (read from the paper text, a figure, code or run files, or recomputed), ESTIMATE (my arithmetic or
inference), INFERRED (read off a published figure; tolerance stated), NOT VERIFIED.

## Before pasting: four corrections to the review's section 9 (SHOWN from the paper text)

1. **There is no in vitro protocol in Milstein 2021.** Every recording is in vivo: whole-cell from CA1 of head-fixed
   mice running on a circular treadmill (about 185 cm), plateaus evoked by intracellular current injection, "typically
   300 ms" (methods, eq. 9 text). The reproduction is therefore of the paper's **model**, not of an in vitro dataset.
2. **The single-spike variant is its own nine-value set, with Wmax 5, not 4.02.** Methods, last paragraph of the
   weight-dependent model: "The results of the model in response to simpler single-spike inputs in Figure 5A-C were
   obtained with: tau_ET 2500 ms, tau_IS 1500 ms, alpha+ 0.5, beta+ 4, alpha- 0.01, beta- 44.44, k+ 1.7/s, k- 0.204/s,
   Wmax 5." Wmax 4.02 +/- 0.17 belongs to the fitted set (tau_ET 863.91 ms, tau_IS 542.76 ms, alpha+ 0.24, beta+ 30.32,
   alpha- 0.09, beta- 2260.61, k+ 2.27/s, k- 0.33/s; mean +/- SEM over n = 26 inductions in 24 neurons).
3. **The paper publishes no weight-versus-delay curve for the fitted set (Wmax 4.02).** The only change-in-weight
   against delay and initial weight figure is Figure 5C (single-spike set). The fitted set is shown only as cell-level
   Vm (Figure 6D, 6E, against data in Figure 3I). So "delay curves at low, middle, high start weight, Wmax 4.02" can be
   checked against an independent integration of the equations, not against a published number.
4. **The text does not fully specify Figure 5C.** Eq. 8 says lambda_ET is "chosen such that the maximum amplitude of
   ET does not exceed 1", and for single spikes R is "replaced with a delta function". Read literally (ET jumps to 1 at
   the spike), the single-spike set gives an equilibrium weight peaking at 3.39 and a largest one-pairing change of
   +5.5, against about 2.0 and about +0.8 in Figure 5C (ESTIMATE, my integration, plateau 300 ms). An ET jump of about
   0.29 to 0.30 reproduces the figure (peak 2.04 at +0.2 s, ends about 1.05, change range -0.50 to +0.89), and Figure 5A
   draws the ET step well below the IS peak. This amplitude is not stated anywhere in the text.

Consequences built into D19: Figure 5C is the only literature anchor; the literal reading (ET jump 1) is declared and
predicted to fail it; the amplitude is then fitted to one read-off value and every other feature of the figure is
scored out of sample. The fitted-set curves are a kernel check against references, with the paper's qualitative
statements as the only literature targets.

Figure read-off resolution (SHOWN: the PMC JPEG of Figure 5 is 783 x 528 px). Panel C's y-axis spans initial weight
1.0 to about 2.4 in roughly 130 px (about 0.011 per px; the dashed line is about 3 px wide), x spans 10 s in about 180
px (about 0.055 s per px), and the colour bar is labelled only at -0.5, 0 and 0.5. Tolerances below follow from that:
+/-0.10 in weight for the dashed line, +/-0.3 s in delay, +/-0.2 for colour-read changes in weight.

---

## D19 (2026-11-01, before any code or run of it; report-only; licenses nothing under D11; no recall score; no D18 number changes): single-cell reproduction of the Milstein 2021 weight-dependent BTSP rule through the real _kernel_d18

Plan: audits/2026-11-01_d18_results_review.md section 9 as corrected by audits/2026-11-01_d19_d20_declarations.md
(the four corrections above). Where they differ, this entry wins.

Owner decision (2026-11-01), verbatim: "Yes to both, Milstein first. Draft both declarations, text only, then run them: (1) the single-cell Milstein 2021 reproduction through the real _kernel_d18, as the review bounds it (delay curves at low, middle, high start weight; Wmax 4.02; the single-spike variant); (2) the diagnostic arm recording BTSP and pair-STDP increments separately, plateau onset, CA3i at onset and route-neighbour W. Then the auditor gives the design question: should pair STDP on set 1 act at full strength during a plateau window, judged on in vivo evidence for Hebbian STDP at these rates, not on A1. Carry ECi at read (max 107 Hz) in every D18 summary."

Credit: Milstein et al. 2021, eLife 10:e73046, eq. 1, 2 to 5, 8 to 13, Figure 5, methods; reimplemented from the
equations (already in cpm/circuit_d18.py); no author code opened.

1. **What is driven, and how (no kernel change, no hook).** A new harness a0/d19.py calls
   cpm.circuit_d18._kernel_d18 directly, imported unchanged, with hand-built arrays for one tiny circuit:
   - n EC input cells (indices ec0 to ec1, is_input true), each with one set-1 synapse (plastic 1, enabled) onto one
     CA3 cell (ca3_0, n_ca3 1). Every synapse is independent under the rule (its own ET, the cell's shared IS), so one
     cell carries a whole grid of (initial weight, delay) pairs in one plateau. w0 = 1.0 mV, w = W0 x w0, wcap =
     Wmax x w0 (the rule is soft-bounded; the clip is never reached).
   - **Forced plateau through the real trigger.** One extra input cell (outside ec0 to ec1) with one set-2 synapse
     (plastic 2, w 0 mV) onto the CA3 cell; thr[CA3 cell] = 1.0 (one arrival); trig_on true. Its rate is 0 except in
     the one chosen step, where rates_in = 1 / (DT x 1e-3) = 4,000 Hz, so the spike draw is certain
     (np.random.random() < 1.0). The arrival enters the 50 ms ring and the plateau starts in that same step, once
     (plat_done). This exercises the ring, the counter, the trigger and the one-plateau flag, which the D18 2-cell
     check never did. plat_ms 300; lam_is = 1 / (1 - e^(-300 / tau_IS ms)) (IS peak 1 at plateau end, eq. 9).
   - **No noise, no other plasticity, no post spikes.** noise_mv 0; a_plus = a_minus = 0 (pair STDP contributes
     exactly 0 on every set); eta4 0 and inh4 all false (no set-4 rule); v_th = 1e9 so the CA3 cell never spikes.
     These are argument values, not code changes. The BTSP loop already skips any synapse with plastic != 1, so the
     trigger synapse is never updated.
   - **Input timing.** rates_in is piecewise constant between kernel calls; the harness calls the kernel in chunks
     (1 ms for rate inputs, 1 step at each spike or trigger step) and carries all state arrays (V, et, isg, plat_t,
     plat_done, ring, cnt, ring_pos, w) between calls. lam_et = 1 / 40 (ET 1 at 40 Hz steady state, as in D18).
     Single spikes: rates_in = A x tau_ET_ms / (lam_et x DT) for one step, which sets ET to exactly A (eq. 8 with a
     delta input of amplitude A). Delay = input time minus plateau onset (negative = input before the plateau), the
     sign of Figure 5C's axis.
   - **Version.** a0/d19.py and a0/params_d19.json (the constant sets below). Build check V0: a0.d18.version() must
     still return b208875fe074f9097bc7fcdee79330d3cb2c02ef316dd7adee32f47c6f09894a before and after D19 (every D18
     file, the kernel included, is unchanged); otherwise refuse.
2. **Arms and conditions.**
   - **R (fitted set, rate input; the D18 rule at the paper's cap).** Fitted means: tau_ET 863.91 ms, tau_IS 542.76
     ms, alpha+ 0.24, beta+ 30.32, alpha- 0.09, beta- 2260.61, k+ 2.27/s, k- 0.33/s, Wmax 4.02 (methods, SHOWN).
     Input: one place-field traversal per synapse, R(t) = 40 Hz x exp(-0.5 ((t - delay) v / sigma)^2), sigma = 90 / 6 =
     15 cm (eq. 6, Rmax 40 Hz, full floor width 90 cm, SHOWN), constant run velocity v = 10 and 25 cm/s (declared
     choice; the paper used recorded trajectories and gives no single velocity, NOT VERIFIED as typical). Delays -4,
     -3, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 3, 4 s. Initial weights low 1.0 (the paper's baseline: "all inputs had
     an initial synaptic weight of 1"), middle 2.0 (inside the 1 to 2.5 range of eq. 7's calibration), high 3.0 (near
     the fitted equilibrium 3.29 at saturated ET, ESTIMATE). The paper names no low, middle, high values for this set;
     these are declared choices. 13 x 3 x 2 = 78 synapses, simulated -12 s to +12 s.
   - **S (step-input anchors).** Rate 40 Hz on from 10 s before the plateau (ET saturated) for W0 1.0, 2.0, 3.0, at
     Wmax 4.02 and, in a separate call, at D18's constants with Wmax 3 (params_d18.json values). Plus the D18 timing:
     et injected at 0.137 at window start (the D3-slot value of the D18 plan, as an initial condition), rate 40 Hz from
     then on, plateau onset 30, 50, 100 and 500 ms, W0 1.0, at Wmax 3 and at Wmax 4.02.
   - **F1 (single-spike set, literal reading).** The single-spike constants (correction 2), Wmax 5, plateau 300 ms,
     ET jump A = 1.0. Delays -5 to +5 s in 0.5 s steps (21). Initial weights 0.5, 0.9 and 1.0 to 2.3 in 0.1 steps
     (16). 336 synapses, simulated -6 s to +14 s.
   - **F2 (single-spike set, amplitude fitted to one read-off value).** As F1, with A chosen by bisection in [0.05,
     1.0] so that the equilibrium weight (item 3) peaks at 2.00 (Figure 5C dashed line, INFERRED). Predicted A_fit 0.28
     to 0.31 (ESTIMATE).
   - **Held-weight readout (for the figure's quantities).** Figure 5C plots the change for one pairing and an
     equilibrium defined by eq. 2 to 5 (W held over the pairing; the paper updates once per lap). The kernel updates W
     continuously, so for F1 and F2 the harness also runs each grid with k+ and k- multiplied by eps = 1e-4 (argument
     values) at W0 1.0 and 2.0: dW_eps(W0) = eps ((Wmax - W0) k+ dQ+ - W0 k- dQ-) + O(eps^2) gives dQ+ and dQ- per delay,
     hence Weq (eq. 5) and the held change (Wmax - W0) k+ dQ+ - W0 k- dQ- for any W0. Continuous-update changes are
     reported beside them.
   - **Seed check.** Arm R at seeds 1 and 2: W must be identical (spike draws must not reach the rule).
3. **References, written independently in the harness.** (r1) a Python restatement of the kernel's own Euler order at
   DT 0.25 ms (ET, then trigger, then IS, then W, per step); (r2) a fine integration at 0.025 ms of eq. 1, 8, 9 with the
   same piecewise inputs. Plus my integration (this audit, 1 ms steps, continuous inputs), quoted in item 4.
4. **Targets, tolerances and pass rule (declared before any run).**

   | Tier | Target | Tolerance | Source |
   |---|---|---|---|
   | G1 wiring | kernel W equals r1 for every synapse, every arm | 1e-9 in W | build |
   | G1 wiring | exactly one plateau, starting in the scheduled step; no plateau without the trigger spike (a control call with the trigger cell silent: plat_n 0, W unchanged) | exact | build |
   | G1 wiring | IS at plateau end 1.000; ET after a pulse equals A | 1e-3; 1e-12 | eq. 8, 9 text |
   | G1 wiring | seeds 1 and 2 give identical W | exact | build |
   | G2 discretisation | kernel against r2 | 1% of the change or 0.005, whichever is larger | build |
   | G3 anchors | S, Wmax 3, ET saturated, W0 1.0: 2.139 (the D18 2-cell value 2.1386) | +/-0.005 | SHOWN (my integration 2.1389) |
   | G3 anchors | S, Wmax 3, D18 timing, onset 30 / 50 / 100 / 500 ms: 1.944 / 1.955 / 1.979 / 2.070 | +/-0.005 | SHOWN (my integration; equals review section 5) |
   | G3 anchors | S, Wmax 4.02, ET saturated, W0 1.0 / 2.0 / 3.0: 2.847 / 2.903 / 2.960 | +/-0.005 | ESTIMATE (my integration) |
   | G3 anchors | R at 25 cm/s: W0 1.0 delay 0: +1.79; W0 3.0 delay +1 s: -0.76; at 10 cm/s: W0 1.0 delay 0: +1.85; W0 3.0 delay +2 s: -0.48 | +/-0.02 (my inputs are continuous, the harness's piecewise) | ESTIMATE (my integration) |
   | L1 literature (F2) | Weq at -5 s: 1.05; at +5 s: 1.05 to 1.15 | +/-0.10 | INFERRED, Figure 5C dashed line |
   | L1 literature (F2) | Weq peak location: 0 to +0.5 s | +/-0.3 s | INFERRED, Figure 5C |
   | L1 literature (F2) | largest held change (W0 1.0): about +0.8 | +/-0.2 | INFERRED, Figure 5C colour bar |
   | L1 literature (F2) | most negative held change in the grid (W0 2.3): about -0.5 | +/-0.2 | INFERRED, Figure 5C colour bar |
   | L1 literature (F2) | every held change >= 0 for W0 0.5 and 0.9 at every delay | sign, exact | SHOWN, Results: "synapses with an initial weight less than a baseline weight of 1 undergo only potentiation" |
   | L1 literature (F2) | every held change <= 0 for W0 >= 2.1 at every delay | sign, exact | INFERRED, Figure 5C top rows blue |
   | L1 literature (F1) | literal reading fails Figure 5C: Weq peak 3.39, largest held change +5.5 | +/-0.05; +/-0.2 | ESTIMATE (my integration); predicted MISMATCH |
   | L2 qualitative (R) | for W0 3.0 the most negative change lies at an intermediate delay, 0.5 to 3 s from the plateau, not at 0 and not at the edges, at both velocities | rule | SHOWN text: negative changes "largest at intermediate delays from a plateau" (Figure 3B, 3I); my integration +1 s and +2 s |
   | L2 qualitative (R) | potentiation band around delay 0 is seconds wide for W0 1.0 and changes are near 0 beyond +/-4 s | rule | SHOWN text and Figure 6A bottom row |
   | Report only | Figure 5B check through btsp_dw: dW/dt at x = 1 for W 1.0 equals 6.60 (8.5 - 1.904 W); curves for W about 3.5 and 4.45 (minimum about -0.53 and -0.82 near x 0.1; zero crossing near x 0.33 for 3.5) | +/-0.3 | INFERRED: the figure gives no weight values; these were matched to the drawn curves |

   - **Pass rule.** D19 "kernel reproduces the rule" if every G1, G2 and G3 row passes. "Figure 5C reproduced" if
     every L1 row of F2 passes with A_fit in [0.2, 0.45], and the F1 row is reported as matched or not (a match would
     contradict my arithmetic and must be explained before any use). L2 rows are scored and reported; a miss there is a
     disagreement with the paper's prose, not a kernel fault. Nothing is tuned and no row is rerun with new values.
   - Wording: "reproduced" or "not reproduced" for the model; never "BTSP in vivo".
5. **What a pass or a fail means for D18 (declared now).**
   - **G1, G2 or the Wmax 3 rows of G3 fail:** the kernel does not do what the equations say, so D18's BTSP numbers
     and the review's 2.14 ceiling (and with it "about half the increment is pair STDP") are unverified. D18 stays as
     recorded (report-only); its section 5 explanation is withdrawn until a fixed version under a new declaration is
     run. No D18 number is edited.
   - **They pass:** the D18 kernel's ET, IS, trigger, ring, one-plateau flag and set-1 selection are confirmed at the
     single-cell level, and the 2.14 ceiling and the 1.94 to 2.07 window values are kernel facts, not helper facts.
     D20 then decomposes the overshoot.
   - **Wmax 4.02 rows (bearing, not a fault):** at the paper's cap, one plateau at D18's timing gives about 2.56 to
     2.61 (ESTIMATE, onset 30 to 100 ms), above every D18 window-end W (2.42 to 2.62) and above the 2.02 margin, while
     cap 3 gives 1.94 to 1.98. Departure (a) therefore removed about 0.6 x w0 of single-plateau BTSP gain that pair STDP
     then partly filled. This is input to the design question; it licenses no change to D18.
   - **L1 (Figure 5C):** bears on how eq. 8 treats spike inputs only. D18 uses rate inputs with ET 1 at 40 Hz, which
     is the paper's own rate-model setting (Rmax 40 Hz, ET at most 1), so neither outcome changes D18. A fit outside
     [0.2, 0.45] or a failed out-of-sample row means the published figure used something the text does not state.
6. **Cost.** ESTIMATE: kernel compile 0 to 40 s (cached if the argument types match D18's); arm R about 24,000 chunk
   calls at about 30 to 50 us each plus 96,000 steps, about 2 s per velocity; F1, F2 (about 15 bisection trials of a
   small grid) and the eps runs under 30 s together; reference r2 at 0.025 ms vectorised over synapses, about 960,000
   numpy steps x about 10 us = about 10 s per arm x 5 arms = 50 s. **Total about 2 to 3 min CPU on one process, money
   0.** No study server, Below Normal, AION2 and Unreal closed (the harness's existing busy check).
7. Reported: every row with its value and score, A_fit, the full held and continuous grids, and the kernel-minus-r1
   and kernel-minus-r2 maxima. Run file under results/d19/<version>/ with params_sha256 and the D18 version string.

---

## D20 (2026-11-01, before any code or run of it; report-only; licenses nothing under D11; no recall score; changes no D18 number): diagnostic recording arm on D18, BTSP and pair-STDP increments separately

Plan: audits/2026-11-01_d18_results_review.md sections 1, 5 and 9; this entry wins where they differ. Owner decision:
the verbatim quote in D19. D20 runs after D19's G1 to G3 pass; if they fail, D20 waits.

1. **What it is.** D18 exactly as run (world 1, seeds 101 to 105, params_d18.json unchanged, same params_sha256,
   same pair list, same harness flow and battery), with a recording copy of the kernel. Nothing in D18 is edited.
   - New files: cpm/circuit_d20.py (D20Circuit(D18Circuit), whose run() calls _kernel_d20) and a0/d20.py
     (D20Runner(D18Runner)). _kernel_d20 is _kernel_d18 line for line plus recording lines, each tagged "# D20 rec";
     the recording lines read state and write only to new arrays; they draw no random number and never write V, Ie,
     Ii, w, et, isg, plat_t, ring or cnt.
   - Static build check C0: the source of _kernel_d20 with the tagged lines and the extra parameters removed equals
     the source of _kernel_d18 (text compare, after the function name). a0.d18.version() still returns b208875f...
     before and after D20.
2. **What it records (per visit window, i.e. the run call with bins; arrays reset at window start).**
   - **Increments per synapse, by term.** For every plastic synapse k: acc_ltd[k] (pre-spike branch), acc_ltp[k]
     (post-spike branch), acc_btsp[k] (BTSP line), each the realised change after that line's own clip
     (new w minus old w, computed from the same expression, so w is bit-identical). The harness also saves W at window
     start (before the call), W at window end before sum conservation and after it (the existing W_pre_scale and
     W_post_scale), so W_end_pre - W_start = acc_ltd + acc_ltp + acc_btsp (accounting check C3) and the scaling term
     is W_post - W_end_pre.
   - **Time course.** The same three terms summed per 100 ms bin and per synapse class (item 3), and spike counts per
     100 ms bin per cell group: ens(G), the other CA3 cells, CA3i, ECi.
   - **Plateau onset per cell:** the step index of each plateau start (-1 if none), as time from window start.
   - **At onset, per plateau cell:** mean ET over the cell's EC(P) set-1 inputs; CA3i population rate over the 50 ms
     before onset (the trigger's own window) and over the 300 ms plateau; the cell's set-2 arrival count cnt.
   - **Classes, per round (P, G), set 1 into ens(G):** EC(P); EC(route_prev) minus EC(P) (the place passed just
     before P: 7, 9, 2); EC(D3 path places of P's visit) minus EC(P); EC(similar partner) minus EC(P) and EC(similar)
     intersect EC(P) (places 7, 9; none for 19); all other EC. Also EC(P) into non-ensemble CA3 cells (BTSP must be 0
     there by construction; a nonzero value fails C3). W of each class at window start, end pre-scale, end post-scale
     and at the freeze (the existing read time).
   - **ECi during read cues** (already in every probe's lay.eci): mean, max and fraction above 60 Hz at detected P
     cues, at all P cues, and in L0 and twin cues.
3. **Arms.**
   - **B-rec (required):** the D18 B arm through D20Circuit, seeds 101 to 105.
   - **T-rec (conditional):** the twin through the same recording kernel, so the twin's in-window STDP is measured the
     same way: D20Circuit with BTSP switched on in code but inert (set-1 cap 2 x w0 as in D16, trig_on false, so IS
     stays 0 and no BTSP line fires). D18's twin ran the D16 code path; whether this path is bit-identical to it has
     never been tested. If T-rec fails its bit check (item 4) it is dropped and reported, with no fix in D20; the
     twin comparison then uses D18's recorded twin W only.
   - No arm with pair STDP switched off on set 1: that is a counterfactual design arm and belongs to the design
     question, not to a recording.
4. **Build checks (gated; a failure voids D20's numbers and is reported; nothing is tuned).**
   - C0 as in item 1.
   - **C1 bit identity, the recording changes no spike.** For each seed, B-rec against results/d18/b208875f.../
     w1_s<seed>_B.json: equal d15.frozen_hash, equal d18.windows (every W_pre_scale, W_post_scale, n_plateau_cells,
     max_plateaus_per_cell, frac_ens_plateau), equal d18.levels and d18.day1_rates, and every one of the 497 probes
     equal in ca3, ca1, dg, ev_hz and lay, compared as exact floats and integers. Same for T-rec against
     w1_s<seed>_T.json (conditional arm).
   - **C3 accounting:** |W_end_pre - W_start - (acc_ltd + acc_ltp + acc_btsp)| <= 1e-9 x w0 per synapse; acc_btsp = 0
     outside set 1 and on non-plateau cells; acc_ltp = acc_ltd = 0 nowhere required (they are what is measured).
   - D18's run files are opened read-only; a sha256 list of results/d18/ is taken before and after and must match.
     Output goes to results/d20/<version>/ only; refuse if the file exists.
5. **Predictions (declared before data; scored MATCHED if inside the range).**

   | Quantity, EC(P) into ens(G), mean per round | Prediction | Source |
   |---|---|---|
   | BTSP increment in the event window (acc_btsp) | at most 1.14 x w0 (BTSP-equivalent W at most 2.14); my narrower range 0.60 to 0.98 | review section 5 bound (SHOWN by integration); narrower range ESTIMATE (soft bound lowers BTSP when STDP has raised W first) |
   | Pair-STDP net increment in the window (acc_ltp + acc_ltd) | 0.28 to 0.67 x w0 | review section 5 (0.28 bound, 0.44 to 0.67 ESTIMATE) |
   | Share of that STDP net gained after plateau onset | at least 0.8 | ESTIMATE (ens(G) rate doubles after BTSP; onset is within about 0.1 s of a 5 to 7 s window) |
   | STDP net, B-rec over T-rec, same round | 1.8 to 3.0 (review about 2.3) | review section 5, ESTIMATE; scored only if T-rec passes C1 |
   | Plateau onset after window start | 25 to 100 ms, all 180 plateaus | review section 5 (30 to 100 ms), ESTIMATE |
   | ET at onset (mean over EC(P) inputs) | 0.15 to 0.25 | ESTIMATE: 1 - (1 - 0.137) e^(-t / 0.864 s) at t 25 to 100 ms |
   | CA3i rate in the 50 ms before onset | 5 to 30 Hz | ESTIMATE, low confidence (day rate B 9.6 to 10.1 Hz, SHOWN) |
   | Route neighbours (EC(route_prev) and EC(D3 path), minus EC(P)): acc_btsp | -0.01 to +0.01 x w0 | ESTIMATE, my integration: ET decaying from 0.05 to 0.137 at onset gives 0.997 to 1.008 |
   | Route neighbours: STDP net in the window | -0.10 to +0.05 x w0 | ESTIMATE (about 2.5 pre spikes at 0.5 Hz x about -0.035 LTD each, against about +0.08 LTP from post spikes at about 42 Hz) |
   | Route neighbours: W at window end pre-scale over W at window start | 0.90 to 1.05 | ESTIMATE; replaces D18 item 7's untested 0.98 to 0.99 |
   | Similar partner, EC(sim) intersect EC(P) | equal to EC(P) by construction (same synapses); report only | |
   | Similar partner, EC(sim) minus EC(P) | as route neighbours (for P 6 and P 8 the partner is also route_prev) | |
   | Increments on EC(P) into non-ensemble CA3: BTSP | exactly 0 | by construction (C3) |
   | Scaling term (W_post - W_end_pre) | -0.08 to -0.11 x w0 | SHOWN in D18 (factor 0.957 to 0.969 at W 2.42 to 2.62) |
   | ECi at read, detected P cues | identical to D18: mean 38.5 Hz, max 106.9 Hz, 22 of 150 above 60 Hz | SHOWN in D18; follows from C1 |

   - If the BTSP increment exceeds 1.14 x w0 on any round, the review's ceiling is wrong for the lived kernel and the
     review's section 5 is withdrawn; reported as such, nothing else changes.
6. **Reported.** Per seed and round: the three increments and the scaling term per class, their 100 ms time course
   beside the ens(G), CA3i and ECi rates, onset times, ET and CA3i at onset, route-neighbour and similar-partner W at
   the four times, and every prediction scored. Wording: "recorded" and "decomposed"; a pairing remains "detected" or
   "not detected"; never recall.
7. **ECi at read in every summary.** Every D18 or D20 summary, results entry, REPORT line or sentence that cites D18's
   outcome carries "ECi during detected read cues reached 107 Hz (max 106.9, mean 38.5, 22 of 150 above 60 Hz;
   twin and L0 1.5 to 1.7 Hz)", next to the day-rate gate.
8. **Cost (SHOWN inputs, ESTIMATE totals).**
   - D18 wall times per job, two queues (SHOWN, run files): B 173.2, 177.2, 180.0, 186.9, 193.0 s; T 107.5, 108.4,
     109.9, 111.7, 115.7 s.
   - Recording overhead x 1.05 to 1.15 (ESTIMATE: three accumulator writes per plastic update, bin counts per spike):
     B-rec 182 to 222 s, T-rec 113 to 133 s per job.
   - CPU total: 5 x (182 to 222) + 5 x (113 to 133) = 910 to 1,110 + 565 to 665 = 1,475 to 1,775 s, about 25 to 30
     CPU-min. Plus one 1% dry run first (NOT A RESULT; compiles and caches _kernel_d20 once, about 1 min) so parallel
     jobs do not compile at the same time.
   - Parallel rule: n jobs = min(10, free logical cores - 4, floor((0.70 x total RAM - RAM in use) / peak job RAM)) on
     the i7-13700K (16 physical, 24 logical). Peak job RAM is measured on the first counted job alone (peak working set
     at the end of its day 1) before the rest launch; it is not known now (NOT VERIFIED). With an idle PC (about 22
     free logical cores, so up to 18 slots) all 10 jobs run at once: wall about the slowest B-rec x 1.3 to 1.6 for the
     E-cores and shared memory bandwidth, 222 x 1.3 to 1.6 = about 290 to 360 s, about 5 to 6 min. On two queues
     instead: (1,775) / 2 = about 890 s, about 15 min.
   - PC against cloud: PC about 5 to 15 min wall at money 0; neura-1 adds up, sync and down (several minutes) and an
     hourly charge for the same CPU work, so PC. Below Normal; no study server; AION2 and Unreal closed (busy check);
     money 0.
9. Version: D18's version files plus cpm/circuit_d20.py and a0/d20.py; params_d18.json unchanged. D20 is a recording,
   not a rescue: no D18 number, gate, prediction score or sentence is changed by it, except that review section 5's
   ESTIMATE split is replaced by the measured split once C1 and C3 pass.
