# Deviations from TESTS_DECLARED.md (commit ff5082e)

Numbered, dated, with the reason. Written before the result they could affect, unless marked otherwise.

## D1 (2026-10-29, before any test run): one shared unrehearsed set
Section 1.1 asks for 30 unrehearsed associations (test 5), 30 matched unrehearsed (test 5c) and two 30-item arms for
5b. With 24 places and 9 event groups there are 216 place-event pairs, and the designed items must be pairs that happen
exactly once, so 30 + 30 + 30 + 30 + 30 + 30 one-shot items did not fit. One set of 30 unrehearsed items serves as the
control of tests 5 and 5c and as the light arm of 5b. Every arm still has 30 items; all four 14-day arms start in the
same window (days 3 to 24), so ages match. Effect: the three comparisons share their control, so they are not
independent; reported as such.

## D2 (2026-10-29, before any test run): event cells reached through CA3 with fixed return synapses
Section 7 limits learning to place-to-CA3, event-to-CA3 and CA3 recurrent synapses. Recall of an event cell group from
a place needs a path from CA3 back to the event cells. Each event group drives its own 40 CA3 cells (plastic, as
declared) and those cells project back to the group by fixed synapses; the association itself is stored only in the
learned CA3 recurrent and place-to-CA3 synapses. No extra plastic set.

## D3 (2026-10-29, before any test run): theta-style route sequences at arrival
Verified gap (owner): nothing was simulated between visits, so consecutive places never fell within the 20 ms STDP
traces; CA3 could not learn route order and test 6a could not pass for a reason unrelated to replay. Mechanism, defined
from biology by the neuro-auditor (audits/2026-10-29_d3_theta_sequences.md), not from 6a's score, identical in Stages A
and C and in every arm of test 6: at arrival at each visit, the path just walked (the last visited place, every place
passed through, the arrival place; at most 4, ending at arrival) is presented as compressed sequences, 25 ms per place,
the rest of each 125 ms theta cycle silent, 8 cycles (1 s); same encoder pattern and rate as a visit; plasticity under
the same rules; event cells off. Not run after the last visit before sleep. The owner's sketch said about 100 ms per
place at the end of a visit; the auditor's values follow theta data (one cycle holds 3 to 5 assemblies of 20 to 30 ms;
a sequence after stopping would be awake replay, not theta). The repetition count (8) is a declared modelling choice.
If Stage C logs carry no pass-through positions, visits only (path of 2) in both stages. Guards (reported, no test
changed): 1 s settle with input off before sleep in every arm; 6a also reported without the first 1 s of sleep; route
transitions recovered listed with their time of day; match reported separately for transitions new that day; decoded
pass-through places collapsed, not errors; sleep decoder templates from visit windows only. CA3 spikes per 25 ms slot
are reported; if CA3 does not fire within a slot that is recorded, not fixed by lengthening the slot. Thresholds
unchanged; if 3b fails it is reported as a result.

## D4 (2026-10-29, before any test run; no recall score computed on any run): event ensembles in CA3 and one CA3
homeostasis rule
Seed 1 stability checks (TUNING_LOG) failed test 7 under three population homeostasis variants. The cause was
structural: 9 event groups each drove 40 CA3 cells (about 296 distinct) at w 20 mV, about 3x the drive of place input,
so one CA3 gain could not keep both the place-cue active fraction and the CA3 interneuron rate within limits. Owner
decision 2026-10-29, values from the neuro-auditor (audits/2026-10-29_d4_ca3_events_design.md). (1) Each event group
reaches a random ensemble of 12 CA3 cells (circuit RNG, in W.GROUPS order, overlap allowed), with p 0.75 from each
event cell, start weight equal to w_ec_ca3 (same parameter), the same STDP and per-set ceiling; the set stays
plastic (set 2). The fixed return path from the ensemble to its group uses p 1.0 at 3.33 mV, keeping the summed
return drive of D2. No CA3 cells are reserved; this amends D2's "40 CA3 cells". No LEC to DG input. (2) The
population rate homeostasis is removed. One rule replaces it: per-cell intrinsic excitability theta_i added to rest,
updated once per lived day from the fraction of the day's visit windows in which the cell fired at 3.33 Hz or more
(2-day running mean), set point 0.10, step 10 mV x error clipped to +/-1.5 mV a day, bounds +/-5 mV; sleep, D3 slots,
rehearsal cues, the dose arm and probes are not measured; off with plasticity off; frozen in acute lesions. Weight
sum conservation keeps fixed initial targets. Sources: Hargreaves 2005 (PMID 15961670), Komorowski 2009 (19657042),
Denny 2014 (24991962), Vazdarjanova and Guzowski 2004 (15269259), Mizuseki 2012 (22367959), Hengen 2013 (24139038),
Hengen 2016 (26997481), Desai 1999 (10448215), Royer and Pare 2003 (12673250). The ensemble size, the 0.75 drive
match, the return weight and the theta gain, step and bound are declared modelling choices. Thresholds unchanged.
Decision on seed 1 days 1 to 38 test 7 only; if test 7 fails, stop. Guard reported without a threshold: test 1 with
theta set to its mean during probes.

## D4b (2026-10-30, before any D4b run; no recall score computed on any run): feedback-driven CA3 interneurons and
the CA3 excitability rule measured in test 7's units
The D4 build check (audits/2026-10-30_d4_build_check.md) found D4's theta rule saturating by construction: CA3
interneurons rested 2 mV below threshold and fired at about 16 Hz almost regardless of CA3 (a tuning shortcut), about
11.5 mV of mean inhibition kept 72 to 80% of CA3 cells silent, and +5 mV (even +10 mV) could not recruit them, so
about 55% would sit at the bound. Owner decision 2026-10-30, values from the neuro-auditor
(audits/2026-10-30_d4b_design.md), with two binding conditions, verbatim: "1. Root cause first: CA3 interneurons
should be driven mainly by CA3 pyramidal feedback, as in biology, not by a tonic resting level set during tuning. The
auditor sets the values from biology, logged before any run, then the 2-day smoke test and the endpoint test, then
the 48-day run. 2. D4b is the last in-house attempt. If its stability run fails, stop and propose D5: take the stable
CA3 from KaliLab/ca3net (Ecker 2022), with licence checked and authors credited, fit it to our tests and cell limits,
and report what had to change. No recall score is computed until a design passes test 7." Changes: (1) CA3
interneurons rest at -65 mV (15 mV below threshold; ca3net basket cells 17 mV), so they fire only when driven by
CA3 pyramidal cells; dgi and ca1i unchanged. (2) CA3 to CA3-interneuron weight 16 (unitary EPSP 4 mV, top of the
1 to 4 mV range of Miles 1990, compensating an in-degree of 160 against about 800 in ca3net and about 35,000 synaptic
inputs in vivo, Tukker 2013); chosen among 4, 10 and 16 on seed 1 days 1 to 2 (TUNING_LOG). (3) The excitability rule
of D4 is kept (per cell, set point 0.10, running mean 0.5, gain 10 mV, cap 1.5 mV/day, bound 5 mV) but measures the
fraction of 300 ms visit bins in which the cell fired at least once, the place-cue read of test 7. (4) More than 25%
of CA3 cells at the theta bound on day 38 fails the run like a test 7 violation. Sources: Miles 1990 (PMID 2231426),
Ecker et al. 2022 (PMID 35040779; code KaliLab/ca3net, MIT licence), Tukker et al. 2013 (PMID 23595740), Mizuseki et
al. 2012 (22367959), Hengen 2016 (26997481), Thompson and Best 1989 (2746333). The rest gap, the weight at the top of
the measured range and the bin measure are declared modelling choices. Thresholds unchanged. Decision on seed 1
days 1 to 38 and the day-38 probes.

## D5 (2026-10-30, before any D5 run; no recall score computed on any run): CA3 from KaliLab/ca3net (Ecker et al.
2022), standalone stability check first
D4b failed its 48-day decision on world 1 (TUNING_LOG 2026-10-30: 43.9% of CA3 cells at the excitability bound on day
38, one day-38 cue at 4.875%); per the owner's condition 2 of D4b the in-house CA3 is replaced. Owner decision
2026-10-30, binding: (1) the circuit limit is raised so ca3net keeps its published size (D5a); (2) before any
integration, ca3net alone, with its own STDP running online through 10 lived days of world 1's place input, must stay
inside test 7 (per cue for CA3; the bound rule if a homeostasis is added); if it sparsens, report before more work
and propose the biological fix; (3) licence: MIT text kept verbatim, Ecker et al. 2022 and KaliLab credited, copyright
line noted as found, no email to the authors. Credit: the CA3 model, its cell, synapse and connection parameters and
its symmetric STDP rule are from Ecker A, Bagi B, Vértes E, Steinbach-Németh O, Karlócai MR, Papp OI, Miklós I, Hájos
N, Freund TF, Gulyás AI, Káli S. Hippocampal sharp wave-ripples and the associated sequence replay emerge from
structured synaptic interactions in a network model of area CA3. eLife 2022;11:e71850, doi 10.7554/eLife.71850, PMID
35040779; code github.com/KaliLab/ca3net (commit dc0cf27b), MIT licence. The licence file's copyright line reads
"Copyright (c) 2015 yaringal" (noted as found; it does not name the authors); the full licence text is kept verbatim
in vendor/ca3net/LICENSE next to any code taken from the repository. What changes in the check
(audits/2026-10-30_d5_plan.md section 3): ca3net's STDP runs online on the network's own spikes (the published
model learns offline from imposed spike trains), with its 0.62 post-learning scale folded into w_init, wmax and the
amplitudes (algebraically identical); cpm's EC encoder drives the PCs through a fixed perforant path (p 0.15, PC
excitatory kinetics) whose single weight is chosen once on day 0 with plasticity off from a fixed grid, nearest a
place-cue active fraction of 10%; lived-time decay of section 2 (tau 6 days) in the deciding arm; Brian2 2.9.0,
Cython runtime, dt 0.1 ms (D5b). Decision on arm A, days 1 to 10, test 7 per cue for CA3 plus a declared drift
projection to day 38; arms B (no decay) and C (ca3net's published matrix as start) reported only. Declared modelling
choices: the perforant path probability and kinetics, the 10% calibration target, the grid, the drift projection.
Thresholds unchanged. CA3_replay (Liao et al. 2024) carries no licence: no code from it is used.

## D5a (2026-10-30, before any D5 run): circuit limit raised to keep ca3net's published size
Section 7 limits the circuit to 2,000 to 6,000 cells. That cap was a cost choice, not a biological constraint (owner
2026-10-30). For D5 the CA3 keeps ca3net's published 8,000 pyramidal and 150 basket cells; the limit becomes at most
12,000 cells (integrated circuit planned at 11,744: EC 1,284, DG 1,680, CA3 8,150, CA1 450, event cells 180).
Poisson input processes (ca3net's mossy fibre generators, while they stand in for DG in the standalone check) are
inputs, not cells. Expected cost (plan section 3.6 and 6): standalone check about 0.7 to 1.4 h per arm on one core;
one integrated 48-day world about 4.5 to 7.3 h on one core, above test 9's 2 h. Test 9's thresholds are not changed
by this deviation; a breach is reported as a test 9 failure unless the owner decides otherwise. Runs go to neura-1
(Hetzner cpx62, 16 vCPU, 30 GB, CPU only).

## D5b (2026-10-30, before any D5 run): 0.1 ms step for the D5 circuit
Section 2 fixes a 0.25 ms step. ca3net's synapses have 0.25 to 0.3 ms rise times and a 1.2 ms basket-to-basket decay
(Bartos 2002 as cited in its code) and were fitted and published at Brian2's default 0.1 ms; at 0.25 ms these
kinetics are not resolved. The D5 circuit runs at 0.1 ms throughout. Lived-time rules (window lengths, decay, sleep,
probes) are unchanged. Effect: cost about 2.5x per simulated second against 0.25 ms; included in D5a's estimate.

## D5v (2026-10-31, before any D5v run; no recall score): Vogels homeostatic iSTDP at basket to pyramidal synapses
Vogels-type homeostatic inhibitory plasticity at BC to PC (Vogels, Sprekeler, Zenke, Clopath, Gerstner 2011, Science
334:1569, PMID 22075724; rule and values from the authors' code, ModelDB 143751: tau 20 ms, eta 1e-2 nS,
alpha = 2 rho0 tau, clip [0, 100 nS]), rho0 0.50 Hz (Mizuseki et al. 2012, CA3 RUN mean), start 0.65 nS, no
lived-time decay on these weights, learning off in probes. The only change against D5 arm A (seeds, w_pp 0.1 nS,
schedule, decay, limits unchanged). M6 in force. Smoke (days 1 and 2) gates the 10-day arm A by
audits/2026-10-31_d5v_vogels_declaration.md section 5.1. Report-only: cue minus background, PCs above 100 Hz, BC to PC
weight statistics. Declared beforehand: excitatory weight-drift failure (section 5.3) with heterosynaptic control as
the next step; LAG with ETA_ALT 0.3 nS (owner) as the only rule retune. The paper's text and SOM were not readable;
values not verified there are marked in the declaration. Owner approval 2026-10-31: "Vogels test: yes, as the auditor
declared (one change, 2-day smoke then 10-day arm A, report-only additions, weight-drift failure and heterosynaptic
next step declared in advance)."

## D6 (2026-10-31, before any A0 code; no recall score computed on any run): Stage A0 protocol
Plan: audits/2026-10-31_stage_a0_plan.md (neuro-auditor). Owner approval 2026-10-31, verbatim:
"The rule 'no recall score until a design passes test 7' is amended for Stage A0 only. A0 may compute recall scores on
D4b frozen after lived day 5, on worlds 7 to 11, with guards G1 and G2 deciding before any recall is read. A0 results
are never reported as Stage A results or as progress on test 7, and the rule stays in force for every other run."
Owner decisions the same day: (home, sleep) is fixed by D6d for A0 and, by its own deviation (D7), in the frozen Stage
A scorer now, before any Stage A run; if G2 blocks scoring, that is reported as the result; test 8c's predicted fail is
reported as a property of the D2/D4 wiring; the neuro-auditor reviews the results before any claim is written.
Protocol: learning on lived days 1 to 5 only, then a freeze, then one battery (plan 1.3). Tests that apply (plan 1.4),
thresholds as in TESTS_DECLARED.md section 5: 1 (hit rate >= 0.80 in the 0 to 2 day bin, false recall <= 0.10; probed
once at the freeze, not on days 39 to 48; the 8 to 14 day bin does not exist; "falls with age" reported only, bins 0 to 2
and 3 to 7), 1b (>= 0.60 on the designed items formed on days 3 to 5 that had no rehearsal re-cue before the freeze, age
0 to 2 days, not "next day"), 2 (accuracy >= 0.70 AND >= chance + 0.40, one cue per event group at the freeze), 3
(reported against its thresholds beside the control, at the freeze), 4 (r >= 0.80, >= 0.81, trained minus novel >= 0.10,
at the freeze, "trained" = visited by day 5), 6b (<= 0.25 at the freeze), 8a and 8b (at the freeze), 8c (its own run,
event-to-CA3 plasticity off from day 1, pairs formed on days 1 to 5), the 5.1 controls (plasticity off at all 5 seeds,
D6c; shuffled labels; base-rate predictor). Tests 5, 5b, 5c, 6 and 6a are not testable in A0; test 7 only as a guard on
days 1 to 5 (G1); test 9 reported. Pass rule unchanged: a threshold holds in at least 4 of the 5 A0 worlds and on the
mean over all 5. Every table carries "mechanism only, synthetic data" and the plasticity-off value beside every recall
number. A0 results are never reported as Stage A results or as progress on test 7. A0 does not pass, replace or soften
test 7, and D4b remains a design that fails test 7's decision rules by day 7 (bound) and day 38 (per cue).

## D6a (2026-10-31, before any A0 code): the A0 circuit is D4b exactly as built at commit ab6f156
cpm/circuit.py, cpm/run.py, cpm/world.py and cpm/encoder.py are unchanged since ab6f156 (git diff ab6f156 is empty for
them; sha256 of the LF files: circuit.py 365d73d9ea1b1283ff57eef3a949a69b7ed1e0603c05c929271f1c894ce229d1, run.py
38fd5e5188e72641778654b7e5b84c5f2ba47c47bfb6df3c9c0cd58ba8766a43, world.py
844f5f88145af7c5c0fa535c68878962b624db4297f4042a77a2504051175ae2, encoder.py
59cd2c776a9edb3ff305c07ba03d32aec12a4ac05719faa57d188170b5c0ecf1). Its default_params() is written to the frozen
parameter file a0/params_d4b_ab6f156.json (sorted keys, indent 1, LF), sha256
bd90f7200bf3b42bfa85a793c8714dd604a73b1d7a986ee8cdb6de8223e801b9; the A0 runner loads that file, checks its hash and
that it equals default_params(), and refuses to run otherwise. D4b failed its own 48-day decision; it is used here only
for days 1 to 5, where it was inside every limit. No constant changes for A0, before or after any A0 run. A0 code
lives in new files (a0/); it subclasses the driver without editing it.

## D6b (2026-10-31, before any A0 code): fresh worlds 7 to 11
A0 uses fresh worlds 7 to 11, generated once after D6a's hash is logged (this entry and the TUNING_LOG entry of the
same date). Worlds 2 to 6 stay ungenerated and untouched for the real Stage A, so A0 cannot leak test-world information
into a later circuit. World 1 (the tuning world) gets the pipeline run (plan section 5: main and plasticity-off control,
circuit seed 101).

## D6c (2026-10-31, before any A0 code): plasticity-off control at every seed
The plasticity-off control runs at circuit seeds 101 to 105 (frozen: 101 only), so every recall number has a paired
control with the same circuit and cues. Plasticity off also leaves theta at 0 (the excitability rule is off with
plasticity off), which is why lesion L0 exists. Shuffled labels and 8c run at circuit seed 101.

## D6d (2026-10-31, before any A0 code): truth of (home, sleep)
cpm/run.py runs the home "sleep" moment as the sleep phase and never drives the sleep event cells, yet cpm/tests.py
truth() counts (home, sleep) as a true pair every day. That pair can never be learned, so it is excluded from the truth
of tests 1 and 2 in every A0 condition alike. Because the world log has it, it is not counted as a never-true pair
either: it is removed from the scored pairs. Designed sleep items at other places are real events and stay. The same
defect in the frozen Stage A scorer gets its own deviation (D7).

## D6e (2026-10-31, before any A0 code): A0 lesions at the freeze (acute, weights restored after each)
Each with its own 100-cue baseline drawn in that state (TESTS_DECLARED section 4).
- L0 reset (core): every plastic weight set back to its start value w0; theta kept as learned. Thresholds: test 1 hit
  (0 to 2 d) <= control hit + 0.10; test 2 accuracy <= control + 0.10; test 4 trained minus novel < 0.10.
- L2 shuffle (core): within each plastic set, the learned changes (w - w0) permuted across synapses (same distribution
  and sum, structure gone). Same thresholds as L0.
- L1 theta reset (reported): theta set to 0 for every CA3 cell, weights kept. Prediction: hit stays within 0.10 of
  intact. If hit falls by more than 0.10, the claim becomes "synapses plus intrinsic excitability" and is reported as
  such.
- L0 per set (reported): reset of set 1, set 2, set 3 one at a time. Prediction: set 1 or set 3 reset lowers test 1,
  set 2 reset lowers test 2.
- 8b on recall (reported): CA3 recurrent synapses off on the 24 place cues, own baseline. Prediction: partial loss only.
- Frozen 8a and 8b at the freeze (8b core); 8c its own run, event-to-CA3 plasticity off from day 1. Prediction written
  beforehand: 8c likely FAILS, because sets 1 and 3 onto the ensemble cells can still bind place to event with set 2
  fixed. A fail is reported as a structural property of the D2/D4 wiring, not explained away (owner 2026-10-31).
Core verdict of A0 (declared beforehand): guards G1 and G2 pass, tests 1, 2 and 4 pass, the plasticity-off control
fails tests 1, 2 and 4 as frozen, L0 and L2 pass, 8b passes. Everything else is reported against its own threshold.

## D6f (2026-10-31, before any A0 code): guards G1 and G2 and the stop rule (plan section 3)
G2, sparseness and selectivity before any recall is scored, at the freeze and in every lesion state, for the control
too (a silent control cannot fake a "control fails"). The scorer computes G2 first; if G2 fails in a run, that run's
recall is "not shown" (counted as a fail, not dropped). Items: CA3 active per place cue, every cue inside 5 to 30%; DG
active, mean over cues, 2 to 10%; background: no-cue CA3 active fraction <= 0.5 x mean place-cue fraction AND mean cue
minus no-cue >= 2.5 points; place selectivity: mean CA3 overlap of place pairs with input overlap <= 0.30 at least 0.30
below the mean same-place overlap (repeat cue); no seizure: no 1 s window above 50 Hz in any excitatory layer during the
battery, CA3 interneurons <= 60 Hz, at most 1% of CA3 cells above 100 Hz in any read window; event cells not globally
on: at most 5% of place cues with 5 or more of the 9 groups above threshold; baseline floor: each group's 99th
percentile reported, and if it is 0 Hz the group's false recall is reported beside its hit rate; freeze hash: weights
and theta unchanged through the battery.
G1, every lived day 1 to 5, per run (main and every control): the frozen test 7 limits on the day's rates (excitatory
0.05 to 20 Hz, DG 0.02 to 2 Hz, interneurons 1 to 60 Hz), no 1 s window above 50 Hz, no silent layer with input on,
all weights in [0, cap], at most 20% at cap; the D4b bound rule, at most 25% of CA3 cells at the theta bound; new daily
weight-restored cues (24 places and one no-cue window, learning off): every cue's CA3 fraction inside 5 to 30%, and the
background rule of G2. Report only: CA3 silent-in-every-bin fraction, fraction of CA3 cells above 100 Hz, weight
histogram per set. The daily guard cues shift the circuit's random stream, identically in main and control; no
learning from them.
Stop rule (decided on stability, never on recall): a G1 failure on day d stops that run's learning. If d is 4 or 5, the
run is frozen from its saved end-of-day d - 1 state (the driver saves weights and theta after every day's sleep) and
analysed at that L, flagged in every table. If d is 1 to 3, the run is "unstable during learning" and counts as a fail
of A0 for that seed. A world in which 2 or more of its 5 main seeds stop before day 3 fails A0. If the world-1 pipeline
run trips G1 or G2 at all: stop before any A0 run on worlds 7 to 11 and report. Nothing is tuned; any fix is a new
design with its own deviation.

## D6g (2026-10-31, before any A0 code): builder's readings of D6 to D6f
The plan leaves these points open; the builder fixes them here before any code, for the neuro-auditor's review. None
adds, removes or loosens a threshold.
1. Day order (plan 1.3): on each day d, visits, rehearsal and sleep as cpm/run.py, the end-of-day excitability update,
   then the saved end-of-day state (weights, theta, its running mean, membrane, current and trace state, CA1 and CA3
   templates, the lived clock), then the 25 daily guard cues and G1, then (days 1 to 4) the driver's own day probes. On
   the freeze day the freeze follows G1 and that day's driver probes are not run ("before that day's probes"). A
   fallback freeze at L = d - 1 restores day L's saved state.
2. Lived time: every battery probe carries the lived time of the freeze (the start of day L's sleep); truth and ages use
   events at or before that time.
3. Freeze hash: sha256 of the plastic weight vector, theta, its running mean, the weight-sum targets, the CA3 resting
   levels and the synapse enable flags, taken at the freeze, checked before and after every probe; each lesion state
   has its own hash, checked before and after each of its probes, and the frozen hash is checked again after each state
   is left and at the end. During learning every probe's hash after equals its hash before. Any mismatch stops the run
   as a harness fault. Lived-time decay is switched off explicitly at the freeze.
4. G2 needs a no-cue window and repeat cues in each state, and test 4 needs never-visited full cues in each state, so
   each lesion state gets, beside the plan's cues (own 100-cue baseline, 24 place cues, 9 event cues, and for L0, L1, L2
   the 30 half cues), one no-cue window and a second cue of the 12 similar-pair places, and L0, L1, L2 also the 6
   never-visited full cues. 8b on recall: own baseline, 24 place cues, the no-cue window and the 12 repeat cues, all
   with the recurrent synapses off.
5. Readings of G2: active = at least 1 spike in the 300 ms read (test 7's reading). Battery cues last 0.5 s, so no whole
   1 s window exists; the seizure item is read per cue: no cue's 300 ms read-window mean above 50 Hz in DG, CA3, CA1 or
   event cells (a shorter window is the stricter read), no cue's CA3 interneuron read-window mean above 60 Hz, and in no
   cue more than 1% of CA3 cells above 100 Hz (more than 30 spikes in the 300 ms read). Every probe of the state counts,
   its baseline cues included; the intact state includes the 8a and 8b acute-lesion cues. Selectivity: the dissimilar
   pairs are every pair of the 24 places with encoder overlap <= 0.30; same-place overlap is the cosine of a place's cue
   and its repeat cue over the 12 similar-pair places. "Above threshold" for event cells is above the group's 99th
   percentile of the state's own baseline.
6. Readings of G1: day rates as the frozen t7 code (CA3, CA1 and event cells 0.05 to 20 Hz; DG 0.02 to 2 Hz; DG, CA3 and
   CA1 interneurons 1 to 60 Hz); the largest 1 s bin of each excitatory layer <= 50 Hz; no visit window with a silent
   layer and no guard cue with DG, CA3 or CA1 silent; plastic weights in [0, cap] with at most 20% at cap; theta at the
   bound <= 25%; each of the 24 guard place cues with CA3 inside 5 to 30%; the G2 background rule on the guard no-cue
   window. Report only as plan 3.2 (weight histogram: 20 bins over [0, cap] per set).
7. Not shown: a state that fails G2 gives no recall value; every test that needs it is "not shown" for that world and
   seed, which counts as a fail of that test there. A world's value is the mean over its 5 seeds; it is "not shown"
   (a fail in the 4 of 5 count) if any of its seeds is not shown or stopped. The mean over worlds is over the worlds
   that have a value, with that number printed beside it. Pooled statistics use the pairs where both sides were shown,
   with the number left out printed beside them.
8. Pairing: a main run and its control are paired only if both froze at the same L; otherwise every paired comparison
   for that world and seed is not shown.
9. Controls: in the plasticity-off control every plastic weight equals w0 and theta is 0 at the freeze (checked; a
   mismatch is a harness fault), so L0, L1, L2 and the per-set resets would equal the intact state; the control runs
   days 1 to 5, G1, the freeze and the intact battery. Shuffled labels and 8c likewise.
10. Test 1 rows: the 24 place cues at the freeze x 9 groups; true if the world log has the pair at or before the freeze
    time, age = lived days since its last time there; never true = no occurrence at or before the freeze; age bins as
    the frozen t1 code. (home, sleep) is removed from the rows (D6d).
11. Test 1b items: designed items of days L - 2 to L (all on day 3 or later by design) with no rehearsal re-cue before the
    freeze: the unrehearsed and heavy arms, test 5 rehearsed items with item day + 2 > L, test 5c items with item day +
    1 > L. Recalled = the item's group above its threshold in the freeze place cue of the item's place.
12. Test 2: the frozen t2 code on the state's 9 event cues; true places = where the group happened at or before the
    freeze; CA1 templates as the driver keeps them (each place's latest visited day, at most L).
13. Test 4: the frozen t4 code with day L; trained = visited (dwell >= 2 lived minutes) by day L. Tests 3, 8a and 8b: the
    frozen code with day L. Test 6b: the frozen lure rule on the freeze place cues.
14. Base-rate predictor: the frozen predictor with event frequencies counted from the log up to the freeze time (the
    frozen code counts all 48 days, which would use days after the freeze).
15. 8c: lesion_ev_plast_from 1; new-pair hit = test 1 hit over every true pair at the freeze (formed on days 1 to 5);
    pass as frozen: hit <= false recall + 0.10 and test 3a passes. Test 1b items reported beside it.
16. L2: one permutation of (w - w0) across all synapses of each plastic set, numpy default_rng(circuit seed + 2002). In
    D4b each set starts at one weight with one cap, so this permutes the set's weights (histogram and sum kept).
17. Statistics (plan 2.4): per (world, seed), paired vectors over items; T = mean over worlds of the mean over seeds of
    the mean paired item difference. Exact McNemar per world over item x seed pairs (frozen mcnemar code). Sign-flip:
    each item's difference gets a random sign within its (world, seed), 10,000 draws, two-sided p = (1 + count of |T*|
    >= |T|) / 10,001. Hierarchical bootstrap: 10,000 resamples of worlds, then seeds within each world, then items within
    each seed, with replacement; percentile 95% interval; the one-sided 95% upper bound of L0 and L2 is the bootstrap
    95th percentile. Continuous measures (test 4 r, 8b): the same on per-place values. Statistics RNG:
    default_rng(20261031).
18. Core verdict mapping: test 1 = A0-1a, A0-1b, A0-1c and A0-1e, with shuffled labels at chance for test 1 (frozen 5.1:
    a control passing where it must fail makes the test not shown); the control fails test 1 = A0-1d; test 2 = A0-2a,
    with shuffled labels at chance for test 2; control = A0-2b; test 4 = A0-4a; control = A0-4b; L0 and L2 = A0-L0 and
    A0-L2, each with the three thresholds of D6e; 8b = A0-8b. Per world for A0-1c and A0-1e: the mean over seeds of
    each seed's difference. Reported: A0-1f, falls with age, L1, the per-set resets, 8b on recall, 8a, 8c, 3, 6b.
19. World 1 pipeline: G1, G2, the item counts and the spread of the per-place r differences are read; any recall score
    computed on world 1 is written to results/a0/sealed/ with its sha256 logged, and is opened only with the A0
    results; no report reads that folder.
20. Order: the count step builds the world logs of worlds 7 to 11 (no circuit) before the world-1 pipeline run, as plan
    5.3 orders; plan 3.2's "stop before any A0 world is generated" is read as "before any A0 run on worlds 7 to 11".

## D7 (2026-10-31, before any Stage A run; owner decision): (home, sleep) removed from the Stage A scorer
Finding F-A0-1 (audits/2026-10-31_stage_a0_plan.md): cpm/run.py runs the home "sleep" moment as the sleep phase and
never drives the sleep event cells, yet the frozen cpm/tests.py truth() counts (home, sleep) as a true pair every day:
test 1 counts a sure miss per home probe and test 2's sleep cue has an unlearnable target. Owner decision 2026-10-31:
fixed by its own declared deviation in the frozen Stage A scorer now, before any Stage A run. Change in cpm/tests.py
only: truth() leaves out (home, sleep), and recall_by_place() drops that pair, so it is neither a true pair nor a
never-true pair in tests 1, 2, 6b, 8c and the base-rate predictor. Designed sleep items at other places stay. No
threshold changes; no Stage A run has been made.

## D6h (2026-10-31, before any world is generated for use): how A0 and Stage A choose their worlds
Supersedes: D6b's "fresh worlds 7 to 11"; TESTS_DECLARED.md 1.1 and 3 ("worlds 2 to 6"); plan
(audits/2026-10-31_stage_a0_plan.md) 2.2 and 5.3 ("worlds 7 to 11"); D6g items 19 and 20; plan 2.1's "If short"
column (a world short of a minimum is now rejected, not run). Reviewed by the neuro-auditor
(audits/2026-10-31_d6h_world_rule_review.md); its seven changes are in this text.
Why: the frozen generator (cpm/world.py) rejects worlds 7, 8 and 10 (designed similar pair (2, 3) at input overlap
0.838, 0.870, 0.838; limit 0.80 +/- 0.03) and world 9 (29 of 30 t5c_daily items fit); world 11 builds but has 7 lure
cases at day 5 (minimum 10). The generator and its validity rule are not changed.
Owner decision, verbatim: "A0 uses the first five seeds from 11 upward that pass the generator's validity rule and the
plan's item minimums, in seed order." and "Stage A uses the first five seeds from 2 upward that pass the same validity
rule and item minimums, excluding world 1 and every seed A0 uses. Worlds 2 to 6 are not generated before this is
committed."
Rules, fixed before any count or simulation of a candidate seed:
1. Validity: cpm/world.py builds the seed without raising (ValueError or AssertionError, which includes its graph
   rule). TESTS_DECLARED 1.1's designed item counts (30 per arm; 30 new pairs for test 6), which the generator
   enforces by raising, are part of this rule.
2. A0 item minimums (a0/count_step.json, plan 2.1), counted at the A0 freeze (end of lived day 5) from the world
   schedule only, with no circuit run: true pairs aged 0 to 2 days at least 15, never-true pairs at least 100,
   one-shot (1b) items at least 8, test 2 groups at least 6, visited places at least 18, lure cases at least 10.
3. Order: seeds are tried in increasing order; the first five that pass are used; a seed that fails is recorded with
   every failing count and its reason and is never used for that stage. No seed is skipped or chosen for any other
   reason.
4. A0 is drawn first (from 11 upward). Stage A is drawn after (from 2 upward), excluding world 1 and the five A0
   seeds; seeds A0 rejected (11 included) stay eligible for Stage A. Stage A's minimums are new (TESTS_DECLARED has
   none) and must hold at every probe time of the frozen scorer: true pairs aged 0 to 2 days at least 15 and
   never-true pairs at least 100 at the end of each held-out day 39 to 48; one-shot items at least 8; event groups
   with a true place aged 0 to 14 days at least 6 on each event-cue day 38 to 48; visited places at least 18 by day 38
   and by day 48; lure cases at least 10 at the end of each day 39 to 48. Stage A is drawn only after its parameter
   file's sha256 is logged (TESTS_DECLARED 3), by its own declared counting path.
5. Seeds 12 to 40 were already built once for validity only (no counts, no circuit), before this rule; world 11's
   day-5 counts were seen (schedule only). Neither tells anything about an outcome. No recall exists on any world
   except world 1's sealed file. Worlds 2 to 6 have never been built and are not built before this entry is committed.
6. The chosen seeds, every rejected seed with every failing count, are written to TUNING_LOG.md before any further
   circuit run, the world-1 pipeline included.
7. No chosen world is ever replaced, for any reason (G1, G2, the stop rule, a missing result, any outcome). A harness
   fault reruns the same world and seed.
8. Hard limit: seed 200 for both stages. If fewer than five seeds pass by then, the stage stops and goes to the owner:
   no loosening, no partial set; the generator changes only by a new deviation. Expected: validity 17 of 29 = 0.59,
   times about 0.5 passing the counts = about 0.29 per seed, so about 5 / 0.29 = 17 seeds tried.
9. Provenance: record the commit, the sha256 of cpm/world.py, cpm/encoder.py and the counting script, the Python and
   numpy versions, and one hash per chosen world (of its built schedule). The world hash is checked before every run,
   cloud included; a mismatch stops the run as a harness fault.

## A0b (2026-10-31, after the A0 world-1 pipeline stopped and before any run on the D6h worlds; no recall score
read on any run; nothing tuned): per-cue CA3 floor by state role, pipeline gate on core states, paired L

Record kept: A0 as declared in D6 to D6h stopped by D6f on the world-1 pipeline run (world 1, seed 101; G1 failed on
day 5, weakest cue 4.625% < 5%; G2 failed in L1, cues 4, 8, 19 at 4.50%, 4.875%, 4.50%). That is the result of A0
attempt 1 and is printed in every A0 table and report. A0b is attempt 2. A0b was written after seeing the G1 and G2
guard data of that run and the neuro-auditor's review (audits/2026-10-31_a0b_floor_and_gate_review.md), without any
recall data. Superseded: D6f's per-cue CA3 item (G1 and G2), D6f's pipeline stop sentence, D6g items 6, 7 (as below),
8 and 19 for the attempt-1 file. Unchanged: every recall threshold of D6 and plan 2.3, the circuit and its frozen
parameter file (D6a), the D6h worlds and seeds, every other G1 and G2 item, the core verdict.

1. G1, every lived day, main and every control: each of the 24 guard place cues has a CA3 active fraction of at least
   3% (24 of 800 cells) and at most 30%, AND the mean over the 24 cues is inside 5% to 30%. The frozen test 7 per-cue
   reading (every cue inside 5% to 30%) is computed and reported every day, with the cues outside it; it does not
   gate A0. A0 claims nothing about test 7 (D6 stands).
2. G2, CA3 per place cue, by the state's role: in the states whose expected result is loss of recall (plasticity-off
   control, L0, L2, the three per-set resets, 8b on recall) every cue inside 5% to 30%, as D6f. In the main intact
   state and L1, every cue inside 3% to 30% AND the mean over cues inside 5% to 30%. Every other G2 item unchanged.
3. Pipeline stop (replaces "if the world-1 pipeline run trips G1 or G2 at all"): stop before any run on the D6h worlds
   if G1 (item 1) fails on any day in main or control, if any harness check fails, or if G2 fails in the main intact
   state, the control intact state, L0 or L2. A G2 failure in L1, a per-set reset or 8b on recall is reported and makes
   only that state not shown (D6g item 7); it does not stop the pipeline.
4. Claim rule for L1: the A0 storage claim may say "stored in synapse strengths" without qualifier only if L1 is shown
   in at least 4 of the 5 worlds and its hit stays within 0.10 of intact there (D6e). If L1 falls by more than 0.10 the
   claim reads "synapses plus intrinsic excitability" (D6e). If L1 is not shown in 2 or more worlds the claim reads
   "synapse strengths; the excitability share was not measured". A not-shown state is never reported as consistent
   with its prediction.
5. Pairing at a fallback L (replaces D6g item 8): when a main run is frozen at L = d - 1 by the stop rule, its paired
   plasticity-off control is frozen and analysed at the same L from its saved end-of-day L state (G2 and battery at
   that L); its later days are reported, not scored. Shuffled labels and 8c at seed 101 follow the main run's L the
   same way.
6. Sensitivity column: every A0b table also shows which runs and states would have been not shown under the original
   D6f per-cue rule and the core verdict computed under that rule. If the two verdicts differ, both are printed and the
   report says the result depends on A0b.
7. Sealed files: the attempt-1 world-1 recall file (sha256 52e93bd4b9a8...) stays sealed; it is never used for any
   claim, and if ever opened, only after the A0b verdict is committed, labelled "attempt 1, tuning world, not
   evidence". The world-1 pipeline is rerun under A0b (world 1, seed 101, same circuit hash); its days 1 to 4 G1
   records must equal attempt 1's exactly (a determinism check, a mismatch is a harness fault); its recall goes to a new
   sealed file, read only as D6g item 19 says. Then the D6h worlds 12, 14, 18, 19, 22 run.
8. Nothing else changes; any further change is a new deviation, declared before the run it affects.

Owner approval (2026-10-31), verbatim: "A0b approved exactly as written in section 5 of the auditor's review. Declare and commit before any run, then: code changes, build checks, 1% dry run, the world-1 rerun with the days 1 to 4 determinism check and recall sealed again, then the 60 runs on worlds 12, 14, 18, 19, 22. Same cloud safety as before. Neuro-auditor reviews before any claim is written."

## D6i (2026-10-31, record of what ran in A0b; written after the run, changes nothing): G2 band for shuffled labels and 8c
A0b item 2 does not name the shuffled-label and 8c states. The A0b code (commit 431d9da, before any A0b run) kept D6f's
5% to 30% per-cue band for them (their expected result is also a loss; "every other G2 item unchanged"). Accepted by the
neuro-auditor (audits/2026-10-31_a0b_results_review.md). Its only effect in A0b: 8c not shown in world 12. Also as run:
"stays within 0.10 of intact" (A0b item 4) was read in both directions; it did not matter (no storage claim).

## D10 (2026-10-31, before any D10 code or run; no learning; no recall of lived experience is scored): positive control of the recall readouts on D4b at ab6f156

Why: the A0b diagnosis (audits/2026-10-31_a0b_silent_readout_diagnosis.md) found both recall readouts silent by
design: no readout had ever been exercised against a known memory. Owner decision 2026-10-31, verbatim: "propose a
POSITIVE CONTROL, declared before any run: plant one place-event association by hand (set the weights a strong
learned association would have) and check that the declared readouts detect it, and that L0 removes it. No
learning experiment runs again until the readouts pass this." D10 scores the detection of a planted weight pattern;
it is not a recall score of anything lived, it makes no claim about memory, and it does not pass, replace or soften
any test of TESTS_DECLARED.md.

1. Circuit and state. The A0 circuit exactly as D6a fixes it (cpm/circuit.py, run.py, world.py, encoder.py at
ab6f156, parameter file a0/params_d4b_ab6f156.json, sha256 bd90f720...), world 1 (the tuning world), circuit seeds
101 to 105, run through the A0 runner's plasticity-off condition for lived days 1 to 5 and frozen at L = 5 as D6g
items 1 to 3 (this gives the frozen CA1 templates of each visited place and theta 0). At the freeze the runner's
existing check holds: every plastic weight equals w0 and theta is 0 (else harness fault). G1 is computed and
reported; it does not stop D10 (no learning happens). The days 1 to 5 G1 record of seed 101 is compared with the
A0b file w1_s101_plastoff.json and the comparison is reported (D10 runs on another machine; a mismatch is reported,
not a fault). Nothing in D10 changes a constant; D10 code lives in a new file (a0/positive_control.py) that
subclasses the A0 runner without editing it.

2. Strength. "Strong" is the cap of the learning rule, w_max_factor x w0 (set 1: 9 mV, set 3: 2 mV), on every
planted synapse, with the rule's weight-sum conservation applied: for each planted post cell and set, the
unplanted synapses of that set onto that cell are scaled by one common factor so the cell's incoming sum equals its
start target (if the planted synapses alone would exceed the target, they are set to target / count and the
others to 0; the number of such cells is reported, expected 0). Reason: A0b learning reached the cap at single
synapses in every set (G1 weight histograms at day 5: top bin 0.95 to 1.0 populated in all 25 main runs), so per
synapse the A0b maximum equals the cap; no stronger value is reachable by the rule, and no weaker value would test
whether a readout can see a strong memory. In count, the set-1 plant (about 108 synapses) is within what A0b put
near the cap (about 1,000 to 1,700 set-1 synapses in the top bin); the set-3 plant (about 120 to 140 synapses) is
more than A0b learning put at 0.75 cap or above (about 60 to 110). The plant is therefore at or above A0b
learning, never below it.

3. Which synapses. For a planted pair (place P, event group G), with ens(G) the 12 CA3 cells of group G
(c.ev_ca3[G]), EC(P) the 60 EC cells with R[P] above REST_HZ, and A(P) the CA3 place assembly of P = the CA3 cells
with at least 1 spike in the 300 ms read of at least 2 of 3 weight-restored full cues of P in the frozen unplanted
state:
- S1: set-1 synapses EC(P) to ens(G) (about 12 x 60 x 0.15 = 108): to cap.
- S3f: set-3 synapses A(P) to ens(G) (place to event; about 0.10 x |A(P)| x 12): to cap.
- S3b: set-3 synapses ens(G) to A(P) minus ens(G) (event to place; about the same count): to cap.
- Set 2 (group G's event cells to ens(G)) stays at w0. Reason: each ensemble cell's set-2 inputs come only from its
  group, so under sum conservation a learned group cannot raise them all; set 2 carries no place, so it is not
  part of a place-event association.
- Place learning (EC(P) to A(P), recurrence inside A(P)) is not planted in arms A and B, so any detection there is
  due to the association alone.
- Control pair (P', G'): its own synapses (the S1, S3f, S3b sets of P' and G') stay exactly at w0 and are excluded
  from the sum compensation; compensation is spread over the remaining synapses of each planted cell.
- Arm C (test 4 readout), a separate planted state per round: for place Q, set-1 synapses EC(Q) to A(Q) and set-3
  synapses inside A(Q), to cap with the same compensation; control place Q' left at w0.
After planting, the code checks and records: every planted synapse at its declared value, every touched (cell,
set) sum equal to its target within 1e-9, the counts per set, the fraction of plastic weights at cap (must be at
most 20%, G1's rule), and the planted state's hash, which is checked before and after every probe as for the A0
lesion states. L0 restores w = w0 (checked equal) and gets its own hash.

4. Pair choice, fixed before any run. Per circuit seed, numpy default_rng(30030 + circuit seed), 3 rounds. In each
round: draw G and G' among the 9 groups, unused in earlier rounds, with ens(G) and ens(G') disjoint; draw P and P'
among places 0 to 23 that have a CA1 template at L = 5, unused in earlier rounds, with encoder overlap of P and P'
at most 0.30; draw Q and Q' among the remaining places with a template, overlap at most 0.30. Redraw until the
conditions hold (at most 1,000 draws, else the seed is reported "no valid pair" and counts as a fail of every arm).
The world log's truth is not used: no learning happens, so only the planted pair is "true".

5. States and cues per round (all weight-restored, plasticity off, 500 ms cue, last 300 ms read, as
TESTS_DECLARED section 4):
- Planted AB state (S1, S3f, S3b of (P, G)) and its L0 state; planted C state (Q) and its L0 state.
- In each state: its own 100-cue baseline (the frozen random place-like cues), the 24 place cues, the no-cue
  window and the 12 repeat cues of the similar-pair places, so G2 (D6f with A0b item 2: the planted states use the
  learned-role band, the L0 states the loss-expected band) is computed in every state. An arm's round counts only if
  G2 passes in both of its states.
- Arm A (test 1 readout): 10 full cues of P and 10 of P'. Arm B (test 2 readout): 10 event cues of G and 10 of G'.
  Arm C (test 4 readout): 1 full cue and 10 half cues (the frozen random half of the active input cells) of Q and of
  Q'.

6. Readouts, as frozen, plus D11's no-answer rule.
- Arm A: a reading of group g on a cue is a hit if its rate is above the group's 99th percentile of the state's own
  baseline (tests.py rule, strict >). Planted hit = cue P, group G. Control false = cue P', group G'. Cross false =
  cue P read G, and cue P' read G.
- Arm B: decoded place = the template of highest Pearson correlation with the CA1 read vector (frozen t2), with the
  no-answer rule of D11 (an all-zero CA1 vector, a vector of zero variance, or a tie at the maximum is no answer and
  counts as wrong). Planted correct = cue G decodes P. Control false = cue G' decodes P'. Cross false = cue G decodes
  P'. Chance = 1/24. The no-answer fraction is reported per state.
- Arm C: r = Pearson correlation of each half cue's CA3 vector with the full cue of the same place in the same state
  (frozen t4). Difference = mean r(Q) minus mean r(Q').

7. Pass criteria, per arm, frozen thresholds reused. Each item must hold on the mean over the 5 circuit seeds AND in
at least 4 of the 5 (per seed: pooled over its 3 rounds, 30 cues per reading).
- Arm A: (A1) planted hit >= 0.80 (test 1's 0 to 2 day threshold); (A2) control false <= 0.10 and each cross false
  <= 0.10 (test 1's false recall threshold); (A3) in L0, planted hit <= 0.10 and planted hit minus L0 hit >= 0.70,
  with exact McNemar p < 0.05 over the 150 cue pairs (planted cue k against L0 cue k, all seeds pooled).
- Arm B: (B1) planted correct >= 0.70 and >= chance + 0.40 = 0.442 (test 2's threshold with one true place);
  (B2) control false <= chance + 0.10 = 0.142 and cross false <= 0.142; (B3) in L0, planted correct <= 0.142, with
  exact McNemar p < 0.05 over the 150 cue pairs.
- Arm C: (C1) difference >= 0.10 in the planted state (test 4's trained minus novel margin); (C2) difference < 0.10
  in L0 (D6e's L0 rule for test 4); (C3) planted minus L0 difference > 0 with sign-flip p < 0.05 (D6g item 17
  method on the 15 round values, 10,000 draws, default_rng(20261031)). Absolute r is reported against test 4's 0.80
  and 0.81; it is not a D10 item.
- Reported for every arm: per seed and pooled values, Clopper-Pearson 95% intervals on the pooled 150 cues (arms A
  and B), the planted ensemble's spikes per cue, event-cell spikes per group per cue, CA1 spikes per event cue,
  CA3 interneuron rate per cue.
- Verdict per arm: PASS only if every item of the arm holds. Each arm's verdict stands alone; it licenses only the
  readouts named in D11.
Sizing: a working readout is expected near 1.0 against a background near 0.01 to 0.07, an effect of about 0.9;
with 30 cues per seed the binomial standard error at 0.80 is 0.073, so a seed at a true 0.95 passes A1 with high
probability and a seed at a true 0.80 is a coin flip (borderline by design: the threshold is test 1's own).

8. Predicted outcome, written before any run (arithmetic in audits/2026-10-31_positive_control_declaration.md
section 4): arm B FAILS (every event cue gives no answer); arm A most likely FAILS on A1 (hit expected 0.05 to 0.5,
ceiling about 0.82), with A2 and A3 passing; arm C most likely PASSES. A failure is reported as the D10 result for
D4b; it is not explained away and nothing is tuned in response. Any readout fix is a new circuit version with its
own deviation, and passes only by D10 run on that version (circuit seeds 101 to 105 and, if any tuning used D10 or
seeds 101 to 105, also 106 to 110, which no tuning has seen).

9. Where and cost. On the PC, one process at Below Normal, after checking that AION2 is not running and Unreal is
closed; no cloud, no model calls, money cost 0. Per circuit seed: 5 plasticity-off lived days with the G1 guard
cues, about 540 simulated s (A0b plastoff runs: 502 to 542 s); 12 states x 137 state cues (100 baseline, 24 place,
1 no-cue, 12 repeat) x 0.5 s = 822 s; arm A and B cues 6 states x 40 x 0.5 s = 120 s; arm C cues 6 states x 22 x
0.5 s = 66 s; mapping cues 12 places x 3 x 0.5 s = 18 s; total about 1,566 simulated s. Five seeds: about 7,830
simulated s. At 0.468 wall s per simulated s (PC, TUNING_LOG) that is about 3,660 s = 61 min; at the cloud's 0.61,
about 4,780 s = 80 min. Peak memory about 300 to 700 MB. Two processes in parallel would halve the wall time at
about 1.4 GB.

10. Order: this entry and D11 committed; then D10 code and D11's no-answer rule, build checks (a 1% dry run marked
not a result; the plant checks of item 3 on seed 101), then the D10 run, then its record (D11) committed with the
commit hash it ran at. The neuro-auditor reviews the D10 result before any statement about the readouts is
written.

Owner approval (2026-10-31), verbatim: "D10 and D11 approved as written. Commit both, then build, build checks, 1% dry run, and the D10 run on the PC (AION2 and Unreal closed, Below Normal). Record and auditor review as declared."

## D11 (2026-10-31, before any D10 run and before any further recall score): a readout must be shown alive before any recall is scored

Owner decision 2026-10-31, verbatim: "Add a guard for future runs: a readout must be shown to be alive (positive
control passes) before any recall is scored." Applies to every run that scores recall: A0 attempts, Stage A,
Stage C and any learning experiment, every condition (main, plasticity-off, shuffled labels, 8c, sleep arms) and
every lesion state.

1. Positive control record. A recall score from readout R on circuit version V may be computed only if a D10
record for V exists in which R's arm passed. Version V = the sha256 of the LF bytes of cpm/circuit.py, cpm/run.py,
cpm/encoder.py and cpm/tests.py, plus the sha256 of the frozen parameter file; any change to one of them is a new
version and needs its own D10 pass. The record (results/positive_control/<V>/d10_record.json) holds V, the commit
the D10 run used, the per-arm verdicts and every D10 item, and is committed before any score that relies on it.
Readouts and the arm that licenses them: the event-group hit rule (tests 1, 1b, 5, 5b, 5c, 6, 6b, 8c, the
base-rate comparison, the shuffled-label control for test 1, the "who" report) needs arm A; the CA1 place decoder
(test 2, the shuffled-label control for test 2, the Stage C word-memory comparison) needs arm B; the CA3 half-cue
correlation (tests 4 and 8b) needs arm C. Test 6a decodes route sequences from CA3 and has no D10 arm: it is not
scored until its own positive control is declared and passed. Tests 3, 3a, 7, 8a and 9 are not recall readouts and
are not gated.

2. Scorer refusal. a0/score.py, the Stage A scorer and any later scorer check item 1 before reading any probe: if
the record is missing, belongs to another version, or the arm did not pass, the scorer writes "not scored: readout
not shown alive (D11)" for every test that needs that readout and computes no number for it; it never writes a
partial or provisional value. A scorer that cannot verify the record exits with an error. Dry runs may bypass the
check only with their output marked "not a result".

3. No-answer rule for the CA1 decoder (fixes the test 2 tie-break, cpm/tests.py lines 64 and 150). For an event
cue, if the CA1 read vector has no spike, or has zero variance, or its highest correlation is shared by two or more
templates, the cue gives no answer. A no-answer cue counts as not correct (it stays in the denominator), chance is
computed as before, and the fraction of no-answer cues is reported beside every test 2 accuracy. This applies to
test 2, its shuffled-label control and its plasticity-off control. It can only lower an accuracy that the tie-break
had inflated; it changes no threshold.

4. G2 liveness item (added to D6f's G2, computed in every state before any recall is read, without truth):
- Event-group readout: count the readings (24 place cues x 9 groups, minus (home, sleep)) above their group's
  threshold. The readout is alive in the state if the count is at least 6 (one-sided binomial p = 0.022 against the
  1% rate a 99th-percentile threshold allows at n = 215; 5 would give p = 0.066).
- CA1 decoder: alive in the state if at least one event cue gives an answer (item 3).
- CA3 half-cue correlation: alive if every half cue has at least one CA3 spike (G2's per-cue CA3 band already
  implies this; recorded explicitly).
- In the main intact state a dead readout fails G2 for that readout: every test that needs it is "not shown" for
  that run (D6g item 7: counts as a fail). In loss-expected states (plasticity-off control, L0, L2, per-set resets,
  8b, shuffled labels, 8c) a dead readout is reported, not failed, because silence there can be the true result; but
  a "control fails" or lesion verdict for a readout counts only if the same run's main intact state has that readout
  alive and item 1 holds. A readout that is dead in every cue of every state of a run fails the guard for that run.

5. What this touches. TESTS_DECLARED section 4 (readouts: a precondition is added, the readout definitions are
unchanged), test 2's scoring (item 3), section 5.1's controls for tests 1 and 2 (they count only with a live main
readout), D6f's G2 (item 4) and D6g item 7 (new "not scored" and "not shown" causes). No test threshold changes; the
only new numbers are guard rules (6 readings, one answer). The A0, A0b and D6i records are not rescored and their
verdicts stand as committed.

Owner approval (2026-10-31), verbatim: "D10 and D11 approved as written. Commit both, then build, build checks, 1% dry run, and the D10 run on the PC (AION2 and Unreal closed, Below Normal). Record and auditor review as declared."

## D12 (2026-10-31, before the measure is computed; exploratory, post hoc; no A0 test is passed, failed or rescored): a paired measure of the weak CA3 place-to-ensemble trace in the existing A0b runs

Why: the A0b diagnosis (audits/2026-10-31_a0b_silent_readout_diagnosis.md, section 2) reported pooled values
without a test.
- Main runs: 0.75 of 12 ensemble cells active at true pairs aged 0 to 2 days, against 0.44 at never-true pairs.
- Plasticity-off control: 1.25 against 1.28.
Pairs within a run share a circuit, so pooled items are not independent. This entry declares one paired test of
that difference, to be computed once on the existing A0b files, after this entry is committed. The measure was
chosen after the pooled means were seen, so it is exploratory and post hoc. It is not a recall score, it passes
or fails no A0, D10 or D11 item, and it changes no committed verdict. Design:
audits/2026-10-31_readout_fix_plan_and_trace_measure.md, section 10.

1. Data.
   - Exactly the 50 files w{12,14,18,19,22}_s{101,102,103,104,105}_{main,plastoff}.json in
     results/a0b_cloud/results/a0b/; the sha256 of each is logged before it is read.
   - Not used: world 1 (the tuning world, D6g item 19), anything in sealed/, the shuffle and evoff1 runs, and
     every lesion state.
   - A pair is used only if both files have a0.status "complete", both froze at the same L without fallback, their
     ev_ensembles are identical and their freeze-time place probes have identical lived times. Otherwise the pair
     is excluded and printed. An identity mismatch between paired files is a harness fault and stops the script.
2. Items.
   - In each file: the intact place probes at the freeze (tag "place", state "intact", place 0 to 23) x the 9
     event groups, minus (home, sleep) (D6d): 215 items.
   - Truth and age come from the world rebuilt by cpm/world.py (world hash checked, D6h item 9), using
     cpm/tests.py truth() and _age_days() at the probe's lived time t (D6g items 2 and 10).
   - Classes:
     - T02: true, age 0 to 2 days, with the bin edges of tests.t1;
     - Told: true, age above 2 days;
     - N: no occurrence at or before t.
3. Item value.
   - a = the number of the 12 CA3 cells in ev_ensembles[g] with at least one spike in the probe's 300 ms CA3 read
     (the probe's ca3 vector). A cell in two ensembles counts in both.
   - Secondary values: s = the summed spikes of those cells; any = (a >= 1).
4. Per-pair statistic.
   - For each item, d = a(main) - a(control).
   - Delta(world, seed) = mean of d over T02 - mean of d over N, with equal item weights within each class.
5. Estimate: T = the mean over the 5 worlds of the mean over each world's seeds of Delta.
6. Test.
   - H0: within each (world, seed) the main and control labels are exchangeable, so Delta is symmetric about 0.
     Two-sided.
   - Exact sign-flip: all 2^n sign vectors over the n used pairs (n = 25 expected), T recomputed with the same
     weights; p = (number of vectors with |T*| >= |T|) / 2^n.
   - Alpha 0.05. This is the only test of this measure.
7. Interval.
   - Hierarchical bootstrap, 10,000 resamples, numpy default_rng(20261031): worlds with replacement, then seeds
     within each world with replacement, then, within each pair, the T02 items and the N items with replacement.
   - Each item keeps its main and control values together.
   - The 95% interval of T is the percentile interval.
8. Reported.
   - T in ensemble cells and as T/12, with its interval and p.
   - The main-only and control-only (T02 - N) differences with bootstrap intervals.
   - d_z = mean / SD of Delta over the pairs.
   - The number of pairs and of worlds with a positive value; T leaving out each world in turn; the item counts per
     pair.
   - Descriptive only (intervals, no p): the same statistic for s and for any; Told against N; the event-cell
     group rate (the frozen readout) with the same statistic.
   - Minimum detectable effect stated beforehand: d_z of about 0.59, about 0.19 to 0.22 cells (plan, section
     10.2).
9. Wording.
   - If p < 0.05, the interval excludes 0 and T > 0: "Exploratory, post hoc: in A0b, a place cue at the freeze
     activated more cells of the CA3 ensembles of events that happened at that place in the last 0 to 2 lived days
     than of ensembles of events never there, relative to the plasticity-off control (T = x of 12 cells, 95%
     interval [l, u], exact sign-flip p = y, n pairs, 5 worlds). The fixed readouts did not carry this difference
     to the event cells or to CA1. It is a weak stored bias in CA3, not recall, and it passes no A0 test."
   - If p >= 0.05 or the interval includes 0: "Exploratory, post hoc: the pooled difference reported in the
     diagnosis did not hold under per-run pairing with the plasticity-off control (T, interval, p). By this
     measure A0b shows no reliable stored place-to-ensemble bias in CA3."
   - If p < 0.05 and T < 0: the same form, stating the opposite direction, reported as found.
   - Never used for this measure: "recall", "recalled", "remembers", "retrieval", "memory of the event", "partial
     or weak recall", "learned what happened where", or "significant" without "exploratory, post hoc".
   - The measure is never pooled with world 1, never counted toward A0-1a to A0-1f, A0-2a, D10 or D11, and never
     cited as evidence that a readout is alive.
10. Order and cost.
   - This entry is committed first.
   - The script a0/trace_measure.py (new file, no frozen code edited) is committed with its sha256 before it opens
     any run file.
   - One run on the PC, one process, Below Normal, after checking that AION2 is not running; the exact enumeration
     of 2^25 = 33,554,432 sign vectors is done in chunks.
   - Output to results/a0b_trace/ (json and md, sha256 logged).
   - Every table carries "Stage A0. Mechanism only, synthetic data. Not a Stage A result." and "exploratory, post
     hoc".
   - The neuro-auditor reviews the output before any statement is written.
   - Money cost 0.

Declared under the owner's instruction (2026-10-31), verbatim: "Also declare a measure for the weak stored trace found in the diagnosis (true-pair ensemble activation 0.75 vs 0.44 never-true, none in the control), with a proper paired test, to be computed on existing A0b files once declared."

## D13 (2026-10-31, before any code or run of it; no recall score): per-cell inhibitory homeostasis at CA3 interneuron to CA3 synapses with each cell's own set point, replacing the D4/D4b excitability rule

Why: the A0b dissection (audits/2026-10-31_learning_side_plan_and_scale.md, section 1) found that D4b's learning
puts main true pairs (0.75 ensemble cells) below control never-true pairs (1.28) through two shown parts: learned
set-1 weights lower CA3 participation for all cells (set-1 reset 7.6% to 12.7% per cue; L1 ensemble/other 0.93), and
the excitability rule pushes event-driven ensemble cells down (theta -0.71 mV against +2.16 mV; ensemble/other 0.49
intact, 0.93 with theta at 0; same in 8c). Over 48 days, feedback inhibition rises by 6 to 7.6 mV (CA3i 8.9 to 19 Hz),
more than theta's 5 mV bound (43.9% of cells at the bound on day 38). Owner decisions 2026-10-31, verbatim
(TUNING_LOG): "(a) the return-route deviation (plan section 9) is HELD; the learning side comes first, because main
true pairs (0.75 ensemble cells) fall below control never-true pairs (1.28). (b) For any new interneuron group (for
example deep-EC interneurons), interneurons are feedback-driven by the D4b rule, no exemption; a test 7 floor
failure is reported as the result. (c) The neuro-auditor plans (plan only) a learning-side design addressing the
sparsening (Zenke 2015 / Litwin-Kumar and Doiron 2014 rules) and assesses a larger CA3 scale, with neura-1 costs
for both scales."

1. Removed: the D4/D4b CA3 excitability rule (theta fixed at 0; the theta-bound STOP of D4b item 4 is replaced by
   item 4 below). D4's "one CA3 homeostasis rule" is kept: the rule below is the only CA3 rate rule.
2. Added: CA3i to CA3 synapses (p 0.30, start 3.0 mV, about 24,000) become plastic set 4, the homeostasis rule (not
   a learning set). Rule (Vogels et al. 2011, Science 334:1569, PMID 22075724; as used at I to E by Litwin-Kumar and
   Doiron 2014, Nat Commun 5:5319, PMID 25395015; reimplemented from the papers' equations, no code taken): at each
   CA3i spike, w += eta (y_post - alpha_i); at each CA3 spike, w += eta x_pre; clipped to [0, 15 mV]; traces are
   D4b's existing 20 ms traces. eta 0.0616 mV (2.05% of start, LKD 1/48.7); alpha_i = 2 r0_i x 0.020 s; r0_i =
   cell i's mean rate over the WAKING plastic simulated time of lived days 1 and 2 only (visit windows, D3 slots,
   rehearsal; sleep excluded), frozen; the rule acts from lived day 3; gain 0 in sleep (Hengen et al. 2016: the
   return to the set point is "suppressed during sleep" and promoted by active wake); off in probes and in the plasticity-off control; no lived-time
   decay. Own set points: Hengen et al. 2016 (Cell 165:180, PMID 26997481): individual visual cortical neurons "returned to a
   precise, cell-autonomous set point" during active wake; Hengen et al. 2013 (Neuron 80:335, PMID 24139038):
   rebound to baseline over 2 to 3 days, cell-type specific. Caveats (checked 2026-10-31): the claim rests on
   the abstracts only (the full texts were not readable by automated access: PMC reCAPTCHA, no open-access copy);
   the evidence is rat visual cortex, not CA3; iSTDP as the mechanism of the set point is our modelling choice,
   not shown by these papers. Declared modelling choices: the own set point, its 2-day window, the floor 0, the ceiling 5 x start,
   and that a homeostatic inhibitory set stands for regulation of inhibition onto each cell rather than a measured
   basket-cell rule (TUNING_LOG F7).
3. Unchanged: every excitatory value (pair STDP, caps, floor 0, sum conservation, lived-time decay), CA3i at -65 mV
   driven by CA3 (D4b), all populations and sizes, the encoder, the readouts (section 4), every threshold. Not
   adopted, with reasons in the plan: a nonzero excitatory floor (the zero-weight check shows recovery), Zenke's
   transmitter-induced term (inert or non-sparse with D4b's pair rule; too weak under lived-time decay with a triplet
   rule), a new heterosynaptic term (sum conservation holds that role), iSTDP with one common target (the shown cause
   of the ensemble penalty). Section 7 is read as: learning on sets 1 to 3 only; set 4 is the homeostasis (confirmed by
   the owner 2026-10-31).
4. Decision items, world 1, circuit seed 101, lived days 1 to 38 and the day-38 probes (days 39 to 48 reported):
   the frozen test 7; every day-38 place cue's CA3 fraction inside 5 to 30%; at most 25% of set-4 weights at 0 or at
   15 mV on day 38. A failure stops the design and is reported; nothing is tuned.
5. Lesions: L0 resets sets 1 to 3 and keeps set 4 (as it kept theta); L1 becomes "set 4 reset to 3.0 mV".
6. Report-only additions: per-day histograms per plastic set (20 bins) and the count of weights below 0.05 w0; the
   ensemble/other participation ratio on the 24 daily guard cues (no truth used); per-cell rate minus r0_i; set-4
   weight distribution; per-group ensemble ratio.
7. Predictions, written before any run (plan section 2.4): day 1 identical to D4b; CA3 0.40 to 0.60 Hz; CA3i 7 to
   12 Hz; day-38 per-cue mean 7 to 9% and minimum 5.0 to 6.5% (P(pass) about 0.6); set-4 at a bound under 5%;
   ensemble/other 0.85 to 1.0; at the A0 freeze, main never-true 0.8 to 1.1 cells, main true (0 to 2 days) 1.1 to
   1.6, the difference from control never-true -0.2 to +0.3 (sign uncertain); selectivity margin 0.60 to 0.85.
8. What it cannot fix (plan section 2.5): the silent readouts, the association's size and the D4b drive ceiling,
   recurrent completion at K = 80, groups rare on days 1 and 2, the per-cue granularity, DG's per-cue margin.
9. Next steps named in advance, by failure mode only: per-cue below 5% with set-4 weights at 0 for the losing cells
   (inhibition exhausted) points to the excitatory side (a separate deviation); CA3i above 60 Hz or set-4 at 15 mV
   for more than 25% points to the winners' excitatory growth (heterosynaptic control, a separate deviation);
   ensemble/other below 0.85 points to the own-set-point window. None is run without its own entry.
10. Version: a new circuit version (D11): new parameter file and hash; the frozen A0 files (D6a) are not edited (new
   code behind a switch whose default reproduces D4b bit-for-bit, checked).

Owner decisions (2026-10-31), verbatim: "Approved: D13 as drafted (per-cell Vogels iSTDP at CA3i to CA3, own set points, replacing theta, at D4b size). Retire theta. Set 4 counts as the homeostasis rule under section 7; learning stays on sets 1 to 3. First verify Hengen 2016's "own baseline" claim in the paper." and "(b): sleep gain 0 for set 4, citing Hengen 2016 ("suppressed during sleep"), recorded in D13. Make the baseline consistent with it: r0_i is each cell's mean rate over waking plastic time of lived days 1 and 2 only (visits, D3 slots, rehearsal; sleep excluded). Record the Hengen limits as caveats: abstract only, rat visual cortex, iSTDP is our modelling choice. Then declare D13 and continue the approved order." Changes against the draft: sleep gain 0.5 to 0, and r0_i over waking plastic time only; nothing else.

## D13b (2026-10-31, written after the D13 smoke FAIL was seen; a correction to the smoke gate, not to the circuit;
D13 stays recorded as FAILED at the smoke)

Why:

- The smoke gate "every guard cue >= 5% on days 3 and 4" was set by the planner without checking D4b's own day-2
  state. With set 4 off, that state already had a cue under 5% (seed 101 cue 0, 4.875%) and two cues at exactly 5.0%
  (seed 102).
- By the plan's own figures (section 2.4: minimum 5.0 to 6.5%, P(all cues >= 5%) about 0.6 per check), four
  day-and-seed checks pass together with a probability of about 0.6^4 = 0.13, if they are independent. This is rough
  and an assumption. The gate was more likely to fail than pass even if D13 worked as predicted.
- The 5% floor is already a D13 decision item at day 38 (item 4), and it stays there unchanged.

What changes, and nothing else:

- The smoke gate for each seed becomes:
  - (a) test 7 rates on days 3 and 4 (as declared);
  - (b) on day 4: CA3i at or under 60 Hz, and set-4 weights at 0 or at 15 mV at or under 25% (the D13 item 4 and
    item 9 thresholds);
  - (c) the per-cue mean on day 4 at or above the per-cue mean on day 2 (the rule ends the sparsening).
- The per-cue values stay reported in full.
- Report only, no rule change: save each day the per-cell r0, the per-cell waking rate, and per post cell the set-4
  weight mean and the number of inputs at 0. This needs no random draw.
- This edits a0/d13.py, so the version hash changes. A build check must show the state hashes of seed 101 on days
  1 to 4 equal to the D13 smoke.
- Circuit, parameters, r0 window, sleep gain, D13 item 4 decision items and every threshold: unchanged.

Predictions (written before any D13b run), for fresh seeds 103 and 104:

| Measure | Prediction |
|---|---|
| CA3 | 0.47 to 0.53 Hz |
| CA3i | 9 to 11.5 Hz |
| Per-cue mean, day 2 | 7.0 to 7.5% |
| Per-cue mean, day 4 | 7.8 to 8.5% |
| Day 4 above day 2 | on both seeds (P about 0.85) |
| At least one cue under 5% on day 2 or day 3 | on at least one of the two seeds (P about 0.6; reported, not a gate) |
| Visited-on-day-4 cues | gain more than unvisited cues |
| Set 4 at 0 on day 4 | 1.2 to 2.0% |
| Set 4 at 15 mV | under 0.1% |
| Ensemble/other | 1.0 to 1.25 |

- The ensemble/other prediction already missed D13's 0.85 to 1.0 on seeds 101 and 102 (1.07 to 1.18, in the
  better direction). Record it as a missed prediction.
- With per-cell data, the cells that drop out of cues under 5% will not have most of their set-4 inputs at 0.

Owner decision (2026-10-31), verbatim: "(a): approve D13b as written, recorded as a correction made after seeing the smoke; D13 stays recorded as FAILED at its original smoke gate. Declare, build (with the per-cell logging), build check (seed 101 days 1 to 4 bit-identical to the D13 smoke), then re-smoke on 101 to 104. Only 103 and 104 count as evidence. If they pass, the 48-day decision run follows, with the day-38 per-cue 5% floor unchanged."
Recorded missed prediction: D13 item 7 predicted ensemble/other 0.85 to 1.0; the D13 smoke gave 1.07 to 1.18 (seeds 101 and 102).

## A0c (2026-10-31, before any A0c code or run; exploratory; no recall score, D11): D12's trace measure on the D13 circuit, worlds 12, 14, 18, 19, 22, against the reused A0b plasticity-off controls

1. Purpose and status.
   - Purpose: measure, on circuit version 80c1c1fa (D13, code 92b81d3, parameter file sha256 ce6552a0...83d5),
     whether a place cue at the day-5 freeze activates more cells of the CA3 ensembles of events recently at that
     place than of ensembles of events never there, relative to the plasticity-off control (D12's T); and, in
     absolute terms, where the main runs' true-pair activation sits against the control (item 7).
   - Status: exploratory. The measure was chosen post hoc on A0b (D12); for A0c it and its predictions are
     declared before any A0c run. No recall score is computed (D11: no D10 record exists on 80c1c1fa; D10 on this
     version is held, TUNING_LOG 2026-10-31). No A0 test, D10 or D11 item is passed, failed or rescored; tests 1,
     1b, 2, 3, 4, 6b, 8a, 8b, 8c and the base-rate predictor are not computed. The A0b verdict stands.
   - It can claim: a paired, exploratory difference in CA3 ensemble-cell activation on D13 in 5 synthetic worlds x
     5 circuit seeds, and the absolute levels against the A0b control, with the wording of item 9.
   - It cannot claim: recall, memory, retrieval, any readout being alive, stability beyond lived day 5, anything
     about test 7, any Stage A result, or that D13 "fixes" the A0b result. A comparison of T(A0c) with T(A0b) is
     descriptive only (no test).
   - One circuit version: every A0c main run uses version
     80c1c1fa44d820842d13d451916d834f78c1cfe545e550807dfb4360df584a1e; the runner refuses to start, and the
     analysis refuses a file, if d13.version() or the file's a0.d13_version differs.
   - Worlds and seeds as D6h: worlds 12, 14, 18, 19, 22 (world hashes as the D6h record, checked before every run,
     D6h item 9), circuit seeds 101 to 105 (D6c). 25 main runs on D13. No world is replaced (D6h item 7); a harness
     fault reruns the same world and seed. No world-1 run is part of A0c; no sealed file is opened.

2. Code. New files only (a0/a0c.py, a0/a0c_wave.py, a0/a0c_verify.py, a0/a0c_trace.py and their tests); none of
   d13.VERSION_FILES is edited, so the version stays 80c1c1fa. Files outside the version hash that A0c runs through
   (a0/runner.py, a0/guards.py, a0/score.py guards(), a0/d11.py, a0/trace_measure.py, a0/worlds.py) must have an
   empty git diff against 92b81d3, and every run records their sha256. A diff in any of them is a harness fault.

3. Controls: the 25 A0b plasticity-off runs w{12,14,18,19,22}_s{101..105}_plastoff.json are reused, after this
   check and only if it passes. Why reuse is justified: D13 with plasticity off never moves set 4 (gain 0 when
   plasticity is off), theta is 0 in both, and check (b) showed the D13 code reproduces A0b w12_s101_plastoff's days
   1 to 5 G1 records exactly. What check (b) did not cover: the battery (it was switched off), the other four
   worlds, and every stored field other than the G1 summaries. A hash comparison of the A0b files alone cannot close
   this, because the D13 code never produced those files. So:
   - (3a) Same bytes: each of the 25 A0b control files is re-hashed and must equal the sha256 that D12 logged
     (results/a0b_trace/trace_measure.json, inputs).
   - (3b) Fresh runs: one fresh plasticity-off run per world at circuit seed 101 (5 runs) with the A0c code on
     version 80c1c1fa, on neura-1 with numpy 2.4.6 as A0b, frozen at L = 5 (the pair L recorded in the A0b control).
     Each must equal its A0b file in every stored field: rates, a0.g1, a0.freeze L and t, every probe record (tag,
     state, place or groups, t, and the DG, CA3, CA1 and event vectors), templates_ca1 and templates_ca3, sleep
     records, ev_ensembles, theta_final, n_hash_checks. Left out by construction, and listed: version and code
     labels, parameter and code hashes, wall times, peak RSS, the a0.d13 block, and hash_state (D13's state hash
     includes set 4 and alpha); instead the freeze weights must equal w0 for every synapse, set 4 at 3.0 mV, and
     alpha must be 0. One per world covers each world's schedule through the D13 kernel and the battery; seeds
     change only the random draws through the same code, and no code path depends on the seed (inferred from
     reading; a mismatch at any world is the evidence against it).
   - Any difference in 3a or 3b is a harness fault: the 25 main runs do not start, and controls for A0c then need a
     new entry (for example 25 fresh controls). This is the only gate in A0c, and it is an integrity gate, not an
     outcome gate: an unverified control would make every paired number meaningless.

4. Freeze at lived day 5, as A0b. Why day 5: the D6h item minimums (true pairs aged 0 to 2 days at least 15,
   never-true at least 100) were counted at the end of day 5 and hold there for these worlds; the reused controls
   froze at L = 5, and D12 pairs only runs frozen at the same L; and T(A0c) is then comparable with T(A0b) on the
   same items. Interaction with D13: r0 is measured over the waking time of days 1 and 2, set 4 acts on days 3, 4
   and 5 only (three waking days, gain 0 in sleep and at the freeze), so the freeze catches the homeostasis after
   3 of the 2 to 4 days the plan estimated for recovery. The T02 items (age 0 to 2 days at the freeze) are exactly
   the pairs lived under set 4; Told items come from days 1 and 2, inside the r0 window. Day 3 is the weakest day
   on world 1 (guard cue minimum 3.5% to 4.9% on seeds 101 to 104). A0c says nothing about days after 5.

5. Guards G1 and G2 exactly as A0b (items 1, 2 and 5; D6f otherwise; D6g readings; D6i bands). G1 every lived day
   1 to 5 in every main run: each guard place cue at least 3% and at most 30%, mean over cues 5% to 30%, every other
   D6f item; the D6f per-cue reading is reported. Stop rule as D6f with A0b item 5: a G1 failure on day 1 to 3 makes
   the run "unstable during learning"; on day 4 or 5 the run is frozen from its saved end-of-day d - 1 state. G2 by
   state role (A0b item 2): main intact and L1 every cue 3% to 30% and mean 5% to 30%; L0, L2, the three per-set
   resets and 8b on recall every cue 5% to 30%. D11 item 4 liveness is computed in every state and reported only:
   it gates recall readouts, and none is scored. Lesion states under D13 (D13 item 5): L0 resets sets 1 to 3 and
   keeps set 4; L1 is "set 4 reset to 3.0 mV", sets 1 to 3 kept; L2 permutes the learned changes within sets 1 to 3
   only; the per-set resets are sets 1, 2, 3; set 4 is never permuted. A0b item 4's L1 claim rule does not apply
   (no storage claim). Reported per state: G2, per-cue CA3 and the truth-free ensemble/other ratio. Shuffled labels
   and 8c are not run (no recall score; D12 does not use them).

6. The outcome: D12's measure applied unchanged.
   - Same code: a0/trace_measure.py at 287daf5 (sha256 88d5b7e0...4f84), imported, not copied: pair_items,
     pair_stats, weights, exact_signflip, bootstrap, the same classes (T02, Told, N), the same item value a, the same
     Delta and T (mean over worlds of the mean over seeds), the exact two-sided sign-flip over all 2^25 vectors,
     alpha 0.05, the same hierarchical bootstrap (10,000, default_rng(20261031)). The only differences: main files
     from the A0c folder, control files from the A0b folder (3a hashes), and the item 7 and 9 additions.
   - Pairs: D12 item 1's rules (complete, same L, no fallback, identical ensembles, identical freeze probe times),
     plus one rule declared here: a pair enters only if its main intact state passes G2 (A0b; a run not shown is not
     measured). Excluded pairs are printed; T with them included is reported as a sensitivity line. A main run
     frozen by fallback at L 4 cannot pair with a control frozen at 5 and is excluded (no fresh control is run).
   - Reproduction check before the A0c data are read: the A0c script run on the A0b main and control files must
     reproduce D12's output exactly (T 0.3396, p 162 / 2^25, interval [0.174, 0.506], main-only 0.3150,
     control-only -0.0246), written to a scratch folder marked "build check, not a result".

7. Added, reported with intervals only (same bootstrap resamples; no p, because swapping the main and control labels does not negate these contrasts, so the sign-flip null does not hold for them):
   - A1 = main T02 minus control N (per pair, then worlds and seeds as T);
   - A2 = main T02 minus control T02;
   - A3 = main N minus control N;
   - T(A0c) minus T(A0b), descriptive.

8. Predictions, written before any A0c run (ensemble cells of 12; world-weighted as D12). None is a gate; each is
   scored hit or miss by the neuro-auditor and reported as found; nothing is tuned.

   | # | Quantity | A0b (D12) | Predicted A0c (central, range) | Probability |
   |---|---|---|---|---|
   | P1 | Pairs used | 25 | 25 | P(25) 0.75; P(at least 23) 0.95 |
   | P2 | G1 days 1 to 5, all 25 main runs | 25 of 25 | all pass; lowest cue on day 3, 3% to 4.5% | P(all pass) 0.8 |
   | P3 | G2 main intact, all 25 | 25 of 25 | all pass; selectivity margin 0.60 to 0.85 | P(all pass) 0.85 |
   | P4 | Per-cue CA3 mean, main intact at the freeze | 7.63% | 8.0%, 7.3% to 8.6% | 0.8 |
   | P5 | Ensemble/other, main intact (truth free) | 0.49 | 1.0, 0.85 to 1.20 | 0.75 |
   | P6 | Main N | 0.44 | 0.95, 0.75 to 1.20 | 0.8 |
   | P7 | Main-only (T02 minus N within main) | 0.315 | 0.35, 0.10 to 0.65 | 0.8 |
   | P8 | T (D12 statistic) | 0.340 | 0.37, 0.12 to 0.68 (= P7 + 0.025) | P(item 9 first sentence: p < 0.05, interval excludes 0, T > 0) 0.75; P(T < 0 with p < 0.05) 0.03 |
   | P9 | Main T02 | 0.75 | 1.30, 0.90 to 1.70 | 0.8 |
   | P10 | A1 = main T02 minus control N (1.279) | -0.52 | +0.02, -0.35 to +0.40 | P(A1 > 0) 0.5; P(interval wholly above 0) 0.2; P(wholly below 0) 0.2 |
   | P11 | A2 = main T02 minus control T02 (1.254) | -0.50 | +0.05, -0.35 to +0.45 | P(A2 > 0) 0.55 |
   | P12 | A3 = main N minus control N | -0.84 | -0.33, -0.55 to -0.05 | P(A3 < 0) 0.9 |
   | P13 | Told vs N (descriptive) | 0.13 [-0.06, 0.31] | about 0.1; interval includes 0 | 0.6 |
   | P14 | Event-group rate, same statistic | -0.003 Hz | within 0.02 Hz of 0; interval includes 0 | 0.85 |
   | P15 | L0 per-cue CA3 mean | 12.67% (theta kept) | 9% to 13% (set 4 kept) | 0.7 |
   | P16 | L1 (set 4 reset) per-cue mean | not comparable | within 1.5 points of intact | 0.7 |

   Arithmetic (ESTIMATE): N = 12 x ensemble/other x per-cue fraction = 12 x 1.0 x 8.0% = 0.96 (range 12 x 0.85 x
   7.3% = 0.74 to 12 x 1.2 x 8.6% = 1.24). The inputs are world 1's D13 day-4 and day-5 guard values (cue mean 7.86%
   to 8.21% on day 4 and 7.92% on day 5; ensemble/other 0.955 to 1.17 on days 4 and 5, but 0.67 on day 6, so noisy).
   Main-only: the excitatory learning is unchanged from A0b (0.315); removing theta lifts the base (a multiplicative
   increment of 1.70 would give 0.96 x 0.70 = 0.67); set 4 pulls cells that fire above their own r0 on days 3 to 5,
   which includes cells potentiated at their place, back down (lowers it). Hence 0.35 with a wide range. Main T02 =
   0.96 + 0.35 = 1.31. A1 = 1.31 - 1.279 = +0.03: main T02 exceeds control N only if 12 x ratio x fraction + 0.35 >
   1.279, that is a fraction above 7.7% at ratio 1.0, which is the middle of P4's range. So the sign of A1 is a coin
   toss, and an interval wholly above 0 is unlikely. A3 stays negative because set-1 learning still lowers
   participation (control 10.69% per cue against about 8% predicted), which D13 was not designed to change. The
   likeliest finding is therefore "the relative trace holds, main true pairs reach about the control's level, main
   never-true pairs stay below it". Minimum detectable T as D12: d_z about 0.59, about 0.19 to 0.22 cells; the A1
   to A3 interval half-widths are expected at 0.2 to 0.35 cells (ESTIMATE, not measured).

9. Wording (chosen by rule, numbers filled in by the script; every table carries "Stage A0. Mechanism only,
   synthetic data. Not a Stage A result." and "exploratory (A0c; measure declared in D12 and declared for A0c
   before the run)").
   - T: D12 item 9's three sentences, with "in A0b" replaced by "in A0c (D13, circuit version 80c1c1fa)" and "the
     plasticity-off control" by "the plasticity-off control (the A0b control runs, verified identical under
     80c1c1fa, A0c item 3)"; "Exploratory, post hoc" becomes "Exploratory".
   - A1, always printed beside T:
     - interval wholly above 0: "In absolute terms, place cues at recent true pairs activated more ensemble cells
       in the A0c main runs than at never-true pairs in the plasticity-off control (A1 = x [l, u])."
     - interval wholly below 0: "In absolute terms, the main runs activated fewer ensemble cells at recent true
       pairs than the control did at never-true pairs (A1 = x [l, u]), so the difference is a smaller loss, not
       activity above the control."
     - interval includes 0: "In absolute terms, main true-pair activation was not distinguishable from the
       control's never-true level (A1 = x [l, u])."
   - A2 and A3 are printed with their intervals in the same three forms, without added interpretation.
   - Banned as D12 item 9 ("recall", "recalled", "remembers", "retrieval", "memory of the event", "partial or weak
     recall", "learned what happened where", "significant" without "exploratory"), plus "fixes", "restores" and
     "above the control" unless the A1 interval is wholly above 0. Never pooled with A0b, world 1 or any recall
     score; never cited as evidence that a readout is alive.

10. Where, time and cost (inputs measured: A0b main 1,193 simulated s per run, plasticity-off 632.5, cloud 0.617
    and 0.598 wall s per simulated s per process, A0b wave 2,253 s on 15 workers, session 1.02 h; D13 on the PC
    0.485 wall s per simulated s against D4b 0.511, so no slowdown is assumed and the cloud rate 0.61 is used).
    - neura-1 (cpx62, 0.2452 EUR/h) under the existing cloud safety: the job trap (jobkit), the 2x limit (each job
      and the session stopped at 2 x the expected times below), the PC watchdog and the crash alarm; cloud.sh
      up / sync / down; no copies or keys uploaded; no run while AION2 runs.
    - Wave 1, check 3b: 5 runs x 632.5 s = 3,162 simulated s; on 5 workers one round of 632.5 x 0.61 = 386 s,
      about 7 min.
    - Wave 2, main: 25 runs x 1,193 s = 29,825 simulated s x 0.61 = 18,193 process s; 25 jobs on 15 workers are
      2 rounds x (1,193 x 0.61 = 728 s) = 1,456 s, about 25 min (ideal 18,193 / 15 x 1.068 = 1,295 s).
    - Session: 7 + 25 min of runs + about 24 min of setup and sync (A0b: 1.02 h for a 37.6 min wave) = about
      56 min = 0.93 h x 0.2452 = 0.23 EUR (range 0.2 to 0.3 EUR). RAM: at most 0.68 GB per process (A0b
      plasticity-off maximum) x 15 = 10.2 GB of 28 GB.
    - Analysis (G1, G2, item 6 to 9) on the PC, one process, Below Normal, AION2 and Unreal closed: under 1 min;
      0 EUR. The 1% dry run of step 3 on the PC: about 1 min, 0 EUR.

11. Order of work, each step done and recorded before the next:
    1. Declare: this entry and a TUNING_LOG entry with the item 8 predictions, committed before any A0c code.
    2. Build only what is missing (item 2): the A0c runner entry (D13Runner, d13.load_params, D6h world check,
       version refusal, conditions main and the 3b plasticity-off check), the wave, the 3b comparison, the
       analysis wrapper, tests on synthetic data (exclusion paths, G2 filter, A1 to A3 arithmetic, wording rule).
    3. Checks on the PC: version 80c1c1fa and the item 2 git diffs empty; 3a hashes; the item 6 reproduction of
       D12; a 1% dry run of one main run (marked "not a result") exercising every lesion state with L1 = set-4
       reset and L0 keeping set 4.
    4. Run on neura-1: wave 1 (3b), its comparison, stop on any difference; then wave 2 (25 main runs).
    5. Compute G1, G2 and items 6 to 9 once on the PC; outputs to results/a0c_trace/ with sha256 logged.
    6. The neuro-auditor reviews (integrity, recomputation, predictions hit or miss) before any statement is
       written.

Owner approval (2026-10-31), verbatim: "A0c approved as drafted by the neuro-auditor (2026-10-31): D12's measure on D13 over worlds 12, 14, 18, 19, 22, reused A0b controls only after the item 3 integrity check passes, predictions as item 8, no recall score."

## D14 (2026-10-31, before any code or run of it; no recall score): return route from CA3 through CA1 and deep entorhinal cortex to the event cells, on D13

Why: the A0b diagnosis (audits/2026-10-31_a0b_silent_readout_diagnosis.md) found the event-group readout silent by
design. The D2/D4 return path (each ensemble cell to every cell of its group, fixed, 3.33 mV) has no anatomical
counterpart: CA3 does not project to the entorhinal cortex (Ishizuka, Weber and Amaral 1990). Recall leaves CA3
through CA1; CA1 and the subiculum reach deep entorhinal layer Vb, which projects to the superficial layers that
carry the event code (Naber et al. 2001; Tamamaki and Nojyo 1995; Kloosterman et al. 2003; Surmeli et al. 2015;
Ohara et al. 2018). Design and arithmetic: audits/2026-10-31_readout_fix_plan_and_trace_measure.md, sections 2 to 9.
The route was held by the owner on 2026-10-31 (TUNING_LOG). Owner, 2026-10-31, verbatim: "Un-hold the route. The
auditor turns the section-9 draft into a declaration (with build checks a to d, loop and after-discharge), plus the
planted reach check as a declared, report-only D10 extension". Earlier owner decision (D13 Why, verbatim): "For any
new interneuron group (for example deep-EC interneurons), interneurons are feedback-driven by the D4b rule, no
exemption; a test 7 floor failure is reported as the result."

1. Base and version.
   - D14 builds on circuit version 80c1c1fa (D13, code 92b81d3, parameter file a0/params_d13.json, sha256
     ce6552a0...83d5). Set 4, its rule, r0 window, sleep gain 0, the excitatory rules, the encoder and every
     threshold are unchanged.
   - New code only, behind a switch: a new file cpm/circuit_route.py with RouteCircuit subclassing
     cpm/circuit_d13.D13Circuit, a new driver module and a new parameter file a0/params_d14.json (= params_d13.json
     plus "route": true and the route values of item 3).
   - None of D13's version files is edited.
   - The version list is D13's plus the two new files. The new version hash is recorded at build. It differs from
     80c1c1fa even with the switch off, so D14 is a new version under D11.
   - Switch off ("route" absent or false): RouteCircuit is D13Circuit exactly. It adds no cell and no synapse,
     removes nothing, and makes no extra random draw (build check a).
2. Removed (switch on): the D2/D4 fixed synapses from ens(G) to the event cells of G (p 1.0, w_ca3_ev 3.33 mV; 2,160
   synapses). Their construction makes no random draw, so removing them leaves the circuit RNG stream unchanged.
3. Added (switch on), appended after the existing cell indices. Section 7's cell limit holds: 4,494 + 252 = 4,746 of
   6,000. Section 7's list of populations is amended to add "CA1 output cells of the return route, deep entorhinal
   output cells and their interneurons".

   | Group | Cells | Cell parameters | Inputs (p, mV jump; kind) | Outputs (p, mV) |
   |---|---|---|---|---|
   | CA1r(G), one per event group | 12 x 9 = 108 | CA1 pyramidal: tau_pyr, ref_pyr, v_rest -65 | CA3 (0.10, 9.0), EC (0.08, 4.5), CA1i (0.30, 1.2; inhibitory): the ordinary CA1 inputs; ens(G) in register (1.0, **9.3**) | EC5(G) (1.0, **7.94**); CA1i (0.20, 1.5) |
   | EC5(G), deep EC layer Vb | 12 x 9 = 108 | pyramidal LIF: tau_pyr, ref_pyr, v_rest -65 | CA1r(G) (1.0, 7.94); EC place input (0.08, 4.5), standing for layer II to Vb input (Surmeli 2015); ECi (0.30, 3.0; inhibitory) | event cells of G (1.0, **7.94**); ECi (0.20, 16) |
   | ECi, shared EC interneurons | 36 (1 per 8 of the 288 excitatory cells served) | tau_int, ref_int, inhibitory, **rest -65 mV** (the D4b rule; no tonic rest) | EC (0.20, 2.5, as EC to DG basket cells); EC5 and event cells (0.20, **16**, the D4b feedback weight) | EC5 and event cells (0.30, 3.0, as CA3i to CA3) |
   | Event cells (unchanged population) | 9 x 20 | unchanged | external drive unchanged; EC5(G) (1.0, 7.94); ECi (0.30, 3.0) | set 2 to ens(G), unchanged, plastic as now |

   - Counts, ESTIMATE: about 53,900 added and 2,160 removed, against 843,492 now (+6.1%).
   - The random CA3 to CA1r draw and the in-register ens(G) to CA1r(G) synapses are separate synapses; a pair may
     have both (as D4's overlap rule allowed). An ensemble cell that belongs to two groups projects into both
     registers.
   - Random draws: every route connection and the initial membrane values of the new cells come from a separate
     generator, numpy default_rng([circuit seed, 14]), in this order: CA1r inputs, CA1r outputs, EC5 inputs, EC5
     outputs, ECi inputs, ECi outputs, each in W.GROUPS order where grouped. The circuit generator (self.rng) makes
     exactly D13's draws for D13's wiring, ensembles and initial values. (Changed from the draft, which drew from
     the circuit RNG after the existing wiring: that would shift every later draw and make check (b)
     meaningless.)
   - Plasticity: none. Every route synapse has plastic = 0 and is outside sets 1 to 4. Section 7's plasticity list
     is unchanged. Pair STDP, caps, sum conservation, lived-time decay and set 4 never touch a route synapse.
4. Derivations, fixed before any run (readout plan sections 4.2 to 4.4; nothing was fitted to D10, D12 or A0c data):
   - w31 = 0.015 x 13,059 / 1.2 / 12 x 0.68 mV = 9.3 mV. The terms are:
     - the assembly fraction (12 of 800);
     - the Schaffer synapses per CA1 cell, the reported-bouton count (Bezaire and Soltesz 2013);
     - the synapses per connection (Sorra and Harris 1993);
     - the 12 in-register model synapses;
     - the model jump with the integral of a 131 uV, 19.5 ms half-width unitary EPSP (Sayer, Friedlander and
       Redman 1990).

     The low end of the 9.3 to 20.3 mV range is chosen because an ensemble volley without the cue's EC drive must
     leave CA1 silent (Csicsvari et al. 2000; Bittner et al. 2015; Brun et al. 2002).
   - Relay weight 7.94 mV = 15 / (12 x 0.1575): a fully synchronous in-register volley just reaches threshold
     (Chrobak and Buzsaki 1996; Pouille and Scanziani 2001). No unitary data exist for CA1 to EC5 or EC5 to
     superficial synapses, so this is a declared modelling choice.
   - ECi reuses declared values only: the D4b rule (rest -65 mV, 16 mV feedback, p 0.20), the EC to DG-basket
     feed-forward (p 0.20, 2.5 mV) and the CA3i to CA3 output (p 0.30, 3.0 mV). Rozov et al. 2020 support local
     fast-spiking cells receiving the output.
   - Declared modelling choices: the in-register map, the register size 12, the place input to EC5, the ECi count,
     and the reuse of 16 mV at an in-degree of about 58 (D4b chose 16 mV for an in-degree of 160).
5. Readouts.
   - Test 1's event-group readout (and every readout D11 licenses through arm A) is unchanged in definition: the
     group's mean rate over the last 300 ms of a 500 ms cue, above the 99th percentile of its state's own 100-cue
     baseline. It is now fed by the route: EC5(G) is the only fixed path from CA3 activity to the event cells.
   - Test 2 is untouched. CA1r is a separate slice ("ca1r"). It is not part of test 2's 400-cell CA1 read vector or
     the CA1 templates, and D11's no-answer rule is unchanged. Tests 3, 4 and 8b read CA3 and are unchanged.
   - Probe records add report-only fields: ca1r, ec5 and eci counts.
6. Test 7, G1 and G2 apply to the new layers with no exemption:
   - CA1r and EC5 as excitatory layers (mean rate 0.05 to 20 Hz; no 1 s window above 50 Hz mean; no layer fully
     silent through a visit window with its input on). The 1 s window record is extended from 4 to 6 excitatory
     layers: a code change in RouteCircuit.run, inert with the switch off.
   - ECi as interneurons (1 to 60 Hz).
   - G2's "at most 1% of CA3 above 100 Hz in a 300 ms read" is unchanged; 1% is 8 cells and one ensemble is 12.
7. Build checks, before D15 and before any D10 run on this version. All on world 1, circuit seed 101, PC, one
   process, Below Normal, AION2 and Unreal closed. No recall is read; no truth label is joined to any probe.
   Outputs go to results/d14_checks/ marked "build check, not a result". The checks run in the order (a), (b),
   (c) with the loop and after-discharge probes, then (d) with their lived parts. The first stopping failure ends
   the sequence.

   - **(a) Switch off reproduces D13 bit for bit.** Seed 101, main condition, lived days 1 to 4 with RouteCircuit
     and "route" false. Every end-of-day state hash equals the D13b re-smoke's seed-101 hashes, which themselves
     equal the D13 smoke (code 92b81d3). The synapse arrays (pre, post, w0, kind, plastic) and the cell count equal
     D13Circuit's. Failure: a harness fault (the switch is not inert). Stop, fix the code behaviour-identically,
     rerun (a). Nothing is read or tuned.
   - **(b) Plasticity off reproduces D13's plasticity-off state outside the new groups.** Seed 101, plasticity-off
     condition, lived days 1 to 5, frozen at L 5 as D6g, switch on. Must hold exactly:
     - (b1) every synapse whose pre and post are both outside CA1r, EC5 and ECi equals D13Circuit's (pre, post, w0,
       kind, plastic, order), except the 2,160 removed in item 2. ev_ca3 is identical;
     - (b2) the initial V of every old cell equals D13's;
     - (b3) at the freeze every plastic weight equals w0, set 4 is at 3.0 mV, alpha is 0 and theta is 0 (D13's
       plasticity-off invariants);
     - (b4) the sha256 of the old-cell weight vector at the freeze equals that of D13's plasticity-off freeze for
       the same seed and world.

     Spike trains outside the new groups are not identical, by construction (the new cells draw kernel noise and
     feed CA1i, the event cells and, through set 2, the ensembles). Their differences are reported against the
     seed-101 world-1 plasticity-off days 1 to 5 of the D10 run (D13 with plasticity off is bit identical to D4b,
     TUNING_LOG 2026-10-31): per-cue CA3 fraction, CA1 active fraction, CA1i, event-cell rates.

     Failure of (b1) to (b4): a harness fault (the new code touched old wiring, old state or plasticity). Stop,
     fix, rerun (b). Nothing is read or tuned.
   - **(c) Turn-on with a driven ensemble.**
     - Setup: on (b)'s frozen state, for each group G two place cues (places drawn by default_rng(14014 + seed)
       among places with a CA1 template, fixed before the run).
     - Each cue is 500 ms of place input plus an external Poisson drive to the 12 cells of ens(G), through the
       kernel's existing per-cell drive (one 80 mV jump per drive event, about one spike each).
     - Drive levels per cell: 0, 3, 5, 7.5, 9, 11 and 15 Hz, nominally 0 to 180 ensemble spikes/s. The realized
       ensemble rate is measured, not assumed.
     - Each level runs twice: loop cut (group G's set-2 synapses disabled for the cue, restored and hash-checked
       after) and loop intact.
     - Also: 18 event cues with no place input at the 11 Hz level; 10 no-cue windows; the state's 100-cue
       baseline.
     - Read: group G's spikes in the last 300 ms; hit = above the state's 99th percentile (strict >).
     - Declared limits:
       - (c1) at drive 0, hit <= 0.10;
       - (c2) the turn-on (the realized loop-cut ensemble rate at which the hit first reaches 0.80, linear between
         levels) lies in 40 to 180 spikes/s;
       - (c3) event cues without place input at the 11 Hz level give hit <= 0.10 (the conjunction rule).
     - Prediction (open loop, readout plan section 5; ESTIMATE): hit 0.00 at 36/s, 0.04 at 60/s, 0.66 at 90/s,
       0.83 at 110/s, 1.00 at 130/s and above. Turn-on 100 to 120/s (central 110; the ECi brake can only raise it).
       P(c1 to c3 all hold) about 0.85.
     - The predicted turn-on itself is scored hit or miss; it is not the gate. The gate is the 40 to 180 band:
       below 40 the route would fire within about 6 times the unplanted level (7/s); above 180 no planted or
       BTSP-sized level of D15 could reach it.
     - Failure of (c1), (c2) or (c3): the route does not behave as derived. Stop. D15 is not run. Reported as the
       D14 build result. Nothing is tuned; any changed value is a new deviation.
   - **Loop check: the excitatory loop (event cells, set 2, ens(G), CA1r(G), EC5(G), event cells) stays bounded.**
     - Data: the loop-intact cues of (c), including their 1 s tails, and the lived windows of (d).
     - Declared limits:
       - (L1) in every 300 ms read window, at most 8 CA3 cells (1% of CA3, G2) above 100 Hz;
       - (L2) at every drive level of (c), ensemble spikes with the loop intact at most 2.0 times the loop-cut
         value at the same drive;
       - (L3) test 7's 1 s item: no 1 s window above 50 Hz mean in any excitatory layer, CA1r and EC5 included;
       - (L4) in lived event windows of (d), no CA3 cell above 100 Hz averaged over the window, and at most 8 such
         cells in any window.
     - Prediction: amplification 1.0 to 1.3 at or below 90/s. Above the turn-on the draft's mean-field iteration
       ran away without the brake. The brake is weak at turn-on (ECi about 12 mV of drive against a 15 mV gap).
       My ESTIMATE is P(L1 to L4 hold) 0.4 to 0.6: this is the likeliest failure of D14.
     - Failure: the loop is not bounded. Stop. D15 is not run. Reported. The only next step named in advance is the
       cholinergic encoding gate (Hasselmo and Schnell 1994), which needs its own entry, its own test 7 check and
       an in vivo level that is not yet known.
   - **After-discharge check: activity stops after the cue ends.**
     - Probe form: in the 300 to 1,000 ms after each loop-intact cue of (c) ends (place input at rest, drive off),
       each of ens(G), group G's event cells, CA1r(G) and EC5(G) must fire at most max(2 x its rate in the state's
       no-cue windows, 1 Hz per cell).
     - Lived form, (d): in the first 1 s of each simulated window that follows a window with events (D3 slots,
       event cells off), the event cells and the ensembles of the previous window's groups must fire at most
       max(2 x the same cells' rate in the first 1 s of windows that follow event-free windows, 1 Hz per cell).
     - Declared time: 300 ms, one read window. Prediction: pass (P about 0.85), because when place input ends,
       CA1r and EC5 lose their EC conjunction and the loop breaks within tens of ms.
     - Failure: the route sustains itself after the cue. Stop. D15 is not run. Reported. Same named next step as the
       loop check.
   - **(d) Rates of the new groups inside test 7.** Seed 101, main condition (plasticity on, set 4 as D13), lived
     days 1 and 2, switch on.
     - Test 7 day rates for every layer, new ones included, and per guard place cue the CA1r, EC5 and ECi counts.
       Test 7's silent-layer item applies in visit windows.
     - Reported beside D13 days 1 and 2 (same seed): CA3 per-cue fraction (G1), CA1 active fraction on guard cues,
       CA1i rate, event-cell rates, set-2 fraction at 0.75 cap or above.
     - Predictions (ESTIMATE): CA1r 0.5 to 1.0 Hz (as CA1, 0.66 to 0.73 Hz in D4b); EC5 0.02 to 0.2 Hz,
       P(under 0.05 Hz on a day) about 0.5; ECi 0.5 to 5 Hz, P(under 1 Hz on a day) about 0.4; CA1i 10 to 12 Hz;
       CA1 active fraction 0 to 2 points lower than D13; event-cell rates within 10% of D13.
     - Meaning of a failure:
       - a ceiling breach (excitatory above 20 Hz, interneurons above 60 Hz, a 1 s window above 50 Hz, a new layer
         fully silent through a visit window with its input on): stop; D15 is not run; reported;
       - a floor miss (EC5 under 0.05 Hz, ECi under 1 Hz on a day): recorded as a test 7 failure of version D14,
         no exemption (owner decision b). It is not a stop for D15, which gates nothing and asks a different
         question. The record states that any learning run on this version fails test 7 unless a later deviation
         changes the cause. Nothing is tuned; a tonic ECi rest is excluded by the owner's decision.
8. Predicted D10 outcome on this version, written before any run (options plan 3.5): arm A at the D10 cap plant
   passes on seeds 101 to 105 (per seed 1.00, 1.00, 0.95, 1.00, 0.75; mean 0.94), and P(pass) is about 0.76 to 0.89
   on fresh seeds, conditional on the loop check. Arm B fails as before (no CA3 completion). Arm C passes as before.
   A2 and A3 pass. D14 runs no D10. The D10 run on this version uses seeds 101 to 110 (D10 item 8), because D14's
   checks and D15 have seen seed 101 to 105 data on world 1.
9. D11. A new version needs its own D10 pass before any recall score. Two consequences:
   - D15's record is not a D10 record. It is written to results/reach_check/<V>/reach_record.json, never to
     d10_record.json, and carries "report-only; licenses nothing (D11)";
   - the scorer blocker of TUNING_LOG (score.py takes V from D11.version() only) must be fixed before any score on
     this version: V is taken from the run files and must equal the D10 record's V. This is a harness fix, not a
     rule change.
10. Order: this entry, D15 and a TUNING_LOG entry with item 7's and D15's predictions, committed before any code.
    Then the code (new files only), the checks of item 7 in their order, then D15. The neuro-auditor reviews the
    check record before D15 starts and the D15 record before any statement.

Cost (show the arithmetic; PC 0.485 wall s per simulated s (D13, measured) x 1.06 (route synapses, ESTIMATE)):
- (a): about 440 simulated s;
- (b): 540 s;
- (c) with the loop and after-discharge probes: 50 (baseline) + 7 levels x 18 cues x 1.5 s x 2 (loop cut, intact)
  = 378 + 18 x 1.5 = 27 + 10 x 0.5 = 5, total 460 s;
- (d): about 220 s.

Total 1,660 simulated s x 0.485 x 1.06 = 853 s, about 14 min on one PC process. Money 0. Peak RAM under 0.7 GB.

Owner decision (2026-10-31), verbatim: "Un-hold the route. The auditor turns the section-9 draft into a declaration (with build checks a to d, loop and after-discharge), plus the planted reach check as a declared, report-only D10 extension (S1 plants at 1.46, 1.61, 2.02, 2.41 w0; seeds 101 to 105; predictions from plan 3.4 written first). Then build, checks, and the reach check on the PC. No BTSP code yet."

## D15 (2026-10-31, before any code or run of it; report-only extension of D10; licenses nothing under D11 and gates nothing): planted reach check of BTSP-sized set-1 associations through the D14 route

Why: the options plan (audits/2026-10-31_readable_recall_options_plan.md, sections 3.3 to 3.7) estimates which set-1
association sizes a BTSP rule would leave (Milstein et al. 2021, eLife 10:e73046, equation 1 with the fitted
means; Bittner et al. 2017, Science 357:1033). The owner's next choice is between a departures path (BTSP on set 1,
cap 3 x w0) and a scale path (S10c, BTSP on set 3). This check measures, before any BTSP code exists, whether
associations of those sizes are read by the event-group readout through D14's route. Owner, 2026-10-31, verbatim:
"the planted reach check as a declared, report-only D10 extension (S1 plants at 1.46, 1.61, 2.02, 2.41 w0; seeds
101 to 105; predictions from plan 3.4 written first)". It scores the detection of hand-planted weight patterns, not
recall of anything lived, and it makes no claim about memory.

1. Circuit and state. Version D14 (item 1 of D14; hash recorded at build), run only after D14's build checks
   passed their stop rules (a floor miss under D14 (d) does not block D15, D14 item 7). World 1. Circuit seeds 101
   to 105. Plasticity-off condition, lived days 1 to 5, frozen at L 5 as D10 item 1 (the runner's w = w0, set 4 at
   3.0 mV, alpha 0 and theta 0 checks hold, else harness fault). G1 is computed and reported, and does not stop D15.
2. Levels. One planted state per (round, level). Only the S1 synapses of D10 item 3 (EC(P) to ens(G), about 108)
   are set to level x w0. S3f, S3b and set 2 stay at w0. The levels and what each stands for (options plan 3.3):

   | Level (x w0) | mV | Stands for |
   |---|---|---|
   | 1.46 | 6.57 | cap 2, one plateau, aged 2 lived days |
   | 1.61 | 7.25 | cap 2, one plateau, fresh |
   | 2.02 | 9.09 | cap 3, aged 2 lived days |
   | 2.41 | 10.85 | cap 3, fresh |

   - Weight-sum compensation as D10 item 2. For each planted ensemble cell, the unplanted, unprotected set-1 inputs
     are scaled by one common factor so its set-1 sum equals its target. The over-target fallback is as D10, and
     its count is reported (expected 0).
   - Levels 2.02 and 2.41 are above this version's w_max (2 x w0 = 9.0 mV). With plasticity off the cap acts on
     nothing. Test 7's and G1's weight items ("in [0, w_max]", "at most 20% at w_max") are evaluated and reported,
     and the planted synapses above w_max (about 108 per state, about 0.05% of the plastic weights) are listed as
     this check's declared exception. They are not a fault.
   - The plant checks of D10 item 3 hold, with "at its declared value" meaning level x w0: sums within 1e-9, the
     control synapses at w0, set 2 at w0, the state hash before and after every probe. A failed plant check is a
     harness fault that stops the run.
3. Pairs. D10 item 4 unchanged (choose_pairs, default_rng(30030 + circuit seed), 3 rounds, all six draws including
   Q and Q'), so the (P, G, P', G') of each round equal those of the D10 run wherever the template sets are equal.
   Q and Q' are drawn and not used. The control pair's S1 synapses stay at w0 and are excluded from compensation.
4. States and cues per round, weight-restored, plasticity off, 500 ms cue, last 300 ms read:
   - four planted states (one per level) and one L0 state (w = w0, checked equal; L0 is the same weights for every
     level);
   - in each state: its own 100-cue baseline, the 24 place cues, the no-cue window and the 12 repeat cues (G2 by
     D6f with A0b item 2: learned-role band for the planted states, loss-expected band for L0), and arm A's 10 cues
     of P and 10 of P';
   - in each planted state also 10 loop-cut cues of P (group G's set-2 synapses disabled for the cue, restored and
     hash-checked), which give the open-loop ensemble rate and open-loop hit;
   - mapping: 3 cues per round for each of P and P', recorded only (the S1-only plant needs no assembly).
5. Readout. Arm A as D10 item 6 through the route:
   - planted hit = cue P read for group G above the state's 99th percentile (strict >);
   - control false = cue P' read for G';
   - cross false = cue P read for G', and cue P' read for G.

   A round-level counts only if G2 passes in its planted state and in the round's L0 state. Rounds that fail G2 are
   reported, not dropped silently.
6. Reported per level (each seed: 3 rounds x 10 cues = 30; pooled: 150), every item report-only:
   - planted hit (mean over seeds, per seed, Clopper-Pearson 95% interval on the pooled 150), control false, cross
     false, L0 hit;
   - the D10-style A1 to A3 rule evaluated as written in D10 item 7 (mean >= 0.80 and >= 4 of 5 seeds; false <=
     0.10; L0 <= 0.10, drop >= 0.70, exact McNemar p < 0.05 over 150 pairs), labelled "D10-style rule, report-only,
     not a D10 verdict";
   - ensemble spikes per cue, loop intact and loop cut, in spikes/s;
   - the open-loop hit;
   - CA1r(G), EC5(G), event-group spikes and the ECi rate per cue;
   - the state's 99th-percentile value;
   - D11 item 4 liveness per state;
   - G2 per state, including the 1% item;
   - the hit as a function of the measured open-loop ensemble rate, pooled over levels, against D14 check (c)'s
     turn-on curve.
7. Predictions, written before any run (options plan 3.4 and 3.5; ESTIMATES; open-loop ensemble rates
   interpolated between the measured anchors 0.54 Hz per cell at w0 and 14.1 Hz at the D10 cap plant, 170
   spikes/s, range 74 to 271/s over 15 rounds; route hit from the Siegert route table):

   | Level | Open-loop ensemble spikes/s | Planted hit (per cue, mean) | P(D10-style A1 rule holds) | Control and cross false | L0 hit |
   |---|---|---|---|---|---|
   | 1.46 | about 82 | about 0.50 | 0.00 | <= 0.02 | about 0.01 |
   | 1.61 | about 106 | about 0.80 | 0.09 | <= 0.02 | about 0.01 |
   | 2.02 | about 170 (S3 at w0 here, so up to about 5% below the D10 plant) | about 0.94; per seed about 1.00, 1.00, 0.95, 1.00, 0.75 | 0.89 | <= 0.02 | about 0.01 |
   | 2.41 | about 236 | about 1.00 | about 1.0 | <= 0.02 | about 0.01 |

   - Direction of the loop: with the loop intact the ensemble rate and the hit can only be at or above the
     open-loop values (set-2 feedback). The ECi brake acts on the event cells and EC5 and can lower the hit. The
     table predicts the loop-cut cues. The intact cues are predicted at least as high at 1.61 and above.
   - G2's 1% item: predicted to hold at 1.46 and 1.61. At 2.02 and 2.41 its outcome is whatever D14's loop check
     found at those rates (not predicted independently).
   - Each prediction is scored hit or miss by the neuro-auditor (a hit = the measured mean inside about +/- 0.15 of
     the predicted hit, and the open-loop rate inside +/- 30%). Nothing is tuned in response.
8. Status. Report-only. It passes, fails or licenses nothing under D11. It is not a D10 record and cannot stand in
   for one. It gates nothing: the owner's choice in item 9 is informed by it, not decided by it. Only integrity
   stops it (plant checks, state hashes, version refusal). Wording: "detected" or "not detected" for a planted
   pattern. Never "recall", "remembers", "retrieval" or "readable recall", and never cited as evidence that the
   readout is alive on D14 (that needs D14's own D10 run, seeds 101 to 110).
9. What each outcome means for the owner's choice (stated before the run):

   | Outcome (open-loop and intact, G2 holding) | Meaning | Leans to |
   |---|---|---|
   | As predicted: 2.02 and 2.41 at about 0.9 or more, 1.61 near 0.8, 1.46 near 0.5; false and L0 quiet | The route reads a BTSP-sized set-1 change if the cap is 3. At cap 2 a fresh change is marginal and an aged one unreadable. The remaining risks are learning-side (set-4 erosion of 30 to 70%, which would pull 2.02 toward the 1.6 level; plateau rate; similar-pair and route-neighbour false recall) | Departures path (cap 3 x w0), with the erosion check of plan 3.6.1 as its first watch item |
   | Also 1.46 at 0.8 or more | Turn-on lower than predicted; cap 2 might be enough | Departures path without departure (a); departures (b) and (c) remain |
   | 2.41 read, 2.02 not | Only a fresh cap-3 change is read; any erosion makes lived pairs unreadable | Scale path, or departures only after the set-4 erosion is resolved by its own deviation |
   | Not even 2.41 read (or not by the D10-style rule) | No BTSP-sized set-1 association is readable through this route at D13 size | Scale path, or a route redesign; the departures path is closed as designed |
   | Read, but control or cross false above 0.10, or L0 not removing it | The route is not selective at these drives | Neither path until a selectivity cause is found and declared |
   | G2's 1% item fails at the higher levels (loop) | Readable only through a runaway, which fails G2 in every later run | Neither path until a brake deviation (the named cholinergic gate) passes D14's loop check again |

10. Where, time and cost. PC, at most two processes, Below Normal, AION2 not running, Unreal closed, no model calls,
    money 0.
    - Per seed:
      - lived 540 simulated s;
      - mapping 3 rounds x 2 places x 3 cues x 0.5 s = 9 s;
      - planted states 12 x (68.5 G2 + 10 arm A + 5 loop cut) = 1,002 s;
      - L0 states 3 x (68.5 + 10) = 235.5 s;
      - total 1,786.5 s.
    - Five seeds: 8,932.5 simulated s x 0.485 wall s per simulated s (D13, PC, measured) x 1.06 (route synapses,
      ESTIMATE) = 4,592 s, about 77 min on one process. On two processes (3 and 2 seeds): 3 x 1,786.5 x 0.514 =
      2,755 s, about 46 min, at about 1.4 GB.
    - The options plan's 64 min had no L0 states and no loop-cut cues.
    - Outputs go to results/reach_check/<V>/ with sha256 logged. Every table carries "Stage A0. Mechanism only,
      synthetic data. Not a Stage A result." and "D15, report-only; licenses nothing (D11)".
11. Code. New files only (for example a0/reach_check.py subclassing the D10 runner logic for the route version).
    D10's frozen file a0/positive_control.py is imported, not edited. Its plant() sets planted synapses to wcap, so
    D15 needs a level-valued plant with the same compensation and checks.

Owner decision (2026-10-31), verbatim: "Un-hold the route. The auditor turns the section-9 draft into a declaration (with build checks a to d, loop and after-discharge), plus the planted reach check as a declared, report-only D10 extension (S1 plants at 1.46, 1.61, 2.02, 2.41 w0; seeds 101 to 105; predictions from plan 3.4 written first). Then build, checks, and the reach check on the PC. No BTSP code yet."

## D16 (2026-10-31, written after seeing D14's build-check failure; before any code or run of it; no recall score): the EC interneurons of the route inhibit deep-layer cells only, on D14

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

Owner decision (2026-10-31), verbatim: "Option 1. Declare D16 as drafted, recorded as written after D14's failure, then build and run its checks. Run the route-off twin first and report group 2's ensemble rate in the same windows before the rest. Same rules: no tuning, stop where declared, report c1 to c3, L1 to L4 and both after-discharge forms. If D16 passes, hold D15 until I've seen the results." D14 stays recorded as FAILED at its build checks.

## D15s (2026-10-31, before any code or run of it; report-only; licenses nothing under D11 and gates nothing): D15 on D16 at two more plant strengths, 1.8 and 1.9 x w0

Why: the D15 review (audits/2026-10-31_d15_on_d16_review.md) put the readout's 0.80 hit point near 1.95 x w0 by
interpolation between 1.61 and 2.02. Departure (c), the set-4 erosion fix, needs its stop margin from a measured
point, not that interpolation.

Owner decision (2026-10-31), verbatim: "Option 2, then 1. Run the report-only sweep at 1.8 and 1.9 x w0 first (seeds 101 to 105, D16, same rules). Then the auditor drafts departure (c), the set-4 erosion fix, with its stop written from the measured sweep, not the interpolation. Include the predicted erosion by lived day 2 and say plainly if the stop is expected to be hit. If it is, outline S10c's first step. Keep ECi day rate and loop gain on lived set-2 weights as named checks for any later learning run. Add the missing run-file fields (params sha256, eci_to_event, dropped count)."

1. D15 exactly as declared and as run on D16 (version 77c57dc7, world 1, seeds 101 to 105, plasticity off, freeze at
   L 5, D10's pair draws, 3 rounds, 3 mapping cues each of P and P'), except that the planted levels are 1.8 and
   1.9 x w0 instead of 1.46, 1.61, 2.02, 2.41. Each round has three states: x1.8, x1.9, L0. Same compensation, same
   10 cues of P, 10 of P', 10 loop-cut cues of P, same G2 counting, same D10-style rule (report-only).
2. Code: a0/reach_check.py gets a module-level output folder name (default "reach_check", unchanged) and its run
   file gets three fields it lacked: params_sha256 (from the parameter loader), eci_to_event (from the parameters)
   and n_dropped_eci_to_event (the D16 circuit's dropped synapse count). reach_check.py is not a version file, so
   D16 stays 77c57dc7. The wrapper a0/d15s_on_d16.py sets the levels, the folder (results/reach_sweep/<V>/) and the
   banner at run time, as a0/d15_on_d16.py does. The D15 files are never touched.
3. Build check: per seed, the round draws (P, P', G, G') must equal the D15 record's. Any difference is a fault
   and the sweep stops; it is not reported as a result.
4. The L0 state runs third instead of fifth, so its noise draws differ from D15's. L0 hit is reported, not compared
   bit for bit.
5. Predictions (ESTIMATE; linear between D15's measured 1.61 and 2.02, so expected to read low if the loop gain
   keeps rising with drive):
   - pooled planted hit: 1.8 about 0.60 (0.45 to 0.75); 1.9 about 0.74 (0.60 to 0.88);
   - ensemble drive intact: 1.8 about 145/s, 1.9 about 175/s (each +-30%);
   - D10-style A1 rule (>= 0.80 per seed): 1.8 holds on 0 to 2 seeds, 1.9 on 1 to 4 seeds;
   - control false and cross reads at or under 0.10; L0 at or under 0.10.
6. Use: the measured hit at 1.8, 1.9 and D15's 2.02 sets the 0.80 point that departure (c)'s stop is written
   from. Nothing is tuned to these results; no circuit value changes.
7. Cost (measured from D15's run files: days 1 to 5 258 s, about 126 s per state): 258 + 3 x 126 = 636 s per seed;
   two processes (seeds 101 to 103, then 104 and 105 in parallel), 3 x 636 = about 32 min. Money 0.

## D17 (2026-10-31, before any code or run of it; no recall score; report-only toward D11): departure (c), the set-4 erosion, as M3 (set-4 ceiling at its start value), measured in a two-arm aging harness on D16

Draft: audits/2026-10-31_departure_c_set4_erosion_draft.md (neuro-auditor, commit e7f024a). D17 is that draft's
section 2 to 7 with the changes below; where they differ, this entry wins.

Owner decision (2026-10-31), verbatim: "Before declaring D17: the A1 stop fails about 40% of the time at 2.02 with zero erosion, so it can't decide whether M3 works. Change the stop, recorded as an owner change made before any D17 run, reason: the 0.60 noise floor in the draft. New stop for arm C: (1) paired cue-level comparison against D15's 2.02 reading on the same seeds and rounds, exact McNemar over 150 cues, fail if arm C is significantly worse (one-sided p < 0.05); and (2) the measured set-4 change on the ensemble cells, converted to lost increment, must be under 11.8%. A1 is reported, not gated. Check every section 2 citation against its paper before declaring. Then build and run both arms. In the report, say plainly what a pass leaves: an aged cap-3 association still at the readout cliff."

Owner change, before any D17 run: the draft's stop (A1 by rule() in arm C) is replaced by (1) and (2) below.
Reason: the draft's own noise floor, P(A1 holds) = 0.60 at 2.02 with zero erosion (rechecked: 0.600, 20,000 draws).

1. Mechanism M3 (arm C): istdp_wmax 15.0 -> 3.0 mV (the start value of every set-4 weight); nothing else. Arm N:
   D13's rule unchanged (15.0). Both on D16 77c57dc7 by run-time substitution; the parameter hash of each arm is
   recorded in its run file.
2. Harness (draft section 5, with these builder's readings):
   - Days 1 and 2 shared by the arms; plasticity on with a_plus = a_minus = 0, sum conservation and lived decay off,
     so sets 1 to 3 stay at w0; set 4 at gain 0; r0 from waking plastic time (D13 item 2).
   - Day 3 per arm: set 4 on (waking gain 1, sleep 0), no plant.
   - Per arm and round, from a copy of the end-of-day-3 state: at the start of day 4 the round's S1 synapses
     EC(P) -> ens(G) are planted at 2.41 x w0 with D15's compensation (a0/reach_check.plant_level, applied to w0).
     At every lived-time advance S1 is re-planted from w0 at 1 + 1.41 x (1.02 / 1.41)^(age / 2 d); at the freeze
     (end of day 5) it is planted at exactly 2.02. Set 4 runs freely.
   - The set 1 to 3 cap is raised to 3 x w0 inside the harness so the kernel does not clip the frozen plant (STDP
     amplitudes are 0, so the cap has no other effect). This is D15's declared "S1 above w_max" exception.
   - Read at the freeze with D15's battery for that round: mapping cues, the aged state "r<k>_x2.02" (lived set 4
     kept) and its L0 (sets 1 to 3 back to w0, lived set 4 kept), 100-cue baseline and G2 cue set, 10 cues of P, 10
     of P', 10 loop-cut cues of P.
   - Rounds: PC.choose_pairs after day 3; they must equal D15's per seed, else a fault.
   - Build checks: (ii) sets 1 to 3 at the freeze equal plant_level(w0, 2.02) exactly; (iii) days 1 and 2 day
     rates equal the D15s run files'. The draft's check (i) (freeze hash equal to D15's) is replaced by (ii),
     because the state hash includes pbar and alpha, which differ by design with plasticity on.
3. Stop for arm C (both must hold; A1 is reported, not gated):
   (1) Paired cue-level comparison against D15's 2.02 reading (results/reach_check/77c57dc7.../reach_record.json),
       same seeds, rounds and cue index k: 150 pairs (rows counted in both). Exact one-sided McNemar: b = D15 hit and
       arm C miss, c = D15 miss and arm C hit, p = P(X >= b), X ~ Binomial(b + c, 0.5). Fail if p < 0.05.
   (2) Lost increment from the measured set-4 change, pooled mean over the 15 rounds, under 11.8% (the largest
       tolerable loss of an aged 2.02 increment, D15s and D15: (2.02 - 1.9) / 1.02). Per round, over the cells of
       ens(G): numerator = mean over cells of sum over each cell's set-4 inputs of (w at the freeze - w at the plant)
       x r_CA3i x tau_i, with r_CA3i the round's measured mean CA3i day rate over days 4 and 5 and tau_i 8 ms;
       denominator = mean over cells of sum over each cell's set-1 inputs of (w at 2.02 - w0) x the input's rate at P
       (encoder, 40 or 0.5 Hz) x tau_e (5 ms). Builder's conversion, declared now; the draft's fixed 8.26 mV
       denominator and the change against the 3.0 mV reference are reported beside it.
   If either fails, departure (c) as M3 fails and S10c's first step (draft section 4) is next.
4. Report-only: arm N in full and with the same two measures; A1 by rule() in both arms; per ensemble cell the
   set-4 mean at the plant and the freeze; ECi and CA3i day rates; loop gain intact/cut; the three run-file fields
   (params_sha256, eci_to_event, n_dropped_eci_to_event), carried in the harness's own files; refusal unless
   eci_to_event is false.
5. Predictions (draft section 3, unchanged): arm N erosion 12% to 100% (central 43%), so (2) fails in arm N with
   P about 0.9; arm C erosion 0% to 5%, so (2) holds with P about 0.9; (1) in arm C: no significant loss, P about
   0.85 (the draft's 0.85 for other changes); arm C A1 holds with P about 0.5.
6. Cost: 10 jobs (5 seeds x 2 arms; days 1 and 2 rerun per arm, bit identical), each about 107 + 55 + 3 x 366 =
   1,260 s; two processes, 5 jobs each, about 6,300 s = 1.75 h PC. Money 0.
7. Citations of draft section 2, checked 2026-10-31 against PubMed records and, where marked, the paper:
   Vogels 2011 (Science 334:1569, 22075724), Hengen 2013 (Neuron 80:335, 24139038: suppressed 2 days, rebound over
   the next 2 to 3 days; abstract), Zenke 2013 (PLoS Comput Biol 9:e1003330, 24244138), Hengen 2016 (Cell 165:180,
   26997481: "precise, cell-autonomous set point" during wake; abstract), Slomowitz 2015 (eLife 4:e04378,
   25556699: population, not single-neuron, homeostasis in cultured hippocampal networks; abstract),
   Litwin-Kumar and Doiron 2014 (Nat Commun 5:5319, 25395015: Table 2, I to E initial 48.7 pF = minimum 48.7 pF,
   maximum 243 pF; paper), Bienenstock, Cooper, Munro 1982 (J Neurosci 2:32, 7054394: modification depends on a
   slowly varying average of postsynaptic activity; abstract), Frey and Morris 1997 (Nature 385:533, 9020359: the
   tag decays in under three hours; abstract). All match the draft's use. Still unsourced, as the draft says: that
   potentiated cells escape homeostatic inhibition (a declared modelling choice).
8. What a pass leaves: an aged cap-3 association still at the readout cliff. A pass means M3 kept the 2.02 read no
   worse than D15's frozen one, and D15's 2.02 itself holds A1 with P only about 0.60 on a rerun. It is not readable
   recall, not stability (the 48-day gate is next) and licenses nothing under D11.

## D17a (2026-10-31, after the first D17 launch faulted and before any D17 result; a correction to the harness, not to the circuit or the stop)

The first launch (commit e5fe27d) stopped on seed 103 (arm N) and seed 101 (arm C) at the round check: PC.choose_pairs
after day 3 drew different pairs from D15's. Cause: the draw depends on the set of places with templates, which on day
3 lacks places first templated on days 4 or 5 (seed 103: D15's set at L 5 has 21 places). Days 1 and 2 had passed
check (iii) on both seeds. No hit, rate or set-4 result of days 4 and 5 existed; the processes were stopped by PID.
Change: the rounds are read from D15's run file (its own choose_pairs draw at L 5), which item 3 (1) requires anyway
(same seeds, rounds and cues). The day-3 draw is kept in the run file, reported only. Nothing else changes. All ten
jobs restart from one commit.

## D18 (2026-10-31, before any code or run of it; report-only; licenses nothing under D11; no recall score): the shortest end-to-end learning test, BTSP on set 1 at cap 3, one lived day, read fresh on day 2

Plan: audits/2026-10-31_btsp_end_to_end_plan.md (neuro-auditor, commit 1064e45). D18 is that plan with the choices
and readings below; where they differ, this entry wins. Day-1 pair list: a0/d18_day1_pairs.json (commit 661ce2c,
before any circuit run): (P 6 road, G 7 talk:osric), (P 8 well, G 5 talk:nell), (P 19 tavern, G 2 meal); m = 1 each.

Owner decision (2026-10-31), verbatim: "Plan 2, option (i): one plateau per cell per visit window, chosen on biology (Bittner's one plateau per lap; Milstein's refractory pairs with rare stochastic plateaus, not a deterministic trigger). Plan 1 deferred. Primary outcome: BTSP vs BTSP-off twin, exact McNemar, one-sided. A1 reported as the readability bar, expected to fail. Both declared before any run. First step: commit the day-1 pair list from W.build(1). Then build, run the build checks, and the five seeds. Keep the named checks as gated. Report W at window end, read level, plateau counts, and every prediction scored. Wording: detected or not detected."

Departures (a) cap 3 x w0 on set 1 and (b) a deterministic event-driven plateau trigger are declared for this test
only. Nothing here changes D16 for any other run.

1. Rule (Milstein et al. 2021 eLife 10:e73046, PMID 34882093, eq. 1, 8, 9; Bittner et al. 2017 Science 357:1033,
   PMID 28883072; reimplemented from the equations, no author code): plan section 2 table, values unchanged
   (tau_ET 0.864 s, tau_IS 0.543 s, alpha+ 0.24, beta+ 30.3, alpha- 0.09, beta- 2,261, k+ 2.27/s, k- 0.33/s, Wmax
   3 x w0, plateau 300 ms, trigger 0.5 x n_set2 x ev_on_hz x 50 ms, IS peak 1 at plateau end, no CA3i gate, no
   somatic plateau current, ET and IS reset at every lived-time advance, set 1 only). Refractory: option (i), one
   plateau per cell per visit window.
2. Builder's readings, declared now:
   - ET per EC cell is driven by the encoder's rate (rates_in), not by its Poisson spikes (Milstein's R is a rate;
     this keeps ET at or under 1).
   - The trigger counts set-2 spikes onto each CA3 cell in a sliding 50 ms window (200 steps of 0.25 ms). Plateaus
     can start only inside a visit window (the _visit run call), at most once per cell per window. W updates run
     whenever IS > 1e-6 and plasticity is on; none in probes (plasticity off).
   - Pair STDP keeps its step a x 2 w0 on set 1 (the D16 step); only the clip moves to 3 x w0. Sum conservation clips
     set 1 at 3 x w0.
   - The BTSP circuit with the switch off runs D16's code path (super().run), so the twin is D16 exactly.
   - Read level: per round, the mean over ens(G) of each cell's set-1 drive at P (sum of w x encoder rate at P); the
     level L whose D15 plant (a0/reach_check.plant_level from w0) gives the same mean drive, by bisection.
   - Pair rule: rounds over the day-1 pairs in the order of default_rng(30030 + seed).permutation; a pair is skipped
     if ens(G) meets an earlier round's ens(G). G': uniform over groups other than G with ens(G') disjoint from
     ens(G) and G' not presented at P on day 1. P': uniform over the other day-1 visited places with overlap(P, P') at
     most 0.30 and neither G nor G' presented at P' on day 1. No eligible pair: the seed faults.
   - Extras (report-only): 10 cues each of P's similar partner (places 7, 9; none for 19) and of the place passed just
     before P's day-1 visit (7, 9, 2), read for G; a place that is both is cued once.
3. Per seed: BTSP run and BTSP-off twin. Each: lived day 1 in full (visits, D3, rehearsal, sleep), guard cues and day
   probes as run_a0, one lived-time advance to day 2 06:00 (lived decay applied), freeze. BTSP read: mapping (3 cues
   each of P and P' per round), state "learned" (baseline, G2 set, per round 10 P, 10 P', 10 loop-cut P, extras),
   state "L0" (sets 1 to 3 at w0, set 4 kept; baseline, G2 set, 10 P and 10 P' per round). Twin read: state
   "learned" (baseline, G2 set, 10 P, 10 P', 10 loop-cut P per round).
4. Primary outcome (report-only, licenses nothing): BTSP against twin on the same seed, round and cue index k, rows
   counted in both (G2): exact one-sided McNemar, c = BTSP hit and twin miss, b = the reverse, p = P(X >= c),
   X ~ Binomial(b + c, 0.5). "Detected above the twin" if p < 0.05, else "not detected above the twin".
   A1 by rule() (seed mean >= 0.80 and at least 4 of 5 seeds) is reported as the readability bar, expected to fail.
5. Gated (a failure fails the run and is reported; nothing is tuned; no rescue seeds): version refusal unless
   eci_to_event is false; switch-off bit identity (seed 101, day 1 state hash of the D18 circuit with the switch off
   equal to D16's); the 2-cell harness (the kernel's update helper, one plateau at ET 1, against a fine
   integration, within 1%); state hashes around every probe; set 4 exactly 3.0 mV at the freeze; no set-1 weight
   above 3 x w0; ECi day rate at or under 60 Hz; CA3i day rate at or under 60 Hz; loop gain intact/cut at P at or
   under 2.0 per round; run-file fields params_sha256, eci_to_event, n_dropped_eci_to_event in every file.
6. Reported: W at window end (before and after that call's sum conservation) and at the freeze, read level,
   plateau counts per cell per visit (ensemble and non-ensemble), CA3i and ECi during read cues, A2, A3, extras.
7. Predictions (plan sections 3 and 4, unchanged; ESTIMATE): W at window end 1.944 to 1.979; after sum
   conservation 1.862 to 1.893; read level 1.73 to 1.84; hit 0.52 to 0.69; A1 fails (P(holds) < 0.05); control and
   cross false at most 0.033 per seed, L0 at most 0.033; twin hit 0.00 to 0.10; McNemar BTSP vs twin p < 0.05;
   ensemble cells with >= 1 plateau per event 0.95 to 1.0, non-ensemble plateaus 0; route-neighbour reads for G
   about 0, similar-partner reads 0.3 to 0.4; route-neighbour set-1 W 0.98 to 0.99; ECi day 1 11 to 19 Hz; CA3i 7.5
   to 9 Hz; loop gain 1.05 to 1.3; PC about 37 min on two processes. Scoring: a range is MATCHED if the measured
   value lies inside it.
8. Version: D16's version files plus cpm/circuit_d18.py, a0/d18.py and a0/params_d18.json (params_d16 plus the BTSP
   switch and constants). Wording: a lived pairing is "detected" or "not detected", never recall.

## D19 and D20 preface (2026-11-01, before any code or run of either)

Drafted by the neuro-auditor in audits/2026-11-01_d19_d20_declarations.md (commit after 8300dc2), pasted here unchanged. Its four corrections to audits/2026-11-01_d18_results_review.md section 9 (no in vitro protocol in Milstein 2021; the single-spike set is its own nine values with Wmax 5; no published weight-against-delay curve for the fitted set; Figure 5C needs an ET jump the text does not state) are part of D19.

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

## D21 (2026-11-01, before any code or run of it; report-only; licenses nothing under D11; no recall score): set-1 pair STDP off on a cell from its plateau onset to the end of that visit window (option O5a), on D18 through the D20 recording kernel

Draft: audits/2026-11-01_d19_d20_review_and_stdp_question.md sections 5 to 8 (neuro-auditor, commit 68262c1); this
entry wins where they differ. Owner decision (2026-11-01), verbatim: "Option 1: declare and run D21 (O5a) as the review drafts it, with the single-cell gate check first, the two D20 metric fixes and the ECi label fix. Predictions as written; A1 expected to fail, primary is still BTSP vs twin."

Grounds (review section 5, PubMed-checked): the BTSP rule was fitted in vivo to whole-lap field changes, so a
full-strength pair rule on the same synapses counts that change twice (inferred); in vivo field dynamics favour BTSP
over Hebbian STDP (Bittner 2017; Madar et al. 2025 Nat Neurosci 28:848); the pair form is outside its validity at
40 x 42 Hz and physiological calcium (Sjostrom 2001; Froemke and Dan 2002; Pfister and Gerstner 2006; Inglebert 2020);
plateau LTP does not need somatic pairs (Golding 2002; Brandalise 2016; Gambino 2014). Limit: no study measures pair
STDP during an in vivo plateau; the onset-to-window-end boundary is an inference, not a measured gate.

1. Rule: in a visit window (the run call with bins and plateaus enabled), once a CA3 cell's plateau has started
   (plat_done), its set-1 pair-STDP updates are skipped: post-spike LTP onto that cell and pre-spike LTD onto that
   cell. Everything else is D18 (BTSP, cap 3, sum conservation, sets 2 and 3, set 4, resets). No free value. Outside
   windows, and in any cell without a plateau, the gate is closed, so the twin is unchanged.
2. Code: cpm/circuit_d21.py (_kernel_d21 = _kernel_d20 plus lines tagged "# D21 gate" and one gate argument;
   C0-style text check against _kernel_d20), a0/d21.py (runner on D20's, with the two metric fixes), a0/params_d21.json
   (params_d18 plus d21_gate true). New version (D11).
3. First test, single cell (D19 harness through _kernel_d21): (a) with a+ and a- on and the post cell spiking, set-1
   weights before onset equal the ungated kernel's exactly, and after onset the gated kernel's set-1 LTP and LTD on
   the plateau cell are exactly 0 while the ungated kernel's are not; (b) with a+ = a- = 0, D19's BTSP anchors
   unchanged (2.1386; 1.9443, 1.9554, 1.9789, 2.0698 to 1e-9 of D19's values). A fail stops D21 before the circuit run.
4. Circuit run: D18 world 1, seeds 101 to 105, arms B (gated) and T (twin, BTSP inert, as D20's T-rec). Gates: D18's
   gates; C1 on T against D18's twin bit for bit; C3 accounting, and set-1 LTP and LTD into ens(G) exactly 0 in every
   100 ms bin after the bin holding the last onset.
5. D20 metric fixes: CA3i before onset divides by the bins actually counted (none: not reported); the STDP time split
   is reported at onset + 2 s. ECi label: "over detected P cues" uses the detected cues only.
6. Primary outcome (unchanged from D18): BTSP against twin, exact one-sided McNemar on the same seed, round and cue.
   A1 reported as the readability bar, expected to fail.
7. Predictions (review section 8, ESTIMATE): EC(P) W at window end pre-scale 1.96 to 2.08; after scaling 1.87 to 1.99;
   read level 1.74 to 1.86; A1 fails; the twin unchanged (C1); CA3i and ECi in-window lower than D18's (D20) B. Every
   prediction scored; every summary carries ECi at read.
8. Cost (review section 8): about 6 min wall on the PC (10 jobs at once 239 s, dry run, single-cell check), money 0;
   parallelism and PC-or-cloud by the owner's resource rules, stated in one line before launch.

## D22 (2026-11-01, before any code or run of it; timing only, not a result; licenses nothing; no rate judged): S10c's first step, the chunked build, its bit-identity check on D13, and a timing pilot at S10c size

Basis: audits/2026-10-31_route_and_reach_declarations.md section 3.1 and 3.5 items 2 to 3; audits/2026-11-01_a1_gap_literature.md
Fix 1 (spiking assemblies need about 100 to 150 cells; route registers grow to 120 per group); the fan-in check
(TUNING_LOG 9f5507a: EC(P) fan-in explains R^2 0.78 of per-cell D21 read rates at 12 cells per ensemble).
Owner decision (2026-11-01), verbatim: "First the free check: count EC(P) inputs per ensemble cell for seeds 101 to 105 and compare with per-cell read rates in D21. Report how much of the per-cell spread fan-in explains. Seconds, no simulation. Then un-hold S10c's first step only: chunked build, bit-identity check against D13, timing pilot. Route registers grow to 120 per group as Fix 1 says. Report measured run time, memory per job, and the cost of the full S10c path before any re-tune or learning run. I'll decide on the full build from those numbers."

1. Chunked build: a subclass override of Circuit._connect that draws the same uniform stream in row chunks
   (rng.random((k, n_post)) consecutively; the diagonal cleared per chunk for pre == post), so the synapse list is the
   same in value and order. No frozen file is edited.
2. Bit-identity check (gated): D13 (version 80c1c1fa params, the D13 code path), world 1, circuit seed 101, lived days
   1 and 2 plus guard cues, once with Circuit._connect and once with the chunked override: state hash, V hash and
   spike count equal. A fail stops D22.
3. Timing pilot (labelled "timing only, not a result"): S10c sizes set at run time (module constants, no file edit):
   CA3 8,000, CA3i 1,000, EV_ENS 120, route register 120 per group (CA1r 1,080, EC5 1,080), ECi 270; EC, DG, CA1 and
   the event cells unchanged. Weights compensated by K_old / K_new where the in-degree grows by the CA3 or register
   count: w_ca3_ca3, w_ca3_ca3i, w_ca3i_ca3, w_ca3_ca1, w_ens_ca1r, w_relay by 1/10; w_eci_out by 36/270;
   w_eci_in_fb by 1/10 (its EC5 input dominates; event input to ECi then reads low, accepted for timing). Circuit: D21
   (D18 BTSP, cap 3, the D21 gate). World 1, circuit seed 101, lived day 1 (sleep included), plasticity on (cond
   main, set 4 at gain 0 as on day 1) and plasticity off (plastoff). Measured: wall s per simulated s, build time
   (runner construction, which builds the base circuits too, and one D21 circuit alone), peak RSS during build and
   during day 1 (the sleep record stays dense, 80,000 x 8,000 booleans, and is reported).
4. Parallelism by the owner's resource rules (70% RAM cap first; jobs run one at a time if two do not fit).
5. Report: the measured rates, build time and memory; projected costs of the full S10c path (route_and_reach section
   3.5 items 4 to 6 and a D21-style learning test at S10c size) from the measured PC rate, with neura-1 at the
   measured cloud/PC ratio 0.61 / 0.485 = 1.26 and 0.2452 EUR/h plus about 7 min setup; and the cell count for the
   cell-limit amendment (about 15,024). Nothing else is decided here.

## S10c declarations preface (2026-11-01)

Drafted by the neuro-auditor in audits/2026-11-01_s10c_declarations.md after the literature check audits/2026-11-01_s10c_literature_check.md, with the owner's three answers (TUNING_LOG 2026-11-01). Pasted unchanged; the draft's sections 0, 1 and 9 to 12 hold the literature table, the findings, costs and what cannot be declared before a measurement.

## D23 (2026-11-01, before any S10c re-tune, check or learning run; no recall score): the S10c scale deviation, its cell-limit amendment and its test 9 amendment

Why: the A1-gap search (audits/2026-11-01_a1_gap_literature.md, Fix 1: spiking assemblies need about 100 to 150
cells) and the fan-in check (TUNING_LOG 9f5507a: EC(P) fan-in explains R^2 0.78 of per-cell D21 read rates at 12 cells
per ensemble). D22 measured the cost (TUNING_LOG 18a58ee). Owner decision 2026-11-01, verbatim: "Go on the full S10c
build, reordered: re-tune, route checks at scale, D10 on S10c, then the D21-style one-day learning test at S10c (5
seeds x 2 arms). Run the 48-day decision run only if that test detects the pairing above the twin. Declare the test 9
amendment (time and 3.0 GB RAM) before any run. Use neura-1 under the cloud safety rules unless the PC estimate with
other programs closed is within 20 minutes. Same rules throughout: predictions declared first, no tuning on A1, stop
where declared."

1. **Sizes (S10c; SHOWN against D21):**

   | Population | D21 | S10c | Rule |
   |---|---|---|---|
   | CA3 pyramidal | 800 | 8,000 | x 10 |
   | CA3i | 100 | 1,000 | 1:8 as D4b |
   | Event ensemble per group (EV_ENS) | 12 | 120 | 1.5% of CA3 kept |
   | CA1r(G) register, EC5(G) register | 12 per group (108 each) | 120 per group (1,080 each) | follows the ensemble (Fix 1) |
   | ECi | 36 | 158 | D14 item 3: 1 per 8 of the EC5 and event cells served ((1,080 + 180) / 8) |
   | EC, DG, DGi, CA1, CA1i, event cells | 1,284, 1,600, 80, 400, 50, 180 | unchanged | |
   | Total | 4,925 | 14,912 | |

2. **What changes:** the sizes above. The weights and connection probabilities named free in D24 are set by D24's
   re-tune, and the route values by D24's declared rules. The pair rules of D10, D15 and D18 are read at scale as
   "shares more than 6 cells" for "meets" or "not disjoint" (F1; applied in D26 and D27). The 1% G2 and loop items
   become 80 CA3 cells.
3. **What carries over unchanged:**
   - the encoder and EC;
   - DG, DGi, CA1 and CA1i sizes and their EC inputs;
   - every cell constant (tau, refractory, rests, noise);
   - p_ca3_ca3 0.10 (w_ca3_ca3 is set by D24a), w_ec_ca3 4.5, p_ec_ca3 0.15, w_dg_ca3 25, p_dg_ca3 0.0125, p_ev_ca3 0.75;
   - pair STDP (a_plus, a_minus, taus, w_max_factor), sum conservation, lived-time decay, D3 sequences, the event
     drive, sleep;
   - the set-4 rule's form, r0 window, sleep gain 0, start 3.0, bounds [0, 15], eta 0.0616;
   - the BTSP rule of D18 and the D21 gate;
   - every readout definition and every threshold of TESTS_DECLARED section 5. Thresholds are fractions: 5% of CA3
     is 400 cells, 1% is 80.
4. **Cell-limit amendment** (TESTS_DECLARED section 7, as D5a):
   - For circuit versions built under D23 only, the limit is at most 15,000 cells: 14,912 rounded up to the next
     500. EC is counted, as in D5a.
   - This is a cost choice, not a biological one, as D5a.
   - Section 7's population list keeps D14's added groups.
   - All other versions keep their limits (6,000, or 12,000 for D5).
5. **Test 9 amendment, option (ii), for S10c versions only** (declared now, from D22's measured numbers; not
   recomputed after any later run):

   | Item | PC (rate measured) | neura-1 (rate inferred x 1.26) |
   |---|---|---|
   | Measured wall s per simulated s, plasticity on (D22, SHOWN) | 4.011 | 5.054 |
   | Time limit, one 48-day run, one condition, one seed, one process | ceil(1.2 x 4.011 x 7,571 / 3,600) = ceil(10.12) = **11 h** | ceil(1.2 x 5.054 x 7,571 / 3,600) = ceil(12.75) = **13 h** |
   | Peak RAM limit | **3.0 GB** (owner); 1.25 x 2.168 GB = 2.71, rounded up to 0.5 GB = 3.0 | same |
   | Hard ceilings | 20 h and 4 GB | same |

   - **Which limit applies:** the limit of the machine the run is on. Both are reported, as test 9 asks.
   - **Above a limit:** a run above its limit fails test 9 as amended.
   - **Above a ceiling:** a run above a ceiling is stopped, reported as failing test 9, and the owner decides whether
     to continue.
   - 7,571 simulated s = D13's measured 7,142 x 1.06 for the route (ESTIMATE factor).
   - Controls and lesions are separate runs, each with the same limit, as test 9 says.
   - Every other test 9 item is unchanged.
6. **Order:** D24 (re-tune), D25 (route checks at scale), D26 (D10 on S10c), D27 (one-day learning test), and D28 (the
   48-day decision run) only if D27 detects the pairing above the twin. Each stage starts only after the previous
   stage's record is committed and reviewed by the neuro-auditor.
7. **Not changed:** TESTS_DECLARED thresholds, D11 (an S10c version needs its own D10 record before any recall score),
   the frozen files of D6a and every earlier version.
8. **Where and how:** every stage under the PC-or-cloud rule of item 9 and the cloud safety block (section 8 of the
   draft, pasted as D23 item 10).
9. **PC-or-cloud rule** (owner's answer, 2026-11-01, TUNING_LOG):
   - A stage runs on the PC, other programs closed, if its PC estimate is no more than 20 min longer than its neura-1
     estimate. Otherwise it runs on neura-1. Each stage's one-line estimate is re-checked at launch.
   - The PC estimate uses min(free cores - 4, floor((22.3 - 6) / 2.2)) = min(20, 7) = 7 jobs. That is the 70% RAM cap
     on 31.8 GB with about 6 GB baseline, 2.2 GB per job.
   - neura-1 (cpx62, 16 vCPU, 32 GB): 10 jobs by RAM, rate x 1.26, 0.2452 EUR/h plus about 7 min setup.
   - Result: D24 (PC 114 min against 133), D25 (28 against 42) and D27 (21 against 24) on the PC; D26 (88 against
     63) on neura-1. D28 on neura-1 as the owner assigned, although the PC estimate is shorter (8.4 h against
     10.75 h); the launch re-check states both numbers.
10. **Cloud safety block** (CS1 to CS8, section 8 of the draft): applies to every cloud stage (D26, D28, and any
    stage the launch re-check moves to neura-1). PC stages follow the PC rules at the end of that block.

Owner decision: (to be pasted).

## D24a (2026-11-01, before any S10c run, after the literature check; no recall score; no A1 used): w_ca3_ca3 1.7 at S10c, replacing the carried 1.0; p_ca3_ca3 0.10 kept

Why: audits/2026-11-01_s10c_literature_check.md section 2. D23 item 3 carried w_ca3_ca3 1.0 as "near biology". Its
unitary peak is 0.1575 mV. Guzman et al. 2016 (rat CA3b, slices) measured 0.56 +/- 0.01 mV at about 22 C and
0.27 +/- 0.1 mV (n 5) at about 34 C, so 1.0 is below both. D24 item 8 makes a change of a carried value its own
deviation; this is that deviation, written before any run.

1. **Weight:** w_ca3_ca3 = 1.7 (0.27 mV peak), the 34 C value. Physiological temperature is nearer 34 C than 22 C.
   - The 22 C value (w 3.6) is not used: it is a room-temperature slice number.
   - The rule is a peak match, as for every other unitary weight in D24 (Miles, Buhl, Sayer). A charge match would be
     higher: 0.27 mV x 54.4 ms decay is about 14.7 mV ms, against the model's 5 ms x w, so w about 2.9 (ESTIMATE).
     Not adopted: it adds loop risk (D5) and is a separate choice. Recorded as a known departure: the model's EPSP
     charge stays below biology.
   - n is 5 at 34 C (SD 0.1 mV, so w 1.1 to 2.3 within one SD). 1.7 is the mean, not chosen from any run.
2. **Set 3 follows its rule:** cap = w_max_factor x w0 = 3.4 mV. Sum conservation, pair STDP and lived-time decay
   act as frozen. D10's set-3 plant (D26) goes to 3.4 mV.
3. **Connection probability: p_ca3_ca3 stays 0.10** (in-degree 800 at 8,000 cells).
   - Guzman's 0.92% comes from slices, where cut axons lower it. It is a lower bound, not the in vivo value.
   - The quantity that sets recurrent drive is the in-degree. Kopsick 2024's full-scale mouse CA3 has about 1,884
     recurrent inputs per pyramidal cell (p 0.025 x 75,377); Guzman's real-size model uses 3,300.
   - p 0.025 at 8,000 cells would give 200 inputs, a quarter of today's, far below either estimate. It would undo
     the reason for scaling up.
   - p 0.10 at 8,000 still gives fewer inputs (800) than biology. It matches ca3net at the same size. Raising p to
     about 0.235 to reach 1,884 would add about 10 M synapses (more than double the run time). Not adopted; recorded
     as a known departure (in-degree below biology).
   - Net: total recurrent drive per unit rate is 800 x 0.27 = 216 mV-inputs, against about 1,884 x 0.27 = 509 in
     Kopsick's in-degree, before the longer real EPSP decay. So 1.7 does not overshoot biology.
4. **Inhibition consequence:** the mean recurrent drive at 0.5 Hz becomes 800 x 0.5 x 1.7 x 5 ms = 3.4 mV, against
   0.2 at D16 size. The balance level is 7.2 + 3.2 = 10.4 mV. D24 therefore adds a third CA3i to CA3 level (K 60,
   14.4 mV) beyond it, so inhibition can dominate (Brunel 2000).
5. **Unchanged:** everything else in D23 and D24. Not chosen by A1, a hit or any recall number.


## D24 (2026-11-01, before any S10c run; tuning on world 1, days 1 to 4 only; no recall score; no A1, hit or D10/D15 number used): the S10c re-tune

1. **Scope.**
   - Tuning world and days: TESTS_DECLARED section 3. World 1, lived days 1 to 4 (inside days 1 to 38).
   - Circuit seeds 101 and 102 for the grid; 101 to 104 for the confirmation.
   - Circuit: the S10c version of D21 (BTSP on set 1 at cap 3, one plateau per cell per visit window, the D21
     onset gate, set 4 from day 3), condition main.
   - No probe of recall is read and no truth label is joined to any probe.
   - Outputs go to results/s10c_retune/, marked "tuning, world 1, not a result".
2. **Literature condition:** met (audits/2026-11-01_s10c_literature_check.md). Its one out-of-range finding,
   w_ca3_ca3, is handled by D24a. Every grid level below is inside its verified range (literature check, section 7).
3. **Free values, fixed values and rule-derived values** (unitary excitatory weights held; inhibition re-balanced):

   | Value | D21 (D16 size) | S10c | Basis |
   |---|---|---|---|
   | CA3i count | 100 | **1,000, fixed** | D4b 1:8. The 1:10 option existed only to fit 13,000 cells, which D23 makes unnecessary. |
   | p_ca3_ca3i, w_ca3_ca3i | 0.20, 16 (K 160; unitary 4 mV) | **grid, 4 levels:** (0.08, 4), (0.12, 4), (0.04, 8), (0.06, 8): K 640, 960, 320, 480; unitary 1, 1, 2, 2 mV; mean push at CA3 0.5 Hz 6.4, 9.6, 6.4, 9.6 mV | Miles 1990 1 to 4 mV; ca3net in-degree 800; D4b's 6.4 mV push against the 15 mV gap, and x 1.5 |
   | p_ca3i_ca3 (w 3.0 held, = set-4 start; 0.65 mV IPSP, inside Buhl 1995's 450 +/- 238 uV) | 0.30 (K 30) | **grid, 3 levels:** p 0.030 (K 30; 7.2 mV mean at 10 Hz), p 0.045 (K 45; 10.8 mV), p 0.060 (K 60; 14.4 mV) | Level 1 keeps D13's unitary and in-degree. Level 2 covers the extra recurrent mean at w_ca3_ca3 1.7 (3.4 against 0.2 mV; 7.2 + 3.2 = 10.4). Level 3 lets inhibition dominate (Brunel 2000). ca3net's 37.5 and Kopsick 2024's 47.7 lie between levels 1 and 3. |
   | Set-4 start, bounds, eta | 3.0; [0, 15]; 0.0616 | **carried** | w_ca3i_ca3 is unchanged, so D13's values apply exactly |
   | w_ca3_ca1 (also CA3 to CA1r, random) | 9.0 (K 80) | **grid stage B, 3 levels:** 0.9, 2.85, 9.0 | 0.9 is Sayer 1990's unitary reading (0.83); 9.0 is D14's convergence reading; 2.85 is the geometric middle |
   | w_ca1i_ca1 (also CA1i to CA1r), p 0.30 kept, CA1i 50 kept | 1.2 | **grid stage B, 2 levels:** 1.2, 3.6 | x 1 and x 3 of D16's mean CA1 inhibition |
   | p_ca1r_ca1i | 0.20 (21.6 inputs from CA1r) | **0.02, rule** | holds D14's CA1r input per CA1i cell, so CA1i is not taken over by the 10 x register |
   | w_ens_ca1r (in-register map kept) | 9.3 (n 12) | **0.93, rule** | D14 item 4 formula at n 120: 0.015 x 13,059 / 1.2 / 120 x 0.68 = 0.925 |
   | w_relay (CA1r to EC5, EC5 to event cells) | 7.94 | **0.794, rule** | D14 item 4: 15 / (120 x 0.1575) |
   | ECi count | 36 | **158, rule** | D14 item 3 (F2) |
   | p_eci_in_fb, w_eci_in_fb | 0.20, 16 (in-degree 57.6) | **0.0457, 16, rule** | D14 reuse with its in-degree held (0.2 x 57.6 / 252) |
   | p_eci_out, w_eci_out | 0.30, 3.0 (K 10.8) | **0.068, 3.0, rule** | in-degree held (10.8 / 158), unitary kept, as CA3i to CA3 level 1 |
   | p_ec_eci, w_ec_eci; EC to EC5 | 0.20, 2.5; 0.08, 4.5 | **carried** | per-cell input unchanged |
   | DG to CA3 | p 0.0125 (20 in, 10 out) | **p kept: 20 in, 100 out, fixed** | keeps each CA3 cell's DG input and the 1.25% of CA3 each granule cell reaches |
   | EV_ENS, p_ev_ca3, set-2 count | 12, 0.75 | **120, 0.75; about 16,200 set-2 synapses** | D23 |
   | w_ca3_ca3, p_ca3_ca3 | 1.0, 0.10 | **1.7 (D24a), 0.10 kept; set-3 cap 3.4** | Guzman 2016 at 34 C; in-degree 800 below Kopsick's 1,884 (D24a item 3) |

   - **The DG choice.** Keeping the out-degree at 10 would give each CA3 cell 2 granule inputs at about w 250. Each
     input would fire the cell alone, which is a different separation mechanism for tests 3 and 8a. The rat
     out-degree of about 11 to 18 (Amaral 1990, as cited in the plan) is NOT VERIFIED and is recorded as a known
     departure (out-degree 100).
4. **Grid** (two-day runs, lived days 1 and 2 with guard cues and day probes, 212 simulated s each, SHOWN from D16
   check d):
   - **Stage A**, the CA3 loop: 4 x 3 = 12 combinations x seeds 101 and 102 = **24 runs**. Stage B's values are held
     at the provisional w_ca3_ca1 2.85 and w_ca1i_ca1 1.2.
   - **Stage B**, the CA1 drive and inhibition: 3 x 2 = 6 combinations on stage A's winner x seeds 101 and 102 =
     **12 runs**.
   - Total: **36 two-day runs**, inside the outline's 24 to 48.
   - **Confirmation:** the stage-B winner, lived days 1 to 4, seeds 101 to 104 (4 runs). If it fails, the
     second-ranked stage-B candidate once (4 runs).
5. **Targets and their sources:**
   - **Hard filters** (all must hold on both seeds and both days; a run failing any one is out):
     - **H1. Test 7 day rates for every layer:** CA3, CA1, CA1r, EC5 and event cells 0.05 to 20 Hz; DG 0.02 to 2;
       CA3i, CA1i, DGi and ECi 1 to 60.
     - **H2. Test 7 window and silence items:** no 1 s window above 50 Hz in any excitatory layer; no layer silent
       through a visit window with its input on.
     - **H3. G1 guard cues (D6f):** no cue above 30%, per-cue mean at or above 5.0%, and at most 5 of 24 cues under
       5% on a day. 5 is the most D13b saw on a day-2: seed 103, cues 0, 1, 15, 16, 19. The background rule applies.
     - **H4. G2 seizure items:** at most 80 CA3 cells (1%) above 100 Hz in any 300 ms guard read; CA3i at or under
       60 Hz.
     - **H5. Weights:** in [0, cap], at most 20% at cap per set.
     - **H6.** No harness fault and no traceback.
   - **Score for stage A** (lower is better; mean over two seeds and two days):
     S_A = |CA3 - 0.50 Hz| / 0.10 + |CA3i - 9.5 Hz| / 2.5 + |cue mean - 7.5%| / 1.0.
     - Sources: D13 item 7's bands, CA3 0.40 to 0.60 Hz and CA3i 7 to 12 Hz; D16 measured day 1 and 2 (CA3 0.48 and
       0.52, CA3i 9.0 and 10.9); D13's cue means (day 2 6.68 to 7.07%, 48-day day 38 mean 7.49%).
   - **Score for stage B:** S_B = S_A + |CA1 - 0.55 Hz| / 0.15 + |CA1i - 12.9 Hz| / 2.5.
     - Source: D16 check d (CA1 0.50 and 0.57, CA1i 12.4 and 13.4; SHOWN).
     - Reported, not scored: the route specificity margin, 112 / (12 x w_ca3_ca1).
   - **Reported only:** ensemble/other ratio, per-cell r0 distribution, cells silent in every bin, the wall rate per
     simulated s of every run.
   - **Not targetable here (the cap-3 gain basis):**
     - the set-1 gain (8.1 mV per unit W) is unchanged by construction;
     - the rate gain is measured in D27 only.
6. **Selection rule** (declared before any run; mechanical; scripted in a0/s10c.py and dry-run on the PC):
   - **Stage A.** Among the combinations passing H1 to H6 on both seeds, the lowest S_A wins. A tie within 0.10 goes
     to the one with fewer synapses.
   - **Stage B.** The same with S_B. Stage A's hard filters must still hold in stage B's runs.
   - **Confirmation** (D13b's smoke gate, on all four seeds; the per-cue values are reported in full):
     - (a) test 7 rates on days 3 and 4;
     - (b) day-4 CA3i at or under 60 Hz, and set-4 weights at 0 or at 15 mV at or under 25%;
     - (c) day-4 per-cue mean at or above day 2's.
   - **Never used:** A1, any hit, any D10, D15 or D21 recall number, and any truth label.
7. **Frozen parameter file and hash procedure:**
   1. **New files only:**
      - cpm/circuit_s10c.py: S10cCircuit subclassing D21Circuit. Sizes are read from the parameter fields n_ca3,
        n_ca3i, ev_ens, reg and n_eci. The chunked _connect of D22 item 1 is part of the class. Nothing else changes.
      - a0/s10c.py: grid, selection, confirmation; the runner on D21's.
      - a0/params_s10c_base.json: params_d21 plus the size fields plus the carried and rule-derived values of
        item 3.
      - D21's files are not edited.
   2. **Build check before any grid run** (PC, free, about 2 min; gated):
      - S10cCircuit with the size fields at D16 sizes (800, 100, 12, 12, 36) and params_d21's values must equal
        D21Circuit: seed 101, lived day 1, arm B, same state hash, V hash and spike count. Both run in the same
        check.
      - A fail stops D24 until the code is fixed behaviour-identically.
   3. **Candidate files:** each combination is a0/s10c_grid/<id>.json (base plus its values), with its sha256 logged
      at launch.
   4. **Freeze:**
      - a0/params_s10c.json is the winning candidate, byte-identical (sha256 equal to the logged one);
      - it is committed with the full selection table in TUNING_LOG;
      - version V_S10c = D11's method over D21's version files plus cpm/circuit_s10c.py, a0/s10c.py and
        params_s10c.json, recorded before D25.
      - Every later run file carries params_sha256, V, the sizes and n_cells, and every runner refuses a mismatch.
8. **Stop rule and second grid:**
   - **Stage A.** If no combination passes on both seeds:
     - All twelve fail on the over-active side (CA3 above 0.60 Hz, or H2 or H4 failing): one second grid of 4
       combinations x 2 seeds = 8 runs, p_ca3i_ca3 0.075 and 0.090 crossed with the two 9.6 mV push levels.
     - All twelve fail on the under-active side (CA3 under 0.40 Hz, or H3's mean under 5%): 8 runs, p_ca3i_ca3
       0.020 with the four push levels.
     - Mixed failures: stop and report.
   - **Stage B.**
     - All six fail by CA1 over-activity: 8 runs, w_ca1i_ca1 7.2 and 10.8 crossed with w_ca3_ca1 2.85 and 9.0.
     - All fail by under-activity, or failures are mixed: stop. 0.9 is the unitary floor; going lower is not
       biology.
   - At most one second grid per stage.
   - **Confirmation.** If both ranked candidates fail, stop.
   - **On any stop:** D25 to D28 are not run. A carried value is never changed in a grid; changing one is a new
     deviation.
9. **Predictions** (ESTIMATE, written before any run):
   - **Stage A:**
     - CA3 day rates span 0.3 to 2.5 Hz across the grid, lowest at (0.12, 4) with p_ca3i_ca3 0.060;
     - the p_ca3i_ca3 0.030 combinations fail on the over-active side (P about 0.7), because the recurrent mean rose
       to 3.4 mV;
     - P(at least one combination passes on both seeds) about 0.65;
     - the winner has p_ca3i_ca3 0.045 or 0.060 (P about 0.75);
     - CA3i 8 to 15 Hz in passing runs.
   - **Stage B:**
     - w 9.0 fails H1 or H2 (CA1 above 20 Hz or a 1 s window above 50 Hz) at both CA1i levels, P about 0.7;
     - w 0.9 passes test 7 with CA1 0.15 to 0.40 Hz (the pilot had 0.19) but scores poorly;
     - the winner is w 2.85 (P about 0.6), with a specificity margin of about 3.3 (SHOWN arithmetic).
   - **Confirmation:** passes on all four seeds, P about 0.6.
   - **Selected circuit's day-2 rates:** CA1r 0.5 to 2 Hz, EC5 0.1 to 0.7 Hz, ECi 5 to 25 Hz.
   - **Wall rate on neura-1:** 3.5 to 5.1 s per simulated s (fewer inhibitory synapses than the pilot).
   - P(a second grid is needed) about 0.3 (over-active side more likely).
10. **Cost** (rates SHOWN, D22; schedule ESTIMATE):
    - **Simulated s:** 36 x 212 + 4 x 440 = 9,392.
    - **PC, 7 jobs:**
      - stage A: 4 waves x 212 x 4.011 = 3,401 s;
      - stage B: 2 waves = 1,701 s;
      - confirmation: 1 wave x 440 x 4.011 = 1,765 s;
      - total 6,867 s = **114 min**.
      - A second grid adds 2 waves (1,701 s, 28 min) and the fallback confirmation 1,765 s (29 min).
    - **neura-1, 10 jobs (for the launch re-check):**
      - stage A: 3 waves x 212 x 5.054 = 3,214 s; stage B 2,143 s; confirmation 2,224 s;
      - total 7,581 s = 126 min, plus 7 min = 2.22 h, 0.55 EUR.
    - **Choice (owner's rule):** the PC is 19 min faster than neura-1, so **PC**, other programs closed, money 0.
    - **PC rules:** the D13 busy() check (AION2 and Unreal closed), Below Normal, 7 jobs, the 70% RAM cap, a 1% dry
      run of one job and the selection script first, any traceback stops the stage. The selection runs on the PC.
      The frozen file is committed only after the neuro-auditor reviews the selection table.
    - If the launch re-check moves it to neura-1: CS1 to CS8, job_begin s10c_retune 140 (limit 280 min; worst case
      with second grid and fallback about 190 min), cloud_alarm on results/s10c_retune/*.log with DONE, job_fetch to
      D:\PP\cell-place-memory\results\s10c_retune_cloud.

## D25 (2026-11-01, before any code or run of it; build checks, not results; no recall score): D14's route checks at S10c scale on V_S10c, with D16's amended lived form

1. **Version and place.**
   - V_S10c (D24 freeze); world 1, circuit seed 101.
   - Outputs go to results/s10c_route_checks/, marked "build check, not a result".
   - The checks run in parallel where independent and are evaluated in D14's order. The first stopping failure ends
     the evaluation; later checks are recorded "not evaluated".
2. **Checks, with thresholds carried or re-derived:**

   | Check | Form at S10c | Threshold | Carried or re-derived |
   |---|---|---|---|
   | (a) switch off is inert | S10cCircuit with route false against D13Circuit at the same S10c parameters, lived days 1 and 2: state hashes, synapse arrays and cell counts equal | exact | Re-derived form: no stored S10c D13 reference exists, so both run here; days 1 and 2 instead of 1 to 4, because no earlier hash needs to be met. The route-off run is also the twin of item 2's amended lived form. |
   | (b) plasticity off outside the new groups | b1 to b4 of D14 against D13Circuit at S10c parameters, plasticity off, days 1 to 5, freeze L 5; removed synapses = 9 groups x 120 x 20 = 21,600 | exact | Carried form; reference made here |
   | (c) turn-on | drive levels per cell 0, 3, 5, 7.5, 9, 11, 15 Hz; 2 place cues per group; loop cut and intact | c1: hit at 0 drive at or under 0.10. c2: turn-on (realized loop-cut rate at which hit first reaches 0.80) **3.3 to 15 Hz per ensemble cell = 400 to 1,800 spikes/s at 120 cells**. c3: event cues without place input at 11 Hz, hit at or under 0.10 | c1 and c3 carried. c2 re-derived per cell from D14's 40 to 180 spikes/s over 12 cells: the per-cell EC drive and set-1 gain are unchanged, so the band's reasons (6 x the unplanted level; reachable by D15-sized plants) are per-cell reasons. |
   | Loop L1 | every 300 ms read window | at most **80** CA3 cells above 100 Hz | fraction carried (1%, G2), count re-derived |
   | Loop L2 | each drive level | intact at most 2.0 x cut | carried |
   | Loop L3 | test 7's 1 s item, CA1r and EC5 included | no 1 s window above 50 Hz | carried |
   | Loop L4 | lived event windows of (d) | gate: at most **80** CA3 cells above 100 Hz averaged over any lived event window. Reported per window: every such cell, and the count of such cells inside each event ensemble with the maximum over ensembles | re-derived at G2's 1% (owner's answer, 2026-11-01). Owner, verbatim: "At most 80 cells, and report how many fall in any one ensemble." |
   | After-discharge, probe form | 300 to 1,000 ms after each loop-intact cue | each of ens(G), group G's event cells, CA1r(G) and EC5(G) at most max(2 x its no-cue rate, 1 Hz per cell) | carried |
   | After-discharge, lived, D16's amended form | after-event windows, against the route-off twin of (a) | ensemble of a just-active group at most max(2 x twin's rate in the same window, 1 Hz per cell) | carried (gated) |
   | After-discharge, D14's original lived form | as D14 | as D14 | reported only (as D16) |
   | (d) test 7 inside the new groups | days 1 and 2, main | ceiling breach: stop. Floor miss (EC5 under 0.05 Hz, ECi under 1 Hz on a day): recorded test 7 failure of V_S10c, not a stop | carried |
   | (e) added for D27: BTSP switch off | V_S10c with BTSP off against the route version (D16 analogue) at S10c, seed 101, lived day 1 state hash | exact | new; stands in for D21's C1, which compared against a twin that does not exist at S10c |

3. **Stop rule (D14 and D16 unchanged):**
   - (a), (b) and (e) failures are harness faults. Stop, fix behaviour-identically, rerun. Nothing is read.
   - c1 to c3, L1 to L4, the probe after-discharge, the amended lived form or a ceiling breach in (d): stop. D26 to
     D28 are not run. Reported.
   - The only next step named in advance for a loop or after-discharge failure is the cholinergic encoding gate
     (Hasselmo and Schnell 1994, PIECES row 33), with its own entry. Nothing is tuned.
4. **Predictions** (ESTIMATE):
   - **Turn-on:** 8 to 15 Hz per cell, central about 10.5. D16's was 12.2 Hz per cell (145.8/s over 12). The random
     ensemble drive at w 2.85 adds about 34 to the register's 112, so the turn-on falls.
   - **Checks:** P(c2) about 0.75; P(c1) and P(c3) about 0.9 each.
   - **Loop:** L2 1.0 to 1.4, and P(L1 to L4 hold) about 0.6. Ten times the cells give more chances for one 100 Hz
     cell, and the recurrent mean is 17 x (w 1.7, D24a). Cells above 100 Hz, when present, cluster in the active
     group's ensemble: the max over ensembles is most of the window's count (ESTIMATE).
   - **After-discharge:** probe form P about 0.85; amended lived form P about 0.75.
   - **Day rates (d):** ceiling breach P about 0.15; EC5 floor miss P about 0.2; ECi day 5 to 25 Hz.
   - **Harness checks:** (a), (b), (e) pass (P about 0.95, code).
   - P(no stop) about 0.45.
5. **Cost** (rates SHOWN):
   - **Jobs, in parallel on 7 slots or more:**
     - (a), two runs: 212 x 4.011 = 850 s each;
     - (b), two runs: 540 x 1.69 = 913 s each, then (c) on (b)'s frozen state: 460 x 1.69 = 777 s;
     - (d): 850 s;
     - (e), two runs: 96.2 x 4.011 = 386 s each.
   - **Critical path:** 913 + 777 = 1,690 s on the PC = 28 min.
   - **neura-1:** 1,690 x 1.26 = 2,129 s = 35.5 min, plus 7 min = **0.71 h, 0.17 EUR**.
   - **Choice (owner's rule):** the PC is 14 min faster, so **PC**, under the PC rules (section 8), money 0.
   - If the launch re-check moves it to neura-1: CS1 to CS8, job_begin s10c_route 50 (hard limit 100 min), DONE
     results/s10c_route_checks/DONE.

## D26 (2026-11-01, before any code or run of it; no learning; no recall of lived experience scored): D10 positive control on V_S10c, seeds 101 to 110, all arms

1. D10 items 1 to 7 and D11 apply unchanged, except:
   - (i) **Version and state.** V_S10c, plasticity-off condition, lived days 1 to 5, freeze L 5. Arm A reads through
     the route, as D15.
   - (ii) **Pair rule (F1).** "ens(G) and ens(G') disjoint" becomes "share at most 6 cells". Synapses onto a shared
     cell from EC(P) (and from A(P) for S3f) belong to the planted pair. The shared count and the planted synapses
     that also sit in the control's sets are reported per round. MAX_DRAWS 1,000 is unchanged.
   - (iii) **Plant counts (ESTIMATE):**
     - S1: about 120 x 60 x 0.15 = 1,080 per pair;
     - S3f and S3b: about 0.10 x |A(P)| x 120, about 7,200 each at |A(P)| about 600 (7.5% of 8,000);
     - arm C: set 1 EC(Q) to A(Q) and set 3 inside A(Q), about 0.10 x 600 x 600 = 36,000 set-3 synapses.
     - The strength is the rule's cap (set 1: 9 mV, set 3: 3.4 mV under D24a), with sum compensation and the 20% cap-fraction
       check, unchanged.
   - (iv) **G2.** The 1% item is 80 cells. The liveness rule (at least 6 readings above threshold) is unchanged.
   - (v) **Seeds and pass rule.** Seeds 101 to 110. D24 tuned on seeds 101 to 104, so D10 item 8 requires 106 to 110
     as well:
     - each arm's rule (mean over 5 seeds and at least 4 of 5) is applied to 101 to 105 and to 106 to 110 separately;
     - an arm passes only if both halves pass;
     - the pooled 300-cue values are reported;
     - McNemar for A3 and B3 is run per half (150 pairs each).
2. **What licenses what (D11 item 1), on V_S10c only:**
   - arm A licenses the event-group hit rule: tests 1, 1b, 5, 5b, 5c, 6, 6b, 8c, the base-rate comparison, the
     shuffled-label control for test 1 and the "who" report;
   - arm B licenses the CA1 decoder: test 2, its shuffled control and the Stage C comparison;
   - arm C licenses the half-cue correlation: tests 4 and 8b.
   - Test 6a stays unlicensed.
   - No D26 verdict licenses anything on any other version.
3. **Stop rule.**
   - Only integrity stops D26: plant checks, state hashes, version refusal, a traceback, a seed with no valid pair
     after 1,000 draws (counted as a fail of every arm, as D10).
   - Arm verdicts are results, reported as they fall. Nothing is tuned.
   - **D27 hold rule** (stated now): D27 is report-only and licenses nothing, as D18 and D21 ran without a D10 pass.
     So D26's A1 does not gate it. But if arm A fails A2 (false reads above 0.10) or A3 (L0 does not remove the
     planted read), D27 is held for the owner, because its BTSP-against-twin contrast would then not be
     interpretable.
4. **Predictions** (ESTIMATE):
   - **Arm A at the cap plant:** A1 hit at or above 0.9 on most seeds. The drive is above D15's 2.02 level, which read
     0.90 at 12 cells, and 120 cells average the fan-in. P(arm A passes on both halves) about 0.75; A2 and A3 about
     0.9.
   - **Arm B:** P(pass) about 0.3. The CA1 decoder has never been shown alive, and the S3b plant is its only
     event-to-place path.
   - **Arm C:** P(pass) about 0.8.
   - **Pairs:** no seed lacks a valid pair (P about 0.98 under F1's rule).
5. **Cost:**
   - **Simulated s:** 10 x 1,566 = 15,660, plasticity off (D10 item 9).
   - **PC, 7 jobs:** 2 waves x 1,566 x 1.69 = 5,293 s = 88 min.
   - **neura-1, 10 jobs:** 1 wave x 1,566 x 2.129 = 3,335 s, plus 7 min = **1.04 h, 0.26 EUR**.
   - **Choice:** neura-1.
   - **Cloud safety:** CS1 to CS8. job_begin s10c_d10 75 (limit 150 min); DONE results/positive_control/<V>/DONE.
   - The record results/positive_control/<V>/d10_record.json is committed with the commit hash it ran at, before any
     statement. The neuro-auditor reviews it before D27.

## D27 (2026-11-01, before any code or run of it; report-only; licenses nothing under D11; no recall score): the D21-style one-day learning test at S10c

1. **Circuit and arms.**
   - V_S10c; arms B (BTSP on set 1 at cap 3, one plateau per cell per visit window, set-1 pair STDP off on a cell
     from its plateau onset to the end of that window: the D21 rule unchanged) and T (twin, BTSP inert, as D21's T).
   - World 1, seeds 101 to 105, the day-1 pair list a0/d18_day1_pairs.json.
   - D18 items 1 to 3 and 6, and D21 items 1, 3 to 5, unchanged, except:
     - (i) **Pair rule (F1).** A pair is skipped if ens(G) shares more than 6 cells with an earlier round's ens(G).
       G' must share at most 6 cells with ens(G). The shared count is reported.
     - (ii) **D21's C1** (T bit for bit with D18's twin) has no reference at S10c. It is replaced by D25 check (e)
       for seed 101; on every seed, T's run file must carry V_S10c and its own day-1 state hash.
     - (iii) **D21's single-cell check** runs unchanged first (PC, about 4 s). A fail stops D27.
2. **Primary outcome (unchanged):** BTSP against twin on the same seed, round and cue index, one-sided exact McNemar.
   c = BTSP hit and twin miss, b = the reverse, p = P(X >= c) for X ~ Binomial(b + c, 0.5). "Detected above the
   twin" if p < 0.05, else "not detected above the twin". A1 by rule() is reported as the readability bar.
   - **No tuning on A1.** No A1 value changes any value, rule or later step except D28's trigger, which uses the
     primary only.
3. **Gated checks (D18 item 5 at S10c):**
   - version refusal unless eci_to_event is false;
   - state hashes around every probe;
   - set 4 exactly 3.0 mV at the freeze;
   - no set-1 weight above 3 x w0;
   - ECi day rate at or under 60 Hz;
   - CA3i day rate at or under 60 Hz;
   - loop gain intact/cut at P at or under 2.0 per round;
   - C3 accounting, and set-1 LTP and LTD into ens(G) exactly 0 in every bin after the last onset bin;
   - run-file fields: params_sha256, V, eci_to_event, n_dropped_eci_to_event, sizes, n_cells.
   - A gate failure fails the run. Nothing is tuned and there are no rescue seeds.
4. **Named checks reported** (not gated beyond item 3):
   - ECi over the day, in event windows (the open D16 property, per window) and at read (over detected cues only: max,
     mean, count above 60 Hz);
   - CA3i in window and at read;
   - loop gain per round;
   - plateau counts per cell per visit (ensemble and non-ensemble);
   - W at window end before and after scaling, and the read level;
   - the rate gain, B minus T in-window rate over the W difference in mV (Wmax audit method), against 2.0 to 3.1
     Hz/mV. If it falls outside, the record states "cap 3 is not gain-matched at S10c", and cap 3 stays as the
     owner's D21 rule says.
5. **Predictions** (ESTIMATE; the hit predictions are conditional on D25's measured turn-on, which is declared now):

   | Measure | Prediction | Basis |
   |---|---|---|
   | EC(P) W at window end, before scaling | 1.96 to 2.08 | D21 item 7 (matched); the per-cell rule, the EC drive and the trigger per cell (n_set2 15) are unchanged |
   | After scaling | 1.87 to 1.99 | D21 item 7 |
   | Read level | 1.83 to 1.91 | D21 measured; lived decay unchanged |
   | Primary, detected above twin (p < 0.05) | P about 0.9 | D21 87 against 0; fewer near-silent cells at 120 |
   | Rounds kept per seed | 3 on at least 4 of 5 seeds | F1 rule |
   | B hit, mean, if D25's turn-on per cell is 9.8 to 14.6 Hz (D16's 12.2 +/- 20%) | **0.66 to 0.98** (central about 0.85) | A1-gap Fix 1 table, rows f = 0.75 to 1.0 (fan-in R^2 0.78 to 0.80) |
   | B hit, if the turn-on is above 14.6 Hz per cell | 0.40 to 0.75 | the read sits lower on the curve |
   | B hit, if the turn-on is below 9.8 Hz per cell | 0.75 to 1.00 | |
   | A1 holds (mean at least 0.80 and at least 4 of 5 seeds), central case | P about 0.5 | |
   | Twin hit | 0.00 to 0.10 | D21 0 of 150 |
   | Control, cross and L0 reads | at most 0.033 per seed | D18 item 7 |
   | ECi at read over detected cues | all at or under 60 Hz, P about 0.8 | D21 max 50.6 Hz |
   | CA3i in window | 10 to 20 Hz | D21 14.9 to 19.1 at D16 size |
   | Loop gain | 1.0 to 1.4 | D16 to D21 |
   | Similar-partner read for G | 20 to 50 of 100 | D21 31 of 100; stronger recurrent completion at w 1.7 may raise it |
   | Rate gain B minus T | inside 2.0 to 3.1 Hz/mV, P about 0.6 | the re-tune changes the inhibitory balance |

   - **Why the A1 range is kept, not raised:** Fix 1 assumed the planted curve's shape carries over to S10c. Only D25
     measures the route's turn-on, so the hit range is tied to it.
   - Every prediction is scored MATCHED or MISSED.
6. **Wording.** A lived pairing is "detected" or "not detected", never recall. Every summary carries ECi at read.
7. **Cost** (per job, PC projection SHOWN in TUNING_LOG 18a58ee: B 805 s, T 469 s):
   - **PC, 7 slots:** 5 B jobs (805 s); 4 T jobs on two slots (938 s); the fifth T after a B (805 + 469). Makespan
     1,274 s = **21.2 min**.
   - **neura-1, 10 jobs at once:** 805 x 1.26 = 1,014 s, plus 7 min = **0.40 h, 0.10 EUR**.
   - **Choice (owner's rule):** the PC is 3 min faster, so **PC**, under the PC rules (section 8), money 0.
   - If the launch re-check moves it to neura-1: CS1 to CS8, job_begin s10c_d27 30 (limit 60 min), DONE
     results/s10c_d27/DONE.

## D28 (2026-11-01, before any code or run of it; decision on stability only; no recall score): the S10c 48-day decision run, run only if D27 detects the pairing above the twin

1. **Trigger:** D27's primary is "detected above the twin" (one-sided exact McNemar p < 0.05), with every D27 gate
   passing. Otherwise D28 is not run, and that is recorded.
2. **Circuit:**
   - V_S10c with arm B's rules for all 48 lived days: BTSP on set 1 at cap 3, one plateau per cell per visit window,
     the D21 gate, set 4 from day 3 as D13, pair STDP and sum conservation as frozen.
   - D18's departures (a) cap 3 x w0 and (b) the deterministic event-driven plateau trigger were declared "for this
     test only". D28 extends them to the 48-day run, labelled as departures in every record (owner's answer,
     2026-11-01, TUNING_LOG).
   - World 1, circuit seed 101 (the tuning world, as D13's decision run).
   - Plasticity on, one condition, one process. No twin is needed: the question is stability.
3. **Decision items** (D13 item 4 analogue, days 1 to 38 and the day-38 probes; days 39 to 48 reported):
   1. no frozen test 7 violation in any layer, CA1r, EC5 and ECi included (set 1 bounded by [0, 3 x w0]; at most 20%
      of plastic weights at cap per set);
   2. every day-38 place cue's CA3 fraction inside 5 to 30% (400 to 2,400 cells);
   3. at most 25% of set-4 weights at 0 or at 15 mV on day 38;
   4. G2 at the day-38 freeze, with the 1% item at 80 CA3 cells.
   - A failure of 1 to 4 fails the design and is reported. Nothing is tuned.
4. **Test 9 (D23 item 5):**
   - limits: wall at or under 13 h on neura-1 (11 h on the PC); peak RSS at or under 3.0 GB;
   - a breach is reported as a test 9 failure of S10c and does not stop the stability decision;
   - at the 20 h or 4 GB ceiling the run is stopped, reported, and the owner decides.
5. **Report only:**
   - D13 item 6's per-day histograms, ensemble/other, per-cell rate minus r0, set-4 distribution;
   - the count of CA3 cells silent in every bin (D13's low-set-point tail reached 206 of 800 by day 48);
   - set-1 W growth per day;
   - plateau counts per day;
   - ECi and CA3i per day and in event windows;
   - wall time and RSS per day.
6. **Predictions** (ESTIMATE):
   - P(items 1 to 4 all hold) about 0.4. D13 passed at 800 cells with a 7-cell floor margin. At 8,000 the per-cue
     floor averages better. But BTSP over 48 days, with plateaus in every event window, has never run past 1 lived
     day; D13's silent tail grew; and set 3 now starts at 1.7 with a 3.4 mV cap (D24a), so recurrent growth has more
     room than in D13.
   - Day-38 per-cue mean 6.5 to 9%.
   - Set 4 at a bound 4 to 12%.
   - Wall 9 to 11.5 h on neura-1; P(test 9 holds) about 0.8.
   - Peak RSS 2.0 to 2.6 GB.
7. **Cost and safety:**
   - **Cost:** 7,571 x 5.054 = 38,263 s = 10.63 h, plus 7 min = **10.75 h, 2.64 EUR**. Worst case, stopped at the
     20 h ceiling: 20.12 h, 4.93 EUR. **neura-1**, as the owner assigned. Under the rule's arithmetic the PC
     (7,571 x 4.011 = 8.4 h) is shorter and would qualify; the launch re-check states both, and the test 9 limit
     follows the machine used (13 h on neura-1, 11 h on the PC).
   - **Cloud safety:** CS1 to CS8, plus:
     - job_begin s10c_d28 600, so the hard limit is 1,200 min, the test 9 ceiling;
     - the PC watchdog is restarted with MAX_H=21 for this job (the default 14 h would end it early, F5) and set back
       to 14 afterwards;
     - the driver saves the state and a progress file after each lived day;
     - cloud_alarm watches the run log and results/s10c_d28/DONE;
     - job_fetch brings the per-day files home even on a crash.

## D23 item 10: the cloud safety block (from the draft's section 8)

- **CS1. Smoke on the PC first.**
  - The stage's code runs one job at about 1% (a few simulated s), marked "not a result", with AION2 and Unreal
    closed, at Below Normal.
  - The stage's selection or summary script runs on the smoke's outputs.
  - Any traceback stops the stage before any server is created.
- **CS2. LF scripts from a clean commit.**
  - The job refuses if stage-a0 has uncommitted changes, as run_a0c.sh does.
  - Code goes over by `git -c core.autocrlf=false archive HEAD`, with the commit written to COMMIT.
  - On the server, `grep -c $'\r'` on every .sh and .py the stage runs must be 0, and is logged.
- **CS3. jobkit trap with fetch.**
  - The job script sources /d/PP/neura-cloud/jobkit.sh and defines job_fetch, which tars the stage's results folder
    home to D:\PP\cell-place-memory\results\<stage>_cloud.
  - It calls `job_begin NAME EXPECTED_MIN`, so the hard limit is 2 x expected.
  - The EXIT trap brings results home and the server down on success, failure or interruption.
- **CS4. The server's own deadline:** job_up writes it, and server_watchdog.py kills at the limit and self-deletes 20
  min later.
- **CS5. PC watchdog:** watchdog.sh is running before job_up (10 idle min: down; MAX_H cap). D28 sets MAX_H=21.
- **CS6. cloud_alarm.sh** runs in the background on the stage's logs and DONE file.
  - ERROR, IDLE or GONE is handled at once: find the cause, fix, resume.
  - A traceback fails a counted run and is never swallowed.
- **CS7. One stage per server session.** Threads pinned (OMP, OPENBLAS, MKL, NUMEXPR and NUMBA at 1; PYTHONHASHSEED
  0). 10 jobs at most (RAM). Results go to a new folder per stage; the stage refuses if its folder already holds a
  DONE.
- **CS8. Costs logged.** Credit checked before launch. jobkit's end line (hours and EUR) is copied into TUNING_LOG
  with the stage's record.
- **For PC runs:** the D13 busy() check (AION2 and Unreal closed), Below Normal, the 70% RAM cap, and at most 7 jobs.

## D24a-rev (2026-11-01, after D24a was pasted (commit 5d75822) and before any S10c run; no recall score; A1 plays no part): CA3 to CA3 weight and connection probability decided together; supersedes D24a items 1, 3 and 4

Owner instruction (2026-11-01), verbatim: "For D24: decide CA3->CA3 weight and connection probability together, not
one at a time. Prefer the 34 C value (0.27 mV) for the weight. State the total recurrent drive per cell (in-degree x
unitary EPSP) for each option against the current one, the runaway risk, and the effect on fix 2's completion
budget. Choose on biology; A1 plays no part."

**Conversion used (SHOWN):**
- In the kernel (cpm/circuit.py, docstring of D4b and the Wmax audit's check), a presynaptic spike adds w to Ie, Ie
  decays with tau_e 5 ms, and V relaxes to v_rest + Ie - Ii with tau_pyr 20 ms.
- Unitary peak = 0.1575 x w; mean depolarisation = K x rate x w x tau_e; slope = K x w x tau_e mV per Hz of CA3 rate.
- Rates: CA3 0.5 Hz (D22 pilot 0.53; D16 0.48 and 0.52).

1. **Joint options** (w at the 34 C value 1.7 = 0.268 mV unless stated; 8,000 CA3 cells; reference = the D16-size
   circuit):

   | Option | w | p | In-degree K | Unitary EPSP (mV) | Total K x EPSP (mV) | Mean recurrent depolarisation at 0.5 Hz (mV) | Slope (mV per Hz) | x reference | Recurrent synapses |
   |---|---|---|---|---|---|---|---|---|---|
   | R, D16 size, 800 cells (reference) | 1.0 | 0.10 | 80 | 0.158 | 12.6 | 0.20 | 0.40 | 1.0 | 0.06 M |
   | A, Guzman's slice probability | 1.7 | 0.0092 | 74 | 0.268 | 19.7 | 0.31 | 0.63 | 1.6 | 0.59 M |
   | B, Kopsick's probability | 1.7 | 0.025 | 200 | 0.268 | 53.5 | 0.85 | 1.70 | 4.3 | 1.60 M |
   | E, D23 as first drafted | 1.0 | 0.10 | 800 | 0.158 | 126 | 2.00 | 4.00 | 10.0 | 6.40 M |
   | C, D24a as pasted | 1.7 | 0.10 | 800 | 0.268 | 214 | 3.40 | 6.80 | 17.0 | 6.40 M |
   | D, Kopsick's in-degree | 1.7 | 0.2355 | 1,884 | 0.268 | 504 | 8.01 | 16.0 | 40.1 | 15.07 M |

   - **Biological per-cell reference:** about 1,884 x 0.268 = 505 mV-inputs (Kopsick 2024's in-degree at Guzman's
     34 C peak). Share of it: A 4%, B 11%, E 25%, C 42%, D 100%. This is before the real EPSP's longer decay (54 ms
     against the model's 20 ms membrane), which makes every option's charge lower than biology's.
   - **What the probabilities mean:**
     - Guzman's 0.92% is a slice value and a lower bound (cut axons), not an in vivo probability.
     - Kopsick's 2.5% is the in vivo-derived probability of a 75,377-cell network. At 8,000 cells it gives 200
       inputs: matching p in a network one tenth the size cuts each cell's inputs to one tenth.
     - The quantity a neuron integrates is its in-degree times the unitary EPSP. Matching it is the biological
       target in a reduced network. p is then a consequence of network size.

2. **Runaway risk per option** (ESTIMATE; the stage-A inhibitory feedback is measured against D16's, which was
   stable):
   - **Inhibitory feedback slope.** It is the push per Hz of CA3 onto CA3i (K_in x w_in x 5 ms) times the inhibition
     per Hz of CA3i onto CA3 (K_out x 3.0 x 8 ms).
     - D16: 12.8 mV/Hz x 0.72 mV/Hz.
     - Stage A's push levels are 12.8 and 19.2 mV/Hz (x 1.0 and x 1.5).
     - So the inhibitory slope is (push ratio) x (K_out / 30) times D16's.
     - D24 as revised before this entry (K_out 30, 45, 60): 1.0 to 3.0 x D16.
   - **Which options that grid balances:**
     - Excitatory slope against D16: A 1.6 x, B 4.3 x, E 10 x, C 17 x, D 40 x.
     - With K_out at most 60, the grid keeps the excitation to inhibition slope ratio near D16's only for A and B.
       B only at its strongest levels: 4.3 / 3.0 = 1.4 x D16's ratio.
     - C and E need a new inhibition range, and D is beyond any K_out with unitary IPSPs inside Buhl 1995's range.
   - **Exact parity is not required.** D16's excitatory loop was weak (0.40 mV/Hz), so its stability had a large
     margin. That is why the revised levels below reach 12 x rather than 17 x.
   - **D5 precedent.** ca3net ran away at the same in-degree as C (K 800, p 0.1) under online STDP. S10c has per-cell
     sum conservation on set 3:
     - each cell's incoming set-3 sum is held to its start, so the mean slope (6.8 mV/Hz for C) cannot grow by
       learning;
     - only redistribution can raise it inside an assembly, by at most the cap (2 x), to about 13.6 mV/Hz on learned
       subsets.
     - D5 had no such conservation (INFERRED from the D5 plan; ca3net's rule is unbounded in sum).
   - **D14 loop checks.** L2 intact/cut measured 0.71 to 1.38 at D16 size. D25 reruns L1 to L4 at scale with the
     80-cell gate. So a loop that runs away at C is stopped and reported there, not tuned.

3. **Fix 2's completion budget** (symmetric CA3 BTSP at set 3; Li et al. 2024; A1-gap Fix 2):
   - At the set-3 cap (2 x w0), each own-ensemble synapse can add w0 above its start. Own-ensemble inputs per
     ensemble cell = ensemble size x p: 12 x 0.10 = 1.2 for the reference, 120 x p at S10c.
   - Extra drive per ensemble cell, with the ensemble at 10 Hz (ESTIMATE rate) and for a synchronous volley:

     | Option | Own-ensemble inputs | Extra mean at 10 Hz (mV) | Extra synchronous peak (mV) | x reference |
     |---|---|---|---|---|
     | R | 1.2 | 0.06 | 0.19 | 1.0 |
     | A | 1.1 | 0.09 | 0.30 | 1.6 |
     | B | 3.0 | 0.26 | 0.80 | 4.2 |
     | E | 12 | 0.60 | 1.89 | 10 |
     | C | 12 | 1.02 | 3.21 | 17 |
     | D | 28 | 2.40 | 7.57 | 40 |

   - **What each option means for Fix 2:**
     - **A and B:** inert, as at D16 size (the A1-gap search's "about 0" at 1.2 inputs).
     - **C:** about 3 mV can lift a weak ensemble cell toward threshold. It stays inside the Fix 2 shared budget, the
       in vivo 6 to 8 mV ramp for set 1 plus set 3 together.
     - **D:** alone would fill that budget.

4. **Choice: option C, w 1.7 and p 0.10 (in-degree 800). The values are D24a's; the inhibition range is new.**
   - **Biology basis:**
     - the weight is Guzman 2016's 34 C mean, physiological temperature;
     - the in-degree is the closest to the in vivo-derived 1,884 that fits D23's declared limits: 42% of the
       per-cell recurrent drive, against 11% for B and 4% for A;
     - the slice probability is corrected upward for cut axons by not using it as an in vivo value;
     - p 0.10 is ca3net's at the same size.
   - **Why not D:**
     - it adds about 8.7 M synapses (about 23 M in all against about 12 M);
     - by D22's scaling (rate rises with synapse count, INFERRED) the 48-day run would take about 17 to 20 h on
       neura-1, above D23's 13 h test 9 limit, and RSS would approach 3.0 GB;
     - its inhibition would need K_out far above any level with unitary IPSPs in Buhl's range.
     - D is rejected on the owner's declared cost limits, not on biology. It is recorded as the biological target.
   - **What is traded off:**
     - a recurrent slope 17 x D16's and a mean recurrent depolarisation of 3.4 mV (C), the D5-sized in-degree, hence
       the highest runaway risk of the affordable options;
     - in return, Fix 2 gets a completion budget that can matter (3.2 mV), and the per-cell drive is the nearest to
       biology the limits allow.
     - B would be the safe choice. It leaves recurrent drive at 11% of biology and Fix 2 inert.
   - **Not used:** A1, readability, any hit or recall number.

5. **Change to stage A's grid** (supersedes D24a item 4 and D24 item 3's p_ca3i_ca3 row):
   - **p_ca3i_ca3 levels:** 0.060, 0.120, 0.240 (K_out 60, 120, 240) at w 3.0 (0.65 mV IPSP, Buhl 1995).
     - Mean inhibition at 10 Hz of CA3i: 14.4, 28.8, 57.6 mV.
     - Inhibitory slope 2 to 12 x D16's (x 1.0 push) and 3 to 12 x (x 1.5 push).
   - **Bounds on the high end:**
     - K_out 240 lies between Kopsick 2024's perisomatic 47.7 and Kopsick 2023's 463. The model's two versions
       disagree 10-fold, so neither bound is firm.
     - Inhibitory synapses at most 0.24 x 8 M + 0.12 x 8 M = 2.88 M, against the pilot's 4.0 M, so D22's rate and
       RAM still bound the cost (SHOWN arithmetic).
   - **The four CA3 to CA3i push levels** (w 4 and 8 at K_in 320 to 960) are unchanged.
   - **Count:** 4 x 3 = 12 combinations x 2 seeds = **24 runs**, as before. Stage B (12 runs) and the confirmation
     are unchanged. Total 36 two-day runs.
   - **Second grid:**
     - over-active (all twelve): p_ca3i_ca3 0.360 with the four push levels, 8 runs (inhibitory synapses up to 3.84 M,
       still under the pilot's 4.0 M);
     - under-active (all twelve): p_ca3i_ca3 0.030 with the four push levels, 8 runs;
     - mixed failures: stop.
   - **Set-4 consequence (carried rule, reported):** eta is per synapse (0.0616 mV, D13). At K_out 240 the per-cell
     inhibitory change per day can be up to 8 x D16's. Nothing is changed for it. D24's confirmation gate (b) (set 4
     at a bound at or under 25% on day 4) and D28 item 3 test it. If it fails, the named next step is a per-cell eta
     scaled by 30 / K_out, as its own deviation.
   - **CA3i floor risk** (ESTIMATE): to cancel 10.4 mV of extra plus baseline excitation, CA3i must fire about
     10.4 / (K_out x 3 x 8 ms): 7.2, 3.6 and 1.8 Hz at K_out 60, 120 and 240. At 240 the test 7 interneuron floor
     (1 Hz) is close.

6. **Predictions** (ESTIMATE; supersede D24 item 9's stage A lines):
   - K_out 60 combinations fail on the over-active side, P about 0.6.
   - K_out 240 combinations fail on the under-active side (CA3 under 0.40 Hz) or on CA3i under 1 Hz, P about 0.5.
   - The winner has K_out 120, P about 0.5 (240: 0.25; 60: 0.25).
   - CA3i 2 to 10 Hz in passing runs.
   - P(at least one combination passes on both seeds) about 0.6.
   - P(a second grid is needed) about 0.35.
   - D25's loop checks pass with the chosen circuit, P about 0.55 (down from 0.6).

7. **Cost** (rates SHOWN from D22; unchanged by this entry because the run count and the synapse ceiling are
   unchanged):
   - PC, 7 jobs: 36 x 212 + 4 x 440 = 9,392 simulated s; 6,867 s = **114 min**, money 0.
   - neura-1, 10 jobs: 7,581 s plus 7 min = 2.22 h, 0.55 EUR.
   - **Choice (owner's rule):** PC.
   - A second grid adds 28 min on the PC, the fallback confirmation 29 min.

## D24 as revised by D24a-rev (supersedes the D24 pasted in commit 5d75822; pasted unchanged from the draft)

1. **Scope.**
   - Tuning world and days: TESTS_DECLARED section 3. World 1, lived days 1 to 4 (inside days 1 to 38).
   - Circuit seeds 101 and 102 for the grid; 101 to 104 for the confirmation.
   - Circuit: the S10c version of D21 (BTSP on set 1 at cap 3, one plateau per cell per visit window, the D21
     onset gate, set 4 from day 3), condition main.
   - No probe of recall is read and no truth label is joined to any probe.
   - Outputs go to results/s10c_retune/, marked "tuning, world 1, not a result".
2. **Literature condition:** met (audits/2026-11-01_s10c_literature_check.md). Its one out-of-range finding,
   w_ca3_ca3, is handled by D24a. Every grid level below is inside its verified range (literature check, section 7).
3. **Free values, fixed values and rule-derived values** (unitary excitatory weights held; inhibition re-balanced):

   | Value | D21 (D16 size) | S10c | Basis |
   |---|---|---|---|
   | CA3i count | 100 | **1,000, fixed** | D4b 1:8. The 1:10 option existed only to fit 13,000 cells, which D23 makes unnecessary. |
   | p_ca3_ca3i, w_ca3_ca3i | 0.20, 16 (K 160; unitary 4 mV) | **grid, 4 levels:** (0.08, 4), (0.12, 4), (0.04, 8), (0.06, 8): K 640, 960, 320, 480; unitary 1, 1, 2, 2 mV; mean push at CA3 0.5 Hz 6.4, 9.6, 6.4, 9.6 mV | Miles 1990 1 to 4 mV; ca3net in-degree 800; D4b's 6.4 mV push against the 15 mV gap, and x 1.5 |
   | p_ca3i_ca3 (w 3.0 held, = set-4 start; 0.65 mV IPSP, inside Buhl 1995's 450 +/- 238 uV) | 0.30 (K 30) | **grid, 3 levels (D24a-rev):** p 0.060 (K 60; 14.4 mV mean at 10 Hz), p 0.120 (K 120; 28.8 mV), p 0.240 (K 240; 57.6 mV) | D24a-rev items 2 and 5: inhibitory feedback slope 2 to 12 x D16's against a recurrent slope 17 x; K 240 lies between Kopsick 2024's perisomatic 47.7 and Kopsick 2023's 463; inhibition-dominated balance (Brunel 2000). |
   | Set-4 start, bounds, eta | 3.0; [0, 15]; 0.0616 | **carried** | w_ca3i_ca3 is unchanged, so D13's values apply exactly |
   | w_ca3_ca1 (also CA3 to CA1r, random) | 9.0 (K 80) | **grid stage B, 3 levels:** 0.9, 2.85, 9.0 | 0.9 is Sayer 1990's unitary reading (0.83); 9.0 is D14's convergence reading; 2.85 is the geometric middle |
   | w_ca1i_ca1 (also CA1i to CA1r), p 0.30 kept, CA1i 50 kept | 1.2 | **grid stage B, 2 levels:** 1.2, 3.6 | x 1 and x 3 of D16's mean CA1 inhibition |
   | p_ca1r_ca1i | 0.20 (21.6 inputs from CA1r) | **0.02, rule** | holds D14's CA1r input per CA1i cell, so CA1i is not taken over by the 10 x register |
   | w_ens_ca1r (in-register map kept) | 9.3 (n 12) | **0.93, rule** | D14 item 4 formula at n 120: 0.015 x 13,059 / 1.2 / 120 x 0.68 = 0.925 |
   | w_relay (CA1r to EC5, EC5 to event cells) | 7.94 | **0.794, rule** | D14 item 4: 15 / (120 x 0.1575) |
   | ECi count | 36 | **158, rule** | D14 item 3 (F2) |
   | p_eci_in_fb, w_eci_in_fb | 0.20, 16 (in-degree 57.6) | **0.0457, 16, rule** | D14 reuse with its in-degree held (0.2 x 57.6 / 252) |
   | p_eci_out, w_eci_out | 0.30, 3.0 (K 10.8) | **0.068, 3.0, rule** | in-degree held (10.8 / 158), unitary kept, as CA3i to CA3 level 1 |
   | p_ec_eci, w_ec_eci; EC to EC5 | 0.20, 2.5; 0.08, 4.5 | **carried** | per-cell input unchanged |
   | DG to CA3 | p 0.0125 (20 in, 10 out) | **p kept: 20 in, 100 out, fixed** | keeps each CA3 cell's DG input and the 1.25% of CA3 each granule cell reaches |
   | EV_ENS, p_ev_ca3, set-2 count | 12, 0.75 | **120, 0.75; about 16,200 set-2 synapses** | D23 |
   | w_ca3_ca3, p_ca3_ca3 | 1.0, 0.10 | **1.7 (D24a), 0.10 kept; set-3 cap 3.4** | Guzman 2016 at 34 C; in-degree 800 below Kopsick's 1,884 (D24a item 3) |

   - **The DG choice.** Keeping the out-degree at 10 would give each CA3 cell 2 granule inputs at about w 250. Each
     input would fire the cell alone, which is a different separation mechanism for tests 3 and 8a. The rat
     out-degree of about 11 to 18 (Amaral 1990, as cited in the plan) is NOT VERIFIED and is recorded as a known
     departure (out-degree 100).
4. **Grid** (two-day runs, lived days 1 and 2 with guard cues and day probes, 212 simulated s each, SHOWN from D16
   check d):
   - **Stage A**, the CA3 loop: 4 x 3 = 12 combinations x seeds 101 and 102 = **24 runs**. Stage B's values are held
     at the provisional w_ca3_ca1 2.85 and w_ca1i_ca1 1.2.
   - **Stage B**, the CA1 drive and inhibition: 3 x 2 = 6 combinations on stage A's winner x seeds 101 and 102 =
     **12 runs**.
   - Total: **36 two-day runs**, inside the outline's 24 to 48.
   - **Confirmation:** the stage-B winner, lived days 1 to 4, seeds 101 to 104 (4 runs). If it fails, the
     second-ranked stage-B candidate once (4 runs).
5. **Targets and their sources:**
   - **Hard filters** (all must hold on both seeds and both days; a run failing any one is out):
     - **H1. Test 7 day rates for every layer:** CA3, CA1, CA1r, EC5 and event cells 0.05 to 20 Hz; DG 0.02 to 2;
       CA3i, CA1i, DGi and ECi 1 to 60.
     - **H2. Test 7 window and silence items:** no 1 s window above 50 Hz in any excitatory layer; no layer silent
       through a visit window with its input on.
     - **H3. G1 guard cues (D6f):** no cue above 30%, per-cue mean at or above 5.0%, and at most 5 of 24 cues under
       5% on a day. 5 is the most D13b saw on a day-2: seed 103, cues 0, 1, 15, 16, 19. The background rule applies.
     - **H4. G2 seizure items:** at most 80 CA3 cells (1%) above 100 Hz in any 300 ms guard read; CA3i at or under
       60 Hz.
     - **H5. Weights:** in [0, cap], at most 20% at cap per set.
     - **H6.** No harness fault and no traceback.
   - **Score for stage A** (lower is better; mean over two seeds and two days):
     S_A = |CA3 - 0.50 Hz| / 0.10 + |CA3i - 9.5 Hz| / 2.5 + |cue mean - 7.5%| / 1.0.
     - Sources: D13 item 7's bands, CA3 0.40 to 0.60 Hz and CA3i 7 to 12 Hz; D16 measured day 1 and 2 (CA3 0.48 and
       0.52, CA3i 9.0 and 10.9); D13's cue means (day 2 6.68 to 7.07%, 48-day day 38 mean 7.49%).
   - **Score for stage B:** S_B = S_A + |CA1 - 0.55 Hz| / 0.15 + |CA1i - 12.9 Hz| / 2.5.
     - Source: D16 check d (CA1 0.50 and 0.57, CA1i 12.4 and 13.4; SHOWN).
     - Reported, not scored: the route specificity margin, 112 / (12 x w_ca3_ca1).
   - **Reported only:** ensemble/other ratio, per-cell r0 distribution, cells silent in every bin, the wall rate per
     simulated s of every run.
   - **Not targetable here (the cap-3 gain basis):**
     - the set-1 gain (8.1 mV per unit W) is unchanged by construction;
     - the rate gain is measured in D27 only.
6. **Selection rule** (declared before any run; mechanical; scripted in a0/s10c.py and dry-run on the PC):
   - **Stage A.** Among the combinations passing H1 to H6 on both seeds, the lowest S_A wins. A tie within 0.10 goes
     to the one with fewer synapses.
   - **Stage B.** The same with S_B. Stage A's hard filters must still hold in stage B's runs.
   - **Confirmation** (D13b's smoke gate, on all four seeds; the per-cue values are reported in full):
     - (a) test 7 rates on days 3 and 4;
     - (b) day-4 CA3i at or under 60 Hz, and set-4 weights at 0 or at 15 mV at or under 25%;
     - (c) day-4 per-cue mean at or above day 2's.
   - **Never used:** A1, any hit, any D10, D15 or D21 recall number, and any truth label.
7. **Frozen parameter file and hash procedure:**
   1. **New files only:**
      - cpm/circuit_s10c.py: S10cCircuit subclassing D21Circuit. Sizes are read from the parameter fields n_ca3,
        n_ca3i, ev_ens, reg and n_eci. The chunked _connect of D22 item 1 is part of the class. Nothing else changes.
      - a0/s10c.py: grid, selection, confirmation; the runner on D21's.
      - a0/params_s10c_base.json: params_d21 plus the size fields plus the carried and rule-derived values of
        item 3.
      - D21's files are not edited.
   2. **Build check before any grid run** (PC, free, about 2 min; gated):
      - S10cCircuit with the size fields at D16 sizes (800, 100, 12, 12, 36) and params_d21's values must equal
        D21Circuit: seed 101, lived day 1, arm B, same state hash, V hash and spike count. Both run in the same
        check.
      - A fail stops D24 until the code is fixed behaviour-identically.
   3. **Candidate files:** each combination is a0/s10c_grid/<id>.json (base plus its values), with its sha256 logged
      at launch.
   4. **Freeze:**
      - a0/params_s10c.json is the winning candidate, byte-identical (sha256 equal to the logged one);
      - it is committed with the full selection table in TUNING_LOG;
      - version V_S10c = D11's method over D21's version files plus cpm/circuit_s10c.py, a0/s10c.py and
        params_s10c.json, recorded before D25.
      - Every later run file carries params_sha256, V, the sizes and n_cells, and every runner refuses a mismatch.
8. **Stop rule and second grid:**
   - **Stage A.** If no combination passes on both seeds:
     - All twelve fail on the over-active side (CA3 above 0.60 Hz, or H2 or H4 failing): one second grid of 4
       combinations x 2 seeds = 8 runs, p_ca3i_ca3 0.360 with the four push levels (D24a-rev item 5).
     - All twelve fail on the under-active side (CA3 under 0.40 Hz, H3's mean under 5%, or CA3i under 1 Hz): 8
       runs, p_ca3i_ca3 0.030 with the four push levels.
     - Mixed failures: stop and report.
   - **Stage B.**
     - All six fail by CA1 over-activity: 8 runs, w_ca1i_ca1 7.2 and 10.8 crossed with w_ca3_ca1 2.85 and 9.0.
     - All fail by under-activity, or failures are mixed: stop. 0.9 is the unitary floor; going lower is not
       biology.
   - At most one second grid per stage.
   - **Confirmation.** If both ranked candidates fail, stop.
   - **On any stop:** D25 to D28 are not run. A carried value is never changed in a grid; changing one is a new
     deviation.
9. **Predictions** (ESTIMATE, written before any run):
   - **Stage A:**
     - as D24a-rev item 6: K_out 60 over-active (P about 0.6); K_out 240 under-active or CA3i under 1 Hz (P about
       0.5); winner K_out 120 (P about 0.5); CA3i 2 to 10 Hz in passing runs; P(at least one passes on both seeds)
       about 0.6;
   - **Stage B:**
     - w 9.0 fails H1 or H2 (CA1 above 20 Hz or a 1 s window above 50 Hz) at both CA1i levels, P about 0.7;
     - w 0.9 passes test 7 with CA1 0.15 to 0.40 Hz (the pilot had 0.19) but scores poorly;
     - the winner is w 2.85 (P about 0.6), with a specificity margin of about 3.3 (SHOWN arithmetic).
   - **Confirmation:** passes on all four seeds, P about 0.6.
   - **Selected circuit's day-2 rates:** CA1r 0.5 to 2 Hz, EC5 0.1 to 0.7 Hz, ECi 5 to 25 Hz.
   - **Wall rate on neura-1:** 3.5 to 5.1 s per simulated s (fewer inhibitory synapses than the pilot).
   - P(a second grid is needed) about 0.35.
10. **Cost** (rates SHOWN, D22; schedule ESTIMATE):
    - **Simulated s:** 36 x 212 + 4 x 440 = 9,392.
    - **PC, 7 jobs:**
      - stage A: 4 waves x 212 x 4.011 = 3,401 s;
      - stage B: 2 waves = 1,701 s;
      - confirmation: 1 wave x 440 x 4.011 = 1,765 s;
      - total 6,867 s = **114 min**.
      - A second grid adds 2 waves (1,701 s, 28 min) and the fallback confirmation 1,765 s (29 min).
    - **neura-1, 10 jobs (for the launch re-check):**
      - stage A: 3 waves x 212 x 5.054 = 3,214 s; stage B 2,143 s; confirmation 2,224 s;
      - total 7,581 s = 126 min, plus 7 min = 2.22 h, 0.55 EUR.
    - **Choice (owner's rule):** the PC is 19 min faster than neura-1, so **PC**, other programs closed, money 0.
    - **PC rules:** the D13 busy() check (AION2 and Unreal closed), Below Normal, 7 jobs, the 70% RAM cap, a 1% dry
      run of one job and the selection script first, any traceback stops the stage. The selection runs on the PC.
      The frozen file is committed only after the neuro-auditor reviews the selection table.
    - If the launch re-check moves it to neura-1: CS1 to CS8, job_begin s10c_retune 140 (limit 280 min; worst case
      with second grid and fallback about 190 min), cloud_alarm on results/s10c_retune/*.log with DONE, job_fetch to
      D:\PP\cell-place-memory\results\s10c_retune_cloud.

## D24b (2026-11-01, after the 1% dry run and before any counted grid run; a cost-only stop that cannot change any selection): stop a grid or confirmation run at its first certain H2 failure

Why: the 1% dry run of A01 (seed 101) ran away (day-1 CA3 212 Hz, CA3i 393 Hz, CA1 217 Hz; H1, H2, H3 failed) and
took 525 s for 4.1 simulated s, because a runaway network costs about 50 times more per step (bare kernel 0.3 ms per
step, SHOWN). At full scale a runaway candidate would run for hours only to fail a filter it has already failed.
Rule: after every run() call that produces at least one whole 1 s window, if any excitatory layer's highest 1 s window
rate (max1s: DG, CA3, CA1, event cells, CA1r, EC5) exceeds G.MAX_1S_HZ (50 Hz), the run stops and is recorded as
"stopped_H2" with the layer, the rate, the day and the simulated time reached. That window already fails H2 of D24
item 5, so the candidate fails on that seed whatever follows; the stop only saves time. Nothing else changes: no
filter, score, selection rule or second-grid rule moves, and stopped runs count as failing on the over-active side
for D24 item 8 when their failing layer is CA3 or CA1 (or H2), as the declared rule already reads.

## D27r (2026-11-01, before any code or run of it; report-only; licenses nothing under D11; no recall score; not D27): a D21-style one-day learning test on the unfrozen S10c candidate A08 + B01

### 1. Status

1. **Report-only.** D27r licenses nothing under D11, gates no later step, and gives no recall score. A lived pairing
   is "detected" or "not detected", never recalled. No D27r number enters a Stage A table, a selection, a tuning
   choice or a D28 trigger.
2. **Not D27.** D27 stays as declared, conditional on a frozen V_S10c that passed D24's confirmation, D25 and D26.
   D27r neither replaces it nor counts toward it. If a V_S10c is later frozen, D27 runs in full on it; no D27r run
   file is reused.
3. **The circuit is an unfrozen candidate that failed D24's confirmation gate.** a0/s10c_grid/B01.json: stage A's
   winner A08 (p_ca3_ca3i 0.04, w_ca3_ca3i 8.0, K 320; p_ca3i_ca3 0.12, K 120; SHOWN, A08.json) plus stage B's values
   w_ca3_ca1 0.9 and w_ca1i_ca1 1.2. It passed H1 to H6 on days 1 and 2 (stage B, seeds 101 and 102). It failed
   confirmation gate (c), day-4 per-cue mean at or above day 2's, on all four seeds (day 2 about 8.1%, day 3 about
   7.1%, day 4 about 7.5%; caller's figures, server files).
4. **Why a day-1 learn and a day-2 06:00 read is still informative.**
   - Set 4 (CA3i to CA3) has gain 0 on days 1 and 2 by D13's rule (istdp_from_day 3; istdp_sleep_gain 0; SHOWN,
     A08.json). Its set point is still being measured over days 1 and 2 (istdp_r0_days 2). The read at day 2, 06:00
     comes before any set-4 update, so set 4 is exactly at its start value, 3.0 mV, at the read. This is a gated
     check (item 3).
   - Gate (c) failed on days 3 and 4, the first days set 4 acts. If the failure comes from set 4, it cannot act
     before the read.
   - The state D27r reads is the state the grid accepted: B01 passed every hard filter on days 1 and 2 on both grid
     seeds, and its day-2 cue mean (about 8.1%) is inside D24's target band.
   - **Limit of this argument.** It holds only if the drop on days 3 and 4 is set 4's doing. Set-3 and set-1 pair
     STDP, BTSP and the forgetting decay also act on days 1 and 2. If the cause sits partly in them, part of the
     failure mode is already present at the read. That cause is what the owner's read-only item (1), D13's
     per-day cue means at 800 cells, starts to answer. D27r states this limit in every summary.
5. **What the failed gate still means for D27r.**
   - None of D24 item 7's frozen-file steps happen: no a0/params_s10c.json, no V_S10c, no selection-table commit as
     a freeze. D24 item 8 stands: no new grid, and D25, D26, D27 and D28 are not run.
   - D27r runs on its own candidate version V_cand (item 2.8). Its run files carry the label "unfrozen candidate,
     failed D24 gate (c); not V_S10c".
   - No D10 record exists for V_cand, so the event-group readout is not shown alive at S10c (D11 item 1). D26's hold
     rule (A2, A3) has no counterpart here. Item 3's G2 liveness, L0, control and cross reads are the only guards
     against a readout that is on everywhere.

### 2. What runs

1. **Rule and arms (D21 unchanged).**
   - Arm B: BTSP on set 1 at cap 3, one plateau per cell per visit window, set-1 pair STDP off on a cell from its
     plateau onset to the end of that visit window (the D21 onset gate). Parameters: B01.json as is.
   - Arm T: the twin, BTSP inert, built exactly as D21's T: B01 plus btsp_wmax 2.0 and d20_trig_off true, so set 1
     keeps D16's 2 x w0 cap and no plateau fires (the D21 gate then never opens).
   - Departures (a) cap 3 x w0 and (b) the deterministic event-driven plateau trigger carry, labelled as departures.
2. **World, seeds and pairs.**
   - World 1, circuit seeds 101 to 105, plasticity on, condition main. Seeds 101 to 104 were confirmation seeds and
     101 and 102 grid seeds. No probe was read there, but all five are previously seen in D18 and D21.
   - Day-1 pair list a0/d18_day1_pairs.json unchanged (P 6 with G 7, P 8 with G 5, P 19 with G 2; SHOWN).
   - **Pair rule (F1, as D27 item 1(i)), written so it reduces to D18's rule at 12 cells:** two ensembles count as
     disjoint if they share at most floor(0.05 x EV_ENS) cells: 6 at 120, 0 at 12. The rule applies to a new
     round's ens(G) against every earlier round's ens(G), and to G' against ens(G). The shared count is reported
     per round. (SHOWN: ensembles are independent draws of 120 of 8,000 cells, mean overlap 120 x 120 / 8,000 = 1.8
     cells. Under D18's strict rule only about e^-1.8 = 0.17 of pairs would be disjoint; under F1, P(more than 6
     shared) is about 0.004, Poisson at 1.8.)
3. **Timeline (D18 items 1 to 3 and D21's runner, unchanged).** Lived day 1 with sleep, guard cues and day probes;
   advance to day 2, 06:00 (READ_T); the read level; the gates; the freeze; then D15's battery. In both arms:
   learned state; arm B adds L0 (sets 1 to 3 reset to w0), map probes and extras.
4. **The battery (D15's, through D18's battery_d18).**
   - Per round, 10 P cues and 10 P' cues; 10 loop-cut P cues (set 2 of G disabled), in the learned state only.
   - The state's own 100 baseline cues and the G2 cue set per state.
   - B only: N_MAP 3 map probes of P and P', and 10 cues of each extra place (P's similar partner and the place
     visited just before P).
   - Hit rule: event group G's rate above its 99th percentile of the state's baseline (G.thresholds, unchanged).
5. **Read level by drive inversion (D18Runner.read_level, unchanged).** The D15 plant level whose mean set-1 drive
   onto ens(G) at P equals the lived drive (bisection, 60 steps, D15 cap 2 x w0). The computation is per synapse and
   per cell and so size-free. The level is reported as a number in w0 units. No planted curve exists at S10c (no
   D26), so the level is not turned into an expected hit inside the record.
6. **Primary outcome (unchanged).** B against T on the same seed, round and cue index, one-sided exact McNemar. c = B
   hit and T miss, b = the reverse, p = P(X >= c) for X ~ Binomial(b + c, 0.5). "Detected above the twin" if
   p < 0.05, else "not detected above the twin". Only rounds whose learned states in B and T and B's L0 pass G2 count
   (D18's counting rule).
7. **Reported beside the primary.** A1 by PC.rule (mean hit at least 0.80 and at least 4 of 5 seeds) as the
   readability bar only; control false reads, cross reads both ways, L0 and loop-cut reads; extras (similar
   partner, route-previous place); twin hit.
8. **Code and version.**
   - **New files only:** a0/d27r.py. Its runner is D27rRunner(D21.D21Runner) with S10cRunner's slice re-derivation
     (self._ca3 and self._pm from the S10c circuit; the D24 "runner slice fix") and D24b's runaway stop on day 1.
     RT.RouteCircuit = S10cCircuit. No frozen or D21 file is edited.
   - **Parameter file:** a0/s10c_grid/B01.json, created on the PC by `python -m a0.s10c make-grid --stage B
     --winner-a A08`. Its sha256 must equal the value in the server's sha256_stage_B.json (gated, item 3.1).
   - **V_cand:** D11's method over D21's VERSION_FILES plus cpm/circuit_s10c.py, a0/s10c.py and a0/d27r.py, and the
     sha256 of B01.json. Every run file carries V_cand, and evaluate refuses a mismatch.
9. **Places where D18 and D21 code assumes 12, or the D16 size, and how each is handled.**

   | Place | What it assumes | Handling in D27r |
   |---|---|---|
   | a0/reach_check.py analyse_seed lines 199 and 200: ca1r_counts and ec5_counts sliced g*12:(g+1)*12 | registers of 12 per group | Not called by D21's evaluate (it uses D18.row_for), so it does not touch D27r's primary. D27r reports CA1r(G) and EC5(G) spikes at read through its own helper, which slices g*REG:(g+1)*REG with REG read from the run file's sizes. It also asserts that these indices equal the targets of ens(G)'s in-register map in the circuit, so a non-contiguous layout faults instead of misreading. At REG 12 the helper equals the old slice. |
   | a0/route.py lines 243 and 244 (D14 check (c) cells(g)): the same g*12 slices | registers of 12 | Used only by the turn-on co-measure (item 3.4). That code takes REG from the circuit, with the same assertion. |
   | D18.choose_rounds: ens(G) disjoint from earlier rounds' ens(G) and from ens(G') | near-disjoint 12-cell ensembles | F1, item 2.2, with the limit floor(0.05 x EV_ENS), 0 at 12 cells. |
   | a0/positive_control.py line 198: hits = np.zeros(800) for map assemblies | 800 CA3 cells | Not reached by battery_d18; D27r's map probes are stored, not reduced. Any assembly reduction in D27r sizes its array from the CA3 slice. |
   | guards: G2's "1%" item (SEIZ_GT100_MAX 0.01), A0B per-cue band (comment "24 of 800") | fractions | Size-free: 1% is 80 cells at 8,000 automatically. No change. |
   | D11.liveness: at least 6 readings above threshold | counts of group readings, not cells | Size-free. No change. |
   | D18Runner.read_level, PC.syn_mask, RC.plant_level | per-synapse, per-cell | Size-free. No change. |
   | D20 recording (tc 100 ms bins by class, sc 10 ms counts by group, rate100), D21Runner._visit (n_ca3i from the slice) | read from slices | Size-free. np.isin over about 14.6 M synapses per event window adds about 1 to 2 s wall per window (ESTIMATE). |
   | D21's C1 (T bit for bit against D18's twin) | a D16-size reference | No reference at S10c. Replaced by the two identity checks of item 3.1 (D16-size harness identity; T against the BTSP-off path at S10c). |
   | route.py lived L4: whole-CA3 count of cells above 100 Hz per event window | none, but no per-ensemble count | D27r adds the count inside each event ensemble and the maximum over ensembles, per lived event window (owner's L4 addition). |
   | Runner slices cached by the parent constructors at the frozen module sizes | the base circuits are built at 800 cells | S10cRunner's re-derivation of _ca3 and _pm is carried into D27rRunner; the state hash then covers the S10c arrays. |
   | Per-probe state hash and snapshot or restore | cheap at D16 size | Unchanged in form; its cost at S10c is unmeasured (item 5). |

### 3. Named checks, and which are gated

**3.1 Harness checks (gated).** A failure is a harness fault: stop, fix behaviour-identically, rerun. Nothing is read.

1. B01.json's sha256 on the PC equals the server's logged value; the version refuses eci_to_event other than false.
2. C0 text identities (D21 against D20, D20 against D18) and D21's single-cell check (D21 item 3, about 4 s), first.
3. **Harness identity at D16 sizes:** a0/d27r.py with params_d21 at D16 sizes and the F1 limit at 0, seed 101, arms
   B and T, reproduces the committed D21 run files w1_s101_B.json and w1_s101_T.json: every probe, level, window
   record and day-1 rate equal.
4. **Day-1 identity with the tuned runs:** arm B's day-1 rates and G1 per-cue values on seeds 101 to 104 equal the
   day-1 values of the confirmation runs of B01 (same circuit, same world, same day-1 path; the recording kernel is
   text-identical by C0). This holds only if the confirmation summaries are at hand at evaluation. If they are not,
   it is reported as not evaluated, not passed.
5. **T against the BTSP-off path at S10c (D25 check (e) analogue):** seed 101, lived day 1 state hash of arm T equals
   that of S10cCircuit with btsp false at the same B01 parameters.
6. State hashes around every probe; C3 accounting to 1e-9; BTSP 0 outside set 1 and on non-plateau cells; set-1
   LTP and LTD into ens(G) exactly 0 in every 100 ms bin after the last onset bin.

**3.2 Run gates (gated).** A failure fails the run and is reported. There are no rescue seeds, and nothing is tuned.

| Check | Where | Threshold |
|---|---|---|
| ECi day rate | day 1, both arms | at or under 60 Hz |
| CA3i day rate | day 1, both arms | at or under 60 Hz |
| Loop gain, intact over cut ens(G) spikes at P | per round, both arms | at or under 2.0 |
| L4 | every lived event window of day 1, both arms | at most 80 CA3 cells above 100 Hz averaged over the window; reported per window: every such cell, the count inside each event ensemble and the maximum over ensembles |
| Runaway (D24b form, test 7 H2) | day 1 | no 1 s window above 50 Hz in DG, CA3, CA1, event cells, CA1r or EC5; the first one stops the job as "stopped_H2" |
| Set 4 at the freeze | both arms | every set-4 weight exactly 3.0 mV |
| Set-1 cap | both arms | no set-1 weight above the arm's cap (3 x w0 in B, 2 x w0 in T) |
| Run-file fields | every file | V_cand, params_sha256, candidate id "B01", the label of item 1.5, eci_to_event false, n_dropped_eci_to_event, sizes, n_cells, d21_gate, arm, time_scale |

L4 is gated here, although D27 left it to D25, because no D25 has run at this candidate. The day-1 loop and
seizure items are the only route-at-scale safety checks D27r has.

**3.3 Reported only (not gated).**
- ECi: day rate; per lived event window (the open D16 property); at read over detected P cues only (max, mean,
  count above 60 Hz). Every summary carries ECi at read.
- CA3i in window, 50 ms before onset (D21's fixed form) and at read.
- Plateau counts per cell per visit (ensemble and non-ensemble; a shared cell counts as ensemble).
- EC(P) W at window end before and after scaling, BTSP and pair-STDP net; the read level.
- The rate gain, B minus T in-window ensemble rate over the W difference in mV, against 2.0 to 3.1 Hz/mV (D27
  item 4). Outside it, the record says "cap 3 is not gain-matched at this candidate".
- CA1r(G) and EC5(G) spikes at read (item 2.9 helper); ensemble rate in the D3 slot after each lived event window,
  B and T (a stand-in, not D16's amended lived after-discharge form, which needs a route-off twin).
- Shared cell counts per round; G1 on day 1 against the confirmation runs' day 1.

**3.4 Turn-on co-measure (reported, not gated).** The job for seed 101, arm T, after its battery and with the state
restored to the frozen read state (hash checked), runs D25 check (c)'s probe set. Drive 0, 3, 5, 7.5, 9, 11 and
15 Hz per ensemble cell; 2 place cues per group; loop cut and intact. It reports c1 (hit at 0 drive), c2 (the
realized loop-cut rate per cell where the hit first reaches 0.80, against the 3.3 to 15 Hz band), c3, L1, L2 and
the probe after-discharge form. No result of it stops, gates or rescues anything. It only tells which row of
item 4's hit table applies.

### 4. Predictions (ESTIMATE, written before any run; each scored MATCHED or MISSED)

| Measure | Prediction | Basis |
|---|---|---|
| EC(P) W at window end, before scaling | 1.96 to 2.08 x w0 | D21 matched; the per-cell rule, the per-cell EC drive and the per-cell trigger (about 15 set-2 inputs) are unchanged |
| After scaling | 1.87 to 1.99 | D21 |
| Read level | 1.80 to 1.92 | D21 measured 1.83 to 1.91. Widened because sleep replay runs with CA3 recurrence at w 1.7 x 800 inputs, which may move set 1 by pair STDP in sleep (sleep_plast 0.5) |
| Ensemble plateaus per window | 0.95 to 1.0 of ensemble cells; non-ensemble 0 | D18, D21 |
| Rounds kept | 3 on at least 4 of 5 seeds; shared cells 0 to 4 per round | F1, mean overlap 1.8 |
| Primary, detected above the twin | P about 0.9 | D21 87 against 0; averaging over 120 cells leaves fewer rounds dominated by near-silent cells |
| B hit, mean, if the co-measured turn-on is 9.8 to 14.6 Hz per cell | 0.66 to 0.98, central 0.85 | A1-gap Fix 1 table, f 0.75 to 1.0 |
| B hit, turn-on above 14.6 Hz | 0.40 to 0.75 | the read sits lower on the curve |
| B hit, turn-on below 9.8 Hz | 0.75 to 1.00 | |
| B hit, unconditional | 0.40 to 0.98, central about 0.80 | P(turn-on 9.8 to 14.6) about 0.55, above about 0.25, below about 0.2. Why the central row is favoured: at w_ca3_ca1 0.9 the per-CA1r-cell route drive equals D16's, register 120 x 0.93 = 112 and random ensemble 12 x 0.9 = 10.8 against D16's 12 x 9.3 = 112 and 1.2 x 9.0 = 10.8 (SHOWN arithmetic), so D25's "turn-on falls" reasoning (made for w 2.85) does not apply, and D16's 12.2 Hz is the anchor |
| P(A1 holds) | about 0.45 unconditional; about 0.5 in the central row | Fix 1 assumes L50 1.71 and the planted curve's shape carry to S10c; untested (no D26) |
| Twin hit | 0.00 to 0.10 | D21 0 of 150 |
| Control false, cross both ways, L0 | pooled at most 0.05; at most 0.10 on any seed | D21 at most 1 of 10 per round; raised slightly because ens(G) and ens(G') may share up to 6 cells |
| Similar-partner read for G | 15 to 60 of 100, central about 35 | D21 31 at hit 0.58, D18 72 at 0.97. Averaging sharpens the threshold both ways, so it may rise with the hit or fall if the partner's drive sits below L50 |
| ECi at read over detected cues | all at or under 60 Hz, P about 0.75 | D21 max 50.6 Hz; ECi resized to 158 cells by rule, untested at read |
| ECi in event windows | 60 to 130 Hz in both arms | D21 79 to 124, twin 77 to 93; in-degree held |
| CA3i in window | 10 to 25 Hz | D21 14.9 to 19.1; A08's push differs from D16's |
| Loop gain | 1.0 to 1.5; gate holds, P about 0.85 | D16 to D21; recurrent mean 17 x D16's |
| L4 | at most 30 cells above 100 Hz in any window; most of them inside the active ensemble; gate holds, P about 0.85 | D21 ensemble mean 39 to 43 Hz over the 5 s window (SHOWN, seeds 101 and 103, P 8), per-cell spread by fan-in; at 120 cells the high-fan-in tail is 10 x larger in count, not in rate |
| Rate gain B minus T | inside 2.0 to 3.1 Hz/mV, P about 0.6 | D27 |
| Harness identity at D16 sizes passes on the first try | P about 0.8 | new runner composition |
| All run gates pass on all 5 seeds | P about 0.7 | |

**What is uncertain because no D25 route check has run at scale.** The route at 120 registers per group is untested
at scale in four ways: the turn-on (c2), the loop (L1 to L3), the after-discharge (probe and lived forms), and test 7
inside the new groups (the EC5 floor). D27r's gates catch a loop or seizure fault in the lived day (L4, loop gain,
the runaway stop) and a readout that is on everywhere (G2, twin, L0, control). They do not catch a slow
after-discharge in the read, a turn-on outside the band, or an EC5 register at its floor. So the hit, A1 and
similar-partner rows rest on an untested route, and the co-measure (3.4) is what makes them interpretable.

**Should a D25-style turn-on check run first, as a gate? No.**
- The primary is a paired B against twin contrast on the same route. A turn-on outside the band changes how high B's
  hit can go, not whether B against T is a fair contrast.
- The failures that would make the contrast unfair (global activation, a read without CA3 drive) are already
  caught in the read state by G2, the twin, L0 and the control reads.
- A gate on an unfrozen candidate would protect no licence, because D27r licenses nothing.
- Run first, it costs 1,163 s = 19.4 min serial on a one-job PC (96.2 x 4.011 + 460 x 1.69 = 386 + 777, SHOWN
  rates). Run inside the T seed-101 job as in 3.4, it costs 777 s on that job and nothing on the makespan (item 5).
- **Exception.** If the owner wants D27r's hit rows scored as a test of Fix 1, not only reported, the turn-on must
  be known before the hits are read. The co-measure gives that without delaying the run.

### 5. Cost and where

**Per job** (sim s SHOWN from D21 run files: B 344.7, T 222.2, of which day 1 is 96.2 plastic; rates SHOWN, D22: 4.011
plastic, 1.69 off, wall s per simulated s on the PC; 2.17 GB per job):
- B: 96.2 x 4.011 + (344.7 - 96.2) x 1.69 = 385.9 + 420.0 = **806 s**.
- T: 96.2 x 4.011 + (222.2 - 96.2) x 1.69 = 385.9 + 212.9 = **599 s**. D27 item 7 lists 469 s for T. The
  arithmetic above gives 599 s, and D27r uses 599.
- T seed 101 with the co-measure: 599 + 460 x 1.69 = 599 + 777 = **1,376 s**.
- T against the BTSP-off path (3.1.5), day 1 only: 96.2 x 4.011 = **386 s**.
- Harness identity at D16 sizes (3.1.3): 239 s (B) and 154 s (T) wall, SHOWN from D21's files, about 0.25 GB each,
  so they fit beside one S10c job.
- Unmeasured overhead (ESTIMATE): per-probe hashing and snapshots at about 14.6 M synapses. B has 977 hash checks
  and T 486 (SHOWN, D21 seed 101). At about 0.1 to 0.2 s each, that adds up to about 200 s to B and 100 s to T. Upper
  values: B about 1,000 s, T about 700 s. The grid runs' measured wall per sim s for B01 replaces 4.011 at launch.

**PC, one S10c job at a time (current RAM):**
- Checks: about 4 min (D16-size identity beside the first S10c job; single-cell check; 1% dry runs of B and T).
- 5 x 806 + 4 x 599 + 1,376 + 386 = 4,030 + 2,396 + 1,376 + 386 = 8,188 s = **136 min**, about 2.3 h. With the
  upper overhead: 5 x 1,000 + 4 x 700 + 1,577 + 386 = 9,763 s = 163 min.

**PC, 7 slots (other programs closed, if the 70% RAM cap allows 7 x 2.2 GB):**
- Slots 1 to 5: B (806); then the BTSP-off check on slot 2 (806 + 386 = 1,192) and T seed 105 on slot 1 (806 + 599
  = 1,405).
- Slot 6: T seed 101 with the co-measure (1,376). Slot 7: T, T (1,198).
- Makespan **1,405 s = 23.4 min**, plus about 4 min of checks: about 28 min.

**neura-1, 10 jobs at x1.26:**
- The longest job is T seed 101 with the co-measure: 1,376 x 1.26 = 1,734 s. The BTSP-off check after a T: (599 +
  386) x 1.26 = 1,241 s.
- 1,734 + 420 setup = 2,154 s = 35.9 min = 0.60 h x 0.2452 EUR/h = **0.15 EUR**.
- Without the co-measure: 1,241 + 420 = 1,661 s = 27.7 min = 0.46 h, **0.11 EUR**.
- Inside the owner's cloud budget (up to 10 USD, about 9 EUR, total).

**Choice by the owner's rule (PC unless the cloud saves at least 20 min):**
- At the current one-job PC, the cloud saves 136 - 36 = 100 min: **neura-1**, under CS1 to CS8.
  - CS1's smoke and the harness checks 3.1.1 to 3.1.3 run on the PC first (free).
  - job_begin s10c_d27r 40 (limit 80 min). cloud_alarm on results/s10c_d27r/*.log, DONE at
    results/s10c_d27r/<V_cand>/DONE, job_fetch to D:\PP\cell-place-memory\results\s10c_d27r_cloud.
  - The folder refuses if it already holds a DONE.
- If the owner closes other programs and 7 slots fit: PC (28 min against 36 min), money 0, under the PC rules
  (busy() check, Below Normal, the 70% RAM cap, at most 7 jobs).
- The one-line estimate is re-checked at launch with B01's measured grid rate.

### 6. What D27r can and cannot claim

**Can claim (report-only, on V_cand, world 1, seeds 101 to 105, set 4 inactive by rule, departures (a) and (b)):**
- Whether one lived day of BTSP at cap 3 with the D21 gate leaves a pairing detected above the twin at the fresh
  day-2 06:00 read, at 120-cell ensembles and 120-cell registers.
- How far the per-cell rule's weight and read level carry to S10c size.
- Whether the hit moves toward Fix 1's prediction, as a reported number beside A1, which is a readability bar only.
- ECi and CA3i, loop gain, L4 and plateau counts at this size in a lived day.
- Through the co-measure: one reported turn-on point of the route at scale on one seed.

**Cannot claim:**
- Recall, or any licence under D11. No D10 exists for V_cand.
- Anything about V_S10c, D27 or D28's trigger.
- That the candidate is stable: it failed gate (c), and D27r reads before the days that failed.
- Aged reads, erosion, days 3 and later, other worlds or fresh seeds.
- That the route passes D25: the co-measure is one seed and one state, and the lived after-discharge form is not
  measured.
- That a later fix keeps the result. It carries only if the fix leaves every rule acting on days 1 and 2 unchanged,
  checkable as B and T bit-identical up to the read. A fix that changes anything acting before day 3 (inhibitory
  weights, set 3, sizes) voids the carry-over.

---

D27r owner decision (2026-11-01), verbatim: "Option 3: run D27r now (PC if 7 jobs fit, otherwise neura-1 under the safety set), seed 105 reported separately. In parallel, the auditor reviews the D24 stop and proposes at most two fix options, judged on biology, with the set-point window (frozen from higher day-1/2 activity at S10c) examined first, then the relative speed of excitation vs inhibition. No new grid until I approve. Also confirm the GitHub repo is private."

D27r builder's amendment (2026-11-01, before any D27r code or run): the turn-on co-measure of item 3.4 is not run. It is reported-only and gates nothing, and its probe code (a0/route.py turn_on, cells(g) slicing g*12) lives in a version file that D27r must not edit; a copy adapted to REG would be new untested code for a report-only extra. The hit table of item 4 is therefore read without its row selector, and the record says so. Seed 105 is reported separately (owner): every pooled number is given with and without it.

## D29 (2026-11-01, before any code or run of it; diagnostics only; no circuit, gate or selection changes; no recall score): the two diagnostics of the D24 stop review before O1

Basis: audits/2026-11-01_d24_stop_review.md (O1 section, optional additions (i) and (ii)). Owner decision
(2026-11-01), verbatim: "Before O1: run diagnostic (ii) on the PC (one S10c seed, days 1 to 3, the two halves of each set-4 update logged) and twin (i) at S10c (set 4 off on days 3 and 4, 4 seeds, neura-1 under the safety set). Report whether coincidences carry the offset, and whether excitation alone keeps the day-4 cue mean below day 2. Then the auditor confirms or revises O1 before any declaration."

1. Diagnostic (ii), PC: candidate B01 (a0/s10c_grid/B01.json, sha256 139aab39...), circuit seed 101, lived days 1 to
   3 (guard cues and day probes as run_lived), the current D13 rule. A recording copy of _kernel_d21
   (a0/diag_set4.py; _kernel_d21 plus lines tagged "# D29 rec" that write only to new per-post-cell arrays; a text
   check against _kernel_d21 is gated) accumulates per CA3 cell and per day: Y = sum of eta x y_post at CA3i spikes
   (the coincidence half at interneuron spikes), Al = sum of -eta x alpha at CA3i spikes (the rate half), X = sum of
   eta x x_pre at CA3 spikes (the coincidence half at pyramidal spikes), and the realised changes after clipping.
   Identity check (gated): days 1 to 3 day rates equal the B01 confirmation run's for seed 101
   (results/s10c_retune/cloud/B01_s101_d4_summary.json). Reported per day, per cell group (ensemble, non-ensemble,
   r0 tertiles): Y, Al, X, the net per synapse (mV per day), the coincidence share (Y + X) / (Y + X + |Al|), r0 and
   the waking rate. Prediction (ESTIMATE, from the review): on day 3 the high-r0 non-ensemble cells have a positive
   net per synapse of about +0.4 mV per day, with Y + X larger than |Al| although their rate is under r0
   (coincidences carry the offset); P about 0.75.
2. Twin (i), neura-1 after D27r: B01 with istdp_from_day 99 (set 4 never active; a0/s10c_grid/B01S4OFF.json, the
   only change), circuit seeds 101 to 104, lived days 1 to 4, the confirmation harness (a0/s10c.py run --confirm).
   Identity check: days 1 and 2 equal the B01 confirmation runs (set 4 is inactive there in both). Reported: the
   cue mean per day, gate (c) (day 4 against day 2), ensemble/other, rates. Prediction (ESTIMATE): excitation alone
   keeps the day-4 cue mean below day 2 on at least 3 of 4 seeds, P about 0.6 (the review saw a -10 to -14% per
   day excitatory shift away from non-ensemble cells on days 1 and 2 and could not say whether it continues).
3. Nothing here changes D24's stop, any candidate, gate or rule; O1 is not declared until the auditor has read both.
   Cost: (ii) about 21 min PC, money 0; (i) one wave of 4 on neura-1, about 48 min, about 0.20 EUR.

## D30 (2026-11-01, before any code or run of it; report-only; no gate; no recall score): the D25 check (c) turn-on co-measure at S10c, one seed, against D27r's lived read level

Owner decision (2026-11-01), verbatim: "D27r missed (0.31 vs ~0.80): bigger ensembles removed the luck but the mean drive sits below the read threshold. Before any O1 declaration, the auditor reviews D27r with: (1) the turn-on co-measure at S10c (one seed, report-only) to locate the route's switch point against the lived read level; (2) literature per the standing rule on reading out one-shot memories near threshold, including whether our route's switch point is set by biology or by our own D16 choice; (3) whether recurrent CA3 BTSP (fix 2) adds the missing drive. At most two options. Diagnostics (i) and (ii) continue as planned."

1. State: D27r's arm T on candidate B01 (B01 plus btsp_wmax 2.0 and d20_trig_off), circuit seed 101, lived day 1,
   advance to day 2 06:00, freeze: the same frozen state as D27r's T read (its hash is reported and must equal the
   D27r T file's frozen hash; a difference is a harness fault).
2. Probe set: D14 item 7 check (c) as coded in a0/route.py turn_on, copied unchanged into a0/d30_turnon.py except
   cells(g), which takes the register size from the circuit's size fields (120) instead of 12. Levels 0, 3, 5, 7.5, 9,
   11, 15 Hz of external drive per ensemble cell; 2 place cues per group; loop cut and intact; the state's own
   baseline thresholds; event cues without place input at 11 Hz.
3. Reported (nothing gated): hit against the realised loop-cut ensemble rate (spikes per s summed over the 120 cells,
   and per cell), the switch point where the loop-cut hit first reaches 0.80, c1, c3, L1 to L3 and the after-discharge
   form; beside them, D27r's lived read drive on the same seed (arm B learned-state P cues: ensemble spikes per s,
   total and per cell, per round) and D21's at 12 cells, so the lived read level sits on the same axis.
4. Prediction (ESTIMATE): the lived mean ensemble rate per cell at the D27r read sits below the per-cell switch point,
   on the rising part of the curve where hit is about 0.3 (P about 0.7).
5. Cost: about 20 min on the PC (one job), money 0; it runs after diagnostic (ii) frees the PC's memory.

## D31 to D33 preface (2026-11-01)

Drafted by the neuro-auditor in audits/2026-11-01_d31_d33_declarations.md (commit 3a06086), section 0 there holds the layer V reading and the drafting differences. Pasted unchanged, with the owner's addition below.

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

## D33 owner addition (2026-11-01, before any code or run), verbatim: "Option 1: paste D31 to D33 into DEVIATIONS and build, starting with the switches, bit-identity and single-cell checks, then the 800-cell settling pilot. One report-only addition in D33: per cell and per BTSP event, the mV ramp from one plateau (as in the Wmax judgement), against Bittner's in vivo range, with the distribution of H at the time. Not a gate."

Builder's reading: for every lived world-1 BTSP event window e = (P, G) and every ensemble cell i of G with a plateau in it, the ramp is the change of the cell's set-1 drive at P over the window, sum over its set-1 synapses of (w after the window, before that window's sum conservation, minus w before the window) x the input's encoder rate at P x tau_e, in mV, the circuit's own conversion used in audits/2026-11-01_wmax_402_vs_cap3.md. Reported per cell and event with the cell's H_i at that time, and per event the distribution (median, 10th and 90th percentiles) of the ramp and of H over the plateau cells, against Bittner 2017's in vivo ramp (6.2 to 6.9 mV mean, cells about 3 to 10 mV, as recorded in the Wmax judgement). Report-only; gates nothing; not a read score.

---

## D34 (2026-11-01, before any code or run of it; no recall score): the R1 reader's mean from the kernel's own rate curve; scaling and the reader homeostat as log-rate integrators whose per-day loop gain gives the biological recovery time, updated per waking window; one faster sensor

Why: D32 item 6's gated checks failed (TUNING_LOG 2026-11-01, results/pkg/checks/r1.json, SHOWN): the white-noise D0 gives 0.10, 0.30, 0.99 Hz at sigma 2 for r_spont 0.75, 1.5, 3.0, and the declared H_bg rule flips between its bounds (day rates 0 to 18 Hz). Both are design errors (audits/2026-11-01_d34_draft.md part 1; research in audits/2026-11-01_r1_check_research.md): the formula ignores synaptic filtering and shot noise, and the homeostat's per-day gain (about 8) is past its stability limit (4.33). D31's scaling has the same structure and an unmeasured gain (part 2). D31 item 8's stop stands until D34's checks pass. The biology values sigma, r_spont, J_E, J_I, tau_H's numbers, H bounds, r_floor and the O1 eta are unchanged.

1. **D0 from the kernel's own single-cell rate curve (replaces D32 item 2's "Mean" paragraph).**
   - D0(sigma, r_spont) is the shift at which the kernel's own single R1 cell (_kernel_pkg via the check harness, threshold on, the cell's constants, H_bg 1) fires at r_spont. Found by bisection on D with common random numbers (one declared seed per point), each evaluation long enough for at least 1,000 expected spikes (T = 1,000 / r_spont s: 1,333 s at 0.75 Hz), starting from the Rice estimate; stopped when the bracket is under 0.01 mV.
   - Computed for the 9 points (sigma 1, 2, 4 x r_spont 0.75, 1.5, 3.0) once at build, written to a0/params_pkg_*.json with the seeds and the kernel version hash, logged beside the Brunel and Rice values. The builder never edits them by hand.
   - Biology still fixes sigma, r_spont and the unitary sizes; the cell's own excitability fixes its distance to threshold, which is what D32 meant ("each cell finds its mean distance to threshold itself").
   - Reported, not gated: free-Vm skew in the threshold-removed run (the shot-noise share of the gap; research report 2).
2. **One sensor per cell, faster (replaces D31 item 2's T_w in the sensor; D32 item 4's sensor follows).**
   - rbar_i <- rbar_i + (n_i / t - rbar_i)(1 - exp(-t / T_s)), T_s = 0.25 waking day = 18.1 s of waking plastic time (72.4 x 0.25). Same windows and freezes as D31 item 2.
   - Why 0.25: a first-order sensor ahead of an integrator with recovery time tau_rec stays free of overshoot when T_s <= tau_rec / 4 (MINE, continuous second-order loop, damping 0.5 sqrt(tau_rec / T_s)); 0.25 day meets it at every A1 level (critically damped at 1 day, damping 1.41 at 2, 2.0 at 4). Real scaling is set by the cell's somatic calcium through CaMKIV (Ibata 2008), a sensor on the scale of hours (the exact time scale NOT VERIFIED); 0.25 of a waking day is about 4 waking hours (MINE mapping).
   - O1 (D31 item 3) reads this rbar; its rule and eta are unchanged.
   - A report-only copy rbar1 with D31's T_w (72.4 s) is kept for logging and for W6, so W6's meaning does not change.
3. **Rule S, scaling of sets 1 to 3, as a log-rate integrator per waking window (replaces D31 item 5's update line and cadence; the product form, scope and every w0 x H reading stay).**
   - After every waking plastic window of duration t: ln H_i <- clip(ln H_i + kappa_S x (t / T_w) x (ln max(r*_i, r_floor) - ln max(rbar_i, r_floor)), ln 0.5, ln 2.0), with T_w = 72.4 s (one waking day) and r_floor = 0.0138 Hz (carried).
   - kappa_S = 1 / (G_ref,S x tau_rec), per lived day, where tau_rec is A1 (1, 2, 4 lived days; centre 2) and G_ref,S is the measured gain of check (f): the larger of the 90th percentile of the per-cell single-cell secants and the common-mode median, at the centre. So a cell at G_ref returns e-fold toward r* in tau_rec lived days of waking; cells with lower G return more slowly (reported per cell).
   - After each such update: w0_eff, T and caps as D31 item 5 step (3), so sum conservation then moves the weights. The day advance keeps steps (1) hand-back, (4) decay and (5) BTSP reset; step (2) moves out of the advance.
   - Frozen in sleep, its settle, probes, guard cues and the plasticity-off condition (Hengen 2016).
   - Per-day loop gain K_S = G / (G_ref,S x tau_rec) <= 1 / tau_rec for 90% of cells: K at most 1, 0.5, 0.25 per day at A1 1, 2, 4. The per-window step is (t / T_w) x K, far below 1.
4. **The reader homeostat, the same form (replaces D32 item 4's update line).**
   - After every waking plastic window outside the cell's own group's events: ln H_bg,i <- clip(ln H_bg,i + kappa_bg x (t / T_w) x (ln r_spont - ln max(rbar_i, r_floor)), ln 0.5, ln 2.0), in settling only (frozen at closure, as D32).
   - kappa_bg = 1 / (G_bg x tau_rec), with G_bg = D0 x d ln r / dD from the item 1 curve at that map point's (sigma, r_spont), by central difference at D0 x exp(+-0.05) (single cell, seconds). Expected (MINE, from x / SD x D0): about 30 at sigma 1, 16 at sigma 2, 3 to 5 at sigma 4. EC5 cells, with route and place input not scaled by H_bg, have a lower gain and settle more slowly than tau_rec (stable side; reported).
5. **What keeps tau_H's meaning (A1).**
   - tau_rec is the biological recovery time of the rate (Turrigiano 1998 about 48 h; Hengen 2013 return over 2 to 3 days; Keck 2013), which is what those studies measured. D33's A1 levels 1, 2, 4 lived days **hold unchanged** as tau_rec. Toyoizumi 2014's 4 to 8 day fits are model time constants; whether they are open- or closed-loop was not checked (NOT VERIFIED), so they stay a source note, not an anchor.
   - The P-A hand-back and the settling tracking of r* and w* are plain relaxations, not rate feedback loops: they keep exp(-1 day / tau_H) at the day advance, with tau_H = the same A1 value.
6. **Settling closure (adds to D31 item 6.5).** The closure test also requires, on the same two days, the median over reader cells of |delta ln H_bg| under 0.06 per day, so the reader is not frozen while still moving. All else unchanged.
7. **Build checks (gated; each failure stops D31 to D33 until fixed behaviour-identically; outputs "build check, not a result"; PC, Below Normal, AION2 and Unreal closed).**
   - (b) and (c) are re-run on the new version: neutral settings (tau_rec infinite gives kappa 0, H and H_bg bit-unchanged); the H closed form becomes the closed form of the per-window log rule to 1e-12; O1, hand-back, product form and bookkeeping as before. (a1), (a2) re-run (switches off must still equal the bases); (a3) when RAM allows.
   - (r1-i) Threshold removed: as D32 item 6 (passed; re-run on the new version).
   - (r1-ii) Numeric D0: on 3 held-out seeds per point, the rate at H_bg 1 is within 10% of r_spont at all 9 points (1,000 expected spikes each, SE about 3%).
   - (e) **Single-cell settling (reader):** sigma 2, each r_spont level, each A1 level (1, 2, 4 days), started at H_bg = exp(+0.05) and exp(-0.05) (rate off by about a factor 2, MINE: G 16 x 0.05 = 0.8 in ln r), 72.4 s waking per day, at most 8 days. Pass: the rate (300 s read) is within 20% of r_spont by day 6 at tau_rec 1 and 2 and by day 8 at tau_rec 4; the largest overshoot past r_spont is at most 25% of the starting log deviation; ln H_bg never touches a bound.
   - (f) **CA3 gain measurement (gates kappa_S):** as part 2 of the draft: nursery seed 9003, the 800-cell day S1 state, plasticity off, common random numbers, one waking day; random 10% of CA3 cells with sets 1 to 3 x exp(+-0.1); all CA3 cells x exp(+-0.1); 10% with set 4 x exp(+-0.1). Seeds 101 and 102. Reported: per-cell secants, median and 90th percentile, ensemble versus other; G_ref,S and G_I fixed from it and written to the parameter files before any settling run. Also reported: K_O1 = G_I x (d ln w4 per day per unit error, from the O1 constants at the cell's own r* and w4).
   - (g) **Combined gain stop:** at the centre, the 90th percentile of K_S + K_O1 (per day, tau_rec 2) must be at most 1. If not, D34 stops and goes back to the auditor: no eta or kappa is tuned to pass.
   - (h) **Single-cell settling (CA3 form):** the check (e) harness on one CA3-like cell (the D19 single-cell harness with sets 1 to 3 scaled by H, O1 off), started at H = exp(+-0.1), with the measured G_ref,S: same pass rules as (e).
   - D31 8 (d) (the 800-cell settling pilot) then runs as declared.
8. **Predictions (ESTIMATE, before any code or run; each scored MATCHED or MISSED).**

   | Measure | Prediction |
   |---|---|
   | Numeric D0 at sigma 2, r_spont 1.5 | 10.7 to 11.3 mV (Brunel 9.86), P about 0.75 |
   | Numeric D0 minus Brunel D0, all 9 points | 0.4 to 2.5 mV, larger at higher sigma, P about 0.7 |
   | Free-Vm skew at sigma 2 | -0.03 to -0.15, P about 0.6 |
   | G_bg at sigma 1 / 2 / 4 (r_spont 1.5) | 22 to 40 / 12 to 20 / 2.5 to 6, P about 0.7 |
   | CA3 single-cell G, median (check f) | 4 to 15, P about 0.6 |
   | CA3 common-mode G below single-cell G (feedback inhibition wins over recurrence) | P about 0.65 |
   | Check (g) passes (K_S + K_O1 at most 1) | P about 0.5 (K_O1 is the unknown) |
   | Checks (r1-ii), (e), (h) pass on the first try, given (g) passes | P about 0.8 |
   | 800-cell pilot closes, centre, seed 101 | day S3 to S6, P about 0.75 |
   | Reader at closure: event-cell median within r_spont +-25% | P about 0.8; EC5 within +-25%, P about 0.6 (slower, lower gain) |

   Note on D33 item 9 (its scored prediction stands as written): the reasoning "A5 at 4 mV ... small D0 makes the rate steep" has the gain direction reversed. G_bg = D0 x x / SD is smallest at sigma 4 and largest at sigma 1 (MINE). Under D34 each sigma level gets its own kappa_bg, so neither end should flip; at sigma 1 the measured rate noise per unit log error is largest.
9. **What D34 cannot claim.**
   - That the model's integrator gain is biological: only the closed-loop recovery time is matched to data; kappa is a measured property of this model's excitability, not a cell value.
   - A CA3 recovery time course: none was found in vivo (D31 item 10 stands); tau_rec for CA3 is borrowed from cortex and culture.
   - The log-rate error as a literature result (not found; design choice).
   - Stability away from the measured operating point: G is a secant at one state; the f-I curve is exponential, so other states may need slower gains (Harnack 2015: the envelope slope, not the local slope, sets the bound).
   - The shot-noise share of the D0 gap (reported only).
   - That every cell is a precise per-cell homeostat: Slomowitz 2015 found population but not single-cell homeostasis in culture (VERIFIED abstract); the per-cell rule is a declared simplification.
10. **Declared numbers and items changed.**
    - D32 item 2: D0 from the kernel's rate curve (centre 9.86 mV replaced by the measured value; Brunel and Rice logged only).
    - D32 item 4: H_bg update form (log error), cadence (per waking window), gain (kappa_bg = 1 / (G_bg tau_rec)), sensor T_s.
    - D32 item 6: checks replaced by (r1-i), (r1-ii), (e).
    - D32 item 10: the item 6 prediction stays MISSED; new predictions in item 8 here.
    - D31 item 2: sensor time constant 72.4 s to 18.1 s (T_s, 0.25 waking day); rbar1 kept for logs and W6.
    - D31 item 3: O1 unchanged in form and eta; it reads the faster rbar.
    - D31 item 5: H update form (log error), cadence (per waking window), gain (kappa_S = 1 / (G_ref,S tau_rec)); the order at the advance loses step (2).
    - D31 item 6.5: closure adds the reader condition.
    - D31 item 8: adds (f), (g), (h); (b), (c) re-run in the new form.
    - D31 item 11: the first prediction ("checks (a) to (c) pass on the first try") is scored on the record as run: (c) passed; R1 failed under D32.
    - D33 A1: same levels, read as tau_rec for S and the reader, tau_H for the hand-back and tracking (same numbers).
    - D33 item 10 cost: adds check (f).
    - Unchanged: sigma levels, r_spont levels, J_E, J_I, H bounds 0.5 to 2.0, r_floor, O1 eta and clip, tau_H levels, T_w (as the day unit), settling at most 8 days, closure thresholds 0.06 and 5%, every W item.
11. **Cost (MINE arithmetic; rates SHOWN in D33 item 10).**
    - Check (f): one waking day per run, upper bound 105.85 simulated s x 0.69 wall s per simulated s = 73 s per run; 7 runs per seed (baseline, 10% x 2, all x 2, set 4 x 2) x 2 seeds = 14 runs = 1,022 CPU s = 17 CPU min; at 10 jobs, 2 waves x 73 s = about 2.5 min wall. PC, money 0.
    - Numeric D0: 9 points x about 12 bisection steps x 1,000 expected spikes; single-cell wall speed not measured in any log I read, so the builder states it from a 1% dry run before launch.
    - Checks (e), (h): single cells, 3 r_spont x 3 tau_rec x 2 starts x 8 days x 72.4 s simulated = 10,426 simulated s for (e); seconds to minutes wall (unmeasured).
    - Everything else in D33 item 10 unchanged.

Owner decision (2026-11-01), verbatim: "Accept D34 as an amendment to P-A and R1. Run its checks (f, r1-ii, e, h, g, plus a1, a2, b, c re-runs) on the PC. Pre-decided now: if check (g) fails, one further deviation is in scope, setting O1's per-day gain from its biological recovery time (under a day, Kuhlman 2013) with the same measured-gain method, declared before any run; if that also fails, the package pauses and comes back to me. No eta or kappa tuned to pass."

Draft and verdict: audits/2026-11-01_d34_draft.md (neuro-auditor); research: audits/2026-11-01_r1_check_research.md.

---

## D35 (2026-11-01, before any code or run of it; no recall score): O1 as a log-rate integrator at CA3i spikes, its speed from its biological recovery time and the measured G_I; the combined-loop damping check (g'); the (f') read made longer; the (h') single-cell check with S and O1 together

Why: D34 check (g) failed (results/pkg/checks/g.json, SHOWN: 90th percentile K_S + K_O1 = 9.47 per day, limit 1). The cause is shown in f.json per_cell: O1's error is linear in Hz (D31 item 3), so its loop gain is proportional to r*. Ensemble cells at 4 to 17 Hz reach K_O1 of 10 to 36 per day, past the sampled-loop stability bound (about 18 per day at 4 s windows) and far underdamped (audits/2026-11-01_d35_draft.md part 1). No single eta can give both a 0.08 Hz cell and a 16 Hz cell a biological recovery time. Kept at the p90 cell's speed, the median cell's O1 would recover in about 24 days (K_O1 median 0.26 against p90 6.2), contradicting the biology it is set from. This is the one further deviation the owner pre-decided (D34 owner decision). eta, kappa_S, kappa_bg, T_s, tau_rec, tau_H, the clip [0, 15] mV and the hand-back are unchanged in number.

1. **Rule I, O1 (replaces D31 item 3's update line; place, gating and scope unchanged).**
   - Held per cell for each waking plastic window, from the rbar at the window's start (as now): e_i = ln max(rbar_i, r_floor) - ln max(r*_i, r_floor), r_floor 0.0138 Hz (carried).
   - At each CA3i spike, for each set-4 synapse k from that interneuron onto CA3 cell i: w_k <- clip(w_k x exp(lambda x e_i), 0, 15 mV), with lambda = kappa_O1 / (r_I,ref x T_w) per CA3i spike.
   - kappa_O1 = 1 / (G_ref,I x tau_O1) per lived day; tau_O1 = 1 lived day (Kuhlman 2013, within 24 h, NOT VERIFIED; Hengen 2013 pFS back by MD2); r_I,ref and G_ref,I from check (f') (item 3), written to the parameter files by the analysis, never by hand.
   - So the cell's set-4 strength moves at d ln w4 / day = kappa_O1 x (r_I,i / r_I,ref) x e_i. A cell at G_ref,I with the reference interneuron drive returns e-fold in tau_O1. Presynaptic gating is kept (a synapse from a more active interneuron changes faster, as in Vogels 2011); the r_I spread is small (p10 / median / p90 15.0 / 16.6 / 18.7 Hz, SHOWN).
   - Gain 1 in waking plastic time, 0 in sleep, off in probes, guard cues and the plasticity-off condition (as D31 item 3). No post-spike term (as D31). Hand-back (D31 item 4, P-A) unchanged; P-B unchanged apart from this rule.
   - **eta:** 0.0616 mV is not changed and not tuned. It stops being O1's speed constant, as tau_H's number stopped being S's open-loop gain under D34. It stays on record for D13 and its lesion meanings. lambda follows from tau_O1 and (f') by a formula fixed here, before (f') is run.
   - Neutral setting: tau_O1 infinite gives lambda 0 and set 4 bit-unchanged (check (b) re-run).
2. **A2 axis (D33).** The levels "eta x 0.5, 1, 2" become tau_O1 = 2, 1, 0.5 lived days (the same factors on O1's speed). (g') is gated at the centre only, as D34. The tau_O1 0.5 level is predicted to exceed the no-resonance bound (MINE: K_O1 p90 2 plus K_S 0.5) and is reported as such, not gated.
3. **Check (f'), the same measured-gain method with a longer read.** Same protocol as D34 (f): nursery seed 9003, the 800-cell S1 state, plasticity off, common random numbers between the + and - arms, the same random 10% of CA3, ±0.1 in ln w, two-sided secants. Changes:
   - R = 8 noise repetitions of the waking day per arm. Each repetition has its own noise seed (seed, rep), shared by the + and - arms. Counts are pooled before the secant: G = (ln sum n+ - ln sum n-) / 0.2.
   - Arms: s±, all±, i4± (the baseline arm is not needed for secants and is dropped).
   - Circuit seeds 101 and 102 **set** G_ref,S, G_ref,I and r_I,ref. Seed 103 is held out: (g') is scored on it only, so the gate is not computed on the data that set the gain.
   - G_ref,I = the 90th percentile over cells of G_I,i x r_I,i / r_I,ref (the same rule as G_ref,S, which takes the larger of the single-cell p90 and the common-mode median; set 4 has no common-mode arm). r_I,ref = the median over cells of r_I,i.
   - Undefined cells (zero pooled spikes in an arm) are counted and reported. The gate uses the defined cells only (the conservative side, as part 1.1 shows), and also reports the value with undefined cells counted as 0.
4. **Check (g'), combined gain, gated (replaces D34 (g)).** On held-out seed 103, at the centre (tau_rec 2, tau_O1 1), per cell K_i = G_s,i / (G_ref,S x 2) + G_I,i x (r_I,i / r_I,ref) / (G_ref,I x 1):
   - (g'-1) **Damping:** the 90th percentile of K_i is at most 2 per day, **separately** for ensemble cells and for other cells. 2 per day is the bound at which the shared-sensor loop (T_s 0.25 day) loses its resonant peak (zeta 0.707, overshoot 4.3%, MINE): the homeostat then does not amplify day-to-day rate noise at any frequency. It follows from T_s alone, not from these data.
   - (g'-2) **Sampled margin:** the largest K_i x t_max / T_w is at most 0.25, where t_max is the longest waking plastic window in the schedule (the builder states it from the schedule before the run). The stability bound is 1 (part 1.2).
   - If (g') fails, the package pauses and goes back to the owner (owner decision). No eta, kappa, lambda or tau is changed to pass.
5. **Check (h'), single CA3-like cell with S and O1 together (adds to D34 (h)).** The D34 (h) harness with set 4 present and O1 on, driven by Poisson CA3i trains at r_I,ref, kappa_S and kappa_O1 from (f'). Four starts: H = exp(±0.1) with w4 at its start, and w4 x exp(±0.1) with H = 1. Pass rules as (e), with the overshoot measured as decided under part 3 below.
6. **What D35 cannot claim.**
   - That O1's time constant is a CA3 value: Kuhlman is mouse V1 in the critical period, PV firing, a 24 h bound.
   - That the log-rate error at I to E synapses is from the literature (design choice, as in D34 for S).
   - That the hand-back is biological (my inference, as before).
   - Stability away from the S1 operating point (G is a secant at one state).
   - Cell autonomy of inhibitory homeostasis (contested: Hartman 2006; Joseph and Turrigiano 2017, design audit).
7. **Predictions (ESTIMATE, before any run; scored MATCHED or MISSED).** MINE estimates from the current one-day f.json under the D35 rule: K_sum p90 1.34 for other cells and 0.92 for ensemble cells (on 64 and 22 cells defined in both secants, noisy).

   | Measure | Prediction |
   |---|---|
   | (f') undefined G_I cells, seeds 101 and 102 | at most 20 of 160, P about 0.7 |
   | (f') G_ref,I | 4 to 8, P about 0.65 |
   | (f') G_I median, ensemble below other (as on one day: 1.5 against 2.55) | P about 0.7 |
   | (g'-1) other cells, K p90 | 1.1 to 1.7, P about 0.65; at most 2, P about 0.8 |
   | (g'-1) ensemble cells, K p90 | 0.6 to 1.2, P about 0.7; at most 2, P about 0.9 |
   | (g'-2) margin at most 0.25 | P about 0.9 (if t_max at most 10 s) |
   | (h') passes all four starts | P about 0.7 |
   | Pilot closes S3 to S6 at the centre, seed 101, given (g') and (h') pass | P about 0.6 |

8. **Cost (MINE; rate SHOWN in D34 item 11: 73 wall s per one-day run, upper bound).** (f'): 6 arms x 8 repetitions x 3 seeds = 144 runs x 73 s = 10,512 CPU s = 175 CPU min. At 10 jobs: ceil(144 / 10) = 15 waves x 73 s = 1,095 s, about 18 min wall, plus 3 S1 builds. With R = 4: 72 runs, about 9 to 10 min wall. (h'): single cells, 4 starts x 8 days x 72.4 s = 2,317 simulated s, minutes at most (unmeasured). PC, money 0, AION2 and Unreal closed.

Owner decision (2026-11-01, after the D34 (g) failure), verbatim: "Approve D35 within the pre-decided scope: log-rate O1 with speed from tau_O1 1 day and measured G_I. Approve, as an owner change recorded after the D34 (g) failure, the (g') no-resonance limit of 2 per day, per class (ensemble and other), scored only on held-out seed 103. Approve the longer (f') read, R = 8. For (e): the miss stays on record; re-specify overshoot as the paired half-difference for (e), (h), (h'), declared now, re-run on fresh seeds. Keep tau_O1 0.5 as report-only. This is the last gate change: any further failure pauses the package and comes to me."

Declared with it (before any D35 code or run):
- **Overshoot (replaces the D34 builder's reading for (e), (h), (h')):** for each pair of runs started at +d and -d on shared noise seeds, the paired half-difference p(t) = (x+(t) - x-(t)) / 2 of the started variable (ln H for (e) and (h); ln H or the cell's mean ln w4 for (h')), evaluated after every window; overshoot = the largest value of -p(t) (past 0, opposite the start); limit 25% of d (unchanged). The stationary SD of ln H over days 4 to 8 is reported, not gated. The other pass rules of D34 (e) stand for each run of the pair (the read within 20% of target on the declared day; ln H never at a bound).
- **Fresh seeds:** (e) re-runs on noise seeds 152,000 onward and its warm-up seed 151,000 + k; (h) on 162,000 onward (calibration 161,000, read 164,000); (h') on 172,000 onward. The D34 (e) and (h) records stand as run.
- **(h') design (builder's reading of D35 item 5):** the D34 (h) cell with its 60 inhibitory inputs as set 4 (w4 3.0 at start, O1 on, Poisson at r_I,ref), calibrated by bisection on its excitatory input rate to fire 0.5 Hz at H 1 and w4 3.0; at the centre only (tau_rec 2, tau_O1 1) with kappa_S and kappa_O1 from (f'); pairs: H = exp(+-0.1) with w4 3.0, and w4 x exp(+-0.1) with H 1; pass rules as (e).
- **(f') noise repetitions:** repetition j of an arm re-seeds the circuit's and the runner's generators with default_rng([circuit seed, 35, j]) after the deep copy of the S1 state, the same for the + and - arms; counts pooled over j before the secant.
- **(g'-2) t_max:** the longest waking plastic window in world 1 and in the nursery world 9003, computed from the schedules before the run and logged.
- **tau_O1 0.5:** report-only, never gated (owner).
- **Re-runs on the D35 version:** check-gen, (c) with the O1 unit check in log form (mean d ln w per synapse = lambda x e x pre spikes, within 5%; locked equals uncorrelated within 5%), (a1), (a2), (b) with tau_O1 infinite added as a neutral arm.

Draft: audits/2026-11-01_d35_draft.md (neuro-auditor).

---

## D36 (2026-11-01, declared before any code or run of it; no recall score): set 2 as many weak, low-rate LEC-like inputs from a separate event-input population; the BTSP trigger from each cell's own input statistics at a derived p* 0.10; the event cells become a reader only

**Tags.**
- Sources: **VERIFIED (full text)** or **VERIFIED (abstract)** means the number was read in the fetched text in R0
  (audits/2026-11-01_d36_R0.md) on 2026-11-01. **VERIFIED (record)** means DOI, PMID, volume and pages were checked
  against PubMed on 2026-11-01. **VERIFIED-R [file]** means an earlier project audit read the text and quotes the
  number, and nobody re-read it on 2026-11-01. No identifier in this entry is from memory.
- Numbers: **SHOWN [file]** is in the named file. **DERIVED** is arithmetic on VERIFIED numbers with a stated
  denominator. **MINE** is the auditor's arithmetic on SHOWN or declared values. **ESTIMATE** is a forecast with
  stated inputs. **ASSUMPTION** is a chosen value.

**Owner decisions (TUNING_LOG 2026-11-01), verbatim.**
- Request: "Agree: package stays paused; the auditor drafts D36 (set 2 toward biology), text only, for my approval
  before code. Targets on outputs: in-event CA3 5 to 7 Hz, ensemble waking mean near 1 to 2 Hz, at most about half of
  CA3 spikes; inputs from the literature report (many weak, low-rate synapses). D36 must also state: (1) how the BTSP
  plateau trigger is redefined under the new input, grounded in in vivo plateau rates (Bittner 2017); (2) how event
  cells' dual role (event input and route reader) is handled when their event rate drops; (3) which earlier results
  (D18 to D27r) lose their baseline and the order of re-checks, starting with a positive control. The 6-day window
  question waits until after D36."
- Approval: "Approve D36 with the recommended O1 (split), O3 (0.5 to 2.0 Hz, world 1 days 1 and 2), O4 to O7, O9,
  O10. O8 yes: run R0 before code. R0 runs with web access; every DOI and paper number in D36 is verified there before
  the entry is pasted. On O2: R0 must settle p* from per-pass plateau data (Bittner 2015, Grienberger and Magee 2022,
  Priestley 2022). The entry must also state plainly the consequence: at p* about 0.15, a one-event memory is carried
  by about 2 cells at 800 and about 18 at S10c, against the 100 to 150 floor. Propose, text only, how the later
  learning test should be designed under that (repeated exposures, size, or both). That's a recommendation, not part
  of D36's build. R0 also says whether set 1 (2.4x the PP unitary) should be brought to biology inside D36, to avoid
  calibrating twice."

### 0. Summary

- **New set 2.** About 250 weak, low-rate inputs per ensemble cell. Each gives a 0.30 mV somatic PSP and fires only
  during its group's events, at a few Hz. They replace 15 inputs of 0.73 mV at 40 Hz. One value is calibrated: the
  event-locked input rate r_on, against an in-event CA3 median of 6 Hz, on seeds 101 and 102 at 800 cells. It is
  checked on held-out seeds 103 and 104 at 800 cells and on S10c, where it is never calibrated.
- **Trigger.** It stays a 50 ms count of set-2 arrivals with one plateau per cell per window. Each cell's threshold
  is computed from its own Poisson input so that a fraction **p* = 0.10** (range 0.04 to 0.17) of ensemble cells
  plateau in an own-event window. p* is DERIVED from Priestley et al. 2022 (item 6.2). The plateau rate is imposed
  through the threshold, not emergent: departure (b').
- **Consequence (item 6.5).** One exposure gives about 1.2 carrier cells per group at 800 cells and about 12 at S10c,
  against a floor of 100 to 150. No one-exposure recall claim can rest on a CA3 assembly at either size.
- **Dual role.** Split (O1). A new event-input population ELI(G) (LEC layer II-like Poisson sources) carries set 2.
  The existing 20 cells per group become the reader RD(G) only. The excitatory "big loop" back into CA3 is removed
  as a declared departure.
- **Baselines.** Every learning, rate and gain result from D18 to D27r, D29, D30 and D35 (f'), (g') loses its
  baseline. Kernel-level and reader single-cell checks keep theirs. Re-check order: positive control, then build
  identity, then calibration and targets, then (f'), (g'), (h'), then the pilot. About 2.3 h of PC time at 0 EUR;
  worst case on the cloud about 0.35 EUR, about 0.5 EUR with retries.
- **Set 1 is not changed inside D36** (item 13.2). r_on is calibrated on the current set 1 and is re-calibrated if a
  later set-1 entry changes it.

### 1. Why

- Set 2 is above biology on every output measure (audits/2026-11-01_set2_literature.md section 5;
  audits/2026-11-01_ensemble_rate_report.md):
  - in-event CA3 rate 22 to 45 Hz, against a median peak of 7.0 Hz in object sampling (Komorowski et al. 2013, its
    dorsal CA3 comparison group; the paper is about ventral CA3; VERIFIED-R) and in-field CA3 rates of 5.12 Hz (open
    field) and 7.1 Hz (linear track) (Mizuseki et al. 2012, VERIFIED (full text));
  - ensemble waking mean about 4 Hz against 0.5 to 1.9 Hz (CA3 RUN 0.50 +/- 0.78 Hz, Mizuseki 2012, VERIFIED (full
    text); the 1.9 Hz bound from the set-2 report);
  - 72 to 75% of CA3 spikes from ensemble cells against at most 49%.
- The excess comes from the input:
  - 15 large synapses per cell (0.73 mV peak) from cells firing at 40 Hz;
  - a mean of 13.5 mV against a 15 mV gap (SHOWN, ensemble report section 3);
  - a trigger that fires in every ensemble cell in every own event (0.95 to 1.0, SHOWN D18 and D21 records).
- The 4 Hz ensemble cells set the package's measured gains: G_ref,S 15.89, G_ref,I 5.15, r_I,ref 16.80 Hz (SHOWN,
  TUNING_LOG (f') line). So the package cannot be judged until set 2 is fixed
  (audits/2026-11-01_hp_diag_and_set2.md section 3, accepted by the owner).

### 2. Base, version, switch

- **Bases, each behind one switch `d36_set2`:**
  - (i) the 800-cell base: S10cCircuit with params_d21 at D16 sizes (a0/d27r.py d16_params), the base of M1 and of
    every 800-cell check;
  - (ii) the S10c base: a0/s10c_grid/B01.json (sha256 139aab39...).
  - The package switches (D31 to D35) stay available but off, unless an item below names them.
- **New files only:** a circuit subclass (cpm/circuit_d36.py), a runner (a0/d36.py), and parameter files
  a0/params_d36_800.json and a0/params_d36_s10c.json (each base plus the fields of item 14). No earlier version file
  is edited.
  - The calibrated rate and the per-cell thresholds are written into these files by the build and analysis steps,
    never by hand.
  - It is a new version under D11, with its hash recorded at build.
- **Switch off:** the subclass is its base exactly. It adds no cell or synapse and makes no random draw (build check
  B1).

### 3. A. The new set 2: populations, sizes, synapses

**3.1 Event-input population ELI(G), one per event group (new).**

| Item | Value | Basis | Tag |
|---|---|---|---|
| Kind | Poisson spike sources (is_input-like), no membrane | LEC layer II cells as an input; only their spike times reach CA3. Layer II is the main source of the entorhinal projection to DG, CA2 and CA3 (Witter et al. 2017) | design; laminar fact VERIFIED (full text) |
| Size per group, N_in | 1,000 | from K and p_in: 250 / 0.25 | MINE |
| Groups | 9 (W.GROUPS) | unchanged | SHOWN |
| Total | 9,000 | 9 x 1,000 | MINE |
| Rate outside own events, r_off | **0 Hz** | decomposition: the background of these lines is already in the lumped background (noise_mv, set 1) on which D24 tuned CA3 (item 3.4) | design, declared (O4) |
| Rate in own events, r_on (= Delta r) | **calibrated** in [1.0, 5.0] Hz, start 2.5 Hz | the only calibrated value (item 5) | bracket ASSUMPTION, set-2 report section 4 |
| Random stream | own generator, default_rng([circuit seed, 36, window index]); never draws from the kernel's stream | with no events, every existing cell must be bit-identical to the base (B1c) | design |

**3.2 Set 2 (ELI(G) to ens(G)), replacing event cells to ens(G).**

| Item | Value | Basis | Tag |
|---|---|---|---|
| Connection probability p_in | 0.25 per (source, ensemble cell) pair | a cost choice (O6). Two ensemble cells share about p_in of their inputs (0.25, against 0.75 now); biology is probably a few percent (no measurement found) | design |
| Synapses per ensemble cell, K | Binomial(1,000, 0.25): mean 250, SD 13.7 | 1,000 x 0.25; sqrt(1,000 x 0.25 x 0.75) | MINE |
| K, biological range | 113 to 495, central 250 | 3,750 PP synapses x LEC share 0.3 to 0.6 x responsive fraction 0.10 to 0.22. The 3,750 is Amaral et al. 1990 via Treves and Rolls 1992 (VERIFIED-R, secondary). The 0.22 is 28 of 127 LEC cells object-related in session 1 (Deshmukh et al. 2012, VERIFIED (full text)). The LEC share is ASSUMPTION | VERIFIED-R plus VERIFIED plus ASSUMPTION |
| Unitary somatic PSP peak | **0.30 mV** | Perez-Rosello et al. 2011, Table 2: PP to CA3 0.3 +/- 0.1 mV (range 0.1 to 0.8), half-width 46.1 +/- 12.7 ms | VERIFIED (full text) |
| Model jump w_lec | **1.85 mV** | 0.30 / 0.1622, where 0.1622 is the kernel's Euler peak per mV of jump (TUNING_LOG builder reading (4): 0.131 mV peak from a 0.8077 mV jump; check: 4.5 x 0.1622 = 0.73 mV, the set-2 report's peak) | MINE on SHOWN |
| Per-spike voltage area | 1.85 x 5 ms = 9.25 mV.ms (now 22.5) | the slice PSP area 0.3 x 46 = 13.8 mV.ms, and the in vivo assumption 7 to 14 mV.ms; the model's PSP is faster (tau_m 20 ms), so its area is 0.67 x the slice value | MINE |
| Plastic | set 2 as now (pair STDP with ev_plast, cap w_max_factor 2 x w0, sum conservation, lived-time decay to w0) | carried | SHOWN B01.json |
| Cells in two groups | receive K from each group (as now: 31 to 32 synapses against 15) | carried | SHOWN ensemble report |
| Other targets of ELI | none (no DG, no CA3i, no ECi) | scope: set 2 only. LEC to DG and feedforward inhibition are later items | design |

**3.3 Mapping at both sizes (MINE).**

| | 800 cells | S10c |
|---|---|---|
| ensemble per group / union | 12 / about 103 (SHOWN, ensemble report) | 120 / about 1,000 (9 x 120 x (1 - 120/8,000 overlap)) |
| K per ensemble cell | 250 | 250 (size-free per cell) |
| divergence per source (p_in x ensemble size) | 0.25 x 12 = 3 CA3 cells | 0.25 x 120 = 30 CA3 cells |
| set-2 synapses | 9 x 12 x 250 = 27,000 (now 1,620) | 9 x 120 x 250 = 270,000 (now about 16,200, SHOWN D24) |
| synapses, change | 27,000 - 1,620 = +25,380, about +2.8% of about 897,000 (D14 counts, SHOWN) | +253,800, about +1.7% of about 14.6 M (SHOWN D27r) |
| cells | 4,925 + 9,000 = 13,925 | 14,912 + 9,000 = 23,912 |
| cell limit (cost choice, as D5a and D23 item 4; sources counted like EC) | **14,000** for D36 versions at 800 (O5) | **24,000** for D36 versions at S10c (O5) |

N_in and p_in are the same at both sizes, so a cell's input statistics (K, rate, shared fraction) do not depend on
size. This is the same per-cell argument D27r used.

**3.4 Why r_off = 0 (rejected alternatives).**
- r_off 0.6 Hz on these lines only (LEC median 0.6 Hz, Deshmukh et al. 2012, Results and Fig 3, VERIFIED (full text)).
  This gives ensemble cells, and no others, a tonic 250 x 0.6 x 9.25e-3 = 1.39 mV (MINE). That recreates the
  ensemble/other split the ensemble report found. Rejected.
- r_off 0.6 Hz plus a matching unmodulated pool on every CA3 cell. This adds 1.39 mV to all 8,000 CA3 cells, which
  moves the whole operating point that D24 tuned and voids B01. Rejected.
- With r_off 0, the non-ensemble cells get exactly the inputs they get now.

### 4. A. Arithmetic from the inputs to the predicted depolarisation and rate

All MINE unless tagged. The current-based synapse gives a mean of n x rate x w x tau_e. The variance is
n x rate x the integral of PSP squared. For this kernel (tau_e 5, tau_m 20 ms), that integral is 0.5 w^2 ms: the
value checks against D32's 1.58e-3 mV^2 s per Hz, which is 0.346e-3 (E) + 0.251 x 4.91e-3 (I) = 1.58e-3.

| Quantity | Now (SHOWN inputs) | D36 at r_on 2.5 Hz (start) | D36 at r_on 3.5 Hz |
|---|---|---|---|
| input flux in event (synapses x rate) | 15 x 40 = 600 /s | 250 x 2.5 = 625 /s | 250 x 3.5 = 875 /s |
| mean set-2 depolarisation in event | 600 x 4.5 x 0.005 = **13.5 mV** | 625 x 1.85 x 0.005 = **5.78 mV** | 875 x 9.25e-3 = **8.09 mV** |
| SD of the set-2 voltage | sqrt(600 x 0.5 x 4.5^2 / 1,000) = 2.46 mV | sqrt(625 x 0.5 x 1.85^2 / 1,000) = 1.03 mV | sqrt(875 x 1.711 / 1,000) = 1.22 mV |
| share of the 15 mV gap | 90% | 39% | 54% |
| outside events | 15 x 1.5 Hz (R1 r_spont) x 0.0225 = 0.51 mV, ensemble cells only | 0 mV | 0 mV |
| biological central estimate | | 6.3 mV (range 0.8 to 34.7), set-2 report section 4 | |

**Predicted in-event CA3 rate (ESTIMATE).**
- Log-linear interpolation between the measured points: 0.4 Hz at 0 mV and about 30 Hz at 13.5 mV (ensemble report
  section 3). The slope is ln(30 / 0.4) / 13.5 = 0.32 per mV.
- 5.78 mV gives 0.4 x e^(0.32 x 5.78) = 0.4 x 6.4 = **2.5 Hz**. The real curve bends upward near threshold, while the
  smaller SD (1.03 against 2.46 mV) lowers the rate. Net range at r_on 2.5 Hz: **2 to 6 Hz**.
- So the calibration (item 5) probably moves r_on up to about 3 to 4.5 Hz (5.78 x 3.5 / 2.5 = 8.1 mV gives about
  0.4 x e^2.59 = 5.3 Hz).
- The calibration then fixes the value; this paragraph only forecasts it.

**Predicted ensemble waking mean (ESTIMATE).** mean = f x r_in + (1 - f) x r_out.
- f, the own-event on-fraction: 0.055 in the nursery, 0.095 in world 1 (SHOWN, ensemble report section 2).
- r_in: 6 Hz (the calibration target).
- r_out, the out-of-event rate: base 0.2 Hz (non-ensemble cells, SHOWN). Add the BTSP after-effect, now in a fraction
  p* = 0.10 of ensemble cells instead of all: 0.10 x 1.2 to 1.8 Hz = 0.12 to 0.18 Hz. So r_out is 0.32 to 0.38 Hz,
  widened to **0.25 to 0.40 Hz** for the uncertainty of the base.
- Nursery: 0.055 x 6 + 0.945 x (0.25 to 0.40) = 0.33 + 0.24 to 0.38 = **0.57 to 0.71 Hz**.
- World 1: 0.095 x 6 + 0.905 x (0.25 to 0.40) = 0.57 + 0.23 to 0.36 = **0.80 to 0.93 Hz**.
- The owner's band (O3) is **0.5 to 2.0 Hz on world 1 days 1 and 2**, the literature range for responsive cells drawn
  at random with respect to excitability (set-2 report section 4). The forecast sits inside it, near its lower part.
  The nursery is reported, not scored.

**Predicted spike share at 800 cells (ESTIMATE).**
- Non-ensemble spikes: 697 x 0.22 = 153 cell-Hz.
- Nursery, ensemble mean 0.65 Hz: (103 x 0.65) / (103 x 0.65 + 153) = 67 / 220 = **30%**.
- World 1, ensemble mean 0.9 Hz: 92.7 / (92.7 + 153) = **38%**.
- Range 0.25 to 0.45, under the owner's 0.50.

### 5. A. How the output targets are checked (fixed, calibrated, held out)

- **Fixed from biology, never moved:**
  - the 0.30 mV unitary peak, so w_lec 1.85 mV;
  - K at 250, from p_in 0.25 and N_in 1,000; p_in is a cost choice, K is the centre of the derived range;
  - r_off 0;
  - every carried set-2 rule.
- **One calibrated value: r_on.**
  - Target: the pooled median, over ensemble cells with an own event, of their own in-event rate equals **6.0 Hz**
    (centre of the owner's 5 to 7). The in-event rate is measured directly as spikes in own-event windows divided by
    own-event time, not inferred as in the ensemble report.
  - Harness: 800-cell base, nursery world 9003 (D31 item 6.2), one waking day with the S1 schedule, **plasticity
    off** (direct drive only, no BTSP feedback into the target, so p* plays no part), R1 off. R1 does not touch CA3,
    and with the split nothing loops back.
  - **Calibration seeds 101 and 102**, common random numbers across steps. Bisection on ln r_on over [ln 1.0, ln 5.0]
    until the median is within 6.0 +/- 0.2 Hz (at most 8 steps).
  - The result is written to the parameter files by the analysis.
  - **r_on is calibrated on the current set 1** (w_ec_ca3 4.5 mV jump, p_ec_ca3 0.15, 40 Hz encoder, as in B01). Any
    later entry that changes set 1 re-runs R4 and R5 before any use of r_on.
  - **Stop (O10):** if the bracket does not contain the target (the median at 5.0 Hz is under 5 Hz, or at 1.0 Hz is
    over 7 Hz), D36 stops and goes back to the owner. Nothing else is moved.
- **Held-out checks, each scored IN or OUT; nothing is re-calibrated after them:**
  - (T1) In-event median 5 to 7 Hz on 800-cell seeds **103 and 104**: nursery S1 plastic (as D31 S1: homeostats at
    gain 0), then day 2 plasticity off, the check-(f) protocol of the ensemble report. This mostly tests whether the
    calibration generalises across seeds; it is not an independent biology check.
  - (T1-S) The same on **S10c**, B01 plus D36, seeds 101 and 102. **This is a real out-of-sample check**: the
    calibration never saw S10c.
  - (T2) Ensemble waking mean inside **0.5 to 2.0 Hz on world 1 days 1 and 2** (plastic), both sizes (O3). The
    nursery day 2 is reported.
  - (T3) Ensemble share of CA3 spikes at most 0.50. Both sizes, the same days.
  - (T4) Non-ensemble CA3 day-1 rate within 10% of the base on the same seed (their inputs are unchanged, so only
    recurrence moves it). Reported, not gated.
- **Pass:** both held-out seeds IN for T1, T2, T3 at 800 cells. T1-S, T2, T3 at S10c are reported. An S10c miss stops
  and goes to the owner (O9), with no S10c re-calibration inside D36.

### 6. B. The BTSP plateau trigger under the new input

**6.1 What the in vivo data give.**

| Source | Quantity | Value | Tag |
|---|---|---|---|
| Bittner et al. 2017 | plateau laps during field induction | 1.4 +/- 0.22 natural (n = 7), 5.1 +/- 0.32 induced (n = 20) | VERIFIED (full text) |
| Bittner et al. 2017 | firing of silent cells over the 180 cm before the plateau | 0.1 +/- 0.05 Hz, n = 27 | VERIFIED (full text) |
| Bittner et al. 2017 | in vivo ramp, vehicle control of the nimodipine experiment (Fig 4D, E) | 6.2 +/- 1.3 mV (n = 6); nimodipine 1.3 +/- 0.4 mV (n = 5) | VERIFIED (full text) |
| Bittner et al. 2015 | spontaneous plateau forming a new field (Fig 5) | ramp pre 0.8 +/- 0.2 mV, post 6.9 +/- 1.0 mV; peak 12.7 +/- 2.2 Hz; N = 6 | VERIFIED (full text) |
| Bittner et al. 2015 | in-field laps with a plateau, CA1 place cells, familiar track (Fig 4 legend) | 78 laps with plateau, 141 without, 17 neurons: 78 / 219 = 0.36 per in-field pass (MINE). Short gain plateaus (56 +/- 4 ms) inside existing fields, not field-forming events | VERIFIED (full text) |
| Bittner et al. 2015 | EC3 dependence (Fig 3) | EC3 inhibition cut plateaus from 3.8 +/- 0.8 to 1.7 +/- 0.5 per 100 AP (N = 8) | VERIFIED (full text) |
| Grienberger and Magee 2022 | new fields on day 1 of a new belt (Fig 2b, Methods) | fields acquired "in a single lap"; 20 to 25% of CA1 cells form a field per session of 56 to 140 laps: 0.0014 to 0.0045 per cell per lap over the whole population (MINE) | VERIFIED (full text) |
| Priestley et al. 2022 | first-field trial in a novel context (Methods, Fig 1) | geometric process with mean 6 trials: 1/6 = 0.17 per trial for cells that form a field (MINE); accumulation tau 3.9 trials familiar, 6.4 novel | VERIFIED (full text) |
| Priestley et al. 2022 | BTSP-like share of new fields (Fig 5E) | "nearly 60%" on the first novel exposure; "below 40%" on most later days and blocks | VERIFIED (full text) |
| Milstein et al. 2021 | network model plateau hazard (Methods eq. 20, 21), a fit, not a measurement | 0.0075 per 1 s of running (basal), 0.035 per 1 s in the goal region; plateau 300 ms, refractory 500 ms | VERIFIED (full text) |
| Li et al. 2024 (read as the 2023 bioRxiv preprint) | CA3 natural long plateaus outside a field or in cells with no field | 14 of 185 principal cells (7.6%, MINE) per recording; induced BTSP-like fields 66 of 78 | VERIFIED (full text of the preprint) |
| Dorian et al. 2026 | CA1 odor: plateau-like events, and those preceding a new field | 0.76% of events; about 8% of those preceded a new field | VERIFIED-R [audits/2026-11-01_a1_gap_literature.md line 92] |
| Balind et al. 2026 | mouse CA3 imaging | Ca plateaus "only occasionally induced new place fields" | VERIFIED-R [a1_gap_literature line 93] |

**Reading.**
- A cell that forms a field in vivo plateaus on about 1 to 2 passes (Bittner 2017, 1.4 natural), not on every pass.
- Plateaus that form fields are a minority event per cell: 7.6% of CA3 cells per recording (Li); 0.76% of events in
  CA1 odor work, of which about 8% preceded a field (Dorian); CA3 "occasionally" (Balind).
- The per-pass value that matches the model's denominator comes from Priestley 2022 (item 6.2). Bittner 2015's 0.36
  counts short gain plateaus in cells that already have the field; Grienberger's 0.0014 to 0.0045 counts the whole
  population. Neither is the model's denominator.
- The draft's "upper reading" 1/1.4 to 1/5 is deleted: 1.4 is the number of plateau laps per natural induction, not
  plateaus per lap, so its inverse has no per-pass meaning.

**6.2 p* (DERIVED, settles O2).**
- **Definition match.** The model's ensemble cells are the cells that respond to the event, chosen before it. The
  matching biological denominator is a cell that will come to represent the event or place: Priestley's cells that
  form a field in the block.
- **Central: p* = 0.10 per ensemble cell per own-event window** = 1/6 (Priestley geometric formation hazard, novel
  day 1) x 0.6 (BTSP-like share on the first novel exposure). Arithmetic: 0.167 x 0.6 = 0.100. DERIVED from Priestley
  et al. 2022.
- **Declared range 0.04 to 0.17.**
  - Low end 0.04: Milstein's basal 0.0075 per s over a 5 s window, 1 - (1 - 0.0075)^5 = 0.037; and Priestley's
    later-day BTSP share, 0.4 x 0.167 = 0.067 at most, falling over days.
  - High end 0.17: the whole Priestley formation hazard, all mechanisms (0.167); and Milstein's goal region over 5 s,
    1 - (1 - 0.035)^5 = 0.16.
- **CA1 to CA3.** p* is CA1-derived. CA3 data point to a rate at or below CA1 (Li 7.6% of CA3 cells per recording;
  Balind "occasionally"), and the mechanism (distal EC drive: EC3 in CA1, Bittner 2015; EC layer II onto CA3 distal
  dendrites, Witter 2017) transfers, but no CA3 per-pass rate is measured. For CA3, 0.10 is an upper-central value and
  0.04 to 0.10 the more likely band. D36 uses 0.10 so that plateau rows stay measurable at 800 cells; this is stated as
  a choice, not a CA3 measurement.
- **Novel against familiar.** 0.10 is a first-novel-exposure value. Priestley shows the BTSP-like share falls with
  familiarity over 3 days, so a familiar event should sit at 0.04 to 0.07. D36 holds p* fixed over its 1 to 2 day runs
  and declares that this overstates plateaus on repeated events (a weakness, item 12).
- **Unit.** Priestley's unit is one trial (lap), Milstein's is per second. The model's own-event window (T_ref, about
  5 s) is taken as one trial (ASSUMPTION), so p* is per window, not per second.

**6.3 The rule (replaces D18 item 1's "trigger 0.5 x n_set2 x ev_on_hz x 50 ms").**
- **Unchanged:**
  - the 50 ms sliding count of set-2 arrivals (the ring);
  - one plateau per cell per visit window;
  - plateaus only in visit windows, of 300 ms;
  - the BTSP rule and cap 3;
  - the D21 onset gate;
  - the twin T (btsp_wmax 2.0, trigger off).
- **New threshold per CA3 cell, computed at build after r_on is calibrated:**
  - thr_i is the smallest integer c such that P(max over the window of the 50 ms Poisson count >= c) <= p* (0.10).
  - The count is Poisson with mean n_ig x r_on x 0.05 s, where n_ig is the cell's largest per-group set-2 count.
  - The window length is T_ref, the median own-event visit-window length in the world-1 schedule. The builder
    computes it from the schedule before any run and logs it.
  - P is found by Monte Carlo on the cell's own Poisson process: 10^5 windows per distinct n_ig, at the kernel's
    0.25 ms step, with a declared seed.
  - Cells with no set-2 input keep thr 0 (never trigger), as now.
- **Why this is exact enough:** the sources are independent Poisson trains at a fixed rate, so a cell's arrival count
  is exactly Poisson. The scan probability depends only on (n_ig r_on, T, c). Weights and set-2 plasticity do not
  touch the count.
- **Illustration (MINE, Gaussian approximation; the build uses the Monte Carlo):**
  - At r_on 2.5 Hz: mean per 50 ms = 250 x 2.5 x 0.05 = 31.25, SD 5.59. About 150 effectively independent windows
    in 5 s need a per-window tail near 0.10 / 150 = 6.7e-4, so z about 3.21 and thr about
    31.25 + 3.21 x 5.59 + 1 = 50.2, so 50 to 52 with the Poisson skew. That is about 1.6 x the expected count, against
    0.5 x now.
  - At r_on 3.5 Hz: mean 43.75, SD 6.61; 43.75 + 3.21 x 6.61 + 1 = 66.0, so about 65 to 67.
- **Outside own events** the count is 0 (r_off 0), so no plateau occurs outside own events. This is a property of the
  decomposition. In the base, non-ensemble plateaus are 0 as well (SHOWN D18).
- **Label:** departure (b) "every ensemble cell plateaus in every own event" becomes **departure (b')**: "plateaus
  occur in a declared fraction p* = 0.10 of ensemble cells per own event, with onsets wherever the cell's input
  happens to cluster". The plateau rate is **imposed through thr, not emergent**. Its realised value (item 11) is a
  build fact.
- **Steepness (stated as a weakness):** near thr the probability changes fast with the input rate. At the same thr, a
  10% higher input rate moves z from 3.21 to (49.2 - 34.4) / 5.86 = 2.53, a per-window tail of 5.7e-3, so
  p = 1 - e^(-150 x 5.7e-3) = about 0.55; a 10% lower rate gives about 0.005 (MINE). This is why thresholds are
  computed after the calibration, from each cell's own n_ig and the fixed r_on: the rate has no spread. The spread
  that remains is from window length: p = 1 - (1 - p*)^(T / T_ref) gives about 0.05 at 2.6 s and 0.17 at 9 s for
  p* 0.10 at 5 s (MINE).
- **Rejected: a stochastic hazard (Milstein eq. 20 style, 0.0075 per s basal to 0.035 per s in a goal region).** It
  adds a new random draw and a free hazard constant set from the same target. It gains no biology over the count form
  and loses the link between plateaus and clustered EC input (Bittner 2015, Fig 3: EC3 inhibition halves plateau
  probability, VERIFIED (full text)).

**6.4 What the D21 gate does under it.**
- The rule is unchanged: set-1 pair STDP is off on a cell from its own plateau onset to the end of that window.
- With p* 0.10, about 90% of ensemble cells never gate in a given window. They keep set-1 pair STDP for the whole
  window, at in-event rates of about 6 Hz instead of about 42 Hz.
- Pair STDP scales with pre rate x post rate. The D20 in-window STDP net (0.28 to 0.67 x w0, SHOWN D20) scales by about
  6 / 42 = 0.14, to **about 0.04 to 0.10 x w0** (ESTIMATE).
- So the gate's effect becomes small. Its main ground (the double count of a plateau lap) still holds for plateau
  cells.
- Onsets now spread through the window instead of 25 to 100 ms, so ET at onset is mostly saturated. One plateau gives
  **2.07 to 2.14 x w0 at window end before scaling** (D19 anchors 2.070 at 500 ms onset and 2.139 at saturated ET,
  SHOWN; ESTIMATE range).
- Plateau cells per own event (expected, MINE): 12 x 0.10 = 1.2 per group at 800 cells; 120 x 0.10 = 12 per group at
  S10c.

**6.5 Consequence: carriers of a one-event memory (MINE; floor from DEVIATIONS.md D22 and D23).**

Carriers per group = ensemble size x p* (one exposure, one plateau per cell per window). P(no carrier) = (1 - p*)^n.
The floor of 100 to 150 cells is Luboeinski and Tetzlaff 2021 (about 100 neurons too small for completion) and Kopsick
et al. 2024 (assemblies under 150 do worse), VERIFIED-R [audits/2026-11-01_a1_gap_literature.md Fix 1], cited in D22
and D23.

| Size | Ensemble per group | p* 0.04 | p* 0.10 (D36) | p* 0.15 (draft) | p* 0.17 | Against the floor of 100 to 150 |
|---|---|---|---|---|---|---|
| 800 cells | 12 | 0.48 | **1.2** (SD sqrt(12 x 0.1 x 0.9) = 1.04; P(0) = 0.9^12 = 0.28) | **1.8** (SD 1.24; P(0) = 0.85^12 = 0.14) | 2.0 | 1% to 2% of the floor: **OUT** |
| S10c | 120 | 4.8 | **12** (SD 3.3) | **18** (SD 3.9) | 20.4 | 8% to 18% of the floor: **OUT** |

Plainly: at p* 0.10, a one-event memory is carried by about 1 cell per group at 800 cells, and by none in 28% of
groups. At S10c it is carried by about 12 cells, about one tenth of the floor. At the draft's 0.15 the numbers are
about 2 and 18, as the owner stated; the conclusion is the same. Reaching 100 to 150 carriers in one exposure would
need 100 / 0.10 to 150 / 0.10 = 1,000 to 1,500 ensemble cells per group (8.3x to 12.5x S10c), or 667 to 1,000 at
0.15.

What this means for any later recall claim:
- A one-exposure lived recall at either size is below every spiking floor the project relies on. No such result may
  be read as CA3 pattern completion.
- At 800 cells, a read hit in a group with zero carriers (28% of groups) cannot come from a stored trace. Such hits
  measure the route and the reader's false-alarm side, and must be reported as such.
- Every later learning record must report the realised number of plateaued ensemble cells per group beside its
  score, so that a miss can be split into "too few carriers" and "carriers did not read".
- D10-type positive controls are not affected: they plant weights at cap and do not depend on p*.
- D36 itself makes no recall claim (item 12).

### 7. C. The event cells' dual role: split into input and reader (O1)

**7.1 What would happen with one population (rejected).**
- The event cells would become N_in LIF cells per group at r_on of a few Hz, so the reader would be 1,000 cells per
  group.
- R1's r_spont 1.5 Hz would be their off rate, and r_on would be only 2 to 3 x r_spont.
- The R1 sensor ("outside own events"), H_bg, D0 and kappa_bg (D32, D34) would need re-derivation at the new
  population size. The 99th-percentile read statistic would change with group size: at 1.5 Hz and 300 ms, 20 cells
  give mean 9 and threshold about 17 (+89%), while 1,000 cells give mean 450, SD 21, threshold about 499 (+11%)
  (MINE). That makes the reader about 8x more sensitive and voids D10, D30 and the A1 reasoning.
- **Loop:** a recall-driven rise of Delta Hz in the reader would come back to the ensemble as
  250 x Delta x 9.25e-3 = **2.3 mV per Hz**, against 15 x 0.0225 = 0.34 mV per Hz now (MINE, 6.8x). L2 and the
  after-discharge checks would then be the likeliest failures.
- **Cost:** 9,000 LIF cells, each with R1's Poisson pair (2,536 + 636 Hz at sigma 2, SHOWN D32), is about
  9,000 x 2 x 4,000 = 72 M Poisson draws per simulated second (MINE).

**7.2 Chosen: split.**
- **ELI(G), event input (item 3).** Stands for LEC layer II cells that carry item and event information to CA3.
  - Layer II is the main source of the entorhinal projections to DG, CA2 and CA3; layer III projects to CA1 and
    subiculum (Witter et al. 2017, VERIFIED (full text)).
  - LEC carries object and item signals (Deshmukh and Knierim 2011, VERIFIED-R [set2_literature]; Deshmukh et al.
    2012: 28 of 127 LEC cells object-related in session 1, VERIFIED (full text)).
  - LEC as the non-spatial, item side of the entorhinal split (Knierim, Neunuebel and Deshmukh 2014, VERIFIED
    (record); the claim rests on the title and the project's earlier reading, VERIFIED-R).
- **RD(G), the reader.** The existing 20 cells per group, renamed. They stand for superficial cells that receive
  layer Vb input. The CA1 and subiculum to Vb to superficial-layer route is D14's (Naber et al. 2001; Tamamaki and
  Nojyo 1995; Kloosterman et al. 2003; Surmeli et al. 2015; Ohara et al. 2018; VERIFIED-R (abstract)
  [audits/2026-10-31_readout_fix_plan_and_trace_measure.md lines 102 to 107]).
  - Removed: the event kicks (ev_on_hz) and the set-2 outputs onto CA3. The draws for the removed outputs are made
    and discarded, as D16 did, so the other route draws stay put.
  - Kept: the EC5(G) relay input, the output to ECi (p 0.20, 16 mV), the R1 background when r1_background is on, and
    the 0.5 Hz off kicks when R1 is off. No ECi output onto them (D16).
- **Departure (declared).** Layer Vb neurons in LEC and MEC innervate layer Va and layers II and III (Witter 2017,
  citing Onodera 2016; Ohara 2018; VERIFIED (full text) and VERIFIED-R). That Vb-recipient layer II cells overlap with
  the CA3-projecting cells, so that recall re-enters the hippocampus (the "big loop"), is an inference, not stated in
  the text read. The split removes that excitatory loop. Bringing it back at LEC-like unitary sizes is a later,
  separate item.
  - Tsao, Moser and Moser 2013 report LEC object-trace cells ("Traces of experience in the lateral entorhinal
    cortex"; VERIFIED (record); qualitative claim VERIFIED-R (abstract); no rates used), which suggests a memory-like
    output in LEC.

**7.3 Consequences of the split (each stated before any run).**
- **Reader at read:** no change in construction. During cues the reader saw no event drive before either. Only the
  set-2 loop disappears, so "loop intact" equals "loop cut" by construction. L2 becomes 1.0 and is reported, not
  informative. L1, L3, L4 and both after-discharge forms still apply.
- **Turn-on (D30 method, D32 item 8):** the curve of hit against realised per-cell ensemble drive depends on the
  route and the reader, not on set 2. It must still be re-measured, because the frozen state differs (fewer plateaued
  cells, lower ensemble rates).
  - Expect the lived read drive per ensemble cell to fall below D27r's 6.2 to 6.5 Hz (SHOWN TUNING_LOG D30 line):
    only about 10% of ensemble cells (p*) now carry a BTSP trace from one exposure.
- **R1, D32 and D34:**
  - Unchanged: sigma, r_spont, J_E, J_I, the numeric D0, G_bg and kappa_bg (single reader cell, same constants).
  - The sensor "waking rate outside own events" keeps its definition. With no event drive it now just excludes some
    undriven windows; both versions are reported.
  - **W9 keeps its definition and its band.**
- **Test 7:** the "event cells" layer is the reader (0.05 to 20 Hz). ELI are inputs, not tested (like EC).
- **ECi:** loses its 40 Hz event-window drive from the event cells. Prediction: ECi in event windows at or under
  60 Hz (now 79 to 124 Hz, an open D16 property, SHOWN TUNING_LOG line 726).
- **Code readings:** a0/route.py line 93 finds event windows through ev_drive > ev_off_hz. Under D36 the event
  schedule is read from the ELI drive. This is a builder reading, logged before any run.
- **D11:** the D36 version needs its own D10 record before any read score.

### 8. D. Which results lose their baseline

| Result | Status under D36 | Why |
|---|---|---|
| D10, D15, D15s, D16 (older versions) | records stand; not baselines for D36 (D11) | different version |
| D18, D20 (decomposition), D21 (outcome) | **lose** | deterministic plateaus in all ensemble cells; 40 Hz ensembles; STDP increments at 42 Hz |
| D19 | **keeps** | kernel-level single cell; the trigger forced to thr 1; no set 2 |
| D20 C0, C3 and D21 item 3 (single-cell gate) | **keep** | text and kernel checks |
| D22 | chunked-build identity keeps; timing **partly** (rates re-measured with factor F) | +2 to 3% synapses, +9,000 sources |
| D23 | sizes keep; cell limit and test 9 time limits **amended** (items 3.3, 14) | new cells |
| D24, D24a-rev, B01 selection | **loses its basis** (H1 to H6, cue means, ensemble/other at days 1 and 2 measured with the old set 2); not re-tuned; re-checked (R6) | ensemble drive feeds recurrence and inhibition |
| D25, D26, D27, D28 | not run; declarations stand; L2 is read as trivially 1 under the split | |
| D27r | **loses** | learning at S10c with the old set 2 |
| D29 (ii), (i) | **lose** (descriptive of the old operating point) | coincidence offset at 40 Hz ensembles |
| D30 | **loses** as a baseline; method keeps | frozen state differs; loop removed; pre-R1 reader |
| D31 (a) | re-done for the D36 bases; D31 (b), (c) keep (rule units) | |
| D32 single-cell checks; D34 (r1-i), (r1-ii), (e); D35 (c), (e) | **keep** | reader and unit checks, independent of set 2 under the split |
| D34 (f), D35 (f') G_ref,S 15.89, G_ref,I 5.15, r_I,ref 16.80 | **lose** | measured on 4 Hz ensembles |
| D35 (g') PASS | **loses** | computed from (f') |
| D35 (h'), (h') diagnostic | records stand; **re-run** with the new kappas, with the P-A hand-back and independent seeds | its kappa_S and kappa_O1 come from (f') |
| D33 item 11 and D31 item 11 predictions | stand as made, marked "pre-D36" where they depend on set 2 (CA3 and CA3i rates, ensemble/other, cue means); new ones declared before the pilot | |

### 9. D. Order of re-checks (each starts after the previous record is committed and reviewed)

- **R0. Literature (done 2026-11-01, audits/2026-11-01_d36_R0.md, O8).** Identifiers and numbers verified, 12
  corrections folded into this entry; p* settled at 0.10 (DERIVED); set 1 left unchanged (item 13.2). Open for later
  entries, not for D36: in-field rates of LEC object and trace cells (Deshmukh 2011 figure panels; Tsao 2013 full
  text) and the LEC and MEC shares of the 3,750 PP synapses (Amaral primary), both NOT VERIFIED and not used as
  numbers here. No number may be replaced after code exists.
- **R1. Positive control, kernel.** The D19 harness through the D36 kernel. If the kernel source is unchanged (ELI as
  sources, thresholds as data), this is a version-hash identity. Otherwise D19's G1 to G3 rows are re-run.
- **R2. Positive control, circuit.** D10 items 1 to 7 and D11 on the D36 version at 800 cells, R1 off, seeds 101 to
  110, plasticity-off condition, plants at cap, arms A, B, C.
  - Prediction: arm A passes both halves, P about 0.75. A2 and A3 hold, P about 0.85.
  - Hold rule as D32 item 7: an A2 or A3 failure stops D36 and goes to the owner.
  - It shows the reader and route are alive after the split, before anything is calibrated. It does not depend on p*.
- **R3. Build identity.**
  - B1a: switch off equals D21 w1_s101_B and w1_s101_T (every probe, level and window record).
  - B1b: switch off equals B01's seed-101 days 1 to 4 summary to every stored digit.
  - B1c: switch on with the event schedule emptied gives every existing cell's state hash after one lived day equal
    to the base (proves ELI never touches the kernel stream).
  - B2: counts. 9,000 sources; K per ensemble cell inside Binomial(1,000, 0.25) 99.9% bounds; no ELI synapse onto a
    non-ensemble cell; the reader's set-2 outputs absent.
  - B3: single-cell PSP peak 0.30 mV +/- 2% from one w_lec arrival.
  - B4: in-event arrival rate = n_i x r_on within 2% over 100 s; outside events, exactly 0.
  - B5: scan check. A single cell driven by its own Poisson input over 2,000 windows of length T_ref plateaus with a
    frequency inside the 99% binomial interval of p* 0.10: 200 +/- 2.576 x sqrt(2,000 x 0.1 x 0.9) = 200 +/- 34.6,
    so 165 to 235 windows (0.083 to 0.118) (MINE).
  - B6: thr written by the build equals a recomputation.
- **R4. Calibration of r_on** (item 5, seeds 101 and 102).
- **R5. Held-out targets at 800 cells** (T1 to T4, seeds 103 and 104), with plateau fraction, plateau cells per group,
  onsets and W per plateau reported.
- **R6. S10c held-out and B01 re-check:**
  - T1-S, T2, T3 on B01 plus D36, seeds 101 and 102;
  - in the same runs, B01's H1 to H6 on days 1 and 2, not re-tuned;
  - a fail stops and goes to the owner (D24 item 8 stands: no new grid).
- **R7. (f') on the D36 operating point:** D35 item 3 protocol unchanged (R 8, seeds 101 and 102 set the values, 103
  held out).
- **R8. (g') on seed 103**, the D35 limits unchanged.
- **R9. (h') as D31 declares:** P-A hand-back included, independent seeds per run (the diagnostic form), new kappas.
  Its result is the input to the owner's 6-day window question.
- **R10. The 800-cell settling pilot**, D31 item 8 (d).
- **Then, outside D36:** D10 on the new reader with the package (D32 item 7), M1 and the rest of D33. A learning
  test on D36 is its own later entry (see item 15 for the recommended design).

### 10. D. Cost

No cost line depends on p*: the trigger threshold is data, and plateau counts do not change run time. R0 is done at
0 EUR.

Rates and their sources:
- 800-cell one-day run: 73 s upper bound (SHOWN D34 item 11).
- D21 at 800 cells: B 239 s, T 154 s (SHOWN D27r item 5).
- (f'): 144 runs in 18 min on neura-1, about 0.08 EUR (SHOWN TUNING_LOG (f') line).
- 105.85 simulated s per lived day (SHOWN D33 item 10).
- S10c wall s per simulated s: PC 4.011, neura-1 5.054 (SHOWN D22).
- neura-1: 0.2452 EUR/h plus 7 min setup (SHOWN D23 item 9).
- D36 overhead factor F (ESTIMATE): 1.1 to 1.4 at 800 cells, 1.05 to 1.2 at S10c. The 9,000 sources draw about
  9,000 x 4,000 = 36 M uniforms per simulated second if they draw every step; synapse events are small. F is
  measured in a 1% dry run and re-stated at launch.

| Step | Arithmetic | PC wall | Cloud |
|---|---|---|---|
| R0 | done | 0 | 0 |
| R1 | hash, or D19's 2 to 3 min (SHOWN D19 item 6) | at most 3 min | 0 |
| R2 | 1,566 sim s per seed (SHOWN D33) x 0.3 to 0.69 wall s per sim s x F (1.1 to 1.4) = 517 to 1,513 s; 10 seeds in one wave at 0.25 GB each | 9 to 25 min | 0 |
| R3 B1a | 239 and 154 s in parallel | 4 min | 0 |
| R3 B1b | 4 x 105.85 x 4.011 = 1,698 s, one 2.2 GB job, beside the rest | 28 min | 0 |
| R3 B1c to B6 | 73 x 1.4 = 102 s plus single-cell seconds (B5: 2,000 windows x 5 s = 10,000 sim s of one cell) | 2 min | 0 |
| R4 | 8 steps x 73 x F (80 to 102 s), 2 seeds in parallel = 640 to 816 s | 11 to 14 min | 0 |
| R5 | 4 lived days x 73 x F = 321 to 409 s, 2 seeds in parallel | 6 to 7 min | 0 |
| R6 | 4 x 105.85 x 4.011 x F (1.05 to 1.2) = 1,783 to 2,038 s, 2 jobs | 30 to 34 min | 2,038 x 1.26 + 420 = 2,988 s = 50 min, 0.20 EUR |
| R7 | 144 x 73 x F = 11,563 to 14,717 CPU s; 15 waves of 10 x 80 to 102 s | 20 to 26 min | 18 x F + 7 = 27 to 32 min, 0.11 to 0.13 EUR |
| R8 | analysis | seconds | 0 |
| R9 | the diagnostic took 4 min on neura-1 (SHOWN) | about 5 min | 0.02 EUR |
| R10 | 8 x 80.3 (SHOWN D33) x F = 707 to 899 s | 12 to 15 min | 0 |

- **PC total (MINE):** 3 + 25 + 4 + 2 + 14 + 7 + 34 + 26 + 5 + 15 = **135 min**, upper values, with B1b's 28 min
  overlapping. About 2.3 h of wall time, 0 EUR.
- **Placement:** by the owner's rule (PC unless the cloud saves at least 20 min), every step is PC if the 70% RAM cap
  allows 10 jobs at 800 cells and 2 at S10c. The PC was at 70 to 75% RAM from its own apps on 2026-11-01 (SHOWN
  TUNING_LOG). If that repeats, R6, R7 and R9 move to neura-1 under CS1 to CS8.
- **Worst case if all three move:** 0.20 + 0.13 + 0.02 = **0.35 EUR**, about 0.5 EUR with retries (MINE), within the
  remaining budget (O7; SHOWN D33: 7.16 to 8.16 EUR left before later spend).
- Time is re-checked at launch with the measured F.

### 11. E. Predictions (ESTIMATE, before any code or run; each scored MATCHED or MISSED)

| Measure | Prediction |
|---|---|
| R2 D10 arm A passes both halves at 800 cells | P about 0.75 |
| R3 build checks pass on the first try | P about 0.75 (B1c, stream isolation, is the likeliest miss) |
| Calibrated r_on inside [1, 5] Hz | P about 0.8; value 2.5 to 4.5 Hz, P about 0.6 |
| T1 at 800 cells, held-out seeds 103 and 104, both IN 5 to 7 Hz | P about 0.75 |
| T1-S at S10c, both seeds IN | P about 0.5 (B01's inhibition differs; D27r's lived 6.3 Hz per cell suggests the range is reachable) |
| T2: ensemble waking mean, world 1 days 1 and 2, IN 0.5 to 2.0 Hz (800 cells) | P about 0.8; value 0.75 to 1.1 Hz, P about 0.6 |
| T2 at S10c, IN 0.5 to 2.0 Hz | P about 0.65 |
| Ensemble waking mean, nursery day 2 (800 cells, reported) | 0.55 to 0.75 Hz, P about 0.65; below 1 Hz, P about 0.8 |
| T3 share at most 0.50, both sizes | P about 0.85; value 0.25 to 0.45 |
| T4 non-ensemble day-1 rate within 10% of the base | P about 0.7 |
| Plateau fraction per own event window in ensemble cells | 0.05 to 0.18 over windows, mean 0.08 to 0.13, P about 0.85 |
| Plateau cells per own event, per group | mean 0.8 to 1.6 at 800 cells, 8 to 16 at S10c, P about 0.8 |
| Groups with no plateau cell in an own event at 800 cells | 0.20 to 0.40 of events, P about 0.75 |
| Plateaus outside own events, and in non-ensemble cells | exactly 0 (P about 0.97) |
| Plateau onset, median time after window start | over 1 s, P about 0.8 |
| EC(P) W per plateau cell at window end, before scaling | 2.05 to 2.14 x w0, P about 0.7 |
| Set-1 pair-STDP net in non-plateau ensemble cells per window | 0.02 to 0.12 x w0, P about 0.6 |
| ECi in event windows, day 1 | at or under 60 Hz, P about 0.8 |
| B01 still passes H1 to H6 on days 1 and 2 | P about 0.55 |
| (f'): ensemble G_I median closer to the other cells' (gap under half of 1.73 against 2.79) | P about 0.65 (fewer plateau cells than in the draft, so a smaller after-effect) |
| (g') on seed 103 passes | P about 0.7 |
| (h') H pairs with hand-back recovered within 20% by day 6 | P about 0.35 (a single-cell property that D36 does not change, beyond kappa_S) |
| Settling pilot closes S3 to S6 | P about 0.6 |

### 12. E. What D36 cannot claim

- Any recall, read score or licence (D11); the D36 version has no D10 record until R2 passes.
- Any one-exposure memory: carriers are 1.2 (800) and 12 (S10c) per group against a floor of 100 to 150 (item 6.5).
- That K, r_on or p_in are measured. K is a derived range. r_on is calibrated inside an assumed bracket, because LEC
  object-cell peak rates are NOT VERIFIED. p_in is a cost choice, about 0.25 against a likely few percent.
- That plateau statistics are emergent: p* is imposed through thr (departure (b')). p* is DERIVED from CA1 data
  (Priestley 2022); no CA3 per-pass rate exists in the text read, and CA3 is likely at or below it.
- That p* follows familiarity: it is held at the first-novel-exposure value for all windows, which overstates plateaus
  on repeated events.
- That the split is anatomy: it is a modelling separation that removes the big loop.
- That the rest of the input is at biology. Set 1 (EC place, jump 4.5 mV, peak 0.73 mV) is still 2.4x the PP unitary
  value (item 13.2). There is no feedforward inhibition from LEC. Event responses are not gated by place (Moita et al.
  2003: place cells respond to the conditioned tone only inside their field, VERIFIED-R (abstract); response
  fractions not used). There is no LEC input to DG. Each is a named later item, not part of D36.
- That held-out T1 at 800 cells tests biology; it tests whether the calibration generalises across seeds. The
  informative rows are T1-S, T2, T3, T4 and the plateau rows.
- Anything about the package's 6-day window (the owner's question waits until R9).

### 13. E. Declared numbers, items it changes, and set 1

**13.1 Changes to earlier items.**
- D14 item 3, event-cell row: outputs "set 2 to ens(G)" removed; "external drive" removed. The population is renamed
  reader RD(G).
- D4/D14 set 2: source ELI(G); p_ev_ca3 0.75 becomes p_in 0.25 from 1,000 sources per group; jump w_ec_ca3 4.5 mV
  (shared value) becomes a new w_lec 1.85 mV; set 2 no longer uses ev_on_hz 40.
  - ev_on_hz and w_ev_in stay only for the turn-on probe's external drive (a0/route.py turn_on).
- D18 item 1: "trigger 0.5 x n_set2 x ev_on_hz x 50 ms" replaced by item 6.3; departure (b) replaced by (b').
- D23 item 4: cell limit 14,000 at 800 cells and 24,000 at S10c, for D36 versions only. D23 item 5 (test 9): time
  limits re-stated from R3's measured F, before any counted run.
- D24 set-2 row: about 16,200 synapses becomes 270,000.
- D32 item 4 and W9: definitions unchanged; read as "reader cells".
- D33 item 10: every cost x F. D33 and D31 item 11: set-2-dependent predictions marked "pre-D36".
- D35 item 3: (f') outputs re-measured (R7).
- **Unchanged:** every cell constant, set 1, set 3, set 4 and their rules, the BTSP constants and cap 3, the D21
  gate, the route weights and relay rule, R1 values, the package rules and gates, every TESTS_DECLARED threshold.

**13.2 Set 1 is not brought to biology inside D36 (R0 section 5).**
- Set 1 now: p_ec_ca3 0.15, jump 4.5 mV, peak 0.73 mV (2.4x the PP unitary 0.30 mV), 193 EC synapses per CA3 cell, 9
  active per place at 40 Hz; in-place drive 9 x 40 x 0.0225 = 8.1 mV, tonic 184 x 0.5 x 0.0225 = 2.07 mV (MINE on
  SHOWN cpm/circuit.py and cpm/encoder.py).
- Reasons for leaving it:
  1. Set 1's outputs are already in range: all CA3 0.70 Hz, non-ensemble 0.20 to 0.22 Hz (IN against 0.50 +/- 0.78 Hz),
     cue fractions inside 5 to 30% under B01. The owner's targets are on outputs, and set 2 is the part that is OUT.
  2. Changing two input sets at once confounds the D36 checks: a T1 to T4 miss could not be assigned to either.
  3. A set-1 change almost surely needs a B01 re-tune (at constant mean, the shot-noise variance per unit mean falls
     about 2.4x, so fewer threshold crossings), which D24 item 8 does not allow inside D36, and it would void the
     B01, D10 and D15 baselines together with D36's.
  4. Calibrating twice is cheap: R4 plus R5 is about 17 to 21 min of PC time at 0 EUR (MINE from item 10).
  5. The biology for set 1 is thinner than for set 2: the MEC share of the 3,750 PP synapses and MEC in-field rates
     are NOT VERIFIED (no population grid peak rate found in Diehl et al. 2017), so a "biological" set 1 would rest on
     ASSUMPTIONS for count and rate.
- **Binding line:** r_on is calibrated on the current set 1 (w_ec_ca3 4.5, p_ec_ca3 0.15, 40 Hz encoder). If a later
  set-1 entry changes any of these, r_on must be re-calibrated (R4) and the held-out targets re-checked (R5) before
  any use of r_on.
- Set 1 is its own later entry (after D36 R5), designed at constant mean (0.30 mV unitary, 8.1 mV per unit W kept),
  with a literature step first for MEC grid-cell in-field rates and the MEC share of PP synapses on CA3, and with
  B01's H1 to H6 and G1 / W3 as its targets.

### 14. E. New fields

n_eli 1,000; p_eli_ca3 0.25; w_eli_ca3 1.85; r_eli_on (calibrated, R4); r_eli_off 0; **btsp_p_star 0.10** (declared
range 0.04 to 0.17, DERIVED, Priestley 2022); btsp_t_ref (from the world-1 schedule, logged at build); thr per cell
(build, after R4); set1_ref_for_r_on (the set-1 values in item 13.2, so a later change is detected).

### 15. Recommendation for the later learning test (not part of D36's build)

Text only. This is the auditor's recommendation for a separate later entry. Nothing here is built, run or gated by
D36.

**15.1 What biology gives for repeats (VERIFIED (full text), R0 section 4).**
- Fields form over several passes, not one: Priestley first-field trial mean about 6 in novelty, accumulation tau 3.9
  trials (familiar) and 6.4 (novel); Grienberger mean 22.6 laps before onset over sessions of 56 to 140 laps; Bittner
  2017 natural inductions 1.4 plateau laps.
- The per-pass rate falls as the representation forms (Grienberger Fig 6, a proposed scheme; Milstein eq. 20, plateau
  probability falls with population activity; Priestley, BTSP share decays over days). A constant p* over repeats
  overstates carriers.

**15.2 Arithmetic (MINE; ASSUMPTION: the hazard decays like Priestley's novel accumulation, p_k = p0 x e^(-(k - 1) / 6.4)).**
- Expected plateaus per cell after n passes: S(n) = p0 x (1 - e^(-n / 6.4)) / (1 - e^(-1 / 6.4)), with
  1 - e^(-1/6.4) = 0.1447. n = 5: 3.75 p0; n = 10: 5.46 p0; n infinite: 6.91 p0.
- Fraction carried (at least one plateau, Poisson): 1 - e^(-S).

| p0 | passes n | S | fraction carried | carriers at 120 per group (S10c) | at 240 | at 300 |
|---|---|---|---|---|---|---|
| 0.10 | 1 | 0.10 | 0.095 | 11 | 23 | 29 |
| 0.10 | 5 | 0.375 | 0.31 | 38 | 75 | 94 |
| 0.10 | 10 | 0.546 | 0.42 | 51 | 101 | **126** |
| 0.10 | infinite | 0.691 | 0.50 | 60 | 120 | 150 |
| 0.15 | 10 | 0.819 | 0.56 | 67 | 134 | 168 |
| 0.04 | 10 | 0.218 | 0.20 | 24 | 47 | 59 |

- Optimistic bound, constant hazard at p0 0.10: 10 passes give 1 - 0.9^10 = 0.65 (78 of 120); 100 of 120 needs
  ln(1 - 100/120) / ln 0.9 = 17.0 passes.

**15.3 Recommended design.**
1. **Both repeats and size.** S10c cannot reach the floor by repeats alone: under the decaying hazard its 120 cells
   per group cap carriers at 0.50 x 120 = 60 even with unlimited passes.
2. **Repeats: 8 to 12 own-event passes** of the same event at the same place, about one to two of Priestley's novel
   tau, where 1 - e^(-8/6.4) = 0.71 to 1 - e^(-12/6.4) = 0.85 of the asymptotic carriers have formed. Spread them over
   at least 2 lived days, so the familiarity decay is real and not only within a session.
3. **Size: at least 240 to 300 ensemble cells per group** (2x to 2.5x S10c; CA3 about 16,000 to 20,000 cells at the
   same 1.5% ensemble fraction), giving 101 to 126 expected carriers at p0 0.10 and 10 passes.
4. **Size against the low end too.** At p0 0.04 even 300 cells give 59 carriers. Report the expected-carrier curve for
   p0 0.04 to 0.17 before running, and treat a result at p0 0.04 as below the floor by design.
5. **Count carriers, not only recall.** Record per group the realised number of plateaued ensemble cells (a build fact
   under (b')), so a miss splits into "too few carriers" and "carriers did not read".
6. **Keep a one-exposure arm as a reported, not gated, control.** Its expected 12 carriers per group at S10c (29 at
   300) make it an honest below-floor control, consistent with biology, where one-shot plateau storage is occasional.
7. **p* in that test** should follow familiarity (0.10 on the first novel exposure, falling toward 0.04 to 0.07), not
   stay fixed as in D36. Whether a departure-(b) comparison arm is added stays open for that entry (O2 remainder).
8. **Cost** is not measured at 2x to 2.5x S10c. Order of magnitude only (ESTIMATE): 2 lived days x 105.85 sim s x
   4.011 wall s per sim s = 849 s per seed at S10c size; at 2x to 2.5x size the per-sim-s cost scales by 2x to 2.5x if
   the in-degree is kept, or 4x to 6.25x if the connection probability is kept, so about 1,700 to 5,300 s (28 to 88
   min) per seed on the PC. The builder states the real figure from D22's measured rates, scaled by size and
   re-measured in a dry run, before any launch.

### 16. Owner decisions (as recorded, TUNING_LOG 2026-11-01)

| # | Decision | Recorded |
|---|---|---|
| O1 | Split the event cells (input ELI, reader RD) | **approved: split** |
| O2 | p* | **settled by R0: p* 0.10 (range 0.04 to 0.17), DERIVED from Priestley 2022**; consequence stated (item 6.5); later-test design recommended (item 15); a departure-(b) arm, if any, belongs to the later learning entry |
| O3 | Band and days for the ensemble waking mean | **approved: 0.5 to 2.0 Hz on world 1 days 1 and 2**; nursery reported |
| O4 | r_off 0 (decomposition) | **approved** |
| O5 | Cell-limit amendments (14,000 and 24,000) and the test 9 re-statement | **approved** |
| O6 | p_in 0.25 (N_in 1,000) as the cost choice | **approved** |
| O7 | Money and time: about 2.3 h PC at 0 EUR; up to about 0.35 to 0.5 EUR if R6, R7, R9 move to neura-1 | **approved** |
| O8 | R0 literature step before code | **done** (audits/2026-11-01_d36_R0.md) |
| O9 | If T1-S misses at S10c | **approved: stop and report; decide then** |
| O10 | Stop rule if the r_on bracket fails | **approved: stop and come back** |
| Set 1 | Bring set 1 to biology inside D36? | R0: **no**, reasons in item 13.2; r_on bound to the current set 1 |

### Sources

| Source | DOI | PMID | Used for | Tag |
|---|---|---|---|---|
| Perez-Rosello T et al. 2011, J Comput Neurosci 31:159-182 | 10.1007/s10827-010-0303-y | 21207127 | PP unitary 0.3 +/- 0.1 mV (0.1 to 0.8); half-width 46.1 ms (Table 2) | VERIFIED (full text) |
| Amaral DG, Ishizuka N, Claiborne B 1990, Prog Brain Res 83:1-11 | 10.1016/s0079-6123(08)61237-6 | 2203093 | primary source of the 3,750 PP synapses | VERIFIED (record); number VERIFIED-R via Treves and Rolls |
| Treves A, Rolls ET 1992, Hippocampus 2:189-199 | 10.1002/hipo.450020209 | 1308182 | up to 3,750 PP synapses per CA3 cell (citing Amaral 1990) | VERIFIED-R [set2_literature] (secondary); record VERIFIED |
| Deshmukh SS, Johnson JL, Knierim JJ 2012, Hippocampus 22:2045-2058 | 10.1002/hipo.22046 | 22987681 | LEC median 0.6 Hz; 28 of 127 object-related | VERIFIED (full text) |
| Keene CS et al. 2016, J Neurosci 36:3660-3675 | 10.1523/JNEUROSCI.4368-15.2016 | 27030753 | LEC 2.08 Hz in sampling; MEC 3.07 Hz; 14.6% identity-selective | VERIFIED-R [set2_literature] |
| Deshmukh SS, Knierim JJ 2011, Front Behav Neurosci 5:69 | 10.3389/fnbeh.2011.00069 | 22065409 | LEC object cells (qualitative; figure rates not used) | VERIFIED-R [set2_literature]; record VERIFIED |
| Komorowski RW et al. 2013, J Neurosci 33:8079-8087 | 10.1523/JNEUROSCI.5458-12.2013 | 23637197 | CA3 median peak 7.0 Hz in object sampling: its dorsal comparison group (Table 1); the paper is about ventral CA3 | VERIFIED-R [set2_literature]; record VERIFIED |
| Mizuseki K et al. 2012, Hippocampus 22:1659-1680 | 10.1002/hipo.22002 | 22367959 | CA3 RUN 0.50 +/- 0.78 Hz; in-field 5.12 and 7.1 Hz | VERIFIED (full text) |
| Bittner KC et al. 2017, Science 357:1033-1036 | 10.1126/science.aan3846 | 28883072 | 1.4 (n 7) and 5.1 (n 20) plateau laps; 0.1 Hz before plateau; vehicle ramp 6.2 mV | VERIFIED (full text) |
| Bittner KC et al. 2015, Nat Neurosci 18:1133-1142 | 10.1038/nn.4062 | 26167906 | 78 of 219 in-field laps with plateau; new-field ramp 0.8 to 6.9 mV, 12.7 Hz; EC3 dependence | VERIFIED (full text) |
| Grienberger C, Magee JC 2022, Nature 611:554-562 (correction 612:E8, PMID 36380038) | 10.1038/s41586-022-05378-6 | 36323779 | 20 to 25% of CA1 forming fields per session; single-lap onset; laps per session | VERIFIED (full text) |
| Priestley JB, Bowler JC, Rolotti SV, Fusi S, Losonczy A 2022, Neuron 110:1978-1992.e6 | 10.1016/j.neuron.2022.03.026 | 35447088 | geometric first-field mean 6 trials; tau 3.9 and 6.4; BTSP-like share near 60% then below 40%: **p* 0.10** | VERIFIED (full text) [2026-11-03: the inputs are VERIFIED; p* 0.10 itself is DERIVED (1/6 x 0.6), see the p* and h history below; fact F0100] |
| Milstein AD et al. 2021, eLife 10:e73046 | 10.7554/eLife.73046 | 34882093 | 0.0075 per s basal, 0.035 per s goal; 300 ms plateau, 500 ms refractory | VERIFIED (full text) |
| Li Y, Briguglio JJ, Romani S, Magee JC 2023, bioRxiv (text read); published as Cell 187:6804-6819.e21 (2024), title differs | preprint 10.1101/2023.05.30.542781; Cell 10.1016/j.cell.2024.09.041 | 39454575 (Cell) | 14 of 185 CA3 cells with natural plateaus; 66 of 78 induced | VERIFIED (full text of the preprint) |
| Dorian CC, Taxidis J, Arac A, Golshani P 2026, Nat Commun | 10.1038/s41467-026-71503-y | 41963333 | plateau-like events 0.76%; about 8% preceded a field | VERIFIED-R [a1_gap_literature]; record VERIFIED |
| Balind SR et al. 2026, Sci Adv | 10.1126/sciadv.aec6015 | 42600010 | CA3 plateaus "only occasionally" form fields | VERIFIED-R [a1_gap_literature]; record VERIFIED |
| Witter MP, Doan TP, Jacobsen B, Nilssen ES, Ohara S 2017, Front Syst Neurosci 11:46 | 10.3389/fnsys.2017.00046 | 28701931 | layer II to DG, CA2, CA3; layer III to CA1, subiculum; Vb to Va, II, III | VERIFIED (full text) |
| Knierim JJ, Neunuebel JP, Deshmukh SS 2014, Phil Trans R Soc B 369:20130369 | 10.1098/rstb.2013.0369 | 24366146 | LEC as the item side (title) | VERIFIED (record); claim VERIFIED-R |
| Tsao A, Moser MB, Moser EI 2013, Curr Biol 23:399-405 | 10.1016/j.cub.2013.01.036 | 23434282 | LEC object-trace cells (qualitative) | VERIFIED-R (abstract); record VERIFIED |
| Moita MA et al. 2003, Neuron 37:485-497 | 10.1016/s0896-6273(03)00033-3 | 12575955 | event responses gated by place (later item) | VERIFIED-R (abstract) [ensemble_rate_report]; record VERIFIED |
| Diehl GW et al. 2017, Neuron | 10.1016/j.neuron.2017.03.004 | 28343867 | no population grid peak rate found (set-1 reason 5) | VERIFIED (full text searched, R0) |
| Naber PA, Lopes da Silva FH, Witter MP 2001, Hippocampus 11:99-104 | 10.1002/hipo.1028 | 11345131 | in-register re-entry loops (reader route) | VERIFIED-R (abstract) [readout_fix_plan]; record VERIFIED |
| Tamamaki N, Nojyo Y 1995, J Comp Neurol 353:379-390 | 10.1002/cne.903530306 | 7538515 | topographic CA1 and subiculum to EC deep layers | VERIFIED-R (abstract) [readout_fix_plan]; record VERIFIED |
| Kloosterman F et al. 2003, Eur J Neurosci 18:3037-3052 | 10.1111/j.1460-9568.2003.03046.x | 14656299 | deep to superficial EC transmission | VERIFIED-R (abstract) [readout_fix_plan]; record VERIFIED |
| Surmeli G et al. 2015, Neuron 88:1040-1053 | 10.1016/j.neuron.2015.10.041 | 26606996 | hippocampal input to layer 5b | VERIFIED-R (abstract) [readout_fix_plan]; record VERIFIED |
| Ohara S et al. 2018, Cell Rep 24:107-116 | 10.1016/j.celrep.2018.06.014 | 29972772 | layer Vb to Va, III and II | VERIFIED-R (abstract) [readout_fix_plan]; record VERIFIED |
| Luboeinski J, Tetzlaff C 2021, Commun Biol 4:275 | 10.1038/s42003-021-01778-y | 33658641 | floor: about 100 neurons too small for completion | VERIFIED-R [a1_gap_literature]; record VERIFIED |
| Kopsick JD et al. 2024, J Comput Neurosci 52:303-321 | 10.1007/s10827-024-00881-3 | 39285088 | floor: assemblies under 150 do worse | VERIFIED-R [a1_gap_literature]; record VERIFIED |

---

## D36a (2026-11-01, declared before any code or run of it; no recall score): arm B recorded as a structural FAIL and R2's pass rule amended to arms A and C; p* re-settled from printed numbers at 0.021 per ensemble cell per first own-event window (denominator stated); the BTSP trigger becomes a per-cell stochastic plateau rate modulated about 2x by own input, no AND gate; scale options for carriers (B4) brought to the owner before R3

**Tags.**
- **PRINTED**: verbatim in the paper, at the location given in audits/2026-11-01_d36_B1_literature.md (B1 lit),
  whose row label (P1 to P11, S1 to S6, D1, D2, G1 to G6, M1 to M4, L1, B1 to B6, W1 to W4, Z1 to Z5) is cited. Not
  re-read here.
- **DERIVED**: arithmetic on PRINTED numbers, shown.
- **MINE**: my arithmetic on project values or declared choices, shown.
- **ESTIMATE**: a forecast or a reviewer's estimate, with inputs stated.
- **NOT VERIFIED**: no printed source found or read.
- **OWNER-READ PRINTED**: printed in the paper as read in full text by the owner and relayed verbatim by the
  coordinator on 2026-11-01 (Guzman 2016 only). The owner's own derived rule is tagged DERIVED.
- Project measurements are cited as **SHOWN [file]** (as in D36), a value in a committed project record.

**Owner decision (TUNING_LOG 2026-11-01, line 901), verbatim.**
"Approve A and B now, text only. C deferred; D folded into R4/R5 as a reported row. Provenance corrections: Priestley:
the paper prints <40% BTSP-like fields (about 60% first novel exposure), field accumulation tau 3.9 laps familiar and
6.4 novel, and a place-coding fraction 0.13 to 0.27. The 0.015 per first novel lap and about 0.08 per 30-lap block are
our reviewer's estimates from its data, not printed values. Tag them ESTIMATE, not OWNER-VERIFIED. They are consistent
with a hazard that decays over the block (0.015 x sum of exp(-n/6.4) is about 0.10), not a constant one. Re-read the
paper in the B1 literature pass and settle p* from printed numbers. 'About 10 own-ensemble inputs per member' is our
inference from Guzman 2016, not a printed figure. Keep it NOT VERIFIED. For B2: use a per-cell stochastic plateau rate
at the corrected p*, modulated about 2x by own input (Bittner 2015). No AND gate. Add B4: since carriers fall to about
0.2 per event at 800 cells and about 2 at S10c, lay out the scale options with numbers (carriers per memory, cost,
time): a declared small-brain compensation of p*, a larger network, or memories built over repeats. Bring them to me
before R3."

Labels. Amendment parts are written **Part A, Part B1 to B4, Part D, Part E**. D36's build checks keep their names
(**check B1 to B8**). Primed names (check B5', B6') are the replacements declared here.

### 0. Summary

- **Part A.** Arm B of R2 is recorded as a structural FAIL. R2 passes on arms A and C (both PASS in both halves,
  SHOWN TUNING_LOG line 896). This is a post-run change to a declared rule, approved by the owner. D10 itself
  predicted "Arm B ... FAIL, certain" before any D10 run. The CA1 decoder stays unlicensed. Arm B's redesign (C) is
  deferred.
- **Part B1.** p* = **0.021** per ensemble cell in the first own-event window of a memory (DERIVED: 0.6 x 0.24 x
  0.145), range **0.017 to 0.025**. Its denominator is cells that respond to the event, drawn without regard to
  whether they will code. The CA3 low side is **0.006 to 0.013**. The value falls over later windows as the pool of
  future coders drains. It replaces D36 item 6.2 (p* 0.10, range 0.04 to 0.17).
- **Part B2.** Each eligible, not-yet-formed ensemble cell gets a stochastic plateau rate of 0.145 per window at
  T_ref, multiplied by an own-input factor (exponent 2.26, clipped to 1/2.24 to 2.24). A cell is eligible for a
  memory with probability 0.144 (fixes B1 lit's model trap). There is no count threshold and no AND gate. Draws come
  from their own generator. The kernel's trigger line changes from a count threshold to a scheduled onset step.
- **Part B3.** D36 items 0, 4, 6.2 to 6.5, 11 (plateau rows), 12, 14, 15, 16 (O2), the check B5 and B6 and the
  Priestley source row are replaced or marked.
- **Part B4.** At biological p*, one event gives **0.25** carriers per memory at 800 cells and **2.5** at S10c.
  Repeats alone cap at 1.7 and 17. The 100 to 150 floor needs about 700 to 1,050 cells per group with 30 repeats, or
  about 4,800 to 7,100 cells per group in one event. Options and costs are in section 5. **Recommendation:** 2x S10c
  (240 per group) with q compensated to 0.6 and 10 to 15 repeats, giving about 114 to 130 carriers. A biology-q arm
  at the same size (about 27 carriers) runs as a reported below-floor control. Owner decision.
  - **Completion check (Guzman 2016, section 5.8).** The model needs about 9 to 79 coactive set-3 inputs to fire a
    CA3 cell. The biological counts are 7.3 in vitro and about 3.3 in vivo. By the rule "own-ensemble inputs about
    3x inputs-to-fire", completion needs about 26 to 237 own inputs per member. The recommended option gives about
    11 to 13 among carriers, and 24 if all 240 ensemble cells fire. **No option in the table makes completion
    plausible by that rule.**
- **Part D.** R4 and R5 report the ensemble rate on event-only cues. Not gated.

### 1. Part A: arm B, R2's pass rule, and the D36 omission

**1.1 Record.** R2 (D36 version, 800 cells, seeds 101 to 110, plasticity off, r_on 2.5 Hz start value) gave this
(SHOWN TUNING_LOG line 896):
- arm A PASS in both halves, with the A2 and A3 hold;
- arm C PASS in both halves;
- arm B FAIL in both halves: planted correct 0 of 150 and 0 of 150, no answer on every cue.

Arm B is recorded as **FAIL (structural)**. It could not pass on this design at any r_on in D36's bracket.

**1.2 Ranked causes (from audits/2026-11-01_d36_armB_audit.md, which gives the evidence).**

| Rank | Cause | Key number | Status |
|---|---|---|---|
| 1 | The D10 S3b plant (ens(G) to A(P)) is too weak for an event-only cue to fire A(P) | about 1.16 planted inputs per A(P) cell at the 2.0 mV cap, so about 0.15 mV mean at 13 Hz against a 12.83 mV gap; 0 A(P) spikes in 1,200 D36 cues and in the pre-D36 D4b runs | CONFIRMED (data); sufficient alone |
| 2 | Under D36 at r_on 2.5 Hz, an event-only cue leaves ens(G) almost silent | 0.127 ensemble spikes per planted cue (0.035 Hz per cell); no place input, about 7 mV below threshold | CONFIRMED (data); nested in front of 1 |
| 3 | Own-ensemble recurrence too thin to amplify a weak ensemble | expected 1.1 own-ensemble inputs per member at 800 cells | MINE; contributes to 2 |
| 4 | CA1's answer threshold | effectively one spike; the same decoder reads 2,511 of 2,520 place cues (0.996) | RULED OUT |
| 5 | Harness or ELI fault | CA3 spikes only in ens(G); 47,387 ELI spikes in day-1 event windows (check B8); no traceback | RULED OUT (indirect) |
| gov. | D36 declared no arm B prediction | D36 item 9 (R2) and item 11 list arm A only | CONFIRMED (text) |

**1.3 R2's pass rule, amended.**
- Old rule: D36 item 9, R2 "arms A, B, C", each arm by D26 item 1 (v) on 101 to 105 and on 106 to 110.
- New rule: **R2 passes if arm A and arm C each pass on both halves (D26 item 1 (v)) and the A2/A3 hold holds.** Arm B
  is run and reported, and is not part of the pass. The same rule applies to any R2 re-run on a D36a version
  (section 3.6).
- **This changes a declared rule after a run.** It is owner-approved (line 901) and recorded here as such.
- **Why this is not goalpost moving:**
  1. The outcome was predicted, by arithmetic, before any D10 run. The positive-control declaration (section 4) says
     "Arm B (test 2 readout): FAIL, certain ... 1.2 x 13 Hz x 2 x 5 ms = 0.16 mV. A(P) cannot fire". D14 item 8
     agrees. The amendment brings R2 into line with what was already declared. It does not rescue a result that was
     expected to pass.
  2. The cause is the D10 plant path (rank 1), which D36 does not touch. Arm B failed in the same way on D4b, with an
     ensemble firing at 13 Hz.
  3. Nothing that arm B licenses is claimed. Arm B licenses only the CA1 decoder (test 2, its shuffled control, the
     Stage C comparison; D10 item 1, D26 item 2). That licence stays **not granted** on D36 and D36a, as on every
     earlier version.
  4. Arms A and C, the parts R2 is used for (reader and route alive after the split), passed under unchanged rules.
- **The CA1 decoder stays unlicensed.** No test-2 score may be computed on D36 or D36a.
- **Arm B's redesign (option C) is deferred** to its own later entry, with its own arithmetic and D10/D11 reasoning,
  when a learning test needs test 2. Candidates are listed in the arm-B audit section 6.

**1.4 The D36 omission, recorded.** D36 item 9 (R2) and item 11 should have carried "arm B FAIL, certain (D10 section
4; D14 item 8)". They did not. The omission is the D36 author's (this auditor's). Because of it, the owner's stop rule
fired on an outcome that was known in advance. Correction: item 11 gains the row "R2 arm B FAIL (structural), P about
0.99", dated 2026-11-01, entered after the run, and it is **not scored** as a prediction.

### 2. Part B1: p* from printed numbers

**2.1 Provenance corrections (owner, line 901; B1 lit section 1.2).**

| Item | Earlier tag | Corrected tag |
|---|---|---|
| Priestley: BTSP-like share below 40% on most days, nearly 60% on first novel exposure | VERIFIED (D36) | **PRINTED** (P7) |
| Priestley: accumulation tau 3.9 trials familiar, 6.4 novel | VERIFIED (D36) | **PRINTED** (P3); unit trials, one trial = one 3 m lap |
| Priestley: geometric first-field process, mean 6 | VERIFIED (D36) | **PRINTED** (P5), a simulation description matched to the observed mean |
| Priestley: place-coding fraction 0.13 to 0.27 | owner reading | **NOT VERIFIED** in B1 lit. Only Fig S1B points to it (P8) and the supplement could not be opened. Not used as a number |
| 0.015 per cell per first novel lap; about 0.08 per 30-lap block | OWNER-VERIFIED (arm-B audit) | **ESTIMATE** (the reviewer's, from the data) |
| D36's p* 0.10, "VERIFIED (full text)" in the Sources table | VERIFIED | **DERIVED** for denominator (b) only (section 2.3); not the model's denominator |
| D36's range 0.04 to 0.17 | DERIVED | **dropped**. The low end mixed a model fit (Milstein) with a later-day share. The high end used the all-mechanism hazard |
| "About 10 own-ensemble inputs per member" (Guzman 2016) | owner figure; arm-B audit "NOT VERIFIED" | **DERIVED**, not printed: p x ensemble size = 0.03 x 330 = 9.9 at the model's working p 3%. The arm-B audit's "NOT VERIFIED" is replaced by the owner-read values and rule of section 5.8 |
| Guzman 2016 PMID | 27561811 (brief) | **27609885** (B1 lit; 27561811 is an unrelated paper) |

**2.2 The owner's check.** The sum over a 30-lap block is
sum_{n=0..29} exp(-n/6.4) = (1 - exp(-30/6.4)) / (1 - exp(-1/6.4)) = 0.9908 / 0.1447 = 6.85. So 0.015 x 6.85 = 0.103
(n = 0 to 29), or 0.088 (n = 1 to 30) (DERIVED, B1 lit 2.3). The two ESTIMATEs fit a hazard that decays over the
block and do not fit a constant one: 1 - 0.985^30 = 0.36, not 0.08 (MINE). **Confirmed.**

**2.3 Which denominator the model's ensemble cells are.**

The two printed denominators (B1 lit sections 2.1, 2.2):
- **(b) cells that will code.** The hazard for a not-yet-formed future coder is constant: h = 1 - exp(-1/6.4) =
  0.145 per lap (DERIVED, P3). Sheffield supports it independently: about 0.13 per lap, constant over laps 3 to 16
  (DERIVED, S4). BTSP-like per lap: 0.145 x 0.6 = **0.087** (P3, P7).
- **(a) all imaged or active cells.** The per-lap rate is f x h x (1 - h)^(n-1). It decays only because the pool of
  future coders drains (B1 lit 2.2). BTSP-like at lap 1: **0.017 to 0.025** (f 0.20 to 0.25).

**The model's ensemble cells are denominator (a).** Reasons:
1. They are drawn at random: 12 cells per group at 800 cells, 120 at S10c, a union of about 103 of 800 (about 13% of
   CA3). The only criterion is that they receive the group's set-2 input (SHOWN, D36 item 3.3). They are not chosen
   as cells that will form a trace. So they match "active cells responding in the new context". Sheffield's
   denominator is exactly that: "fraction of place fields that formed from the active cell population in N: 0.24
   +/- 0.04" (PRINTED, S5).
2. In the model, responding to the event is built in by the drive. Carrying the memory is not built in. A carrier is
   a cell whose EC(P) inputs were written by a plateau. Biology separates the two the same way: active is not coding
   (S5), and formation is not plasticity for every field (P11).
3. If the ensemble were taken as denominator (b), the model would assume every responsive cell eventually codes. With
   no competing exit, a constant 0.087 per window would make 1 - 0.913^30 = 0.935 of the ensemble BTSP-formed within
   30 windows (DERIVED, B1 lit 2.1). That is 3.9x Sheffield's 0.24 formation fraction and above the printed 0.6
   BTSP share. This is B1 lit's model trap.

**2.4 p* (DERIVED; replaces D36 item 6.2).**
- **Central: p* = 0.6 x 0.24 x 0.145 = 0.0209, written 0.021**, per ensemble cell, in the first own-event window of a
  memory (window = one lap, D36's ASSUMPTION kept). Inputs:
  - BTSP-like share 0.6 (P7, "nearly 60%", an upper-central value);
  - fraction of active cells that code, f = 0.24 (S5);
  - per-coder hazard h = 0.145 (P3).
- **Range 0.017 to 0.025** (B1 lit table 7, denominator (a)). Ends: 0.6 x 0.20 x 0.145 = 0.0174 and
  0.6 x 0.25 x 0.167 = 0.025. The f values 0.20 to 0.25 are G3 and P6.
- **Later windows of the same memory:** the all-ensemble rate falls as 0.021 x 0.855^(n-1). Over 30 windows the
  BTSP-formed fraction is 0.144 x (1 - 0.855^30) = 0.144 x 0.991 = **0.143** (DERIVED).
- **Later exposures or familiar contexts:** the BTSP share is printed below 0.4 (P7). A new memory in a familiar
  context then has p* below 0.4 x 0.24 x 0.145 = 0.014 (DERIVED, upper bound). D36a holds 0.6 for every memory in its
  1 to 2 day runs. This overstates plateaus after day 1, declared as a weakness.
- **CA3 is slower (Dong 2021).** Only 9% of CA3 fields are instant, against 30% in CA1, and CA3 onset is "more
  uniform" (PRINTED, D1). Two readings give a CA3 h of 0.3 x 0.145 = 0.044 (ratio of instant fractions) to 0.09 (the
  9% as a lap-1 hazard). So p* is 0.144 x 0.044 = **0.006** to 0.144 x 0.09 = **0.013** (DERIVED). This is the
  declared CA3 stress band. 0.021 is the CA1 value, used as an upper-central value for CA3, as D36 did with 0.10.
- **Truncation bias.** A field must be active on 15 or more of a block's trials (P10), so late formations go
  undetected. That biases tau 6.4 toward a faster hazard (B1 lit C1). The bias lowers p*. Its size is not printed.
- **Wu and Maass 0.005 (PRINTED, W1, no drive gate W3) is not a per-ensemble-cell number.** It is per item over all
  memory neurons, with a 10 s window, taken from a Grienberger and Magee model output (W2, G4). Per 5 s it is 0.0025
  (DERIVED). It is used only as support for an ungated stochastic rate, not as p*.
- **The owner's B4 figures stand.** The owner's 0.2 and 2 carriers per event used p* about 0.015. At 0.021 they become
  12 x 0.021 = 0.25 and 120 x 0.021 = 2.5 (MINE), the same order.

### 3. Part B2: the trigger as a per-cell stochastic plateau rate

**3.1 The rule (replaces D36 item 6.3's threshold rule).**
- **Unit of memory.** One memory is (event group G, place P), as BTSP writes EC(P) to ens(G). The pool state below is
  kept per memory and per cell.
- **Eligibility (the model-trap fix).** At a memory's first own-event window, each ensemble cell of G is drawn
  eligible for that memory with probability **q = 0.6 x f = 0.144**. Eligibility is drawn per memory, independently
  across memories. Place-cell sets overlap below 4% between contexts (PRINTED, P9), and that is the only printed
  comparator. It is a different quantity (CA1, two contexts, not two memories of one group), so it is cited as
  direction only.
- **Rate.** An eligible, not-yet-formed cell has a plateau hazard **h_s x m_i** per second of own-event time, with
  h_s = -ln(1 - 0.145) / T_ref. At T_ref 5 s this is 0.1566 / 5 = 0.0313 per s (MINE), so a window of length T_ref
  with m = 1 gives exactly 0.145. Window probability: p_w = 1 - exp(-h_s m_i T_w).
  - Per second rather than per window: the plateau fraction rises about twofold where animals spend twice the time
    (PRINTED, G6, a model statement). Windows run from about 2.6 to 9 s (D36 item 6.3), so a per-window rate would
    ignore dwell time.
- **Exit.** The cell's first plateau for a memory is its formation. After it, the cell leaves that memory's pool.
  - Departure: natural inductions show 1.4 +/- 0.22 plateau laps (PRINTED, B17 CARRIED), so the exit undercounts
    by about 0.4 plateaus per formation. Effect on W not quantified; reported.
  - Non-eligible cells stand for both never-coders and non-BTSP coders (B1 lit option (ii)). So no separate
    competing exit is needed.
- **Own-input modulation, no AND gate.** m_i = clip((D_i / D0_i)^k, 1/2.24, 2.24), where:
  - D_i is the sum of the cell's set-2 weights from group G at window start;
  - D0_i is the same sum at w0 (K_i x w_lec);
  - **k = 2.26** = ln(2.24) / ln(1 / 0.7) = 0.806 / 0.357 (DERIVED). Bittner 2015 cut EC3 input by about 30% of EPSP
    area (PRINTED, B2) and plateau probability fell from 3.8 to 1.7 per 100 AP, ratio 2.24 (PRINTED, B1). Because
    firing also fell (B3), the per-pass factor is at least 2.24, so k is a lower value;
  - the clip 2.24 is the printed ratio (crude SEM bounds 1.36 to 3.83, DERIVED, B1 lit 4).
  - So m = 1 at w0. Set-2 potentiation toward the 2 x w0 cap raises the hazard by up to 2.24x, and depression lowers
    it. Poisson count noise is left out: its relative SD per window is 1 / sqrt(250 x 2.5 x 5) = 1.8%, which moves m
    by about 4% (MINE).
  - Nothing requires the input to exceed a level. The rate is raised by input, not conditioned on it.
- **Onset.** If a plateau is drawn, its onset step is uniform on [0, T_w - 300 ms], so the 300 ms plateau fits the
  window. A truncated exponential would tilt the density by at most exp(0.16), about 17% (MINE); declared. Windows
  shorter than 300 ms plus one step get no plateau.
- **Kept unchanged:** one plateau per cell per window; plateaus only in visit windows of 300 ms; the BTSP rule and
  cap 3; the **D21 onset gate unchanged** (set-1 pair STDP off from a cell's own onset to the window end); the twin T
  (btsp_wmax 2.0, trigger off).
- **Cells in two groups:** each group's memory draws on its own. If two draws fall in one window, the earlier onset
  is kept (one plateau per window). It counts as formation for every memory whose event is on at the onset.

**3.2 Plateaus in non-ensemble cells and outside own events: none (declared, by the decomposition).**
- D36 item 3.4 set r_off = 0: the background of the event lines sits in the lumped noise_mv on which D24 tuned CA3.
  ELI(G) carries only the event-locked excess.
- D36a applies the same split to plateaus. The model represents only **event-locked plateaus in cells that receive
  the event**. Basal plateaus, which form place fields in any cell during running (Milstein's basal 0.0075 per s is a
  model parameter, PRINTED M1), belong to the lumped, already-formed place map (set 1 as tuned by D24 and B01). They
  are not modelled, just as background LEC firing is not.
- This is a restriction of scope, not a gate on drive size. Inside the event, the rate is graded and stochastic, and
  there is no threshold.
- **Rejected alternative:** a basal hazard in every CA3 cell in every visit window, at the reduced-input level
  0.021 / 2.24 = 0.0094 per window (MINE). At S10c this gives 7,000 x 0.0094 = 66 non-ensemble plateaus per window,
  against 2.5 in the ensemble. Those would write set-1 place fields at the visited place, move the place map and
  A(P), and void B01's operating point. That is a set-1 entry's job (D36 item 13.2), not D36a's. This is owner
  decision **S1** (section 7).
- Prediction kept: 0 plateaus in non-ensemble cells and outside own events, by construction.

**3.3 How it is drawn.**
- **Its own generators, never the kernel stream:**
  - eligibility from default_rng([circuit seed, 36, 3, group, place index]);
  - window draws (plateau yes/no, onset) from default_rng([circuit seed, 36, 4, window index]).
  - Both are drawn in Python by the runner before each window's kernel call. The kernel's own seed per call
    (self.rng.integers) is untouched. So check B1c's isolation argument carries over: with no schedule, every
    existing cell is bit-identical to the base.
- **What the kernel does now** (cpm/circuit_d36.py line 169): a plateau starts when
  `trig_on and thr[i] > 0.0 and not plat_done[i] and cnt[c] >= thr[i]`, that is, a threshold on the 50 ms count of
  set-2 arrivals. thr is 0 (never) until d36_thr is written (lines 288 to 292).
- **What changes (text only):**
  - **Kernel.** One condition line becomes `trig_on and plat_step[i] >= 0 and not plat_done[i] and step >= plat_step[i]`,
    with one new int64 array argument plat_step (per cell, -1 for none, set per window by the runner). The ring and
    cnt are still computed, and cnt_on still records the count at onset as a report field.
  - **Data.** thr and d36_thr go unused. Remove btsp_p_star. New fields: btsp_q 0.144, btsp_h_window 0.145,
    btsp_t_ref (logged at build), btsp_mod_k 2.26, btsp_mod_clip 2.24.
  - **Runner.** It keeps the pool state per (memory, cell) across windows and days. That state is saved in the
    frozen state, so a resume is exact.
- **Why a kernel change is needed.** A data-only form would set thr 1 on scheduled cells. That fires at the first
  arrival, within about 2 ms of the window start (31 arrivals per 50 ms at 2.5 Hz). It would put every onset at the
  start, away from the saturated-ET onsets D19 anchors. Splitting the window call would change the kernel's per-call
  seed draws and break identity. So both are rejected.

**3.4 What replaces check B5 and check B6.**
- **check B5' (draw check, no simulation, seconds, 0 EUR).** From the declared generators, three draws, each scored
  inside its 99% binomial interval (MINE):
  - Eligibility over 10,000 (memory, cell) draws: 0.144 +/- 2.576 x sqrt(0.144 x 0.856 / 10,000) = 0.144 +/- 0.009,
    so 0.135 to 0.153.
  - Plateau draws over 10,000 eligible windows at T_ref, m = 1: 0.145 +/- 0.009, so 0.136 to 0.154.
  - First-window, all-ensemble rate (p*) over **20,000** cell-windows: 0.0209 +/- 2.576 x sqrt(0.0209 x 0.979 /
    20,000) = 0.0209 +/- 0.0026, so 0.0183 to 0.0235 (12.5% relative). D36's 17% precision would need
    (2.576 / 0.17)^2 x 0.979 / 0.0209 = 229.6 x 46.8 = 10,750 cell-windows (MINE), so 20,000 is inside that.
  - Plus the depletion curve over 30 windows for 10,000 cells: 0.144 x (1 - 0.855^n) at n = 1, 5, 10, 30, each inside
    its 99% interval.
  - The old check B5 needed 2,000 to 14,600 single-cell windows of simulation. B5' replaces it with no simulation,
    because the rate is drawn, not emergent.
- **check B5'k (kernel).** A scheduled plat_step gives exactly one plateau at that step and none elsewhere. This is
  the form of check B8 and R1.
- **check B6' (recomputation).** The schedule actually used (eligibility, window draws, onset steps) is bit-equal to
  a recomputation from the seeds. m_i recomputed from the stored set-2 weights matches to 1e-12.
- **Lived runs (R5, R6): reported, not gated.** Realised plateau counts per memory against the expectation
  n_ens x 0.144 x (1 - 0.855^n). At 800 cells the counts are about 0.25 per group per first window, so mostly zeros.

**3.5 Label.** Departure (b') becomes **departure (b'')**: "plateaus are a per-cell stochastic rate with declared
parameters (q 0.144, h 0.145 per T_ref, k 2.26), modulated by own set-2 input, restricted to ensemble cells in their
own events by the decomposition". The rate is **imposed, not emergent** from dendritic dynamics. Its realised value
is a build fact (check B5').

**3.6 Version consequences.**
- The kernel source changes, so R1 is re-run: D19's G1 to G3 grids through the new kernel with the scheduled-onset
  form (2 to 3 min, SHOWN D19 item 6). Prediction: bit-equal to D19's committed W, P about 0.9.
- By D11, a new version needs its own D10 record. The cheapest honest options go to the owner (decision **M1**,
  section 7):
  - (a) re-run R2 on the D36a version (about 1.0 h on neura-1, about 0.25 EUR, SHOWN line 896);
  - (b) a builder bit-identity proof: with plasticity off, plat_step stays -1, so every D10 output of R2 is
    bit-equal to the D36 R2 record. The owner rules whether that counts as the D10 record.

### 4. Part B3: D36 items now unsupported, replaced or marked

| D36 item | Was | D36a |
|---|---|---|
| Title, item 0 "derived p* 0.10" | p* 0.10, range 0.04 to 0.17 | **replaced**: p* 0.021 (0.017 to 0.025; CA3 stress 0.006 to 0.013), denominator (a), per-cell stochastic rate |
| 4, ensemble waking mean (r_out after-effect 0.10 x 1.2 to 1.8 Hz) | r_out 0.25 to 0.40 Hz; world 1 0.80 to 0.93 Hz | **replaced** (ESTIMATE): on world-1 days 1 and 2 a memory sees about 1 to 6 own windows (1.31 events per group per day, SHOWN ensemble report 2), so the plateaued fraction is 0.144 x (1 - 0.855^2 to 0.855^6) = 0.039 to 0.088, the after-effect 0.05 to 0.16 Hz, r_out 0.25 to 0.36 Hz and world 1 0.57 + 0.905 x (0.25 to 0.36) = **0.80 to 0.90 Hz**. T2's band is unchanged |
| 6.1 table, Priestley rows | "VERIFIED (full text)", 1/6 = 0.17 per trial | **marked**: tags as in 2.1; 1/6 is the per-coder hazard (denominator (b)), not per cell |
| 6.2 | p* 0.10 DERIVED; range 0.04 to 0.17 | **replaced** by section 2.4 |
| 6.3 | count threshold thr_i from a Monte Carlo at p*; "Rejected: a stochastic hazard" | **replaced** by section 3. The rejection is withdrawn: a modulated hazard keeps the plateau to EC-input link (Bittner 2015, B1) without a gate |
| 6.3 steepness weakness | threshold steepness near thr | **gone** (no threshold). The new weakness: the rate is imposed |
| 6.4 | about 90% never gate; 1.2 and 12 plateau cells per group | **replaced** (MINE): in a memory's first window 1 - 0.021 = 97.9% of ensemble cells never gate; 0.25 plateau cells per group at 800 and 2.5 at S10c. In-window STDP net 0.04 to 0.10 x w0 stands (rate-based, independent of p*). Onsets uniform over the window: about 0.5 / 4.7 = 11% before 500 ms, so W at window end 2.07 to 2.14 x w0 stands for about 89% of plateaus |
| 6.5, carriers | 1.2 (800), 12 (S10c); P(no carrier) 0.28 | **replaced** (MINE): 0.25 and 2.5 per memory per first event; P(0) = 0.979^12 = 0.775 and 0.979^120 = 0.078. Repeats: section 5. Statements kept: no one-exposure recall claim at either size; at 800, hits in a zero-carrier memory (77.5% of first events) measure route and false alarms; realised carriers reported beside every learning score |
| 11, plateau rows | 0.08 to 0.13; 0.8 to 1.6 per group; 0.20 to 0.40 events with none; onset over 1 s | **replaced** by section 6.1 |
| check B5 | 2,000 windows, 165 to 235 | **replaced** by check B5' (section 3.4) |
| check B6 | thr equals recomputation | **replaced** by check B6' |
| 10, cost of check B5 | 10,000 sim s of one cell | **replaced**: seconds, 0 EUR |
| 12, cannot claim | "carriers 1.2 and 12"; "p* imposed through thr" | **replaced** by section 6.2 |
| 14, new fields | btsp_p_star 0.10 (0.04 to 0.17); thr per cell | **replaced**: btsp_q, btsp_h_window, btsp_t_ref, btsp_mod_k, btsp_mod_clip; plat_step (runtime) |
| 15, later learning test | p0 0.10; 8 to 12 passes; 240 to 300 per group, about 101 to 126 carriers | **withdrawn** (built on p0 0.10, with a decaying per-cell hazard that is not the printed form). Replaced by Part B4 (section 5) |
| 16, O2 | "settled by R0: p* 0.10" | **replaced**: "settled by B1 lit: p* 0.021, denominator (a)" |
| Sources, Priestley row | "p* 0.10, VERIFIED (full text)" | **marked**: PRINTED P3, P5, P7, P9, P10; p* DERIVED with Sheffield 2017 (DOI 10.1016/j.neuron.2017.09.029, PMID 29024668) and Dong 2021 (DOI 10.1038/s41467-021-23260-3, PMID 34016996) added; Guzman 2016 PMID 27609885 |
| a0/d36.py D36_FIELDS btsp_p_star 0.10 | inside the version hash; moves no dynamics before R4 | changed only at the D36a build, under the owner's approval of this entry |

What stands from D36: items 1 to 3, item 5, item 7, item 8, items 9 and 10 apart from the rows named here, item 13, K,
w_lec, r_off 0, the split, the r_on calibration plan, and every non-plateau prediction.

### 5. Part B4: scale options for carriers per memory

**5.1 Inputs.**
- Carriers per memory after n own-event windows, at biological q: C = n_ens x 0.144 x (1 - 0.855^n) (MINE on
  DERIVED). The fraction 1 - 0.855^n is 0.145 (n 1), 0.543 (n 5), 0.791 (n 10), 0.905 (n 15), 0.991 (n 30).
- The floor is 100 to 150 carriers (Luboeinski and Tetzlaff 2021; Kopsick et al. 2024; VERIFIED-R as in D36 item
  6.5). It comes from models.
- Rates:
  - 800 cells: PC 73 s per lived day upper bound (SHOWN D34 item 11). neura-1 1.96 wall s per simulated s with 10
    jobs (SHOWN line 896), so 105.85 x 1.96 = 207 s per job-day. Server cost per job-day: 207 / 10 / 3,600 x
    0.2452 = 0.0014 EUR.
  - S10c, one job: PC 4.011 wall s per simulated s, so 105.85 x 4.011 = 425 s = 7.1 min per lived day. neura-1
    5.054, so 535 s = 0.149 h, which is 0.036 EUR per lived day (SHOWN D22, D33 item 10, D23 item 9; 0.2452 EUR/h;
    plus 7 min setup = 0.029 EUR per server).
  - Larger networks (ESTIMATE): cost per simulated s grows by s (in-degree kept) to s^2 (connection probability
    kept), with s = cells per group / 120. RAM grows the same way from S10c's 2.2 GB per job (SHOWN D36 item 10).
    The RAM of neura-1 and of the PC is not stated here (NOT VERIFIED), so the largest rows may need a bigger server
    that is not priced.
  - Repeats per day: world 1 averages 11.8 events per day over 9 groups, so 1.31 per group (range 0.45 to 2.37,
    SHOWN ensemble report 2). If a group's events all fall on one memory, 10 repeats take about 7.6 lived days (4.2
    to 22). A designed repeat world could compress this; that is a scope change.

**5.2 Carriers per memory (MINE).**

| Cells per group | q 0.144 (biology): 1 event / 10 / 30 | (i-a) q 0.6: 1 / 10 / 30 | (i-b) q 1.0: 1 / 10 / 30 |
|---|---|---|---|
| 12 (800 cells) | **0.25** / 1.37 / 1.71 | 1.04 / 5.70 / 7.14 | 1.74 / 9.49 / 11.9 |
| 120 (S10c) | **2.5** / 13.7 / 17.1 | 10.4 / 57.0 / 71.4 | 17.4 / 94.9 / 118.9 |
| 240 (2x S10c) | 5.0 / 27.3 / 34.2 | 20.9 / **113.9** / 142.7 | 34.8 / 189.8 / 237.8 |

The 800-cell base can never reach the floor: it has 12 cells per group even if every cell carries.

**5.3 Option (i): a declared small-brain compensation of p*.** There are three forms; only the first two are
sensible.
- **(i-a) q raised to 0.6** (factor 0.6 / 0.144 = 4.2 on p*, so p* = 0.087 = denominator (b)).
  - Preserves: h 0.145 and tau 6.4 (the build-up over windows), the printed 60% BTSP share, stochastic onsets,
    gradual repeat-built memories, no gate.
  - Biological cost: it assumes every responsive cell will code, against Sheffield's 0.24 (S5). Carriers shared
    between two memories of one group rise to a fraction q = 0.6 of each memory's carriers (from 0.144). The
    plateaued fraction after 10 windows is 0.47, so the ensemble waking mean rises to about 0.57 + 0.905 x (0.2 +
    0.47 x 1.2 to 1.8) = **1.27 to 1.52 Hz** (ESTIMATE; inside T2's 0.5 to 2.0).
- **(i-b) q raised to 1.0** (factor 6.9, p* = 0.145).
  - Also drops the 60% share. Every ensemble cell carries every memory of its group, so the overlap is 100% and
    memories of one group differ only in their EC(P) weights.
  - Ensemble waking mean after 10 windows: 0.57 + 0.905 x (0.2 + 0.79 x 1.2 to 1.8) = **1.61 to 2.04 Hz**
    (ESTIMATE; at T2's top edge).
- **(i-c) one-shot compensation of h:** 100 carriers from 120 in one event needs p* 0.83 (factor 40). That is D36's
  old departure (b), every cell plateauing in every event. Bittner's 1.4 plateau laps and the CA3 rarity rows (D1,
  L1) contradict it. At 800 cells it is impossible. **Rejected.**
- **Cost:** 0 extra compute (same size). Time is set by repeats (option (iii)).

**5.4 Option (ii): a larger network** (biological q; ESTIMATE costs; CA3 size at the model's 1.5% per group).

| Carriers per memory | Cells per group, 1 event (/0.021) | s vs S10c | CA3 cells | PC per lived day, linear (s^2) | neura-1 EUR per lived day, linear (s^2) | RAM per job, linear |
|---|---|---|---|---|---|---|
| 10 | 476 | 3.97 | 31,700 | 1,685 s = 28 min (1.86 h) | 0.145 (0.57) | 8.7 GB |
| 30 | 1,429 | 11.9 | 95,200 | 5,054 s = 84 min (16.7 h) | 0.43 (5.2) | 26 GB |
| 100 | 4,762 | 39.7 | 317,000 | 4.7 h (186 h) | 1.45 (57) | 87 GB |
| 150 | 7,143 | 59.5 | 476,000 | 7.0 h (418 h) | 2.17 (129) | 131 GB |

Arithmetic, row 100 (MINE): 4.011 x 39.68 = 159.2 wall s per simulated s, x 105.85 = 16,850 s. On neura-1: 5.054 x
39.68 x 105.85 = 21,230 s = 5.90 h, x 0.2452 = 1.45 EUR.

Reading: at biological p*, one exposure reaches about 100 carriers only at about 317,000 CA3 cells. That is about the
330,000 used as the model size in Guzman 2016 (PRINTED as a model parameter, Z3; the real rat CA3 count is NOT
VERIFIED here). So biology meets the floor in one exposure only at full size, which is consistent with "one-shot
storage is occasional". The 100 and 150 rows are beyond the PC and are not priced as hardware.

**5.5 Option (iii): memories built over repeats** (biological q).
- **S10c:** 2.5 (1), 9.4 (5), 13.7 (10), 15.6 (15), 17.1 (30) carriers. It caps at 0.144 x 120 = **17**.
- **800 cells:** caps at **1.7**.
- Repeats alone cannot reach 10 carriers at 800, or 100 at S10c. 10 carriers at S10c take about 6 windows:
  1 - 0.855^n = 10 / 17.3 = 0.578, so n = ln(0.422) / ln(0.855) = 5.5 (MINE).
- Days: 10 repeats is about 7.6 lived days at 1.31 per group per day. At S10c that is 7.6 x 7.1 min = 54 min per
  seed on the PC, or 7.6 x 0.036 = 0.28 EUR per seed on neura-1. 30 repeats is about 23 days: 2.7 h, or 0.83 EUR per
  seed.

**5.6 Combinations (MINE; ESTIMATE costs).**

| Combination | Carriers | Cells per group | PC per seed | neura-1 per seed |
|---|---|---|---|---|
| Biology q, size + 10 repeats, 100 carriers | 100 | 878 (s 7.3; CA3 58,500) | 7.6 days x 52 min (s^2: 6.3 h per day) = 6.6 h (48 h) | 7.6 x 0.27 = 2.0 EUR (15 EUR) |
| Biology q, size + 30 repeats, 100 to 150 | 100 / 150 | 701 / 1,051 (s 5.8 / 8.8) | 23 days x 41 / 62 min = 15.7 / 23.8 h | 23 x 0.21 / 0.32 = 4.9 / 7.4 EUR |
| (i-b) q 1.0 at S10c, 10 to 15 repeats | 95 / 109 | 120 | 7.6 / 11.5 days x 7.1 min = 54 / 81 min | 0.28 / 0.42 EUR |
| **(i-a) q 0.6 at 2x S10c, 10 to 15 repeats (recommended)** | **114 / 130** | 240 (CA3 16,000) | 7.6 / 11.5 days x 14.2 min (s^2: 28.3) = 1.8 / 2.7 h (3.6 / 5.4 h) | 7.6 / 11.5 x 0.073 (0.146) = 0.55 / 0.84 EUR (1.1 / 1.7) |
| Its biology-q control arm, same size and repeats | 27 / 31 | 240 | same | same |

All costs are per seed and exclude setup and the D10 record. The per-day figures for s above 1 are ESTIMATEs, to be
re-measured in a 1% dry run before any launch.

**5.7 Recommendation (my judgement, not a measured result; owner decision S3).**
1. Keep **biological p* (q 0.144, h 0.145)** as D36a's declared value for R3 to R10. Those checks are rate, gain and
   build checks, and they do not depend on carrier counts.
2. Make no learning claim at 800 cells, ever. It caps at 12 carriers per group under any p*.
3. For the later learning entry: **2x S10c with q compensated to 0.6 (i-a) and 10 to 15 repeats**, about 114 to 130
   carriers.
   - It keeps h, tau, the 60% share and the stochastic, ungated form. The only biological number it overrides is the
     0.24 coding fraction (factor 4.2). This is labelled "small-brain compensation, not biology".
   - Run beside it a **biology-q arm at the same size** (about 27 to 31 carriers) as a reported, below-floor control.
   - (i-b) at S10c is cheaper (under 1.5 h per seed) but makes every memory of a group share all its carriers. I do
     not recommend it.
   - The size-only routes at biology q (option (ii), 100 rows) need hardware not priced here.
4. Report realised carriers per memory beside every score, so a miss splits into "too few carriers" and "carriers did
   not read".
5. The repeat schedule (one memory per group repeated, or a designed repeat world) is part of that later entry's
   scope.

**5.8 Completion check: own-ensemble inputs against the model's inputs-to-fire count (owner addition, 2026-11-01).**

Owner-read printed values, Guzman et al. 2016, Science 353:1117, PMID 27609885 (**OWNER-READ PRINTED**):
- 7.3 +/- 1.9 coactive convergent inputs fire a CA3 cell in vitro (50 Hz); about 3.3 are estimated in vivo. The
  model's threshold is set at 3 or more inputs.
- Connection probability 0.92%; unitary EPSP 0.56 mV; conductance decay 6.71 ms; 1 to 2 contacts per connection.
- Model: 330,000 neurons, f = 0.001 (330 active per pattern), clipped Hebbian rule.
  - p = 3%: robust completion, capacity about 45,000. p = 1.5%: impaired. p = 1%: abolished.
  - f = 0.002 partly rescues (about 8,200). Chain motifs rescue sparse connectivity (about 3,600).
  - A 1/3-size network (110,000) failed to complete.

**DERIVED (owner's rule, not printed).** Own-ensemble inputs per member = p x ensemble size: about 10 at 3% (works),
about 5 at 1.5% (impaired), about 3.3 at 1% (fails). Against the model's threshold of 3 inputs, completion needs own
inputs of about **3x the inputs-to-fire count**.

**(1) The model's own inputs-to-fire count (MINE on SHOWN parameters).**
- Set 3: p_ca3_ca3 0.10 at both sizes. Jump w_ca3_ca3 1.0 mV at 800 cells (a0/params_d21.json) and 1.7 mV at S10c
  (D24a, B01.json). Cap is w_max_factor 2.0, so 2.0 and 3.4 mV (SHOWN).
- Peak PSP per mV of jump: 0.1622 (D36 item 3.2). Peaks: 0.162 mV (800, w0), 0.324 (800, cap), 0.276 (S10c, w0),
  0.551 (S10c, cap).
- Gap from v_rest -65 to v_th -50 is 15 mV (SHOWN). Two baselines:
  - **event-only cue** (arm B's probe, the completion case): tonic set 1 2.17 mV, CA3i silent, so a gap of 12.83 mV
    (arm-B audit section 3);
  - **at the place**: tonic plus in-place set 1, 2.07 + 8.1 = 10.2 mV (D36 item 13.2), so a gap of about 4.8 mV.
    CA3i inhibition at the place would widen it; it is left out, so this is a lower bound.
  - noise_mv 0.5 is left out (it lowers the count slightly).
- Inputs-to-fire, coincident peaks summed, n_fire = gap / peak:

| Size, weight | Event-only (12.83 mV) | At the place (about 4.8 mV) | 3 x n_fire (completion need, DERIVED rule) |
|---|---|---|---|
| 800, w0 1.0 | 79 | 30 | 89 to 237 |
| 800, cap 2.0 | 40 | 15 | 44 to 119 |
| S10c and larger, w0 1.7 | 46 | 17 | 52 to 139 |
| S10c and larger, cap 3.4 | 23 | 8.7 | **26** to 70 |

- So the model needs **9 to 79** coactive set-3 inputs to fire a cell, against 7.3 in vitro and 3.3 in vivo. The best
  case is cap weights at the place (8.7), near the in vitro value. The worst is w0 on an event-only cue (79), about
  11x the in vitro value. The model's 0.276 mV unitary at w0 is about half of the owner-read 0.56 mV. The model's
  15 mV rest-to-threshold gap does the rest. The model has no dendritic nonlinearity to lower the count.

**(2) Own-ensemble inputs per member for each B4 option (MINE).** Two counts are given:
- among **carriers**: p x (carriers - 1), the cells that hold this memory's trace;
- among **all ensemble cells**: p x (ensemble - 1), an upper case where the whole ensemble co-fires on the cue.

| Option (section 5) | Carriers | p_ca3_ca3 | Own inputs, carriers / whole ensemble | Need (3 x n_fire) | Plausible by the rule? |
|---|---|---|---|---|---|
| 800, any option (max 12 carriers) | at most 11.9 | 0.10 | at most 1.1 / 1.1 | 44 to 237 | **no** |
| S10c, biology q, 30 repeats | 17.1 | 0.10 | 1.6 / 11.9 | 26 to 139 | **no** |
| S10c, (i-a) q 0.6, 30 repeats | 71.4 | 0.10 | 7.0 / 11.9 | 26 to 139 | **no** |
| S10c, (i-b) q 1.0, 10 / 15 repeats | 94.9 / 108.6 | 0.10 | 9.4 / 10.8 (ensemble 11.9) | 26 to 139 | **no** |
| **2x S10c, (i-a) q 0.6, 10 / 15 repeats (recommended)** | 113.9 / 130.3 | 0.10 if p is kept | 11.3 / 12.9 (ensemble 23.9) | 26 to 139 | **no** (whole-ensemble best case 23.9 against 26: just short) |
| 2x S10c, (i-a), in-degree kept | 113.9 | 0.05 | 5.6 / 12.0 | 26 to 139 | **no** |
| Larger network, biology q, 100 carriers in one event (s 39.7), p kept | 100 | 0.10 | 9.9 / 476 | 26 to 139 | no among carriers; yes only if the whole 4,762-cell ensemble co-fires (unlikely: it fires by event drive, not by trace) |
| Same, in-degree kept (p = 800 / 317,000 = 0.0025) | 100 | 0.0025 | 0.25 / 11.9 | 26 to 139 | **no** |
| Biology q, size + 10 repeats (878 per group, s 7.3), p kept / in-degree kept | 100 | 0.10 / 0.0137 | 9.9 / 1.4 | 26 to 139 | **no** |
| Carriers needed for the best-case need (26) at p 0.10 | 261 | 0.10 | 26 | 26 | yes, only at cap weights at the place: for example 3x S10c (360 per group) at q 1.0 with 15 repeats gives 360 x 0.905 = 326 carriers, 32.5 inputs |
| Carriers needed at w0, event-only (139) | 1,391 | 0.10 | 139 | 139 | yes, about 12x S10c at q 1.0 or about 59x at biology q |

Readings:
- Guzman's working rule asks about 3 inputs per member per input needed to fire. In this model, own-ensemble inputs
  per member stay at 1 to 13 for every option priced in section 5, against a need of at least 26. **Completion is not
  plausible by the rule in any recommended or priced option.**
- The gap is in the cell as much as in the network. At the biological 3.3 to 7.3 inputs-to-fire, the need would be
  10 to 22. The recommended option's 11 to 13 would then sit at its low end. The model's inputs-to-fire (9 to 79)
  is what moves the need to 26 to 237. That is a set-3 or cell-excitability question for a later entry, not D36a's.
- Keeping in-degree as the network grows (the cheaper, linear-cost scaling) lowers p and makes completion worse. The
  rule favours keeping p (quadratic cost), which is consistent with Guzman's own p sweep (3% works, 1% fails).
- Guzman's 1/3-size network (110,000) failed. Every size in section 5 except the 100 and 150 rows of 5.4 is below
  110,000 CA3 cells, which is direction-consistent with these readings.
- **Change to the recommendation (5.7).** (i-a) at 2x S10c still meets the carrier floor (100 to 150). By Guzman's
  rule it does not make CA3 completion plausible. Any recall score from that test must be read as "carriers present,
  completion not expected by the derived rule". It may not be read as CA3 pattern completion. A test that aims at
  completion needs either about 260 or more co-firing carriers at p 0.10 at cap weights (3x S10c, q 1.0, 15
  repeats, MINE above), or a later entry that brings the model's inputs-to-fire toward 3.3 to 7.3. Owner decision
  **S5** (section 7).

### 6. Part D and Part E

**6.0 Part D: the reported row in R4 and R5 (owner: "D folded into R4/R5 as a reported row").**
- **Row:** "ensemble rate on event-only cues".
- **What is measured:** at the final calibrated r_on in R4 (seeds 101, 102), and in R5 (seeds 103, 104), plasticity
  off. Per group, 10 event-only cues (200 ms cue, then 300 ms read, set_place(None), the D10 arm B probe). Reported:
  ens(G) rate per cell, cells with at least 1 spike, A(P) spikes and CA1 spikes.
- **Cost:** 9 x 10 x 0.5 = 45 simulated s per seed, at 0.3 to 0.69 wall s per simulated s (SHOWN D36 item 10), so
  14 to 31 s per seed on the PC (MINE).
- **Not gated.** It does not enter T1 to T4. It is the input to option C when that is taken up.

**6.1 Predictions (ESTIMATE, before any code or run; each scored MATCHED or MISSED).** These replace D36 item 11's
plateau rows. The other rows stand.

| Measure | Prediction |
|---|---|
| R1 re-run on the new kernel: D19 grids bit-equal | P about 0.9 |
| check B5' (all three draws and the depletion curve inside their 99% intervals) | P about 0.97 |
| check B6' bit-equal | P about 0.95 |
| Plateau cells per group in a memory's first own window | mean 0.15 to 0.35 at 800 cells, 1.8 to 3.2 at S10c (realised counts; P about 0.8, given few events) |
| First own windows with no plateau cell, 800 cells | 0.65 to 0.85 (P about 0.75) |
| Plateaus outside own events, and in non-ensemble cells | exactly 0 (P about 0.99, by construction) |
| Plateau onset, median time after window start | over 1 s (P about 0.95; uniform onset gives about (T_ref - 0.3) / 2 = 2.35 s at 5 s) |
| EC(P) W per plateau cell at window end, before scaling | 2.05 to 2.14 x w0 (P about 0.7, as D36) |
| Mean modulation m over plateaued windows on world-1 days 1 and 2 | 0.9 to 1.3 (P about 0.7) |
| T2, world 1 days 1 and 2, 800 cells | 0.80 to 0.90 Hz (P about 0.55), inside 0.5 to 2.0 (P about 0.8) |
| Part D: event-only ensemble rate below the lived in-event median (6 Hz), at the calibrated r_on | P about 0.75 (arm-B audit table 3: about 4.3 Hz is needed; 0.09 to 1.3 Hz at 3.5) |
| Part D: A(P) and CA1 spikes on event-only cues | 0 in at least 95% of cues (P about 0.9) |
| (f'): ensemble G_I gap under half of 1.73 against 2.79 | P about 0.7 (fewer plateaued cells than D36's 0.10) |
| R2 arm B (D36 R2, entered after the run, not scored) | FAIL (structural) |

**6.2 What D36a cannot claim.**
- Any recall, read score or licence. The CA1 decoder in particular stays unlicensed (Part A).
- Any memory at the floor at 800 cells or at S10c under biological p*: at most 1.7 and 17 carriers even with
  unlimited repeats.
- That plateau statistics are emergent. They are drawn from declared parameters (departure (b'')).
- That p* is a CA3 measurement. It is CA1-derived. Printed CA3 data (D1, L1) put it lower, at 0.006 to 0.013.
- That the event-only restriction is biology. It is a scope split by the decomposition (section 3.2). Basal plateaus
  and ongoing place-field formation are not modelled.
- That k 2.26 is exact. It comes from one partial-input manipulation (N = 8, per-100-AP unit) and is a lower value.
- That 0.6 holds after day 1. It is a first-novel-exposure share, and later shares are printed below 0.4.
- That Guzman's working rule (own-ensemble inputs about 3x the inputs-to-fire count) holds for this model. It is
  DERIVED from a binary model with a clipped Hebbian rule (section 5.8). Here it is a plausibility check, not a
  threshold.
- That Priestley's 0.13 to 0.27 place-coding fraction is printed. It is NOT VERIFIED and not used.

**6.3 Declared numbers changed.**
- p* 0.10 (range 0.04 to 0.17) becomes **0.021 (0.017 to 0.025; CA3 stress 0.006 to 0.013)**.
- New: q 0.144, h 0.145 per T_ref (h_s about 0.031 per s at 5 s), k 2.26, clip 2.24.
- thr and d36_thr go unused; plat_step added.
- check B5 (165 to 235 of 2,000) becomes check B5' (section 3.4). check B6 becomes check B6'.
- Item 4 forecast: 0.80 to 0.93 Hz becomes 0.80 to 0.90 Hz.
- Item 6.5 carriers: 1.2 and 12 become 0.25 and 2.5.
- R2's pass rule: arms A and C.
- Item 15 is withdrawn and replaced by Part B4.
- Unchanged: every cell constant, K, w_lec, r_off, sets 1, 3 and 4, BTSP constants and cap 3, the D21 gate, the
  route, R1 values, the package rules, every TESTS_DECLARED threshold, T1 to T4 and their bands.

### 7. Owner decisions (money, time and scope kept apart)

Already decided (line 901): A and B approved as text; C deferred; D folded into R4/R5; B4 options come back before R3.

| # | Kind | Decision needed | Options and numbers | Auditor's recommendation |
|---|---|---|---|---|
| M1 | money / scope | D10 record for the D36a version (D11) | (a) re-run R2: about 1.0 h on neura-1, about 0.25 EUR (SHOWN line 896); (b) bit-identity proof of the D10 outputs with plat_step -1, 0 EUR, about 10 min of PC | (b) if the owner accepts identity as the record; otherwise (a) |
| T1 | time | Text and build time before R3 | Paste and review of D36a under 1 h; kernel line, runner pool and checks B5', B5'k, B6' plus R1 re-run about 1 to 2 h of builder time, 0 EUR (ESTIMATE) | proceed after approval |
| S1 | scope | Plateaus in non-ensemble cells and outside own events | none (decomposition, section 3.2) or a basal hazard of about 0.0094 per window in all CA3 (66 per window at S10c; voids B01) | none |
| S2 | scope | Unit of the pool and eligibility | per memory (event group, place), drawn independently (section 3.1); or per cell per world | per memory |
| S3 | scope / money / time | Part B4 option for the later learning entry | section 5.6 table; recommended (i-a) at 2x S10c, 10 to 15 repeats: about 1.8 to 5.4 h PC or 0.55 to 1.7 EUR per seed, plus a biology-q control arm | (i-a) at 2x S10c with the control arm |
| S4 | scope | p* used in R3 to R10 | biology 0.021 (recommended), or a compensated value now | biology 0.021 |
| S5 | scope / money / time | Completion by Guzman's derived rule (section 5.8) | (a) accept the carrier-floor test (2x S10c, (i-a)) with recall read as "no completion expected"; (b) aim at completion: about 3x S10c at q 1.0 and 15 repeats (ESTIMATE s 3: PC 3 x 7.1 = 21 min (s^2: 64 min) per lived day, 11.5 days, so 4.1 h (12.2 h) per seed; neura-1 0.11 (0.33) EUR per day, so 1.3 (3.8) EUR per seed); (c) first a later entry on the model's inputs-to-fire count (9 to 79 against 3.3 to 7.3) | (a) now, and (c) as the next learning-side item before any completion claim |

### Sources added or corrected (identifiers as in B1 lit; numbers PRINTED there)

| Source | DOI | PMID | Used for |
|---|---|---|---|
| Priestley JB et al. 2022, Neuron 110:1978 | 10.1016/j.neuron.2022.03.026 | 35447088 | tau 3.9 and 6.4 (P3); mean 6 (P5); BTSP-like share (P7); overlap below 4% (P9); detection rule (P10) |
| Sheffield MEJ, Adoff MD, Dombeck DA 2017, Neuron 96:490 | 10.1016/j.neuron.2017.09.029 | 29024668 | 0.24 of active cells form fields (S5); constant per-coder hazard about 0.13 (S4, DERIVED) |
| Dong C, Madar AD, Sheffield MEJ 2021, Nat Commun 12:2977 | 10.1038/s41467-021-23260-3 | 34016996 | CA3 instant fields 9% against CA1 30% (D1) |
| Grienberger C, Magee JC 2022, Nature 611:554 | 10.1038/s41586-022-05378-6 | 36323779 | 20 to 25% of CA1 form fields per session (G3); twofold dwell effect (G6) |
| Bittner KC et al. 2015, Nat Neurosci 18:1133 | 10.1038/nn.4062 | 26167906 | 3.8 vs 1.7 per 100 AP (B1); about 30% EPSP cut (B2) |
| Milstein AD et al. 2021, eLife 10:e73046 | 10.7554/eLife.73046 | 34882093 | basal 0.0075 per s, a model parameter (M1) |
| Wu Y, Maass W 2025, Nat Commun 16:342 | 10.1038/s41467-024-55563-6 | 39747916 | f_q 0.005, no drive gate (W1, W3) |
| Guzman SJ, Schlogl A, Frotscher M, Jonas P 2016, Science 353:1117 | 10.1126/science.aaf1836 | **27609885** | 7.3 +/- 1.9 and about 3.3 inputs to fire; 0.92%; 0.56 mV; model 330,000, f 0.001, p 3% / 1.5% / 1%; 1/3 size fails (OWNER-READ PRINTED, section 5.8); "about 10" DERIVED |

Owner decision (2026-11-01), verbatim: "D36a: approved as drafted, with these rulings.
- M1: (b) bit-identity proof with plat_step -1 counts as the D10 record. 0 EUR.
- T1: proceed with build after paste.
- S1: none. S2: per memory. S4: biology p* 0.021 for R3 to R10.
- S3: (i-a) at 2x S10c with the biology-q control arm is the PROVISIONAL learning plan, not locked. It will be re-sized after S5(c).
- S5: (a) and (c). Move (c) ahead: a later entry on the model's inputs-to-fire count (9 to 79 against 3.3 to 7.3 printed) comes BEFORE the learning entry, not only before a completion claim. Research first: unitary PSP size (ours 0.28 mV at w0 vs 0.56 mV printed), resting distance to threshold in vivo vs our 12.8 mV gap on event-only cues, ongoing synaptic background (Guzman's in vivo 3.3 estimate), and dendritic nonlinearity in CA3.
- Web verification pass: yes, text only, 0 EUR. Skip these five, which the owner supplied in full text and is checking now: Luboeinski 2021 dissertation, Tsao Moser Moser 2013, Priestley 2022 Neuron final, Insausti and Amaral 2012, Lakhani 2024 eNeuro. Results on those come from me."


**D36a addendum 1 (owner full-text checks, round 3, 2026-11-01; tags OWNER-READ PRINTED unless marked; recorded before any D36a code or run).**
1. Luboeinski 2021 thesis, section 2.2, Fig 2.5 (printed p. 69): network 1,600 excitatory and 400 inhibitory, 10% connectivity; the assembly of 150 is a CHOSEN size, recall cued with 75. Size sweep 50 to 500: 100 fails pattern completion, 150 sits at the cutoff (Q about 0.03), 200 or more works reliably, above 500 activity self-sustains. The cutoff depends on inhibition. **The "100 to 150 floor" was mis-stated** (D22, D23, D36 item 6.5, D36a B4). DERIVED (owner): working assemblies have about 20 own-assembly inputs per member (0.10 x 200). **The floor is restated as own-assembly inputs per member, about 20, consistent with the Guzman-derived rule (about 3x the inputs-to-fire count), not as a cell count.** Kopsick 2024: still unread.
   - **B4 re-read against it (DERIVED from D36a section 5.8's numbers; own inputs per member = p_ca3_ca3 0.10 at S10c sizes x co-firing carriers):** the recommended (i-a) at 2x S10c gives 114 to 130 carriers, so 11.4 to 13.0 own inputs per member: **OUT**, about 0.6x the floor of about 20. Only if all 240 ensemble cells of a group co-fire does it reach about 24: IN, at the edge. The biology-q control arm (27 to 31 carriers) gives 2.7 to 3.1: OUT. (i-b) at S10c, 95 to 109 carriers, gives 9.5 to 10.9: OUT. Every option at 800 cells (at most 12 carriers, p 0.10 at D16 sizes) gives at most 1.2: OUT. A carrier count of about 200 at p 0.10 would meet the floor; at 2x S10c that needs q about 1.0 with 10 to 15 repeats (190 to 238 carriers, D36a table). The model's own inputs-to-fire count (9 to 79, D36a section 5.8) is the larger gap and is S5(c)'s subject.
2. Tsao, Moser, Moser 2013: object cells 3.34 and 4.32 Hz in the 22.5 cm zone, trace cells 2.89 and 4.49 Hz (z > 2 and z > 5); background 1.6 to 2.2 Hz; example peaks 10 to 20 Hz (maximum 36.3). Most traces fade by 1 h and are mostly gone by 3 to 4 h; 6 cells at an overtrained location persisted up to 17 days. **Supports the r_on bracket 1 to 5 Hz as an in-event mean** (D36 item 3.1).
3. Priestley 2022 Neuron final: preprint values unchanged; 130 laps per session; onsets geometric with mean 6. p* is not printed; DERIVED (owner) about 0.022 per cell on lap 1, **consistent with D36a's 0.021**. Place-coding fraction from preprint Fig S1C, read from the figure (ESTIMATE): medians 0.12 to 0.25.
4. Insausti and Amaral 2012: no per-cell synapse counts, no LEC and MEC split. **K = 250's basis remains Treves and Rolls 1992 and Rolls 2013 (3,600 perforant inputs per CA3 cell); Amaral 1990 still unread.**
5. Lakhani et al. 2024 eNeuro: after GABA-A block only the in-burst spike rate recovered reliably (6 h in cultures, 0.5 to 3 h in chick cord); the overall rate did not. Note for the package (not for D36a): it supports a separate fast in-event rate controller on a different effector from the slow mean-rate loops.


**D36a addendum 2 (owner, 2026-11-01, after the 12-paper verification pass audits/2026-11-01_verification_pass.md and the R3 B1c failure; recorded before any code of it).** Owner, verbatim: "B1c bug: approve the fix (unconditional skip: if ext_skip[i]: continue). Do not run it alone. Build it together with the D36a kernel change (plat_step trigger) as one version, since both need the same re-checks: 1. Paste D36a with these corrections from the 12-paper pass: Kopsick floor qualified (training-protocol specific, not biological; own-assembly inputs 3.7 to 15 at p 0.025, DERIVED); Treves and Rolls 1992 VERIFIED (upper bound, rat), Rolls 2013 prints 3,600, LEC/MEC share ASSUMPTION. 2. Build, then on the PC: check-gen, R1, B7/B8, B5', B5'k, B6', R3 local (B1c to B4). 3. M1 ruling changed: the identity proof is void (it compared two buggy versions). The D10 record is one R2 re-run on neura-1 on the final fixed D36a version (about 1 h, 0.25 EUR), pass rule arms A and C. 4. Then R3 cloud part (B1a, B1b). Any failure stops and comes to me."
1. **Kopsick et al. 2024:** the "assemblies under 150 do worse" finding holds only with additional training (65 or 95 presentation sets) and follows the paper's own learning-rate scaling; it is training-protocol specific, not a biological floor. Own-assembly inputs per member in that model, DERIVED at p 0.025: 3.7 at size 150, 6.9 at 275, 15.0 at 600. The restated floor of addendum 1 (about 20 own-assembly inputs per member, Luboeinski 2021 derived) stands; Kopsick does not support a cell-count floor.
2. **K = 250's basis:** Treves and Rolls 1992 VERIFIED (full text, p. 190 and Fig 2: "up to 3750 PP synapses in the rat (Amaral et al., 1990)"), an upper bound in the rat; Rolls 2013 prints 3,600; Amaral 1990 itself unread (paywalled). The LEC and MEC share of these synapses is an ASSUMPTION (neither source gives it).
3. **The B1c fix:** the kernel's ELI skip line becomes unconditional, "if ext_skip[i]: continue" (it was "if ext_on and ext_skip[i]", so in windows without events the ELI cells ran the membrane update with noise and drew from the kernel stream, against D36 item 3.1). With the switch off, ext_skip is all false, so the base is unchanged. Built as one version with D36a's plat_step trigger.
4. **M1 ruling replaced:** the bit-identity proof is void. The D10 record of the fixed D36a version is one R2 re-run on neura-1, pass rule arms A and C (addendum 2 of the owner, above; Part A of D36a).

---

## D37 (2026-11-02, declared before any code or run of it; no recall score): set-1 pair STDP removed from the base rule; BTSP, sum conservation and lived-time decay kept; B01 re-checked at S10c; D36a resumes on the new base

**Tags.**
- **PRINTED [ec]**: printed in the source as quoted in audits/2026-11-01_ec_ca3_stdp_literature.md (the source kind,
  abstract or full text, is given there). **PRINTED [fam]**: as quoted in audits/2026-11-01_familiarity_lec_literature.md.
  Not re-read here.
- **VERIFIED-R [file]**: an earlier project audit read the text and quotes it; nobody re-read it today.
- **NOT FOUND**: searched for in the named audit and not found (search described there).
- **DERIVED**: arithmetic on PRINTED numbers, shown. **MINE**: my arithmetic on project values, shown.
- **SHOWN [file]**: in a committed project record. **ESTIMATE**: a forecast with stated inputs.
- Privacy: no email or personal data sent anywhere; no .env or secret read.

**Owner ruling (TUNING_LOG 2026-11-02), verbatim.** "Re-run result accepted: set-1 pair STDP off on plastic days
raises the D27r one-day read from 0.31 to 0.55, detection kept, A1 still fails. Ruling: draft D37 (text only, no
code) removing set-1 pair STDP from the base rule, BTSP and sum conservation kept."

### 0. Summary

- **Change.** Set 1 (EC to CA3) loses its pair-STDP step (wstep on set 1 = 0 at construction, all lived time:
  waking windows, D3 slots, sleep). Set 1 then changes only by BTSP on plateau cells, by sum conservation (which
  now acts only on cells whose set-1 sum BTSP moved) and by lived-time decay toward w0. Sets 2, 3, 4 unchanged.
- **Why.** No pair-STDP study at PP to CA3 exists (NOT FOUND [ec]); in vivo place input is reshaped by BTSP; the
  model's own interventions (F, G; the D27r re-run) show set-1 pair STDP causes the next-day ensemble fall and cost
  0.24 of one-day hit at S10c (SHOWN).
- **Predicted set 1 after a plastic day:** all set-1 synapses p5/p50/p95 = 1.000/1.000/1.000 exactly at 800 cells
  and at S10c (non-plateau cells untouched bit for bit). Plateau cells: about 9 EC(P) inputs at 1.97 to 2.03 x w0
  at sum convergence, the other about 184 at 0.950 to 0.952, both then pulled toward w0 by decay.
- **B01 re-check (R6a):** all six filters H1 to H6 re-read on days 1 and 2, seeds 101 and 102, old set 2, PC 28
  min 0 EUR (or a 4-day form with gate (c) reported, neura-1 34 min 0.14 EUR). Re-tune only if a filter fails,
  as a new entry declared first.
- **Resume:** D37 build checks, then D36 R5 T1 on fresh seeds 105 and 106 with a paired plasticity-off arm, then
  R6 to R10 as D36 orders them. r_on 2.804 Hz stands (R4 ran with plasticity off, so it is bit-identical under D37).

### 1. Literature basis

**1.1 No pair-STDP evidence at EC to CA3.**
- No pair-STDP experiment at perforant path to CA3, in vitro or in vivo: **NOT FOUND [ec] section 1.4** (PubMed and
  Europe PMC searches described there; 188 hits screened).
- What exists at PP to CA3 is non-pair plasticity only: weak HFS made effective by co-active mossy fibres, NMDA
  dependent (McMahon and Barrionuevo 2002, PRINTED [ec], abstract); in vivo tetanic LTP, MPP NMDA dependent, LPP
  "not blocked" by NMDA antagonist and blocked by naloxone (Do et al. 2002, PRINTED [ec]); associative LTP from
  trains (Martinez et al. 2002, PRINTED [ec]); LTD only after 600 pulses at 5 Hz, "but not at 1 Hz" (Fung et al.
  2011, PRINTED [ec]); MF-primed intrinsic excitability gating PP Hebbian LTP (Eom et al. 2025, PRINTED [ec]).
- At physiological calcium single pre/post spike pairs "are unable to induce any synaptic modification in 1.3 and
  1.5 mM calcium" (Inglebert et al. 2020, PRINTED [ec], CA3 to CA1 slices). In CA3, a single bAP paired with input
  gave no LTP (2.2 +- 2.4%); three APs at 200 Hz gave 44.9 +- 9.9% (Brandalise et al. 2016, PRINTED [ec], recurrent
  synapses).
- The model's step, a_plus x 2 w0 = 0.020 x 2 = 0.040 x w0 per near-coincident pair, is about 16 x the per-pair
  slice change at supra-physiological Ca: (124 - 100)% / 100 = 0.24% (Inglebert, 3 mM) and (178 - 100)% / 300 =
  0.26% (Mishra, 2 mM); 4.0 / 0.25 = 16 (DERIVED [ec] section 1.3).

**1.2 BTSP shapes place input in vivo.**
- Place fields in CA1 "produced in vivo in a single trial by potentiation of input that arrived seconds before and
  after complex spiking" (Bittner et al. 2017, PRINTED [ec], abstract); tau_b 1.31 s, tau_f 0.69 s, about 3.12x
  potentiation (PRINTED [ec], full text, raw).
- "BTSP, rather than Hebbian spike-timing-dependent plasticity (STDP), best explains PF shifting dynamics"; "BTSP
  occurs in CA3" (Madar et al. 2025 Nat Neurosci, PRINTED [ec], abstract); preprint heading "STDP is too weak to
  explain PF shifting dynamics" (PRINTED [ec], full text via fetch).
- Limit: direct BTSP at EC to CA3 synapses is NOT FOUND [ec] section 6; Madar infers CA3 BTSP from field dynamics
  without naming the input. Bittner and Milstein synapses are CA3 to CA1.

**1.3 Biology expects stable CA3 over a day (the outputs set-1 pair STDP broke).**
- CA3 population rates flat across days (Karlsson and Frank 2008, VERIFIED-R [fam], PRINTED [fam] "~0.3 Hz");
  no novelty effect on CA3 rates (Larkin et al. 2014, PRINTED [fam]); CA3 PV correlation 0.80 at 30 h and no rate
  change across time (Mankin et al. 2012, PRINTED [ec], full text via fetch); CA3 day-to-day field correlation
  0.70 (Dong et al. 2021, PRINTED [ec]).
- PP depression with familiarity: NOT FOUND [fam] section 2.
- Model with set-1 pair STDP: non-ensemble rate +32% (0.39 to 0.52 Hz), CA3i +20 to 30%, ensemble in-event rate
  halved after one plastic day (SHOWN results/d36/checks/r5fg.json, TUNING_LOG 2026-11-01 F and G): OUT.

**1.4 Sets 2 and 3: kept or removed (stated and justified).**
- **Set 3 (CA3 to CA3), kept.** It is the one plastic set with pair data at its own synapse: 1 Hz pairing x 300 gave
  178.0 +- 22.1%, window "nearly symmetric and surprisingly broad", half-duration 142 ms, no LTD branch (Mishra et
  al. 2016, PRINTED [ec], 2 mM Ca, room temperature, P21 to 29); single-bAP pairing no LTP, bursts yes (Brandalise
  2016, PRINTED [ec]). The evidence supports some timing rule here, but not the model's form (asymmetric 20 ms window
  with an LTD branch, single-spike pairs). That mismatch is a later entry, not D37. Set 3 spread after one day is
  small: 0.96/1.00/1.04 (SHOWN r5fg.json).
- **Set 2 (D36 ELI, LEC-like to CA3), kept in D37, flagged.** It is also a perforant path, so the NOT FOUND of 1.1
  covers it as much as set 1, and LPP to CA3 LTP is NMDA independent and opioid dependent (Do 2002, PRINTED [ec]),
  which a pair rule does not represent. I keep it for three reasons: (i) F isolates set 1: with set-2 pair STDP still
  on, the day-2 window medians recovered fully (7.83 and 8.63 Hz against 7.44 and 8.15 without plasticity; SHOWN
  r5fg.json); (ii) removing it leaves set 2 with no rule at all (BTSP is set 1 only), a design change for the event
  path, not a removal; (iii) one change per entry keeps D37's re-checks attributable (D36 item 13.2's own reason).
  Its one-day spread (0.92/1.00/1.08, SHOWN r5fg.json) is reported in every plastic run. Owner decision S1 below.

### 2. What sum conservation does to set 1 without pair STDP

**2.1 Kernel facts (SHOWN cpm/circuit.py, cpm/circuit_d18.py).**
- Set-1 changes come from four places only: the pair-STDP lines (v = w - g a_minus wstep y_post; v = w + g a_plus
  wstep x_pre), the BTSP line (runs only where IS > 1e-6, i.e. on a cell with a plateau), _scale after every plastic
  run() call (f = 1 + scale_rate (target / cur - 1), scale_rate 0.5, fixed targets set at build, per post cell and set),
  and decay(lived_s) (w = w0 + (w - w0) exp(-t / 6 d)). The package hand-back (pkg.py) is off.
- With wstep[set 1] = 0 both pair lines return w exactly (w - 0.0 = w). On a cell with no plateau the set-1 sum
  equals its target exactly, so f = 1.0 and decay leaves w0 at w0. **Non-plateau cells keep every set-1 weight at w0,
  bit for bit.** SHOWN in F: set 1 1.0/1.0/1.0 after S1 on both seeds, with 2 and 1 plateaus.
- In-degree (MINE on SHOWN values): p_ec_ca3 0.15; 193 EC inputs per CA3 cell (D36 item 13.2); EC(P) = 60 active
  cells per place (cpm/encoder.py ACTIVE = 12 + 40 + 4 + 4), so 60 x 0.15 = 9 EC(P) inputs per cell (Binomial, SD
  sqrt(60 x 0.15 x 0.85) = 2.8; about 5 to 14 across cells). SHOWN at S10c: 1,071 to 1,076 EC(P) synapses onto 120
  plateau cells, 8.9 per cell (results/d27r_nostdp/d27r_record_nostdp.json).

**2.2 One plateau cell, step by step (MINE).**
1. BTSP: EC(P) inputs go from w0 to **2.07 to 2.14 x w0** (D19 G3 anchors: 2.070 at onset 500 ms, 2.139 with ET
   saturated, SHOWN D19 item 4; under D36a onsets are uniform in the window, median over 1 s, so ET is near
   saturation). Other inputs fire at the 0.5 Hz background: ET = 0.5 / 40 = 0.0125, q+(0.0125) about 3e-4 and q- about
   0 (btsp_q with a+ 0.24, b+ 30.3; a- 0.09, b- 2,261), so dW about 2 x 2.27 x 3e-4 x 0.8 s = 0.001 x w0: unchanged
   to 0.1% (D20's route-neighbour ESTIMATE 0.997 to 1.008).
2. Sum excess: 9 x (2.07 - 1) = 9.63 to 9 x (2.14 - 1) = 10.26 w0 units over a target of 193: e0 = 0.0499 to 0.0532.
3. First _scale call: f1 = 1 + 0.5 (1 / 1.0499 - 1) = 0.9762 to 1 + 0.5 (1 / 1.0532 - 1) = 0.9748. EC(P) 2.02 to
   2.09; others 0.975 to 0.976. Check: SHOWN f1 at S10c = 1.9545 / 2.0031 = 0.9758 (d27r_record_nostdp.json).
   With 8.93 inputs at 2.003 alone f1 would be 0.9778; the 0.002 gap means about 0.9 w0 of extra gain on non-EC(P)
   inputs (about +0.5% each), inside D20's route-neighbour range (MINE).
4. Every later plastic call halves the remaining excess. Limit factor F = 193 / (193 + excess) = 1 / 1.0499 =
   **0.9525** to 1 / 1.0532 = **0.9495**. At convergence: EC(P) 2.07 x 0.9525 = **1.97** to 2.14 x 0.9495 = **2.03**;
   other inputs **0.950 to 0.952** (BTSP potentiation forces about 5% depression on the cell's other 184 inputs).
   Across cells (EC(P) count 5 to 14, W 2.10): F = 193 / (193 + 1.10 n) = 0.972 (n 5) to 0.926 (n 14); others 0.93 to
   0.97, EC(P) 1.94 to 2.04.
5. Decay: with the sum at target, deviations sum to zero and decay shrinks them all by D(t) = exp(-t / 6 d) without
   moving the sum, so the two rules no longer fight. D = 0.920 at 0.5 lived day, 0.846 at 1 day (exp(-1/6)). EC(P)
   = 1 + (0.97 to 1.03) D; others = 1 - (0.048 to 0.050) D. Next-morning read (t 0.5 to 1 d): EC(P) **1.82 to 1.95**.
   Check: from SHOWN W_pre 2.003, 1 + (2.003 x 0.9516 - 1) x (0.846 to 0.920) = 1.77 to 1.83, against SHOWN read levels
   1.796 to 1.831 (d27r_record_nostdp.json): consistent.
6. Per plateau cell, p5/p50/p95 over its 193 inputs at end of day: about **0.95/0.95/0.96** for a cell with 9 or fewer
   EC(P) inputs (9 / 193 = 4.7%, under 5%, so p95 falls among the depressed inputs); for 10 or more EC(P) inputs
   p95 lands on the group boundary and jumps toward 1.9. Report p99 and max beside p95 for plateau cells.

**2.3 All set-1 synapses after one plastic day (MINE).**

| Base | Plateau cells per plastic day | Share of set-1 synapses touched | p5/p50/p95 | min, max |
|---|---|---|---|---|
| 800 cells, D36a trigger | 1 to 3 (SHOWN r5d, r5fg) of 800 | 1/800 = 0.13% to 3/800 = 0.38% | **1.000/1.000/1.000** | 0.93 to 0.97; 1.8 to 2.1 |
| S10c, D36a trigger | 1.8 to 3.2 per first own window (D36a 6.1) x 3 to 5 windows = 5 to 16 of 8,000 | 0.07% to 0.20% | **1.000/1.000/1.000** | as above |
| S10c, deterministic trigger (the D27r re-run) | 3 windows x 120 = 360 of 8,000 (fewer with overlap) | below 1: 360 x 184 / (8,000 x 193) = 4.3%; above 1: 0.21% | **1.000/1.000/1.000** (p5 at the edge: 4.3% < 5%) | 0.93 to 0.97; about 2.0 |
| 800 cells, old rule (SHOWN T1) | 1 to 3 | 96 to 99% | 0.90/0.99/1.12; non-ensemble EC(P) p95 1.25 to 1.27 | 0.02 to 0.10; 2.93 to 2.95 |

Set-1 synapses: 800 x 193 = 154,400 at 800 cells; 8,000 x 193 = 1,544,000 at S10c (MINE).

**2.4 What this means biologically.** Without pair STDP, sum conservation acts only where a plateau moved the sum,
so it becomes a heterosynaptic rule triggered by strong postsynaptic activity, which is the condition the data
require (Chistiakova 2014; Volgushev 2016; Field 2020, PRINTED [ec]). Direction IN. Size and target differ: the model
spreads about -5% over all other inputs, Field measured -21.7 +- 4.1% on the originally largest unpaired inputs
(PRINTED [ec]). Speed differs: the model acts per window (seconds); Field's onset is 15 to 20 min, El-Boustani's up
to 2 h (PRINTED [ec]). Both are declared departures, not fixed here.

### 3. Exact rule change

- **Code path: wstep[set 1] = 0 at construction**, behind a new switch d37_set1_pstdp_off in a new runner or
  subclass on D36a (as done in a0/d27r_nostdp.py and a0/d36_r5fg.py, SHOWN). Not the kernel-branch skip: wstep = 0
  leaves the kernel source and hash unchanged (no check-gen or R1 re-run needed), and it is the exact intervention
  F and the D27r re-run tested. Cost: the set-1 loops still run, so wall time is unchanged.
- Applies to all lived time (sleep replay included: plast_gain x a x 0 = 0).
- Every path that rescales wstep (pkg.py hand-back multiplies wstep and wstep_orig) keeps 0 at 0; a build check
  asserts it after every run call.
- **D21 gate:** inert on set 1 (it gated only set-1 pair STDP); kept in code so the switch-off identity holds.
- **Kept unchanged:** BTSP constants and cap 3; one plateau per cell per window; D36a trigger (p* 0.021, q 0.144,
  h 0.145, k 2.26); sum conservation (scale_rate 0.5, fixed targets, every plastic call); decay tau 6 d; sets 2, 3, 4
  and their rules; a_plus, a_minus, taus (still used by sets 2 and 3); w_ec_ca3 4.5, p_ec_ca3 0.15, 40 Hz encoder.
- **Switch off = D36a exactly.** New version under D11, hash recorded at build.

### 4. Build checks (PC, gated; a fail stops D37 and goes to the owner)

- **C1 switch-off identity:** D37 switch off equals D36a, 800 cells, seed 101, one plastic lived day: state hash, V
  hash, spike count equal. P about 0.97.
- **C2 wstep assertion:** max |wstep| over set 1 is exactly 0 after every run() call (package, turn-on, sleep paths).
  P about 0.98.
- **C3 plasticity-off identity:** R4's final bisection step, seed 101, under D37 equals the R4 record bit for bit (wstep
  is read only when plastic_on). P about 0.97. This keeps r_on 2.804 Hz without re-calibration.
- **C4 F identity:** D37 T1 on seeds 101 and 102 equals the F rows of r5fg.json (set distributions, day-2 windows).
  P about 0.85 (F zeroed wstep just before S1; any plastic step before S1 would break equality). A mismatch is
  explained before R5, not tuned.
- **C5 set-1 distribution:** after S1, non-plateau set-1 weights equal w0 exactly. P about 0.97.
- Cost: C1 and C3 about 80 to 102 s each (73 s x F 1.1 to 1.4, SHOWN D36 item 10); C4 about 2 to 4 min (r5fg took 383
  s for 6 rows, SHOWN); C2, C5 free. About 8 min PC, 0 EUR (MINE).

### 5. B01 re-check at S10c (R6a; old set 2, so the change is attributable)

**5.1 Which filters.** All six. H1 to H6 are read from the same runs (the cost is the run, not the filter), so
none is skipped. At risk, from the D27r re-run's day 1 (SHOWN): H3 (cue fractions up: non-ensemble 0.115 to 0.118
against 0.092 to 0.098) and H1's CA3i (13.97 to 14.30 against 12.01 to 12.48 Hz, still far inside 1 to 60). H4 looks
safe (L4: 0 cells above 100 Hz on all five seeds, SHOWN). H5: set-1 maximum about 2.1 x w0 against cap 3, so no set-1
synapse at cap. Score S_A and S_B are reported, never used: no selection is re-run (D24 item 8).

**5.2 Design.** B01 (a0/s10c_grid/B01.json) plus D37, old set 2, D21 gate inert; seeds 101 and 102 (D24's filter
seeds); lived days 1 and 2 with guard cues and day probes, as the grid. Report every plastic set's p5/p50/p95.
Optional 4-day form (owner O3): seeds 101 to 104, days 1 to 4, gate (c) reported, not gating.

**5.3 Cost (MINE; SHOWN rates).**
- 2-day form: 212 sim s per run (SHOWN D24 item 4). PC, one S10c job at a time: 2 x 212 x 4.011 = 1,701 s = **28 min,
  0 EUR**. neura-1: 1,266 s / 345 sim s = 3.67 wall s per sim s (the D27r re-run, 10 in parallel); 212 x 3.67 = 778 s
  + 420 s setup = 1,198 s = 20 min, 1,198 / 3,600 x 0.2452 = 0.08 EUR. Saves 8 min, under 20: **PC** by the owner's
  rule.
- 4-day form: 440 sim s per seed (SHOWN D24 item 10). PC: 4 x 440 x 4.011 = 7,059 s = 118 min. neura-1: 440 x 3.67 =
  1,615 s + 420 = 2,035 s = **34 min, 2,035 / 3,600 x 0.2452 = 0.14 EUR**. Saves 84 min at under 1 EUR: **neura-1** by
  the rule.
- Machine: H1 to H6 are absolute thresholds, so either machine is valid. Comparisons to B01's values are report-only;
  B01 and the D27r re-run were made on neura-1, so a PC run compares across machines (within the ULP band, D36
  machine check) and a neura-1 run compares on the same machine.

**5.4 Predictions (ESTIMATE; inputs: D27r re-run day 1, B01 grid and confirmation values, all SHOWN).**

| Measure | Prediction | P |
|---|---|---|
| H1 all layers in band, both seeds and days; CA3 day 1 0.42 to 0.46 Hz, CA3i day 1 13.5 to 14.8 Hz | pass | 0.95 |
| H2 no 1 s layer window above 50 Hz, no silent layer | pass | 0.9 |
| H3 cue mean day 1 10.5 to 12.5% (B01 9.4 to 9.8% x 0.1165 / 0.095 = 1.23); no cue above 30%; at most 5 of 24 under 5% | pass | 0.8 |
| H4 at most 80 CA3 cells above 100 Hz; CA3i at or under 60 Hz | pass | 0.95 |
| H5 weights in [0, cap], at most 20% at cap per set; set 1 at cap 0 | pass | 0.97 |
| H6 no fault, no traceback | pass | 0.95 |
| All six on both seeds and days | pass | 0.7 |
| S_A (reported): B01 2.75 (SHOWN) rises to about 4 to 5.5 (CA3i term about 1.4, cue term about 3) | rise | 0.8 |
| Set 1 p5/p50/p95 after day 1 | 1.000/1.000/1.000 | 0.95 |
| 4-day form only: gate (c) day-4 cue mean at or above day 2 on at least 3 of 4 seeds (B01 missed by 0.2 to 1.1 points; D29 (i) put the sparsening on the excitatory side) | pass | 0.4 |

**5.5 If a filter fails.** Stop and report. No re-tune inside D37. A re-tune is a new entry (D37b) declared before
any run, with its grid, scores, predictions and cost, and it needs the owner to lift D24 item 8 ("no new grid").

### 6. Which past results are superseded and which stand

Rule: a run with plasticity off throughout, or with a+ = a- = 0, is bit-identical under D37 and stands exactly. A run
where set-1 pair STDP acted on a plastic day stands as a record of the old rule but is no baseline for D37.

| Result | Status under D37 | Why |
|---|---|---|
| D19 (a+ = a- = 0), D21 item 3 single-cell (b) anchors, D20 C0/C3 | **stand** | no pair STDP in them |
| D36 R1, R2 (D10 plasticity-off, arms A and C), R3 B1a to B4, D36a R2 re-run and B5', B6' | **stand** | plasticity off or switch-off identities |
| D36 R4 (r_on 2.804 Hz) | **stands** (C3 proves it) | nursery day 1, plasticity off |
| D36 R5 diagnostics (1), (2), option C items on day 2, option D noplast arm | **stand** | plasticity-off days |
| D36 R5 T1 FAIL (103, 104), T2, T3, T4; diagnostic (3); option D T1 rows | **superseded** (records of the old rule) | plastic S1 with set-1 pair STDP |
| D36 R5 F and G | **stand**; F is D37's T1 on 101 and 102 (C4) | wstep 0 during S1 |
| D27r (hit 0.31) | record stands; superseded as the S10c one-day reference | set-1 pair STDP on day 1 |
| D27r re-run (hit 0.55) | **stands** as the nearest record of B01 + D37 on the old set 2; not a D36-base result | wstep 0 at construction |
| D18, D20 decomposition, D21 outcome, D29 (i) and (ii), D30 | lost already under D36; also lost under D37 | plastic, old rule |
| D18 "about half the increment is pair STDP" | stands as a record; under D37 EC(P) W at window end is BTSP only | |
| D24, D24a-rev, B01 selection | **basis lost** (H1 to H6 measured with set-1 pair STDP); re-checked in R6a | |
| D34 (f), D35 (f'), (g'), (h') | lost already under D36; re-measured in R7 to R9 on the D37 base | |
| D32 single-cell, D34 (r1-i), (r1-ii), (e), D35 (c), (e) | **stand** | unit checks |
| D10, D13 (48-day), D15, D16 and older versions | records stand; not baselines (D11) | other versions |
| D4/D4b sum conservation (fixed targets, owner 2026-10-29: part of the plasticity rule, heterosynaptic bound) | **kept**, now acting only on plateau cells' set 1 | |

### 7. How D36a resumes on the new base

1. Paste D37; build; C1 to C5 on the PC (about 8 min, 0 EUR).
2. **R5 T1 on fresh seeds 105 and 106** (800 cells, world 1; 101 and 102 were calibration and F, 103 and 104 the R5
   failure; 105 is fresh at 800 cells, its S10c use in D27r is a different circuit). Arms: T1 as declared, plus a
   paired plasticity-off day-1 arm (diagnostic (2) form) on the same seeds, so a T1 miss can be assigned. T1 to T4 as
   declared; r_on 2.804 Hz; every plastic set's p5/p50/p95 reported. Cost: 4 rows, about 255 to 383 s (r5fg: 383 s
   for 6 rows, SHOWN), **4 to 7 min PC, 0 EUR**, world built on the PC.
3. R6a (section 5) can run beside step 2 (it does not depend on it): PC after step 2, or neura-1 in parallel in the
   4-day form.
4. **R6 onward as D36 item 9:** R6 (S10c T1-S, T2, T3 on B01 + D36 + D36a + D37, seeds 101 and 102, H1 to H6 re-read,
   not re-tuned), R7 (f'), R8 (g'), R9 (h'), R10 (800-cell settling pilot). D36 item 10 costs stand (R6 30 to 34 min PC
   or 50 min 0.20 EUR cloud; R7 0.11 to 0.13 EUR; R9 0.02 EUR). Machine rule (owner ruling as relayed; the logged
   line was not found by my search of TUNING_LOG): any neura-1 run compared to PC references (R6, R7, R9) uses the
   world built on the PC and shipped.

**7.1 Predictions for R5 on 105 and 106 (ESTIMATE).** Inputs (SHOWN): with set-1 pair STDP off, F day-2 window
medians were 1.05 and 1.06 x the plasticity-off values (7.83 / 7.44, 8.63 / 8.15); on held-out seeds 103 and 104 the
plasticity-off day-2 value in T1's declared measure was 4.04 and 5.34 Hz, below calibration's 6.0.

| Measure | Prediction | P |
|---|---|---|
| T1 / paired plasticity-off arm, same seed | 0.9 to 1.15 on both seeds | 0.8 |
| T1 in 5 to 7 Hz | both seeds | 0.3 |
| T1 in 5 to 7 Hz | at least one seed | 0.6 |
| Non-ensemble day-2 window rate and CA3i within 5% of the paired arm (F: -0.8%, -2.3% and -2%, -1.5%) | both seeds | 0.8 |
| T4 non-ensemble day-1 rate within 10% of base | both seeds | 0.6 |
| Set 1 after S1, all synapses | 1.000/1.000/1.000 | 0.95 |
| Plateau cells: other inputs 0.93 to 0.97; EC(P) 1.85 to 2.05 at end of S1 (scored only if a plateau occurs; 0 to 3 expected) | in range | 0.7 |

Reading declared now: a T1 miss with the ratio near 1 is the day-2 operating point on these seeds (R5's own note on
calibration day versus test day), not a D37 failure; it goes to the owner with no recalibration and no T1 change.

### 8. What D37 cannot claim

- That EC to CA3 has no Hebbian plasticity. Associative, MF-gated, HFS and 5 Hz LTD forms exist (1.1); none is
  modelled, so set 1 now learns only through BTSP.
- That BTSP acts at EC to CA3 synapses (NOT FOUND); it is carried from CA1 data.
- That sum conservation is biological in size, target or speed (2.4).
- That sets 2 and 3 have biological rules (1.4).
- Any recall, read score or licence (D11); that the D27r gain (0.31 to 0.55) carries to the D36 base (it was the old
  set 2); that A1 passes (0.55, 0 of 5 seeds, SHOWN).
- That B01 is a tuned operating point for D37: it was selected with set-1 pair STDP on, and day 1 moves up (SHOWN).

### 9. Declared numbers changed

- Set-1 pair-STDP step: 0.040 x w0 per pair becomes **0** (wstep on set 1). a_plus 0.020, a_minus 0.021, taus 20 ms
  unchanged (sets 2 and 3).
- D21 gate: inert on set 1.
- D20 classes: set-1 acc_ltp and acc_ltd are exactly 0.
- D27r item 4 read-level row: the sleep pair-STDP note on set 1 no longer applies.
- D36 item 13.2 binding line: not triggered (w_ec_ca3, p_ec_ca3 and the 40 Hz encoder unchanged); r_on 2.804 Hz kept
  through C3.
- New prediction rows (4, 5.4, 7.1); new reported fields: per plastic set p5/p50/p95 and, for plateau cells, p99 and max.
- Unchanged: every TESTS_DECLARED threshold, T1 to T4 and their bands, H1 to H6, D24 item 8, the D36a trigger values.

### 10. Owner decisions (kept apart)

| # | Kind | Decision | Options and numbers | Auditor's recommendation |
|---|---|---|---|---|
| S1 | scope | Set-2 pair STDP | keep in D37 (attributable; F shows it is not the cause) or remove now (leaves set 2 static) | keep; a later set-2 entry with its own literature step |
| S2 | scope | Set-3 pair STDP form | keep as is, or a later entry toward Mishra's symmetric 142 ms window with burst dependence | keep now; later entry |
| O3 | money / time | R6a form and machine | 2-day PC 28 min 0 EUR; 2-day neura-1 20 min 0.08 EUR (same machine as B01); 4-day neura-1 34 min 0.14 EUR (adds gate (c)) | 4-day on neura-1 (tests D29 (i) directly, under the cloud rule) |
| T1 | time | Build and checks before R5 | C1 to C5 about 8 min PC; R5 4 to 7 min PC | proceed after paste |
| S3 | scope | Paired plasticity-off arm in R5 | add (about 2 min) or not | add |
| S4 | scope | A failed H filter | stop (D37b declared first, needs D24 item 8 lifted) | stop |

### Sources (all as quoted in the named audits; identifiers there)

Bittner 2017 Science 357:1033 (PMID 28883072); Brandalise 2016 Nat Commun 7:13480 (27848967); Chistiakova 2014
Neuroscientist 20:483 (24727248); Do 2002 J Neurophysiol 87:669 (11826036); Dong 2021 Nat Commun 12:2977 (34016996);
El-Boustani 2018 Science 360:1349 (29930137); Eom 2025 J Physiol 603:4005 (40538127); Field 2020 Neuron 106:842
(32213321); Fung 2011 Synapse 65:677 (21190218); Inglebert 2020 PNAS 117:33639 (33328274); Karlsson and Frank 2008
J Neurosci 28:14271 (19109508); Larkin 2014 Hippocampus (24596296); Madar 2025 Nat Neurosci 28:848 (40113934);
Mankin 2012 PNAS 109:19462 (23132944); Martinez 2002 Brain Res 940:86 (12020879); McMahon and Barrionuevo 2002
J Neurophysiol 88:528 (12091576); Mishra 2016 Nat Commun 7:11552 (27174042); Volgushev 2016 J Neurosci 36:8842
(27559167).

Owner decision (2026-11-02), verbatim: "D37 approved as drafted. Paste, build, run C1 to C5 on the PC. Decisions: S1 keep set-2 pair STDP in D37 (attributable); queue a set-2 entry with its own literature step soon, since the PP NOT FOUND applies to it too. S2 keep set 3 now; the later set-3 entry should consider Mishra 2016 (symmetric 142 ms, burst-dependent) together with Li 2024 (symmetric CA3 BTSP on recurrents). O3 4-day R6a on neura-1, with the PC-built world shipped. T1 proceed. S3 add the paired plasticity-off arm. S4 stop on a failed filter. Declared now for R5: if T1 misses on 105/106 with the T1/paired ratio near 1, the next step is option E (multi-day calibration over nursery days 1 to 3, plasticity off), declared before it runs and checked on fresh seeds; no recalibration without that entry."


---

## D38 (2026-11-02, declared before any code or run of it; a runner change, no model change): worlds built once on the PC and shipped to neura-1

Owner ruling (2026-11-01, verbatim): "Before any future neura-1 run compared to PC references: build each seed's world once on the PC, serialize it, ship it, and have the runner load it with a hash check instead of rebuilding. No change to cpm/world.py logic; declare it as a runner change. Plus a guard: each cloud run checks its threshold-based world choices (pairs, items) equal the PC's. Kernel and state comparisons stay exact everywhere." Owner (2026-11-02): "Proceed: declare the world-shipping runner change in DEVIATIONS first (build each seed's world on the PC, serialize, load on neura-1 with a hash check, guard threshold-based choices), then build the R6 and R6a harness and cloud script (smoke step, job-folder-only fetch, limit at 2x), then launch on neura-1. Any failure stops and comes to me."

Why: the 2026-11-01 machine check found the world's place-overlap matrix differs between the PC (i7-13700K, numpy AVX2 paths) and neura-1 (AMD EPYC Genoa, AVX-512 paths) by up to 94 ULP (relative 1.2e-14) in overlap_P_Pc (TUNING_LOG). Threshold-based world choices (pair choice at overlap 0.30, designed items) could flip between machines.

1. **What:** a new module a0/world_ship.py (a0/worlds.py is the existing A0 selection module and is not touched). On the PC, `python -m a0.world_ship build --seeds ...` runs cpm.world.build(seed) unchanged and writes results/worlds/w<seed>.pkl (pickle of the world dict) with a manifest results/worlds/manifest.json: per seed the sha256 of the file and a choices fingerprint (sha256 of the canonical JSON of home, pairs, items, every moment's time, day, place, dwell and events, and the overlap matrix as float64 bytes).
2. **Runner change:** with the environment variable NEURA_WORLD_DIR set, a0/world_ship.install() replaces cpm.world.build in that process by a loader: if w<seed>.pkl exists it is loaded, its sha256 checked against the manifest (a mismatch raises and fails the run), and returned; otherwise cpm.world.build runs as before (for seeds not shipped, for example the nursery search's invalid seeds 9001 and 9002, which raise). cpm/world.py is not edited. Without NEURA_WORLD_DIR nothing changes (PC runs are as before).
3. **Guard (gated on the cloud, before the counted runs):** for every shipped seed, the loaded world's choices fingerprint equals the PC manifest's (a failure stops the job), and neura-1's own rebuild of the same seed is fingerprinted and reported beside it (report-only: it shows whether this machine would have flipped any threshold choice).
4. **Scope:** every neura-1 run compared to PC references from now on (R6 at S10c and R6a here; later R7, R9). Kernel and state comparisons stay exact.
5. **Build check (PC, before the first cloud use):** with NEURA_WORLD_DIR pointing at the PC-built files, one 800-cell lived day (D36a base, seed 101) gives the same state hash, V hash and spike count as without it.


---

## D39 (2026-11-02, declared before any code or run of it; a test-scoring change, no model change): T1 counts only cells with an own-event field, as in the band's source

Owner ruling (2026-11-02, verbatim): "T1 band: option 2. Keep 5 to 7 Hz; correct who T1 counts to match the source. Declare first (DEVIATIONS), text only: Inclusion rule from Mizuseki 2012 as printed: a cell counts in T1 if its own-event rate peak exceeds 2 Hz (map the "peak > 2 Hz, coherence > 0.7" field criterion to our event windows, stated exactly; no 1 Hz variant). Source tags as in the band report; mean-vs-median label UNLABELED, probable median. Disclose that the effect on seeds 101 and 102 was seen before the rule was chosen (sensitivity table), so 101/102 cannot confirm it. Apply to all seeds and both sizes; re-score R5 (7 min PC re-run) and R6 beside the old scores. Confirmation: S10c T1-S under the rule on two fresh seeds never used at S10c, predictions declared first, on the PC (cloud saves under 20 min). My prediction: both IN 5 to 7 Hz, P about 0.6. Report also the included fraction per seed (biology: only a minority of cells have fields). R7 to R10 wait."

Why: the T1 band 5 to 7 Hz rests on Mizuseki et al. 2012 (Hippocampus 22:1659, PMC 3718552) CA3 in-field means, 5.12 Hz open field and 7.1 Hz linear track (Results; Fig. 5G "Average within- field firing rate", Fig. 7H "Average in-field firing rate"; VERIFIED, main-session re-read via NCBI efetch). Those values cover only cells with a field: Fig. 5 legend, "only neurons with place fields with >2 Hz peak and >0.7 spatial coherence are included" (VERIFIED); field definition, Methods: "a contiguous set of pixels of at least 225 cm2 where the firing rate was above 10% of the peak rate in the field and the peak firing rate was >2 Hz" (VERIFIED). The population summary of 5.12 and 7.1 Hz is UNLABELED; sibling values in the same paragraph are medians with rank sum tests, so probably medians (DERIVED). T1 so far counted every ensemble cell with an own event. Komorowski 2013's 7.0 Hz is a median PEAK (Table 1, VERIFIED) and no longer anchors the band (audits/2026-11-02_t1_band_literature.md).

1. **Mapping of the field criterion to event windows (exact).** In the T1 measure (day 2, plasticity off, waking), an own-event window of cell c is a run call (one visit window, one place) with ELI groups on, at least one of which has c in its ensemble (c.ev_ca3[g]). The cell's own events are the distinct keys (place, sorted tuple of the active groups that contain c). For each key e, r(c, e) = spikes of c summed over that key's windows divided by their summed time (a rate-map "pixel": one event, averaged over its passes). peak(c) = max over e of r(c, e). **c counts in T1 if peak(c) > 2 Hz** (strict, as printed). No 1 Hz or other variant.
   - Not mapped, stated: spatial coherence above 0.7, contiguity of at least 225 cm2 and the 10%-of-peak edge need a spatial rate map; an event window has no spatial extent, so they have no counterpart and are dropped. No smoothing (Mizuseki's maps are smoothed; one event is one value here).
   - The T1 statistic itself is unchanged: for each counted cell, own-event spikes over own-event time (union of its windows); T1 = median over counted cells, band 5 to 7 Hz unchanged.
2. **Scope:** every T1 from now on, both sizes (800 and S10c), all seeds. Nothing else in R5 or R6 changes (T2, T3, T4 as before).
3. **Disclosure:** the effect on seeds 101 and 102 at S10c was seen before the rule was chosen (sensitivity table in TUNING_LOG 2026-11-02, a threshold on the in-event mean: 101 median 5.67 all, 7.07 at 2 Hz or more; 102 3.94 all, 5.91). Seeds 101 and 102 cannot confirm the rule. Also disclosed: r_on was calibrated (R4, 800 cells, seeds 101 and 102) to an all-cell median of 6.0 Hz; the rule removes low-rate cells, so medians under it sit higher than the calibration point, and some seeds may now pass 7 Hz. No re-calibration is part of D39.
4. **Re-scoring (report beside the old scores):**
   - R5 (D37 R5, 800 cells, seeds 105 and 106): T1 re-run on the PC with the inclusion read (T1 only; same code path, bit-equal counts expected).
   - R6 (S10c, seeds 101 and 102): T1-S re-run on the PC with the inclusion read (the saved R6 files have no per-window data). The D37 R5 and R6 re-runs must reproduce the old all-cell medians exactly (check).
   - Not re-scored: D36 R5 on seeds 103 and 104 (pre-D37 base, superseded) and R4 (the calibration itself).
5. **Confirmation:** S10c T1-S under the rule on seeds **107 and 108** (never used in any run; 101 to 105 were used at S10c by D27r, 106 at 800 cells by D37 R5), B01 + D36 + D36a + D37 with a0/params_d36_s10c.json, worlds built on the PC, one job at a time (PC above 75% with one). Pass: both seeds IN 5 to 7 Hz under the rule.
6. **Reported per seed:** n candidate cells (all with an own event), n counted, the counted fraction of candidates and of all CA3 cells, the all-cell median (old score) beside the rule median, 5th/50th/95th of peak(c) and of the counted rates. Biology for the fraction: Mizuseki 2012 linear track, 31.0% of CA3 cells with fields by peak rate (VERIFIED in the ensemble-rate report, audits/2026-11-01_ensemble_rate_report.md); the model's candidates are ensemble cells on one day, so the fractions are not the same denominator (stated beside them).
7. **Predictions (declared before any run of D39):**
   | Item | Prediction | Basis |
   |---|---|---|
   | Owner: 107 and 108 both IN 5 to 7 Hz | P about 0.6 | owner |
   | Mine: 107 and 108 both IN | P about 0.45 | 102-like seeds land near 5.0 to 5.9, 101-like seeds near 6.3 to 7.1 (the upper edge) |
   | R6 re-score 101 IN | P about 0.6 (rule median 6.0 to 7.1; peak(c) at least the cell's mean, so more cells count than in the 2 Hz mean cut) | sensitivity table, ESTIMATE |
   | R6 re-score 102 IN | P about 0.7 (rule median 4.8 to 5.9) | same |
   | D37 R5 re-score, 105 and 106 both IN | P about 0.4 (all-cell 6.41 and 6.64 move up, toward 7) | calibration point, item 3 |
   | Counted fraction of candidates | 0.75 to 0.92 on every seed, P about 0.7 | 2 Hz mean cut kept 0.70 to 0.78; the peak cut keeps more |
   | Counted fraction of all CA3 (S10c) | 3 to 7%, P about 0.8 | about 400 of 8,000 |
8. **Cost (PC, no cloud):** D37 R5 T1 re-runs at 800 cells about 2 x 2 min; S10c T1-S about 7 min each x 4 (101, 102, 107, 108), one at a time. About 35 min in all. The cloud would save under 20 min, so the PC (owner's rule).


---

## D40 (2026-11-02, declared as text only; a standing test rule, no code, no run): the lesion rule

Owner rule (2026-11-02, verbatim): "Lesion rule: every built region must keep doing its own job when another region is removed or silenced, and must fail in the specific way the published lesion data show, no more and no less." Owner (same message): "Draft the lesion test suite, with predictions declared before any run, starting with regions already built ... Each lesion is a switch with a switch-off identity check, report-only at first, PC, 0 EUR. Literature step to confirm each lesion's printed spared/impaired pattern in full text before it becomes gating. Not now: after the T1 rule and fresh-seed confirmation. Add to the research queue."

1. **Rule (standing, general):** for every built region, each published lesion that removes or silences another region (or a pathway or plasticity) has a test: the spared functions must stay within their intact range, and the impaired function must fail in the published direction and size, no more and no less. TESTS_DECLARED.md stays frozen; the existing lesions 8a to 8c are kept and fall under this rule.
2. **Form of each lesion:** one switch in the runner (no kernel edit where possible); with the switch off the run is bit-identical to the base (identity check: state hash, V hash, spike count, as D38 check-pc). Report-only at first, PC, 0 EUR.
3. **Gating:** a lesion becomes gating only after a literature step reads its spared and impaired pattern in full text (VERIFIED), with the printed effect sizes turned into bands, declared before its first gating run.
4. **Order:** after D39 (T1 rule) and its fresh-seed confirmation. Suite draft and predictions in RESEARCH_QUEUE.md Q8; each lesion is declared as its own numbered entry, with predictions, before any run.


---

## D41 (2026-11-02, declared before any code or run of it): r_on re-calibrated at S10c under the D39 field-cell rule; T1 at 800 cells report-only; confirmation on seeds 109 and 110

Owner ruling (2026-11-02, verbatim): "D39 confirmation FAIL accepted. Next, declared before any run (new entry): 1. Calibrate r_on at S10c only, under the D39 field-cell rule, plasticity off as R4: pooled field-cell median 6.0 Hz over calibration seeds 101, 102, 107, 108. Use R4's measured slope to cut bisection steps. 2. 800 cells: T1 becomes report-only (no learning claims are ever made at 800 cells, D36a ruling). State this as a scope decision, not a band change. 3. Confirm on fresh S10c seeds 109 and 110 under the rule, predictions declared first. Mine: both IN, P about 0.6; the seed spread (about 1.6 Hz) is the main risk. If the spread alone makes per-seed passing unreliable, bring that as a finding; no band change. 4. Machine: price PC vs neura-1 by the cloud rule (likely neura-1, PC-built worlds shipped). Under 1 EUR. R7 to R10 and the lesion suite wait."

1. **Calibration (S10c only).** Harness as R4 (a0/d36_r4.py one_day): nursery world 9003, one waking day with the S1 schedule, that night's sleep skipped, **plasticity off**, R1 off; parameters B01 + D36 + D36a + D37 at S10c (a0/params_d36_s10c.json) with d36_r_on overridden. Per cell, own-event windows, keys and peak(c) exactly as D39 item 1 on that day; a cell counts if peak(c) > 2 Hz. **Target: the pooled median, over counted cells of seeds 101, 102, 107 and 108, of own-event spikes over own-event time = 6.0 +/- 0.2 Hz** (R4's tolerance). Common random numbers across steps (same seeds, same code path).
   - Disclosed, as in R4: the calibration measures nursery day 1 with plasticity off; T1-S measures day 2 after a plastic day 1. The R6 paired arm put the plasticity effect on the T1 median at 1.000 and 1.007.
2. **Steps (R4's slope).** R4's measured elasticity near its target, d ln(median) / d ln(r_on) between r_on 2.734 (5.639 Hz) and 3.024 (7.035 Hz), is **2.199** (MINE, from results/d36/checks/r4.json). Step 1: r_on = 2.804 x (6.0 / 6.565)^(1 / 2.199) = **2.692**, where 6.565 Hz is the pooled field-cell median of D39's four S10c seeds at r_on 2.804 (day-2 T1 measure, ESTIMATE for day 1). Each later step: secant in ln(r_on) against ln(median) through the last two steps (step 2 uses 2.199 from step 1). If a bracket exists (one step below 6.0 and one above) and the secant leaves it, bisect in ln(r_on) inside the bracket. Limits [1.0, 5.0] Hz as R4; at most 6 steps. Stop and bring to the owner if no step lands within 6.0 +/- 0.2 Hz, or a step would leave [1.0, 5.0].
3. **Output:** the calibrated value goes to a new file a0/params_d41_s10c.json (written by the analysis, never by hand). a0/params_d36_s10c.json and a0/params_d36_800.json are not changed. Earlier results stay scored at r_on 2.804.
4. **800 cells, scope decision (not a band change):** from now on T1 at 800 cells is report-only. No learning claim is ever made at 800 cells (D36a ruling), so the 800-cell T1 neither gates nor licenses. The band (5 to 7 Hz), the D39 rule and the statistic are unchanged. The 800-cell r_on (a0/params_d36_800.json, 2.804) is not re-calibrated.
5. **Confirmation:** T1-S under the D39 rule (a0/d39.py measure: nursery S1 plastic, then day 2 plasticity off) at the calibrated r_on on S10c seeds **109 and 110**. These have never been used at S10c (101 to 105 by D27r, 101 and 102 by R6, 107 and 108 by D39); 109 and 110 were used only at 800 cells, plasticity off, in D36 R2 (a0/d36_r2.py), never for T1. Pass: both IN 5 to 7 Hz.
6. **Seed-spread finding (reported, not gated).** At the calibrated r_on, the four calibration seeds' per-seed field-cell medians give a between-seed SD s. P(one seed IN) = P(|z| < 1 / s) for a normal centred at 6.0 Hz (MINE; s from 4 seeds is uncertain, so its 90% chi-square interval is reported beside it). If P(one seed IN) < 0.8, this is brought to the owner as a finding that per-seed passing is unreliable from the spread alone. No band change either way.
7. **Machine (cloud rule).** A one-day S10c job is about 5 to 6 min (ESTIMATE: half of a T1-S job's 9 to 10 min, which covers the nursery entry plus two days; this is not yet measured). PC, one job at a time (RAM above 75% with one): 4 seeds x 5 to 6 min = 20 to 24 min per step; 2 to 4 steps (40 to 96 min) plus confirmation 2 x 10 min = **60 to 116 min**. neura-1 (cpx62, 16 vCPU, 0.245 EUR/h): the 4 seeds run in parallel, 5 to 6 min per step, so 10 to 24 min; plus setup, check-gen, D38 guard and 1% smoke about 9 min, and confirmation in parallel about 10 min: **29 to 43 min, about 0.12 to 0.18 EUR**. The cloud saves 31 to 73 min (at least 20) for under 1 EUR, so **neura-1**, with the PC-built worlds 1 and 9003 shipped and the D38 guard gated (D38). Cloud safety set as before: smoke first, job-folder-only fetch, hard limit 2x the estimate (90 min).
8. **Predictions (declared before any run of D41):**
   | Item | Prediction | Basis |
   |---|---|---|
   | Calibrated r_on | 2.60 to 2.78 Hz, P about 0.7 | step 1 value 2.692 from D39 day-2 data and R4's slope |
   | Steps to tolerance | at most 3, P about 0.7 | slope-guided start |
   | Spread of the 4 calibration seeds' medians (max minus min) at the calibrated r_on | 1.2 to 2.0 Hz, P about 0.7 | D39: 1.6 Hz at r_on 2.804 |
   | Seed-spread finding triggered (P(one seed IN) < 0.8) | P about 0.55 | D39's 4 seeds give s about 0.82 Hz, so P(one seed IN) about 0.78 |
   | Owner: 109 and 110 both IN | P about 0.6 | owner |
   | Mine: 109 and 110 both IN | P about 0.5 | about 0.78 per seed at s 0.82, minus the day-1 against day-2 gap |
   | Counted fraction of candidates on 109 and 110 | 0.68 to 0.82, P about 0.7 | D39: 0.70 to 0.80 at S10c |

**D41 addendum (2026-11-02, after the run; known risk, no action now).** Owner (verbatim): "Record the observation as a known risk, no action now: T1-S runs 0.35 to 0.80 Hz below the calibration point (day-1 vs day-2 condition), implied per-seed pass rate about 0.6. If later fresh seeds fall below 5 Hz, the declared fix is calibration in T1-S's own condition (day 2 after a plastic S1), as its own entry. Add the NaN guard to the calibration search."
- Known risk: the calibration day (nursery day 1, plasticity off) has a seed spread of 0.27 Hz; T1-S (day 2 after a plastic S1) spreads 1.6 Hz (D39) and sat 0.35 to 0.80 Hz below the calibration median on 109 and 110. Implied per-seed pass rate about 0.6 (ESTIMATE, D41 report).
- Declared fix, if a later fresh seed falls below 5 Hz: r_on calibrated in T1-S's own condition (day 2 after a plastic S1, D39 rule), as its own numbered entry.
- NaN guard: a0/d41.py calibrate stops with a status when a step has no counted cells or a non-finite median (step() returns NaN instead of raising on an empty pool). A harness change only; the D41 result is unchanged.


---

## D42 (2026-11-02, declared before any code or run of it): R7 to R10, the stability package on the D37 base at 800 cells, with three report-only additions

Owner ruling (2026-11-02, verbatim): "R7 to R10 plan approved. Decisions: 1) option A (800 cells, D37, r_on 2.804); 2) machine at launch from measured free RAM, as proposed; 3) all three report-only additions (Q7a, common-mode i4 arm, O1 weighting log); 4) option (ii): after an R9 fail, R10 still runs report-only, licenses nothing, moves no gate. Declare D42 first as text, then build and run in the plan's order. Any fail stops and comes to me, except the pre-declared R10 report-only branch. Note for after R10: if R9 fails as predicted, the next item is a package redesign entry from the literature already gathered (separate fast in-event controller, Lakhani 2024; circuit-level inhibitory homeostasis, Joseph and Turrigiano 2017; controllers on different statistics or curvatures, Cannon and Miller 2017; Q1 calcium sensors), literature step first, then the D40 lesion suite."

Plan: audits/2026-11-02_r7_r10_plan_draft.md (approved). Predictions P1 to P27 are that file's, unchanged, and are scored there.

1. **Base (option A).** Parameters: prepare(dict(d36_params("800"), **a0/params_pkg_800.json, d37_set1_pstdp_off=True)), that is D16 sizes, D36 fields with a0/params_d36_800.json (r_on 2.804), the package centre and D0 tables from params_pkg_800.json, and D37. Runner: D36Runner on D36Circuit (its kernel carries the package lines; check-gen). D41's r_on is not applied (S10c only). The pre-D36 gain values in params_pkg_800.json are not used by any R7 to R10 rule: R7 measures with O1 and S at gain 0, and R9 and R10 read the new file of item 4. params_pkg_800.json is not edited.
2. **R6.9 build checks (PC, gated; a fail stops):**
   - check-gen of the D36 kernel and of the package kernel.
   - Switch-off identity: the composed parameters with pkg_o1, pkg_scaling, pkg_handback, pkg_settle and r1_background false and with istdp_from_day 3 and istdp_r0_days 2 (D37's values; the package file's 1 and 99 only mean something with O1 on, which overwrites the Vogels update) give, on one plastic day at 800 cells, seed 101, the same state hash, V hash and spike count as D37 (a0/d37.py day1 with d37_set1_pstdp_off).
   - (b') neutral settings on the composed base, as a0/pkg.py check_b: scaling with tau_H infinite, hand-back with tau_H infinite, settling with 0 days, each equal to off; O1 with tau_O1 infinite equal to off on weights, V, currents, counts, rates and cue means.
   - The a1 (arms B and T), a2 and b re-runs on the D35 version, as a0/pkg.py (open since TUNING_LOG 2026-11-01).
   - D37 C2 holds in every run call of every R6.9 to R10 run (the D36Runner assertion raises a harness fault otherwise); the number of checked calls is reported.
3. **R7 (f'), D35 item 3 protocol unchanged**, on the base of item 1 (nursery 9003, S1 plastic with O1 and S at gain 0, then one waking day with plasticity off and sleep skipped from deep copies; arms s+-, all+-, i4+- at +-0.1 in ln w on the same 10% of CA3; R 8, repetition seeds default_rng([seed, 35, j]); seeds 101 and 102 set the values, 103 held out). Report-only arm: **i4cm+-**, every CA3 cell's set 4 x exp(+-0.1), giving a common-mode inhibitory gain. Outputs as the plan, with 5th/50th/95th of w over w_start for sets 1 to 4 at the end of S1 (and p99 and max for plateau cells).
   - Builder's reading: the O1 weighting log is not in R7, because O1 does not act there (gain 0 on S1, plasticity off on the measured day); it is in R10.
4. **R8 (g') on seed 103**, D35 item 4 limits unchanged ((g'-1) K p90 at most 2 per day per class; (g'-2) max K x t_max / T_w at most 0.25; tau_O1 0.5 reported). t_max recomputed from the world 1 and 9003 schedules without overwriting results/pkg/checks/tmax.json. The analysis writes G_ref,S, G_ref,I and r_I,ref to a **new file a0/params_d42_800.json**. An R8 fail stops the package (D35 owner decision); R9 and R10 are not run.
5. **R9 (h')**, D35 item 5 with its owner declarations and D36 item 9: the D34 (h) cell with 60 set-4 inputs, w4 3.0, Poisson CA3i at r_I,ref; calibrated by bisection to 0.5 Hz (calibration seed 181,000); kappa_S = 1 / (G_ref,S x 2), lambda = 1 / (G_ref,I x 1) / (r_I,ref x T_w) from item 4; the P-A hand-back at every day advance from the end of day 2 (w4 <- w* + (w4 - w*) exp(-1 / tau_H), w* 3.0 mV, tau_H 2, clip [0, 15]) as a0/d35_hp_diag.py; 8 days; reads 300 s on days 6 and 8. Pairs H exp(+-0.1) at w4 3.0 and w4 x exp(+-0.1) at H 1; each pair its own noise seed block (from 182,000, shared inside the pair), each run its own read seed (from 184,000). **Gated: the first pair of each type (4 runs)**, pass per D35 (read within 20% of 0.5 Hz on day 6, ln H never at a bound, paired overshoot at most 25% of d). Report-only: 5 more pairs per type on further seed blocks. An R9 fail pauses the package and comes to the owner, **and R10 then runs report-only (owner decision 4, option ii): it licenses nothing and moves no gate.**
6. **R10 settling pilot**, D31 item 8 (d) unchanged (seed 101, centre, nursery 9003, closure rule, at most S8, D24b runaway stop), on the base with item 4's file. Outputs per settling day: rbar, r*, H, e, waking rates (ensemble, other, CA3i, readers), 5th/50th/95th of sets 1 to 4 (w over w_start), H, r*, w* and H_bg, fractions at bounds, daily hand-back and O1 amounts, snapshot hash at closure. Report-only additions:
   - **O1 weighting log:** per CA3 cell, over waking plastic windows with O1 on, the CA3i spikes onto the cell (sum of its set-4 inputs' counts) and the held error e_i (err(r*, rbar) before the window); spike-weighted mean e = sum(n_I e) / sum(n_I) against time-weighted mean e = sum(t e) / sum(t).
   - **T1 under D39 after closure (report-only by scope, D41 item 4):** after the pilot's outputs are taken, the runner re-enters the nursery and lives day (closure day + 1) with plasticity off and sleep skipped; own-event rates and the D39 rule as a0/d39.py (builder's reading: the nursery day after the closure day).
7. **Q7a (report-only, B01 without the package, S10c, seed 101, 4 lived days, R6a's run exactly: a0/d37_r6.py r6a job).** Builder's reading of the plan's method, with no kernel copy: for a Vogels synapse, the day's net change satisfies dw / eta = sum over pre spikes of (y_post - alpha) + sum over post spikes of x_pre, so with the counts n_pre, n_post over the plastic waking time T where set 4 learns (set4_gain above 0, not in sleep), (a + b) = (dw / eta + n_pre alpha) / (n_pre n_post tau / T), where a and b are the plan's normalised mean traces. This identifies the sum a + b (not a and b apart), which is what r_eff = 2 r0 / (a + b) needs. Synapses at 0 or 15 mV at the start or end of the day are excluded (clipping breaks the identity); per post cell the median over its synapses. Days 3 and 4 (set 4 learns from day 3). Identity gate: the run's per-day rates, cue means and set distributions equal R6a seed 101's stored values to every digit (same machine, neura-1); if not, Q7a is reported void.
8. **Order and stops:** R6.9 (PC) -> R7 + Q7a (one neura-1 session if the PC's measured free RAM fits fewer than 10 jobs; the PC otherwise) -> R8 (analysis; on the server in the session and re-run on the PC from the fetched files) -> R9 (PC) -> R10 (PC). Any fail stops and comes to the owner, except item 5's pre-declared R10 report-only branch. Each step starts after the previous record is committed.
9. **Cost (plan section 3):** about 0.13 to 0.18 EUR (at most 0.36 with one cloud retry); compute and checks 50 to 71 min; with reviews and the build 1.6 to 2.7 h.
10. **After R10 (owner note):** if R9 fails as predicted, the next item is a package redesign entry from the literature already gathered (Lakhani 2024 fast in-event controller; Joseph and Turrigiano 2017 circuit-level inhibitory homeostasis; Cannon and Miller 2017 controllers on different statistics or curvatures; Q1 calcium sensors), literature step first, then the D40 lesion suite.

**D42 addendum (2026-11-02, before any Q7a run).** Owner (verbatim): "Q7a caveat: the a+b inference from net weight change holds only for set-4 synapses that never touched 0 or the cap during days 3 to 4. Exclude clipped synapses from r_eff, report how many were excluded per cell class, and say if the exclusion biases toward low- or high-rate cells."
- Item 7's exclusion becomes a per-window test (a sufficient condition, so conservative): in each run call where set 4 learns, a synapse with start weight w_s, its pre and post counts n_pre, n_post in that call, and traces x0, y0 at the call's start cannot reach 0 if w_s - eta alpha n_pre > 0 (each pre spike subtracts at most eta alpha), and cannot reach 15 mV if w_s + eta (n_pre (y0 + n_post) + n_post (x0 + n_pre)) < 15. A synapse failing either test in any call of the day, or at a bound at the day's start or end, is "possibly clipped" and excluded.
- Reported per day and cell class (ensemble, other): synapses on the class, possibly clipped, cells with every synapse excluded, and the clipped fraction by the class's rate quartile (low to high), which shows any bias toward low- or high-rate cells.
- Validation done before the run (PC, the real kernel, independent pre and post, eta 1e-9 so nothing clips): (a + b) 5th/50th/95th 1.984/1.988/1.990 against 2 expected.

**D42 addendum 2 (2026-11-02, before the Q7a re-run).** Owner (verbatim): "Q7a re-run with the tight clip test: approved, PC, report-only, when the PC is free. R10 re-run for P25: not needed now; save the daily per-cell O1 record in every future settling run (the redesign's first pilot included)."
- Tight test (replaces the first addendum's cap test as the exclusion rule; the first run's result has been seen and is reported beside it): in the Vogels rule the only decrease is eta alpha per pre spike and every other update adds, so in a run call w(t) >= w_start - eta alpha n_pre and w(t) <= w_end + eta alpha n_pre. A synapse is "possibly clipped" in that call unless w_start - eta alpha n_pre > 0 and w_end + eta alpha n_pre < 15 mV (sufficient: if a clip at 0 happened, w_start - eta alpha n_pre <= 0; if a clip at 15 happened, w_end >= 15 - eta alpha n_pre). Also excluded: at a bound at the day's start or end, or n_pre or n_post zero. The loose test's counts are recorded in the same run for comparison. Same identity gate (R6a seed 101, here on the PC: the R6a reference was on neura-1, so the gate compares per-day rates, cue means and set distributions, and a mismatch is reported as a machine difference, not silently passed).
- Settling runs: the package's daily per-cell record (out["pkg"]["daily"], including O1 amounts per post) is saved in every settling run output from now on, starting with a0/d42.py settle.


---

## D43 (2026-11-02, declared before any code or run of it): package redesign stage 1 (Option B): r* frozen after S2 in the controllers' own statistic, per-cell S only, one circuit-level inhibitory controller; closure rule replaced (a gate change)

Owner ruling (2026-11-02, verbatim): "Package redesign approved, stage 1 = Option B. Decisions: 2(a) r* frozen after S2 in the controllers' own log-average, S1 warm-up; 3 replace the closure rule as proposed, declared as a gate change (same 0.06, Hengen origin, old rule shown to measure sensor noise); 4 (law) gated, (net) report-only, with the entry stating plainly that the gated form differs from the one R9 failed and why. Declare as text in DEVIATIONS first, then build, 4.0, 4.1, 4.2, 4.3 in order on the PC. Any fail stops and comes to me. Save the full daily per-cell record and the Jensen-gap log in every pilot. Stage 2 (per-cell inhibitory matching, Xue 2014; Peng asymmetry) and stage 3 (in-event controller, Lakhani 2024, Q1) stay as later entries. Then the D40 lesion suite."

Draft: audits/2026-11-02_package_redesign_draft.md (approved). Literature: audits/2026-11-02_package_redesign_literature.md, audits/2026-11-02_set4_vogels_literature.md. Predictions N1 to N22 are the draft's, unchanged, scored there.

1. **Why (draft section 1, checked in the code: a0/pkg.py boundary, `rstar = track(rstar, rbar, tauH)`):** during settling r* moves 39% of the way (tau_H 2) toward an 18 s end-of-day sensor snapshot every day and has nothing to return to; the stored closure statistic is reproduced from the per-cell end-of-day gap alone (0.219 to 0.144 against 0.221 to 0.153), and even stationary Poisson cells would sit at about 0.09 a day, above 0.06. R9's per-cell O1 plus hand-back starves S (opposite-sign daily amounts every day). R7's common-mode inhibitory gain is about 0.15 of the single-cell one, so the whole-population loop runs at about 0.12 per day (about 0.033 with the hand-back).
2. **Switch pkg_v2 (runner only; kernel untouched).** With pkg_v2 on, in a new runner on the D42 base (D36Runner, 800 cells, D37, r_on 2.804, a0/params_d42_800.json gains):
   - **Set point:** S1 is a warm-up day (sensor runs; rules at gain 0; S1's boundary initialises rbar to the S1 rate as before). S2 is the sensing day (rules still at gain 0). At the end of S2, r*_i = exp(time-weighted mean over S2's waking plastic windows of ln max(rbar_i, floor)), rbar read after each window's sensor update; then r* is **frozen** (never tracked again).
   - **Per-cell S** unchanged in form and gain (kappa_S = 1 / (G_ref,S x tau_H) = 0.0365 per day), from S3.
   - **Per-cell O1, the P-A hand-back and w* are removed.** Builder's note: O1 cannot simply be switched off, because the kernel applies the Vogels update to set 4 whenever O1 is off. O1 stays on with tau_O1 infinite, so lambda 0 and the held factor is exp(0) = 1.0 exactly: w x 1.0 = w, and the Vogels path stays overwritten (Q7a: no Vogels term with a per-cell r0). pkg_handback false.
   - **Population inhibitory controller**, from S3: per waking plastic window of length t, E_pop = mean over the 800 CA3 cells of (ln max(rbar_i, floor) - ln max(r*_i, floor)), computed before the window and held; at the window's end every set-4 weight w4 <- clip(w4 x exp(kappa_pop (t / T_w) E_pop), 0, 15). kappa_pop = 1 / (G_I,pop x tau_I), tau_I 1 day (Hengen 2013 pFS back by MD2; Ma 2019 inhibition about 24 h ahead).
   - The reader's R1 background rule (fixed set point r_spont) is unchanged and runs from S3.
3. **Closure rule replaced (a gate change, owner decision 3).** Old: median over cells of |delta ln r*| < 0.06 (with the rate and reader rules). With r* frozen the old statistic is identically 0, and under tracking it was shown to measure sensor noise (item 1). New, with the same 0.06 and the same origin (0.15 / sqrt(6), Hengen 2016's about 15% over 6 days, D31 item 6.5): settling closes on the first day k from S4 on such that days k - 1 and k each have |E_pop,day| < 0.06 (time-weighted day mean), median over cells of |delta ln H| < 0.06 (H at the day advance against the previous one), population CA3 rate change under 5% (unchanged), and reader median |delta ln H_bg| < 0.06 (unchanged). At most S8; no closure is a W8 failure and stops D33. D24b's runaway stop is active.
4. **4.0 Gain derivation (analysis only, PC).** G_I,pop = mean over seeds 101 and 102 of the mean over the 800 CA3 cells of -(ln max(n+, f) - ln max(n-, f)) / 0.2 from the R7 files f2_s10?_i4cmp_i4cmm.json, f = the count floor ms / 1000 / T_w; seed 103 held out and reported (K_pop(103) = kappa_pop x G_I,pop(103) + kappa_S x G_S,pop). Also G_S,pop from the all+- files. Written by the analysis to a **new file a0/params_redesign_800.json** (kappa_pop, G_I,pop, G_S,pop, tau_I); params_d42_800.json untouched.
5. **4.1 Build checks (PC, gated):**
   - check-gen (D36 and package kernels; no kernel change).
   - Switch-off identity: the new runner with pkg_v2 off on the D42 switch-off composition (D42 item 2) gives D37's day-1 state hash 05f01d09, V hash 2de13089 and 512,974 spikes (seed 101).
   - D42 package replay: the new runner with pkg_v2 off and the D42 package on reproduces R10's daily records for S1 and S2 (results/d42/settle_s101.json daily[0:2]) to every stored digit.
   - Neutral settings (pkg_v2 on): kappa_pop 0 leaves every set-4 weight bit-unchanged over S1 to S3 while plastic; kappa_S 0 leaves H bit-unchanged; settling with 0 days equals off over 2 lived days.
   - Unit checks: the population update against its closed form to 1e-12; r* from the S2 accumulator against a direct log-average of a logged sequence; the new closure function on synthetic series.
   - D37 C2 holds in every run call.
6. **4.2 Single-cell check (h''), PC.** The gated form **differs from the one R9 failed, and why** (owner decision 4): R9 used kappa_S = 1 / (G_ref,S x 2) with G_ref,S the network's 90th percentile (13.68), so a harness cell with a smaller gain was slower by design and the test mixed the scaling law with the cell's place in the gain distribution; R9 also had per-cell O1 and the hand-back, which starve S (item 1), and it gated per-run reads, which fail settled cells on read noise alone (R9's settled reads wander about 11.5% per run: a per-run 20% band passes about 0.90 per run, 0.66 over 4 runs). h'' tests only D34's law ("a cell at its own G returns e-fold in tau_rec") on the redesigned per-cell rule:
   - Harness: the D34 (h) cell, 60 set-4 inputs at 3.0 mV held fixed (a population controller in a one-cell harness would be per-cell O1 again; no set-4 plasticity, eta4 0), Poisson CA3i at r_I,ref 9.75 Hz, calibrated to 0.5 Hz by bisection (seed 191,000). S on from day 2, rbar sensor T_s = 0.25 T_w, target 0.5 Hz.
   - G_S,cell measured first: +-0.1 in ln H, R 8 repetitions of 300 s (seeds from 190,000, shared between + and -), counts pooled, G = (ln n+ - ln n-) / 0.2.
   - Variants: **(law) kappa_S = 1 / (G_S,cell x 2), gated**; (net) kappa_S 0.0365, report-only, same seeds.
   - Pairs: H exp(+-0.1) at w4 3.0; w4 x exp(+-0.1) at H 1. Noise blocks from 192,000 (shared inside a pair), own read seeds from 194,000. 8 days, rules from day 2, 300 s reads on days 6 and 8.
   - **Gated: the first pair of each type, (law) (4 runs).** Pass per pair: (i) the geometric-mean day-6 read sqrt(r+ r-) within 20% of 0.5 Hz; (ii) |ln(r+ / r-)| / 2 under ln 1.2 = 0.182; (iii) paired overshoot of the started variable at most 25% of its start (for the H pair: max of -(ln H+ - ln H-)/2 at most 0.025); for the w4 pair the started variable w4 is held fixed in h'' (no inhibitory controller in a one-cell harness), so (iii) is vacuous there and reported as such, with the ln H path shown; (iv) ln H never at a bound.
   - Report-only: 5 more pairs per type (law), and every pair under (net).
7. **4.3 Settling pilot (R10 type), PC.** Nursery 9003, centre, pkg_v2 on, kappa_pop from item 4. Seeds **101 gated** (closure by S8 under item 3), **103 report-only**, in parallel. Saved in every pilot (owner rulings): the full daily per-cell record (out["pkg"]["daily"]: rbar, r*, waking rate, H, set-4 mean per post, the day's set-4 amount per post), and the **Jensen-gap log**: per cell per day the time-weighted mean of ln max(rbar, floor), the day-mean waking rate, and their gap ln max(day-mean rate, floor) - time-mean ln rbar; plus E_pop by window and by day and the population factor by day. Report-only: distributions as R10, mean ln H by day, the ensemble/other ratio, T1 under D39 on the nursery day after closure (or after S8; no claim, D41 item 4).
8. **Order and stops:** 4.0 -> 4.1 -> 4.2 -> 4.3, PC, 0 EUR, each after the previous record is committed. Any fail stops and comes to the owner.
9. **Cost (draft section 5.2):** compute and checks 39 to 43 min; with the build and reviews about 2.1 to 3.0 h; 0 EUR.
10. **Later entries (not D43):** stage 2, per-cell inhibitory matching (Xue 2014; Peng 2010 asymmetry), with its own literature step on windup; stage 3, an in-event controller (Lakhani 2024) with a calcium-like sensor (Q1), after its 2x2 gain run. Then the D40 lesion suite.

**D43 addendum (2026-11-02, before 4.1 and 4.2 run).** Order change (owner accepted the recommended option 3): 4.2 (h'') runs now, alongside the Q7a re-run, because it uses the one-cell harness, not the new runner, and its runs are small (tens of MB each); 4.1 runs when the Q7a re-run ends; 4.3 runs after 4.1 passes and after 4.2's result is in, so "any fail stops" still applies before 4.3. Machine (owner rule 2026-11-02: the server when it finishes more than 15 min sooner, counting boot): neura-1 about 12:35 against the PC about 12:30, so the PC.

**D43 addendum 2 (2026-11-02, declared before the run; diagnostic, report-only, PC).** Owner (verbatim): "D43 4.3 FAIL accepted (seed 101 no closure; only the D31 5% rate clause failed, on alternating days; seed 103 closed S6). No fix and no gate change yet. Diagnostic, report-only, PC: re-run the 4.3 pilot on seeds 101 and 103 with a constant daily event schedule (the same events, places and order every nursery day from S1; declare how it is built). Report the same closure table, E_pop and set-4 factor by day, ensemble/other ratio. Predictions declared now: rate clause passes on two consecutive days and both seeds close by S8, P about 0.6 (mine); E_pop sign alternation disappears (no more than one sign change over S3 to S8), P about 0.6. Reading declared now: if alternation persists under constant load, the population loop is too fast for its sampling (tau_I question); if it disappears and closure follows, the rate clause measures event load. Either way the fix is its own entry with the literature step first (Hengen day-to-day rate variability under natural behaviour; tau_I evidence). Q10 and the D40 lesion suite wait."
- Construction: after the runner enters the nursery (world 9003 with the circuit seed's event rewiring, a0/pkg.py rewire_events), every nursery day k gets a copy of day 1's 39 moments with day = k and t = t(day 1) + (k - 1) x 86,400 s; places, dwell times, events and their order are identical every day. One difference stated: nursery days 2 on normally open with a "sleep#n" night event, which day 1 does not have, so under this schedule no day has it. Everything else is the D43 4.3 pilot unchanged (pkg_v2, kappa_pop 2.754, closure rule, at most S8, the same seeds, the saved daily per-cell record and Jensen log). The T1 report-only read after closure uses the same constant schedule. Per-window noise and the plateau schedule's random draws still differ by window index, so constant here means constant event load, not identical days. Outputs results/d43/pilot_const_s101.json and _s103.json. Nothing gates; no gate or parameter changes.

**D43 addendum 3 (2026-11-02, declared before the run; diagnostic, report-only, PC).** Owner (verbatim): "Report-only, PC: re-run the constant schedule on seeds 101 and 103 through S8 without stopping at closure, to check for slow drift over 6 rule days (E_pop, set-4 factor, mean ln H, rates, ensemble/other ratio by day). Prediction: all closure clauses stay passing on every day S3 to S8, P about 0.75."
- Build: the addendum 2 pilot unchanged (constant schedule, pkg_v2, kappa_pop 2.754, seeds 101 and 103), except that the settling loop does not stop at closure: it runs to S8 and records the first closure day. The T1 report-only read uses the nursery day after S8. Outputs results/d43/pilot_constfull_s101.json and _s103.json. Nothing gates; no gate or parameter changes.


---

## D44 (2026-11-02, declared before any code or run of it): the settling rate clause measured on an identical daily probe block (a gate change in what is measured, not in strictness)

Owner ruling (2026-11-02, verbatim): "D44 approved as drafted. Decisions: 1) 1.5 s read per place, C5 noise floor gated; 2) two gated fresh seeds (104, 105) plus two report-only (106, 107); 3) run the constant-schedule control on 104 and 105. Machine: measure free RAM at launch; if only 2 jobs fit, run the pilots on neura-1 (saves 33 to 41 min, about 0.15 EUR). Record the measurement finding in the entry: the D31/D43 clause divided by all simulated time including sleep, so it also tracked waking share (about 5 of the 14 points on S4). Declare first, build, C1 to C8 on the PC; any fail stops and comes to me. Then Q10 and the D40 lesion suite." Earlier (verbatim): "use the identical daily probe block (Hengen 2013 fixed block, Mankin 2012 identical sessions) as the rate clause's measure; keep the 5% threshold unchanged, so only what is measured changes, not how strict it is. Report the whole-day rate change beside it, report-only. Declare the probe block's content (places, events, order, duration) before any run, and test on fresh seeds with the varied schedule, predictions first."

Draft: audits/2026-11-02_probe_block_draft.md (approved as drafted). Literature: audits/2026-11-02_rate_stability_literature.md. Predictions B1 to B20 are the draft's, unchanged, scored there.

1. **Measurement finding (recorded per the owner).** D31 item 6.5 names the clause "population CA3 waking rate", but the code (D43 settle, rr["ca3"] from cpm/run.py _rates, line 220) divides the day's CA3 spikes by **all simulated time of the day, sleep included** (1 s settle + 20 s sleep). So the D31/D43 clause also tracked the day's **waking share**, which the nursery schedule sets (the same for every seed). D43 seed 101 on S4: waking rate +8.5% times waking share +5.3% gives the shown +14.1% (1.085 x 1.053 = 1.142), so about 5 of the 14 points came from waking share. Waking share alone moves that measure by about -5.0, -4.3, +5.3, +4.7, -0.1, -6.0 and +6.1% on S2 to S8 (DERIVED from the D43 pilot files, draft item 0.2).
2. **The probe block (declared, draft item 1):** the 24 places of the nursery world 9003 (place index 0 to 23, the nursery encoder patterns; the 6 novel patterns excluded), **no events**, in index order 0 to 23 every day. Each item: weight-restored cue, set_place(pattern), 200 ms settle (discarded), **1,500 ms read**, set_place(None), restore: 1.7 s per item, 40.8 s simulated per day, 36.0 s read. **Where:** the end of every settling day S1 to S8, after the day's last moment (the 22:00 home sleep) and before the day's log record and advance; no lived time passes. **Plasticity and package rules off** (plastic false; the circuit is driven directly, so the runner's sensor, _wake, E_pop, the Jensen log, the day's rates and D4 never see the block). **Random streams:** for item i the circuit generator is replaced by default_rng([circuit seed, 44, i]) and the ELI window index by 10^9 + i, so the block's input and noise are identical every day. **Restore:** every circuit attribute (arrays in place, the generator object, the ELI index, counts, max1s, last_rec, other scalars) is put back after each item; the runner's sim_s is not advanced. D37 C2 (set-1 wstep exactly 0) is checked after every block run call and counted. **Stored per day:** per item the integer CA3 and CA3i read counts, the block rate r_B = (sum of the 24 x 800 CA3 read counts) / (800 x 36.0 s), and the block hash.
3. **The clause:** settling closes on the first day k from S4 such that days k - 1 and k each have |E_pop,day| < 0.06, median |delta ln H| < 0.06, **|r_B(k) / r_B(k - 1) - 1| < 0.05** (replacing the whole-day CA3 rate change; threshold unchanged), and reader median |delta ln H_bg| < 0.06. At most S8; D24b's runaway stop active. r_B is taken on S1 and S2 too. **Report-only beside it, every day:** the whole-day CA3 rate change exactly as D43 computed it; the waking plastic CA3 rate change (_wake); the waking share (waking plastic time over the day's simulated time); the block CA3i rate and the block ensemble and other rates.
4. **Build checks C1 to C8 (PC, gated; a fail stops):** C1 check-gen (no kernel change). C2 block off: seed 101, S1 and S2, daily[0:2], pkg_daily[0:2] and boundaries[0:2] equal results/d43/pilot_s101.json to every digit. C3 block on: the same three records equal D43, and a fingerprint over every circuit array and scalar attribute and the runner's state (rbar, r*, sim_s, _wake, generator states) is bit-equal before and after every block. C4: the block hash is equal on S1 and S2, and the block run twice on one state gives equal count arrays. **C5 (gated) noise floor:** on the end-of-S2 state the block 6 more times with streams default_rng([seed, 44, 1, j, i]), j 1 to 6: SD of r_B over the 7 runs at most 1.25% of their mean; effective Fano factor reported. C6: r_B recomputed from the stored integer counts equals the stored value bit for bit, and the clause value equals the history entry. C7: closure function on synthetic series (the D43 cases with the block entry in the rate slot; a 14% whole-day and 1% block series closes; the whole-day entry never affects closure). C8: D37 C2 holds in every run call, block calls included.
5. **Test (after C1 to C8 pass):** varied nursery schedule, pkg_v2, kappa_pop 2.754, block on, the new clause, each run continued to S8 after its first closure (D43 addendum 3 form). **Seeds 104 and 105 gated** (both must close by S8; the result is the first closure day), **106 and 107 report-only**. Control, report-only: 104 and 105 on the constant schedule (D43 addendum 2 construction) with the block, to S8. T1 report-only after S8. Seeds 104 to 110 were never used in a package or settling run (D42, D43 used 101 to 103).
6. **Reading declared now (draft item 4):** if the block clause passes on the varied schedule, D43's fail came from what was measured (input load and waking share). If it fails on the varied schedule and passes on the constant one, the network state itself swings with daily load through the population inhibitory loop, and the next item is the tau_I / kappa_pop question with its own entry, not a change of measure.
7. **Machine and cost (draft item 6):** build checks on the PC (9 to 11 min, 0 EUR). Pilots: free RAM measured at launch; if 3 jobs fit, all on the PC (46 to 50 min); if only 2 fit, neura-1 runs the 6 pilot jobs at once (34 to 36 min, about 0.14 to 0.15 EUR; the owner's 15-minute rule: 33 to 41 min earlier than the PC at 2 jobs), under the usual cloud safety (jobkit trap, watchdog, alarm, smoke first, job-folder fetch, limit 2x).
8. **Then:** Q10 (Vogels removal from the base without the package), then the D40 lesion suite.


---

## D45 (2026-11-02, declared before any code or run of it): the set-4 Vogels rule removed from the base (Q10); base runs beyond 2 lived days use the D43 package

Owner ruling (2026-11-02, verbatim): "Q10 approved as D45. Decisions: 1) option A (istdp_eta 0 via q10_set4_static, guards as drafted); 2) R-a + R-b in one neura-1 wave; 3) gate (c) gated at 3 of 4, with the section 5.2 readings declared. Add to the entry, declared now: after D45 the base has no CA3 rate homeostasis. From now on any run longer than 2 lived days (including future multi-day learning tests) uses the D43 package (pkg_v2); base-only runs are allowed for 2 days or less, or as declared diagnostics such as R-a/R-b. Drop lesion L1 from base lesion lists, as the draft notes. Order: paste, build, C1 to C7 on the PC, then R-a + R-b on neura-1 (PC-built worlds shipped), then the D40 lesion suite. Any fail stops and comes to me."

Draft: audits/2026-11-02_q10_vogels_removal_draft.md (approved). Literature: audits/2026-11-02_ca3_inhibitory_plasticity_literature.md, audits/2026-11-02_set4_vogels_literature.md. Predictions Q1 to Q12 and the readings are the draft's section 5.2, unchanged, scored there.

1. **Switch (option A).** A runner key q10_set4_static (default false = today's base). With it true, D36Runner sets the circuit's istdp_eta to 0 at construction, so eta4 = 0 and the kernel's do4 = plastic_on and eta4 != 0 is false: no set-4 update runs (both Vogels branches, cpm/circuit_d36.py lines 54, 133 to 137, 152 to 159). Kernel source, circuit build, state-hash composition (set 4, alpha, set4_gain), r0 and alpha are unchanged; days 1 and 2 are unchanged because set4_gain is 0 there. **Guards (C6):** the runner refuses q10_set4_static together with a package that has finite tau_O1 (O1 sits behind the same do4 gate and would silently stop) or with pkg_o1 false while any package rule is on (the kernel would then apply the Vogels update path); and every run call checks that istdp_eta is still exactly 0 (a harness that sets it nonzero after construction raises a harness fault). In the base (no package rule on) every run call also checks that every set-4 weight still equals its build value.
2. **Set 4 afterwards.** In the base: static at its start weight (3.0 mV) for all lived time, sleep included. **The base then has no CA3 rate homeostasis** (D13 retired theta and made set 4 the only CA3 rate rule). Fast feedback inhibition (CA3 to CA3i to CA3, fixed weights) remains. In the D43 package (pkg_v2): set 4 moves only through the population factor, as today; the Vogels path is already overwritten there (tau_O1 infinite, o1d exactly 1.0), so pkg_v2 runs are predicted bit-identical with the switch on (C5).
3. **Standing rule (owner, declared now):** from now on any run longer than 2 lived days, including future multi-day learning tests, uses the D43 package (pkg_v2). Base-only runs are allowed for 2 lived days or less, or as declared diagnostics such as R-a and R-b here.
4. **Lesion L1 dropped from base lesion lists:** with q10_set4_static true, L1 ("set 4 reset to 3.0 mV", D13 item 5) is removed from the runner's lesion states (it is a no-op when set 4 never moves).
5. **Past results that carry the slide (draft section 3, 10 groups, 57 runs):** D13 smoke, D13b re-smoke, the D13 48-day run, A0c, D17 arms N and C, and the D24 confirmation are old-version records: they stand, are not baselines, and are not re-scored. D29 diagnostic (ii), D42 Q7a and its tight re-run measure the slide and stand as the basis. **Only D37 R6a days 3 and 4 must be re-scored** (gate (c) 0 of 4, cue means, rates, set distributions); its days 1 and 2 stand. Runs before D13, with plasticity off, of at most 2 lived days, or in the package with O1 on did not run the rule (draft section 3.2).
6. **Build checks C1 to C7 (PC, gated; a fail stops), draft section 4:** C1 switch off equals a reference made with the pre-switch code (commit 608835c; the reference harness a0/d45_ref.py only reads state) over 4 lived days at 800 cells, seed 101 (state hash, V hash, spike count, set-4 and alpha hashes at every day). C2 switch on: every set-4 weight equals its build value after every run call on days 1 to 4, and sets 2 and 3 and BTSP still change on days 3 and 4. C3 switch on equals C1's switch-off run at the ends of days 1 and 2 (state, V, spikes, alpha). C4 D37 C2 holds in both arms. C5 pkg_v2 with the switch on equals results/d43/pilot_s101.json (daily, pkg_daily, boundaries) on S1 to S4 to every digit. C6 the guards refuse what item 1 says. C7 the set-4 report fields still fill (1.000/1.000/1.000 every day), r0 and per-cell rate/r0 are reported, and the version hash differs from D37's.
7. **Re-checks (after C1 to C7 pass), one neura-1 wave, PC-built worlds shipped (D38 guard):** **R-a (gated)**: the R6a-type 4-day B01 check at S10c (B01 + D37 + the switch, old set 2, D36 off, as a0/d37_r6.py r6a) on fresh seeds **111 to 114** (never used: 101 to 110 are used at S10c); gated H1 to H6 on days 1 and 2 and **gate (c) (day-4 cue mean at or above day 2) on at least 3 of 4 seeds**. **R-b (report-only)**: the same on 101 to 104, paired with R6a; its days 1 and 2 must equal R6a's records. Reported: H1 to H6 on all 4 days, cue means and cues under 5% per day, rates per layer per day, ensemble/other, every plastic set's 5th/50th/95th per day, per-cell rate/r0. R-a and R-b are declared base-only diagnostics under item 3.
8. **Readings declared now (draft 5.2):** if Q2 fails with CA3 more than 15% below day 2 on at least 3 seeds, the slide was not the main cause of R6a's fall (schedule load or sets 2 and 3 instead): reported, no fix. If Q4 fails while Q2 holds, gate (c) measures the excitatory sparsening, not the inhibitory slide: to the owner, with the Q5 (set 2) and Q6 (set 3) entries as candidates. No re-tune inside D45.
9. **Cost:** build checks PC 10 to 38 min, 0 EUR; R-a + R-b one neura-1 wave of 8 S10c jobs, 36 to 57 min, 0.15 to 0.23 EUR (the PC would take about 320 min).
10. **Later entry (RESEARCH_QUEUE Q11):** the adult evidence places CA3 inhibitory plasticity on the CA3-to-interneuron drive (Galvan 2015, Lei and McBain 2004, Galvan 2008), not on the inhibitory synapse; the model's CA3 to CA3i synapses are fixed today and there is no DG to CA3i path. No design here.
11. **Then:** the D40 lesion suite.


---

## D46 (2026-11-02, declared before any code or run of it): set-2 pair STDP removed from the base (Q5)

Owner ruling (2026-11-02, verbatim): "Q5 approved as D46. Decisions: O1 (A): step 3 first, then step 4 on the Q5 base; O2 yes: extend step 3b's four B01 jobs to 4 days as a declared base diagnostic, report-only; O3 (a): 8c void on the Q5 base, replacement event-learning lesion to the D40 suite, literature first. Step 4 machine: owner's call at launch between neura-1 (0.41 to 0.84 EUR, stop rule as drafted) and the PC overnight (7.7 to 8.5 h, 0 EUR, only if AION2 is closed). Ask me before launching step 4. Order: paste, build, C1 to C7 (PC), then step 2 (PC) alongside step 3 + O2 (neura-1, new progress-aware jobkit), then step 4. Any fail stops and comes to me."

Draft: audits/2026-11-02_q5_set2_draft.md (approved). Literature: audits/2026-11-02_set2_stdp_literature.md. Predictions P1 to P15 and the readings are the draft's section 6, unchanged, scored there.

1. **Switch:** runner key q5_set2_pstdp_off (default false). With it true, D36Runner copies and sets wstep and wstep_orig to 0 on every set-2 synapse (c.plastic == 2) at construction, beside the D37 and D45 blocks; the kernel is unchanged; paths that rescale wstep (apply_H, pkg_exc_scale) keep 0 at 0. One key covers the ELI set 2 and the old (B01, D36 off) set 2. Every run call checks that set-2 wstep and wstep_orig are still exactly 0 (a harness fault otherwise) and counts the calls. Guard: the runner refuses q5_set2_pstdp_off together with condition evoff1 (that lesion would be a no-op).
2. **Bit-identical:** every run with the switch off, and every run with plasticity off (wstep is read only when plastic), so r_on 2.804 Hz (800 cells) and 2.7707 Hz (S10c) stand without re-calibration.
3. **Set 2 afterwards:** in the base, static at its build value bit for bit (sum conservation factor exactly 1.0; decay leaves w0; the D36a plateau hazard factor m_i exactly 1.0). In pkg_v2, static on S1 and S2, then one per-cell factor that trails that cell's H (sum conservation toward T0 x H, decay toward w0 x H), zero spread inside a cell; m_i = g_i^2.26, an existing coupling, reported and not changed. BTSP acts on set 1 only (cpm/circuit_d36.py 165 to 195); set 2 enters plateaus only through m_i.
4. **Basis:** pair STDP at LPP or LEC to CA3 is NOT FOUND; the printed LPP-CA3 LTP is NMDA independent, mu-opioid dependent, slow, high-frequency and cooperative (Do 2002 J Neurophysiol 87:669; Breindl 1994; Kosub 2005; Martinez 2011). On the current base the case rests mainly on the literature: the ELI set 2 spreads little (0.926/1.000/1.074 after one S10c day); the large spread in D45 and R6a (0.12/0.96/1.94) is the old set 2. A static set 2 is a simplification; the real input's plasticity is unmodelled.
5. **Lesion 8c / condition evoff1 is void on the Q5 base (owner O3 (a)).** TESTS_DECLARED.md stays frozen; a replacement event-learning lesion goes to the D40 suite, literature step first (under D36, memories form by BTSP on set 1).
6. **Build checks C1 to C7 (PC, 800 cells, gated; draft section 5):** C1 switch off equals D37's day-1 hashes (05f01d09, 2de13089, 512,974 spikes). C2 set-2 wstep and wstep_orig exactly 0 after every run call, counted, including after apply_H in pkg_v2. C3 plasticity off: R4's final bisection step (seed 101) equals the R4 record bit for bit. C4 base, switch on, 2 lived days: every set-2 weight equals its build value after every call; every D36a m_i exactly 1.0; sets 1 and 3 still change. C5 pkg_v2 with the switch on, S1 to S4: set 2 bit-static on S1 and S2; on S3 and S4, max minus min of w / w_build inside each CA3 cell exactly 0 (to rounding: declared as at most 1e-12); the per-cell factor reported against H; nothing at wcap. C6 switch on equals switch off plus lesion("ev_plast") from construction over one plastic day (state, V, spikes). C7 the guard refuses evoff1; the version hash differs from D45's 69aee544; D37 C2 and D45 checks still hold.
7. **Step 2 (PC, after C1 to C7):** the D44 test unchanged with the switch on (varied schedule, pkg_v2, kappa_pop 2.754 carried, block clause, run to S8); seeds 104 and 105 gated (both close by S8), 106 and 107 report-only; paired against the D44 records.
8. **Step 3 (neura-1, same time as step 2, progress-aware jobkit):** (a) the ELI base T1-S (D39 rule), T2 and T3 on 109 and 110 with D41's r_on and the switch, paired against D41's records; (b) the R6a form (B01, old set 2, D37, D45 switch, Q5 switch) on 111 to 114, H1 to H6 on days 1 and 2 gated and paired against D45 R-a days 1 and 2; **run to 4 days as a declared base diagnostic (owner O2, report-only):** gate (c), cue means, ensemble/other, sets by day.
9. **Step 4 (S10c pkg_v2 gain measurement on the Q5 base):** as drafted (s+- and i4cm+- arms, R 8, seeds 101 and 102 set the values, 103 held out, a new parameter file), with the declared stop rule; **the owner chooses the machine at launch (neura-1 0.41 to 0.84 EUR, or the PC overnight 7.7 to 8.5 h at 0 EUR only if AION2 is closed): ask before launching.**
10. **Readings declared (draft 6):** P7 missing with P6 held is D41's known edge risk, not a Q5 fault (no recalibration, Q9 not triggered). P2 failing means re-measure the 800-cell gains on the Q5 base before any package change. P15 holding means set 2 was the D45 redistribution; failing points to Q6 (set 3).

**D46 addendum (2026-11-02, before step 4 runs).** Owner (verbatim): "Step 4: run on the PC overnight, 0 EUR, AION2 must stay closed for the whole run (refuse to start, and stop cleanly with results saved, if AION2 is detected). One job at a time if RAM is above 75%. Report the projected finish after the first measured day."
- **Base:** S10c B01 + D36 + D36a + D37 + D45 + D46 (q5) with D41's r_on 2.7707, the package from a0/params_pkg_s10c.json, pkg_v2 (O1 tau infinite, no hand-back), pkg_gain_measure; runner D43Runner on D36Circuit; PC-built worlds (native on the PC).
- **Protocol (draft section 6 step 4):** nursery 9003; S1 plastic with the slow rules at gain 0; then one waking day with plasticity off and sleep skipped from deep copies, per repetition; arms s+- (10% of CA3, default_rng([seed, 34])) and i4cm+- (every CA3 cell's set 4); R 8, repetition seeds default_rng([seed, 35, j]) shared by + and -; seeds 101 and 102 set the values, 103 held out. 6 jobs (3 seeds x 2 arm pairs), 17 day-runs each.
- **Values (analysis):** G_I,pop = mean over the 8,000 CA3 cells of -(ln max(n+, f) - ln max(n-, f)) / 0.2 from i4cm+- (f the count floor), mean of 101 and 102; kappa_pop = 1 / (G_I,pop x 1 day). **G_ref,S = the 90th percentile of the single-cell secants from s+- over 101 and 102 (builder's reading: the D35 rule's second term, the common-mode median, needs the all+- arm, which step 4 does not run; at 800 cells the 90th percentile was the larger of the two, 13.68 against 1.01).** kappa_S = 1 / (G_ref,S x 2). Held-out 103: K_pop and the single-cell K reported. Written to a new file a0/params_q5_s10c_gains.json.
- **PC rules:** one job at a time (each S10c job holds a runner plus one deep copy); before every job and every 60 s the chain checks for AION2 (and Unreal) with a0/d13.py busy(): if found before a job it refuses to start; if found during a job it stops the job (the process is ended) and the chain stops. Each job writes its results after every repetition, so a stop keeps every finished repetition and a later start resumes from the last saved one. Progress lines ("day", "wall_s") per day-run; the projected finish is computed after the first measured day and reported.
- **Not run:** the neura-1 stop rule (the PC has no money cap); the 7.7 to 8.5 h estimate stands.


---

## D47 (2026-11-02, declared before any code or run of it): set-3 pair STDP removed from the base (Q6, option C); plateau-gated symmetric BTSP on set 3 queued as Q6b

Owner ruling (2026-11-02, verbatim): "Q6 approved as D47, option C. Decisions: O1 (C): remove set-3 pair STDP now (q6_set3_pstdp_off), plateau-gated symmetric BTSP as Q6b; O2 yes: step 3b to 4 days as a declared base diagnostic, report-only, paired with D46 O2; O3 (a): lesion L-N void on the Q6 base, moved to follow Q6b, guard as drafted. [...] Order: paste D47, C1 to C6 and step 2 on the PC when step 4 frees it (or beside it under 75% RAM), step 3 + O2 on neura-1, step 5 after step 4. Any fail stops and comes to me."

Draft: audits/2026-11-02_q6_set3_draft.md (approved). Literature: audits/2026-11-02_set3_literature.md (with the corrections in the draft's section 0: Li 2024's +-2 s and "high firing without plateau gives no field" not found in reachable text then; Mishra 2016 not burst-dependent). Predictions P1 to P10 and the readings are the draft's section 6, unchanged.

1. **Switch:** runner key q6_set3_pstdp_off (default false). D36Runner copies and sets wstep and wstep_orig to 0 on every set-3 synapse (c.plastic == 3) at construction, beside the D37, D45 and D46 blocks; kernel unchanged; every run call checks set-3 wstep and wstep_orig exactly 0 (harness fault otherwise), counted. **Guard (O3):** lesion L-N (Nakazawa 2002, set-3 plasticity off) is not built yet; the runner refuses a parameter key lesion_L_N together with the switch (it would be a no-op), and L-N is moved to follow Q6b.
2. **Set 3 afterwards:** base: bit-static (sum conservation factor exactly 1.0, decay leaves w0); pkg_v2: static on S1 and S2, then one per-cell factor trailing H (zero spread inside a cell). With D37, D46 and D47 on, a_plus, a_minus and the taus act on no synapse; the base's only learning is BTSP on set 1 (and set 4's Vogels from day 3 unless D45's switch is on).
3. **Build checks C1 to C6 (PC, 800 cells, gated):** C1 switch off equals the D46 base (d37 + q5) over one plastic day, seed 101: state a8e1fa46, V 94ab4fb1, 513,251 spikes (D46 C6). C2 set-3 wstep and wstep_orig exactly 0 after every run call, counted, including after apply_H in pkg_v2. C3 plasticity off: R4's final bisection step with the switch equals without, bit for bit. C4 base, switch on, 2 lived days: every set-3 weight equals its build value after every call; set 1 still changes (BTSP); sets 2 and 4 static. C5 pkg_v2 with the switch on, S1 to S4: set 3 static on S1 and S2; on S3 and S4 the spread of w / w_build inside every CA3 cell at most 1e-12; per-cell factor against H; live synapses only (w_build above 0). C6 guards: the L-N refusal; version hash differs from D46's e353a6b3; D37, D45 and D46 checks still hold.
4. **Re-checks (after C1 to C6):** step 2 (PC): the D44 test with D46 and D47 switches (104, 105 gated; 106, 107 report-only), paired against D46 step 2. Step 3 (neura-1, PC-built worlds, progress-aware jobkit): (a) T1-S, T2, T3 on 109 and 110 with D41's r_on, paired against D46 3a; (b) the R6a form (D37, D45, D46, D47) on 111 to 114, H1 to H6 on days 1 and 2 gated, paired against D46 3b; **run to 4 days as a declared base diagnostic (O2, report-only), paired with D46 O2,** reporting set-3 spread by day per seed beside gate (c). Step 5 (PC, after D46 step 4 ends): the i4cm+- arm on held-out seed 103 only on the Q6 base, K_pop against step 4's on 103; within +-20% keeps the Q5 values, outside goes to the owner.
5. **Run order (declared):** an overnight PC chain waits for D46 step 4 to finish, runs C1 to C6, and only if they pass launches step 3 + O2 on neura-1 and runs step 2 and then step 5 on the PC; any fail stops the chain. AION2 guard as D46 step 4 for every PC job.
6. **Readings (draft 6):** P7 held with P8 failed: the runaway was set 3 and gate (c) measures something else (set-1 BTSP learning or the schedule), to the owner, no fix. P7 failed: the runaway is not set 3 alone, to the owner. P10 failed: re-measure S10c gains on the Q6 base before any multi-day pkg_v2 run.
7. **Q6b (later entry):** plateau-gated symmetric BTSP on set 3 from Li et al. 2024 Cell 187:6804 (owner copy with STAR Methods, to be verified from the file: the window, the schematic-model rule and the binary-network rule; the binary rule needs mapping to continuous weights). Then lesion L-N.

**D46 step 4 and D47 addendum (owner 2026-11-02, after the step 4 FAIL, declared before any further run):**
- **Accepted:** D46 step 4 FAIL. At S10c on the Q5 base, i4cm- (-10% set 4 on every CA3 cell) runs away (repetition 1, sim 129.5 s, peak 1-s CA3 rate 397.7 Hz). The +-0.1 step was carried from 800 cells and never checked at S10c.
- **D47 run order changed (option 3):** C1 to C6, step 2 (PC) and step 3 + O2 (neura-1) run now on stage-a0 with D47 merged. Step 5 waits for a re-declared step 4; P10 stays open.
- **Literature step first:** the CA3 stability margin under partial disinhibition: how much GABA-A reduction gives epileptiform or runaway activity in CA3, in vitro and in vivo (Miles and Wong; partial bicuculline or gabazine dose-response), and whether network size changes the margin in models.
- **Then a margin sweep (report-only):** S10c, Q5 base, seed 101, plasticity off, set 4 at -2.5, -5 and -7.5% on the whole population. Per arm: CA3 max 1-s rate and the runaway flag. Owner prediction: the edge lies between -5 and -10%, P about 0.6.
- **Then step 4 re-declared:** an inhibitory step inside the measured margin (expected +-0.05), stated as a change to a declared measurement, because +-0.1 came from 800 cells. Owner prediction: measurable on 101 to 103, P about 0.6.
- **Package flag (its own declared item later):** D44 at 800 cells saw the population controller lower set 4 to 0.68 to 0.80 on busy days. Before any multi-day pkg_v2 run at S10c, the controller needs a floor or rate limit inside the measured margin.

**Harness note HN1 (owner 2026-11-02, declared before any code; output only, applies to the next 3b-type run, not to the D47 3b now running):**
- **What:** every R6a-form job saves per-cell CA3 and CA3i spike counts per lived day, in three buckets with their sim ms:
  - wake: plastic calls with in_sleep false;
  - sleep: calls with in_sleep true;
  - probe/other: plasticity-off calls such as the D44 probe block.
- **How:** the counts are taken by wrapping the runner's run call in the job harness (a0/d45.py `_run_job` and its callers), slicing c.sl["ca3"] and c.sl["ca3i"] from the call's counts. The model is not changed.
- **Use:** whole-session rate per cell = all three buckets / all ms, comparable to hc-3 totalFireRate; also wake-only and sleep-only rates, and share silent.
- **Output and fetch:** a compressed per-seed file `<tag>_percell.npz` (float32 counts, float64 ms) beside the job JSON. The cloud fetch keeps it: the `*_run.json` exclusion stays, and `*_percell.npz` is fetched explicitly. Nothing per-cell is left only on a deleted server.
- **Version hash:** unchanged, because the version is the sha256 over D36.VERSION_FILES (cpm/circuit*.py, run.py, encoder.py, tests.py, a0/d13, route, d16, d18, d20, d21, s10c, d27r, pkg, d36, d36_gen). a0/d45.py, a0/d47.py and the cloud scripts are not in it. The build check after the change is that version() equals the value before the change, and a 1% smoke writes the npz with counts summing to the population rate rows.

**Owner decisions (2026-11-02, verbatim):** "1. Build HN1 now (per-cell CA3 and CA3i counts per day, wake/sleep/probe buckets). Check the version hash before and after, and run the 1% smoke where per-cell sums must equal the population rows. 2. Then run option A: seeds 115-122, D47 R6a form, 4 days, one neura-1 wave, jobkit rules, €1 cap. Declared diagnostic under D45. Predictions on record (Claude): 0 runaways in 8, P 0.7; gate (c) fails on at least 6 of 8, P 0.8. 3. Step 4 at ±0.05 is approved; run it on the PC after HN1, not in parallel with anything else on the PC. 4. Record: the sweep shows a cliff between -7.5% and -9.5% on one seed, with no graded rise. Add to the D46 open items: check the cliff on a second seed in a later sweep (report-only), and keep the controller floor or rate limit as a requirement before multi-day S10c pkg_v2 runs."

**HN1 built (2026-11-02), with one change to the declared "how":**
- **Change:** the counts are taken by wrapping the job's circuit `run` on the instance (`a0/d45.py` `hn1_attach`), not the runner's `_run`. Reason: the main sleep replay calls `self.c.run` directly (`cpm/run.py` `_sleep`), so a `_run` wrapper would miss all sleep spikes. Still harness only; the wrapper reads the return value and changes nothing. Buckets: sleep if `in_sleep`, else wake if the call is plastic, else probe; day = the runner's `cur_day` (probes after the day's row, such as the guard cues, fall in that day's probe bucket).
- **Row check in every job:** at each day's population row, the per-cell CA3 and CA3i counts summed over the live day must equal the row's counts exactly, the recomputed rate must equal the row bit for bit, and the summed ms must equal the row's sim time (relative difference under 1e-9). A failure raises a HarnessFault (the job fails). The result is in the job JSON under `hn1_percell`.
- **Version hash:** fb12afd2b64212ed53cb6c1bd45ae18e4abc630378b26611bb7ff0fc7476a9dc before and after (SHOWN).
- **1% smoke (PC, seed 111, D47 R6a form, `results/hn1_smoke/`):** row check PASS (CA3 and CA3i counts equal; rates 0.2770334973476086 and 10.983510639467749 equal bit for bit; ms 1952.38, relative difference 4e-15). Rates, cue means, filters, set distributions and ens/other equal D47's cloud smoke on seed 111 (bit identity, SHOWN). Wall 90 s.

**D47 option A (owner 2026-11-02; declared diagnostic under D45, report only):** seeds 115 to 122, the D47 R6a form (`a0/d47.py job --kind r6a`, switches D37, D45, D46, D47), 4 days, one neura-1 wave of 8 jobs (`a0/d47a_cloud.sh`, launcher `neura-cloud/run_d47a.sh`, progress-aware jobkit, 1 EUR cap), HN1 files fetched. Runaway as D47 P7: CA3 on day 3 or 4 more than 15% from day 2. Gate (c) as D13 `smoke_gates`. Evaluation `python -m a0.d47 evaluate-a --dir <fetched d47a>`. Predictions (Claude, on record before the run): 0 runaways in 8, P 0.7; gate (c) fails on at least 6 of 8, P 0.8. With D47's 4 seeds clean, 0 of 12 has P 0.032 if the switch did nothing (DERIVED, follow-up record).

**D46 step 4 re-declared (owner 2026-11-02; a change to a declared measurement):**
- **Changed:** the i4cm+- step is +-0.05 (factor exp(+-0.05): a 4.9% cut), inside the measured edge (-7.5% clean, -9.5% runaway). The secant divides by 2 x 0.05. Reason: +-0.1 came from 800 cells and ran away at S10c.
- **Unchanged:** s+- keeps +-0.1 (it completed on 101 with no runaway); R 8, nursery 9003, repetition seeds, seeds 101 and 102 set the values, 103 held out; the analysis rule.
- **Reuse:** seed 101's s+- is D46 step 4's complete file (pkg version 1a182cb0... then and now, SHOWN), copied to `results/d46/step4b/`. 5 jobs run on the PC, one at a time, nothing else on the PC (`a0/d46_step4b_chain.sh`, AION2 guard as before). Each file stores its step; a resume with a different step is refused.
- **1% smoke at +-0.05 (seed 101, i4cm):** completes; step 0.05 stored. Smoke counts are not a measurement.
- **Step 5 (D47 P10) follows this step 4:** it reads `results/d46/step4b/analysis.json` and uses the i4cm step of +-0.05 (to be set when step 5 runs).
- **Owner prediction on record:** measurable on 101 to 103, P about 0.6.

**D46 open items added (owner 2026-11-02):**
- The margin sweep shows a cliff between -7.5% and -9.5% on one seed (101), with no graded rise (CA3 peak 0.665 to 0.669 Hz from -2.5 to -7.5%). Check the cliff on a second seed in a later sweep (report-only).
- Requirement kept: a floor or rate limit on the population controller's set-4 changes, inside the measured edge, before any multi-day S10c pkg_v2 run.

**Option A evaluation addendum (owner 2026-11-02, before results):** evaluate-a also reports each seed's peak CA3 daily rate and peak 1-s CA3 rate. A seed over the P7 15% with its peak 1-s rate on days 3 and 4 under 2x its own day-2 peak (control) is flagged a drift, not a runaway. Checked: the P7 rule gives the old 2 of 8 exactly (D45 114, D46 113; their day-3 peak 1-s rates 14.18 and 13.99 Hz against 0.67 and 0.72 on day 2); the other 6 old seeds and D47's 4 stay within 15%. Step 4 base: D46 Q5 base (q6 off, d46_step4.params unchanged; pkg version 1a182cb0 for the reused and the new files), so the reused 101 s+- file is on the same model.

**D47 closed (owner 2026-11-03).** Report `audits/2026-11-03_d47_report.md` (11 of 14 predictions matched; misses P4, P8, P9).

**a0/params_pkg_s10c.json marked UNSAFE for S10c package runs (owner 2026-11-03):** it holds the 800-cell G_ref,S 15.89 and G_ref,I 5.15 (D35 check f'). Guard `a0/d43.py` `s10c_guard` (harness, version fb12afd2 unchanged): an S10c pkg_v2 run with a working loop refuses while the gains say "800 cells"; gain measurement stays allowed. Tested: refuse, allow, allow as intended. The pkg_v1 path is not guarded (would change the version hash; no run planned). Replacement S10c gains on the Q6 base are a proposal (`audits/2026-11-03_q6_s10c_gains_proposal.md`), not approved.

**Owner decisions (2026-11-03), item 1: S10c gains on the Q6 base, option C approved.** Q6 base, seeds 101, 102, 104, 105 set the reference, 103 held out, one neura-1 wave, jobkit rules, 1 EUR cap; Claude's predictions on record as written (G_I,pop on 101 and 102 10 to 25% below step 4b's 2.949 and 3.559, P 0.6; with 4 reference seeds, held-out 103 within 20% of the reference, P 0.5). Report the server time per job.
- **Build:** `a0/d46_step4.py` `--q6` (adds q6_set3_pstdp_off after prepare, as D47 step 5; each file stores q6; a resume or an analysis with a different q6 is refused) and `--ref-seeds` for the analysis; output `a0/params_q6_s10c_gains.json` (not a package value until declared). Version fb12afd2 before and after. 1% smoke (seed 103, i4cm, --q6): runs, r*_S1 and version equal D47 step 5's smoke bit for bit. Peak RSS 3.27 GB per job.
- **Sizing (change from the proposal):** 9 jobs x 3.27 GB = 29.4 GB on a 32 GB server is too tight, so at most 8 run at a time and the 9th (103 s) starts when a slot frees: wall about 2 job lengths, 1.7 to 2.2 h, about 0.42 to 0.54 EUR (proposal said 0.22 to 0.35), inside the 1 EUR cap. Owner (2026-11-03): use the cloud (PC would be 9 x 44.5 min = 6.7 h).
- **Join at home:** 103 i4cm is D47 step 5's file (Q6 base, step 0.05, version 1a182cb0), copied with q6 set true.
- **Scripts:** `a0/q6g_cloud.sh`, `neura-cloud/run_q6g.sh` (JOB_UNITS 17); per-job start and end in `results/q6g/times.txt`.

**Redistribution diagnostic approved (owner 2026-11-03)** (`audits/2026-11-03_redistribution_diagnostic_proposal.md`): arms ON (option A files 115 to 118, reused), B (BTSP frozen from day 2: c.trig_off), F (all weights frozen from day 2: trig_off and decay off); seeds 115 to 118; R6a form, 4 days, HN1; declared diagnostic under D45, report only. Run rules: cap 2 EUR, server when it saves time over the PC, jobkit rules; after the gains wave, not cutting it. **Predictions on record:** R1 F day-3 top 1% share >= 0.20 on all 4 seeds, P 0.6; R2 B day-4 ensemble/other <= 1.4 on all 4, P 0.55; R3 F day-4 ensemble/other within 0.1 of its day 2 on all 4, P 0.6; R4 B gate (c) passes on >= 2 of 4, P 0.3. **Added by the owner as Claude's (owner 2026-11-03):** F shows the day-3 jump (top 1% share >= 0.20 on day 3, all 4 seeds), P 0.65; B day-4 ensemble/other <= 1.4 on all 4 seeds, P 0.5.
- **Build (2026-11-03):** `a0/d45.py` run_job `freeze` ("btsp": c.trig_off and the sum normalisation off; "all": also the decay off) from the start of `freeze_from` (default day 2), checked after every frozen day (F: every weight equal to its freeze-start value; B: no new plateau cells, every set-1 weight moving only toward w0, other sets equal); a failed check is a HarnessFault. `a0/d47.py job --freeze --freeze-from`. Version fb12afd2 before and after. 1% smokes (seed 111, freeze from day 1): both modes run and pass their checks; no-freeze run equals the HN1 smoke bit for bit. Limit: at 1% no plateaus fire on day 1 even unfrozen, so the smoke cannot show the freeze has bite; the full run's checks enforce it. Scripts `a0/frz_cloud.sh`, `neura-cloud/run_frz.sh` (starts after the q6g launcher exits; cap 2 EUR, JOB_UNITS 4). "Why this run" at the top of the record (owner request).
- **Arm B scope (owner check 2026-11-03):** the sum normalisation is the base circuit's weight sum conservation (`cpm/circuit.py` `homeostasis`/`_scale`, scale_rate 0.5, fixed targets; no D-number of its own; kept by D37; owner 2026-10-29 ruled it part of the plasticity rule, a heterosynaptic bound after Royer and Pare 2003). It runs after **every plastic run call** (`cpm/circuit_d36.py` line 390), not only after a plateau: it also answers the forgetting decay. So arm B freezes both BTSP and the sum normalisation, and a flat B cannot be pinned on BTSP alone; it means "BTSP plus its sum normalisation".

**Owner approvals (2026-11-03, fifth):**
- **Per-repetition check (harness only):** `a0/d46_step4.py` saves each repetition's per-cell counts and ms (`rep_counts`, `rep_ms`; whole-number check; a resume of a file without them is refused). Version fb12afd2 before and after. 1% smoke (103, i4cm, --q6): 8-rep sums equal D47 step 5's smoke bit for bit. Run: i4cm+-0.05 on 101 and 105, Q6 base, one neura-1 wave (`a0/gainrep_cloud.sh`, `neura-cloud/run_gainrep.sh`); estimate from measured times: one step-4 job 52 to 59 min on the server, plus about 10 min boot and smoke and about 3 min teardown, about 1.1 h x 0.2452 = about 0.27 EUR (the PC would take about 45 to 50 min for 2 jobs at 0 EUR; the owner chose the server). The 8-rep sums must equal the q6g files bit for bit. Analysis `a0/gain_reps.py`. Runs after the self-delete test (one server at a time).
- **Intended S10c controller design, not declared:** kappa_pop 0.265 (option b) plus a per-day limit |delta ln w4| <= 0.025 and a cumulative floor w4 >= exp(-0.05) x build (`audits/2026-11-03_gain_noise_kappa_watchdog.md` section 5). The matching gain is the mean over cells (E_pop is a mean of per-cell log errors). Declared only after the per-repetition check.
- **Security note:** the account API token is on the servers and will be in the base snapshot; the owner will move neura to its own Hetzner project with a project-only token (not done by Claude; the token is never printed).

**Owner changes (2026-11-03, sixth):**
- **Per-repetition check moves to the PC** (run rule: server only when it saves time; the PC takes about 45 to 50 min for the 2 jobs at 0 EUR against about 1.1 h on the server). Starts after the diagnostic's results are home; may run while the self-delete test is on the server. `a0/pc_gainrep_q16_chain.sh` (AION2 guard), output `results/gainrep/`.
- **Q16 before any controller declaration (report-only):** the D46 margin sweep protocol (S10c, nursery 9003, S1 plastic, one measured day per arm with plasticity off and sleep skipped, repetition seed default_rng([seed, 35, 0])) on **seed 105, Q6 base**, set-4 cuts 0 (control), -4.9% (1 - exp(-0.05)), -6%, -7.5%, -9.5% (1 - exp(-0.1)). `a0/d46_margin.py --seed --q6 --cuts --out` (defaults unchanged; the file is not in VERSION_FILES); 1% smoke runs all 5 arms. Output `results/q16/sweep.json`. Runs on the PC after the per-repetition check; about 18 min.
- **Prediction on record (Claude):** 105's edge is closer than seed 101's on the Q5 base: runaway at -7.5% or less, P 0.55.
- **Declared consequence (owner):** if 105 runs away at -6% or less, the intended 4.9% floor and 2.5% daily step must shrink before any declaration.

**Self-delete live test (owner-approved 2026-11-03): PASS.** `neura-cloud/test_selfdelete.sh`: up at 09:18 ("watchdog installed: active; token present"), deadline armed 21 min in the past and RESCUE=0 at 09:20:39; the server deleted itself with no PC action by 09:21:42 (about 1 min after arming, 3 min after up). The account then listed no servers. The rescue-snapshot step was skipped by design.

**Arm N (owner 2026-11-03, report-only, declared diagnostic under D45):** BTSP on, sum normalisation off from day 2 (`a0/d45.py` freeze "norm": `c.homeostasis` replaced by a counter; plateaus not touched), seeds 115 to 118, R6a form, 4 days, HN1 on; ON, B and F reused. Checks per frozen day: other sets unchanged, normalisation calls skipped (counted), new plateau cells counted (BTSP must fire: reported as `btsp_fired`), set-1 per-cell sum over its target p5/p50/p95. Watch: set-1 p5/p50/p95 and CA3 peak 1-s per day; jobs stop only by the jobkit rules. Version fb12afd2 before and after; 1% smoke passes (405 normalisation calls skipped; no plateaus at 1%, as always). Server: one wave of 4 (`a0/frzn_cloud.sh`, `neura-cloud/run_frzn.sh`), from measured times about 30 min, about 0.11 EUR (freeze wave: 0.48 h for 8 jobs of about 24 min); the PC's 4-day R6a time is not measured and is hours by the older figure, so the server saves time. Starts after the PC chain ends.
- **Predictions on record (Claude):** N keeps the day-4 cue mean at or above 0.105 on at least 3 of 4 seeds, P 0.55; N keeps day-4 ensemble/other at or below 1.4 on all 4, P 0.5; set-1 p5 stays at or above 0.97 in N, P 0.6.
- **What it decides (owner):** N flat: the normalisation drives the erosion (fix: remove or bound it). N like ON: BTSP itself (fix: plateau probability falling with familiarity, or competition). Mixed: both.
- **Launcher waits:** `run_frz.sh` now uses `job_wait_exit`; `run_frzn.sh` waits for the PC chain's STATUS file.
- **Arm N start (owner 2026-11-03):** N does not wait for the PC chain; launched on neura-1 once the self-delete test had passed and the account listed no servers. The PC chain runs on as planned.
- **Q16 result (2026-11-03):** seed 105, Q6 base: no runaway at 0, -4.9, -6, -7.5 or -9.5% (peak 0.638 to 0.668 Hz). Claude's prediction (runaway at -7.5% or less, P 0.55) MISSED. The shrink rule (runaway at -6% or less) is not triggered. Seed and base are confounded against the 101 / Q5 sweep.
- **Arm N result (2026-11-03):** N like ON and worse (day-4 ensemble/other 2.76 to 2.97, p95/p5 131 to 138, cue mean 0.084 to 0.088): BTSP itself drives the erosion; the sum normalisation is a partial brake, not the cause. Predictions: cue mean MISSED, ensemble/other MISSED, set-1 p5 MATCHED. Harness fault: the plateau counter reads 0 although BTSP fired; B and F rest on their weights checks, which hold. Counter to be fixed before reuse.
- **Launcher incident (2026-11-03):** stopping the waiting arm-N launcher with TaskStop ended only its outer shell; the launcher script lived on in its wait loop and woke at 10:25 when the PC chain wrote its STATUS file. It tried a second start on the live server (its code ship and `cat COMMIT` failed, "script did not start", exit 4), then its teardown refreshed the snapshot and deleted the server while the real launcher was fetching. The real launcher's own `down` then hit "locked" and logged DOWN FAILED, but the server was already deleted (no servers listed at 10:32). The real results are intact: the server-side end check counted all 8 files before writing DONE; all four jobs rc 0; HN1 row checks pass. Lesson: after stopping a launcher, confirm no `run_*.sh` process is left before starting another (none left now).
- **Seed 101 on the Q6 base (2026-11-03):** runaway at -9.5% (prediction "survives", P 0.55, MISSED): the edge is seed-dependent; the controller limits remain essential.
- **Plateau counter fixed (harness only, version fb12afd2 unchanged):** the old counter read the D36a schedule log, which is empty in the R6a form (D18 threshold trigger; d36_set2 unset). HN1 now counts the circuit's per-window plateaus per CA3 cell and day (`ca3_plateaus` in the npz). 1% smoke: bit-identical run, 256 plateaus on 255 ensemble cells. **Note for the record:** D45 to D47's R6a runs and the B/F/N arms ran the D18 trigger; the T1-S and step-4 runs (d36_params) run the D36a scheduler. `audits/2026-11-03_plateau_trigger.md`.

**Owner decisions (2026-11-03, ninth):**
- **Base trigger going forward: D36a** (stochastic, Li 2024-calibrated, one plateau per memory per place). D18's threshold trigger is retired for new runs once the A36 test passes. **Why this is needed:** the R6a form loads `D36.R.load_cand()` without `d36_set2`, so it never switched to D36a; every multi-day run (D45, D46, D47 R6a, option A, arms B, F and N) ran the D18 threshold trigger, while the T1-S and step-4 runs (`d36_params`) ran D36a.
- **A36 (declared as a model change; parameters only, version hash fb12afd2 unchanged because the hash covers code files only):** the R6a form plus `D36_FIELDS`, the calibrated `a0/params_d36_s10c.json` and D41's S10c r_on (`a0/d47.py` `d36a_fields`, `--trigger d36a`), the same parameters as T1-S (checked equal key by key). It changes the circuit: event-eligibility inputs (n_eli 1000, p_eli_ca3 0.25, w_eli_ca3 1.85), the set-2 reader's old synapses disabled, and the scheduled plateau trigger.
- **Calibration check:** q 0.144, h 0.145, k 2.26 and clip 2.24 come from D36a and the R4 calibration **at 800 cells only** (seeds 101 and 102; `params_d36_s10c.json` is an identical copy of the 800-cell file). p* 0.021 is derived from printed values (0.6 x 0.24 x 0.145), not calibrated. Only r_on was recalibrated at S10c (D41: 2.771 against 2.804 at 800). **T1 at S10c:** in band in the T1-S form on the Q6 base (D47 step 3a: 109 5.28 Hz, 110 5.65 Hz, band 5 to 7). A36 differs from that form only by the set-4-static switch (D45), which leaves days 1 and 2 bit-identical (D45 C3), so T1 holds in this form by that argument; not re-measured.
- **1% smokes:** A36 runs, the D36a scheduler is active (log present; at 1% no window exceeds the 300 ms plateau, so it schedules nothing, as expected); filters fail at 1% in both triggers (a 1% artefact).
- **Run:** arms ON-C (D18, rerun with the plateau counter) and A36, seeds 115 to 118, 4 days, HN1 and the counter, one neura-1 wave of 8 (`a0/a36_cloud.sh`, `neura-cloud/run_a36.sh`). Estimate from measured BTSP-on R6a jobs (56 to 61 min): about 70 min of job time plus boot and teardown, about 1.2 h x 0.2452 = about 0.29 EUR; the PC's time for this job type is unmeasured and several hours, so the server saves time. Cap 2 EUR.
- **Predictions on record (Claude):** A36 day-4 ensemble/other at or below 1.4 on all 4, P 0.55; A36 day-4 p95/p5 at or below 58.1 on all 4, P 0.5; A36 day-2 cue mean more than 5% below ON-C on at least 3 of 4 (weaker day-1 learning), P 0.5; ON-C P-ONC (days 2 to 4 plateau cells that had a day-1 plateau, at least 60%), P 0.6.
- **B1 and B2 stay proposals,** declared only if A36 leaves drift or weakens learning. B1 in D36a form: a graded exp(-n / tau) in place of the one-shot "formed".
- **Priestley 2022 corrected** in the four 2026-11-03 records that read the BTSP-like share (Fig. 5E) as a plateau probability.
- **A36 result (2026-11-03):** no drift, but no measurable place-to-event association in 4 days (per-memory ensemble/other 0.79 to 1.11; D18 1.3 to 2.8); about 1/50 of D18's plateaus. By the owner's rule ("declared only if A36 leaves drift or weakens learning") A36 weakens learning: B1/B2 and a D36a rate change go to the owner; nothing declared. D18 stays in use for runs until the owner decides (its retirement was conditional on A36 passing). `audits/2026-11-03_a36_result.md`.

## B1R (2026-11-03, declared before any code; owner-approved as a declared diagnostic): CA1 BTSP at CA3 to CA1r, triggered by the event

Owner (verbatim, 2026-11-03): "Lever (b) approved as a declared diagnostic ... Declare the model change before building: CA3→CA1r plastic under the Milstein btsp_dw rule, cap 2.5×; CA1r(G) plateau in its own event window at a rate from printed CA1 values. New version hash. Build checks at 800 cells on the PC ... Add a recall arm with the CA3 core silenced ... Also report: false recall split into (a) other memories' places and (b) places with no event; and the CA1r plateau count per window (L4)." Corrections (owner, after source check): the 2.5x cap is Milstein's calibration choice (MODEL-ASSUMPTION, not VERIFIED), and the readout arithmetic depends on it; 6.73 +- 0.73 mV is the mean peak positive Vm change per induction (n = 26), not a fixed gain per plateau.

1. **Model change (new module `a0/ca1btsp.py`, added to D36.VERSION_FILES, so the version hash changes):**
   - **Set 5:** the general CA3 to CA1r synapses (`cpm/circuit_route.py` line 94: pre in CA3, post in CA1r, start weight w_ca3_ca1) become plastic under the Milstein rule `btsp_dw` (`cpm/circuit_d18.py` lines 33 to 35, the set-1 kernel function), with W = w / w0 bounded at **2.5 (MODEL-ASSUMPTION, Milstein's calibration)**, clipped to [0, 2.5 w0]. Same rule constants as set 1 (kp 2.27, km 0.33, ap 0.24, bp 30.3, am 0.09, bm 2261; tau_ET 0.864 s, tau_IS 0.543 s, ET full at 40 Hz, plateau 300 ms). Not marked plastic in the kernel (no pair STDP, no sum normalisation, no forgetting decay on set 5). The fixed ensemble(G) to CA1r(G) labelled line (line 97) and the relays are unchanged.
   - **CA1r plateau trigger:** in each plastic visit window, for each event group G on in that window (`c.eli_groups`) at the visited place, each CA1r(G) cell not yet formed for (G, place) gets a plateau with probability pw = 1 - exp(-h_s t) (h_s from h_window 0.145 at t_ref, the CA1 per-coder hazard D36a uses: DERIVED as 1 - exp(-1/6.4) from Priestley's printed tau 6.4 trials, P3; corrected 2026-11-03, it is not itself printed; fact F0021), onset uniform in the window, draws from default_rng([circuit seed, 38, window index]). All CA1r(G) cells are eligible (they are the event's register). One plateau per CA1r cell per (G, place), as D36a's "formed".
   - **Update:** after the window, for each plateau cell, its set-5 weights integrate dW/dt = btsp_dw(w, w0, ET x IS) at 1 ms steps over the window, with ET of each presynaptic CA3 cell from its recorded spikes (ET += dt / tau_ET (spikes per s / 40 - ET)) and IS from the plateau (drive lam_IS for 300 ms from onset, IS += dt / tau_IS (drive - IS)), both starting at 0 at the window start. **Approximation (declared):** the update uses the window's spikes only (the real window spans about 6 s around the plateau and can cross window edges), and it is applied after the window, so it does not act inside the window it is computed from.
   - **Rate expectation:** the CA1r register is 120 cells per group at S10c (`reg` 120), so the expected plateau cells per own-event window are 120 x 0.142 = about 17 (L4 as written, "1 to 4 of 12", assumed a 12-cell register; reported against 17).
2. **Recall arm, core silenced (harness only, `a0/d45.py`):** after each day's guard probes, for each memory (G, place) with D36a plateau cells, a probe at that place with no event, the same 500 ms cue with a 300 ms read as the guard probe, with the core cells held far below threshold (V and v_rest at -1000 mV for the probe), and an unmuted twin under the identical procedure. Everything is restored after (weights, V and the rest by the circuit snapshot, v_rest, the circuit and runner random states, spike counts, sim time, max 1-s rates; HN1 counting paused), so learning is not affected; checked bit for bit on a smoke.
3. **Build checks at 800 cells (PC):** (i) with set 5's update off (dry mode), runs are bit-identical to the switch off (the recording path is transparent); (ii) set-5 weights change only on CA1r plateau cells' synapses; (iii) every set-5 weight in [0, 2.5 w0]; (iv) every CA1r plateau falls in a window with its own event on; (v) the mute probes leave the main run bit-identical.
4. **Run (declared diagnostic, report only):** D47 R6a form with the D36a trigger, 4 days, HN1 and the plateau counter, seeds 115 to 118, arm A36+B1R with the core-mute probes; A36 reused. One neura-1 wave of 4 if the server saves time; cap 2 EUR; estimate from measured A36 jobs (about 27 min) plus the CA1 work.
5. **Reported per memory row:** readers at the memory's place (normal and core-silenced), against elsewhere; false recall split into (a) other memories' places and (b) places with no event; CA1r plateau cells per window.
6. **Predictions on record:** Claude's L1 to L4 as written (L4 restated against 17 per window); owner-added (as Claude's): with the core silenced, readers still respond above 3 times elsewhere in at least 50% of memory rows, P 0.65; L1 passes, P 0.5.
7. **Standing note:** the fixed ensemble(G) to CA1r(G) line stays and is not biological; review it before any final claim.
- **B1R build (2026-11-03):** `a0/ca1btsp.py` (in D36.VERSION_FILES; version fb12afd2 -> 26aca7719db889cd37e1cbaa8ee2e9f84908ed571164f378853ba0773edd262c), core-mute probes in `a0/d45.py`, flags in `a0/d47.py`. check-gen PASS. **800-cell build checks PASS** (`results/b1r/checks_800.json`, 2 lived days, 468 s): (i) dry mode equals the switch off bit for bit (rates and weights; 10 plateaus computed); (ii) 287 set-5 weights changed, all on the 8 CA1r plateau cells; (iii) W from 0.886 to 1.70, inside [0, 2.5]; (iv) all plateaus in own-event windows (5 windows). 1% S10c smokes: the core-mute probes leave the run bit-identical; B1R is transparent with no plateaus (864,099 set-5 synapses). The smokes cannot show that muting silences the core (the stand-in core was silent); the run reports muted against twin core spikes per row. Scripts `a0/b1r_cloud.sh`, `neura-cloud/run_b1r.sh`; evaluation `a0/b1r_eval.py` (recall: readers above 3 x max(median over other places, 0.167 Hz)).

**p*, h and p_basal made consistent (owner 2026-11-03).** Fact ids from `facts/facts.csv`.
- **h (live in D36a):** `btsp_h_window` 0.145 (`a0/d36.py` line 44, D36_FIELDS; the same value in `a0/params_d36_800.json` and `params_d36_s10c.json`), turned into a per-second hazard at line 163 (`hazard_s`, lines 91 to 92). **DERIVED, not calibrated and not printed:** h = 1 - exp(-1/6.4) = 0.145 per lap from Priestley 2022's printed tau 6.4 trials (P3) (F0021, F0093, F0213). The R4 calibration changed only r_on; h is its start value. The 0.167 at line 3728 is a different DERIVED quantity: 1/6, Priestley's geometric mean of 6 trials (P5), used in D36's p* 0.10. The B1R declaration's "printed" is corrected above.
- **p* history (one line per value):**
  - **0.15** (range 0.05 to 0.30): D36 draft (`audits/2026-11-01_d36_draft.md` line 216), the drafter's own target, marked MINE: **MODEL-ASSUMPTION**, superseded (F0101).
  - **0.10** (range 0.04 to 0.17): D36 6.2 (this file, lines 3722 to 3730) and D36 final: 1/6 x 0.6, DERIVED from Priestley (P5, P7): **DERIVED** (F0100, F0210). Line 4174's "VERIFIED (full text)" applies to the inputs only (annotated).
  - **0.09** (0.087, range 0.06 to 0.10): D36 B1 literature step: h 0.145 x BTSP-like share 0.6 = 0.087 per lap (line 4325): **DERIVED** (F0098, F0099), superseded by D36a.
  - **0.021** (range 0.017 to 0.025; CA3 band 0.006 to 0.013): D36a (lines 4344 to 4359): 0.6 x 0.24 x 0.145, DERIVED from printed inputs (P7, S5, P3); the CA1 value used as an upper-central CA3 value is the model's choice: **DERIVED** (F0017, F0102, F0211, F1202, F1230). Live value.
- **Milstein 2021 p_basal 0.0075:** read from the Methods ("Goal-directed spatial learning model", Europe PMC PMC8776257, 2026-11-03): "probability 0.0075 of emitting a single dendritic plateau potential in 1 s of running"; "During each 10 ms time step, this instantaneous probability was used to weight biased coin flips". **Printed unit: per 1 s of running**; the conversion to each 10 ms flip is not stated in the text (code not checked). VERIFIED (F0054, F0138, F0175, F1071, F1119; the "per 10 ms step" reading in F1119 is corrected).

**B1R ET scale (owner 2026-11-03: "(c) then (a)").** (c) done: hc-3 ec013.978 CA3 in-field rates (`audits/2026-11-03_b1r_scale_declaration.md` section 1; data_stats S0093 to S0102). (a) **declared, not built:** set-5 `btsp_et_full_hz` = 12.4 Hz (Mizuseki 2012, F0036), set 1 unchanged, new version hash when built. Pre-build check (owner's standing lesson: reused constants are checked against the new pathway's rates with the expected weight change computed first; `a0/b1r_scale_check.py`): with 12.4 Hz, W after one plateau is 1.00 at 0.4 Hz, 1.13 at 3 Hz, 1.37 at 4.5 Hz, 1.64 at 7 Hz; with 40 Hz (as run) about 1.0 below 10 Hz. Only about 4% of model CA3 cells reach 3 Hz at a place; expected CA1r drive about 9.0 mV per 20 ms at the memory's place against 8.1 now and 15 to threshold: recall is not expected from one plateau. Predictions on record: owner-supplied recall at least 50% P 0.45, false recall under 20% P 0.6, core-silenced recall P 0.7; Claude's computed: W above 1.1 at the place for at least 3% of synapses onto plateau cells P 0.8, recall under 20% of rows P 0.7. Build waits for the owner.
- **Owner decision (2026-11-03): (ii).** The 12.4 Hz rerun is not built or run; the declaration stays on file. Claude's revised rerun prediction, recorded before any result, after the pre-build check: recall in at least 50% of rows, P 0.15 (from 0.45). Next: research on what makes real CA3 sparse and strong at a place (no model change).

**CA3 sparse/strong sweep (owner 2026-11-03, report only, PC, 0 EUR; `a0/sweep_ca3.py`, `a0/sweep_ca3_chain.sh`).** A36 base, S10c, seed 115, the D39 T1-S protocol (nursery, S1 plastic, day 2 plasticity off and measured). Levers, harness only (version 26aca771 unchanged; an attempted gated edit of `cpm/circuit_route.py` tripped the D16 frozen-file guard and was reverted): **P1** DG to CA3i drive added by wrapping `S10cCircuit._connect` during construction (own generator default_rng([seed, 39, 5]); 159,571 synapses at p 0.1); **H** CA3 resting levels + N(0, sd) mV through v_rest0, CA3i + N(0, sd_i) mV; a common CA3 offset to hold the layer mean near 0.5 Hz. First pass: control; H1 (1.0, 1.5 mV, offset -0.23); H2 (2.0, 3.0, offset -0.85); P1a (p 0.05, 8 mV); P1b (0.1, 16); P1c (0.2, 16); then P1 + H at the best P1 strength and mean-holding offsets where needed. Measured: share at or above 3 and 7 Hz at a place, share active per 300 ms, spikes per active cell, layer mean, day-2 log10 SD (CA3, CA3i), T1 (D39 rule), H1 to H6 on day 2, and the CA1r-drive table from the measured map. Pre-build (`a0/sweep_prebuild.py`): H about doubles the 7 Hz-or-more share at about 2 mV but pushes the whole-session spread past hc-3's 0.41 to 0.44; P1 expected to do little (DG 3.3% active at about 0.15 Hz; CA3i contacts are random). Predictions on record (owner-supplied as Claude's): P1 alone reaches at least 1.5% at 7 Hz or more with the mean in 0.4 to 0.6 Hz, P 0.3; H alone, P 0.5; P1 + H, P 0.55; T1 in 5 to 7 Hz in the best arm, P 0.45; Claude's earlier: P1 alone at least 1.5% with the mean held, P 0.4; T1 in band at that setting, P 0.5.
- **Sweep closed after pass 1 (owner 2026-11-03):** neither P1 nor H moves the 7 Hz-or-more tail; the P1 and H predictions MISSED. Pass 2 is not run: it had been launched on neura-1 at 17:27 and was stopped at the owner's word (launcher signalled, so its own teardown fetched and deleted the server). Standing rules: long or multi-job tests go on the server; before any PC job, check free memory and refuse below what the jobs need; a "token MISSING" note is checked before a run continues.

## Q6b (2026-11-03, declared by the owner before the build): plateau-gated symmetric BTSP on set 3 (CA3 to CA3), D36a trigger

**Owner decisions (2026-11-03):** declare, build, run the 800-cell checks on the PC (memory checked first), then one 4-seed neura-1 wave, D47 R6a form, D36a trigger. Draft and verification: `audits/2026-11-03_q6b_declaration_draft.md` (Li 2024 STAR Methods, facts F1290 to F1296).
- **Form:** Li 2024 schematic potentiation dW = (1 - W) q+(x), x the window peak of ET x PT (tau 0.67 s each), q+ Li's sigmoid (slope 0.1, midpoint 0.25); graded form of Li's binary depotentiation for 2 to 4 s offsets (MODEL-ASSUMPTION); postsynaptic gating (synapses onto D36a plateau cells only, one update per plateau); W = 0.25 x w / w_start in [0, 1].
- **Declared MODEL-ASSUMPTION choices (owner-accepted):** ET full scale at 12.4 Hz (Mizuseki 2012, F0036) for set 3; q+ shifted so q+(0) = 0.
- **Presynaptic activity threshold (owner: declared part of the rule; Li's "activity" is in-field activity):** potentiation only if the input's ET peak within 2 s of the plateau is at least 0.25 (about 3 Hz). One arm, with the threshold; a no-threshold arm only if the 800-cell checks show the threshold changes nothing (rule set before the checks: CA3 daily rates within 5% and set-3 synapses changed within 10% between arms).
- **Kernel consequences found at build (stated, not new choices):** set 3 is a kernel plastic set, so (1) the base per-cell sum normalisation (scale_rate 0.5 after every plastic window; owner 2026-10-29: part of the plasticity rule) and the forgetting decay (6 days) keep acting on set 3; (2) set 3's kernel cap (2 x start) is raised to 4 x start (W 1) so the declared bound holds. Pre-build addendum (`a0/q6b_prebuild2.py`, `results/q6b_prebuild2.json`): with the threshold, plateau-cell drive at its place 2.38 x start and elsewhere 1.23 x before the normalisation; after it 2.04 x and 1.06 x (the normalisation removes most of the off-place leak); with the old 2 x cap only 1.50 x. Most of the off-place rise came from inputs active at several places, not from background, so the threshold alone changes it little (1.28 to 1.23).
- **Build:** `a0/q6b.py` (in D36.VERSION_FILES), `a0/d45.py` run_job attach, `a0/d47.py job --q6b thr|nothr`. Checks at 800 cells: dry equals off (bit for bit), set-3 changes only on plateau cells, W in [0, 1], other non-plastic sets static, both arms.
- **Predictions on record (Claude, as written, with the threshold values):** Q1 no runaway on all 4 seeds, P 0.85; Q2 plateau cells' rate at their own place at least 18 Hz, P 0.6; Q3 plateau cells' rate at other places below 2 x pre-plateau, P 0.8; Q4 the 7 Hz-or-more share at a place at least 1.2%, P 0.3; Q5 reader recall stays absent, P 0.85.
- **Predictions on record (owner's sheet, labelled "Claude's predictions" there):** Q1 P 0.85; Q2 P 0.55; Q5 P 0.9.
- **Gated check:** D47 P7 rule (CA3 day 3 or 4 within 15% of day 2) with the peak 1-s rule; plateau cells at other places below 2 x pre-plateau; W never above 1. Paired against A36 seeds 115 to 118 (same D36a schedule: set 2 is static, so the plateau draws are the same).
- **800-cell checks PASS (2026-11-03, `results/q6b/checks_800.json`, 617 s, version c1de021b4b3f8fd77afd99d91af1c0e8ffb298858a0103f710c0225b887ecbc0):** dry equals off bit for bit (rates, weights; 1 plateau, 11 potentiations computed); both arms change set 3 only on the plateau cell (90 synapses, all the cell's inputs, through the sum normalisation), W 0.21 to 0.74 inside [0, 1], other non-plastic sets static, the D47 wstep guard ran 867 times. Threshold arm 11 potentiated synapses, no-threshold 27; CA3 rates differ by 0.2%; own-place drive 2.21 x vs 2.19 x start, elsewhere 1.01 x vs 1.05 x. **The pre-set rule says the threshold changes nothing, so both arms run (owner rule).** Limit: one plateau in 2 lived days at 800 cells, and the normalisation makes the changed-count metric equal by construction, so this check has little power; the S10c wave measures the difference.
- **Wave:** 8 jobs (thr and nothr, seeds 115 to 118) in one neura-1 wave, then the set-3 connectivity measurement (3 T1-S jobs, harness params, report only) on the same boot (`a0/q6b_cloud.sh`, `neura-cloud/run_q6b.sh`). Expected about 55 min, about 0.25 EUR (cap 2 EUR).
- **Correction (owner 2026-11-03):** the scale proposal's engram target misread Denny 2014 (4.04% / 1.63% are tagged cells as a share of recall-active cells, not of all CA3; F0555 corrected, F1297). Replaced by Cupolillo 2025 (3.11% at 3 h, 3.54% at 24 h of all CA3 after one-trial fear conditioning, against 0.84% / 1.13% home cage; F1300, F1301 VERIFIED; about 5% capture-corrected, DERIVED). N_min for 15 own-core inputs at p 4 to 5.7%: 7,400 to 10,600 (3.54%), 5,300 to 7,500 (5%). Facts F1297 to F1317 added (`audits/2026-11-03_engram_salience_literature.md`).
- **Q6b result (2026-11-03, `audits/2026-11-03_q6b_result.md`):** 0.77 h, about 0.19 EUR. Gated check PASS on both arms (no runaway, off-place 1.12 to 1.21 x A36, W max 0.88). Plateau cells at their own place 11.48 -> 13.31 Hz (+16%); 7 Hz-or-more share 0.73% -> 0.74%; reader recall 0 rows. The threshold cuts potentiated synapses 3.7-fold with no rate effect. Predictions: Q1 MATCHED, Q2 MISSED, Q3 MATCHED, Q4 MISSED, Q5 MATCHED (owner sheet: Q1 MATCHED, Q2 MISSED, Q5 MATCHED). Q6b stays in the model as declared (safe, small); the binding limit is the core size.
- **Set-3 connectivity measurement (report only):** p 5.7% at 2.98 mV and p 4% at 4.25 mV (mean drive held) leave CA3/CA3i rates within 3 to 10%, T1 in band, H1 to H6 as the control; p 5.7% at 1.7 mV drops CA3 28% and CA3i 59%. **Declared for a later build (Q6c, not built):** p_ca3_ca3 0.057, w_ca3_ca3 2.98 mV (alternative 0.04 / 4.25 mV), built together with the core-fraction change.

## CF (2026-11-03, owner-approved as a declared diagnostic test, not adopted as the model): core fraction by event reach and salience

**Owner decisions (2026-11-03):** Q6b accepted (safe, +16% at the place, no core, no recall). Q6c (set-3 p 5.7% at 2.98 mV) accepted as declared, built with this change. Proposal: `audits/2026-11-03_core_fraction_proposal.md`.
- **Change (all arms):** event ensemble e = 7% of CA3 (Alme 2014 lambda 0.07, F1052): ev_ens 120 -> 560 at S10c (12 -> 56 at 800); readout line w_ens_ca1r x (old ensemble / new) so a full ensemble drives CA1r(G) as now; Q6c (p_ca3_ca3 0.057, w_ca3_ca3 x 1.754); Q6b on (threshold arm, as built).
- **Salience gain on eligibility (MODEL-ASSUMPTION, sized from measured ratios of cells joining):** q' = min(1, g q) per event group; hazard unchanged. Three arms: **g66** bite and danger 6.6 (Denny 2014, F1299); **g37** bite and danger 3.7 (Cupolillo 2025, F1300/F1301 DERIVED ratio); both with meal and sale 2.0 (CA1 reward and dopamine, F1304, F1307, F1309) and talk 1; **g1** control, every group 1.
- **Test:** 800-cell checks on the PC (memory checked), then neura-1: 12 R6a jobs (3 arms x seeds 115 to 118, D47 R6a form, D36a trigger, 4 days, HN1 and core-mute probes on) plus 3 T1-S jobs (one per arm, seed 115) for T1, H1 to H6 and the sparse/strong check; two waves if memory requires.
- **Report (owner):** per memory row scored against its own exposure count: next-day place-cue recall (B1R rule), also with the core silenced; false recall split as before (other memories' places, no-event places); own-core inputs per core cell measured on the built wiring; per-300 ms active share and spikes per active cell; T1, H1 to H6, P7 and the peak 1-s rate.
- **Predictions on record (owner sheet, "Claude"):** C1 at g 6.6, P 0.25; C1 at g 3.7, P 0.1; C3 no runaway, P 0.6; C4 false recall under 10%, P 0.5. **Claude's, as written in the proposal:** C1 (g 6.6) 0.3; C2 neutral talk no recall 0.8; C3 0.6; C4 0.5; C5 T1 in band 0.5.
- **Open game-design question (owner, not a result):** under this rule neutral talk never forms a memory core even after 5 exposures (2.5 own-core inputs at e 7%, g 1). For the owner's later decision.
- **CF build (2026-11-03):** `a0/cf.py` (in D36.VERSION_FILES; version fea213f0e151184b741ca3b2bd4143ba4cf1a5963c1c9518a191b0e8ac745b06), `a0/d45.py` (cf params, install, summary), `a0/d47.py job --cf g66|g37|g1`, `a0/sweep_ca3.py --cf`; sleep gets g 1 (Claude's choice; not named). **800-cell checks PASS** (`results/cf/checks_800.json`, 639 s): CF off equals the previous base bit for bit; ensemble 56 (7%), set 3 36,331 (expected 36,434) at 1.754 x, w_ens_ca1r 1.99; eligibility nested (g1 inside g37 and g66); per arm 2 days: set-3 changes only on plateau cells, W max 0.87 to 0.92, CA3 0.418 to 0.424 Hz (base 0.404), peak 1-s 0.65 to 0.68; bite plateaus 0 / 3 / 5 (g1 / g37 / g66). S10c build-only check: ensembles 560, set 3 3.65 M at 2.98 mV, readout 0.198 mV. Wave: 12 R6a + 3 T1-S on neura-1, 8 at a time (`a0/cf_cloud.sh`, `neura-cloud/run_cf.sh`), expected about 75 min, about 0.3 EUR; evaluation `a0/cf_eval.py`.
- **CF result (2026-11-03, `audits/2026-11-03_cf_result.md`):** 1.15 h, about 0.28 EUR; R6a 30 to 31 min, T1-S 11 min per job. Aversive core after one exposure 61 / 33 / 8 cells (g66 / g37 / g1), measured own-core inputs 3.43 / 1.87 / 0.41 (pre-build 4.3 / 2.4 / 0.7). No aversive memory reached 3 exposures in 4 days, so C1 is NOT TESTABLE (both owner-sheet values and Claude's). Readers silent in every probe (max 0.33 Hz), so recall 0 and false recall 0 are uninformative (C2, C4 MATCHED but uninformative). C3 no runaway MATCHED (g1 seeds 116, 117 drift by the peak 1-s rule). C5 T1 MISSED (4.6 to 4.7 Hz in all arms). Sparse/strong unchanged (12% active per 300 ms, 1.37 spikes). Not adopted. Blocks: the readout (a 61-cell core gives CA1r about 11% of full-ensemble drive) and the 4-day world's exposures.

## CP (2026-11-03, declared before any run; owner-ordered diagnostic): pattern completion in CA3 on a repeat world

**Owner decisions (2026-11-03):** CF accepted as a diagnostic result. Readout: score recall in CA3 first, as pattern completion; B1R (12.4 Hz) stays on file. Exposures: a world variant with bite/danger repeated at one place on at least 4 visits over days 1 to 4 (D38: built on the PC, shipped). T1 accepted out of band (4.6 to 4.7 Hz) for this diagnostic; r_on recalibrated only if CF is adopted. One wave: g66 and g1, seeds 115 to 118, cap 2 EUR.
- **World 1001** (`a0/world_repeat.py`, results/worlds/w1001.pkl, manifest sha256 6d6a4e15..., variant_of 1): world 1 plus bite at field_4 (place 4; fields allow bite) and danger at smithy_1 (place 1) on every visit of days 1 to 4 (one visit per day each). Danger at a smithy is a diagnostic choice: no road, forest or bridge place (the kinds that allow danger) has 4 visits in days 1 to 4; only home, smithy_1, field_4 and tavern_19 do. All other events as world 1; w["seed"] stays 1.
- **Lived days 5, not 4:** "the next day" after the 4th exposure (day 4) is day 5. Places 1 and 4 are visited on day 5 without bite or danger, so the end-of-day-5 probe is a clean next-day test. The P7 rule and the peak 1-s rule are reported over days 2 to 5.
- **Probe (harness only, `a0/cp_probe.py`):** after each day's guard probes, for each aversive memory (g, P) whose reference core has at least 4 cells:
  - **Reference core:** the plateau cells the g66 gains give, replayed from the run's own D36a log. Draws are identical in every arm because set 2 is static. In g66 it must equal the actual core (checked every day). In g1 it is the same cell set, which answers the owner's "same-sized cell sets", matched cell for cell.
  - **Halves:** a fixed random half A (rng [seed, 40, g, P]) and the other half B.
  - **Cue:** guard cue, place drive on, event off, 500 ms with a 300 ms read, same random state for every probe of the day.
  - **Probes:** at P and at every non-memory place Q of g, each with A driven and with A not driven. A is driven by a resting-level shift that makes a lone cell fire at 12.4 Hz (F0036); A's achieved rate is reported. No weight changes; the circuit is restored after each probe.
- **Score (set in advance):**
  - **Completion gain at P:** dP = B_on(P) - B_off(P), in spikes per B cell per read.
  - **At non-memory places:** dQ = the same, averaged over all non-memory places of g. This is the "matched non-memory place": every place never met with g, so the comparison is not cherry-picked.
  - **A memory passes** if dP >= 2 x max(dQ, floor), with floor = 1 spike over B in the read (1 / |B|).
  - **Arm result:** the pass share among aversive memories with 4 or more own-event exposures (bite at 4 and danger at 1; 8 memories over 4 seeds), probe day 5.
  - **Also reported:**
    - (b) dP in g66 against dP of the same cells in g1;
    - the raw ratio B_on(P) / B_on(Q), which is confounded by place tuning: core cells fire about 11x at their place even without cueing (CF result), so it is not the pass rule;
    - exposures per aversive memory (own-event windows in the D36a log);
    - all days and exposure counts;
    - P7, the peak 1-s rate and measured times.
- **Predictions on record (owner sheet, Claude):** g66 pass share at least 50% of aversive memories with 4 or more exposures, P 0.35; the same at g1, P 0.05; no runaway, P 0.65.
- **CP amendment (2026-11-03, before any S10c run; from the first 800-cell check):**
  - **(1) The probe was not transparent.** Each probe call advanced the circuit's window counter `eli_win`, which seeds later event-input rasters (`cpm/circuit_d36.py` line 311), so runs with and without probes differed. The probe now restores `eli_win` and `eli_groups`.
  - **The same gap is in `a0/d45.py` mute_probe.** The B1R and CF core-mute probes advanced `eli_win`, so those runs differ slightly from runs without probes. Each is still a valid run, and in CF all three arms carried the probes. Their "transparent" check held only at 1%, where there were no plateaus. mute_probe is left unchanged because it is in released results.
  - **(2) The declared drive was malformed.** The resting shift for a lone 12.4 Hz cell gave A 33 to 62 Hz at 800 cells and lowered B at P (dP -1.6 to -0.25 in g66). The core also already fires at in-field rates at its place without a cue.
  - **The manipulation becomes the owner's "leave active" form:** B with A left active, against B with A silenced (v_rest -1000, as mute_probe). dP = B_free(P) - B_mutedA(P); dQ is the same averaged over non-memory places. The pass rule, floor, test set and predictions are unchanged. A's spikes when silenced are checked to be 0.
- **CP build checks PASS (2026-11-03, `results/cp/checks_800.json`, 853 s; world 1001, 2 lived days, version fea213f0 unchanged: the probe and world files are harness and data):**
  - Two no-probe g66 runs are identical, and the probe run is identical to them (rates and weights).
  - The replayed g66 cores equal the actual cores on both days.
  - Half A is silent in every silenced probe.
  - The memory places include field_4 (bite) and smithy_1 (danger).
  - **Probe change:** the probe now restores every per-cell array and scalar of the circuit, not only `eli_win`.
- **Finding (harness): two runs in one Python process are not bit-identical.** Some module-level state carries over; the first run in a process reproduces the earlier values. Each run in the checks now gets its own process.
  - **Earlier checks:** CF's 800-cell arms ran in one process, so their rates were later runs. They were build checks (structure, bounds), not results.
  - **Cloud jobs:** each is its own process, so they are unaffected.
  - **Second harness finding:** importing `a0.d47` reinstalls the world loader, so the check now imports it before selecting the world and refuses to start if world 1001 is not loaded.
- **Wave:** 8 jobs (g66, g1 x seeds 115 to 118; world 1001, 5 lived days, CP probe), one neura-1 wave (`a0/cp_cloud.sh`, `neura-cloud/run_cp.sh`); expected about 70 min, about 0.3 EUR, cap 2 EUR; evaluation `a0/cp_eval.py`.
- **CP wave attempt 1 (2026-11-03 22:16 to 22:23, about 0.02 EUR): FAILED at the D38 guard before any job.** The guard rebuilt every manifest world from its seed; world 1001 is a variant (no seed of its own) and seed 1001 is an invalid world (one designed overlap off target). Fix in `a0/world_ship.py` guard (harness, not in the version files): entries with `variant_of` are checked loaded == PC fingerprint, and the own-rebuild report uses the base world. Local guard passes (worlds 1, 1001, 9003). Relaunched as the same wave.
- **CP result (2026-11-03, `audits/2026-11-03_cp_result.md`):** 1.03 h, about 0.25 EUR (plus 0.02 attempt 1). After 4 aversive exposures at g66 the cores are 219 to 358 cells (2.7 to 4.5% of CA3), own-core inputs measured 12.7 to 20.6. Pre-set rule: g66 6 of 8 pass, g1 5 of 8 pass, so the rule does not discriminate (dQ about 0). Completion effect a few percent (median dP/B about +6%), g66 above g1 in 17 of 28 paired day-5 memories (sign p 0.17): no measurable within-core completion. The core fires 4 to 5 x more at its place in g66 than the same cells in g1, even with half silenced: feedforward place input, not recurrence. Predictions: g66 rule met (not evidence); g1 MISSED (P 0.05, 62.5% passed); no runaway MATCHED. Not adopted.
- **CP verdict (owner 2026-11-04):** CP accepted. The cores reach the target (2.7 to 4.5% of CA3; 12.7 to 20.6 own-core inputs); the place response is 4 to 5 x control on all 8 memories; there is no within-core completion. **Claude's pre-set CP rule was badly designed:** its comparison and floor came from near-silent non-memory places (dQ about 0, floor one spike over B), so any positive dP passed. The CP pass/fail counts (g66 6 of 8, g1 5 of 8) are uninformative.

## CP2 (2026-11-04, declared by the owner before any code or run): a discriminating completion test, and set-3 normalisation off

**Owner order (2026-11-04):** one wave, cap 2 EUR, world 1001, 5 lived days, seeds 115 to 118.
- **Arms:** (a) g66 with set-3 normalisation on (as CP g66); (b) g66 with set-3 normalisation off, set 3 only; (c) g1 with normalisation on.
- **Arm (b) switch, harness:** `a0/cp2.py` s3_norm_off replaces the circuit's homeostasis on the instance so `_scale` skips set 3. Sets 1 and 2 are normalised as before; the forgetting decay and every other rule are unchanged; calls are counted.
- **Completion test (day 5, harness, `a0/cp2.py`):**
  - **Memories:** each test memory (bite at field_4, danger at smithy_1; 8 per arm), with its g66 reference core and the same halves A and B as CP.
  - **Context:** place drive off (EC at its 0.5 Hz background), event off; 500 ms with a 300 ms read; the same random state for every probe.
  - **A silent:** A held below threshold for the whole probe.
  - **A driven:** A at rest for 200 ms, then for the 300 ms read at its target rate, set by resting-level bisection (at most 10 probes, accepted within 15%; the achieved rate is reported).
  - **Target per memory:** A's measured free rate at its place in CP g66 (4.5 to 6.9 Hz), the same in all three arms so the arms are paired. Arms (a) and (b) also report A's free rate at the place in their own run.
- **Pass (numbers fixed now; not changed after):** B_driven - B_silent >= 1.0 spike per B cell per read, AND B_driven >= 2 x B_silent, AND (arms a and b) the rise B_driven - B_silent is above the same memory's rise in arm (c), paired by seed. Arm (c) is scored on the first two conditions. Arm result: memories passed out of 8.
- **Also reported:** own-core W distribution, and each core cell's total set-3 weight over its start total, in (a) against (b); CA3i rate during the probe (driven and silent); P7 and the peak 1-s rule (gated); measured times.
- **Predictions on record (owner sheet, Claude):** (a) passes in at least 4 of 8, P 0.2; (b), P 0.45; (c), P 0.05; (b) no runaway, P 0.5.
- **After this (owner):** B1R (CA1 readout at 12.4 Hz) to read the CA3 core response.
- **CP2 build checks PASS (2026-11-04, `results/cp2/checks_800.json`, 724 s, one process per run, world 1001, CP2 on day 2; version fea213f0 unchanged, harness only):**
  - s3_norm_off leaves set 3 untouched and gives sets 1 and 2 exactly what the original gives (the original moves set 3).
  - Two no-probe runs are identical, and the CP2 run is identical to them.
  - A is driven within 15% of its target in all 6 rows, and silent when silenced.
  - Arm (b): 769 normalisation calls skipped set 3.
  - 800-cell preview: with place drive off, B and CA3i stay silent driven or not, in all arms. Own-core W median is 0.84 with normalisation off against 0.68 on; core cells' total set-3 weight is 1.11 x start off, 1.00 on.
- **Wave:** 12 jobs (arms a, b, c x seeds 115 to 118) on one neura-1 boot, 8 at a time (12 at once would likely exceed memory); expected about 2 h, about 0.5 EUR, cap 2 EUR (`a0/cp2_cloud.sh`, `neura-cloud/run_cp2.sh`); evaluation `a0/cp2_eval.py`.
- **CP2 wave attempt 1 (2026-11-04 00:35 to 00:40, about 0.02 EUR): FAILED at the first 1% smoke on the server, before any job.** a0/cp2.py read its targets from git-ignored results/ (CP evaluate.json). Fix: targets copied to the tracked a0/cp2_targets.json (same 8 values). **Owner standing rule (2026-11-04):** before every server launch, the 1% smokes run from a clean export of exactly what ships (git archive of the commit plus the ship extras, in an empty temp folder), never the working tree; built into the launcher (`a0/preflight_smoke.sh`, called before job_up). Negative test: the preflight on the failed commit 7937ef0 fails, and it found a second gap. **`a0/s10c_grid/B01.json`, the S10c parameter file read by every R6a job (`a0/d27r.py` load_cand), was never committed**; the server used a copy persisted on its snapshot. No effect on past results: load_cand refuses any file whose canonical content hash is not 139aab39, so the server and PC copies are content-identical. B01.json and its stage-B hash log are now tracked.
- **CP2 result (2026-11-04, `audits/2026-11-04_cp2_result.md`):** 1.60 h, about 0.39 EUR (plus 0.02 attempt 1). 0 of 8 pass in every arm: B rises 0.00 to 0.02 (a), 0.00 to 0.06 (b), 0.00 (c) spikes per cell per read against 1.0 required, with A at 3.3 to 8.0 Hz and B silent at 0. Normalisation off raises own-core W (median about 0.6 vs 0.55) and total set-3 weight by 7 to 9%, not the rise; CA3i 0 to 1.4 Hz. Predictions: a MISSED, b MISSED, c did not happen as expected, b no runaway MATCHED. DERIVED: the asynchronous recurrent drive from A gives about 1.3 mV mean depolarisation against 15 mV to threshold (about 11 x short). No within-core completion; the CA3 memory signal is the learned place response of core cells.
- **Readout chain (existing CP files, 2026-11-04):** in g66 the memory signal reaches CA1r(G) (1.6 to 4.6 Hz at the place vs 0.9 to 1.3 elsewhere; g1 no difference) and EC5(G) weakly (up to 1.2 Hz); readers stay at 0. The chain breaks at the fixed relays CA1r(G) -> EC5(G) -> event cells, downstream of the link B1R would strengthen. B1R build waits for the owner (options in `audits/2026-11-04_cp2_result.md` addendum).
- **CP2 verdict (owner 2026-11-04):** accepted: no completion in any arm; normalisation and inhibition ruled out; recurrent excitation about 11 x short under asynchronous drive with place input off. Claude's (a) and (b) MISSED; (b) no runaway MATCHED. B1R paused (Claude's proposal).

## RR (2026-11-04, declared before computing; owner order): recall scored at CA1r(G) from existing files, no run

- **Data:** day-5 guard probes (place cue, event off) in the CP run files (`results/cp_cloud/full/cp`, arms g66 and g1) and the CP2 run files (`results/cp2_cloud/full/cp2`, arms a g66, b g66 with set-3 normalisation off, c g1); world 1001, seeds 115 to 118. Rate of CA1r(G) = mean count of its 120 cells (`lay.ca1r_counts`, block G) over the 300 ms read. Earlier arms (CF, world 1, 4 days) have no day 5 and no repeated memories; not scored by this rule.
- **Test memories:** bite at field_4 and danger at smithy_1 (8 per arm, 4 exposures each).
- **Recall rule (fixed now):** at the memory's place P on day 5, ratio = CA1r(G) rate at P / median of CA1r(G) over all other places that day.
  - A g66-type memory (CP g66, CP2 a, CP2 b) passes if ratio >= 2.0 AND rate(P) - median >= 1 Hz AND the same memory's ratio in the paired g1 arm (same seed; CP g1 for CP g66, CP2 c for CP2 a and b) is below its ratio.
  - A g1 arm memory is scored on the first two conditions only.
- **False recall (same rule, first two conditions):** CA1r(G) for G = bite and danger at every place where G never happened in days 1 to 5 of world 1001, each against the median of its other places, day 5. Share of rows over the rule, per arm.
- **Predictions on record (owner sheet, Claude):** g66 passes in at least 6 of 8, P 0.6; g1 in at most 1 of 8, P 0.75; false recall under 10%, P 0.6.
- **RR result (2026-11-04, `audits/2026-11-04_rr_relay_partialcue.md`):** CP g66 passes 5 of 8 (danger 4 of 4, bite 2 of 4), CP g1 0 of 8; false recall 4.9% (g66), 8.5% (g1). CP2 a and c reproduce CP g66 and g1 exactly (two waves); CP2 b (set-3 normalisation off) 6 of 8, false 7.9%. Predictions: g66 at least 6 of 8 MISSED; g1 at most 1 of 8 MATCHED; false recall under 10% MATCHED. **Relay arithmetic (DERIVED):** each relay gives 0.48 mV mean per Hz of its 120-cell source; readers need EC5(G) near 30 Hz, EC5 needs CA1r(G) near 30 Hz; measured 1.6 to 4.6 Hz (CA1r) and up to 1.2 Hz (EC5), 7 to 25 x short. The fixed ensemble -> CA1r -> EC5 -> event chain is a non-biological readout still to be replaced (owner); relays unchanged. **Partial-cue completion test proposed (not run).**
- **RR verdict (owner 2026-11-04):** accepted. At CA1r(G), g66 recalls 5 of 8 (danger 4 of 4, bite 2 of 4), g1 0 of 8, false recall 4.9% (the rule's chance level); reproduced exactly across two waves. Claude: at least 6 of 8 MISSED; g1 at most 1 MATCHED; false recall under 10% MATCHED.
  - **Limit (owner):** the route into CA1r(G) is the fixed labelled line, so the content is learned but the CA3 -> CA1r(G) mapping is wired.
  - **Relays:** 7 to 25 x short; they stay unchanged and are marked non-biological.

## PC1 (2026-11-04, declared by the owner before any code or run): partial-cue completion test

- **Arms:** g66 and g1 (the CF model, Q6c and Q6b on), seeds 115 to 118, world 1001, 5 lived days; probes on day 5 only (harness, `a0/pc1.py`).
- **Memories:** bite at field_4 and danger at smithy_1, with their g66 reference cores (as CP; the g1 arm probes the same cells).
- **Cue:** at a place Q, "tuned" EC inputs are the EC cells above the 0.5 Hz background at Q. The encoder is binary: about 4.7% of EC, about 60 cells, at 40 Hz.
  - A partial cue removes a fraction f to background: 0.50 (primary) and 0.75 (Nakazawa 4:1; F0776, F0782).
  - The removed set is drawn with rng [seed, 41, Q, 100 f], so it is the same in both arms. The same partial cue is applied at every non-memory place.
  - Event off; 500 ms cue, 300 ms read; the same circuit random state for every probe of the day. A full-cue twin (f = 0) is probed at P.
- **P's active non-core cells:** CA3 cells not in the memory's core with at least 1 spike (3.3 Hz or more) in the 300 ms read of a full-cue selection probe at P. That probe runs with an independent circuit random state (rng [seed, 42, P]), so the selection is not taken from the probe it is compared with (no regression-to-the-mean bias).
- **Pass (g66), all three, numbers fixed now:**
  1. The core's rate under the partial cue at P is at least 2.0 x its median over non-memory places (partial cue there too).
  2. Core retention (partial / full, at P) is at least 0.60.
  3. Core retention exceeds the retention of P's active non-core cells (same probes) by at least 0.15.
  - g1 is scored on (1) and (2), on the same cells.
  - CA1r(G) under the partial cue is scored with the RR rule (ratio at least 2.0 against the median of the other places, partial cue there too; rise at least 1 Hz; g1 paired ratio lower for g66).
  - Results per f.
- **Theta arm (same jobs):** EC rates x (1 + 0.8 cos(2 pi x 8 Hz x t)), stepped in 12.5 ms pieces; the mean over the 500 ms probe is unchanged (exactly 4 cycles).
  - **Required report:** the CP2-type B response (place drive off, half A driven at its CP2 target rate, B against A silent), with the theta-modulated EC background.
  - **Also reported:** the core's rate at P under the full cue with theta.
- **Run:** clean-export preflight first; one round of 8 on neura-1; cap 2 EUR.
- **Predictions on record (owner sheet, Claude):** g66 at least 4 of 8 at 50%, P 0.25; at 75%, P 0.1; g1 at most 1 of 8, P 0.85; theta lifts B to at least 1 spike per cell per read in any memory, P 0.15. **Claude's as written in the proposal:** g66 at least 4 of 8, P 0.3; g1 at most 1 of 8, P 0.8; theta, P 0.15.
- **PC1 build checks PASS (2026-11-04, `results/pc1/checks_800.json`, 210 s, one process per run, world 1001, PC1 on day 2; version fea213f0 unchanged, harness only):**
  - Two no-probe runs are identical, and the PC1 run is identical to them.
  - 60 tuned EC inputs at every place; removed counts exact; removed sets identical in g66 and g1.
  - Theta mean multiplier 1.000 over the probe.
  - A silent gives 0 spikes.
  - 800-cell preview: core retention 0.36 to 0.80 at 50%, about 0.07 to 0.08 at 75%; non-core about 0.2 and 0.
- **Wave:** 8 jobs (g66, g1 x seeds 115 to 118), one round on neura-1 after the clean-export preflight (`a0/pc1_cloud.sh`, `neura-cloud/run_pc1.sh`); expected about 60 min, about 0.25 EUR, cap 2 EUR; evaluation `a0/pc1_eval.py`.
- **PC1 result (2026-11-04, `audits/2026-11-04_pc1_result.md`):** 0.85 h, about 0.21 EUR. g66 0 of 8 pass at 50% and at 75%; g1 2 of 8 at 50% (noise passes on near-silent cells), 0 at 75%. Core retention 0.57 vs non-core 0.50 at 50% (+0.07; 1 of 8 at least +0.15); 0.08 vs 0.06 at 75%. CA1r(G) under the partial cue: 1 of 8 (50%). Theta: B rise at most 0.05; core rate unchanged. Predictions: g66 at 50% and 75% did not happen; g1 at most 1 of 8 MISSED; theta did not happen. Evaluation fix (rule unchanged): the CA1r(G) ratio with a zero median now matches a0/rr_eval.py (one row). No pattern completion: the core follows its feedforward input like any place cell group.
- **PC1 verdict (owner 2026-11-04):** accepted. No completion (50%: 0 of 8 in g66; 75%: 0 of 8); CA1r(G) 1 of 8 at 50%; theta no effect. Predictions as scored. Evaluation-bug fix accepted (rule unchanged).

## A0 LIMIT (owner 2026-11-04, recorded): recall without CA3 pattern completion

- **Statement:** in the A0 model (CF diagnostic setting: e 7%, salience gain, Q6c, Q6b), an event memory is recalled at its place through a learned feedforward place response: the memory's CA3 core fires 4 to 5 x control under the full place cue (CP), and that signal reaches CA1r(G) (RR: 5 of 8, false recall 4.9%).
- **What is missing:** there is no CA3 pattern completion.
  - Half the core does not drive the other half (CP2: rise at most 0.06 spikes per cell per read; recurrent excitation about 11 x short under asynchronous drive).
  - Under a partial cue the core keeps only its feedforward share (PC1: retention +0.07 over ordinary place cells at 50%; nothing at 75%, Nakazawa's 4:1).
  - That is the opposite of Nakazawa 2002 for intact CA3 (partial-cue recall spared; F0776, F0782).
- **Consequences:**
  - The D40 lesion suite is blocked for completion-dependent items: the CA3 NMDA (Nakazawa) partial-cue test, and any lesion whose published deficit is a loss of recall from partial cues. The intact model already fails partial-cue recall, so the lesion cannot show its specific deficit. Full-cue and feedforward items are not blocked by this limit.
  - The readout route into CA1r(G) is the fixed labelled line (content learned, mapping wired). The relays (CA1r(G) -> EC5(G) -> event cells) are 7 to 25 x short and non-biological; unchanged.
- **Next (owner):** literature step on CA3 recurrent synaptic strength, dendritic integration, burst coupling and completing CA3 models (no runs, no model change), then the smallest change that closes the about 11 x gap within published values, with the pre-build check.
- **Completion-gap literature and proposal (2026-11-04, `audits/2026-11-04_ca3_recurrent_literature.md`, `audits/2026-11-04_completion_gap_proposal.md`; facts F1318 to F1337 added):**
  - The model's learned own-core EPSPs (1.0 to 1.1 mV), its 15 mV gap and its 1.3 mV mean drive all sit in the real in vivo range (Guzman 2016, Kowalski 2016).
  - Real CA3 fires mostly in bursts (6.4 spikes at 4.9 ms ISI) and needs about 3 coincident bursts.
  - Pre-build (`a0/burst_prebuild.py`): the model needs 3 to 4 coincident own-core bursts. Bursts unlocked give about 0.01 spikes per read in B; theta-locked bursts give 0.07 to 1.0; single spikes never reach threshold.
  - **Proposal:** stage 0, a harness test with theta-locked burst cueing of half A (no model change); stage 1, CA3 burst firing plus theta-modulated EC input, only if stage 0 passes. Not declared.
- **Completion-gap verdict (owner 2026-11-04):** literature and proposal accepted. **Claude's dendrite hypothesis was only partly right:** the gap is timing (bursts plus synchrony), not synaptic strength or dendrites (the model's learned EPSPs, its 15 mV gap and its 1.3 mV mean drive are in the real range; dendritic NMDA gain needs synchronous clustered input).

## BS0 (2026-11-04, declared by the owner before any code or run): stage 0, theta-locked burst cueing of half the core

- **Arms and timing:** g66 and g1 (CF model, Q6c, Q6b), seeds 115 to 118, world 1001, 5 lived days; the probe on day 5 only (harness, `a0/bs0.py`).
- **Probe:** the CP2 probe: test memories bite at field_4 and danger at smithy_1, with g66 reference cores and the CP halves A and B; place drive off (EC at the 0.5 Hz background), event off; 500 ms cue, 300 ms read.
- **Burst cue (theta-locked):** 8 Hz cycles start at read times 0, 125 and 250 ms (3 cycles in the read).
  - **Bursty arm:** each A cell bursts in a cycle with p = 0.1 (0.8 bursts per s; draws rng [seed, 43, g, P, cycle]), with its onset uniform in the first 10 ms of the cycle.
  - **Upper-bound arm:** every A cell bursts in every cycle, with the same onset rule.
  - **Burst mechanics:** a burst is the cell's resting level held at +26.9 mV for 28 ms. In the model LIF (tau 20 ms, threshold -50, reset -62, refractory 2 ms), that gives a first spike after about 3.6 ms and then an ISI of about 4.9 ms, so about 6 spikes (Kowalski 2016, F1324). The achieved spikes per burst are reported.
- **Comparison:** B with A silent for the whole probe, in the same context.
- **Pass (CP2 rule, unchanged):** B_driven - B_silent >= 1.0 spike per B cell per read, AND B_driven >= 2 x B_silent, AND (g66) the rise above the same memory's rise in g1, paired by seed. g1 is scored on the first two conditions. Per arm (bursty, upper bound), memories passed out of 8.
- **Run:** clean-export preflight first; one round on neura-1; cap 2 EUR.
- **Predictions on record (owner sheet, Claude):** g66 bursty at least 4 of 8, P 0.3; upper bound at least 6 of 8, P 0.6; g1 at most 1 of 8, P 0.85. **Claude's as written in the proposal:** g66 at least 4 of 8, P 0.25; upper bound at least 6 of 8, P 0.7.
- **Stage 1** (CA3 burst firing plus theta-modulated EC) is declared only if stage 0 passes, with its pre-build, the rate rebalance and runaway gating.
- **Free check alongside (owner):** hc-3 ec013.978 CA3 burstiness, added to facts/data_stats.csv.
- **hc-3 CA3 burstiness (2026-11-04, `a0/hc3_bursts.py`, `results/hc3/ca3_bursts_ec013.978.json`; data_stats S0103 to S0112):** ec013.978 (awake, linear track, 50 CA3 pyramidal cells; burst = 2+ spikes with ISI <= 6 ms): 32% of spikes in bursts (in-field 32%); spikes per burst 2.24 mean, median 2, p90 3; intraburst ISI median 3.7 ms (in-field 3.9); burst rate 0.04 Hz per cell overall, 0.55 Hz in-field. **Against Kowalski 2016 (anaesthetised whole cell, 6.4 spikes at 4.9 ms; F1324), awake bursts here are about a third of the length.** Caveat: extracellular sorting can miss later, smaller spikes in a burst. Pre-build with 2-spike bursts at 0.55 Hz: about 8 coincident own-core bursts needed at W 0.55 to 0.6, so B rises about 0 even theta-locked. Stage 0 runs as declared (6-spike bursts) and now reads as an upper bound for the timing mechanism.
- **BS0 build checks PASS (2026-11-04, `results/bs0/checks_800.json`, 176 s, one process per run, world 1001, BS0 on day 2; version fea213f0 unchanged, harness only):**
  - Two no-probe runs are identical, and the BS0 run is identical to them.
  - A silent gives 0 spikes.
  - Achieved spikes per isolated burst (bursty arm): 5.5 to 6.0.
  - **Upper-bound arm (all of A in each cycle):** 4.0 to 4.5 spikes per burst, because the mass burst recruits CA3i (15 to 22 Hz). Reported as a network effect, not a harness fault. The first build-check criterion (my tolerance, 4.5 to 7.5 on both arms) was narrowed to the isolated bursts before any S10c run; the probe is unchanged.
- **Wave:** 8 jobs (g66, g1 x seeds 115 to 118), one round after the clean-export preflight (`a0/bs0_cloud.sh`, `neura-cloud/run_bs0.sh`); expected about 55 min, about 0.22 EUR, cap 2 EUR; evaluation `a0/bs0_eval.py`.
- **BS0 result (2026-11-04, `audits/2026-11-04_bs0_result.md`):** 0.90 h, about 0.22 EUR. 0 of 8 pass in every arm. Bursty: B rise +0.01 to +0.06 (5.5 to 5.9 spikes per burst; CA3i 0.4 to 1.8 Hz). Upper bound: B rise at most +0.05, with CA3i recruited to 8 to 11 Hz and A's bursts cut to 1.9 to 2.7 spikes. Predictions: g66 bursty and upper bound MISSED (owner sheet and Claude's); g1 at most 1 of 8 MATCHED. Timing alone does not close the gap; synchronous half-core activity recruits feedback inhibition that holds the other half down. **Stage 1 not declared** (owner rule).
- **BS0 verdict (owner 2026-11-04):** accepted: 0 of 8 in all arms; recruited CA3i (8 to 11 Hz) truncates synchronous bursts; the gentle arm is also short, with little CA3i. Stage 1 not declared. Claude's predictions MISSED. **Recorded:** awake hc-3 CA3 bursts are about 2 spikes (ec013.978, S0103 to S0112), so the 6-spike premise (Kowalski 2016, anaesthetised) is not supported in the awake animal.

## XD (2026-11-04, declared by the owner before any code or run): the last completion diagnostic, a 2 x 2 on CA3i and own-core W

- **Scope:** harness only, no model change. Day 5, world 1001, g66 (g1 as reference), seeds 115 to 118, the CF model as in BS0 (`a0/xd.py`).
- **Memories:** bite at field_4 and danger at smithy_1, with their g66 reference cores and the CP halves A and B.
- **Probe types**, both with place drive off and event off (500 ms cue, 300 ms read):
  - (i) **Upper-bound burst cue (BS0):** every A cell bursting in every cycle.
  - (ii) **CP2 steady cue:** A driven during the read by the resting-level setting that gives its CP2 target rate under the as-is condition (bisection, at most 10 probes, within 15%). The same setting is used in all four conditions, and A's achieved rate is reported per condition.
- **Factor 1:** CA3i as is, against CA3i silenced during the 300 ms read only (resting level and V of every CA3i cell held far below threshold during the read).
- **Factor 2:** own-core set-3 W as learned, against own-core W set to 1.0 during the read only. Every set-3 synapse with both ends in the memory's core gets w = 4 x w_start (Li's binary potentiated state; the Q6b cap). Weights are restored with the circuit after the probe.
- **Baseline:** each condition has its own A-silent probe (A held below threshold for the whole probe, same factor settings). Rise = B_cue - B_silent in that condition.
- **Pass (CP2 rule, unchanged):** rise >= 1.0 spike per B cell per read AND B_cue >= 2 x B_silent AND (g66) the rise above the same memory's g1 rise in the same condition, paired by seed. Results per probe type and condition, memories passed out of 8.
- **Report:** B rise per cell; A achieved spikes per burst (i) or rate (ii); CA3i rate in the read; P7 and the peak 1-s rule (gated, from the unaltered run).
- **Predictions on record (owner sheet, Claude):** W 1.0 + CA3i silenced passes in at least 4 of 8, P 0.55; W learned + CA3i silenced, P 0.2; W 1.0 + CA3i as is, P 0.2.
- **Decision rule (owner):** if W 1.0 + CA3i silenced also fails, completion is recorded as a structural limit of the A0 design (point neurons, wiring) and the completion line stops for this stage. After XD the owner decides between a targeted fix and accepting the A0 limit.
- **Run:** clean-export preflight first; one round on neura-1; cap 2 EUR.
- **XD build checks PASS (2026-11-04, `results/xd/checks_800.json`, one process per run, world 1001, XD on day 2; version fea213f0 unchanged, harness only):** two no-probe runs are identical, and the XD run is identical to them (the w override is restored); A silent gives 0 spikes in every condition; CA3i reads 0 Hz in the read when silenced. 800-cell preview: B 0 in all four conditions (cores have 1 to 2 own-core inputs at 800 cells). **Prediction scoring (fixed before the run):** a condition counts as passing if either probe type (upper or steady) passes in at least 4 of 8 memories in g66; both are reported separately. **Wave:** 8 jobs, one round after the clean-export preflight (`a0/xd_cloud.sh`, `neura-cloud/run_xd.sh`), about 60 min, about 0.25 EUR, cap 2 EUR; evaluation `a0/xd_eval.py`.
- **XD result (2026-11-04, `audits/2026-11-04_xd_result.md`):** 0.93 h, about 0.23 EUR. **Harness limit:** "CA3i silenced" (resting level and V at -1000 mV for the read) held at 800 cells but not at S10c. Once CA3 fires strongly, CA3i drive (about 1,600 inputs at 16 mV) overrides the hold, and CA3i fired at 80 to 228 Hz. The silenced rows are therefore all-or-none network ignition, with g1 firing nearly as much as g66: runaway once inhibition is withdrawn, not completion. **The clean row, W 1.0 with CA3i intact:** B rises 0.9 to 1.5 (upper) and 0.5 to 1.2 (steady), at the CP2 line, with no ignition; the g1 condition cannot separate the arms there (equal W). Predictions: W 1.0 + silenced MISSED (silencing failed); learned + silenced happened as ignition; W 1.0 as is did not happen (2 of 8). **Reading:** the limit is global inhibition (balance), not raw excitation, so the owner's first branch applies (Kim and Kim 2025, selective inhibition). The structural-limit stop rule is not triggered, because its condition was not validly tested.
- **Selective-inhibition reading and proposal (2026-11-04, `audits/2026-11-04_selective_inhibition_proposal.md`):**
  - **Kim and Kim 2025 rule, VERIFIED in the text:** symmetric potentiation-only STDP, A 0.2 nS, tau 62.5 ms, q in [0, 3 nS]; E to I starts at 0.5 nS (global by default).
  - **Its selectivity is an encoding-time topology:** the engram is the set of E cells the encoding-active interneurons do not inhibit.
  - **Pre-build (DERIVED):** at our I to E p 0.30, the surviving share is 0.7^k. Our 3 to 5% cores allow at most about 1 to 2.4 selective interneurons, so the mechanism is tied to sparse engrams (theirs about 10 cells, 0.42%) and conflicts with the core size the recall work needed.
  - **Options:** (a) Kim-faithful sparse engrams (not recommended); (b) adapted, with learned I to E sparing (needs a literature step); (c) re-potentiation of own-core synapses on repeated exposures within Li 2024's rule, which XD's clean row points to. Recommended: (c) first, as a diagnostic. Not declared.
- **XD verdict (owner 2026-11-04):** accepted as partly invalid.
  - **Not scored:** the CA3i hold failed at S10c (80 to 228 Hz), so the silenced rows show ignition, not completion.
  - **Valid clean result:** W 1.0 with CA3i intact, upper-bound cue: B rise 0.9 to 1.5 (at the line), 2 of 8 pass, no ignition.
  - The stop rule is not triggered; predictions as scored.
  - Kim and Kim analysis accepted: the published mechanism needs sparse engrams (under 1%), incompatible with our 3 to 5% cores.
- **HARNESS RULE (owner 2026-11-04): any future CA3i (or other population) silencing blocks spike emission outright (the cell emits no spikes), not a voltage hold.** The XD hold (resting level and V at -1000 mV) is overridden at S10c by about 1,600 CA3 inputs at 16 mV once CA3 fires strongly. Note for any probe module: a voltage hold is not a silencing at this scale.

## RP (2026-11-04, declared by the owner as a diagnostic before any run): repeated own-memory plateaus and Li's binary rule on set 3

- **Change 1, D36a (`a0/rp.py`, in D36.VERSION_FILES):** the one-plateau-per-memory-per-place rule is removed. On every own-event window the hazard applies again to every eligible ensemble cell: hit = eligible AND u < pw, where before it was eligible AND not formed AND u < pw. Implemented by clearing every pool's "formed" flags before each scheduler call; draws, eligibility, modulation and onsets are unchanged.
- **Change 2, Q6b form (`a0/q6b.py`, param q6b_rule = "binary"):** Li 2024's binary rule (Eq. 1, F1294) with the declared activity threshold:
  - an input whose ET peak within 2 s of the plateau is at least 0.25 is set to W = 1;
  - an input below that near the plateau but at or above it 2 to 4 s away is set to W = 0;
  - other inputs are unchanged.
  The postsynaptic gating, the W range [0, 1], the 4 x cap and the base sum normalisation and decay are unchanged.
- **Arms:** g66 and g1 with both changes (CF model, e 7%, Q6c), world 1001, 5 lived days, seeds 115 to 118, 8 jobs, one round; CA3i intact.
- **Probes on day 5 (harness):** the CP2 steady cue and the BS0 upper-bound burst cue, "as is" condition only (`a0/xd.py`, conds = asis); the CP2 pass rule unchanged (rise of at least 1.0, 2 x silent, g66 above g1 paired).
- **Also reported:** full-cue recall and false recall at CA1r(G) by the RR rule; core overlap between memories; P7 and the peak 1-s rule (gated).
- **Pre-build (`a0/rp_prebuild.py`, `results/rp_prebuild.json`; replay of the CP g66 logs and the binary rule at the measured place rates):**
  - **Core size and overlap are unchanged** by change 1 (by construction the union of hits is the same set): bite 219 to 233, danger 320 to 358 cells; overlap bite with danger 7 cells (3% of the smaller); all memory pairs 2% on average.
  - **Repeats are rare:** core cells average 1.26 to 1.38 plateaus over the 4 exposures; 24 to 32% get 2 or more, at most 3 or 4.
  - **Own-core W:**

    | | With the base sum normalisation | Without it |
    |---|---|---|
    | After 1 plateau | 0.73 to 0.77 | 1.0 |
    | After 4 plateaus | 0.71 to 0.74 | 1.0 |
    | Current continuous Q6b (CP2, for reference) | about 0.55 | 0.6 to 0.66 (arm b) |

  - **The main lever is the binary rule, not the repeats.** With the normalisation on, the expected own-core W (about 0.74) lies between XD's "as is" (0.55, B rise at most 0.05) and its clean W 1.0 row (B rise 0.9 to 1.5). An arm with set-3 normalisation off would give W 1.0; it is not part of this declaration (owner's design).
- **Predictions on record (owner sheet, Claude):** upper bound at least 4 of 8, P 0.4; steady at least 4 of 8, P 0.2; no runaway, P 0.7; RR full-cue recall stays at least 5 of 8 with false recall under 10%, P 0.6.
- **RP build checks PASS (2026-11-04, `results/rp/checks_800.json`, 172 s, one process per run, world 1001, 2 lived days; version 9940dda32a521e1992188128d68fdde56fffa1edf0c79e428b6f670cdefdc0c8):** switches off reproduce the earlier g66 rates bit for bit; switches on: the core (union of hits) equals the one-plateau core; 11 scheduler calls with repeats; set-3 changes only onto plateau cells; W max 0.90 (normalisation on). **Wave:** 8 jobs, one round after the clean-export preflight (`a0/rp_cloud.sh`, `neura-cloud/run_rp.sh`), about 55 min, about 0.23 EUR, cap 2 EUR; evaluation `a0/rp_eval.py`.
- **RP result (2026-11-04, `audits/2026-11-04_rp_result.md`):** 0.95 h, about 0.23 EUR. Completion 0 of 8 for both cues (upper-bound rise +0.04 to +0.12, steady 0.00 to +0.07; CA3i 8.6 to 10.5 Hz). Full-cue recall at CA1r(G) 7 of 8 (bite 3 of 4, danger 4 of 4), up from 5 of 8; false recall 4.3%; g1 0 of 8. Plateaus per core cell 1.2 to 1.4; core overlap about 2%. No runaway. Predictions: upper MISSED; steady did not happen; no runaway MATCHED; RR at least 5 of 8 with false under 10% MATCHED. Per the agreed plan (RP short of the line), the completion line stops pending the owner; optional last arm: set-3 normalisation off for core cells.
- **RP verdict (owner 2026-11-04):** accepted: no completion (upper bound +0.04 to +0.12, 0 of 8); full-cue recall at CA1r(G) 7 of 8 (bite 3 of 4, danger 4 of 4), false recall 4.3%, g1 0 of 8; no runaway; overlap about 2%. Predictions as scored.
- **OWNER OVERRIDE (2026-11-04):** CA3 pattern completion is required; it is NOT recorded as a final A0 limit (the A0 LIMIT entry stands as the current state, not as final). The completion line continues.
- **RP is a CANDIDATE for the base model (owner 2026-11-04), not adopted:** Li's binary re-potentiation (repeated own-memory plateaus plus the binary Q6b rule), because it lifted full-cue recall from 5 of 8 to 7 of 8.

## NR (2026-11-04, declared by the owner before any run): RP with set-3 sum normalisation off

- **Model:** the CF diagnostic model with RP (repeated plateaus plus the binary Q6b rule), and set-3 sum normalisation off for set 3 only. This uses the CP2 arm b harness switch (`a0/cp2.py` s3_norm_off; sets 1 and 2 normalised as before, decay unchanged). Own-core W can then reach 1.0 by learning.
- **Arms and timing:** g66 and g1, world 1001, 5 lived days, seeds 115 to 118, 8 jobs, one round; CA3i intact.
- **Day-5 probes (harness):**
  - the BS0 upper-bound burst cue and the CP2 steady cue, "as is" (`a0/xd.py`, CP2 rule unchanged);
  - the PC1 partial cue at 50% (`a0/pc1.py`, PC1 rule unchanged; the 75% level reported too);
  - full-cue recall and false recall at CA1r(G) (RR rule).
- **Gating:** P7 and the peak 1-s rule.
- **Pre-build (binary rule at the measured place rates, normalisation off, up to 2 plateaus per core cell; measured 1.2 to 1.4):**
  - Own-core W 1.0.
  - About 50 of a core cell's 456 set-3 inputs at W 1 (the place-active ones).
  - Core cells' total set-3 weight 1.32 to 1.38 x start (p90 1.37 to 1.38), against 1.07 to 1.09 x in CP2 arm b, which did not run away.
  - **Runaway risk: moderate.** Only core cells carry the boost, and XD's own-core W 1.0 override did not ignite with CA3i intact. But core drive at the place rises by about a third.
- **Predictions on record (owner sheet, Claude):** upper bound at least 4 of 8, P 0.35; partial cue at least 4 of 8 (PC1 rule), P 0.15; full-cue RR at least 7 of 8 with false recall under 10%, P 0.6; no runaway, P 0.6.
- **Next if it falls short (owner):** Udakis 2020 coincidence iLTD at CA3i -> CA3 (PV-type) synapses, with a floor or slow restoring term, as a declared diagnostic after a short check of its interaction with RP. Declaration draft prepared while NR runs, not built. Dendritic compartments come after that.
- **NR build check (2026-11-04, `results/nr/checks_800.json`, 850 s at low PC memory):** transparent (the XD and PC1 probes leave the run bit-identical); 769 normalisation calls skipped set 3; probe rows exist. W max 0.967, below my own 0.99 criterion: the base 6-day forgetting decay pulls W back from 1.0 between windows, and NR keeps the decay unchanged as declared. Accepted as passing on the declared design; the criterion was mine, not the owner's.
- **NR result (2026-11-04, `audits/2026-11-04_nr_result.md`):** 1.05 h, about 0.26 EUR. Upper-bound 0 of 8 (rise +0.07 to +0.41); steady 0 of 8 (+0.09 to +0.22); partial cue 50% 0 of 8 (core retention equal to non-core within about 0.06); 75% 0 of 8. Full-cue recall at CA1r(G) 8 of 8, false recall 11.6%; g1 0 of 8. Day-5 set-3 W p99 0.61, max 1.00 (decay pulls W back between exposures). No runaway. Predictions: upper MISSED; partial did not happen; RR at least 7 of 8 with false under 10% MISSED (false 11.6%); no runaway MATCHED. Next: iLTD declaration (draft ready) awaits the owner.
- **NR verdict (owner 2026-11-04):** accepted. No completion (upper +0.07 to +0.41; steady +0.09 to +0.22; partial 50% and 75% 0 of 8); full-cue RR 8 of 8 but false recall 11.6% (over 10%); no runaway.
  - **Recorded (owner):** set-3 sum normalisation contributes specificity: false recall at CA1r(G) is 4.3% with it on (RP) and 11.6% with it off (NR).
- **CORRECTION (2026-11-04, Claude):** the S10c inhibitory wiring is CA3i -> CA3 p 0.12 at 3 mV (120 inputs per CA3 cell) and CA3 -> CA3i p 0.04 at 8 mV (about 320 inputs per interneuron). The XD and Kim-and-Kim notes used the 800-cell values (p 0.30; 1,600 inputs at 16 mV).
  - **XD:** the override of the -1000 mV hold still holds (about 320 x 100 Hz x 8 mV x 5 ms, about 1,300 mV), so the conclusion is unchanged.
  - **Kim and Kim:** the survivor share is 0.88^k. Keeping a 3 to 5% core (43 to 71% of a 560-cell ensemble) allows at most k of about 2.7 to 6.6 selective interneurons, against about 10 in their model. The conclusion (their selectivity needs sparser engrams than ours) is unchanged; the numbers change.

## IL (2026-11-04, declared by the owner as drafted, before any build or run): coincidence iLTD at CA3i -> CA3, on RP

- **Rule (Udakis 2020; F0985, F0986, F1376, F1377, F1381):** coincidence iLTD on set 4 (CA3i -> CA3), gated to D36a plateau windows.
  - **Update:** after each plastic window with plateaus, every set-4 synapse onto a plateau cell is updated as w <- max(0.5 x w_start, w x (1 - 0.32 c)).
  - **Coincidence c:** c = min(1, r_I / 10 Hz), with r_I the interneuron's rate in that window from its spike count.
  - **Implementation choice (declared now):** the harness records spike timing only for CA3, not CA3i, so the ±60 ms timing window of the draft is replaced by Udakis' own rate-based model form (dw = -eta r_PV r_soma, F1376). The plateau cell's own factor is 1 in its plateau window, and an interneuron at 10 Hz or more counts as fully coincident.
  - **Restore:** the base 6-day lived-time decay toward w_start, applied to set 4 by this switch, since set 4 is not a kernel plastic set.
  - **D45 set-4-static fault:** exempted for this switch only. The guard's reference weights are updated after each iLTD and decay step, so any other set-4 movement still faults.
- **MODEL-ASSUMPTION:** applied to CA3 (not measured there); all CA3i treated as PV-like; the SST iLTP branch omitted; the plateau taken as the T-type Ca2+ signal the iLTD needs.
- **Bases, in one launch (two rounds of 8):** (i) RP with set-3 normalisation on; (ii) RP with set-3 normalisation off (the CP2-b harness switch). Each with g66 and g1, seeds 115 to 118, world 1001, 5 lived days.
- **Day-5 probes:** the upper-bound and steady cues (CP2 rule); the PC1 partial cue at 50% and 75% (PC1 rule); RR full-cue recall and false recall at CA1r(G); P7 and the peak 1-s rule (gated); set-4 w / w_start onto core cells against non-core cells.
- **Pre-build (`a0/il_prebuild.py`, `results/il_prebuild.json`; DERIVED, rough; S10c values):**
  - **Size of the change:** inhibition onto a CA3 cell is 2.88 mV of mean drive per Hz of CA3i (120 x 3 mV x 8 ms). The iLTD removes 32 to 50% of it onto core cells.
  - **Upper-bound cue:** with CA3i at 8 to 13 Hz that is 7 to 19 mV removed, against an excitation step of 3 to 4 mV that took the measured B rise from 0.05 (XD as is) to 0.9 to 1.5 (XD W 1.0).
  - **Steady cue:** CA3i is recruited only to 0.3 to 3.4 Hz, so 0.3 to 5 mV is removed; not expected to pass.
  - **Partial cue:** with place drive on, CA3i is tonic (about 19 Hz), and core cells get 18 to 27 mV less inhibition than non-core cells. That favours retention but also raises false recall and runaway risk.
  - **Caveat:** the mean net drive is negative in every measured case, so B fires on timing, not the mean. These are relative indices only.
- **Checks before any run (800 cells, one process per run):**
  - Default bit-identical with the switch off.
  - Set-4 changes only onto plateau cells.
  - Floor held.
  - Decay restores toward w_start.
  - D45 guard not tripped by the iLTD, and still active against other set-4 movement.
  - Probe transparency.
- **Run conditions:** clean-export preflight first; cap 2 EUR per run.
- **Predictions on record (owner sheet, Claude):**

| Prediction | P |
|---|---|
| (i) upper bound at least 4 of 8 | 0.3 |
| (ii) upper bound at least 4 of 8 | 0.4 |
| Partial cue 50% at least 4 of 8 in either base | 0.15 |
| (i) false recall under 10% with RR at least 7 of 8 | 0.55 |
| No runaway in both bases | 0.55 |
- **IL build checks PASS (2026-11-04, `results/il/checks_800.json`, 330 s, one process per run, world 1001, 2 lived days; version be299a6079824cb6a83c72a7e951150e508b207e1cd027b09093dfdae4af5aa3):**
  - iLTD off reproduces the earlier rates bit for bit.
  - iLTD on (RP base): 1,427 set-4 synapses changed, all onto plateau cells (48 cells, 8 windows); ratio minimum 0.52 (floor 0.5 held); core-cell set-4 median 0.79 of start, non-core 1.00; one decay step moves set 4 toward start; the D45 guard stays armed against other set-4 changes.
  - The XD and PC1 probes leave the run unchanged.
- **Wave:** 16 jobs (bases i and ii x g66 and g1 x seeds 115 to 118), 8 at a time, after the clean-export preflight (`a0/il_cloud.sh`, `neura-cloud/run_il.sh`); expected about 2 h, about 0.5 EUR, cap 2 EUR; evaluation `a0/il_eval.py`.
- **IL result (2026-11-04, `audits/2026-11-04_il_result.md`):** 1.68 h, about 0.41 EUR. No completion in either base: upper-bound 0 of 8 (base i +0.04 to +0.28; base ii +0.14 to +0.55); steady 0 of 8; partial 50% 1 of 8 (i) and 0 of 8 (ii); 75% 0 of 8. Full-cue RR 8 of 8 in both; false recall 12.8% (i) and 8.5% (ii). Inhibition onto core cells at day 5 is about 0.78 of start (decay restores it, so the floor is not reached); non-core 1.0. CA3i during the cue rises to 11 to 16 Hz. No runaway. Predictions: (i) upper MISSED, (ii) upper MISSED, partial did not happen, (i) false under 10% with RR at least 7 of 8 MISSED, no runaway MATCHED.
- **IL verdict (owner 2026-11-04):** accepted. No completion; best unforced upper-bound rise +0.55 (base ii + iLTD); core inhibition only fell to about 0.78 because the 6-day decay restores it; CA3i recruitment rose to 11 to 16 Hz; full-cue RR 8 of 8, false recall 8.5 to 12.8%; no runaway. Predictions as scored.

## CX (2026-11-04, declared by the owner before any build or run): consolidation diagnostic, no forgetting decay for plateau-made changes

- **Why (owner):** the only line-reaching case (XD) held own-core W at 1.0; in NR and IL the base 6-day forgetting decay pulls W (and the iLTD) back between exposures. One diagnostic before the dendritic step.
- **Harness switch (`a0/cx.py`, harness only, outside VERSION_FILES; on top of RP + Q6b binary + IL):**
  - **Set 3:** a synapse raised by a Q6b plateau update is marked consolidated; the base forgetting decay leaves it where learning put it. If a later plateau update lowers it (Li's binary depotentiation), the mark is cleared and the decay acts on it again.
  - **Set 4:** a synapse lowered by the IL iLTD (all onto plateau cells, i.e. core cells) is marked; the IL lived-time restore leaves it where the iLTD put it (the 0.5 floor still holds).
  - **Unchanged:** every other synapse decays as before; the set-3 sum normalisation acts as in each base (it still scales marked synapses in base i); plateaus, rules, probes. Implementation: the marked weights are saved before each decay step and written back after it; the D45 set-4 guard's reference is refreshed after that.
- **Arms (one launch, two rounds of 8):** base ii (RP + IL, set-3 normalisation off; the best unforced case) and base i (normalisation on, to see whether specificity can be kept), each g66 and g1, seeds 115 to 118, world 1001, 5 lived days, CA3i intact.
- **Day-5 probes and rules: as IL.** Upper-bound and steady cues (CP2 rule); PC1 partial cue at 50% and 75% (PC1 rule); RR full-cue recall and false recall at CA1r(G); P7 and the peak 1-s rule (gated). **Added report:** day-5 own-core W (Q6b W scale) per test memory and the share of own-core synapses marked; set-4 w / w_start onto core vs non-core cells.
- **Pre-build (DERIVED, from IL and the RP pre-build; not a run):**
  - **Core inhibition (set-4 w / w_start onto core cells, day 5):** one iLTD step is 1 - 0.32 c, with c about 1 (CA3i tonic about 19 Hz at the place, IL pre-build). Cells with one plateau stay at 0.68; cells with two or more reach the 0.5 floor (0.68 squared is 0.46). Shares with two or more plateaus: bite 17 to 24%, danger 31 to 33% (`results/rp_prebuild.json`). **Expected median 0.68 to 0.72, p5 0.50** (IL: median 0.76 to 0.78, p5 0.54). Non-core 1.0.
  - **Own-core W, base ii:** about 1.0. Own-core inputs fire at 8 to 10 Hz at the place, above the activity threshold (RP pre-build), so the binary rule sets them to 1 and nothing pulls them back (IL ii: day-5 set-3 W p99 0.25 over all set-3, max 1.0, decayed between exposures). This is the XD clean-row level (B rise 0.9 to 1.5 upper, CA3i intact, 2 of 8 passed), now with core inhibition at about 0.7 instead of 1.0 and present throughout the run, not only during the read.
  - **Own-core W, base i:** about 0.65 to 0.77. The normalisation converges a potentiated core cell's own inputs to 0.73 to 0.77 (RP pre-build); unmarked inputs decaying back toward start are then normalised down again, which also lowers the marked ones a little over the days.
  - **Risks:** network-wide, every plateau cell keeps its place-active set-3 inputs at W 1 (base ii) with less inhibition, so recruited CA3i should rise above IL's 11 to 16 Hz, and false recall above IL's 8.5% (ii) is likely. Runaway risk higher than NR and IL (total set-3 weight per plateau cell at least NR's 1.32 to 1.38 x start in base ii).
- **Predictions on record (owner sheet, Claude):**

| Prediction | P |
|---|---|
| Base ii upper bound at least 4 of 8 | 0.35 |
| Base i upper bound at least 4 of 8 | 0.25 |
| Partial cue 50% at least 4 of 8 in either base | 0.15 |
| Base i false recall under 10% with RR at least 7 of 8 | 0.4 |
| No runaway (both bases) | 0.5 |

- **Checks before any run (800 cells, one process per run):** switch off bit-identical to IL on; with it on, marked set-3 and set-4 weights unchanged by a decay step while unmarked ones still move toward start; marks only on plateau-updated synapses; set-4 floor held; D45 guard not tripped and still armed; probes transparent.
- **Run conditions:** clean-export preflight first; cap 2 EUR; expected like IL (1.68 h, about 0.41 EUR).
- **In parallel (owner):** literature only on synaptic tagging and capture and late-LTP (capture window, what makes a change last, the consolidated share, decay of consolidated vs unconsolidated changes, CA3 data); road-map item "memory lasts 6 days". `audits/2026-11-04_consolidation_literature.md`.
- **If CX falls short:** dendritic compartments remain the next design step.
- **CX build checks PASS (2026-11-04, `results/cx/checks_800.json`, 272 s, 5 processes, world 1001, 2 lived days; version be299a6079824cb6a83c72a7e951150e508b207e1cd027b09093dfdae4af5aa3, unchanged: harness only):**
  - CX off runs twice bit-identical.
  - CX on (base ii): 204 set-3 and 1,421 set-4 synapses marked, all onto plateau cells. A decay step leaves every marked weight unchanged and moves the 19 unmarked changed set-3 weights toward start. Set-4 minimum 0.50 (floor reached). D45 guard not tripped and still armed.
  - The XD and PC1 probes leave the rates unchanged.
  - 800-cell preview of day-2 own-core W (cores of 16 to 20 cells): base ii mean 0.86 to 0.89 (median 1.0, 81 to 87% marked); base i mean 0.73 to 0.74 (median 0.78 to 0.81). IN the pre-build ranges (about 1.0 for marked synapses in ii; 0.65 to 0.77 in i).
- **Wave:** 16 jobs, 8 at a time, after the clean-export preflight (`a0/cx_cloud.sh`, `neura-cloud/run_cx.sh`). Expected about 1.7 h and about 0.41 EUR (IL measured: 16 jobs in 1.68 h at 0.2452 EUR/h); cap 2 EUR. Evaluation: `a0/cx_eval.py`.
- **Literature (step 2) DONE (2026-11-04, `audits/2026-11-04_consolidation_literature.md`; facts F1405 to F1432):**
  - **Capture window:** about 1 to 2 h around the strong event; the tag lasts about 120 min (F1408, F1417 to F1419).
  - **Share consolidated:** 25 to 57% (F1410, F1412, F1423).
  - **Decay:** unconsolidated changes go in hours in slice, tau 0.7 to 1.0 d in vivo (F1414, F1422). Consolidated changes decay with tau 42 to 127 d to a 10 to 24% floor (F1423, F1424).
  - **CA3:** AC-CA3 LTP lasts over 24 h in vivo and needs protein synthesis (F1428). Multi-day CA3 recurrent LTP and CA3 tagging: NOT FOUND.
  - **Bearing on CX (recorded before the result):**
    - CX keeps 100% of plateau-made set-3 changes with no decay. The data suggest about 30% kept (tau at least 42 d) and the rest at tau about 1 d. CX is therefore an upper bound on consolidation, not a realistic form.
    - No source was found for tagging or persistence of inhibitory (set-4) plasticity, so the CX set-4 exemption is MODEL-ASSUMPTION.
    - A realistic two-population form would be a separate declared step after CX.
- **Wave split across two servers (owner 2026-11-04, to save about an hour):**
  - neura-1 (commit 1f6ec80) keeps the g66 arms (a, b), which were already running. A guard on it (`/root/cx_g1_guard.sh`) stops the g1 jobs (c, d) as xargs starts them, so its STATUS will read FAILED with 16 of 32 files. That is expected, not a fault.
  - neura-2 (commit 6844946; identical model and harness code; only `a0/cx_cloud.sh` gained CX_ARMS) runs the g1 arms with `CX_ARMS='c d'`, launched by `neura-cloud/run_cx2.sh`, with its own clean-export preflight. Results go to `results/cx_cloud2/full/cx`.
  - Evaluation merges the two folders.
  - `cloud.sh` now takes NEURA_SERVER (default neura-1). A server other than neura-1 does not refresh the base snapshot on down.
- **Split FAILED, run unsplit (2026-11-04 16:18):**
  - Hetzner refused to create neura-2 (HTTP 403 resource_limit_exceeded, server_shared_cores_limit). The account's shared-core limit does not allow a second cpx62 (16 vCPU) while neura-1 runs. No neura-2 server was created, so it billed nothing (the launcher logs 0.02 EUR for its own 4.4 min).
  - The neura-1 g1 guard was removed at 16:19, before any g1 job had started. Its log shows no job stopped; 8 g66 jobs running, 0 g1.
  - neura-1 therefore runs all 16 jobs as originally launched (commit 1f6ec80), one result per job from one server. No merge is needed (`a0/cx_merge.py` stays for future split waves); `a0/cx_eval.py` reads `results/cx_cloud/full/cx` again. Expected finish about 17:45.
  - Two-server waves need a raised Hetzner limit (owner action in the console).
- **CX result (2026-11-04, `audits/2026-11-04_cx_result.md`):** neura-1 alone, 1.62 h, about 0.40 EUR combined (the cap is per run); no server left (`hcloud.py list` empty at 17:35).
  - **Base ii upper-bound cue: 5 of 8 PASS** (+0.71 to +1.50; bite 2 of 4, danger 3 of 4; g1 at most +0.12). This is the first unforced completion.
  - **What still fails:** base i upper 0 of 8 (+0.35 to +0.75); steady 0 of 8 in both bases; partial 50% and 75% 0 of 8.
  - **Recall:** RR 8 of 8 in i with false recall 12.2%; RR 5 of 8 in ii with false recall 4.9%.
  - **Weights:** own-core W 0.80 to 0.83 (ii) and 0.68 to 0.72 (i); 74 to 78% of own-core synapses marked. Set-4 onto core p5 0.50, median 0.68.
  - **CA3i:** during the upper cue, 14 to 27 Hz (ii).
  - **Runaway:** none (drifts only).
  - **Pre-build:** set-4 IN; own-core W (ii) OUT low; (i) IN; false recall (ii) OUT (fell).
  - **Predictions:** ii upper MATCHED; i upper MISSED; partial did not happen; i false recall under 10% with RR at least 7 of 8 MISSED; no runaway MATCHED.
  - **Options for the owner (not declared):** (a) realistic two-population consolidation; (b) the dendritic step for steady and partial cues; (c) an analysis of the RR drop in base ii first.
- **CX option (c) (owner order 2026-11-04; analysis only, 0 EUR; `audits/2026-11-04_cx_option_c.md`):**
  - **The RR drop in base ii (8 -> 5 of 8; all 3 failures danger)** comes from background, not a weaker memory. CA1r(G) at the place is unchanged (10 to 14 Hz), but the median at the other places rises to 5.7 to 9.6 Hz (IL ii 2.2 to 3.8).
  - **The core fires off-place:** danger core 0.95 to 1.5 Hz at other places, against 0.45 to 0.65 in IL ii.
  - **Network-wide drift:** CA3 +22 to +37% on day 4 or 5 on all 4 seeds; the daily CA1r mean doubles. The failing seeds have the largest day-5 rise (n = 4, suggestive).
  - **The 4.9% false recall in base ii is a ratio artifact (background raised), not better specificity.** Base i keeps specificity (off-place core 0.37 to 0.59 Hz; RR ratios 4.1 to 6.6) but does not complete.
  - **Unpotentiated own-core pairs:** plateau coincidence (same window, within 2.3 s) covers only 22 to 27% of pairs; 52 to 62% never shared a window. So potentiation rests mostly on the presynaptic cell's place firing near the plateau. Per-pair cause and the link to partial-cue silence are not answerable from stored files (one probe-only rerun, about 1 h on the PC, not run).
  - **Raised to the owner before (a):** the stated reason for making base ii the default does not hold as stated.
- **Owner decision on (c) (2026-11-04):** Claude's stated reason for base ii (4.9% false recall) was wrong, as the (c) analysis shows, and is withdrawn. **No default base yet.** Option (a) is declared on both bases (below). The CELLREC per-cell rerun (one seed, CX ii g66) runs on the PC (0 EUR). RESEARCH_QUEUE Q19 added (slow homeostatic balancing against the instant sum normalisation).

## TC (2026-11-04, declared by the owner before any build or run): two-population consolidation on both bases

- **Rule (`a0/tc.py`, declared diagnostic, harness form like CX, on RP + Q6b binary + IL):**
  - **Set 3, captured:** every Q6b plateau update that raises a synapse draws capture with P 0.30 (own random generator [seed, 77, 3, event]; the circuit's random state is untouched). A captured change from w0 decays toward a floor of 0.20 of the change with tau 42 d.
  - **Set 3, not captured:** the change decays toward w0 with tau 1 d.
  - **Repeats:** a later raise draws again; a captured synapse stays captured, with its change updated. A plateau update that lowers a synapse clears both marks.
  - **Everything else** keeps the base 6-day decay.
  - **Sources:**
    - Consolidated share 25 to 57% (F1410, F1412, F1423); 0.30 is the central value.
    - Consolidated tau 42 to 127 d to a floor of 10 to 24% (F1423, F1424); 42 d and 0.20 are used.
    - Unconsolidated in vivo tau 0.7 to 1.0 d (F1422).
    - The capture window is about 2 h (F1408), so no capture across days with one exposure a day.
  - The mapping is MINE.
- **Arms:**
  - **s3:** set 3 only consolidated; set 4 keeps the IL 6-day restore.
  - **s34:** set 3 + set 4. Each IL iLTD step that lowers a set-4 synapse draws capture the same way. MODEL-ASSUMPTION: no source was found for consolidation of inhibitory plasticity.
  - Each arm runs on base i (normalisation on) and base ii (off), g66 and g1, seeds 115 to 118, world 1001, 5 lived days, CA3i intact. **2 x 2 x 2 x 4 = 32 jobs.**
- **Probes and rules:** as CX (upper and steady cues, CP2 rule; PC1 partial 50% and 75%; RR ratio rule; P7 and the peak 1-s rule). Reported: own-core W, captured and fast shares, set-4 onto core cells.
- **Added gates (owner 2026-11-04; thresholds proposed by Claude, to be confirmed by the owner before launch):**
  - **G1, off-place readout:** CA1r(G) median over non-memory places (Hz) at most 1.25 x the same seed and memory in IL (same base).
  - **G2, off-place core:** the core's median rate at non-memory places under the full cue (PC1 f = 0) at most 1.25 x the same seed and memory in IL (same base).
  - **G3, drift:** network-wide daily CA3 mean day 5 / day 2 at most 1.15, and daily CA1r mean day 5 / day 2 at most 1.25.
  - A completion counts as clean only if the memory also passes G1 and G2. Ratio-rule results are reported as before.
  - For reference, CX ii scored with `a0/tc_eval.py` against IL ii: G1 1.8 to 3.5 x and G2 2.0 to 2.7 x on all 8 memories (bite included, although bite passed the ratio rule); CA3 day 5 / day 2 1.22 to 1.33, CA1r 1.82 to 2.11 (G3 fails on all 4 seeds). Base i gates use IL base i, base ii gates IL base ii (both on file, `results/il_cloud/full/il`).
- **Pre-build (DERIVED, rough):**
  - **Own-core W on day 5, base ii, about 0.45 to 0.55.**
    - Potentiated share about 0.75 (CX), with 1.3 events per synapse, so the captured share is about 0.75 x (1 - 0.7^1.3), about 0.28. Captured synapses stay at about 0.95 to 0.99.
    - Fast synapses potentiated on day 4 are at about 0.53 on day 5 (e^-1); older ones are near 0.25.
    - Mean about 0.28 x 0.97 + 0.12 x 0.53 + 0.60 x 0.26, about 0.49, near XD's as-is 0.55 and far below CX ii's 0.81.
    - Base i lower (normalisation): about 0.40 to 0.50.
  - **Set 4 onto core cells (s34):** median about 0.93 to 0.97 (fast restore tau 1 d), p5 about 0.68 (captured). s3: IL-like, 0.76 to 0.78.
  - **Expected:** upper-cue rises near IL's (+0.1 to +0.6 in base ii), so no clean completion is expected. Off-place core rate and drift should fall back toward IL.
- **Predictions on record (owner sheet, Claude):**

| Prediction | P |
|---|---|
| Base ii upper cue at least 4 of 8 (either arm) | 0.2 |
| Base i upper cue at least 4 of 8 (either arm) | 0.05 |
| Base ii off-place core rate lower than CX ii | 0.75 |
| Partial 50% at least 4 of 8 anywhere | 0.05 |
| No runaway, both bases | 0.75 |

- **Checks before any run (800 cells, one process per run):** switch off bit-identical; captured share of raise events about 0.30; captured weights move toward the floor and fast ones toward start in one decay step; marks cleared on lowering; the D45 guard armed; probes transparent.
- **Jobs and cost (over 16 jobs, so listed for the owner before launch; cap 2 EUR per run):**
  - **cpx62 (8 at a time):** 4 rounds x about 0.85 h + about 0.2 h boot, so about 3.6 h x 0.2452 EUR/h, about 0.88 EUR.
  - **CCX43 (16 at a time):** 2 rounds x about 0.85 h + 0.2 h, so about 1.9 h x 0.5216 EUR/h, about 0.99 EUR. Only if Hetzner has raised the dedicated-core limit by launch time.
- **TC build checks PASS (2026-11-04, `results/tc/checks_800.json`, 890 s, 5 processes, world 1001, 2 lived days; version be299a60, unchanged):**
  - TC off: two runs bit-identical.
  - s34 (base ii): captured share 0.238 (50 of 210 raise draws), within 3 binomial SD of 0.30 (SD 0.032). 508 captured and 1,129 fast marks; set-3 marks only onto plateau cells; 1,436 set-4 marks, all onto iLTD cells.
  - One 1-day decay step: fast weights follow the 1-day formula exactly; captured weights move at most the 42-day step toward the floor.
  - Set-4 minimum 0.503; the D45 guard is still armed; the XD and PC1 probes leave the rates unchanged.
  - s3 (base i): set 4 has no TC marks.
  - 800-cell preview of day-2 own-core W: s34 base ii 0.63 to 0.65; s3 base i 0.53 to 0.58.
- **Wave ready, not launched:** `a0/tc_cloud.sh` (TC_PAR 8 on cpx62; 16 on CCX43), `neura-cloud/run_tc.sh`, evaluation `a0/tc_eval.py` (gates tested on CX ii against IL ii).
  - **Waits on:** the owner's go for 32 jobs (cpx62 about 3.6 h, about 0.88 EUR, cap 2 EUR), and the owner's confirmation of the G1 to G3 thresholds.
  - **CCX43 not usable yet:** the Hetzner dedicated-core limit is still under 16, and the 640 GB base snapshot does not fit its disk.
- **CELLREC result (2026-11-04, `audits/2026-11-04_cellrec_result.md`; one seed, CX ii g66, PC, 1 h 50 min, 0 EUR):**
  - **Identity:** against the server run, all spike rates, PC1 rows and CX marks are identical. Only the day-5 minimum weight differs, by about 4e-16 (floating point between machines).
  - **Mechanism confirmed:** unmarked own-core pairs had presynaptic spikes within 2 s of the post cell's plateau of median 0 (p90 3), against median 64 to 65 for marked pairs. This is the activity threshold, not plateau timing.
  - **Partly the same cells:** core cells silent under the 50% cue (36 of 219 bite, 46 of 358 danger) have about 1.5 to 2 x more unmarked incoming and outgoing pairs (0.35 to 0.42 against 0.19 to 0.23). Spearman of spikes at 50% with marked share is 0.29 (bite) and 0.52 (danger), and 0.52 to 0.57 under the full cue: these are weakly place-driven cells.
  - **Danger core:** fires as much at the 50% cue as at the full cue (2.73 against 2.66). This is recurrent self-excitation, not cue-driven completion.
- **TC launch incident (2026-11-04 21:16): a false stall kill at the round-3 boundary; fixed; g1 arms rerun.**
  - **What happened:** the progress-aware limit (`neura-cloud/jobkit_progress.py`) judged all 8 round-3 jobs stalled 0 to 2 min after they started, and killed the test processes (exit 125).
  - **Cause:** it measured progress as the summed CPU time of the live test processes. When a round's 8 jobs ended (about 47 min CPU each), the sum fell below its old peak, and the new jobs (near 0) did not pass it within the 10-min floor. Their first unit took 12.7 min, so the rule called them stalled. The 2-round waves (IL, CX) escaped only because their first units came in under 10 min.
  - **Fix:** progress is now counted per process (pid:seconds from ps); any live process gaining over 1 s, or a new process, counts. Unit test (replay of this case): old rule killed at minute 60, new rule no kill; a real flat-CPU stall still kills at minute 61; normal progress never kills. Backups: `jobkit.sh.bak_20261104`, `jobkit_progress.py.bak_20261104`.
  - **State:** all 16 g66 jobs (arms a to d) finished with rc 0 and are home (`results/tc_cloud/full/tc`). The 8 g1 jobs of round 3 were killed (rc 143) and the other 8 had not started.
  - **Rerun:** the 16 g1 jobs (arms e to h) on neura-1 with the same commit (700612e, pinned; byte-identical code), `neura-cloud/run_tc2.sh`, results to `results/tc_cloud2`. Cap 1.5 EUR, so the run total stays under 2 EUR (first part about 0.50 EUR).
  - **Merge:** g66 only from the first part, g1 only from the rerun; stopped jobs left no result files.
- **TC g1 rerun, OOM (2026-11-04 22:17):**
  - The server's out-of-memory killer took job f s115 (rc 137, anon RSS 4.2 GB) in day 5. TC jobs peak at about 4.2 to 4.6 GB, so 8 at a time can exceed the cpx62's 30 GB.
  - The other 7 round-1 jobs finished with rc 0. Round 2 (arms g, h) is left running.
  - Any job without results will be rerun afterwards at TC_PAR 4 (about 18 GB) with an explicit job list (`a0/tc_cloud.sh` TC_JOBS, added now). The code is identical to 700612e apart from the launcher script.
  - **Rule for future TC-size waves on a cpx62:** at most 6 at a time.
- **TC result (2026-11-05, `audits/2026-11-05_tc_result.md`):** 32 of 32 jobs across three launches (tc, tc2, tc3), merged with the owner's checks PASS. 4.60 h, 1.12 EUR in total (cap 2 EUR); no servers left.
  - **Completion:** none. Upper cue 0 of 8 in every arm (best +0.30); steady and partial 0 of 8.
  - **Specificity restored:** G1 and G2 pass 8 of 8 in all four arms (off-place readout 0.48 to 1.14 x IL; off-place core 0.60 to 0.97 x IL; median 0.22 to 0.32 Hz, against CX ii 0.93). G3 holds 4 of 4 seeds except ii s34 (2 of 4).
  - **Recall:** RR 6 to 8 of 8; false recall 9.1 to 14.6%.
  - **Weights:** own-core W 0.48 to 0.52; captured share 0.29 to 0.31.
  - **Pre-build:** W IN, captured share IN, set-4 s34 slightly OUT low.
  - **Predictions:** ii upper did not happen; i upper did not happen; ii off-place core below CX ii MATCHED; partial did not happen; no runaway MATCHED.
  - **Reading:** the trade-off is measured from both sides. Keeping all changes completes but loses specificity (CX); keeping about 30% keeps specificity but W of about 0.5 is too low to complete (TC).
  - **Options for the owner (not declared):** (a) the dendritic step, which needs clustered plasticity; (b) salience-dependent capture (literature first); (c) a capture-share sweep 0.25 to 0.57 on base i.
- **Owner decision on TC (2026-11-05): option (a), the dendritic step, design first, no run.**
- **Option (c) CLOSED (paper check, `audits/2026-11-05_dendritic_design_proposal.md` section 0):** at capture share 0.57 (top of the literature range), own-core W is about 0.63 to 0.66. The formula gives 0.489 at p 0.30 (TC measured 0.51 to 0.52) and 0.812 at p 1.0 (CX 0.80 to 0.83). This is clearly below the about 0.8 that completion needed.
- **Option (b) literature done (`audits/2026-11-05_salience_capture_literature.md`, F1458 to F1487):** capture multiplier about x 2 (1.5 to 3), so p about 0.60, which gives W of about 0.65 by the same formula. Salience alone would not complete; it is a selector only.
- **Dendritic design proposal (not declared; `audits/2026-11-05_dendritic_design_proposal.md`; branch literature `audits/2026-11-05_branch_capture_literature.md`, F1488 to F1517):**
  - **Proposed form:** B_rec 20 (Kastellakis) and 64 (anatomy: 62 to 83 recurrent terminal branches); theta_b 10 w_start units in 5 ms (F1440, F1443); branch-local capture.
  - **Paper result:** capture changes weights, not placement. No model clusters by capture alone, and CA3 clustering data were NOT FOUND. Random placement puts 2.9 to 4.0 (B 20) or 2.1 to 2.5 (B 64) own-core contacts on the fullest branch.
  - **Consequence:** at best the B 20 upper (burst) cue reaches threshold; the 50% partial cue gives half of that (under threshold), and the steady cue gives no coincidence.
  - **Specificity predicted to hold** (off-place core about 0.3 Hz).
  - **Cost if built:** 16 jobs, at most 6 per cpx62, about 3.0 to 3.5 h, about 0.74 to 0.86 EUR.
  - **Recommendation for the owner:** (i) build as a declared test, (ii) structural-plasticity literature first (rewiring rule), or (iii) revisit the target.
- **OWNER RULE (2026-11-05): search for working examples first** (who made it work, with what settings; compare in a table; at least 3 examples; list the searches). Research agents run on Sonnet (owner).
- **Working-examples review (2026-11-05, `audits/2026-11-05_working_examples_design_note.md`; F1518 to F1569):**
  - **Citation:** the DOI given is Kopsick et al. 2024 (not Sammons).
  - **Examples compared:** 8 (Kopsick, Luboeinski, Bush, de Almeida, Zenke, Aguiar thesis, Chua and Tan, Hummos).
  - **Shared settings:** the cue is 50% of the memory's cells fired synchronously within 1 to 20 ms; within-memory weights are about 22 to 70 x the start, built over 15 to 95 presentations; feedback inhibition sits in a working window; memory size is 150 to 400 cells (ours 219 to 358 fits).
  - **Differences:**
    - No example completes from a reduced asynchronous EC input (our PC1 target).
    - Their pass criteria are much looser than ours.
    - None tests days.
  - **Ranked candidates:**
    1. score with the literature's criteria (0 EUR, PC);
    2. owner names the target;
    3. a larger, repeated within-memory potentiation with TC (about 0.75 EUR);
    4. an inhibition window (about 0.75 EUR, or a 0.25 EUR pilot);
    5. repeats via replay (literature first);
    6. volley drive for PC1;
    7. dendrites (deferred).
- **Resource ledger (owner 2026-11-06, `a0/resource_ledger.py`, results/resource_ledger.json and .txt; baseline `a0/resource_ledger_baseline.json`):** harness only. Per region and connection set: cells, synapses, in-degree, p, bytes, live and research MB, scaling rule; speed from finished runs; projection with every planned region (MEASURED and ROADMAP and ESTIMATE rows kept apart). Re-run at every stage and region added; changes recorded here. `a0/preflight_smoke.sh` now runs `--check` on the clean export and prints LEDGER CHANGED above 5%.
  - **First ledger:** 10,735,163 synapses, 23,912 cells; 46 live + 32 research bytes per synapse; arrays 1,041 MB (inventory 1,035 MB).
  - **Array totals:** the kernel-read and rule arrays are 46 B per synapse; lesion copies and report masks 32 B. The split is from reading the code, proven only when a lean mode is built.
- **Memory root cause (owner 2026-11-06, `audits/2026-11-06_memory_root_cause.md`; neura-1 4 arms 1.08 h, about 0.27 EUR, server deleted; PC proofs 0 EUR):**
  - **Cause:** `r.masks` (a0/d20.py:128) holds 6 masks over all synapses per place-and-memory pair: 1.66 GB of the 2.62 GB growth. Read only by a D20 freeze report. Allocator, numba and output object ruled out.
  - **Fix:** switch `--lean` (`a0/lean.py`, generated `a0/kernel_lean.py`, `a0/lean_gen.py`), default off, version be299a60 unchanged. Peak 4.37 -> 1.68 GB (build; running 1.43 GB), 12% faster. Bit-identical to the masks-only arm on one seed in all simulation output. Lost: D20 and D21 per-visit accounting and pkg.ramps.
  - **Fit:** 16 jobs on a cpx62 with staggered starts: 22 to 24% headroom on PC figures; Linux wave not yet run.
- **Real-time speed (owner 2026-11-06, `audits/2026-11-06_realtime_speed.md`; harness only, 0 EUR):** recall about 2.7 x slower than real time. The per-cell normal draw is about 78% (0.60 x without it, timing only); delivery 2 to 3%. Loop changes V1 to V3 give identical spikes but only about 5%. Denormals ruled out. The ledger's 37 x full-brain figure is withdrawn: time scales with updated cells (estimate 43 x on one core today). No published single-core plastic run at our size was found.
- **Ledger:** reissued with mode columns; `*_orig` reclassified live (70 + 8 bytes per synapse); baseline reset.
- **Owner decisions 2026-11-06:**
  - **Lean is the default for waves.** `a0/d47.py` job runs lean; `--study` keeps the full path (D20, D21, pkg.ramps; file tag `_study`). b1r and cellrec jobs use the study path automatically (they read the 0.25 ms raster). `a0/lean.py`, `a0/lean_gen.py`, `a0/kernel_lean.py` join VERSION_FILES and check-gen. **Version be299a60 -> bec2ba85.** Identity proof: lean2 and lean3 against the masks-only arm, same PC, seed 115, 5 days: all simulation output bit-identical (`audits/2026-11-06_memory_root_cause.md`).
  - **No separate Linux proof:** the first real 16-job wave is the proof (stagger about 60 s, memory guard, per-job RSS and speed).
- **Rank 2 tested (2026-11-06, `a0/speed_batch.py`, `results/speed_batch.json`):** same stream, batched draws, separate update pass. Bit-identical state hash and spikes, but no speedup (recall 1.94 x against 1.85 x; prediction about 1.5 x from about 2.7 x MISSED). Not adopted. The draw itself is the cost. No plateau occurred in that test, so a job-level proof would have been needed anyway.
- **Noise and Python (2026-11-06, `audits/2026-11-06_noise_and_python.md`; literature `audits/2026-11-06_cheap_normal_literature.md`, F1593 to F1617; harness only, 0 EUR):**
  - **Generators:** ziggurat on xoshiro256++ 2.33 ns against 19.3 ns, passes all statistics on 4 x 10^8 draws; a 2^20 pool fails (variance 29 SE off) and is dropped.
  - **Kernel:** recall 2.71 -> 0.96 x, idle 2.57 -> 0.88 x; 12-seed rates match (total ratio 1.005, z 0.21); ev layer 0.71, z -3.06, kept as a watch item.
  - **Python profile:** kernel 81.6%, normalisation 8.3%; my "about half in Python" was wrong. The kernel runs at 5.4 x over a lived day: plastic windows with plateaus are the next target.
  - **Bands for the paired test stated before any run** (audit section 5), with a control arm (exact generator, different noise seed). Not run; awaiting the owner.

## NZ (2026-11-06, declared by the owner before launch): paired noise test on CX base ii, and the first real 16-job wave

- **Switches built (off by default):** `--noise zig` (generated `a0/kernel_live.py`, ziggurat on xoshiro256++ seeded per kernel call from c.rng, so probes stay transparent) and `--noise-seed` (another noise stream, wiring untouched). Study waves keep the exact stream. Version d616c87c. CX at 1%: lean equals study on rates, CX marks, PC1 rows and XD probes.
- **Job list (16):** seeds 115, 116, 117, 118 x g66, g1 x (live: `--noise zig`; control: `--noise-seed 1`, exact generator), all with `--trigger d36a --s3norm-off --world 1001 --days 5 --rp --iltd --cx --pc1`. Reference: stored CX ii (`results/cx_cloud/full/cx`), same seeds, exact stream, shown equal to lean at 1%.
- **Wave:** one cpx62, 16 at a time, 60 s stagger, memory guard 2,000 MB, per-job RSS and speed (`a0/nz_cloud.sh`, `a0/wave_lib.sh`, `neura-cloud/run_nz.sh`). Hetzner list empty before and after. About 1.2 h, about 0.3 EUR, cap 2 EUR.
- **Bands (constants in `a0/nz_eval.py`, committed before launch; live and control each against exact):**

| Measure | Band |
|---|---|
| Upper rise, each of 8 memories | within 0.25 or 25% of exact, whichever is larger |
| Upper rise, mean | within 0.10 and 10% |
| Upper passes | within 2 of exact (5 of 8) |
| Steady rise, mean | within 0.08 |
| g1 upper | at most 0.20 in every memory |
| Full-cue RR | within 1 of exact (5 of 8) |
| False recall | within 3 points |
| G1, G2 ratios vs IL, mean over 8 | within 15% of exact |
| Leak verdict | at least 7 of 8 still over 1.25 x on each of G1, G2 |
| CA3, CA3i, CA1r daily means | within 7% per seed and day; within 4% averaged over seeds |
| Drift, per seed | CA3 day 5 / day 2 within 0.08; CA1r within 0.20 |
| Own-core W, mean | within 0.02 |
| **EV test (named):** job spike totals over all 8 g66 and g1 pairs | ratio 0.90 to 1.10 and exact two-sided sign-flip permutation p at least 0.05 |
| **EV test:** spikes in day-5 guard reads | ratio 0.80 to 1.25 and sign-flip p at least 0.05 |

- **Rule:** if the control breaks a band, it is reported and not widened. Live is accepted only if it stays inside every band the control stays inside. An EV failure in live is a failure for readout use.
- **Sign-flip test (not z scores):** counts are bursty, so a Poisson test would be overconfident; with 8 pairs the smallest possible p is 2/256 = 0.0078.
- **Noise stream check PASS before launch (`a0/noise_check.py`):** per-cell mean, variance and lags 1 to 10 spread 0.95 to 1.03, none beyond 3.9; pair correlation 1.016 x expected; periodogram peak 1.35 x median.
- **Known risk, recorded before launch (`a0/zig_debug.py`, 6 seeds):** in 3 ms slices the exact kernel's own rates rise against one long read (CA1 +22%, ECi +51%), while zig moves about -8%. One long read, sleep noise and event drive agree. The 1% smoke, with wake at 2.8 ms calls, is therefore not a fair comparison. Full jobs have calls averaging about 33 ms, so a smaller effect is expected. Cause unknown; not explained away. The control arm shows what chance alone does; the bands do not change.
- **NZ result (2026-11-06, `audits/2026-11-06_nz_result.md`):** 16 jobs, 1.05 h, about 0.26 EUR; Hetzner list empty before and after.
  - **Live zig accepted by the declared rule:** it fails no band the control passes. Upper passes 5 of 8 (exact 5), mean rise 1.086 (1.109), RR 5, false recall 3.7%, G1 2.66 (2.67), G2 2.29 (2.30), W 0.817 (0.818). EV job totals ratio 0.981, p 0.66; EV reads 1.086, p 0.43: both IN.
  - **Control breaks, reported and not widened:** daily rates per seed and day (7%; control 13 of 60 out, worst 22%; live 8 of 60, worst 22%) and drift per seed. These bands were too tight for chance.
  - **Limit:** 4 seeds, one control seed, CX base ii only; not proof of equivalence. Live stays off by default.
  - **Wave:** 16 on 16 vCPU shows no meaningful slowdown (exact 2,192 s against about 2,160 s estimated). Live halves a whole job (1,131 s). Peak summed RSS 23.97 GB, 22% headroom, job running peak 1.64 GB max on Linux (1.43 GB on the PC), build 1.78 GB. 16 is the safe count on a cpx62.
- **Owner decision 2026-11-07, live noise:** accepted. Off by default, a per-wave choice. Screening waves may use it. Anything declared a result, and any pass or fail near a gate line, is confirmed on the exact stream. NZ limits: 4 seeds, one case (CX base ii), one control seed.
- **Noise-only spread (2026-11-07, `audits/2026-11-07_noise_spread.md`, no run, thresholds unchanged):**
  - **SD per run, CX ii:** upper rise 0.07, G1 0.12, G2 0.20, RR ratio 0.22, false recall 1.9 points, G3 CA3 0.18, G3 CA1r 0.11. About 8 degrees of freedom, one state.
  - **Verdicts:** CX ii drift and leak are real (CA1r 5 to 8 SD, G1 and G2 at least 4 SD). TC ii s34's two G3 fails are within noise; the claim that s34 costs drift in base ii is **withdrawn**. IL ii and IL i G3 fails are within noise. CX ii upper 5 of 8 is 3 to 7 of 8 by noise.
  - **Proposed G3 (not adopted):** slope over 5 days on CA1r (at most 0.075) and CA3i (at most 0.05), mean over seeds, CA3 reported only. It was picked after seeing these runs, so it needs confirming on new data.
- **Ledger refreshed 2026-11-07:** live-noise speeds (recall 0.96 x, whole job 2.06 x); full-brain figures marked ESTIMATE; 43 x withdrawn.
- **Owner decisions 2026-11-07 (standing, `a0/gates.py`):**
  - **G3 is PROVISIONAL:** slope over lived days, CA1r at most 0.075 per day and CA3i at most 0.05 per day, on the mean over seeds; CA3 reported only. In the next two waves the old G3 is reported beside it. The new rule is judged only on those runs, not on the runs it was fitted to.
  - **Error bars:** every results table states the noise SD beside each measure, and every "N of 8" states its noise range.
  - **WITHDRAWN: "set-4 consolidation costs drift in base ii"** (TC result, 2026-11-05). TC ii s34's two G3 fails are within noise.
  - **Near-line rule:** an arm whose verdict is within 2 SD of a gate line gets 2 extra exact-stream noise seeds before it is declared; each wave plan states the extra job count and cost. 2 extra noise seeds x 4 seeds x g66 and g1 = 16 jobs per near-line arm, about 1 h, about 0.26 EUR on one cpx62.
- **Target cue test (2026-11-07, `audits/2026-11-07_target_cue.md`; PC, 0 EUR, seed 115, 4 jobs, exact stream):** per-cell scores at 30, 50, 70% of the core cued together.
  - **CX ii g66:** uncued core recruited 0.47, 0.47, 0.58; non-core cells firing 109, 124, 135; precision 0.63 to 0.66; Kopsick accuracy +15.7, -7.9, -49.2 (subset spread only).
  - **TC i g66:** recruited 0.05 to 0.08, precision 0.95 to 0.97, accuracy +4.5, +0.3, +0.4. g1 arms: recruited 0.00 to 0.05.
  - **Group-mean proxy (CX ii 69%, TC i 7 to 9%) WITHDRAWN:** it assumed non-core cells stay silent.
  - Recruitment does not rise with cue size in this range. Noise range not available from one seed and one stream.
- **Item 4 of the owner's R34 order (2026-11-07; CELLREC, seed 115, CX ii, PC1 50% cue, not the cells-cued form):** strengthened own-core inputs: silent cells 6.9 (bite) and 10.6 (danger), firing cells 10.3 and 17.0. Firing rises with dose: bite 0.45, 0.77, 0.92, 1.0 for 0 to 4, 5 to 9, 10 to 14, 15 to 19; danger 0.52, 0.79, 0.97, 0.98 from 5 to 9 up. Rank correlation 0.39 and 0.56. 33% and 57% of silent cells are also silent at the full cue, so strengthened inputs are part of the limit, not all of it.

## R34 (2026-11-07, declared by the owner before launch): rank 3 with rank 4, screen on live noise

- **Model switch:** `--cap` (`q6b_cap`, default 4): Li's W = 1 means cap x w_start. Default reproduces the stored TC run at 1% (rates, TC, PC1). Version e8551193. `--noise zig` for screening; a0/cue30.py now repeats every cue at CA3 -> CA3i drive x 1.0, 0.75, 0.5 during the probe only, on the same trained state, and bins uncued cells by strengthened inputs from the cue.
- **Job list (16, all TC s3, base i, live noise, cue30, seeds as shown, world 1001, 5 lived days):** cap 8 g66 115 to 118 (4); cap 16 g66 115 to 118 (4); cap 8 g1 115, 116 (2); cap 16 g1 115, 116 (2); cap 4 g66 115, 116 with noise seed 1 (2) and noise seed 2 (2). The last 4 give the baseline and the noise SD of recruited, precision and false cells (about 4 pairs of memories, so rough).
- **Pass (50% cue):** mean uncued core recruited at least 0.5 AND mean precision at least 0.9 over 8 memories, with g1 quiet (mean recruited at most 0.10, mean false cells at most 20). 30% and 70% reported. Accuracy reported, not gated.
- **Clean:** pass, plus G1 and G2 (8 of 8 at most 1.25 x IL base i, at full drive, since guard probes do not use the probe-time drive) and provisional G3 slope, with the old G3 beside it. G3 rule is judged on this wave as new data.
- **Near-line:** an arm within 2 SD of a line (SD from the baseline repeats) gets confirmation on the exact stream: 2 extra noise seeds x 4 seeds x g66 and g1 = 16 jobs per cap, about 1 h, about 0.26 EUR. Live-noise passes are screening only and are not declared without this.
- **Wave:** 60 s stagger, guard 2,000 MB, one cpx62. Estimate from NZ: live job 1,131 s + 40 probes, about 25 min; + 15 min stagger and boot + 5 min teardown, about 0.75 h x 0.2452 EUR/h = about 0.18 EUR. Cap 2 EUR.
- **Pre-build (DERIVED):** base i keeps the sum normalisation. With about 50 of 456 inputs potentiated, k (406 + 50 c) = 456 gives potentiated weights of 3.0, 4.2, 5.5 x w_start at caps 4, 8, 16 and pulls other inputs to 0.75, 0.53, 0.34 x. So a cap of 16 does not mean 16 x. A 2-day PC check at cap 16 measured mean own-core 5.6 x (p95 12 x), recruited 0.74, precision 0.46. Core sizes there are 121 and 212 (day 2), so these are not day-5 values.
- **R34 changes before launch (owner 2026-11-07):** the 4 repeat jobs move to cap 16 (g66, seeds 115 and 116, noise seeds 1 and 2), so the noise SD sits near the pass lines; the cap 4 comparator is the TC i run on file (seed 115, exact, full drive). Probe drive adds x 1.5, so x 1.5, 1.0, 0.75, 0.5. Job count stays 16. Lines accepted as declared.
- **Owner predictions on record (R34):** cap 16 full-drive recruited at least 0.5, P 0.65; cap 8, P 0.35; cap 16 precision at least 0.9, P 0.05; any arm passes both, P 0.10; x 0.5 lowers precision at cap 16, P 0.80; g1 quiet everywhere, P 0.70; no runaway, P 0.60.

- **R34 result (2026-11-07, `audits/2026-11-07_r34_result.md`):** no arm passes; 0 of 8 at every cap and drive. Best near recruited 0.5: cap 8 x 0.75, recruited 0.513, precision 0.620, false cells 140 (23 allowed). Cap 16 is worse at the same recruitment. Cap 8 G1 1.65 x, G2 1.45 x, G3 slope IN, old G3 1 of 4 seeds. Cap 16 G1 7.37 x, G2 5.59 x, G3 OUT, runaway 2 of 8, the other 6 drift. g1 loud in 3 of 8 arms. Owner predictions: cap 16 recruited MATCHED; x 0.5 lowers precision MATCHED; g1 quiet everywhere MISSED; no runaway MISSED; the other three did not happen.
- **R34 deviation from the near-line rule:** exact-stream confirmation (16 jobs, about 0.26 EUR) not run. NEAR flags on cap 8 x 1.5 and x 0.75 cannot change the verdict: each misses the other line by more than 50 SE, and cap 8 fails G1 and G2. R34 numbers stay screening numbers.

## FC (2026-11-07, declared by the owner before launch): false-cell check, cap 8, seed 115, x 0.75

- **Run:** the R34 arm a job (cap 8, g66, seed 115, TC s3, base i, live noise, cue30) on the PC, 0 EUR, with a read-only hook (`a0/fcheck.py`, `HOOK` in `a0/cue30.py`, None in every wave). The owner's g1 comparison needs per-cell data the R34 g1 job did not keep, so the same job also runs at g1: 2 jobs, not 1. The owner accepted the R34 deviation (no exact-stream confirmation).
- **Recorded for all 8,000 CA3 cells at the 50% cue, x 0.75 and x 1.0:** dose, weighted input from the cued cells, set-4 input (weight and received), EC drive per place, v_rest, theta, lifetime rate, no-cue spikes, core and ensemble membership.
- **Identity check:** the 48 cue30 rows must equal the R34 rows of the same arm. If they differ, the differences are reported and the job counts as a new noise draw, not a replay.
- **Decision rule, fixed before the run:** take the dose threshold (then the weighted-input threshold) that lets through 50% of the uncued core, and count non-core cells at or over it. Over 23 on the better of the two: the pattern from the cued cells cannot meet the target by itself, so the fix must be on which synapses are strong. At most 23: the pattern is specific enough, and something else admits false cells. One seed: a direction, never a result. Report before any model change.

- **FC result (2026-11-07, `audits/2026-11-07_fc_false_cells.md`):** identity PASS (48 of 48 rows, both jobs). Rule: 132 non-core cells over the threshold against 23 allowed (5.7 x), so the pattern from the cued cells cannot meet the target; the fix must be on which synapses are strong. 636 of 636 false cells are core cells of another memory or place; none in no core; none fire with no cue. Set 4 and input measures do not separate false from true. 91% of g1 false cells are also g66 false cells. One seed: a direction, not a result. No model change. Post-hoc tables in `a0/fcheck_post.py`.
- **False-recruitment literature (`audits/2026-11-07_false_recruitment_literature.md`):** 0 models with a false-cell count at 1,000 cells or more; 3 tiny models with a zero criterion; 5 indirect. Correction to its table: theta is 0 in these runs, so "excitability homeostasis" does not apply to our row.

## FO (2026-11-07, declared by the owner before launch): origin of the strong inputs onto false cells

- **Run:** the FC g66 job on the PC, 0 EUR, with a read-only log of every set-3 raise and its visit (`a0/fcheck2.py`). Must reproduce the 48 cue30 rows and FC's spikes.
- **Classes for each strong synapse from a cued cell, in this order:** (1) bridge: the cued cell is in another core; (2) another plateau: not a bridge, and its raises came in visits without the cued memory at its place; (3) other sources: the rest, including raises in the cued memory's own visits and strong synapses with no raise logged. The full table of pre type by raise type is reported beside this.
- **Two scores, strict stays the gate:** association-adjusted false cells drop cells in cores of the same memory at another place, or of a memory in one visit with the cued one. Per-cell data exists for seed 115 only.
- **Tiny-model numbers:** an Opus step checks them (`audits/2026-11-07_tiny_models_check.md`) before any design uses them.

- **FO result (2026-11-07, `audits/2026-11-07_fo_origin.md`):** identity PASS. False cells: bridge 53.4%, another plateau 36.1%, other 10.5%; true fired: 45.4%, 8.3%, 46.3%. Raised in other visits: false 82.0%, true 14.6%. Strict gate OUT: recruited 0.477, precision 0.585, false 159. Adjusted precision 0.720, false 79, 24 allowed, OUT. Tiny-model check: 10 facts corrected, no counted zero with shared cells.

- **FO2 (owner 2026-11-07, before launch):** FO repeated on seed 116, same setup, g66 only, in one job that keeps its own per-cell data (`a0/fcheck2.py ... 116`). Direction holds if, on seed 116, the raised-in-other-visits share is at least 3 x higher on false cells than on true fired cells, and the bridge share differs by less than that gap. Fixed before the run.

- **FO2 result (2026-11-07):** direction HOLDS on seed 116: raised in other visits 79.5% false, 10.6% true (7.5 x, line 3 x). Bridge 45.7 vs 37.8. Strict x 0.75 recruited 0.506, precision 0.623 OUT; adjusted 0.798 OUT.
- **Plateau gate design on paper (`audits/2026-11-07_plateau_gate_design.md`):** no model change, awaiting owner approval. Paper estimate, member gate: recruited 0.40 to 0.41, precision 0.88, false 30 to 31.

## MG and S1 (2026-11-07, declared by the owner's order before launch)

- **Keep (speed fix 2, `a0/keep.py`):** every job now saves near-plateau traces, raises, per-visit spikes, per-cell cue reads and last-day weights. Read-only; S1 rows must equal R34 as proof. Costs about 13 MB per job.
- **S1 (step 1):** cap 8, seeds 115 and 116, PC, 0 EUR, read-only. **Separation measure, fixed before the run:** AUC of the near-plateau trace peak for member against non-member presynaptic cells, over all synapses at or above the 0.25 trace, per seed, members as defined in `a0/mg.py`. **Clear separation: AUC at least 0.80 on both seeds.** The same estimate as `a0/fo_whatif.py` is reported at several trace thresholds.
- **MG (step 2, `a0/mg.py`, `a0/mg_cloud.sh`):** member gate, a DIAGNOSTIC tagged MODEL-ASSUMPTION, off by default, bit-identical when off (proven by S1). Cap 8 and 16, TC s3, base i, live noise, cue30: 4 g66 + 2 g1 per cap, 12 jobs, about 0.19 EUR. Lines as R34.
- **Pre-agreed branch (owner):** if S1 separates AND MG reaches recruited >= 0.4 and precision >= 0.85 on any arm, the burst gate is written on paper and run as a diagnostic wave, within 2 EUR per run. If S1 shows no separation, or MG misses strict by far, stop and report. "By far" fixed now: no arm reaches recruited >= 0.4 with precision >= 0.75. No other model change without the owner.
- **Li-style depotentiation across visits:** estimated from the S1 logs, paper only. On a plateau of a post cell, a strong input whose pre was active in the neighbouring visit (at least 3 spikes), and is not itself near that plateau, goes to W = 0.
- **Predictions on record (mine):** S1 separates on both seeds, P 0.35. Any MG arm meets recruited >= 0.4 and precision >= 0.85, P 0.45. Any arm passes strict, P 0.2. G1 and G2 pass at cap 8, P 0.7. Cap 16 no runaway, P 0.6. Estimated and real recruited differ by more than 0.1 (cap 8, x 0.75), P 0.5. Depotentiation estimate at x 0.75 gives false cells below half of today with recruited at least 0.4, P 0.3.

- **MG launch note (2026-11-07):** the 1-day full-scale test passed after a scope bug fix: 1,019 raises, all from members, 0 from non-members, equal to TC's count. The owner's 20 s stagger test runs on this wave (12 jobs, 60 to 20 s, guard 2,000 MB); stagger cannot change results, since jobs are independent processes.

- **S1 and MG result (2026-11-07, `audits/2026-11-07_mg_result.md`):** S1 AUC 0.828 and 0.835, IN; identity 48 of 48 on both seeds. MG: 0 of 8 strict on any arm. Closest: cap 16 x 1.0 recruited 0.438, precision 0.836; cap 8 x 0.75 0.367, 0.886. Association-adjusted cap 16 x 0.75: 0.586, 0.950. Cap 8 passes G1, G2, G3; cap 16 fails G1 1.59 x, G2 1.55 x. No runaway at either cap. **Branches:** near not met and "by far" not met, so neither fired: stopped, burst gate not started. Depotentiation across visits: 6% of strong inputs, false 150 and 134, paper only.

- **Saved trained state (2026-11-07, `a0/ckpt.py`):** exact-resume check PASS, same machine, seed 115, cap 8, day 1 to 2, every keep array, rows and rates equal. Harness only, off unless an environment variable asks. `a0/d13.py` stays untouched (frozen version); a copy of its day loop runs only when asked. The check ran on live noise, not the exact stream.

## MG12 (2026-11-07, declared by the owner before launch)

- **Member gate at cap 12, diagnostic.** Lines, adjusted gate, jobs, branch and predictions: header of `audits/2026-11-07_mg12_result.md`, committed before launch. Evaluation: `a0/mg12_eval.py`. Adjusted is a separate gate, not a replacement for strict.
- **Resume timing:** one PC job saves day-5 state, then a resumed job reruns the recall tests; wall time against the full job, rows and keep arrays compared.

- **MG12 result (2026-11-07):** no arm passes strict or adjusted. Adjusted cap 12 x 0.75: recruited 0.537 and 0.552, precision 0.980 and 0.978, g1 quiet, G1 8 of 8, G3 IN, G2 5 of 8 OUT (danger 1.10 to 1.89 x over 8 draws). Exact confirmation not run: it follows a pass only. Resume from day 5: 305 s against 1,936 s, equal. 16 jobs at 20 s: lowest free 8,044 MB. Server STATUS "26 of 32" was a file-count glob error (seeds 120 to 122), fixed.

## G2 split and burst-gate paper (2026-11-07, owner, 0 EUR, saved files only)

- **Predictions before the analysis:** the visit-count proxy reproduces danger above bite in off-place core firing, P 0.7. More than half of danger's off-place excess sits in core cells that are also in another memory's core, P 0.5. Danger's per-cell excess is larger than bite's within the same cell group, P 0.6. The burst gate at cap 12 estimates below the member gate on both recruited and precision, P 0.8.
- **G2 split result (`audits/2026-11-07_g2_split_and_burst_design.md`):** danger's off-place excess is 65% in core cells shared with danger's own cores at other places (29% of the core); per cell 3.95 Hz vs bite 1.21; grows 74% from cap 8 to 12. Memory, core size and number of places cannot be separated with two memories. Burst gate at cap 12 on paper: x 0.75 recruited 0.37, precision 0.77 (T 1.5), below the member gate. No run, no model change.

## S12 and membership search (2026-11-07, owner, 0 EUR)

- **S12:** one read-only job, no gate, cap 12, seed 115, PC, keep on. Burst estimates at thresholds 1.0 and 1.5 from its own logs with the `a0/fo_whatif.py` method, against the paper scaling.
- **Predictions before the run:** ungated cap 12 x 0.75 recruited at least 0.5, P 0.6. Its strict precision at most 0.6, P 0.7. Member against non-member AUC at least 0.80, P 0.7. Burst T 1.5 recruited from S12 logs within 0.05 of the paper estimate (0.37 at x 0.75), P 0.4. The search finds at least 3 examples meeting its bar, P 0.3.
- **S12 result (`audits/2026-11-07_s12_and_membership_design.md`):** ungated cap 12 seed 115 x 0.75: recruited 0.691, strict 0.333, adjusted 0.397. AUC 0.776 (OUT, 0.80). Burst T 1.5 from S12 logs: 0.485, 0.566 (paper 0.37, 0.77). Estimate method at cap 12 overstates member recruited by 15% and false cells by 54% (seed 115). Membership design bounded only; it needs a model change and owner approval.

## S2L and B (2026-11-07, owner, 0 EUR, PC)

- Declared in the header of `audits/2026-11-07_s2l_result.md` before launch: lines, readout lines, jobs, expected range, predictions. Code: `a0/s2l.py`, Q6b `burst_thr` slot (None everywhere else), d47 flags `--s2-factor`, `--burst-thr`; keep now also saves set-2 weights.

## Memory-level gate estimate and corrections (2026-11-07, owner, saved files only)

- **Predictions before the estimate (cap 12, x 0.75, S12 logs, same method as the member gate):** the memory-level gate removes at least half of the same-visit false cells, P 0.6. Its recruited is at least 0.05 below the member gate's estimate, P 0.5. Its estimated strict precision is at least 0.85, P 0.3.
- **Memory-level gate estimate (`audits/2026-11-07_beside_ca3_design.md` addendum):** cap 12 x 0.75 seed 115 from S12 logs: recruited 0.612, false 42, strict 0.832 raw (about 0.89 calibrated), same-visit false 38.5 to 0.45. B bound corrected to 8 to 59% of non-member raises (40 to 42% have no day-1 baseline). Gastaldi's 22% and 50% cases differ in more than inhibition.
- **S2L result (`audits/2026-11-07_s2l_result.md`):** identity 48 of 48. Factor 1.0 x 0.75: recruited 0.423, strict 0.741, adjusted 0.909; factor 0.3: 0.402, 0.763, 0.911. Readout lines fail. Set-2 learning redistributes event drive (mean w/w0 1.00, 9% above 1.05). Burst-only lower bound running. B: danger@1 holds 59% of the ensemble; links made at place 1.

## MM (2026-11-07, declared by the owner before launch): memory-level gate

- Lines, readout lines, jobs, near-line rule and predictions in the header of `audits/2026-11-07_mm_result.md`, committed before launch. Code: `a0/mg.py` mode "memory", Q6b `gate_fn` slot (None everywhere else), d47 `--memory-gate`, `a0/mm_cloud.sh`, eval `a0/mg12_eval.py` with suffix `_mm`.

## C test (2026-11-07, owner, PC, 0 EUR)

- **Arm g66d34** (`a0/cf.py`): danger's gain 3.4 instead of 6.6 (bite, meal, sale unchanged), so danger@1 is expected to hold about 30% of its 560-cell ensemble (59% now). DERIVED: eligibility = gain x 0.144 = 0.49 against 0.95, and the hit share of eligible cells (0.62 now) kept. Danger's cores at other places shrink too, because the gain is per memory, not per place. Reference cores for cue30 and PC1 come from the arm itself (`CF.SELF_REF`); every other arm keeps g66, so nothing else changes. Member gate as in MG12, cap 12, seed 115, x 1.0 and x 0.75.
- **Predictions on record (beside-CA3 design):** danger G2 <= 1.25 x, P 0.5; danger own-other-place false cells cut by half, P 0.5. **Added now:** danger@1 ends between 20 and 40% of its ensemble, P 0.7; danger's cross-place strong-link density falls by at least half, P 0.6; danger recruited at x 0.75 falls below 0.4, P 0.5.
- Two memories cannot separate main-core share from salience gain, event and visit count: this test changes gain to change share, so the two stay tied.
- **Reconciled (owner item 1):** the member gate is visit-level at this place: tags per memory and place, union over the visit's memories, applied to the pre cell only (`a0/q6b.py` line 125, `a0/mg.py` line 33). The memory-level gate (MM) pairs the pre cell's tag with the post cell's plateau memory, as intended; the estimate in `audits/2026-11-07_beside_ca3_design.md` already used this distinction, so no re-estimate is needed.
- **C test result (`audits/2026-11-07_c_test_result.md`):** danger@1 34% of its ensemble (was 64%); danger G2 0.83 x (MG12 1.39); own-other-place false 22 to 10.5; cross-place density 0.113 to 0.046. x 0.75: recruited 0.498, strict 0.814, adjusted 0.986. One seed; gain and share tied.
- **MM checks before the wave:** 1-day full-scale gate test 1,007 of 1,007 raises from same-memory members (= TC count); identity with every switch off 48 of 48 against R34.
- **MM result, first look (`audits/2026-11-07_mm_result.md`):** x 0.75 passes strict on both seed groups (recruited 0.536 and 0.543, precision 0.928 and 0.932, g1 quiet) and adjusted with gates (G1 8 of 8, G2 8 of 8, G3 IN). Owner's MMC condition met: MMC launched. Exact-stream confirmation of the MM x 0.75 arm follows on the same server budget (owner rule). Server STATUS "26 of 32" was the old file-count glob again (fix had not applied); all 16 jobs done, 0 tracebacks; glob fixed now.
- **MMX (exact-stream confirmation of MM x 0.75, owner rule):** 12 jobs (memory-level gate, cap 12, g66 seeds 115 to 122, g1 seeds 115 to 118), exact stream, no live noise, on the server after MMC. Estimated about 1.1 h x 0.2452 EUR/h = 0.27 EUR. Declared now: it confirms if x 0.75 still passes strict on both seed groups on the exact stream.
- **MMC result, first look:** x 0.75 seeds 115 to 118 pass strict (0.511, 0.923); seeds 119 to 122 recruited 0.497, 0.003 under the line, within 2 SD (SE 0.020 / sqrt 8 = 0.007). Near-line rule: MMCX, 16 exact-stream jobs (g66d34, memory-level gate, cap 12, seeds 115 to 122 x noise seeds 1 and 2), queued after MMX; about 1.2 h x 0.2452 EUR/h = 0.29 EUR. Not declared until then. The local "full results" fetch failed after the first fetch had brought all 16 jobs home (`results/mmc12_cloud/results/mmc`, all keep files load); D: has 163 GB free.
- **MMX result:** MM x 0.75 strict CONFIRMED on the exact stream on both seed groups (0.524 / 0.930, 0.558 / 0.929), g1 quiet. Declared as a diagnostic (memory-level gate, MODEL-ASSUMPTION). Adjusted not confirmed: G2 7 of 8, the miss near the line, so MMXN (8 exact jobs, about 0.2 EUR) runs after MMCX.
- **MMCX result:** combined arm (memory-level gate + g66d34) x 0.75 passes strict and adjusted on the mean of 2 exact noise draws on both seed groups (0.515 / 0.919, 0.514 / 0.933), G1 and G2 8 of 8 on both draws, G3 IN. Declared as a diagnostic, thin margin (one group draw at 0.499); g1 quiet only from MMC live noise. 0.20 EUR. MMXN (MM G2 near-line, 8 exact jobs) started 17:15.
- **Non-oracle step 1a (owner approved step 1, PC):** read-only window log, bit-identical to S12. Narrow windows (50 to 1,000 ms) keep same-memory and other raises at about the same rate; best local rule 15% of the oracle's gain (estimate). Declared day-1 screen passed only as an artifact (few other cores on day 1); all days: no local rule passes. STOPPED as declared; 1b rule runs not started; nothing to step 2. Switches --win-ms/--win-n/--rel added, off by default.
- **MMXN result:** MM adjusted FAILS on the exact stream: G2 6 of 8 and 7 of 8 on noise seeds 1 and 2; danger seed 115 at 1.33 / 1.51 / 1.38 over three exact draws. MM strict stays confirmed. Only the combined arm (MMC) passes adjusted. 0.22 EUR; one keep file truncated in the fetch (seed 118 ns2), not needed.
- **D50 result:** combined arm g1 quiet on the exact stream (0.031 / 1.8), so its strict line stands on the exact stream. g66d50 (danger gain 5.0, memory-level gate) x 0.75 passes strict and adjusted on one exact draw (0.511 / 0.923, 0.519 / 0.931), gates 8 of 8, danger@1 259 cells (3.2%, in the band). Near-line: D50X (2 exact noise seeds) started. 0.24 EUR.
- **D50X result, reference arm declared:** g66d50 (danger gain 5.0, memory-level gate, cap 12) x 0.75 passes strict and adjusted on the mean of 2 exact draws on both seed groups (0.522 / 0.925, 0.535 / 0.933; adjusted 0.978 / 0.982), G1 and G2 8 of 8 on both draws, G3 IN, g1 quiet. Declared the reference arm (DIAGNOSTIC; the gate is an oracle, MODEL-ASSUMPTION). Model changes stop (owner 2026-11-07). Bite recruits 0.449 on seeds 115 to 118. danger@1 259 cells (3.2%), bite@4 225 (2.8%). 0.24 EUR.
- **Identity test 1a:** identity PRESENT in the event ensembles on 8 of 8 reference-arm seeds (same-visit memories share 0.0% plateau cells at the median; ensemble overlap at chance, 0.040 vs 0.036). Built in by the model (set 2 per-memory ensembles and schedule); local readability is test 1b. 0 EUR.
- **Identity test 1b (proxy):** at 50 ms and coarser no timing measure separates own-memory from same-visit other-memory pre cells (best AUC 0.51 all days, 0.563 days 2 to 5; kill line 0.6). Few-ms test needs one logger-only run (approval). 0 EUR.
- **Identity tests 2 and 3a:** slow tag killed at the line (across-visit AUC 0.596, line 0.6); post-hoc, prior-only tag inverted (0.727 reversed: false-input pre cells plateaued more recently for other memories), one seed, not declared. Random branches killed (0.498 / 0.535). 0 EUR.
- **Anti-tag (declared, seeds 116 and 117):** passes all lines and controls (primary 0.833 / 0.822, window-matched 0.826 / 0.804, label-free 0.734 / 0.736, own blocked 0.2 to 0.3%, days >= 0.748). It reads as freshness (inputs from first-time plateau cells), likely shaped by the schedule; one world only; label-free blocking of same-visit false inputs needs about 48 h, where 45% of own inputs are blocked. Proposed as a candidate rule, not built. 1b proper killed (best 0.598). 0 EUR.

## 2026-12-04 NOISE: fast noise (--noise zig) adopted for new waves (owner 4 Dec: "Yes")
- Evidence: audits/2026-12-04_speed1_report.md and audits/2026-12-04_speed2_report.md. Over the 5 Item 67e seeds the ziggurat on xoshiro256++ (a0/fast_normal.py) passes the declared equivalence lines (E5 recall/strict/G2, Q5 CA3/CA3i rates, G5 guard count) against the change caused by another exact noise stream; whole runs 2.15x faster.
- What changes: every NEW wave job adds `--noise zig`. The code default stays the exact stream, so the pre-launch flag-off bit-identity check against the 47b reference still runs on the exact path.
- New reference: comparisons are made only between runs with the same noise. The working-design (L1 + two-feature gate) zig runs for the 5 seeds are the new reference: results/speed1_cloud/results/speed1/z_* (s117, s119, s128) and results/speed2_cloud/results/speed2/z_* (s120, s127). Other arms (for example L1 without the gate, IL reference runs) must be re-run with `--noise zig` before being compared with zig runs.
- Every report states which noise its runs used. Existing results and the published record (Zenodo 10.5281/zenodo.24839824) stay on the exact noise and are not mixed with zig runs.
- Reviewer conditions (4 Dec 22:29): (1) met: second fast-noise stream guard values 8 of 8 within 1.25 (s117 0.870 / 1.115); (2) no mixing of noise types in any comparison; (3) any claim that a target bar is met is confirmed once more on the exact noise before it is reported as met.
