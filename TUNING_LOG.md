# Tuning log (world seed 1, days 1 to 38 only)

Every change made while tuning, in order, with what was measured. Test worlds 2 to 6 have not been generated.

## 2026-10-29

World design (before any circuit run):
- Encoder made of fixed counts (12 kind, 40 nearest position cells on a 20 m grid, 4 own-id, 2 x 2 neighbour-id cells)
  so overlaps follow from features predictably; the first top-k encoder gave pair overlaps 0.64 to 1.0 and 49 other
  pairs above 0.30.
- Layout on a 4 x 4 grid at 150 m; similar pairs and the graded set placed by distance search. Seed 1: pairs 0.789 to
  0.806; graded 0.935, 0.789, 0.611, 0.384 (all within 0.03 of 0.95, 0.80, 0.60, 0.40); no other pair above 0.30;
  degrees 2 to 4.
- Designed items: reserved place-event pairs, each happening exactly once (natural occurrences removed; pairs with at
  most 2 natural occurrences may be reserved). 30 one-shot (3 per held-out day), 30 per arm for tests 5, 5c, the shared
  unrehearsed set and 5b heavy, placed in turn on days 3 to 24. Heavy-arm places get 2 protected groups for their later
  events. Seed 1: later events at the item's place within 14 days, heavy mean 10.5, light (unrehearsed) mean 5.9;
  3 heavy items got no added events (reported per item).
- Shared unrehearsed control (tests 5, 5c and the light arm of 5b): see DEVIATIONS.md D1.

Circuit (4,446 cells, 803,592 synapses, 215,547 plastic):
- Defaults silent past EC (drive about 4 mV toward a 15 mV threshold). Weights raised.
- Event cells silent: external drive weight added (w_ev_in), event group to CA3 raised.
- DG 30 to 66% active: granule rest lowered (dg_rest), feedforward inhibition EC to DG basket added (p 0.20).
- Grid over w_ec_dg x w_ec_dgi x w_dgi_dg (36 settings): 19 give DG 2 to 10% active; untrained DG overlap for the
  0.81 input pair 0.64 to 0.69, CA3 overlap 0.60 to 0.71. Speed 3.2 to 3.4 simulated s per wall s on one core.

Final DG round (owner rule 1: physiology only, no separation score), tune/dg_physiology.py, output
tune/dg_physiology_out.jsonl:
- The previous grid (tune/dg_grid.py) printed DG and CA3 overlaps and I sorted its output by them; that ranking is not
  used. The final round computes no overlap.
- Rule fixed before the run (DG 2 to 10% and 0.02 to 2 Hz, CA3 5 to 30%, excitatory 0.05 to 20 Hz, interneurons 1 to
  60 Hz; pick DG active nearest 3%): no setting passed, because the CA3 and CA1 interneurons stayed under 1 Hz in all
  27 (their drive was never tuned; not a DG parameter). Applied the DG and excitatory part of the rule: 14 settings
  passed; pick w_ec_dg 4.0, w_ec_dgi 2.5, w_dgi_dg 12 (DG 2.9% active, 0.15 Hz). DG tuning stopped here.
- Interneurons (physiology, not DG): CA3 and CA1 interneurons given a resting level near threshold (int_rest) so they
  fire tonically; CA1 and CA3 excitation raised to stay inside the limits. Steps: int_rest -53 (CA1 silent), -53 with
  more CA1 drive (CA1 interneurons 0.53 Hz), -52 (CA3 4.8% active), -52 with w_ec_ca3 4.5: every layer inside the test 7
  limits (DG 2.8% / 0.15 Hz, CA3 5.5% / 0.28 Hz, CA1 9.0% / 0.41 Hz, interneurons 2.7, 11.5, 1.25 Hz). Written into
  default_params. Event cells at rest 0.01 Hz (they fire during events); test 7's daily mean for them is untested.
- Learning, forgetting and sleep constants are still the first-guess defaults; not tuned toward any test score.

Learning stability (seed 1, days 1 to 8 only; physiology and stability, no test score computed or looked at):
- Never-visited places added to the world (6, not in the graph) for test 4's trained vs novel comparison; encoder sized
  for 30 places. Physiology rechecked: unchanged within limits.
- D3 implemented as defined by the auditor (DEVIATIONS.md D3).
- 3-day run: 71% of plastic weights at w_max from day 1: physiology tuning had raised starting weights above the one
  shared w_max (event to CA3 starts at 20, EC to CA3 at 4.5). Fix: each plastic synapse bounded by 2 x its own starting
  weight (w_max_factor). After it: 0% at the ceiling, but CA3 rose 0.53, 0.71, 1.31 Hz and CA3 interneurons 25, 32,
  50 Hz over days 1 to 3 (runaway trend; sum-normalisation alone cannot stop assemblies sharpening).
- Added daily rate-based synaptic scaling of each CA3 cell's plastic inputs, target 0.5 Hz (typical CA3 pyramidal
  mean rate), exponent 0.5, limits 0.8 to 1.25: rates bounded (CA3 1.0 to 1.5 Hz) but weights at the ceiling rose to
  45% by day 8 (rarely firing cells scaled up 25% a day in a sparse code).
- Scaling down only (limits 0.8 to 1.0): 8 days stable: CA3 0.45 to 1.08 Hz, CA3 interneurons 24 to 44 Hz, CA1 0.77 to
  2.4 Hz, DG 0.09 Hz, 0% of weights at the ceiling. D3: 4.4 CA3 spikes per 25 ms slot on average, 10.5% of slots with
  none. Event cells drift up (0.9 to 4.9 Hz by day 8; limit 20 Hz): left as is, test 7 will report it.
- Speed: about 96 simulated s per lived day at 2.1x on one core, so about 40 minutes per 48-day world plus probes.
Tuning ends here.

48-day stability check (seed 1; owner: test 7 metrics only, no recall computed or looked at):
- Test 7 failed with 3 violations, all a slow fade, not a runaway: CA3 0.53 Hz on day 1 falling to 0.06 Hz by day 48
  (below 0.05 Hz on days 44 and 45); CA3 active per place cue 0.9% (limit 5 to 30%). CA3 interneurons 25 to 9.7 Hz,
  CA1 1.07 to 0.13 Hz. Event cells within limits (peak about 3.3 Hz, 2.0 Hz on day 48); DG steady 0.09 Hz; 0% of
  weights at the ceiling. D3: 2.4 CA3 spikes per 25 ms slot, 34% of slots silent. Peak RAM 327 MB; 6,542 simulated s
  in 3,894 s wall (1.68x), about 65 minutes per 48-day world.
- Cause: the per-cell down-only scaling also lowered each cell's sum-normalisation target, so it could only ratchet
  down. Event cells needed no scaling.
- Fix: CA3 population rate homeostasis, one factor per day for all CA3 plastic inputs, (0.5 Hz / CA3 mean rate)^0.5,
  limits 0.8 to 1.25, targets follow. Seed 1 rerun for stability.

Rerun with CA3 population homeostasis (seed 1, 48 days, test 7 only): daily rates stable (CA3 0.37 to 0.67 Hz, CA3
interneurons 20 to 30 Hz, CA1 0.72 to 1.35 Hz, event cells 1.0 to 3.9 Hz, DG 0.09 Hz, 0% of weights at the ceiling).
One violation: CA3 active per place cue 1.4% (limit 5 to 30%). Likely cause: the set point was the whole day's CA3
rate, which includes 20 s of noisy sleep activity, so waking place cues drive too few CA3 cells. Fix: the homeostasis
measures CA3 over the day's awake visit windows only (same 0.5 Hz target). Seed 1 rerun for stability. (This run took
6,972 s wall at 0.91x: the PC was short of memory while it ran; peak RAM 277 MB.)

Rerun with awake-visit homeostasis (seed 1, 48 days, test 7 only): daily rates stable (CA3 0.20 to 0.53 Hz, CA3
interneurons 14 to 25 Hz, CA1 0.41 to 1.07 Hz, event cells 0.9 to 3.9 Hz, DG 0.09 Hz, 0% at the ceiling), but the same
single violation: CA3 active per place cue 0.9%. D3: 0.54 CA3 spikes per 25 ms slot, 78% of slots silent. Likely
cause: 360 of 800 CA3 cells are event groups' dedicated cells, driven hard during events, so visits with events dominate
CA3's waking rate and the homeostasis turns place input down. Fix: the set point is measured over event-free visits
only (CA3's response to place input alone), same 0.5 Hz target; if a day has none, all visits. Seed 1 rerun. If test 7
still fails, stop: no freeze, no test worlds, report to the owner.

Rerun with event-free-visit homeostasis (seed 1, 48 days, test 7 only), 2026-10-29 10:07 to 10:59: test 7 FAILED, 2
violations: CA3 interneurons 61.6 Hz on day 8 (limit 60), and CA3 active per place cue 3.1% (limit 5 to 30%; up from
0.9%). CA3 0.66 to 1.72 Hz, event cells up to 5.8 Hz, weights at the ceiling at most 0.02%, DG 0.08 to 0.10 Hz. D3 now
7.4 CA3 spikes per 25 ms slot, 2% silent. Peak RAM 330 MB, 2.13x.
Reading: the three homeostasis variants trade the same two limits against each other. With a set point that includes
event-driven activity, place cues drive too few CA3 cells; with a place-only set point, the global gain rises until
the event-driven CA3 cells push CA3 interneurons past 60 Hz. The likely root is structural, not a constant: 360 of
800 CA3 cells (9 groups x 40) are event groups' dedicated cells with strong fixed drive (w_ev_ca3 20), so one CA3
population carries two very different input regimes under one gain.
STOPPED here as told: no freeze, no test worlds generated. The options (smaller event assemblies in CA3, a separate
gain for event-to-CA3, or a lower event drive) change the circuit design, so they go to the owner and the neuro-auditor.
No recall score was computed on any seed 1 run.

## 2026-10-29 (evening): D4 decision protocol, before any D4 run

- D4 (DEVIATIONS.md, audits/2026-10-29_d4_ca3_events_design.md) is decided on world seed 1 days 1 to 38 and the
  day-38 place probes only: test 7 violations there, or more than 25% of CA3 cells at a theta bound on day 38 ("D4 not
  holding"). Days 39 to 48 are reported only.
- Protocol note (design section 3; auditor's top five, item 3): the v1 to v3 seed 1 stability checks above already looked at test 7 on seed 1
  days 39 to 48 (the held-out days), so those days are not untouched for seed 1.
- No recall score was computed on any run. No D4 run has been started at the time of this note.

2026-10-30: D4 build check NO GO before any 48-day run (audits/2026-10-30_d4_build_check.md). The build matches the D4
design, but one-day diagnostics on seed 1 (no recall read) show about 55% of CA3 cells silent in every visit window even
at the +5 mV bound (74% silent at +5 mV for every cell, 71% at +10 mV), so "D4 not holding" would trip; likely root: the
tonic CA3 interneuron drive (rest -52 mV vs threshold -50 mV, about 11.5 mV mean inhibition on every CA3 cell). Owner:
D4b redesign by the neuro-auditor (measured quantity, set point, tonic CA3 interneuron drive), checked with one-day
diagnostics before any run; the bound flag (more than 25% of CA3 cells at a bound on day 38) is a STOP, as written
above. No 48-day run of D4, no recall score computed.
Owner conditions for D4b (2026-10-30, binding): (1) root cause first: CA3 interneurons driven mainly by CA3 pyramidal
feedback, as in biology, not by a tonic resting level set during tuning; values set by the neuro-auditor from biology,
logged before any run; then the 2-day smoke and endpoint test, then the 48-day run. (2) D4b is the last in-house
attempt: if its stability run fails, stop and propose D5 (the stable CA3 from KaliLab/ca3net, Ecker 2022, licence
checked, authors credited, fitted to our tests and cell limits, with a report of what had to change). No recall score is
computed until a design passes test 7.
2026-10-30, before any D4b run (owner): test 7's "active per place cue" limit is read PER CUE for CA3 (every place
cue's CA3 active fraction must be inside 5 to 30%) and as the MEAN over cues for DG (as the frozen t7 code computes it;
DG's zero per-cue margin, one cue at exactly 2.00%, predates D4 and D4b); DG's per-cue minimum is still reported. A D4b
failure goes to D5 (KaliLab/ca3net), as in the owner's condition 2 above.

## 2026-10-30: D4b, before any D4b run
- D4 build check NO GO (audits/2026-10-30_d4_build_check.md): theta rule saturates by construction (about 55% of CA3
  cells at +5 mV; 74% of cells silent even with +5 mV for every cell, 71% with +10 mV). Cause: CA3 interneurons at
  -52 mV, 2 mV below threshold, firing about 16 Hz almost independent of CA3.
- Owner decisions 2026-10-30, binding, verbatim: "1. Root cause first: CA3 interneurons should be driven mainly by
  CA3 pyramidal feedback, as in biology, not by a tonic resting level set during tuning. The auditor sets the values
  from biology, logged before any run, then the 2-day smoke test and the endpoint test, then the 48-day run. 2. D4b
  is the last in-house attempt. If its stability run fails, stop and propose D5: take the stable CA3 from
  KaliLab/ca3net (Ecker 2022), with licence checked and authors credited, fit it to our tests and cell limits, and
  report what had to change. No recall score is computed until a design passes test 7." The theta-bound flag is a
  STOP: more than 25% of CA3 cells at +/-5 mV on day 38 fails the run like a test 7 violation.
- Values (audits/2026-10-30_d4b_design.md): ca3i_rest -65 mV; w_ca3_ca3i 16 (unitary 4 mV); theta rule measures the
  fraction of 300 ms visit bins with a spike; everything else as D4.
- Auditor diagnostics on seed 1 days 1 to 2 only, no recall read (all variants, kept here because they informed the
  choice): ca3i rest -52, -58, -60, -65 and w 4, 10, 16; endpoint test (rule iterated 7 times on day 1) for (-65, 4),
  (-60, 4), (-65, 10), (-65, 16); real 2-day runs of (-65, 16) on circuit seeds 101 and 102, plus plasticity-off and
  no-sleep controls. w 4 saturates at -5 mV (41 to 77%), w 10 drifts above the set point, w 16 settles (1.8% at the
  bound, cues 7.1 to 11.5%). Numbers in the design file, section 4.
- Test 7 reading for the decision (owner 2026-10-30, design section 6 option (a), entry above): per cue for CA3
  (every place cue's CA3 active fraction inside 5 to 30% on the day-38 probes), mean over cues for DG (as the
  frozen t7 computes it; DG's per-cue minimum reported).
- After this entry no constant changes. The build checks and the 2-day smoke on the built code must reproduce the
  design's day 1 and 2 numbers before the 48-day run.
2026-10-30: D4b built (audits/2026-10-30_d4b_build_notes.md; 75 of 75 build checks); 2-day smoke on seed 1 reproduces
the auditor's pre-run numbers (CA3 0.484/0.516 Hz, ca3i 8.95/10.63 Hz, CA3 silent by bins 7.1%/14.6%, place-cue CA3
mean 7.83% / lowest 5.50%, no cue under 5%, 0 cells at the bound; DG lowest cue 1.94%, reported only under the
DG-as-mean reading). 48-day seed-1 stability run started (world 1, circuit seed 101, main condition, test 7 only, no
recall score): results/pipeline_check/w1_s101_main_d4b.json and .t7.json.
2026-10-30: D4b 48-day stability run (world 1, circuit seed 101, main condition, test 7 only, no recall score;
results/pipeline_check/w1_s101_main_d4b.json and .t7.json; 6,542 simulated s in 3,345 s wall, peak 311 MB): DECISION
FAIL. The frozen t7 itself passes on days 1 to 38 and the day-38 probes (0 violations; place-cue CA3 active mean 6.8%,
DG mean 2.9%; no 1 s window above 50 Hz, no silent layer, weights within bounds), but two decision items set before the
run fail: (1) the bound STOP: 43.9% of CA3 cells sit at the excitability bound on day 38 (limit 25%); (2) CA3 per cue:
on the day-38 probes one cue is at 4.875% (limit 5%; mean 6.8%, max 11.5%). Days 39 to 48 (reported only): per-cue CA3
minimum 4.4 to 5.1%, below 5% on 6 of the 10 days. Learning made the CA3 code sparser, as the D4b design warned, and the
per-cell rule could not keep up within its bound. Per the owner's condition 2, D4b was the last in-house attempt:
stopped; D5 (the stable CA3 from KaliLab/ca3net, Ecker 2022) proposed to the owner. No recall score computed.
2026-10-30 (owner): D5 approved, plan only first, with three binding changes: (1) the circuit limit is raised so ca3net
keeps its published size (8,000 pyramidal, 150 basket), logged as a deviation before any run (the 6,000 cap was a cost
choice, not biology); expected run time reported; neura-1 carries it. (2) Before any integration, a cheap standalone
check: ca3net alone, its own STDP running online through 10 lived days of our synthetic place input; does its CA3 stay
inside test 7 (per cue, and the bound rule if any homeostasis is added)? If it also sparsens, report before more work;
the auditor then proposes the biological fix (for example inhibitory plasticity as in Liao 2024 / CA3_replay, or BTSP).
(3) Licence: the MIT text kept verbatim, Ecker et al. 2022 and KaliLab credited in README and DEVIATIONS, the copyright
line noted as found; no email to the authors without the owner. No recall score until a design passes test 7.

## 2026-10-30: D5 standalone check, before any D5 run
- D5, D5a and D5b written in DEVIATIONS.md (audits/2026-10-30_d5_plan.md). Credit: Ecker et al. 2022 (eLife, doi
  10.7554/eLife.71850, PMID 35040779) and KaliLab/ca3net (commit dc0cf27b, MIT; copyright line "Copyright (c) 2015
  yaringal" as found).
- Check: ca3net alone (8,000 PC, 150 BC, published parameters, MF 15 Hz, dt 0.1 ms), its sym STDP online (w_init
  0.062 nS, wmax 12.4 nS, A 0.0496 nS, tau 62.5 ms), cpm EC encoder through a fixed perforant path (p 0.15), world 1
  days 1 to 10 with cpm's schedule (visits, D3, rehearsal cues, 1 + 20 s sleep), circuit seed 101. Arm A (decay tau 6
  lived days) decides; B (no decay) and C (published matrix start) reported only.
- Day 0: w_pp from 0.1, 0.2, 0.4, 0.8, 1.6, 3.2 nS, plasticity off, nearest 10% mean place-cue active fraction;
  INVALID if no-cue background above 30%, no value inside 5 to 30%, or timing pilot above 3 h per arm.
- Decision items (arm A, every day 1 to 10): every place cue's CA3 active fraction inside 5 to 30%; PC 0.05 to 20 Hz;
  BC 1 to 60 Hz; no 1 s window above 50 Hz; no silent PC layer with input on; weights in [0, wmax], at most 20% at
  wmax; least squares projection (days 4 to 10) of the minimum and median cue fraction, the wmax fraction and the PC
  rate inside limits at day 38. Outcomes: PASS, SPARSEN (stop, report), RUNAWAY (stop, report), INVALID.
- Prediction before the run: B runaway; A rising, not sparsening.
- No recall score (no event cells in the check). After this entry no constant changes except the recorded w_pp.
2026-10-30 (D5 day 0, written by tune/d5_check.py calibrate before day 1): plasticity off, naive weights, MF on, 1 s settle; 24 place cues (500 ms, read 300 ms) and one no-cue window per w_pp.
- w_pp 0.1 nS: place-cue CA3 active mean 14.15% (min 13.81%, max 14.52%), no-cue 12.95%
- w_pp 0.2 nS: place-cue CA3 active mean 16.12% (min 15.65%, max 16.79%), no-cue 13.36%
- w_pp 0.4 nS: place-cue CA3 active mean 20.76% (min 20.05%, max 21.76%), no-cue 14.07%
- w_pp 0.8 nS: place-cue CA3 active mean 30.20% (min 28.70%, max 32.06%), no-cue 15.85%
- w_pp 1.6 nS: place-cue CA3 active mean 54.26% (min 50.75%, max 58.26%), no-cue 20.56%
- w_pp 3.2 nS: place-cue CA3 active mean 83.75% (min 78.72%, max 88.89%), no-cue 29.43%
- Chosen w_pp 0.1 nS (nearest 10%). Day-0 gates (i) and (ii) passed.
2026-10-31 (D5 record, written after the run; nothing here changes the outcome):
- Code that ran: commit aa74df5, plus the one sleep fix committed unchanged as 0a20296. The server copy was not a git
  checkout, so env.txt says "repo commit: unknown"; the d5_check.py sent to the server is 0a20296's file (sent with LF endings).
- Failed first attempt (failed_1, kept in results/d5_cloud2/results/d5/failed_1/): day 0 and the pilot were valid;
  arms A and B died at the end of day 1 and arm C at its day-1 sleep on `rm.reinit()` (brian2's PopulationRateMonitor
  has no reinit). The monitor is report only (sleep bursts); the fix reads each sleep's own samples. Before the
  relaunch the fixed code ran all 10 days at 1% durations on the PC. Day 0 and the pilot were not rerun.
- Outcome (rules declared before the run): RUNAWAY, decided by arm A (BC 232.9 Hz on day 2); B RUNAWAY (BC 282.9 Hz,
  day 2); C RUNAWAY (BC 343.5 Hz, day 1). Neuro-auditor (audits/2026-10-31_d5_runaway_auditor.md): a true property
  of ca3net run with online STDP, no harness bug found. The owner accepts RUNAWAY; A, B and C are not rerun.
- Correction F9: "the stable CA3 from KaliLab/ca3net" (lines 118 and 162 above) is not supported for online learning.
  ca3net is stable with frozen weights, in its offline state, within 0.9x to 1.5x of the learned weights (Ecker 2022);
  its authors ran plasticity only in a separate learning phase.
- Correction F3: day 0's "gates passed" is formally true, but the 10% target was below the 12.95% no-cue background;
  place cues added only about 1.2 points. Nothing in D5 shows place input driving CA3.
- Correction F7: plan 5a cited Udakis 2020 as support for Vogels-type iSTDP at basket synapses. Udakis found PV-iLTD
  (depression) and SST-iLTP in CA1; at PV synapses the direction does not support it. Evidence grade at PV synapses:
  weak (theory, Vogels 2011), not moderate.
2026-10-31 (before any D5v run): D5v declared (audits/2026-10-31_d5v_vogels_declaration.md; DEVIATIONS D5v). Commit
recorded before the smoke. Control: results/d5_cloud2/results/d5/arm_A.json. Predictions P1 and P2 as written in the
declaration. After this entry no constant changes.

## 2026-10-31: Stage A0, before any A0 code
- Plan: audits/2026-10-31_stage_a0_plan.md (neuro-auditor); deviations D6 to D6g and D7 written in DEVIATIONS.md in the
  same commit as this entry, before any A0 code.
- Owner approval 2026-10-31, verbatim: "The rule 'no recall score until a design passes test 7' is amended for Stage A0
  only. A0 may compute recall scores on D4b frozen after lived day 5, on worlds 7 to 11, with guards G1 and G2 deciding
  before any recall is read. A0 results are never reported as Stage A results or as progress on test 7, and the rule
  stays in force for every other run."
- Owner decisions the same day: (home, sleep) fixed by D6d for A0 and by D7 in the frozen Stage A scorer before any
  Stage A run; if G2 blocks scoring, that is the result; 8c's predicted fail is reported as a property of the D2/D4
  wiring; the neuro-auditor reviews the results before any claim is written.
- D6a frozen parameter file a0/params_d4b_ab6f156.json (D4b default_params as at ab6f156, sorted keys, indent 1, LF):
  sha256 bd90f7200bf3b42bfa85a793c8714dd604a73b1d7a986ee8cdb6de8223e801b9. cpm/circuit.py and cpm/run.py unchanged since
  ab6f156 (empty diff). No constant changes for A0, before or after any A0 run. Worlds 7 to 11 are generated only after
  this entry; worlds 2 to 6 stay ungenerated.
- Thresholds, verbatim from the plan section 2.3:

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

- Statistics, verbatim from the plan section 2.4 (alpha 0.05 two-sided, power 0.80, z 1.96 and 0.8416):
  - Paired binary (tests 1, 1b, 2, L0, L2): exact McNemar per world on item x seed pairs, reported; the pooled decision
    by a stratified sign-flip permutation (10,000, items paired within world and seed) and a hierarchical bootstrap
    (10,000; resample worlds, then seeds, then items) for the interval. Sample size for McNemar (Connor 1987):
    n = (1.96 sqrt(psi) + 0.8416 sqrt(psi - delta^2))^2 / delta^2, psi = discordant fraction, delta = difference.
    - Test 1, delta 0.30, psi 0.40 (5% of items recalled by the control only): (1.96 x 0.632 + 0.8416 x 0.557)^2 / 0.09
      = (1.240 + 0.469)^2 / 0.09 = 2.918 / 0.09 = 32.4, so 33 items.
    - Per world, if the 5 seeds were fully correlated, n is the 19 items: smallest detectable delta about 0.39 (n 19
      needs delta near 0.40: (1.96 x 0.707 + 0.8416 x 0.583)^2 / 0.16 = 22). If the seeds are independent, n = 95:
      smallest delta about 0.13. Pooled over 5 worlds, n is at least 5 x 19 = 95 independent items: smallest delta
      about 0.13 to 0.14, far below the 0.30 margin. Power for the declared margin is above 0.99 pooled (n 95 against
      the 33 needed).
    - Test 2, pooled at least 5 x 7 = 35 group cues: delta 0.30 needs 33 (above), so the smallest detectable difference
      is about 0.29; expected learned minus control is about 0.50 (0.70 against a chance of 0.10 to 0.20).
    - L0 and L2 are "no more than 0.10 above control": with a true difference of 0, psi about 0.10 and n 95 pooled, the
      standard error is sqrt(0.10 / 95) = 0.032, the one-sided 95% upper bound is about 1.645 x 0.032 = 0.053, and the
      chance to land under 0.10 is P(Z < 0.10 / 0.032 - 1.645) = P(Z < 1.48) = 0.93.
    - False recall: about 180 never-true pairs per run; binomial SE at 0.10 = sqrt(0.09 / 180) = 0.022 per run.
  - Continuous (test 4 r, 8b): paired sign-flip on per-place r (learned vs control, intact vs lesion). Smallest
    detectable standardised difference d = (1.96 + 0.8416) / sqrt(n): per world n about 22, d = 0.60; pooled n about
    110, d = 0.27. The SD of the per-place r differences is unknown; the world-1 pipeline run measures it and it is
    reported, no threshold changes.
  - The frozen thresholds (4 of 5 worlds and mean) stay the pass rule; the tests above are added so a pass cannot come
    from noise and a fail is not just low power.
- Item minimums per world (plan 2.1; the count step replaces the estimates before any circuit runs): true pairs age 0
  to 2 d >= 15 (else test 1 not testable in that world); never-true pairs >= 100; one-shot designed items (1b) >= 8;
  event groups with a true place (test 2) >= 6; visited places (test 4 trained) >= 18; lure cases (6b, 8a) >= 10. A test
  not testable in 2 or more of the 5 worlds is "not testable" overall, never a pass.
- Guards G1 and G2 and the stop rule: DEVIATIONS.md D6f, with the builder's readings in D6g.
- No recall score has been computed on any run. No A0 code exists at the time of this entry.
2026-10-31 (A0 build record; no recall score read on any run; nothing tuned):
- Build checks (a0/build_checks.py): 21 of 21 pass, plus 2 of 2 dry-run scorer path checks. G2 refuses D5's day-2
  state (background ratio 1.00, cue minus no-cue 0.0 points, selectivity margin 0.00, BC 232.9 Hz); G1 refuses D5's
  day-2 numbers. L0 equals w0 exactly; L2 keeps each set's sorted weights and sum; plasticity-off weights equal w0 and
  theta 0 at the freeze; probes leave the hash unchanged; a 1e-9 change of one weight stops the run.
- 1% duration dry run, world 1, seed 101, all four conditions and a forced day-4 G1 failure: every stage ran (learning,
  G1, freeze, intact battery, 7 lesion states, controls, fallback freeze at L 3, 2,708 hash checks in main).
- Full-duration timing pilot (world 1, seed 101, main, days 1 to 2 then the whole battery at L 2; probe records
  dropped, no recall): 886.7 simulated s in 415.0 wall s, 0.468 wall s per simulated s on one core, peak 198 MB. Day 1
  reproduces D4b's logged rates exactly (CA3 0.484 Hz, CA3i 8.945 Hz); G1 passed days 1 and 2 (CA3 cue minimum 6.0% and
  5.75%, no-cue 0%).
- COUNT STEP STOPPED: the frozen generator cpm/world.py rejects worlds 7, 8 and 10 (similar pair (2, 3) at input
  overlap 0.838, 0.870, 0.838, outside 0.80 +/- 0.03) and world 9 (only 29 of 30 test 5c items fit). Only world 11
  builds: true pairs 0 to 2 d 19, 3 to 7 d 8, never true 188, 1b items 11, test 2 groups 9, visited 20, lure cases 7
  (under the minimum 10). Validity only, seeds 12 to 40: 17 of 29 valid (12, 14, 18, 19, 20, 21, 22, 24, 25, 28, 29,
  31, 32, 34, 36, 37, 38). Worlds 2 to 6 were not generated; at this rate all five being valid is unlikely. No world was
  replaced; the choice goes to the owner and the neuro-auditor.
2026-10-31 (D6h selection, before any further circuit run; a0/selection_a0.json, commit 72b054b, numpy 2.4.6,
Python 3.11.0; sha256 with LF endings: cpm/world.py 844f5f88..., cpm/encoder.py 59cd2c77..., a0/count_items.py
96f3e17b...): A0 worlds 12, 14, 18, 19, 22, in seed order from 11, nine seeds tried.
- Rejected 11: lure cases 7 < 10 (valid world). 13: only 28 of 29 t5c_daily items fit. 15: only 29 of 30 t5c_daily
  items fit. 16: only 28 of 29 t5b_heavy items fit. 17: designed pair (2, 3) at overlap 0.854. 20: lure cases 8 < 10.
  21: lure cases 6 < 10.
- Chosen (true 0 to 2 d / never-true / 1b / test 2 groups / visited / lures; world sha256): 12: 27/178/16/9/21/14,
  7ef1d4a9688f...; 14: 21/184/15/9/19/11, bf7fdf27e105...; 18: 17/188/9/8/23/12, de91e83c44da...; 19: 20/182/14/9/21/13,
  a4910301dba3...; 22: 18/187/15/8/22/12, f5bc1b86fbd3....
- Power with the real counts (plan 2.4 arithmetic): test 1 pooled 103 items (one seed each), smallest detectable
  difference 0.135, power at 0.30 0.999; test 2 pooled 43 group cues, smallest difference 0.245, power 0.90; L0
  expected upper 95% bound 0.051, chance under 0.10 0.94.
- Owner decision (2026-10-31): the 60 runs go to neura-1 under the D5v safety (job trap, 2x limit, PC watchdog, crash
  alarm); the server self-delete test is dropped.
2026-10-31 (A0 world-1 pipeline, commit 4078015, neura-1 01:51 to 02:07, 0.25 h; rules declared before the run):
STOPPED by D6f before any run on the D6h worlds. The server re-ran the D6h selection and matched the committed record
(worlds 12, 14, 18, 19, 22; numpy 2.4.6). World 1, seed 101: main ran days 1 to 5; G1 passed days 1 to 4 and failed
on day 5 (weakest place cue 4.625% < 5%; cue mean 7.27%, no-cue 0%, CA3 0.626 Hz, CA3i 14.3 Hz), so the stop rule
froze it from the end of day 4 (complete_fallback_L4). G2 passed in the intact state (weakest cue 5.25%, mean 7.64%,
no-cue 0%, selectivity margin 0.84), L0, L2, the three per-set resets and 8b; G2 FAILED in L1 (excitability reset:
cues 4, 8 and 19 at 4.50%, 4.875%, 4.50% < 5%). The plasticity-off control passed G1 on all five days and G2 (weakest
cue 8.5%, margin 0.50). Both trips are the per-cue 5% floor, the risk named in the plan (D4b's per-cue CA3 near 5%).
The world-1 recall stays sealed (sha256 52e93bd4b9a8...). No recall was read; nothing was retuned.
2026-10-31 (owner decision): RESULT OF THIS A0 ATTEMPT: STOPPED by its declared rules (D6f: G1 failed on day 5 and G2
failed in L1 on the world-1 pipeline, both on the per-cue 5% floor). No A0 run on the D6h worlds; no recall read; the
world-1 recall stays sealed. These rules stay on record as having stopped this run. The neuro-auditor reviews (a)
whether a per-cue 5% floor belongs in a storage test or only in test 7's stability claim, and (b) whether a
report-only lesion (L1) should gate the pipeline; any change is a new declared deviation (A0b) before any world is
generated for use.
- Reported without a threshold (guard data, world 1, seed 101, no recall): learning raised the place selectivity
  margin to 0.840 against the plasticity-off control's 0.504; L0 (learned weights reset) 0.475, L2 (learned changes
  shuffled within each set) 0.497 and the set-1 reset 0.485 returned it to about the control's level; the set-2 and
  set-3 resets (0.818) and L1 (excitability reset, 0.814) did not.
2026-10-31 (A0b, attempt 2, commit 499bbc4, neura-1 02:46 to 03:51, 1.02 h; neuro-auditor review
audits/2026-10-31_a0b_results_review.md, numbers recomputed independently): CORE VERDICT FAIL, the same under the
original D6f rule. Integrity clean (62 runs complete, all at L 5, hash checks passed, code and parameter hashes match,
D6h selection reproduced, determinism check matched). The project's A0 claim, the auditor's exact text:
"Stage A0, attempt 2 (A0b). Mechanism only, synthetic data; not a Stage A result and not progress on test 7. The D4b
circuit, frozen after 5 lived days, was tested on worlds 12, 14, 18, 19 and 22 with 5 circuit seeds each and a paired
plasticity-off control; all 60 runs were complete and passed their guards and hash checks. The declared core verdict is
FAIL, and it is the same under the original D6f guard rule. Place-to-event recall was absent: hit rate 0.004 against
0.80 required and 0.004 for the control (paired difference -0.000, 95% CI -0.011 to 0.010). Event cues evoked no CA1
activity, so event-to-place recall was not measurable. Completion failed its threshold (r 0.55 against 0.81), and the
recurrent lesion did not lower it (drop 0.00 against 0.15). Because no recall was present, the weight reset, shuffle
and excitability lesions are uninformative, and A0 makes no claim that memory is stored in synapse strengths."
Reported without a declared threshold (exploratory), the auditor's exact text: "learning raised the CA3 half-cue to
full-cue correlation of visited places from 0.26 to 0.55 (pooled paired difference 0.29, 95% CI 0.27 to 0.31).
Resetting or shuffling only the learned weight changes removed it, and cutting the recurrent synapses did not. This is
a learned change in the place code, not what-where recall, and it passes no A0 test."
- The report's L1 line "stored in synapse strengths" is withdrawn: there is no storage claim to qualify (L1 shown in 5
  worlds but at floor; the excitability share was not measurable).
- Empty passes (L0, L2, A0-1b, A0-1d, shuffle test 1, 8c) pass only because nothing recalls in any condition.
- For Stage A: the frozen test 2 decoder has no declared rule for a cue that produces no response (it falls back to its
  tie-break, place 1); this needs a declared rule before any Stage A run.
2026-10-31 (owner decisions after the readout-fix plan): (a) the return-route deviation (plan section 9) is HELD; the
learning side comes first, because main true pairs (0.75 ensemble cells) fall below control never-true pairs (1.28).
(b) For any new interneuron group (for example deep-EC interneurons), interneurons are feedback-driven by the D4b rule,
no exemption; a test 7 floor failure is reported as the result. (c) The neuro-auditor plans (plan only) a learning-side
design addressing the sparsening (Zenke 2015 / Litwin-Kumar and Doiron 2014 rules) and assesses a larger CA3 scale,
with neura-1 costs for both scales. D10 runs on the PC now (one process, Below Normal; Aion2CubeFinder closed by the
owner's instruction, AION2 and Unreal not running).
2026-10-31 (D12 result; script 287daf5, sha256 88d5b7e0...4f84; outputs results/a0b_trace/, sha256 logged; neuro-auditor
review audits/2026-10-31_d12_trace_review.md recomputed T, p and the parts independently and confirmed them):
"Exploratory, post hoc: in A0b, a place cue at the freeze activated more cells of the CA3 ensembles of events that
happened at that place in the last 0 to 2 lived days than of ensembles of events never there, relative to the
plasticity-off control (T = 0.340 of 12 cells, 95% interval [0.174, 0.506], exact sign-flip p = 4.828e-06, 25 pairs,
5 worlds). The fixed readouts did not carry this difference to the event cells or to CA1. It is a weak stored bias in
CA3, not recall, and it passes no A0 test."
Context (auditor's recommended sentence, always stated with it): "In absolute terms the main runs activated fewer
ensemble cells than the control in every class (main 0.75 at true pairs aged 0 to 2 days and 0.44 at never-true pairs;
control 1.25 and 1.28), so the difference is a smaller loss at recent true pairs, not activity above the control."
Caveats: the summed-spike version's interval includes 0; event-group rate difference -0.003 Hz [-0.012, 0.006] (nothing
reached the event cells; the A0b verdict stands); no age gradient shown (Told vs N 0.13 [-0.06, 0.31]); p speaks to
circuit seeds within these 5 synthetic worlds; "in CA3" means expressed in CA3 spikes, not where it is stored.
2026-10-31 (before any D13 code or run): D13 declared (DEVIATIONS.md; plan audits/2026-10-31_learning_side_plan_and_scale.md
section 5, with the owner's two changes: sleep gain 0 for set 4, r0_i over waking plastic time of days 1 and 2 only).
Predictions as D13 item 7: day 1 identical to D4b; CA3 0.40 to 0.60 Hz; CA3i 7 to 12 Hz; day-38 per-cue mean 7 to 9% and
minimum 5.0 to 6.5% (P(pass) about 0.6); set-4 at a bound under 5%; ensemble/other 0.85 to 1.0; at the A0 freeze main
never-true 0.8 to 1.1 cells, main true (0 to 2 days) 1.1 to 1.6, the difference from control never-true -0.2 to +0.3
(sign uncertain); selectivity margin 0.60 to 0.85. Decision by D13 item 4 only; nothing is tuned after this entry.
2026-10-31 (D10 result; record fafec0b; neuro-auditor review audits/2026-10-31_d10_result_review.md recomputed every
pass item from the run files and confirmed the record): "On circuit version 697c5a79 (D4b at ab6f156 with the D11
no-answer rule; code of bbadb48; world 1; circuit seeds 101 to 105), the D10 positive control failed for the
event-group hit rule (planted hit 0.627, 94 of 150, under 0.80 in all five seeds) and for the CA1 place decoder (0 of
150 correct, every event cue without an answer). It passed for the CA3 half-cue correlation (planted minus control
0.386, L0 0.010, sign-flip p 0.0003). Under D11, only tests 4 and 8b may be scored on this version. D10 measures the
detection of a hand-planted weight pattern, not memory of anything lived."
Notes: arm A's hit (0.627) was above the declared 0.05 to 0.5 band (detection gated by the event cells' background, 2.3
event-cell spikes per cue from about 50 ensemble spikes); arm C's plant is strong (800 to 1,000 set-1 synapses at cap
for one place), so its pass shows the readout sees a strong place pattern, not A0b-strength learning. D13 is a new
circuit version: no licence carries over; it needs its own D10 record before any recall score. To check before any
D13 score: that D11's version() gives D13 a hash different from 697c5a79 (the D13 build reports d8b96d72).
2026-10-31 (D13 4-day smoke, code 7327d39, version d8b96d72, world 1, seeds 101 and 102, PC; gates declared before the
run): FAIL on both seeds; the 48-day decision run is NOT run; nothing is tuned. The failing gate is "every guard cue
>= 5% on days 3 and 4": day 3 (the day set 4 switches on) seed 101 cues 14 to 17 under 5% (weakest 4.0%), seed 102
cue 1 at 4.875%; day 4 passed on both (weakest 5.375% and 5.0%). No test 7 rate violation on any day (CA3 0.48 to 0.52
Hz, CA3i 8.9 to 10.8 Hz). Reported: ensemble/other ratio 1.18 and 1.17 (seed 101), 1.09 and 1.07 (seed 102), against
0.49 under the theta rule and the predicted 0.85 to 1.0; set 4 at 0 for 1.2 to 1.5% of weights, at 15 mV for under
0.02%; r0 mean 0.64 Hz (1.9 to 2.3% of cells at 0 Hz). Reported only, no claim, pending the neuro-auditor's review.
2026-10-31 (D11 version check for D13, read only): d13.version() = d8b96d72... differs from D11.version() = 697c5a79...
(D4b's), but a0/score.py takes its licence from D11.version() only (D11.licensed(), score.py line 628), so scoring D13
runs with it would wrongly inherit 697c5a79's arm-C licence. No D13 score has been computed. BLOCKER before any D13
score: the scorer must take V from the run files it scores and refuse unless it equals the D10 record's V (a harness
fix, no rule change), to be built with the next approved step.
2026-10-31 (before any D13b code or run): D13b declared (DEVIATIONS.md; review audits/2026-10-31_d13_smoke_review.md),
a correction to the smoke gate written after seeing the D13 smoke FAIL; D13 stays recorded as FAILED at its original
smoke gate. Predictions for fresh seeds 103 and 104 as D13b's table; only 103 and 104 count as evidence; 101 and 102
pass gate (c) by construction and only check reproduction. The day-38 per-cue 5% floor (D13 item 4) is unchanged.
2026-10-31 (D13b re-smoke, code 92b81d3, version 80c1c1fa, world 1, PC; gate declared before the run): PASS on seeds 103
and 104 (the evidence) and on 101 and 102 (by construction; their day values reproduce the D13 smoke exactly). Seeds
103 / 104: test 7 rates days 3 and 4 no violations; day-4 CA3i 10.23 / 10.20 Hz; set 4 at a bound 1.60% / 1.28%; cue
mean day 2 6.68% / 7.07%, day 4 7.86% / 8.08% (day 4 above day 2 on both). Reported only: cues under 5% on day 2
(103: 0, 1, 15, 16, 19; 104: 0, 19) and day 3 (103: 8, 14 to 17; weakest 3.5%), none on day 4 (weakest 5.5% / 5.75%);
ensemble/other day 4 0.955 / 0.991. Missed predictions recorded: day-2 cue mean for 103 (6.68 against 7.0 to 7.5);
ensemble/other day 4 under 1.0 on both (prediction 1.0 to 1.25). Next as declared: the 48-day decision run, seed 101,
decision by D13 item 4 only (day-38 per-cue 5% floor unchanged).
2026-10-31 (D13 48-day decision run, code 92b81d3, version 80c1c1fa, PC, 07:42 wall 58 min; neuro-auditor review
audits/2026-10-31_d13_decision_review.md recomputed every item): PASS. The project's sentence, verbatim: "On circuit
version 80c1c1fa (D13, code 92b81d3), one 48-day run on world 1 with circuit seed 101 passed the declared D13 item 4
decision. There was no frozen test 7 violation on days 1 to 38. Every day-38 place cue's CA3 active fraction was inside
5 to 30% (minimum 5.875%, mean 7.49%), and 6.83% of set-4 weights were at a bound on day 38 (limit 25%). This is a
stability result for one seed on the tuning world, reached after a smoke gate corrected post hoc (D13b; D13 stays
FAILED at its original smoke gate); no recall was scored and none is claimed."
- Predictions (item 7): hits: day 1 = D4b, CA3 0.40 to 0.60 Hz, CA3i 7 to 12 Hz, day-38 cue mean 7 to 9% (7.49), minimum
  5.0 to 6.5% (5.875). Misses: set 4 at a bound (6.83% against under 5%), ensemble/other (1.44 against 0.85 to 1.0).
- Against D4b (same world and seed): theta bound 43.9% vs set-4 bound 6.83% on day 38; cue minimum days 38 to 48 4.37 to
  5.12% (under 5% on 9 of 11 days) vs 5.00 to 6.00% (never under 5%); CA3i 17.7 vs 8.3 Hz on day 38. Not improved:
  CA3 cells silent in all visit bins 17.5% vs 15.1% (day 38), 31.9% vs 23.1% (day 48).
- Risks (reported only): the day-38 floor margin is 7 cells, and a cue sits at exactly 5.00% on day 43; set-4 weights at
  0 rise about 0.24 points a day (6.8% day 38, 9.6% day 48); whole-day silent CA3 cells rise to 206 of 800 by day 48,
  mostly cells with very low own set points (inferred: the pull toward a set point scales with it); per-group
  ensemble ratios range 0.19 to 3.45.
2026-10-31 (owner, watch list, future stability item; not acted on now): the low-set-point silent tail under D13. In the
48-day decision run, CA3 cells with no waking spike in a day rose from 40 (day 20) to 114 (day 38) to 206 of 800 (day
48), mostly cells with very low own set points (median r0 0.035 Hz); their set-4 inhibition is not exhausted. Inferred
cause: the pull back toward a cell's set point scales with that set point. To be designed as its own deviation later.
2026-10-31 (owner decision): D10 on D13's version 80c1c1fa is HELD until a recall score on this version is planned or a
readout change makes the result unknown. Reason: D10 runs with plasticity off, and D13 with plasticity off is bit
identical to D4b (D13 build check (b): days 1 to 5 equal A0b w12_s101_plastoff exactly; set 4 never moves and theta is
0), so the expected D10 outcome equals the D4b record of 697c5a79 (arm A FAIL, arm B FAIL, arm C PASS). Until a D10
record exists on 80c1c1fa, D11 licenses no recall score on it (the scorer refuses by version, 92b81d3).
2026-10-31 (before any A0c code or run): A0c declared (DEVIATIONS.md; draft audits/2026-10-31_a0c_draft.md, approved by
the owner as drafted). Predictions are A0c item 8, written before any run (none is a gate): T 0.37 (0.12 to 0.68),
P(positive, p < 0.05) 0.75; main-only 0.35 (0.10 to 0.65), control-only fixed at -0.0246; main N 0.95 (0.75 to 1.20),
main T02 1.30 (0.90 to 1.70); A1 main T02 minus control N +0.02 (-0.35 to +0.40), P(above) 0.5, P(interval wholly above 0)
0.2; main T02 minus control T02 +0.05; A3 main N minus control N -0.33 (-0.55 to -0.05), P 0.9; event-cell rate within
0.02 Hz of 0 (P 0.85); all 25 runs pass G1 (P 0.8) and G2 (P 0.85). The item 3 integrity check (3a re-hash, 3b one fresh
plasticity-off run per world matching its A0b control in every stored field) is the only gate. Owner: if A3 holds as
predicted, the remaining set-1 sparsening becomes the next learning-side item for the auditor to plan.
2026-10-31 (A0c result; code e0e3bf5, version 80c1c1fa, neura-1 0.62 h; analysis results/a0c_trace/; neuro-auditor review
audits/2026-10-31_a0c_results_review.md recomputed every number): integrity PASS (3a 25 of 25; 3b equal in every listed
field on all five worlds; 25 main runs complete at L 5, G1 and G2 intact pass, no pair excluded).
WORDING CORRECTION (recorded as such): the item 9 sentence the script printed (results/a0c_trace "wording.text") keeps
D12's clause "the pooled difference reported in the diagnosis did not hold", which is false for A0c and reads as a
retraction of D12; it must never be quoted. The project's sentences, the auditor's text verbatim:
1. "Exploratory: in A0c (D13, circuit version 80c1c1fa), relative to the plasticity-off control (the A0b control runs,
verified identical under 80c1c1fa, A0c item 3), place cues at the freeze activated T = 0.260 of 12 more cells of the
CA3 ensembles of events at that place in the last 0 to 2 lived days than of ensembles of events never there (95%
hierarchical interval [-0.032, 0.541], exact sign-flip p = 0.00085, 25 pairs, 5 worlds). The interval includes 0, so by
the declared rule A0c shows no reliable stored place-to-ensemble bias in CA3. The sign-flip p speaks only to circuit
seeds within these five synthetic worlds; world 22 was negative in all five seeds."
2. "In absolute terms, main true-pair activation was not distinguishable from the control's never-true level (A1 =
0.026 [-0.229, 0.324])."
3. "A2 = 0.051 [-0.263, 0.418] (interval includes 0). A3 = -0.210 [-0.425, 0.009] (interval includes 0)."
- "Above the control" may NOT be written (A1 interval includes 0). A3 is negative as a point estimate only.
- Predictions (item 8): 13 hits, 3 misses: P5 (ensemble/other 1.203, just above 1.20); P8 (value a hit, but the
  first-sentence outcome, P 0.75, did not happen); P13 (Told vs N 0.720 [0.375, 1.109], predicted about 0.1; inferred
  cause: D13's r0 window protects cells potentiated while the set points were measured, not an age effect).
- Truth-free lesion evidence for the set-1 sparsening: resetting set 1 alone (L0_s1) lifts the per-cue mean from 7.96%
  to 10.80% (control 10.69%); resetting sets 2 or 3 leaves it at 7.91%.
2026-10-31 (owner, watch list, future item; not acted on now): the D13 r0-window artefact. A0c prediction P13 missed
(Told vs N 0.720 [0.375, 1.109], predicted about 0.1): place-event pairs from lived days 1 and 2 beat the recent pairs.
Inferred cause (neuro-auditor): each cell's set point r0 is measured over days 1 and 2, which protects cells potentiated
during that window from later homeostatic pull. To be designed as its own deviation later.
2026-10-31 (before any D14 or D15 code or run): D14 (the return route on D13, a new circuit version) and D15 (the planted
reach check, report-only, licenses and gates nothing) declared from audits/2026-10-31_route_and_reach_declarations.md.
Predictions written first: D14 turn-on 100 to 120 ensemble spikes/s (P(check c holds) about 0.85), loop P 0.4 to 0.6
(the likeliest failure), after-discharge P about 0.85, EC5 0.02 to 0.2 Hz (P under its floor about 0.5), ECi 0.5 to
5 Hz (P under 1 Hz about 0.4); D15 per level (open-loop ensemble spikes/s, hit per cue, P(A1-style rule)): 1.46 w0
about 82, 0.50, 0.00; 1.61 w0 about 106, 0.80, 0.09; 2.02 w0 about 170, 0.94, 0.89; 2.41 w0 about 236, 1.00, about 1.0.
Note: the auditor's "also blocking" item (scorer must take V from the run files) was already fixed in 92b81d3 (D13
check h); it is re-verified on the D14 version before any score.
2026-10-31 (D14 build checks, version baae5e34, params 793fcee0, PC; limits declared before the run): D14 FAILED its build
checks; D15 is NOT run; nothing is tuned. (a) switch off PASS; (b) plasticity off PASS; (c) FAIL on c2: the turn-on (hit
0.80) is not reached inside the declared drive range: hit by ensemble drive (spikes/s; loop cut / intact): 6: 0.06/0.00;
33: 0.06/0.00; 48: 0.00/0.06; 73: 0.17/0.11; 89: 0.33/0.06; 110: 0.22/0.39; 155: 0.72/0.56 (highest declared level 15 Hz
per cell, about 156/s); c1 (hit <= 0.10 at no drive) PASS; c3 (event cue without place input <= 0.10) PASS, 0.056.
Loop: L1 0 CA3 cells above 100 Hz; L2 intact/cut 0.95 to 1.09 (no amplification); L3 PASS. Probe after-discharge PASS
(126 of 126). (d): no ceiling breach, no floor miss (EC5 0.15 to 0.16 Hz, ECi 6.5 to 9.0 Hz, CA1r about 1.1 Hz); lived
L4 PASS (0 cells above 100 Hz); lived after-discharge FAIL, 2 of 6 after-event windows (group 2: ensemble 1.75 and 2.92
Hz against a limit of 1.29 Hz; event cells under their limit). Reported: with the direct ensemble-to-event path
removed, event-cell rates fall (day 1 0.41 against D13 0.84 Hz) and set 2 reaches 0.75 cap far less (day 1 0.24%
against 4.4%). Predictions: turn-on 100 to 120/s missed (gradual, under 0.80 at 156/s); loop failure (P 0.4 to 0.6) did
not happen; EC5 and ECi floors held (P of a miss about 0.5 and 0.4). The code as it ran is committed for the record.
2026-10-31 (before any D16 code or run): D16 declared (DEVIATIONS.md; review audits/2026-10-31_d14_size_or_design_review.md
section 4), written after seeing D14's failure; D14 stays FAILED. Review verdict logged: mainly design, not size
(confidence about 0.75). Predictions as D16 item 3: loop-cut hit 0.40 to 0.70 at 110/s and 0.85 to 1.00 at 156/s;
turn-on 110 to 155/s (P(c2) about 0.7); c1 and c3 hold (P about 0.9 each); L1 to L4 hold P about 0.7 (L2 1.0 to 1.2);
ECi day rate 7 to 12 Hz; lived event-cell rate day 1 0.5 to 0.9 Hz; amended lived after-discharge holds P about 0.8,
D14's original form still fails on group 2 P about 0.7. Order (owner): route-off twin first, group 2's ensemble rate in
the same windows reported before the rest; then the checks; D15 held for the owner after the results.
2026-10-31 (D16 route-off twin, first, as the owner ordered; code ea1b6b7, D16 version 77c57dc7; build check, not a
result): world 1, seed 101, lived days 1 and 2, D14 code with the route switch off, same D3 window schedule (20
windows, 6 after events, identical). Group 2's ensemble in the two windows that failed D14 check (d): window 9 (day 1)
1.417 Hz per cell with the route off against 1.750 with it on; window 19 (day 2) 2.250 against 2.917; D14's original
limit 1.286. Group 2 was the only active group in both windows. So most of what D14 flagged is present without any
route (the route adds 0.33 and 0.67 Hz). Nothing else of D16 has been run; the checks wait for the owner.
2026-10-31 (D16 build checks, version 77c57dc7, code ea1b6b7 + a0/d16_checks.py, PC; limits declared before the run):
PASS on every declared check. (a) switch off PASS; (b) plasticity off PASS; (c) c1 PASS (hit at no drive 0.00 cut,
0.06 intact), c2 PASS (turn-on 145.8 ensemble spikes/s; hit by drive, cut / intact: 6: 0.00/0.06; 31: 0.00/0.00; 50:
0.11/0.06; 74: 0.06/0.33; 88: 0.28/0.39; 101 to 117: 0.39/0.39; 155 to 169: 0.89/0.89), c3 PASS (event cue without
place input 0.00); L1 0 CA3 cells above 100 Hz; L2 intact/cut 0.71 to 1.16; L3 PASS (layer means up to CA1r 4.8, EC5
2.3 Hz); L4 lived 0 cells above 100 Hz; probe after-discharge 126 of 126; lived after-discharge AMENDED form (against
the route-off twin) PASS, 6 of 6; D14's ORIGINAL form (reported only) fails 3 of 6 (group 7 1.33 against 1.12; group 2
1.50 and 1.83 against 1.35). Per after-event window, D16 minus twin (D14 minus twin): w2 g5 -0.67 (-0.33); w8 g7
+0.42 (-0.25); w9 g2 +0.08 (+0.33); w13 g0 +0.08 (-0.33); w15 g5 +0.08 (+0.58); w19 g2 -0.42 (+0.67). (d): no ceiling
breach, no floor miss; day rates CA3 0.48/0.52, CA3i 9.0/10.9, event cells 0.84/1.10, CA1r 1.71/1.77, EC5 0.31/0.24,
ECi 16.0/19.2 Hz; scorer refuses a D16 run file under 697c5a79 and 80c1c1fa. Predictions: turn-on 110 to 155/s hit;
hit at 156/s 0.85 to 1.00 hit (0.89); hit at 110/s 0.40 to 0.70 just missed (0.39); L2 1.0 to 1.2 hit (max 1.16);
event cells day 1 0.5 to 0.9 hit (0.84); ECi 7 to 12 Hz MISSED (16 to 19 Hz, no ceiling breach); amended form holds
hit; D14's form still fails on group 2 hit. D15 HELD for the owner.
2026-10-31 (owner): MODEL MISS recorded: under D16 the EC interneurons (ECi) ran at 16.0 Hz (day 1) and 19.2 Hz (day 2),
against the D16 prediction of 7 to 12 Hz (the scratch chain model of the size-or-design review); no ceiling breach.
D15 is run as declared with the version changed from D14 to D16 (owner, verbatim: "run D15 as declared, version changed
from D14 to D16, seeds 101 to 105, two processes"), through a0/d15_on_d16.py: a0/reach_check.py unedited, the route
module's circuit class, parameter loader and version substituted at run time (as a0/d16_checks.py); a 1% dry run
confirmed version 77c57dc7 in the run file. Report-only; licenses nothing; no tuning.
2026-10-31 (D15 on D16, version 77c57dc7, world 1, seeds 101 to 105, PC two processes; report-only, licenses nothing;
pending the neuro-auditor's review): all seeds complete, no fault. Per S1 plant strength (x w0): ensemble drive intact
(range), pooled hit [95% interval], D10-style A1 rule: 1.46: 58/s (49 to 68), 19/150 = 0.13 [0.08, 0.19], fails 0 of
5; 1.61: 88/s (70 to 105), 53/150 = 0.35 [0.28, 0.44], fails 0 of 5; 2.02: 210/s (172 to 239), 135/150 = 0.90 [0.84,
0.94], holds 4 of 5; 2.41: 356/s (296 to 390), 150/150 = 1.00 [0.98, 1.00], holds 5 of 5. Control false 0.00 at every
level; cross reads at most 0.07; L0 at most 0.03. Predictions: 2.02 and 2.41 matched (0.94 and 1.0 predicted); 1.46
and 1.61 MISSED low (drive 58 and 88 against 82 and 106; hit 0.13 and 0.35 against 0.50 and 0.80). Watch: loop gain at
2.41 intact/cut 356/258 = 1.38 (under D14's 2.0 limit, above the build check's 1.16).
2026-10-31 (D15 on D16 reviewed: audits/2026-10-31_d15_on_d16_review.md; every number recomputed and matching): the
project's sentence, verbatim: "D15 on D16 (report-only; licenses nothing under D11): on world 1, seeds 101 to 105,
plasticity off, hand-planted set-1 weight patterns at 2.02 and 2.41 x w0 were detected through the return route in 135
of 150 and 150 of 150 cues (D10-style rule holds, report-only), and patterns at 1.46 and 1.61 x w0 were not (19 and 53
of 150), with no control false reads and at most 3 of 150 cross or L0 reads at any level; this is detection of planted
patterns only and is no evidence about learning or memory."
- CORRECTION of my previous entry (4703ce6): the cap-2 drive predictions were made on the declared loop-cut basis; loop
  cut the drive was 58.5 and 83.2/s (-29% and -22% against 82 and 106, inside the declared +/-30%), so those rate
  predictions were HITS; only the hit values missed (0.13 and 0.35 against 0.50 and 0.80). Main cause (review): the
  plan's hit curve came from D14's turn-on (about 105 to 110/s), and D16's measured turn-on is 146/s.
- Output sha256, logged now as D15 item 10 requires (they were not logged at run time):
ae9113f4297742322fc1127d32c7cff0da8eb04efdd5076fc701ffd2c8c1fa49  w1_s101_d15.json
fdb538e664982b6eb99569e8082c44f4e41e06f88722e094231b99c40482eafd  w1_s102_d15.json
8d9c276c55087a9c286badbef6a98f56d1914032980502e45de6712b53b64298  w1_s103_d15.json
5da68b0aa666843e161d393322af22a73e756327f5268408f1981868be6f48a9  w1_s104_d15.json
012e2accf514585ea452ac87878d576fddbc13a434ccc496309bc5c5f228dfad  w1_s105_d15.json
7854a084593546a558daf9a68d65a6adeb3e6f26f977b20d50e228e20b32a6c6  reach_record.json
- Recorded gaps: the run files do not store the params hash, eci_to_event or the dropped-synapse count; that the
  ECi-to-event synapses were absent is inferred from the version hash and the rate fingerprint (day-1 event cells 0.64
  to 0.84 Hz, ECi 10.7 to 15.8 Hz, against D14's 0.41 and 6.5 to 9.0 Hz).
- Watch items from the review: the readout's 0.80 point is near 1.95 x w0 (estimate), so an aged cap-3 association can
  lose only about 7% of its increment (fresh about 33%), against the plan's 30 to 70% set-4 erosion; ECi day rates reach
  38 to 48 Hz on lived days 3 to 5 (ceiling 60 Hz); loop gain rises with drive (0.98, 1.06, 1.23, 1.38) and is measured
  only with set 2 at w0.

2026-10-31 (D15s, D15 on D16 at 1.8 and 1.9 x w0; version 77c57dc7, world 1, seeds 101 to 105, PC two processes,
20:55 to 21:29, 2,026 s wall; report-only, licenses nothing; pending the neuro-auditor's draft of departure (c)): all
seeds complete, 3,052 hash checks each, no fault; round draws equal D15's on every seed (item 3); every round counts
(G2). Per level: pooled hit [95% interval], per seed, D10-style A1 (>= 0.80 per seed), ensemble drive intact / loop cut
(mean, spikes/s):
- 1.8: 93/150 = 0.62 [0.54, 0.70]; 0.63, 0.83, 0.40, 0.67, 0.57; holds 1 of 5; 136.0 / 122.6 (gain 1.11).
- 1.9: 118/150 = 0.79 [0.71, 0.85]; 0.87, 0.93, 0.67, 0.80, 0.67; holds 3 of 5; 169.0 / 143.1 (gain 1.18).
Control false at most 0.033 per seed; cross reads at most 0.033; L0 0.00 on every seed.
Predictions (D15s item 5): pooled hit 1.8 0.62 against 0.60 (0.45 to 0.75) MATCHED; 1.9 0.79 against 0.74 (0.60 to
0.88) MATCHED; drive 136 and 169 against 145 and 175 (+-30%) MATCHED; A1 seeds 1 of 5 (0 to 2) and 3 of 5 (1 to 4)
MATCHED; control, cross and L0 at or under 0.10 MATCHED.
Reading (mine, for the auditor to check): with D15's 1.61 (0.35), 2.02 (0.90, 4 of 5) and 2.41 (1.00, 5 of 5), the
pooled 0.80 point is between 1.9 and 2.02, about 1.91 by linear interpolation, close to the review's 1.95. The
per-seed rule (every seed >= 0.80) is met at 2.41 only; seeds 103 and 105 are the weak ones at both new levels.
sha256: reach_record.json f9103bd4...; w1_s101 918b031f..., s102 d5f37071..., s103 0232d986..., s104 23bd831e...,
s105 5c02394b... (full values in results/reach_sweep_logs/sha256.txt).

2026-10-31 (D17 with D17a, version 77c57dc7 plus run-time substitution, world 1, seeds 101 to 105, arms C (M3,
istdp_wmax 3.0) and N (15.0), PC two queues 22:07 to 23:08, about 725 s per job; report-only; pending the
neuro-auditor's review): all 10 jobs complete, no fault; checks (ii) and (iii) passed on every job; every round counts.
- Arm C (gated): pooled hit 118/150 = 0.79 against D15's 2.02 reading on the same cues 135/150. Paired: D15 hit and
  arm C miss 20, the reverse 3; one-sided exact McNemar p = 0.00024: stop (1) FAILS. Lost increment, pooled mean
  over 15 rounds, -3.1% (per round -15.5% to +13.8%): stop (2) holds. Stop: FAIL. A1 (reported): mean 0.787, 3 of 5
  (0.90, 0.97, 0.63, 0.90, 0.53), fails.
- Arm N (report-only): 54/150 = 0.36; 83 against 2, p = 9e-23; lost 31.1% (per round -32% to +79%); A1 0 of 5.
- Both arms: control false at most 0.033 per seed, L0 at most 0.033; the 99th-percentile thresholds equal D15's on
  average (0.19 and 0.19).
- Predictions (D17 item 5): arm N erosion 12% to 100%, central 43%: 31% MATCHED; (2) fails in arm N: MATCHED; arm C
  erosion 0% to 5%: -3.1% MATCHED (below the range's floor, in the direction of no loss); (1) holds in arm C,
  P 0.85: MISSED; arm C A1 holds P 0.5: did not hold.
- Reading (mine, for the auditor to check): arm C loses read without set-4 weight gain on the ensemble. CA3i during
  the P read cues is 15.5 to 16.4 Hz in arm C against 11.1 to 12.2 Hz in D15's 2.02 reading (arm N 9.6 to 10.5);
  CA3i day rates on days 4 and 5 are 8.9 to 11.3 Hz in arm C against 7.6 to 8.6 in D15. More interneuron spikes
  through unchanged or lower weights: the draft's declared M3 risk ("with no per-cell brake on winners, CA3 and CA3i
  rates may rise"). Stop (2)'s declared conversion counts weight change only, so it cannot see this route. Ensemble
  drive intact 197/s against 210/s (mean), loop cut 157 against 171; the hit drop tracks the cut-drive drop
  (r 0.66), not the threshold (r 0.25).
- Named checks: ECi day rate at most 47.6 Hz (day 5), under 60 Hz; loop gain intact/cut at most 1.50 (arm C), under
  2.0.
- Declared consequence: departure (c) as M3 fails; the departures path is closed as designed; S10c's first step
  (draft section 4) is next, and S10c carries the set-4 rule, so its erosion is still unresolved.
sha256 in results/d17_logs/sha256.txt (d17_record.json a8e74070...).

2026-10-31 (D17 reviewed: audits/2026-10-31_d17_results_review.md; every stop number recomputed and matching; the
harness matches D17 and D17a, no bug found that could cause the drop): the project's sentence, verbatim: "D17
(report-only; licenses nothing under D11): with the set-4 ceiling held at its 3.0 mV start (M3), an aged 2.02 x w0
planted association read 118 of 150 cues against 135 of 150 on the same cues with set 4 frozen (D15), 20 losses
against 3 gains, one-sided exact McNemar p = 0.00024, so stop (1) fails and departure (c) as M3 fails as declared;
stop (2), which counts set-4 weight change only, held at -3.1%. Without the fix (arm N), set 4 cost 31% of the
increment and the read fell to 54 of 150. Under M3 the ensemble's set-4 weights fell, but population set 4 ratcheted
down (3.0 to 2.29 mV by day 5), CA3i rose by about a third, and the ensembles whose own weights fell least received
more inhibition and lost read. S10c's first step is next; S10c carries the set-4 rule, so the erosion is carried
unresolved."
Correction to my reading (the review's): set-4 weights onto the ensemble did not stay unchanged; they fell 24% while
read-time CA3i rose 36%, net inhibition about +2.5% pooled; the loss sits in the rounds where the weights fell least.
Weakness logged: check (ii) recomputes plant_level right after a reset, so it cannot catch drift during lived days.

2026-10-31 (owner decision after the D17 review), verbatim: "Accept D17's failure as declared; departures path closed for aged reads. Hold S10c's build for now. Two text-only plans, no runs: 1. The erosion: options between the D13 per-cell brake and M3 (no ratchet, judged by the read itself, rate-inclusive inhibition reported per round). 2. The shortest end-to-end learning test on D16 with the unchanged D13 set-4 rule: BTSP at cap 3 on set 1 (departures a and b for this test only), learn an event-place pairing on lived day 1, read fresh on day 2 with D15's battery, seeds 101 to 105. Predict the learned weight reached, the 1-day erosion from arm N's data, and P(read holds A1). Named checks: ECi and CA3i rates, loop gain on lived set 2, run-file fields. Cost and predictions for each. I'll choose after reading both."

2026-10-31 (D18 build checks, version b208875f, before any counted run): the 2-cell check passes (one plateau at ET 1:
the kernel's update at DT 0.25 ms W = 2.13862, fine integration at 0.005 ms 2.13851, difference 0.005%; the plan's
2.14 reproduced). Switch-off identity passes (seed 101, lived day 1 plus guard cues: state hash b434645a..., V hash and
626,081 spikes equal for D16Circuit and D18Circuit with the switch off). A 1% dry run of both arms completes; plateaus
fire in ensemble cells only (seed 101, P 6: 11 of 12 ensemble cells, 0 non-ensemble), but at 1% the 50 ms window
leaves ET near 0.06, so no weight change is seen there; NOT A RESULT.

2026-11-01 (D18, version b208875f, world 1, seeds 101 to 105, arms B (BTSP) and T (BTSP-off twin), PC two queues
about 23:45 to 00:01; report-only, licenses nothing; pending the neuro-auditor's review): all 10 jobs complete, no
fault; every round counts (G2); all gates pass on every seed (ECi and CA3i day rates, loop gain at most 2.0, run-file
fields, set 4 at 3.0 mV at the freeze, set 1 at or under 3 x w0).
- Primary: BTSP 146/150 against twin 0/150 on the same cues; 146 against 0; one-sided exact McNemar p = 1.1e-44:
  the day-1 pairings are DETECTED above the twin.
- A1 (reported readability bar): per seed 1.00, 0.97, 1.00, 1.00, 0.90; mean 0.973; 5 of 5: HOLDS.
- Per round: W at window end (before scaling) 2.42 to 2.62 x w0, after scaling 2.33 to 2.52; read level 2.16 to
  2.36; plateaus in 100% of ensemble cells, 0 non-ensemble; twin window W 1.22 to 1.26, twin read level 1.13 to 1.26.
- Controls: control false at most 0.033 per seed; cross P read G' at most 0.033; cross P' read G at most 0.067
  (seed 105); L0 at most 0.067 (seed 105). Extras: P's similar partner read for G 72/100 = 0.72; the non-similar
  route place (2, before the tavern) about 1/50.
- Rates: day 1 ECi B 17.6 to 24.1 Hz, T 11.1 to 16.0; CA3i B 9.6 to 10.1, T 8.8 to 9.0; loop gain B 1.10 to 1.75,
  T 0.67 to 1.75. During read cues ECi averages 38.5 Hz, max 106.9, 14.7% of read cues above 60 Hz (the gate is the
  day rate; reported as a concern).
- Predictions (D18 item 7): W at window end 1.944 to 1.979 MISSED (2.42 to 2.62); after scaling 1.862 to 1.893
  MISSED; read level 1.73 to 1.84 MISSED (2.16 to 2.36); hit 0.52 to 0.69 MISSED (0.973); A1 fails MISSED (holds);
  control false at most 0.033 MATCHED; cross at most 0.033 MISSED on one seed (0.067); L0 at most 0.033 MISSED on one
  seed (0.067); twin hit 0 to 0.10 MATCHED (0.00); McNemar p < 0.05 MATCHED; ensemble plateaus 0.95 to 1.0 MATCHED
  (1.0); non-ensemble 0 MATCHED; route-neighbour (non-similar) read about 0 MATCHED (about 0.02); similar partner
  0.3 to 0.4 MISSED (0.72); route-neighbour set-1 W 0.98 to 0.99 NOT MEASURED (not recorded by the harness); ECi day 1
  11 to 19 MISSED on 3 of 5 BTSP seeds (to 24.1), MATCHED on the twin; CA3i 7.5 to 9 MISSED on BTSP (9.6 to 10.1),
  MATCHED on the twin; loop gain 1.05 to 1.3 MISSED (to 1.75; gate 2.0 holds); PC about 37 min: about 16 min.
- Reading (mine, for the auditor): W is about 0.5 x w0 above the plan's integration. The twin's window W (1.22 to
  1.26) shows pair STDP adds about 0.2 in the same window; the rest suggests the plateau starts later than the plan's
  30 to 100 ms, when ET is higher (the 2-cell value at ET 1 is 2.14).
sha256 in results/d18_logs/sha256.txt.

2026-11-01 (D18 reviewed: audits/2026-11-01_d18_results_review.md; every number recomputed and matching; no build bug inflating W; one plateau per cell per window in all 15 event windows, so option (i) as declared): the project's sentence, verbatim: "D18 (report-only; licenses nothing under D11; world 1, seeds 101 to 105, set 4 inactive by rule, departures a and b, one plateau per ensemble cell per visit window): the three day-1 event-place pairings were detected at the day-2 morning read in 146 of 150 cues against 0 of 150 for the BTSP-off twin on the same cues (one-sided exact McNemar p = 1.1e-44), and A1, reported as a readability bar, held (mean 0.973, 5 of 5) against the predicted failure. The learned weight overshot the declared BTSP arithmetic (2.42 to 2.62 against 1.94 to 1.98 x w0); one plateau can give at most 2.14, so about half the increment is pair STDP inside the same window, driven by the doubled ensemble firing after BTSP. Of 19 scored predictions, 6 matched, 12 missed (the PC-time row missed by being cheaper) and 1 was not measured; ECi reached 107 Hz during detected cues, and the read is fresh, so nothing is said about aged reads or erosion."
Correction to my reading (the review's): the overshoot is pair STDP inside the window (ensemble cells fire 42.3 against 21.0 Hz in the twin), not a late plateau (at most +0.18). Logged weaknesses: the 2-cell check never ran the kernel; route-neighbour W, plateau onset and the BTSP/STDP split were not recorded; ECi reached 107 Hz during detected cues (ceiling not met in spirit).

2026-11-01 (owner decision after the D18 review), verbatim: "Yes to both, Milstein first. Draft both declarations, text only, then run them: (1) the single-cell Milstein 2021 reproduction through the real _kernel_d18, as the review bounds it (delay curves at low, middle, high start weight; Wmax 4.02; the single-spike variant); (2) the diagnostic arm recording BTSP and pair-STDP increments separately, plateau onset, CA3i at onset and route-neighbour W. Then the auditor gives the design question: should pair STDP on set 1 act at full strength during a plateau window, judged on in vivo evidence for Hebbian STDP at these rates, not on A1. Carry ECi at read (max 107 Hz) in every D18 summary."

2026-11-01 (D19, single-cell Milstein 2021 reproduction through the unchanged _kernel_d18; D18 version b208875f
before and after; 67 s on one process; report-only, licenses nothing; pending the auditor's review with D20): 79 rows,
78 pass. Kernel: every G1 (kernel = r1 to 0.0 exactly in every arm; one plateau in the scheduled step; IS 1.0002 at
plateau end; ET after a pulse 1.0; seeds identical; silent-trigger control W unchanged), G2 (kernel vs r2 at most
0.00053) and G3 row passes (2.1386; 1.9443, 1.9554, 1.9789, 2.0698; 2.8465, 2.9030, 2.9595; R changes 1.790, -0.758,
1.850, -0.482): "kernel reproduces the rule". Figure 5C (F2, A_fit 0.311 inside [0.2, 0.45]): every out-of-sample L1
row passes (Weq 1.059 at -5 s, 1.036 at +5 s, peak at 0 s; largest held change 0.883; most negative at W0 2.3 -0.467;
signs hold for W0 0.5, 0.9 and >= 2.1): "Figure 5C reproduced". L2 (paper prose) both pass at both velocities. The one
failed row is the auditor's own estimate for the literal reading (F1 Weq peak 3.335 against 3.39 +- 0.05; the largest
held change 5.32 is inside 5.5 +- 0.2); the literal reading does mismatch the figure, as predicted. Figure 5B (report
only): dW/dt at x 1, W 1 = 6.596 (6.60); minima -0.538 and -0.824 (about -0.53, -0.82); zero crossing 0.325 (0.33).
sha256 c2c7fe9a... (results/d19/d19_aacbc48d.json).

2026-11-01 (D20, recording arm on D18, version 684c598c, world 1, seeds 101 to 105, B-rec and T-rec, 10 jobs in
parallel on the PC 00:45:54 to 00:49:53 (rule 4 estimate: PC 5 min 0 EUR, neura-1 5 min plus 7 min setup, so PC);
report-only, changes no D18 number; pending the auditor's review): gates C0 (text identity), C1 (every B-rec and T-rec
file equal to D18's B and T run files: frozen hash, levels, day-1 rates, windows, every probe) and C3 (accounting to
5e-14; BTSP 0 outside set 1 and on non-plateau cells) all pass. EC(P) into ens(G), per round (15): W at window start
0.98 to 1.02; BTSP increment +0.88 to +0.93 x w0; pair-STDP net +0.49 to +0.73 (gross LTP +7.0 to +13.7, gross LTD
-6.4 to -13.1); end pre-scale 2.42 to 2.62; scaling -0.08 to -0.11; twin STDP net +0.17 to +0.32; B over T 2.0 to 3.6.
Plateau onset 25 to 448 ms after window start; ET at onset 0.18 to 0.56; CA3i in the 50 ms before onset 0 to 19 Hz.
Route neighbours: BTSP -0.017 to +0.056, STDP net -0.011 to +0.014, W ratio 0.97 to 1.06. ECi at read (detected P
cues): max 106.9 Hz (seed 101; mean 71.8, 21 of 30 above 60), other seeds max 50 to 62.5 Hz.
Predictions (D20 item 5): BTSP <= 1.14 MATCHED, narrower 0.60 to 0.98 MATCHED; STDP net 0.28 to 0.67 MISSED (to 0.73);
share after onset >= 0.8 MATCHED (1.00, but at 100 ms resolution with onset mostly in the first bin, so near-trivial);
B over T 1.8 to 3.0 MISSED (to 3.6); onset 25 to 100 ms MISSED (to 448); ET at onset 0.15 to 0.25 MISSED (to 0.56);
CA3i before onset 5 to 30 Hz MISSED (from 0); route BTSP +-0.01 MISSED (to +0.056); route STDP MATCHED; route W ratio
0.90 to 1.05 MISSED (to 1.056); non-ensemble BTSP 0 MATCHED; scaling -0.11 to -0.08 MISSED (to -0.077); ECi max 106.9
MATCHED. Reading: the D18 overshoot is BTSP about +0.9 plus pair STDP about +0.6, so STDP is about 40% of the window
gain; BTSP alone would end near 1.9 x w0, under the 2.02 readout margin.

2026-11-01 (D19 and D20 reviewed: audits/2026-11-01_d19_d20_review_and_stdp_question.md; numbers recompute; gates
hold). Corrections, the review's: D19's references reuse the harness's copy of the equations, so only the G3
integrations and figure reads are independent; the one failed D19 row was the auditor's own wrong estimate (exact
3.3353); "Figure 5C reproduced" is reworded "consistent with Figure 5C after one fitted amplitude". D20's split is
bookkeeping, not a counterfactual: BTSP alone would end about 1.96 to 2.01 per round (cells to 2.08; ESTIMATE), at the
2.02 margin, not clearly under it (my "about 1.9" withdrawn); about two thirds of the STDP net arrives after BTSP is
99.8% complete; the share-after-onset and CA3i-before-onset rows are uninformative. New concern: ECi averages 85 to
136 Hz across event windows. D18 carry line: ECi during detected read cues reached 107 Hz (max 106.9, seed 101; other
seeds 50 to 62.5 Hz). Design answer (Part B): pair STDP should not act at full strength during a plateau window;
recommended O5a, set-1 pair STDP off on a cell from its plateau onset to the end of that visit window (no free value;
twin unchanged); A1 then probably fails (read about 1.74 to 1.86, ESTIMATE), not chosen by it; a new deviation (D21),
about 6 min PC, money 0. Owner to decide.

2026-11-01 (owner decision after the D19/D20 review), verbatim: "Option 1: declare and run D21 (O5a) as the review drafts it, with the single-cell gate check first, the two D20 metric fixes and the ECi label fix. Predictions as written; A1 expected to fail, primary is still BTSP vs twin. Separately, text only: the auditor judges Wmax 4.02 vs cap 3 on in vivo data, i.e. whether our circuit at 4.02 gives weight and rate changes within Bittner 2017's measured range. Not run until I've read it. Log as open items: ECi 77 to 136 Hz in event windows, twin included (a D16 property); the CA1-fitted asymmetric rule applied to EC to CA3 against Li 2024's symmetric CA3 BTSP."
OPEN ITEMS (logged 2026-11-01, owner):
- ECi averages 77 to 136 Hz over event windows (D20 rate100 group 3: B 85 to 136, twin 77 to 93), twin included, so a
  D16 property; the day-rate gate (17.6 to 24.1 Hz) hides it.
- D18 to D21 apply the CA1-fitted asymmetric rule (Milstein 2021) to EC to CA3; Li et al. 2024 (Cell 187:6804) report
  symmetric BTSP at CA3 recurrent synapses in CA3.
ECi label correction (review item 8): D20's line "mean 38.5, 22 of 150 for detected read cues" was over all 150 P
cues; over the 146 detected cues the mean is 39.4 Hz and 22 of 146 are above 60 Hz; max 106.9 unchanged.

2026-11-01 (D21, O5a gate, version 98c46746, world 1, seeds 101 to 105, B and T, 10 jobs in parallel on the PC 01:15:15
to 01:19:15 (estimate 4 min, PC chosen over neura-1); single-cell gate check passed first (gated set-1 LTP and LTD
after onset exactly 0, ungated 299 and 292; BTSP anchors equal D19 to 1e-9); report-only; pending the auditor's
review): all 10 jobs complete; every gate passes (D18 gates, C1 twin bit-identical to D18's, C3, set-1 STDP into
ens(G) exactly 0 after the last onset bin in every window).
- Primary: BTSP 87/150 against twin 0/150; 87 against 0; one-sided exact McNemar p = 6.5e-27: DETECTED above the twin.
- A1 (reported): per seed 0.90, 0.43, 0.50, 0.77, 0.30; mean 0.58; 1 of 5: FAILS, as predicted.
- EC(P): BTSP +0.95 to +1.02, STDP net 0.00 to +0.02; W end pre-scale 1.96 to 2.01; after scaling 1.91 to 1.97; read
  level 1.83 to 1.91. Controls: control false, cross and L0 at most 1 of 10 per round. Similar partner read for G
  31/100 (D18 72/100); the non-similar route place 0/50.
- ECi at read over detected P cues: max 50.6 Hz, mean 15.3, 0 of 87 above 60 (D18: max 106.9). In-window ECi 79 to 124
  Hz (D20 B 85 to 136), CA3i 14.9 to 19.1 (15.6 to 21.1).
- Predictions (D21 item 7): W end pre 1.96 to 2.08 MATCHED; after scaling 1.87 to 1.99 MATCHED; read level 1.74 to
  1.86 MISSED (1.83 to 1.91, higher); A1 fails MATCHED; twin unchanged MATCHED; CA3i and ECi in-window lower than D20 B
  MATCHED (15 of 15 windows each). Hit 0.58 sits inside D18's original single-plateau prediction (0.52 to 0.69).

2026-11-01 (D21 reviewed: audits/2026-11-01_d21_results_review.md; every number recomputes; gate code matches D21 item 1; twin equal to D18's on all 252 probes per seed): the project's sentence, verbatim: "D21 (report-only; licenses nothing under D11; world 1, seeds 101 to 105, previously seen; set 4 inactive by rule; departures a and b; one plateau per ensemble cell per visit window; set-1 pair STDP off on a cell from its plateau onset to the end of that visit window): the three day-1 event-place pairings were detected at the fresh day-2 morning read in 87 of 150 cues against 0 of 150 for the BTSP-off twin on the same cues (one-sided exact McNemar p = 6.5e-27), and A1, reported as the readability bar, failed as predicted (mean 0.58, 1 of 5 seeds): the pairings are detected above the twin but not readable by the D10-style bar. The window gain was BTSP alone (EC(P) W at window end 1.96 to 2.01 x w0, read level 1.83 to 1.91); the similar-partner read fell from 72 to 31 of 100, and control, cross and L0 reads stayed at most 1 of 10 per round. ECi during detected read cues reached at most 50.6 Hz (mean 15.3, 0 of 87 above 60 Hz; D18 106.9 Hz), while ECi over event windows stayed 79 to 124 Hz (twin 77 to 93 Hz), an open D16 property. Of 7 scored predictions 6 matched; the read level missed high because lived decay differs by visit time. Nothing is said about aged reads, erosion, other worlds or fresh seeds." Replace the log's "Hit 0.58 sits inside D18's original single-plateau prediction" with: "Hit 0.58 is below the D15/D15s planted curve at these levels (about 0.71 expected) but within the round-to-round spread."
Corrections, the review's: the read-level miss is the auditor's single read/post ratio (lived decay depends on visit time: P 8 keeps 0.86 to 0.88 of the excess, P 6 and P 19 0.90 to 0.95), not ET at onset; the hit 0.58 is below the planted curve (about 0.71, ESTIMATE) but within the spread, so my log line 'inside 0.52 to 0.69' is withdrawn as two errors cancelling. The similar-partner fall (72 to 31 of 100) is mostly the lower level. Wmax judgement (audits/2026-11-01_wmax_402_vs_cap3.md, text only): keep cap 3, relabel its basis 'matched to the circuit's gain', withdraw 'about 3.1-fold'; 4.02 alone is above Bittner's in vivo mV and rate range for this circuit.

2026-11-01 (fan-in check, owner's "free check", no simulation, 2.5 s): EC(P) set-1 inputs per ensemble cell, seeds 101
to 105 (circuit wiring rebuilt per seed), against each cell's D21 read rate (mean over its round's 10 learned-state P
cues): 180 cells; fan-in 2 to 19, median 9; rate 0 to 54 Hz, median 6.3. r 0.88, R^2 0.78 over all cells; within
rounds R^2 0.80; between round means R^2 0.79. Rate by fan-in: <= 6 inputs 0 to 1.0 Hz, 9 inputs 8.1 Hz, >= 14 inputs
36 to 54 Hz. Reading: with 12 cells per ensemble the read depends on how many cells drew 10 or more EC(P) inputs; this
supports the A1-gap search's Fix 1 (larger ensembles average the draw).

2026-11-01 (D22, S10c step 1, timing only, NOT A RESULT): (1) chunked build: a run-time override of Circuit._connect
(500-row chunks of the same uniform stream). (2) Bit-identity on D13 (80c1c1fa, seed 101, days 1 and 2 plus guard
cues): plain and chunked give the same state hash 8b6770d7..., V hash, weight hash, 843,590 synapses and 1,081,660
spikes; 1 min 38 s, two processes: PASS. (3) Timing pilot at S10c size on D21 (CA3 8,000, CA3i 1,000, 120-cell
ensembles and registers, CA1r 1,080, EC5 1,080, ECi 270; weights compensated as D22 item 3), world 1, seed 101, lived
day 1 (96.2 simulated s), one process at a time (the 70% RAM rule left room for one 2.2 GB job): plasticity on 386.0 s
wall, 4.01 wall s per simulated s; plasticity off 162.4 s, 1.69; one D21 circuit builds in 3.8 s, the runner in 7.1 s;
14,589,160 synapses; peak RSS 1.58 GB after one circuit, 2.17 GB after the runner build and after day 1 (dense sleep
record included). Cells: 15,024 with EC (13,740 without the Poisson inputs). Day-1 rates (not judged): CA3 0.53 Hz,
CA3i 10.2, ECi 7.3, CA1r 1.1, EC5 0.6. D16 size for comparison: about 0.6 wall s per simulated s.
Projected full S10c path before any learning run (measured rates; neura-1 at x1.26 and 0.2452 EUR/h plus 7 min setup,
10 jobs in parallel by RAM): re-tune grid 5.9 to 11.8 CPU-h (neura-1 0.86 to 1.6 h, 0.21 to 0.39 EUR); route checks at
scale 0.8 to 1.8 CPU-h (0.05 to 0.09 EUR); 48-day decision run 8.4 h PC, 10.75 h cloud (2.63 EUR; one process); D10 on
S10c 10 seeds 7.3 CPU-h (1.04 h cloud, 0.26 EUR); a D21-style test at S10c 1.8 CPU-h (B 805 s, T 469 s per job; 0.08
EUR). Total: neura-1 13.2 to 14.1 h, 3.24 to 3.45 EUR; PC one job at a time 24 to 31 h. Test 9 amendment (ii) would be
11 h (PC rate) or 13 h (cloud rate) and 3.0 GB. A second re-tune grid (plausible per section 3.2) would add 0.21 to 0.39
EUR.

2026-11-01 (owner decision after D22), verbatim: "Go on the full S10c build, reordered: re-tune, route checks at scale, D10 on S10c, then the D21-style one-day learning test at S10c (5 seeds x 2 arms). Run the 48-day decision run only if that test detects the pairing above the twin. Declare the test 9 amendment (time and 3.0 GB RAM) before any run. Use neura-1 under the cloud safety rules unless the PC estimate with other programs closed is within 20 minutes. Same rules throughout: predictions declared first, no tuning on A1, stop where declared."

2026-11-01 (owner's answers to the S10c draft's three questions, audits/2026-11-01_s10c_declarations.md section 10):
- "within 20 minutes" means within 20 min of the cloud estimate (PC if no more than 20 min slower than neura-1; the
  earlier resource rule): D24, D25 and D27 on the PC (other programs closed), D26 and D28 on neura-1, each stage's
  one-line estimate re-checked at launch.
- L4 at S10c: at most 80 CA3 cells above 100 Hz averaged over any lived event window (G2's 1%), every such cell
  reported.
- D28 extends departures (a) cap 3 and (b) the deterministic event-driven plateau to the 48-day run, labelled as
  departures.
D24 waits for the literature check (audits/2026-11-01_s10c_literature_check.md, running).
Owner addition to the L4 answer (2026-11-01), verbatim: "At most 80 cells, and report how many fall in any one ensemble." So D25's L4 reports, per lived event window, the count of CA3 cells above 100 Hz inside each event ensemble (and the maximum over ensembles), beside the 80-cell gate.

2026-11-01 (D24 S10c re-tune on neura-1, commit 2171abc, 03:50 to 07:59, 4.15 h, about 1.02 EUR; tuning, world 1,
not a result; pending the neuro-auditor's review): server build check equal to the PC's (state hash 63f0c662...);
cross-machine A01 seed 101 identical to the PC run. Stage A (24 runs): A01 and A07 ran away (stopped by D24b at the
first window, CA1r or CA1 above 50 Hz); A05, A06, A10, A11, A12 failed on the under-active side; A02, A03, A04, A08,
A09 passed on both seeds; winner A08 (p_ca3_ca3i 0.04, w 8; p_ca3i_ca3 0.12), S_A 2.75 (CA3 0.41 Hz, CA3i 10.8, cue
mean 8.8%). Stage B on A08 (12 runs): B05 (w_ca3_ca1 9.0, w_ca1i_ca1 1.2) failed H1 (CA1i 82 Hz); the rest passed;
winner B01 (w_ca3_ca1 0.9, w_ca1i_ca1 1.2), S_B 3.82 (CA1 0.45 Hz, CA1i 12.4); second B02 (0.9, 3.6). Confirmation
(D13b gate, days 1 to 4, seeds 101 to 104): B01 failed gate (c) on all 4 seeds (cue mean day 4 below day 2: 6.9 vs
8.0, 7.7 vs 8.3, 7.6 vs 7.8, 7.7 vs 8.3%; gates a and b pass); B02 failed (c) on all 4 (7.45 vs 8.0, 7.42 vs 8.13,
7.57 vs 8.11, 7.77 vs 8.07). STATUS: "STOP: both ranked candidates failed confirmation (B01, B02)". D24 item 8: the
re-tune stops; no frozen file, no V_S10c; D25 to D28 are not run; no new grid (owner).
D13 comparison at 800 cells (read only): cue mean days 1 to 4: 48-day run 8.52, 7.23, 7.08, 8.21 (days 5 to 10 7.6 to
8.0); smokes 101 to 104 day 2 6.7 to 7.2, day 4 7.9 to 8.2 (recovered on all). S10c B01: 9.4 to 9.8, 7.8 to 8.3, 6.5
to 7.4, 6.9 to 7.7 (still falling on day 3, partial recovery on day 4); ensemble/other ratio 1.1 to 2.0 by day 4.
Literature (audits/2026-11-01_sparsening_scale_literature.md; PIECES rows 46 to 67): nothing found explaining slower
recovery at scale; per-cell inhibition change scales with the number of inhibitory inputs (about 4x faster at 120 than
30); balance requires inhibition to change faster than excitation (Vogels 2011; Zenke 2013; Weber and Sprekeler 2018);
no paper scales eta by 1/K_in; the only multi-day CA3 series (Karlsson and Frank 2008) is flat (29, 31, 30%); no day-1
to 4 CA3 series and no day-4-vs-day-2 gate found. Records in results/s10c_retune/cloud (sha256.txt).

2026-11-01 (D27r on neura-1, commit 80c7ae4, version 9bb7fc22, 08:14 to 08:45, 0.52 h, about 0.13 EUR; report-only on
the unfrozen candidate B01; pending the neuro-auditor's review): checks: D16-size identity B and T (497 and 252 probes
equal to D21), T against BTSP-off at S10c identical, D21 single-cell check, day 1 equal to the B01 confirmation runs on
seeds 101 to 104; all 10 jobs complete; every run gate passes (ECi and CA3i day rates, loop gain 0.95 to 1.10, L4 0
cells above 100 Hz and 0 per ensemble, set 4 at 3.0, caps, fields). Plateaus: 120 of 120 ensemble cells, 1 each.
- Primary: BTSP 47/150 against twin 0/150, 47 against 0, p 7.1e-15: DETECTED above the twin. Without seed 105: 36/120
  against 0/120, p 1.5e-11, detected. Seed 105 alone: 11/30 against 0/30.
- A1 (reported): per seed 0.30, 0.23, 0.40, 0.27, 0.37; mean 0.31; 0 of 5: fails.
- Read level 1.80 to 1.89 x w0 (D21 at 12 cells: 1.83 to 1.91). Controls, cross and L0 at most 1 of 10 per round.
  ECi at read (detected P cues): max 18.2 Hz, mean 10 to 12, 0 above 60.
- Predictions (D27r item 4): detected above the twin, P about 0.9: MATCHED; hit central about 0.80: MISSED (0.31);
  P(A1 holds) about 0.45: A1 failed.
- Reading (mine, for the auditor): at the same read level as D21, the hit fell from 0.58 to 0.31. With 120-cell
  ensembles and route weights scaled 1/10 to hold the total drive, the per-round spread that let some D21 rounds read
  well (fan-in R^2 0.78) averages out, so a mean drive below the read threshold now reads uniformly low. The A1-gap
  Fix 1 prediction assumed averaging helps; it helps only if the mean is above the threshold. The turn-on co-measure
  that would have located the threshold was not run (D27r builder's amendment).

2026-11-01 (D29 diagnostic (ii), PC, B01 seed 101, days 1 to 3, 41 min; diagnostics only; identity of days 1 to 3
with the B01 confirmation run: PASS). Day 3 (set 4's first active day), per synapse per day: Y (eta y_post at CA3i
spikes), Al (-eta alpha), X (eta x_pre at CA3 spikes), net:
- ensemble (1,013 cells): Y 3.46, Al -2.52, X 0.62, net +1.55 mV; rate/r0 1.29; coincidence share 0.62.
- non-ensemble, low r0 tertile: Y 0.86, Al -0.14, X 0.10, net +0.82; rate/r0 0.88; 70% net positive while below r0.
- non-ensemble, mid r0: Y 1.28, Al -0.46, X 0.13, net +0.95; rate/r0 0.71; 83% net positive while below r0.
- non-ensemble, high r0: Y 2.48, Al -1.49, X 0.24, net +1.23; rate/r0 0.82; 76% net positive while below r0.
Against the uncorrelated expectation (Y + X = rate/r0 x |Al| at independent spikes), the coincidence terms exceed it by
0.84 (low), 0.83 (mid), 1.50 (high) and 0.28 (ensemble) mV per synapse per day (diag_ii_excess.txt): spike
correlations, not rates, carry the positive offset; cells below their set point still gain inhibition. Prediction
(D29 item 1: high-r0 non-ensemble net about +0.4 mV, Y + X above |Al| while below r0, P about 0.75): direction MATCHED,
size MISSED (+1.23, three times the estimate).

2026-11-01 (owner request, queued until the auditor's D27r/O1 review returns), verbatim: "Design the stability side as one package of self-adjusting rules, not fixed knob values: fast feedback inhibition (existing), per-cell inhibitory homeostasis sensing slow rate (O1), and per-cell synaptic scaling on a days timescale, each with its target and speed taken from measured biology. Add a developmental settling phase before learning counts, so each brain finds its own balance. Include a sensitivity map showing the circuit works across a range of settings, not one exact point. Research first; at most two package options. Do above once review comeback"

2026-11-01 (D30 turn-on co-measure at S10c, PC, seed 101, frozen state equal to D27r T's; report-only): loop-cut hit
0.00 to 0.06 from 0 to 11 Hz external drive (realised 0.5 to 4.6 Hz per ensemble cell); at 15 Hz (6.7 to 6.9 Hz per
cell) hit 0.50 cut, 0.22 intact; the 0.80 switch point is not reached in the tested range (above 6.9 Hz per cell).
c1, c3, L1 to L3 pass. D27r's lived read drive on the same seed: 6.2 to 6.5 Hz per cell (D21 at 12 cells 8.3 to 27).
Prediction (D30 item 4, lived drive below the switch point where hit is about 0.3): MATCHED. Reading: with route
weights scaled 1/10 for 120-cell registers, the route needs about the same per-cell rate as at D16 size (D16 turned
on near 146 spikes/s over 12 cells, about 12 Hz per cell), while the re-tuned S10c inhibition holds the lived read to
about 6.3 Hz per cell: a per-cell drive gap, not only averaged-out luck.
Correction (owner, 2026-11-01), verbatim: "For the review: D30's switch point lies above the tested range, so state the per-cell drive gap as a lower bound (top of tested range minus 6.3 Hz), not as about 6 Hz. Say plainly whether self-adjusting brakes alone could close a gap that size, or whether more drive or a more sensitive readout is required."
So: the per-cell drive gap at S10c is a lower bound of 0.4 to 0.6 Hz (top of the tested range, realised 6.7 to 6.9 Hz
per cell with hit only 0.22 to 0.50 there, minus the lived 6.3 Hz); its upper end is unknown. My "about 6 Hz" (from a
D16-size estimate of about 12 Hz per cell) is withdrawn as a measured statement.

2026-11-01 (D29 twin (i) on neura-1, commit a00559c, 08:47 to 09:34, 0.78 h, about 0.19 EUR; diagnostics only):
B01 with set 4 never active (B01S4OFF), seeds 101 to 104, days 1 to 4; days 1 and 2 equal B01's on every seed. Cue
mean days 1/2/3/4: 101 9.83/8.01/6.85/6.04; 102 9.46/8.27/6.70/6.38; 103 9.35/7.83/6.50/6.40; 104 9.63/8.25/6.84/6.36.
Gate (c) fails on all 4 (day 4 below day 2 by 1.43 to 1.97 points). Against B01 with set 4 on (day 4 6.94, 7.68,
7.60, 7.66), set 4 raises the day-4 cue mean by 0.90 to 1.30 points. Ensemble/other 1.74 to 1.83 on day 4 (set 4 on:
1.60 to 1.96). Prediction (D29 item 2: excitation alone keeps day 4 below day 2 on at least 3 of 4 seeds, P about
0.6): MATCHED (4 of 4). Reading: the sparsening is driven by the excitatory side (pair STDP, sum conservation); set 4
partly offsets it by day 4 despite its coincidence offset (diagnostic ii); a set-4 fix alone (O1) cannot pass gate (c).
Correction (the review's): the D29 diagnostic (ii) log line above misquoted two correlation excesses; the measured
values (diag_ii_excess.txt) are low 0.84, mid 1.08, high 1.50 and ensemble 0.82 mV per synapse per day (not mid 0.83,
ensemble 0.28).

2026-11-01 (D27r, D30 and D29 reviewed: audits/2026-11-01_d27r_d30_diag_review.md; numbers recompute): event cells fire
mainly when a 0.5 Hz background kick (12.6 mV) meets at least about 2.4 mV of route depolarisation; at 120-cell
registers each relay spike adds 0.125 mV to an event cell (1.25 at 12), so the per-cue hit tops out near 0.80 until
the route alone drives about 12 to 14 mV (median now 1.9 mV; ESTIMATE): A1 is effectively out of reach for this reader
(the A1-gap Fix 1 prediction withdrawn). D27r 0.31 vs D21 0.58: about 0.18 from lower ensemble drive (6.2 vs about
10.5 Hz per cell), 0.09 from lost fluctuations (ESTIMATE). Drive gap lower bound 0.39 to 0.64 Hz per cell; brakes
alone cannot close it; a more sensitive readout is required. No cap near 7 Hz (gain per kick rises 0.32 to 0.41; 22% of
lived ensemble cells above 10 Hz); 6.3 Hz matches in vivo CA3 in-field rates (5.1 to 7.1 Hz, Mizuseki 2012). The switch
point is set by our choices (the relay 1/N rule of D14 and D23, D16's kick-only event cells), not biology. Fix 2 adds
about 0.7 to 1.9 mV (about 0 under a shared per-cell budget). O1 confirmed as the right correction for the coincidence
offset but alone P about 0.35 for gate (c); a days-scale synaptic scaling belongs in the stability package. Options:
R1 an in-vivo-like synaptic background for EC5 and the event cells instead of kicks, with a D10 control first (about
0.39 EUR, 6 to 10 h build); R2 Fix 2 under the budget, only after R1.

2026-11-01 (owner, folded into the stability package design request), verbatim: "Include R1 in the stability package design: the reader's in-vivo-like background (EC5 and event cells) is part of the operating point, settles in the settling phase, and its two background values plus the relay rule are axes of the sensitivity map. Values from in vivo whole-cell EC data, read before declaration. D10 positive control on the new reader before any read score. R2 waits until after."

2026-11-01 (owner decision on the stability package design), verbatim: "Approve P-A; draft D31 to D33 as declarations, text only. One addition: in M1, M2 and the confirmation, report per day (report-only, not a read score) the excitatory weight retained by planted or BTSP-potentiated synapses relative to the day they formed, with the design's predicted -5 to -13% per day as the prediction to score. No exemption of memory cells from scaling. P-B at the M1 centre only, as designed. Read Isomura 2006 and the Schmidt-Hieber supplement for layer V values before declaring R1."

2026-11-01 (D31 to D33 build, build checks; "build check, not a result"). New files only: cpm/circuit_pkg.py (PkgCircuit; _kernel_pkg generated from _kernel_d21 with 9 lines tagged "# D31/D32"; a0/pkg.py check-gen rebuilds the kernel and run() text and compares: equal), a0/pkg.py (PkgRunner on D27rRunner). Builder's readings, logged before any counted run: (1) the slow updates run at the boundary after each lived day in the order hand-back, H, w0_eff/targets/caps (and H_bg in settling), then the settling tracking of r* and w* last, so a day's error is read against the set point that day ran with; settling day S1 only sets rbar = r* = its waking rate and w* = set 4; world day 1 has no extra boundary (the last settling boundary is the advance into it). (2) Closure: the first day d >= 3 with days d - 1 and d both under 0.06 median |d ln r*| and 5% CA3 rate change. (3) Nursery seed 9003 (9001 and 9002 raise in cpm/world.py); a drawn "sleep" group is carried as "sleep#n" so it cannot start a sleep. (4) R1 constants recomputed from the kernel's own Euler PSPs: jump E 0.8077 (declared estimate 0.832), I 2.0319 (2.072), I/E 0.2508, variance 1.5708e-3 mV^2 s per Hz (1.58e-3), D0 9.861 mV at sigma 2, 1.5 Hz (9.86). (5) Retention split uses w0-weighted rho sums; equal to the declared form when w0 is uniform on the cohort (flagged per cohort). (6) relay_rule 1/sqrt is built with M2 (not needed before).
Check (c) PASS (results/pkg/checks/c.json): hand-back closed form 1.9e-16 relative; H closed form 0 and bounds clip; one _scale call 2.9e-16; settling bookkeeping closure day 5 = direct 5, r* bit equal; O1 mean change per synapse -0.14285 vs expected -0.14271 at rbar/r* 0.8 (+0.09%), 0 exactly at 1.0, +0.14285 at 1.2; post spikes locked 5 ms after pre give -0.14323 (within 0.3% of uncorrelated); product form: D19 harness on _kernel_pkg at H 1.0 equals D19's committed W bit for bit, at H 1.3 within 3.2e-14 (target 1e-9), all five anchors.
Check R1 (D32 item 6) FAIL (results/pkg/checks/r1.json): threshold removed PASS (Vm mean above rest 12.43/9.85/4.53 vs D 12.45/9.86/4.64; SD 1.008/1.987/3.851 vs 1/2/4; event counts within 0.7%). Threshold on at H_bg 1: rates 0.02 to 0.99 Hz against r_spont 0.75 to 3.0 (sigma 2: 0.10, 0.30, 0.99 Hz for 0.75, 1.5, 3.0), all 9 points OUT of the 30% band; the Brunel white-noise formula overestimates the rate under 5 ms synapses. Single-cell settling with the H_bg rule at sigma 2: oscillates between the bounds (day rates 0 to 18 Hz), final rates 8.43, 0.02, 0.00 Hz against 0.75, 1.5, 3.0: OUT of the 20% band. Prediction "single-cell checks of item 6 pass, P about 0.85": MISSED. D31 item 8 stop: the settling pilot is not run. Literature step started (rule: research before fixing); no fix made.
Switches-off checks PASS (results/pkg/checks/): (a1) arm B 497 of 497 probes, arm T 252 of 252, frozen hash, levels, windows and day-1 rates equal results/d21 w1_s101_B/T.json; (a2) day-1 state hash 63f0c662, V hash, spike count and synapse count equal results/s10c_retune/check_build.json; (b) scaling with tau_H infinite, hand-back with tau_H infinite and settling with 0 days are bit identical to off on lived days 1 and 2 (state 63f0c662 then fdac15dd). (a3) at S10c not yet run: it needs 2.2 GB and the PC is at 21.6 of 31.8 GB (68%), so it would break the 70% rule; it waits.
R1 failure follow-up (text only): literature step audits/2026-11-01_r1_check_research.md (synaptic filtering, Fourcaud and Brunel 2002, explains about 3x of the rate gap; shot-noise skew plausibly 1.2 to 1.6x more; the H_bg loop's measured per-day gain K about 8 against a stability limit of 4.33 with the 1-day sensor). Neuro-auditor: both failures are design errors, not build bugs; D34 drafted (audits/2026-11-01_d34_draft.md): numeric D0 from the kernel's own rate curve, log-rate error, H updated per waking window with per-day gain capped at 1/tau_rec, sensor 0.25 waking day, new checks including a CA3 gain measurement. It predicts the D31 pilot as declared would oscillate or pile up at the H bounds (P about 0.7). Waits for the owner; D31 stays stopped.

2026-11-01 (D34 build checks; "build check, not a result"). D34 pasted into DEVIATIONS with the owner's acceptance (879ba35). Code: a0/pkg.py (per-window log-rate H and H_bg rules, sensor T_s 18.1 s with rbar1 kept, H out of the day advance, closure adds median |d ln H_bg|; build-d0, check-r1b, check-e, gain/check-fg, check-h). Builder's readings, fixed before the runs: numeric D0 bracket Brunel -3 to +8 mV; G_bg at 3,000 expected spikes; (e)/(h) overshoot = largest excursion of ln H past 0 opposite the start; (f) the night's sleep after the measured day skipped (all arms alike), r* = the S1 waking rate.
Results: check-gen PASS; (c) PASS (window-rule closed form, kappa 0 bit unchanged); a1 B, a1 T, a2, b PASS on the new version.
Numeric D0 (results/pkg/checks/d0_build.json, written to a0/params_pkg_800.json and _s10c.json): sigma 1: 12.85, 13.12, 13.50; sigma 2: 10.49, 11.11, 11.87; sigma 4: 5.87, 7.02, 8.62 mV (r_spont 0.75, 1.5, 3.0). Minus Brunel 0.66 to 2.54 mV. G_bg 34.1, 28.7, 21.9 / 12.8, 11.0, 9.5 / 3.6, 3.7, 3.5. Predictions: D0 at sigma 2, 1.5 Hz in 10.7 to 11.3: 11.11 MATCHED; minus Brunel 0.4 to 2.5 larger at higher sigma: 2.54 at the top point, MISSED by 0.04; G_bg 22 to 40 / 12 to 20 / 2.5 to 6: 28.7 IN, 11.0 OUT, 3.7 IN, MISSED.
(r1-i) PASS; (r1-ii) PASS at all 9 points (27 held-out rates, all within 10%).
(e) FAIL 17 of 18: r_spont 0.75, tau_rec 1, start exp(-0.05): ln H reaches 0 by day 3 then wanders to +0.0173 on day 8 against the 0.0125 limit. Auditor (audits/2026-11-01_d35_draft.md): counting-noise wander, not overshoot; criterion mis-specified (measured from 0, whole path, about 1 SD tolerance); the miss stays on the record.
(f) G_single p10/med/p90 3.6/8.7/11.9 (ens median 5.0, other 9.3); common-mode median 0.53 (p10/p90 at the 1-vs-2-spike quantum, +-3.47); G_I median 2.1, p90 6.9; 64 and 45 of 160 secants undefined; r* after S1 median 0.078 Hz. G_ref,S = 11.93 written. Predictions: CA3 single-cell median G 4 to 15: 8.7 MATCHED; common mode below single cell: MATCHED.
(g) FAIL: p90 of K_S + K_O1 = 9.47 per day (limit 1); K_O1 p90 6.2, K_S p90 0.50. Auditor: real, driven by ensemble cells at 4 to 17 Hz (O1's error is linear in Hz); measurement artifact small. Prediction "(g) passes, P about 0.5": MISSED.
(h) FAIL 5 of 6: tau_rec 4, start exp(+0.1): day-8 read 0.613 Hz against 0.5 (+23%, limit 20%); this cell's G 21.1 is above G_ref,S 11.9. Prediction "(r1-ii), (e), (h) pass given (g)": not scored ((g) failed).
D35 drafted by the auditor (audits/2026-11-01_d35_draft.md) under the owner's pre-decision, but it needs owner decisions (log-rate O1 form, the gate limit 2 per day per class instead of 1, a longer gain read); not declared, nothing run. D31 to D33 stay stopped.

2026-11-01 (D35 build checks; "build check, not a result"). D35 pasted with the owner's decision and the declared overshoot, fresh seeds and (h') design (9dce6cd); code 5ea06de, fd5128f. check-gen PASS (O1 line now w x o1d). (c) PASS (O1 log form: mean d ln w within 5%, locked equals uncorrelated). (e) re-run on fresh seeds PASS, 9 of 9 pairs (paired overshoot at most 0.0006, limit 0.0125; reads within 20%). (h) re-run on fresh seeds PASS, 3 of 3 (paired overshoot at most 0.0008; reads 0.46 to 0.55 Hz).
(f') R 8 on neura-1 (the PC was at 70 to 71% RAM from its own apps, so no PC job fitted the 70% rule): first attempt failed in 2 s on a harness fault (O1 factor computed on S1 with no speed yet; O1 is at gain 0 on S1), fixed by computing it only after S1, plus a time-scaled cloud smoke step; second attempt 18 min, 144 runs, no traceback, about 0.08 EUR (both attempts about 0.10 EUR). G_ref,S 15.89 (was 11.93 on one day), G_ref,I 5.15, r_I,ref 16.80 Hz; undefined G_s 21, G_I 7 of 160, common mode 67 of 1,600; G_I median ensemble 1.73 vs other 2.79. Predictions: undefined G_I at most 20: 7 MATCHED; G_ref,I 4 to 8: MATCHED; ensemble G_I below other: MATCHED.
(g') on held-out seed 103 PASS: ensemble K p90 0.82 (8 cells; predicted 0.6 to 1.2, MATCHED); other K p90 1.27 (68 of 72 defined; predicted 1.1 to 1.7, MATCHED); (g'-2) margin 0.222 with t_max 8.91 s (limit 0.25, PASS). Report only: tau_O1 0.5 gives K p90 1.37 / 2.06 (other past the no-resonance bound, as predicted).
(h') FAIL: pair H: paired overshoot 0, reads 0.39 and 0.43 Hz; pair w4: overshoot 0.003 (limit 0.025), reads 0.37 and 0.40 Hz; target 0.5, band 20%. Observations (no new run): in pair H, ln H stays 0.08 apart from day 2 on while w4 moves the other way (3.42 vs 2.56 mV): S and O1 share one error and the harness has no hand-back, so the E/I split is left where it lands; all four reads use one read seed (179,000), so their noise is shared. Prediction "(h') passes all four starts, P about 0.7": MISSED. Owner rule: the package pauses and comes back to the owner. a1, a2, b re-runs on the D35 version not yet run (RAM). Report-only ensemble-rate analysis: audits/2026-11-01_ensemble_rate_report.md.

2026-11-01 (report-only, owner request; no rule or gate changes): (h') diagnostic on neura-1 (PC at 75% RAM from its own apps; 4 min, about 0.02 EUR), a0/d35_hp_diag.py, results/d35_hpdiag_cloud/.../hp_diag.json. Reference (H 1, w4 3) 0.515 +- 0.009 Hz; declared harness, independent seeds, 24 runs 0.483 +- 0.017 (no bias; per-run wander 12 to 24%); with the P-A hand-back: H+ 0.755, H- 0.291 (not recovered by day 6; the hand-back leaves S as the only lasting fix, this cell K_S about 0.24 per day), w4+ 0.509, w4- 0.430. The original (h') low reads were mostly one shared read seed. Set-2 literature (audits/2026-11-01_set2_literature.md): set 2 above biology (in-event CA3 3x to 9x, ensemble mean 2.1x to 8x, spike share 1.5x to 5.8x, event-cell rate 19x to 67x LEC, 7.5x to 33x fewer synapses; mean drive about 2x the central estimate, uncertain). Recommendation: audits/2026-11-01_hp_diag_and_set2.md.

2026-11-01 (owner, verbatim): "Agree: package stays paused; the auditor drafts D36 (set 2 toward biology), text only, for my approval before code. Targets on outputs: in-event CA3 5 to 7 Hz, ensemble waking mean near 1 to 2 Hz, at most about half of CA3 spikes; inputs from the literature report (many weak, low-rate synapses). D36 must also state: (1) how the BTSP plateau trigger is redefined under the new input, grounded in in vivo plateau rates (Bittner 2017); (2) how event cells' dual role (event input and route reader) is handled when their event rate drops; (3) which earlier results (D18 to D27r) lose their baseline and the order of re-checks, starting with a positive control. The 6-day window question waits until after D36." Neuro-auditor drafting D36 (text only).
2026-11-01 Neuro-auditor D36 draft written: audits/2026-11-01_d36_draft.md (text only; 10 owner decisions O1 to O10 in section 14). Not pasted; waits for the owner.

2026-11-01 (owner, verbatim): "Approve D36 with the recommended O1 (split), O3 (0.5 to 2.0 Hz, world 1 days 1 and 2), O4 to O7, O9, O10. O8 yes: run R0 before code. R0 runs with web access; every DOI and paper number in D36 is verified there before the entry is pasted. On O2: R0 must settle p* from per-pass plateau data (Bittner 2015, Grienberger and Magee 2022, Priestley 2022). The entry must also state plainly the consequence: at p* about 0.15, a one-event memory is carried by about 2 cells at 800 and about 18 at S10c, against the 100 to 150 floor. Propose, text only, how the later learning test should be designed under that (repeated exposures, size, or both). That's a recommendation, not part of D36's build. R0 also says whether set 1 (2.4x the PP unitary) should be brought to biology inside D36, to avoid calibrating twice." R0 started (literature agent with web access).
2026-11-01 R0 done (audits/2026-11-01_d36_R0.md): DOIs and numbers verified with 7 corrections; p* 0.10 (range 0.04 to 0.17, DERIVED from Priestley 2022); one-event carriers 1.2 (800) and 12 (S10c) at p* 0.10, OUT of the 100 to 150 floor; set 1 not changed inside D36. Auditor folding R0 into the final D36 entry.
2026-11-01 D36 final entry (R0 folded in, p* 0.10 DERIVED) pasted into DEVIATIONS from audits/2026-11-01_d36_final.md. Build next, in D36's re-check order (R1 first).

2026-11-01 (D36 build; "build check, not a result"). New files: cpm/circuit_d36.py (D36Circuit on PkgCircuit; _kernel_d36 and run() generated from cpm.circuit_pkg by a0/d36_gen.py, 6 lines tagged "# D36"), a0/d36.py. Builder readings, before any run: ELI sources appended after every cell, skipped in the membrane loop, spikes from default_rng([seed, 36, window index]) only while their group's events are on (r_off 0); set 2 ELI to ens(G) drawn from default_rng([seed, 36]) and appended after every synapse (no index moves); the reader's old set 2 kept in place, disabled, with w, w0, wcap, wstep and the package copies at exactly 0; thr 0 (never) until R4 writes d36_thr; D27r's L4 record is not produced by the D36 runner until R5 adds an ELI-based event test; two report fields (D20 accounting, w_max_ratio) divide by the zeroed weights and give NaN, to be excluded from those fields before R5 (no dynamics affected). check-gen PASS. B7 PASS (owner's request: 1,654 old set-2 synapses, every weight term exactly 0 after a plastic lived day and after a set-2 off/on toggle). B8 PASS (thr 0: 0 plateaus over the day's 3 event windows with 47,387 ELI spikes; kernel: thr 0 gives 0 plateaus, thr 1 gives 1). ELI set 2: 26,974 synapses (9 x 12 x 250 = 27,000 expected). R1 PASS: all 12 D19 grids through _kernel_d36 bit equal to D19's committed W, one plateau in the scheduled step.
2026-11-01 D36 R2 harness (a0/d36_r2.py: positive_control.D10Runner composed on RT.RouteRunner with D36Circuit, unedited D10; r_on 2.5 start value). 1% dry run on the PC complete (5 days and the battery, 245 MB). Placement: PC fits one job under the 70% RAM cap (about 160 min for 10 seeds); neura-1 10 in parallel about 27 min, about 0.12 EUR: cloud by the 20-minute rule, full safety set, smoke step first. Builder reading: D13's weight histogram also divides by the zeroed reader set-2 caps (NaN, report field only), fixed with the other two before R5.

2026-11-01 (D36 R2 on neura-1; "build check, not a result"): 10 seeds complete (1,568 simulated s each, 1.95 to 1.97 wall s per simulated s with 10 jobs, peak 376 to 380 MB). The first waiter's 60 min limit would have cut the battery; per the owner ("don't kill mid test and run keep it going") the server deadline was moved to 18:12 and a resumed waiter took over (run_d36_r2_resume.sh, same fetch and down). Job about 1.0 h, about 0.25 EUR; server deleted. Arm A PASS in both halves (A1 planted hit 1.00 and 1.00; A2 control and cross false 0.00 to 0.02; A3 L0 hit 0.013 and 0.007, McNemar p about 5e-45): hold rule A2/A3 holds. Arm C PASS in both halves (C1 difference 0.39 and 0.44, C2 L0 0.04 and 0.03, sign-flip p 0.0003). Arm B FAIL in both halves: planted correct 0 of 150 and 0 of 150, no-answer fraction 1.0 on every cue in every seed, planted and L0 alike (the event cue gives no CA1 answer at r_on 2.5 Hz, the uncalibrated start value). Prediction "arm A passes both halves, P about 0.75": MATCHED. Owner rule ("any failure stops and waits for me"): D36 stops at R2 on arm B.

2026-11-01 (owner, verbatim, pasted): "R2 noted. Take option 2: the auditor explains arm B before any further run, from the R2 logs only (no new compute). Include in the audit: CA3 ensemble spikes per event cue at 2.5 Hz (how many of the planted cells fire, and how many recurrent inputs each gets from its own ensemble). Literature (Guzman 2016) suggests completion needs roughly 10 own-ensemble inputs per member. Whether 3 to 4.5 Hz after calibration can reach that, by calculation. CA1's answer threshold and the set-3 plant path as the other candidates. Two corrections from full-text checks that affect D36: Priestley 2022 does not give p* 0.10 (field-formation is about 0.015 per cell per novel lap, about 0.08 per 30-lap block); Wu & Maass 2025 use 0.005 per item with no gate on postsynaptic drive, so the 'plateau AND strongly driven' condition has no support. Say what these change in D36. Bring back a ranked cause list and the decision options. No code changes until I decide." Neuro-auditor audit started (logs only).
2026-11-01 Arm B audit (audits/2026-11-01_d36_armB_audit.md, logs only): arm B structurally cannot pass (planted ens(G) to A(P) path about 1.16 inputs per A(P) cell, about 0.15 mV against a 12.8 mV gap; pre-D36 D10 also gave 0 A(P) spikes); ensemble nearly silent on event-only cues at 2.5 Hz (38 spikes over 300 cues); CA1 threshold and harness ruled out; owner's corrections leave p* 0.10 and the drive gate unsupported (D36 items 6.2 to 6.5, 11, B5, 15). Options A to D; waits for the owner.

2026-11-01 (owner, verbatim, pasted): "Approve A and B now, text only. C deferred; D folded into R4/R5 as a reported row. Provenance corrections: Priestley: the paper prints <40% BTSP-like fields (about 60% first novel exposure), field accumulation tau 3.9 laps familiar and 6.4 novel, and a place-coding fraction 0.13 to 0.27. The 0.015 per first novel lap and about 0.08 per 30-lap block are our reviewer's estimates from its data, not printed values. Tag them ESTIMATE, not OWNER-VERIFIED. They are consistent with a hazard that decays over the block (0.015 x sum of exp(-n/6.4) is about 0.10), not a constant one. Re-read the paper in the B1 literature pass and settle p* from printed numbers. 'About 10 own-ensemble inputs per member' is our inference from Guzman 2016, not a printed figure. Keep it NOT VERIFIED. For B2: use a per-cell stochastic plateau rate at the corrected p*, modulated about 2x by own input (Bittner 2015). No AND gate. Add B4: since carriers fall to about 0.2 per event at 800 cells and about 2 at S10c, lay out the scale options with numbers (carriers per memory, cost, time): a declared small-brain compensation of p*, a larger network, or memories built over repeats. Bring them to me before R3." Provenance note: the arm B audit's OWNER-VERIFIED tags on the two Priestley figures read as ESTIMATE, and the Guzman figure as NOT VERIFIED (owner). B1 literature pass started.

2026-11-01 (owner, full text of Guzman et al. 2016 Science 353:1117, PMID 27609885 read by the owner; values as printed): 7.3 +/- 1.9 coactive convergent inputs to fire a CA3 cell in vitro (50 Hz), about 3.3 estimated in vivo, model threshold >= 3 inputs; connection probability 0.92%; unitary EPSP 0.56 mV; conductance decay 6.71 ms; 1 to 2 contacts per connection; model 330,000 neurons, f 0.001 (330 active), clipped Hebbian rule; p 3% robust completion (capacity about 45,000), 1.5% impaired, 1% abolished; f 0.002 partly rescues (about 8,200); chain motifs rescue sparse connectivity (about 3,600); a 1/3-size network (110,000) failed to complete. DERIVED (owner, from printed numbers): own-ensemble inputs per member = p x ensemble size, about 10 at 3% (works), about 5 at 1.5% (impaired), about 3.3 at 1% (fails); working rule: completion needs own-ensemble inputs of about 3x the inputs-to-fire count. To be used in D36a B4 (sent to the drafting auditor).
2026-11-01 D36a draft (audits/2026-11-01_d36a_draft.md, neuro-auditor, text only): p* 0.021 (range 0.017 to 0.025; CA3 stress 0.006 to 0.013) per ensemble cell, first own-event window, denominator = event-responsive cells drawn at random; eligibility q 0.144 per memory with hazard 0.145 per window (model trap handled); B2 stochastic rate x (own drive)^2.26 clipped to 1/2.24..2.24, no gate; B4 table; model inputs-to-fire 9 to 79 against 3.3 to 7.3 in biology, so no priced option meets Guzman's derived completion rule. Owner decisions M1, T1, S1 to S5 pending. Not pasted.
2026-11-01 D36a pasted with the owner's rulings (M1 identity proof, T1 build, S1 none, S2 per memory, S4 p* 0.021, S3 provisional, S5 (a) and (c) with (c) ahead of the learning entry) and addendum 1 (owner full-text round 3: the 100 to 150 floor restated as about 20 own-assembly inputs per member; B4 re-read: recommended (i-a) gives 11.4 to 13.0, OUT). RESEARCH_QUEUE Q2 (inputs-to-fire, before the learning entry) and Q3 (fast in-event controller, package) added.

2026-11-01 (D36a build; "build check, not a result"). Kernel: the trigger line (tagged "# D36a") starts a plateau at the scheduled step plat_step[i] when sched_on, and keeps the base count threshold when sched_on is false, so switch-off stays the base (a builder change from the draft text, which replaced the line outright and would have broken B1a/B1b). Runner: the per-cell stochastic schedule of D36a item 3 (eligibility default_rng([seed, 36, 3, g, P]); window draws default_rng([seed, 36, 4, window index]); m = clip((D/D0)^2.26, 1/2.24, 2.24); pools per (world seed, group, place)). T_ref (median own-event visit window, world 1) = 5.947 s (logged; h_s 0.02634 per s). check-gen PASS. B5' PASS (eligibility 0.1454 in 0.135 to 0.153; plateau draws 0.1487 in 0.136 to 0.154; first-window p* 0.0201 against 0.0209, in 0.0183 to 0.0235; depletion at 1, 5, 10, 30 windows 0.0203, 0.0803, 0.1151, 0.1445 against 0.0209, 0.0782, 0.1139, 0.1427, all inside). B5'k PASS. R1 PASS on both paths (24 of 24 grids bit equal, one plateau each). B7 PASS, B8 PASS (D36a form, q 0: 0 scheduled, 0 plateaus). B6' PASS (3 scheduled windows, 1 plateau scheduled and realised, recomputation exact). M1 PASS: plasticity-off D10 1% dry outputs of the D36a version bit equal to the D36 version's (2,191 probes, rates, templates, freeze hash, D10 block); per the owner this counts as the D10 record. Note: these checks ran with the PC at 70 to 71% RAM from its own apps (single small jobs). Next: R3 (B1a to B6 of D36 item 9).

2026-11-01 (D36 R3, PC part): B2 PASS (9,000 sources; K per (cell, group) 212 to 277 inside the 99.9% bounds 205 to 295; no ELI synapse onto a non-ensemble cell; reader old set 2 all 0 and disabled). B3 PASS (peak 0.30006 mV). B4 PASS (in-event arrival rate / (K x r_on) 0.9996 to 1.0091 over 100 s; 0 spikes outside events). **B1c FAIL**: with every event stripped, 41 ELI spikes and V, counts and w of the existing cells differ from the base. Diagnosis (read-only, no code change): no set_events call carried a group, so no ELI raster was made; the kernel's skip line is "if ext_on and ext_skip[i]: continue", so in every window without events (ext_on false) the ELI cells run the membrane update with noise_mv, draw from the kernel's random stream and fire rarely by noise. A build bug against D36's declaration ("never draws from the kernel's stream"); B1c found it. It affects every D36-on run so far (B7/B8, B6', R2 and the M1 comparison, which compared two versions with the same bug). Stopped for the owner. Verification pass written (audits/2026-11-01_verification_pass.md).
2026-11-01 D36a fixed version: PC re-checks all PASS (check-gen; R1 both paths; B7, B8; B5', B5'k; B6' exact; R3 local B1c now 0 ELI spikes with V, counts, w, theta bit equal to the base, B2, B3, B4). R2 pass rule set to arms A and C (D36a Part A). Next: neura-1 job a0/d36a_cloud.sh (R2 re-run as the D10 record, then B1a and B1b only if R2 passes), expected about 100 min, hard limit 200 min, about 0.45 EUR.

2026-11-01 (owner-approved PC re-run of D36 R3 B1a; "build check, not a result"): on the PC, switch off, arms B and T equal D21's committed files in every field, levels included (B 497 of 497 probes, T 252 of 252; frozen hash, levels, day-1 rates, windows): PASS on the reference machine. neura-1's levels were printed only to 3 decimals in its run log (B 1.908, 1.848, 1.834; T 1.217, 1.232, 1.182), equal to D21's full values (B 1.9076186860722935, 1.8479595924828445, 1.834297852293397; T 1.216525588767837, 1.232124407888016, 1.1820888039128299) at that precision; the full neura-1 run files were not fetched, so the size of the difference (last-bit ULPs or larger) cannot be measured from what is home. PC: numpy 2.4.6, numba 0.67.0 (both pinned in requirements.txt, so the same on neura-1), Intel family 6 model 183 (i7-13700K), numpy SIMD baseline X86_V2, found X86_V3 (AVX2); neura-1's CPU flags were not recorded. The owner's advance ruling needs the neura-1 difference shown to be last-bit, so B1a is not yet recorded; waits for the owner.

2026-11-01 (owner decision, verbatim): "B1a: record PASS on the reference machine (PC), all fields bit-equal to D21 including levels. This extends my earlier ruling; recorded as owner decision. Run option A in parallel as a separate machine-reproducibility check (not gating R4): short neura-1 job, arm B only, fetch the full run file, record CPU flags and numpy.show_config(), compare levels to D21 bit by bit and give the ULP size. About 15 min, about 0.07 EUR. If last-bit only: declare that exact-equality checks on float reductions compare on the machine that made the reference; cross-machine runs compare within the measured ULP band. If larger: stop and report before any neura-1 run that is compared to PC references (R6, R7, R9). Fix cloud.sh so every compared run file is fetched home before the server deletes itself. Proceed with R4 on the PC now." Recorded: D36 R3 B1a PASS (PC, reference machine), arms B and T. Fetch fix: neura-cloud/jobkit.sh job_end now copies a job's whole results tree home (JOB_FETCH_REMOTE, JOB_FETCH_LOCAL) on every exit path before down (backup jobkit.sh.bak_20261101). ULP check launched (neura-cloud/run_d36_ulp.sh).

2026-11-01 (D36 R4 on the PC; "build check, not a result"): calibrated r_on = 2.804 Hz (pooled median own-event rate 6.016 Hz over seeds 101 and 102, inside 6.0 +/- 0.2; bracket 0.61 Hz at 1 Hz and 17.6 Hz at 5 Hz contains the target; 6 bisection steps), written to a0/params_d36_800.json and a0/params_d36_s10c.json with t_ref. Predictions: r_on inside [1, 5] (P 0.8) MATCHED; value 2.5 to 4.5 Hz (P 0.6) MATCHED. Row D (reported, not gated): ensemble rate on event-only cues 0.031 Hz (seed 101) and 0.000 Hz (seed 102), max 0.28 Hz; prediction "below 6 Hz" (P 0.75) MATCHED. R4 ran with 2 small processes at 70 to 73% RAM (owner: "Proceed with R4 on the PC now").
D36 machine-reproducibility check (neura-1, arm B; 6 min, about 0.03 EUR; full files home through the jobkit fix): neura-1 is an AMD EPYC Genoa with AVX-512 (numpy found X86_V3, X86_V4, AVX512_ICL); the PC is an i7-13700K (numpy found X86_V3 only); numpy 2.4.6 and numba 0.67.0 on both. Bit by bit against D21's file: read_level and every other levels field equal; only overlap_P_Pc differs, by 6, 94 and 18 ULP (relative 7.4e-16, 1.2e-14, 2.2e-15) in the three rounds. overlap_P_Pc comes from the world's place-overlap matrix (cpm/world.py), so the float reductions that build the world differ across the two CPUs. By the owner's rule ("If larger: stop and report"), 94 ULP is larger than last-bit: stopped before any neura-1 run compared to PC references (R6, R7, R9).

2026-11-01 (D36 R5 on the PC, 800 cells, held-out seeds 103 and 104, r_on 2.804 Hz; "build check, not a result"; NaN report fields fixed in the D36 runner first: D20 accounting, w_max_frac/w_min/w_max_ratio, D13 and guards set-2 histograms now leave out the zeroed reader set 2, no dynamics change). **T1 FAIL**: in-event median 1.31 Hz (103) and 3.03 Hz (104) against 5 to 7 Hz. T2 IN: ensemble waking mean 0.69, 0.76 (103) and 0.72, 0.75 Hz (104) on world days 1 and 2 (prediction 0.80 to 0.93 Hz, P 0.6: MISSED, just below). T3 IN: share 0.154, 0.147 and 0.160, 0.141 (prediction 0.25 to 0.45: MISSED, lower). T4 (reported): non-ensemble day-1 rate 0.557 against base 0.475 Hz (103, +17%) and 0.572 against 0.498 (104, +15%), OUT of 10% (prediction P 0.7 MISSED). Plateaus: 2 cells in 1 of 7 event windows (103), none in 7 (104). Row D: event-only ensemble rate 0.15 and 0.03 Hz. Note: R4 calibrated on nursery day 1 with plasticity off; T1 as declared measures nursery day 2 (plasticity off) after a plastic day S1, so T1 differs from the calibration in day, schedule, seeds and the preceding plastic day. Stopped for the owner.

2026-11-01 (D36 R5 diagnostics, owner-approved, PC, report-only; r_on 2.804 Hz): (1) seed effect, R4's measure (nursery day 1, plasticity off from the start) on held-out 103 and 104: in-event median 5.34 and 5.25 Hz (IN 5 to 7): the calibration carries across seeds in its own condition. (2) day effect, day 2 after a plasticity-off day 1, 103 and 104: 4.04 and 5.34 Hz. (3) plasticity effect, T1 as declared on the calibration seeds 101 and 102: 2.90 and 3.17 Hz (against 6.0 in calibration): the plastic day S1 roughly halves the next day's in-event rate. Recorded fields: the set-2 sum per ensemble cell relative to its w0 sum stays exactly 1.000 after the plastic S1 (sum conservation holds the sum; how it is redistributed was not recorded); in-event set-1 drive 9.8 to 10.4 mV in all six (unchanged); in-event CA3i rate 10.4 to 10.9 Hz in (1) and (2) against 13.3 and 12.4 Hz after the plastic S1 in (3). Item (4) from existing logs: R5 did not record set-2 weights or in-event set-1/CA3i drive for 103 and 104 (not logged). Candidates for the fall after a plastic day (not tested): D4 excitability homeostasis (theta offsets lowered for cells active in many visit bins), set-3 recurrent STDP raising CA3 and so CA3i drive (CA3i +20 to 30%), set-2 redistribution inside a constant sum. No recalibration, no tuning, no T1 change. Literature step running.

2026-11-01 (D36 R5 option C, owner-approved, PC, report-only, seeds 101 and 102, 4 min): (i) D4 excitability homeostasis off, (ii) recorded, (iii) set-4 off gave bit-identical results (in-event medians 2.900 and 3.174 Hz; CA3i 13.33 and 12.41 Hz), the same as diagnostic (3). After the plastic S1: theta 0.0 mV for ensemble and other cells (D4 made no change); set-4 gain 0 on S1 (enter_nursery sets istdp_from_day 2) and set-4 change 0.0 mV; set-3 w/w0 1.000 onto ensemble cells, 1.001 and 1.002 from them; set-2 spread per ensemble cell CV 0.000 and 0.013, max/w0 1.00 and 1.05; Vogels target rho0 = alpha / (2 tau) = 0 Hz (alpha not set before day 2). Predictions: "Vogels main cause, recovers to 5 to 7 Hz, P 0.35": MISSED (no recovery; set 4 inactive); "set-4 onto ensemble rises more than onto other, P 0.7": MISSED (no change); "D4 main cause, P 0.5": MISSED; "ensemble theta negative and larger, P 0.7": MISSED (0). Reading: no homeostatic controller acted on S1, and the recorded weights barely moved, so the fall is not a controller side effect. Untested: set-1 changes per synapse on S1 (BTSP plateaus, pair STDP; the in-event set-1 drive mean was unchanged at about 10 mV) and the day-2 schedule itself on seeds 101 and 102 (diagnostic (2) was run on 103 and 104 only). Literature (audits/2026-11-01_familiarity_lec_literature.md): CA3 population and in-event rates do not fall with familiarity (Karlsson and Frank 2008 full text, Larkin 2014); in vivo PP responses rise or hold after experience; the model's 50 to 78% fall has no biological basis.

2026-11-01 (D36 R5 option D, owner-approved, PC, report-only, 5 min; per-window records in results/d36/checks/r5d.json). Diagnostic (2) on 101 and 102 (day 2 after a plasticity-off day 1): day-2 window in-event rates 7.91, 6.96, 15.05, 5.52 Hz (101, median 7.44) and 9.09, 8.22, 7.05, 8.09 Hz (102, median 8.15). Owner's prediction "2.5 to 3.5 Hz, schedule effect, P 0.7": MISSED; the fall is not the schedule. T1 (plastic S1) on 101 to 104, day 2 window medians 4.46, 5.16, 4.46, 4.27 Hz; the same day-2 windows of 101 at P 19 G 3 go from 7.91 Hz (no plastic S1) to 4.05 Hz, with CA3i from 10.4 to 13.7 Hz and set-1 drive 10.11 against 10.07 mV. Day-2 CA3i after a plastic S1: 12.1 to 14.0 Hz in every window on every seed, against 9.7 to 13.0 without. Set 1 after S1: 96 to 99% of set-1 synapses changed, mean w/w0 1.0002 to 1.0003 onto ensemble and other cells (sums held), onto-ensemble p5/p50/p95 0.88/0.99/1.17, max 2.93 to 2.95 (one-plateau BTSP cap), min 0.02 to 0.10; 1 to 3 plateaus on S1. During S1 itself, set-1 drive in event windows rises to 11.1 to 14.2 mV (against 9.5 to 11.2 without plasticity). Metric note: the per-window mean over ensemble cells (this record) and R4's cell-pooled median are different measures; days have only 4 or 5 own-event windows, and multi-group windows (for example P 12) give the highest rates, so one or two windows set a day's median. Reading (not tested): the plastic day leaves CA3i 20 to 30% higher on the next day while set-1 drive at the event places is unchanged, so the leading candidate is set-1 pair STDP redistributing weights during S1 and raising non-ensemble CA3 activity, and with it CA3i (R5's T4: non-ensemble day-1 rate +15 to 17% against the base). No calibration change.

2026-11-01 (D36 R5 options F and G, owner-approved, PC, report-only, 5 min; results/d36/checks/r5fg.json). F (set-1 pair STDP off during S1, BTSP kept): day-2 window medians 7.83 (101) and 8.63 Hz (102), mean CA3i 10.94 and 10.25 Hz, against T1 4.46 and 5.16 Hz with CA3i 13.33 and 12.41 Hz, and no-plasticity 7.44 and 8.15 Hz with CA3i 11.16 and 10.41 Hz. Predictions: "F recovers to 6 to 8 Hz" (builder and owner P 0.6): MATCHED on 101, MISSED on 102 (8.63, above the band; the recovery is complete, slightly above the no-plasticity value); "CA3i about 10 to 11 Hz": MATCHED on both. G: non-ensemble CA3 rate in day-2 event windows 0.517 and 0.522 Hz after the plastic S1, against 0.392 and 0.395 (no plasticity) and 0.392 and 0.383 (F): +32%; prediction (builder P 0.7, owner P 0.75) MATCHED. Set-1 drive at the day-2 places onto non-ensemble cells: 10.13 to 10.44 mV (T1) against 10.10 to 10.27 (no plasticity); their set-1 w/w0 from EC(P) p5/p50/p95 0.90/0.996/1.25 to 1.27 at places 19 and 14 (and 0.90/0.995/1.15 at place 12) after the plastic S1, against 1.0/1.0/1.0. Distributions after S1 (all plastic sets): set 1 0.90/0.99/1.12 (T1) and 1.0/1.0/1.0 (F); set 2 0.92/1.00/1.08; set 3 0.96/1.00/1.04; set 4 1.0/1.0/1.0. Reading: set-1 pair STDP during a plastic day spreads non-ensemble cells' EC weights (an upper tail +25% at the event places, sums held by sum conservation), non-ensemble firing rises 32%, CA3i 20 to 30%, and the ensemble's in-event firing halves; with set-1 pair STDP off on S1 the fall disappears. Lesson (owner): means hide redistribution under sum conservation; distributions (5th/50th/95th) are reported for every plastic set from now on. The effect is in the base rule (set-1 pair STDP with sum conservation, since D4/D4b), so earlier plastic results may carry it (list in the report to the owner). Literature step started (in vivo EC-to-CA3 pair STDP, bounds, heterosynaptic balance, stability of non-coding cells' place input over a day).
2026-11-01 (owner): F and G noted, set-1 pair STDP on the plastic day is the confirmed cause. Literature step extended (BTSP vs pair STDP as the shaper of EC place input in vivo; any in vivo PP-CA3 pair STDP). After it: propose one report-only re-run of the most informative past learned-memory read (D27r one-day read, hit 0.31) with set-1 pair STDP off on the plastic days, BTSP kept, predictions declared first. No fix, calibration or T1 change.

2026-11-02 (literature step, audits/2026-11-01_ec_ca3_stdp_literature.md): no pair-STDP study at perforant path to CA3 found, in vitro or in vivo (NOT FOUND); at physiological Ca single-spike pairs change nothing (Inglebert 2020); the model's pair step (4.0% of w0 per pair) is about 16x slice values at high Ca (DERIVED); in vivo place input is reshaped mainly by BTSP (Bittner 2017; Madar 2025: BTSP "rather than Hebbian STDP"); CA3 stable over a day (Karlsson and Frank 2008, Mankin 2012, Dong 2021); the model's +33% non-coding rate is OUT.
Declared before the run (report-only re-run of D27r with set-1 pair STDP off on the plastic day, BTSP, D21 gate, sum conservation and sets 2 to 4 as D27r; S10c B01 with D27r's set 2 (not D36's); seeds 101 to 105, arms B and T; neura-1, the machine of D27r's own reference; a0/d27r_nostdp.py). Predictions (builder ESTIMATE): pooled hit rises above D27r's 0.31, inside 0.35 to 0.60 (P 0.55); still detected above the twin (McNemar one-sided p < 0.05; P 0.9); twin hit stays at or under 0.05 (P 0.85); A1 (mean at least 0.80 on 4 of 5 seeds) still fails (P 0.85); seed 105 stays the strongest seed (P 0.6); day-1 non-ensemble CA3 rate lower than D27r's day 1 (P 0.7).

2026-11-02 (report-only D27r re-run with set-1 pair STDP off on the plastic day; neura-1, 29 min, about 0.12 EUR; results/d27r_nostdp_cloud/): pooled hit 82 of 150 (0.547) against D27r's 47 of 150 (0.31); twin 0 of 150; McNemar one-sided p 2.1e-25, detected above the twin; without seed 105, 65 of 120 (0.54) against D27r's 36 of 120 (0.30); per-seed hits 0.50, 0.70, 0.47, 0.50, 0.57; A1 fails (mean 0.55, 0 of 5 seeds at 0.80); all gates pass. Day 1 (the plastic day, read at its end): CA3 0.437 to 0.443 Hz against D27r's 0.407 to 0.417, CA3i 13.97 to 14.30 Hz against 12.01 to 12.48, non-ensemble active fraction on guard place cues 0.115 to 0.118 against 0.092 to 0.098. Predictions: hit inside 0.35 to 0.60 (P 0.55) MATCHED; detected (P 0.9) MATCHED; twin at or under 0.05 (P 0.85) MATCHED; A1 still fails (P 0.85) MATCHED; seed 105 strongest (P 0.6) MISSED (seed 102, 0.70); day-1 non-ensemble lower than D27r (P 0.7) MISSED (higher: B01 was tuned with set-1 pair STDP on, so removing it shifts the day-1 operating point up). Reading: set-1 pair STDP on the plastic day cost about 0.24 of hit at S10c (0.31 against 0.55), so the drift also weakened the stored or read trace, not only next-day rates. Report-only; licenses nothing; no fix.
2026-11-02 (owner ruling): D27r re-run accepted; draft D37 (text only) removing set-1 pair STDP from the base rule, BTSP and sum conservation kept (neuro-auditor drafting). jobkit: the full fetch is now limited to the job's own folder (a bare results tree is refused); the D27r re-run's server deleted itself at 00:45 after copying 1.9 GB (job 0.48 h, about 0.12 EUR); the 1.9 GB copy (snapshot leftovers) sits in results/d27r_nostdp_cloud/full.

2026-11-01 (owner ruling on the machine difference, recorded late; verbatim): "Machine difference: noted (overlap_P_Pc only, up to 94 ULP, world build, AVX-512 vs AVX2). Rulings: 1. Run R5, R6 and R7 on the PC (owner's cloud rule: cloud only if it saves 20 min or more and costs under 1 EUR; R6 about 34 min, R7 about 26 min on the PC). Mind RAM: one job at a time if the PC is above 75%. 2. Before any future neura-1 run compared to PC references: build each seed's world once on the PC, serialize it, ship it, and have the runner load it with a hash check instead of rebuilding. No change to cpm/world.py logic; declare it as a runner change. Plus a guard: each cloud run checks its threshold-based world choices (pairs, items) equal the PC's. 3. Kernel and state comparisons stay exact everywhere."
2026-11-02 D37 draft written (audits/2026-11-02_d37_draft.md, neuro-auditor, text only): set-1 pair STDP off through set 1's wstep 0 behind a switch (kernel unchanged); sets 2 and 3 keep pair STDP (owner decisions S1, S2); predicted set-1 spread after a plastic day 1.000/1.000/1.000 over all synapses (plateau cells 1.97 to 2.03 x w0 on EC(P), 0.950 to 0.952 elsewhere); B01 re-check R6a; resume order C1 to C5, R5 T1 on 105 and 106 with a paired plasticity-off arm. Decisions S1 to S4, O3, T1 pending.

2026-11-02 (D37 build checks, PC, 9 min): C1 PASS (switch off equals D36a: state hash, V hash, spike count); C2 PASS (set-1 wstep exactly 0 after all 404 run calls of a plastic day); C3 PASS (R4's final step, seed 101, r_on 2.8040: own-event rates and event-only rates bit equal under D37, so r_on stands); C4 PASS (D37 T1 on 101 and 102 equals the F rows exactly: after-S1 distributions and every day-2 window, medians 7.83 and 8.63 Hz); C5 PASS (every non-plateau set-1 weight exactly w0; the one plateau cell: EC(P) 1.958 x w0, other inputs 0.937, against predicted 1.97 to 2.03 and 0.950 to 0.952: MISSED, slightly low).
2026-11-02 (D37 R5 on fresh held-out seeds 105 and 106, PC, 7 min; results/d36/checks/d37_r5.json): **PASS.** T1 in-event median 6.41 (105) and 6.64 Hz (106): IN 5 to 7; paired plasticity-off arm 6.15 and 7.00 Hz; T1/paired 1.043 and 0.948. T2 ensemble waking mean 0.70, 0.82 and 0.70, 0.75 Hz: IN. T3 share 0.178, 0.209 and 0.173, 0.185: IN. T4 non-ensemble day-1 rate 0.496 against base 0.479 (+3.5%) and 0.494 against 0.484 (+2.1%): IN 10% (it was +15 to 17% with set-1 pair STDP). Plateaus 3 cells in 7 event windows on each seed. Row D event-only 0.09 and 0.03 Hz. Predictions (D37 item 7): P(both T1 IN) about 0.3: MATCHED; T1/paired in 0.9 to 1.15 (P 0.8): MATCHED. Next: R6 (S10c held-out T1-S, T2, T3 and the 4-day B01 re-check R6a on neura-1 with the PC-built world shipped).
2026-11-02 D38 build check PASS on the PC (one 800-cell lived day equal with and without the shipped world; worlds 1 and 9003 in results/worlds with sha256 and choice fingerprints; module a0/world_ship.py, a0/worlds.py untouched). R6 and R6a harness a0/d37_r6.py and a0/d37_r6_cloud.sh (D38 guard gated, 1% smoke, 8 jobs: R6 T1-S and world on 101 and 102, R6a 4 days on 101 to 104; filters on days 1 and 2 gated, 4-day filters and gate (c) reported). neura-1 expected 45 min, limit 90, about 0.2 EUR. The PC smoke at S10c was skipped (2.4 GB would pass the 75% RAM line); the cloud smoke runs first and stops the job on any fault.

2026-11-02 (D37 R6 and R6a on neura-1, commit ca899a4, 57 min, about 0.23 EUR (server deleted 04:44, billing stopped); results/d37_r6_cloud/results/d37_r6/, evaluate.json): **R6 FAIL** (one of two seeds misses T1-S); R6a filters on days 1 and 2 pass on all 4 seeds. D38 guard PASS: loaded worlds 1 and 9003 equal the PC fingerprints; neura-1's own rebuild differs only in the overlap matrix (max 1.13e-14 and 1.11e-14) with pairs, items and moments equal, so no threshold choice would have flipped on these seeds. Smoke passed; 8 of 8 result files, no traceback.
R6 at S10c (calibration never saw S10c): seed 101 T1-S in-event median 5.67 Hz (n 470 cells; 5th/25th/50th/75th/95th 0.22/2.33/5.67/9.19/13.56): IN 5 to 7. Seed 102 T1-S 3.94 Hz (n 579; 0.22/1.53/3.94/7.47/12.69): OUT (below 5). T2 ensemble waking mean 0.64, 1.05 (101) and 0.66, 0.72 Hz (102): IN 0.5 to 2.0. T3 share 0.151, 0.149 and 0.158, 0.174: IN (at most 0.50). No paired plasticity-off arm was in R6, so the T1/paired ratio for seed 102 is not known.
R6a (B01 with the old set 2, D36 off, D37; 4 lived days; seeds 101 to 104): H1 to H6 on days 1 and 2 pass on all 4 seeds; the 4-day filters also pass on all 4 (report). Cue means day 1/2/3/4: 101 11.5/11.6/9.6/9.1%; 102 11.9/11.0/9.1/9.4%; 103 12.1/11.4/9.9/9.4%; 104 11.8/10.7/10.0/9.1%; no cue below 5% on any day. Gate (c) (day-4 cue mean at or above day 2): 0 of 4 (report). Ensemble/other ratio rises 1.05 to 1.14 (day 1) to 1.78 to 1.90 (day 4). Rates day 1 to 4 (seed 101): CA3 0.44/0.45/0.39/0.34, CA3i 14.1/12.8/7.6/8.6, CA1 0.73/0.69/0.39/0.37, ECi 15.8/22.4/28.7/17.2 Hz; other seeds within 0.01 Hz CA3 of these.
Plastic sets, w over w_start, 5th/50th/95th (seed 101; 102 to 104 within 0.05 everywhere): set 1 day 1 1.000/1.000/1.000, day 2 0.974/1.000/1.000, day 4 0.926/1.000/1.000; set 2 day 1 0.336/1.000/1.606, day 4 0.112/0.983/1.932; set 3 day 1 0.920/0.998/1.084, day 4 0.891/0.995/1.123; set 4 (inhibitory) 1.000 on days 1 and 2, day 3 0.961/1.238/1.688, day 4 1.031/1.445/2.239. Set 1's lower tail after day 1 is DERIVED from the code: BTSP plateaus raise a few EC(P) inputs and the weight-sum conservation (Circuit.homeostasis, run after every plastic call) pulls the cell's other set-1 inputs down, the same pattern as C5's 0.937; it is not pair STDP (wstep stays 0, C2).
Predictions (D37): H1 to H6 all pass (P 0.7): MATCHED. H3 cue mean 10.5 to 12.5% on days 1 and 2: MATCHED (10.7 to 12.1). Gate (c) on at least 3 of 4 seeds (P 0.4): MISSED (0 of 4). Set 1 1.000/1.000/1.000 after day 1 (P 0.95): MATCHED (day 1); days 2 to 4 drift to a 5th percentile of 0.926 through BTSP plus scaling. R6 T1-S on both seeds: MISSED (seed 102 at 3.94 Hz).
Owner rule: a miss at S10c stops and comes to the owner. Stopped; no re-tune, no fix, no further run. R7 to R10 wait.

2026-11-02 (D37 R6 follow-up, owner-approved, report-only, PC, one S10c job at a time 04:55 to 05:21, 25 min; a0/d37_r6p.py, results/d37_r6p/evaluate.json): paired plasticity-off arm and R6's T1-S re-run with the extra reads, seeds 102 and 101. Reproduction: the PC re-run gives the same spike counts as neura-1's R6 on both seeds; rates differ by at most 1 ULP (relative 3.3e-16, in the final count over time division) and the medians agree (5.666 and 3.939 Hz).
Seed 102: T1-S median 3.939 Hz, paired (day 1 plasticity off) 3.939 Hz, ratio 1.000; T1-S 5th/25th/50th/75th/95th 0.22/1.53/3.94/7.47/12.69, paired 0.22/1.53/3.94/7.62/12.69 (n 579 both). In-event CA3i 16.81 against 16.31 Hz; in-event non-ensemble CA3 0.374 against 0.366 Hz. Day-2 waking: CA3i 20.17 against 19.76 Hz, non-ensemble 0.610 against 0.485 Hz (+26%), ensemble 0.898 against 0.780 Hz (+15%).
Seed 101: T1-S 5.666 Hz, paired 5.627 Hz, ratio 1.007; 0.22/2.33/5.67/9.19/13.56 against 0.44/2.32/5.63/9.12/13.35 (n 470). In-event CA3i 16.50 against 16.53 Hz; in-event non-ensemble 0.375 against 0.377 Hz. Day-2 waking: CA3i 20.05 against 19.63, non-ensemble 0.496 against 0.482 (+3%), ensemble 0.816 against 0.804 Hz.
R6 plastic sets, w over w_start 5th/50th/95th after the plastic day 1 (seed 101; 102 within 0.005): set 1 1.000/1.000/1.000; set 2 (ELI) 0.926/1.000/1.074; set 3 0.910/0.997/1.097; set 4 1.000/1.000/1.000 (learns from day 3). After day 2 (plasticity off; sleep skipped) set 2 0.937/1.000/1.063 and set 3 0.924/0.997/1.082 (the weight-sum conservation step still runs). Paired arm: every set 1.000/1.000/1.000 on both days (check).
Owner prediction: seed 102 ratio 0.9 or above (operating point, not plasticity), P about 0.6: MATCHED (1.000). Reading: plasticity on the nursery day does not move the in-event median at S10c on either seed; seed 102's miss is the S10c operating point (more event cells, 579 against 470, with a lower median), not plasticity. One plasticity effect is visible only on seed 102's day-2 waking rates (non-ensemble +26%). Report-only; licenses nothing; no fix. R7 to R10 wait.

2026-11-02 (T1 band literature step, owner-requested before option E; audits/2026-11-02_t1_band_literature.md, research agent plus a main-session re-read of Mizuseki 2012 via NCBI efetch): the band's origin is the owner's D36 request "in-event CA3 5 to 7 Hz", resting on the ensemble-rate report's "in-field means 5 to 7 Hz" (Mizuseki 2012: CA3 within-field 5.12 Hz open field, 7.1 Hz linear track) and Komorowski 2013's 7.0 Hz; D36 set 6.0 Hz as a median across cells. Findings: Komorowski 2013 Table 1's 7.0 Hz is a median PEAK during object sampling (range 2.0 to 36.0; VERIFIED); its median AVERAGE during sampling is 0.60 Hz (learning) and 0.50 Hz (overtraining) over all object events (VERIFIED), so it cannot anchor an in-field mean band. Mizuseki 2012's 5.12 and 7.1 Hz are per-cell in-field means (Fig. 5G, 7H; VERIFIED) over cells with a field (peak >2 Hz, coherence >0.7); the population summary is not labelled (sibling values in the same paragraph are medians with rank sum tests, so probably medians: DERIVED). Mizuseki and Buzsaki 2013: 71.4% of CA3 place cells below about 8 Hz in field, 8.4% at 10 Hz or more (agent VERIFIED), so a CA3 median in-field mean below about 8 Hz. No second lab prints a CA3 median in-field mean (closed papers not read). Dong 2021 imaging (no Hz); Li 2023/2024 no Hz values found; Karlsson and Frank 2008 CA3 average about 0.3 Hz, peaks in figures only.
Reading: 5 to 7 Hz is supported as an in-field mean of field-forming CA3 cells, probably as a median, but by inference and from one lab only. The denominator differs: Mizuseki includes only cells passing a field criterion; T1 includes every ensemble cell with an own event. Sensitivity on R6's saved rates (ESTIMATE analogue, threshold on the in-event mean, not on a rate-map peak): seed 101 median 5.67 (all, n 470), 6.55 (at least 1 Hz, n 408), 7.07 (at least 2 Hz, n 365); seed 102 3.94 (all, n 579), 5.03 (at least 1 Hz, n 475), 5.91 (at least 2 Hz, n 405). Model mean/median ratio 1.06 (101) and 1.25 (102). Neither of the owner's branches is cleanly selected; the choice comes to the owner. No run made. R7 to R10 wait.

2026-11-02 (D39 re-score and confirmation, PC, one job at a time, 0 EUR; a0/d39.py, results/d39/evaluate.json, audits/2026-11-02_d39_report.md): **confirmation FAIL** (107 IN, 108 OUT). Every re-run reproduces the old all-cell median exactly. Old all-cell median / rule median (band 5 to 7 Hz): D37 R5 800 cells 105 6.41 IN / 8.39 OUT, 106 6.64 IN / 8.95 OUT; R6 S10c 101 5.67 IN / 7.07 OUT, 102 3.94 OUT / 5.91 IN; confirmation S10c 107 4.43 OUT / 5.92 IN, 108 6.06 IN / 7.52 OUT. Counted fraction of candidates 0.83, 0.76, 0.78, 0.70, 0.72, 0.80; of all CA3 6.3%, 5.6%, 4.6%, 5.1%, 5.3%, 4.7% (biology: 31.0% of CA3 cells with fields on the linear track, Mizuseki 2012; different denominator). Own events per cell median 1, so peak(c) is almost always the cell's own in-event rate. Predictions: owner both IN (P 0.6) MISSED; mine (P 0.45) MISSED; R6 101 IN (P 0.6) MISSED (7.07); R6 102 IN (P 0.7) MATCHED; D37 R5 both IN (P 0.4) MISSED; counted fraction 0.75 to 0.92 (P 0.7) MISSED (0.70 to 0.83); fraction of CA3 3 to 7% (P 0.8) MATCHED. Reading: the rule raises every median by 1.4 to 2.3 Hz against the all-cell calibration point (D39 item 3); S10c seeds spread 5.91 to 7.52 Hz under the rule, 800-cell seeds 8.4 to 8.9. Stopped for the owner; no re-calibration, no fix. R7 to R10 wait.

2026-11-02 (D41 on neura-1, commit dfdc670, 20 min, about 0.08 EUR, server deleted 07:31; results/d41_cloud/results/d41/, audits/2026-11-02_d41_report.md): **PASS.** D38 guard PASS; smoke passed. Calibration (nursery day 1, plasticity off, D39 rule, seeds 101, 102, 107, 108): step 1 r_on 2.6915 (R4 slope) pooled field-cell median 5.629 Hz (n 1,559; per seed 5.63, 5.70, 5.30, 5.97); step 2 r_on **2.7707** (secant) 5.834 Hz (n 1,587; 5.78, 5.91, 5.74, 6.01), inside 6.0 +/- 0.2. Counted fraction 0.80 to 0.85. Seed spread 0.27 Hz, SD 0.124 (90% 0.077 to 0.362), P(one seed IN) about 1.00: item 6 finding not triggered. Written to a0/params_d41_s10c.json (installed with a sha256 check; params_d36 files unchanged). Confirmation T1-S under the rule at r_on 2.7707: seed 109 5.04 Hz IN (all-cell 4.26; counted 384 of 473, 0.81; 4.8% of CA3), seed 110 5.48 Hz IN (all-cell 3.94; 411 of 583, 0.70; 5.1%). Predictions: r_on 2.60 to 2.78 MATCHED; at most 3 steps MATCHED; calibration-seed spread 1.2 to 2.0 Hz MISSED (0.27); finding triggered MISSED; owner both IN (P 0.6) MATCHED; mine (P 0.5) MATCHED; counted fraction 0.68 to 0.82 MATCHED. Observation (not item 6's test): the spread lives in the T1-S day-2 measure (D39 1.6 Hz) not the calibration day (0.27 Hz), and T1-S lands 0.35 to 0.80 Hz below the calibration median; with D39's SD 0.82 around 5.26 Hz, P(one seed IN) about 0.61 (ESTIMATE). Harness note: the 1% smoke's step 2 had no counted cells (NaN median); a NaN guard would stop the search cleanly. R7 to R10 and the lesion suite wait.

2026-11-02 (set-4 Vogels slide literature step, Q7, owner-requested before R7 to R10; audits/2026-11-02_set4_vogels_literature.md, research agent): (a) direction supported, size not: Festa, Cusseddu and Gjorgjieva (bioRxiv 10.1101/2024.10.12.618014, not peer reviewed) print that strong E to I feedback generates positively correlated post-pre events that potentiate inhibition, but call the deviation minor for the Vogels-type rule at 10 Hz; Chenkov 2017 (PMC5305273) prints rates deviating from target under stronger inhibitory input; Kleberg 2014 feedforward only; Sprekeler 2017: theory only for feed-forward networks. Agent's own working (not printed): correlation term relative to rate term scales with 1/(r_pre x 2 tau), 0.34 at CA3i 8.6 Hz. Vogels 2011 main text and supplement NOT read (HTTP 403); rule and alpha = 2 rho0 tau VERIFIED via Chenkov 2017 Methods. (b) Karlsson and Frank 2008 (full text): no significant change in CA3 rates across days, about 0.3 Hz pooled (984 CA3 units, 7 rats); null result, no equivalence test. Udakis 2020 (CA1 PV synapses): coincident and pre-before-post pairing give iLTD, no iLTP, opposite sign to the Vogels rule; no CA3 timing data. (c) Joseph and Turrigiano 2017 (full text): inhibitory scaling not induced by a single cell's firing change, possibly circuit-level (cultured neocortex). Cannon and Miller 2017 (full text): two mean-rate controllers with different targets give wind-up (no fixed point); equal targets give a line of fixed points; stability needs differing curvature (Theorem 2). Gaps: Vogels 2011 unread, Hennequin 2017 abstract only, Festa unreviewed, no CA3 timing rule, no paired over-days measurement. No run.

2026-11-02 (D42 R6.9 build checks, PC, 08:37 to 09:03; results/d42/r69.json; "build check, not a result"): **PASS.** check-gen D36 and package kernels PASS. Switch-off identity PASS: the composed base with every package switch off and set 4 at D37's day keys gives D37's day-1 state hash 05f01d09, V hash 2de13089 and 512,974 spikes (seed 101); D37 C2 held on 404 run calls in both. (b') neutral settings on the composed base PASS (scaling tau_H inf, hand-back tau_H inf, settle 0 days equal off; O1 tau_O1 inf equal off on weights, V, currents, counts, rates, cue means). D35-version re-runs: a2 PASS, b PASS; a1 arms B and T first refused ("exists: refusing to overwrite": run files at this version from 2026-11-01 22:22 with no comparison written), the stale folder was moved aside (results/d27r_d16id/pkg_a1_1a182cb0315530c5_stale_20261101_2222, nothing deleted) and a1 re-run with no code or value changed: B PASS (497 of 497 probes, frozen hash, levels, day-1 rates, windows), T PASS. Q7a identity validated on the kernel (independent pre and post, eta 1e-9): (a + b) 1.984/1.988/1.990 against 2. PC RAM 74% used at launch time, so R7 + Q7a + R8 go to neura-1 (D42 decision 2). R9 single-cell run measured about 5.6 min on the PC (plan said seconds); 24 runs over 8 processes about 10 to 15 min.

2026-11-02 (D42 R7 + Q7a + R8 on neura-1, commit 80bb99f, 54 min, about 0.22 EUR, server deleted 10:04; results/d42_cloud/results/d42/; R8 re-run on the PC from the fetched files gives identical values): D38 guard PASS; smoke passed; 12 of 12 gain files, no traceback; D37 C2 on 421 run calls per job.
R7 (f'), 800 cells, D37 base: G_ref,S **13.68** (single-cell G_s p10/median/p90 6.90/9.97/13.68; common-mode median 1.01), G_ref,I **4.36** (normalised G_I 1.24/2.36/4.36), r_I,ref **9.75 Hz**; undefined G_s 2, G_I 0 of 160, common mode 2 of 1,600; G_I median ensemble 2.29 against other 2.35. Report-only i4 common-mode G_I p10/median/p90: 101 and 102 -0.51/0.35/1.31, held 103 -0.40/0.37/1.25 (about 0.15 of the single-cell median). Sets after S1 (101; 102, 103 within 0.005): set 1 1.000/1.000/1.000; set 2 0.920/1.000/1.080; set 3 0.959/1.000/1.042; set 4 1.000/1.000/1.000; plateau cells on S1: 2, 1, 1 (set-1 p99 and max 1.91, 1.89, 2.08). Written to a0/params_d42_800.json (installed, sha256 checked; params_pkg_800 and params_d36_800 unchanged).
R8 (g'), held-out 103: **PASS.** Ensemble K p90 1.00 (8 of 8 defined), other 1.25 (72 of 72); (g'-2) margin 0.230 with t_max 8.91 s (limit 0.25). Report only, tau_O1 0.5: K p90 1.65 and 2.07.
Predictions (plan P1 to P11): P1 undefined G_I at most 20 (0) MATCHED; P2 G_ref,S 8 to 25 (13.68) MATCHED; P3 G_ref,S below 6.8 (P 0.15) MISSED, so R9 stays predicted to fail; P4 G_ref,I 3 to 8 (4.36) MATCHED; P5 r_I,ref 8 to 15 (9.75) MATCHED; P6 ensemble G_I below other (2.29 against 2.35) MATCHED; P7 set 1 1.000 MATCHED, set 2 0.90 to 0.95/1.000/1.05 to 1.10 (0.920/1.000/1.080) MATCHED, set 3 0.88 to 0.94/0.99 to 1.00/1.06 to 1.12 (0.959/1.000/1.042) MISSED (narrower), set 4 1.000 MATCHED; P8 other K p90 1.0 to 1.6 (1.25) MATCHED; P9 ensemble 0.6 to 1.8 (1.00) MATCHED; P10 margin at most 0.25 (0.230) MATCHED; P11 R8 passes MATCHED.
Q7a (report-only, B01 without the package, S10c seed 101): identity gate PASS (per-day rates, cue means and set distributions equal R6a seed 101 to every digit). The per-window clip test (D42 addendum) excluded 73% of set-4 synapses on day 3 and 89% on day 4, strongly toward high-rate cells (non-ensemble day 3 excluded fraction by rate quartile 0.26/0.62/0.86/0.98; ensemble 0.87/1.00/1.00/1.00; usable ensemble cells 132 of 1,013 on day 3, 74 on day 4). Cause: the cap test's bound on within-window rise (from counts and traces) is loose. On the retained (low-rate-biased) cells: non-ensemble day 3 median (a + b)/2 4.81 (5th/95th 1.42/8.63), r_eff/r0 0.21 (0.12/0.71), 98.5% of gainers with r_eff below their rate; day 4 3.23, 0.31, 95%; ensemble day 3 1.98, 0.51; day 4 2.89, 0.35. P27 ((a + b)/2 1.2 to 2.0, r_eff/r0 0.5 to 0.8, P 0.5): MISSED, the correlation term is larger than predicted on the retained cells (direction supported). A tighter rigorous test exists (max w in a window at most w_end + eta alpha n_pre, min at least w_start - eta alpha n_pre, since each pre spike subtracts exactly eta alpha and every other update adds), needing the end-of-window weight, which this run did not store; not re-run (owner's call).

2026-11-02 (D42 R9 (h'), PC, 10:04 to 10:11, 8 processes, 24 runs; results/d42/hp.json): **FAIL.** Constants from a0/params_d42_800.json: kappa_S 0.0365, lambda 3.25e-4, r_I,ref 9.75 Hz, calibrated input 8.83 Hz (seed 181,000). Gated pairs: H, day-6 reads 0.657 (H+) and 0.387 Hz (H-) against 0.5 +- 20%: FAIL; w4, reads 0.350 and 0.273: FAIL. Paired overshoot 0 in every pair; ln H never at a bound. Report-only pairs (5 per type): H 0 of 5 pass (H+ 0.64 to 0.87, H- 0.33 to 0.40); w4 4 of 5 pass (reads 0.34 to 0.58). Gated H pair: ln H 0.100 to 0.040 (H+) and -0.100 to -0.029 (H-) over 8 days, about 0.6 of the start offset removed by day 8; daily O1 and hand-back amounts of opposite sign on every day after day 1 (H+ O1 +0.68, +0.14, +0.10 ... mV, hand-back -0.27, -0.22, -0.17 ...). Gated w4 pair ended at H 1.00 and 0.99, w4 3.03 and 2.99 mV yet read 0.35 and 0.27 Hz (day 8: 0.44 and 0.39), while the other w4 pairs read 0.40 to 0.58: the gated w4 miss sits at that noise block, not in the end state. Predictions: P12 w4 pair passes (P 0.55) MISSED; P13 H pair fails (P 0.8) MATCHED, reads H+ 0.657 inside 0.65 to 0.80, H- 0.387 just above 0.27 to 0.38; P14 overshoot within 25% MATCHED; P15 no bound MATCHED; P16 R9 passes (P 0.2) MISSED; P17 opposite-sign O1 and hand-back in the H pair (P 0.7) MATCHED. Owner rule: the package pauses and comes to the owner; R10 runs report-only (D42 item 5, owner decision 4 (ii)), licensing nothing.

2026-11-02 (D42 R10 settling pilot, report-only under owner decision 4 (ii), PC, 10:12 to 10:29; results/d42/settle_s101.json; audits/2026-11-02_d42_report.md): **did not close by S8** (W8 failure, reported, not gated). Median |delta ln r*| 0.22, 0.18, 0.18, 0.17, 0.16, 0.14, 0.15 on days 2 to 8 against the 0.06 closure bound; population rate change 1 to 9% per day; reader |delta ln H_bg| 0.012 to 0.027. CA3 0.43 to 0.51 Hz, CA3i 7.6 to 10.9 Hz, ensemble waking 0.95 rising to 1.41 Hz, other 0.46 to 0.51 Hz. S8 distributions: set 2 0.839/1.049/1.292, set 3 0.945/1.058/1.198, set 4 0.541/0.841/1.178 (median falling every day from S2), H 0.971/1.060/1.141; nothing at a bound. O1 weighting log: ensemble median held error -0.21; spike-weighted minus time-weighted median +0.003 (5th/95th -0.049/+0.034). T1 under D39 on the nursery day after S8 (report-only, 800 cells): 86 of 103 counted, median 9.50 Hz. Predictions: P18 MISSED, P19 MISSED, P20 IN at S8 (0.51), P21 IN (10.9), P22 MISSED (set 4 p50 0.841), P23 MATCHED, P24 MISSED (event cells 2.08, EC5 1.93 against 1.5 +- 25%), P25 not measured (the R10 output omitted the package's daily per-cell O1 amounts), P26 MATCHED (+0.003). D37 C2 held on 3,051 run calls. Package paused (R9 fail); next per D42 item 10: package redesign entry, literature step first, then the D40 lesion suite.

2026-11-02 (D42 Q7a re-run, tight clip test, PC, 10:53 to 11:57; results/d42_q7a2/q7a.json; report appended to audits/2026-11-02_d42_report.md): spiking reproduces R6a seed 101 (every per-day rate and cue mean equal except day 3's stored w_min in the last bit; set-distribution percentiles differ in the last 1 to 2 bits: PC against neura-1 numpy reductions, not the dynamics). Tight test: possibly clipped 8,718 (day 3) and 18,636 (day 4) of 958,179, against 697,421 and 852,810 loose. Excluded fraction 0 in every non-ensemble rate quartile; ensemble top quartile 0.23 (day 3) and 0.45 (day 4). Non-ensemble: (a + b)/2 median 4.03 and 3.13, r_eff/r0 median 0.25 and 0.32, 99.9 and 99.8% of gainers with r_eff below their rate. Ensemble: (a + b)/2 1.04 and 1.35, r_eff/r0 0.96 and 0.74. P27 MISSED (correlation term larger than predicted; direction supported).

2026-11-02 (D43 4.0 to 4.2, PC; results/d43/gains.json, checks.json, hpp.json; "build check, not a result"): 4.0 G_I,pop 0.365 (101), 0.361 (102), mean 0.363; held 103 0.396; G_S,pop 0.884, 0.902, 0.895; kappa_pop 2.754 per day; K_pop 1.03 (refs) and 1.12 (103); written to a0/params_redesign_800.json. N2 MATCHED, N3 MATCHED. 4.1 build checks **PASS** first try (N1 MATCHED): check-gen both kernels; switch-off identity D37 hashes and 512,974 spikes (C2 on 404 calls); units exact (population update and r* log-average error 0.0; closure synthetic 5, 4, 6); R10 S1 and S2 replay equal to every digit; kappa_pop 0 leaves set 4 bit-unchanged and kappa_S 0 leaves H bit-unchanged (1,056 calls each); settling 0 days equals off. 11:57 to 12:08. 4.2 (h'') **PASS** (gated law pairs): calibrated input 8.85 Hz at r_I,ref 9.75; G_S,cell **21.2** (pooled counts 7,062 at H e^+0.1 against 101 at e^-0.1; the H paths agree: day-1 sensor 2.63 against 0.008 Hz, a steep cell at this operating point), kappa_law 0.0235, kappa_net 0.0365. Gated H pair: day-6 reads 0.540 and 0.413, geometric mean 0.472, half log difference 0.134 (limit 0.182), overshoot 0; ln H 0.100 to 0.004 by day 6 (e^-2.5 = 0.08 predicted, 0.04 seen). Gated w4 pair: 0.540 and 0.567, geometric mean 0.553, half 0.024. Report-only: law 9 of 10 pairs pass, net 8 of 12. Predictions: N4 G_S,cell 5 to 16 MISSED (21.2); N5 MATCHED; N6 at least 8 of 10 MATCHED (9); N7 net H pair fails if G under 10: MISSED (G 21.2; net H_0 passed); N8 overshoot and bounds MATCHED (largest overshoot 0.0009). 11:57 to 12:07, 652 s on 8 processes.

2026-11-02 (D43 4.3 settling pilot, PC, 12:09 to 12:27; results/d43/pilot*.json; audits/2026-11-02_d43_report.md): **FAIL** on gated seed 101 (no closure by S8); report-only seed 103 closed on S6. On both seeds the redesign's own clauses (|E_pop,day|, median |delta ln H|, reader |delta ln H_bg|, all under 0.06) passed every day from S3; only the unchanged 5% population-rate clause failed: 101 on days 4 (14.1%), 6 (5.1%) and 8 (6.0%), so two passing days in a row never came; 103 on day 4 only (13.7%). Day 4 is event-heavy on both (ensemble 1.09 to 1.72 Hz and 0.93 to 1.41 Hz). E_pop,day alternates in sign (101: -0.029, -0.055, +0.043, -0.011, +0.044, -0.047), daily set-4 factor 0.86 to 1.15, set 4 0.81 to 1.01 x 3 mV with no trend. S8 (101): CA3 0.446 Hz, H 0.915/1.010/1.077, mean ln H 0.004, nothing at bounds; ensemble/other ratio 2.78 against 2.25 at S2. Jensen gap medians 0.06 to 0.30 (ensemble), 0.10 to 0.21 (other). T1 report-only 8.76 and 5.45 Hz. Predictions: N9, N10, N11 (+10.5%), N15 (+24%), N21 MISSED; N12 range MATCHED, above-1 MISSED; N13, N14, N16 (weakly), N17, N18, N19, N20 MATCHED. Stopped for the owner; no fix.

2026-11-02 (D43 addendum 2 diagnostic, constant daily event schedule, report-only, PC, 12:58 to 13:08; results/d43/pilot_const_s*.json): both seeds **closed on S4** (the earliest the rule allows); every clause passed on S3 and S4 (101: E_pop 0.001, 0.001; dlnH 0.007, 0.006; rate 0.8%, 0.2%; H_bg 0.036, 0.028. 103: E_pop 0.003, -0.008; dlnH 0.007, 0.006; rate 0.7%, 0.9%; H_bg 0.032, 0.026). Daily set-4 factor 1.005, 1.004 (101) and 1.010, 0.973 (103) against 0.86 to 1.15 on the varied schedule; CA3 0.423 to 0.426 Hz; ensemble/other ratio 1.97 to 2.05 (101), 1.83 to 1.95 (103). Owner predictions: both close by S8 (P 0.6) MATCHED; at most one E_pop sign change (P 0.6) MATCHED, thin (two rule days only). Owner's declared reading applies: the rate clause measures event load. Fix: its own entry, literature step first.

2026-11-02 (D43 addendum 3 diagnostic, constant schedule run to S8 without stopping, report-only, PC, 13:06 to 13:28; results/d43/pilot_constfull_s*.json): every closure clause passed on every day S3 to S8 on both seeds (owner prediction P 0.75 MATCHED); first closure S4. Rate change 0.2 to 2.3% (101) and 0.1 to 1.6% (103); |E_pop,day| at most 0.006 and 0.008 (1 and 2 sign changes); daily set-4 factor 0.986 to 1.020 and 0.973 to 1.014; mean ln H 0.0016 and 0.0020 by S8 (creep about 0.0003 per day); CA3 +0.8% and +2.0% S1 to S8; ensemble/other -5% and +3%; nothing at bounds; Jensen gap about 0.2 daily. No slow drift.

2026-11-02 (D44 C1 to C8, PC, 15:02 to 15:19, one job at a time (PC at 83% RAM); results/d44/checks.json; "build check, not a result"): **all PASS.** C1 check-gen both kernels. C2 block off: seed 101 S1 and S2 daily, pkg_daily and boundaries equal results/d43/pilot_s101.json to every digit. C3 block on: the same three records equal D43, fingerprint (every circuit array and scalar, generator states, ELI index, runner rbar, r*, sim_s, _wake) bit-equal before and after every block. C4 block hash equal on S1 and S2; a repeat on the same state gives equal counts and fingerprint. C5 (gated) 7 runs on the end-of-S2 state: r_B 0.5297 to 0.5391 Hz, SD 0.58% of the mean (limit 1.25%), effective Fano 0.52. C6 r_B recomputed from integer counts equal bit for bit; day-3 clause equals the history entry. C7 synthetic closure 5, 4, 6, 4 as declared. C8 D37 C2 on 1,536 calls with the block (767 without). r_B S1 0.5343, S2 0.5297 (-0.9%), S3 0.5468 Hz. Smoke before it: one block 41 s including the build, 15,390 CA3 spikes. Predictions: B1, B2 (first try), B3, B4, B6 MATCHED; B5 r_B at S2 0.35 to 0.65 (0.530) MATCHED.

2026-11-02 (D44 pilots on neura-1, commit a6f1471, 22 min, about 0.09 EUR, server deleted 15:44; results/d44_cloud/results/d44/; audits/2026-11-02_d44_report.md): **gate PASS** (104 closed S6, 105 closed S8). Report-only 106 S7, 107 S6; constant control 104 and 105 both S4. D38 guard PASS; block fingerprint bit-equal around every block in all 6 pilots; D37 C2 on 3,435 and 3,944 calls. Block r_B 0.540 to 0.549 Hz on S1, S1 to S2 change -0.2 to -1.0%. Varied schedule: on S4 every seed fails E_pop (0.061 to 0.114) and the block (6.9 to 13.0%), with set 4 down to 0.68 to 0.80 x 3 mV; whole-day S4 +12.5 to +17.6%, waking rate +7.2 to +11.9%, waking share +5.3%. Constant control: block at most 0.94% and 1.07%, E_pop at most 0.013. Predictions: B1 to B10, B13, B16 (23 of 24 seed-days), B18 (all bands, all seeds), B20 MATCHED; B12 (E_pop fails on event days), B14 (105 +6.7%), B15, B17 (105, 106 above 16%), B19 (106 11.9%) MISSED. Reading: D43's fail came from what was measured (input load and waking share); the block reads a real state swing driven by the population inhibitory loop following daily load (tau_I question, now also visible in E_pop on event days). No fix. Next: Q10, then the D40 lesion suite.

2026-11-02 (D45 C1 to C7, PC, 16:08 to 16:26; C1 reference 16:01 to 16:07 on the pre-switch commit 608835c; results/d45/checks.json, c1_ref.json; "build check, not a result"): **all PASS.** C1 switch off equals the pre-switch reference on days 1 to 4 (state, V, spikes, set-4 and alpha hashes; day 1 05f01d09, 2de13089, 512,974 as D37). C2 switch on: set 4 equal to its build value after every one of 1,511 run calls, set-4 hash constant over 4 days; set 2 100% and set 3 99.9% of synapses changed over days 3 and 4; 6 more plateau cells scheduled. C3 days 1 and 2 equal with the switch on and off (state, V, spikes, alpha, set 4). C4 D37 C2 on 1,511 calls in both arms, max |wstep| set 1 0. C5 pkg_v2 with the switch on equals results/d43/pilot_s101.json (daily, pkg_daily, boundaries) on S1 to S4 to every digit. C6 guards refuse finite tau_O1, pkg_o1 false with a package rule on, and istdp_eta set after construction; L1 dropped from the lesion states. C7 set 4 1.000/1.000/1.000 every day; version 69aee544 against D37's b5a50e54. Report-only (800 cells, base without Vogels): non-ensemble rate/r0 median 0.84 on day 3 and 0.79 on day 4.

2026-11-02 (D45 R-a + R-b on neura-1, commit a5f48f3, 90 min hard limit reached, 1.50 h, about 0.37 EUR, server deleted 17:59; results/d45/evaluate.json; audits/2026-11-02_d45_report.md): **R-a FAIL** (gate (c) 0 of 3 completed seeds) and **seed 114 cut by the hard limit during day 4** (limit 90 min from my 45-min estimate; the 8-way wave took about 76 to 81 min per job, against about 27 estimated; against the owner's never-cut rule). Seed 114 ran away: CA3 0.44, 0.57, 1.56 Hz on days 1 to 3. Completed seeds (111 to 113, 101 to 104): H1 to H6 pass on all 4 days; set 4 1.000 every day; CA3 day 4 0.415 to 0.432 Hz (-3 to -7% of day 2); cue mean day 4 9.38 to 10.15% below day 2 on every seed; ensemble/other 1.11 to 1.18 on day 2 to 1.84 to 1.92 on day 4; set 2 day 4 0.12 to 0.14/0.95 to 0.97/1.94; non-ensemble rate/r0 median 0.33 to 0.41 on days 3 and 4, ensemble 1.9 to 2.3. R-b days 1 and 2 equal R6a to every digit; day-4 CA3 0.415 to 0.432 against R6a 0.339 to 0.347 Hz and cue mean above R6a on all 4. Predictions: Q1, Q8 (sets 1 and 3), Q9, Q11, Q12 MATCHED; Q2 (114), Q3, Q4, Q5, Q6, Q7, Q8 (set 2 p50), Q10 MISSED. Declared reading 1 applies: Q4 fails while Q2 holds, so gate (c) measures the excitatory sparsening (sets 2 and 3), not the inhibitory slide; to the owner with the Q5 and Q6 entries as candidates. Stopped for the owner.

2026-11-02 (owner, D45 accepted, verbatim): "D45 accepted: R-a FAIL by gate (c), declared reading 1 applies (excitatory redistribution, not the inhibitory slide); the slide was the cause of R6a's CA3 fall." Next: the Q5 set-2 entry, literature step first ("pair STDP at LEC/perforant path to CA3 has no support, as for set 1 in D37; LPP LTP is NMDA-independent and opioid-dependent, Do 2002"), noting that under the D45 standing rule multi-day checks run with pkg_v2 and that pkg_v2 at S10c needs its own gain measurement first. Seed 114: re-run on the PC, report-only, one job, no time cut (started 18:0x). Jobkit: progress-aware limit approved (measured per-job times; deadline extended while jobs progress; kill only on stall or the 1 EUR cap; projection after day 1), dry run on neura-1 first. Then the D40 lesion suite.

2026-11-02 (standing rule, owner approved; jobkit progress-aware limit): neura-cloud/jobkit.sh job_wait now follows progress when a job script sets JOB_PROGRESS_GLOB and JOB_UNITS (helper neura-cloud/jobkit_progress.py): the server deadline is extended while jobs show progress (kept at least 15 min ahead of the projected finish, and 15 min ahead of now while test-process CPU advances before the first unit, so the server guard still fires within about 35 min if the PC dies); a kill happens only on a stall (no new unit line in any unfinished job for 2 x the slowest measured unit, at least 10 min) or at the 1 EUR money cap (minus 10 min for fetch and teardown); results come home on every exit path; the projected finish and cost are logged once every job has its first unit. Dry run on neura-1 18:08 to 18:21, about 0.05 EUR: PASS (A: estimate 1 min, jobs 4 min, deadline extended at the first poll and after day 1, finished, rc 0, server guard did not kill; B: jobs silent and idle after one unit, killed about 1 min later, rc 125; C: money cap at 18:20 while jobs progressed, rc 126). Backup jobkit.sh.bak_20261102.

2026-11-02 (D46 C1 to C7, PC; results/d46/checks.json; "build check, not a result"): first run 18:30 to 18:43: C1 to C4, C6, C7 PASS, **C5 FAIL by a harness fault** (results/d46/checks_run1_c5_harness_fault.json): the check included the 1,654 reader synapses D36 zeroes (old set 2, w 0 and wcap 0), so w / w_build was 0/0 (NaN spread) and 0 >= 0 counted as at the cap. Fixed (live set-2 synapses only, as D36's live_mask; model unchanged; commit after a0b...), re-run 18:46 to 18:59: **all PASS.** C1 switch off: D37 day-1 hashes 05f01d09, 2de13089, 512,974. C2 q5 calls 767 (base) and 1,411 (pkg_v2, apply_H included). C3 R4's final step with the switch equals without, bit for bit. C4 base, 2 days: set 2 never moved (0 of 767 calls), all 84 D36a m values exactly 1.0, sets 1 and 3 changed. C5 pkg_v2 S1 to S4: set 2 bit-static on S1 and S2; on S3 and S4 the spread of w / w_build inside every CA3 cell exactly 0.0; per-cell factor 0.959/1.000/1.040 (S3) and 0.903/0.984/1.082 (S4) against H 0.957/1.001/1.041 and 0.902/0.984/1.081; none at wcap. C6 switch on equals switch off plus lesion("ev_plast"): state a8e1fa46, V 94ab4fb1, 513,251 spikes. C7 the guard refuses evoff1; version e353a6b3 against D45's 69aee544. P1 (C1 to C7 pass first time, P 0.85): MISSED by the harness fault.

2026-11-02 (D45 seed 114 re-run, owner item 4, PC, report-only, no time cut, 18:04 to 19:00, 0 EUR; results/d45/r6a_q10_s114.json): completed. CA3 0.443, 0.572, **1.556**, 0.451 Hz on days 1 to 4 (CA3i 14.45, 13.27, 11.23, 10.12); a transient runaway on day 3 (non-ensemble rate/r0 median 3.71), back by day 4 (0.36). Set 3 at day 4 0.17/1.01/1.90 (others 0.90/1.00/1.11). H1 to H6 pass on all 4 days; gate (c) FAIL (10.59 against 12.13%). R-a final: gate (c) 0 of 4.

2026-11-02 (D46 step 2, PC, 19:03 to 19:40, 2 at a time, 0 EUR; results/d46/step2*.json): **gate PASS**, 104 and 105 both closed on S7 (D44: S6, S8); report-only 106 and 107 also S7 (D44: S7, S6). Fails before closure: S4 and S5 (block on all four; E_pop on S4 for 105, 106, 107 and on S5 for 104, 106). Set 2 at S8 5th/50th/95th 0.871/0.989/1.091, 0.860/0.990/1.096, 0.834/0.985/1.097, 0.821/0.988/1.109 (now one factor per cell following H). Ensemble/other at S8 within 0.99 to 1.03 x D44's. D37 C2 and the q5 check on 3,435 calls each. Predictions: P2 (both close by S8, P 0.6) MATCHED; P3 (set 2 at S8 within 0.85 to 1.15 at 5th and 95th, all 4 seeds, P 0.7) MISSED (106 0.834, 107 0.821 at the 5th); P4 (E_pop fails on S4 on at least 3 of 4, P 0.7) MATCHED; P5 (ensemble/other at S8 within +-15% of D44, P 0.6) MATCHED.
2026-11-02 (D46 step 3 on neura-1, running from 19:03 under the progress-aware limit): the helper's first projection did not print because T1-S and world jobs never log unit lines; fixed in neura-cloud/jobkit_progress.py (report once the jobs that log units have them; backup jobkit_progress.py.bak_20261102b), effective at the next poll, 19:45: "finish about 19:58, about 0.27 EUR" at the day-1 and day-2 pace (about 10.5 to 11 min per day under 4-way load). Day 3 is slower (as in D45), so the realistic finish is about 20:05 to 20:20, about 0.32 EUR; cap 22:57.

2026-11-02 (D46 step 3 + O2 on neura-1, commit cf4e72f, 64 min under the progress-aware limit, 1.07 h, about 0.26 EUR, server deleted 20:08; results/d46/evaluate3.json; audits/2026-11-02_d46_report.md): gated parts **PASS** (H1 to H6 days 1 and 2 on 111 to 114; T2 and T3 IN on 109 and 110). T1-S rule median 109 4.956 Hz (D41 5.038, -0.082) OUT by 0.044; 110 5.825 (D41 5.483, +0.342). O2 diagnostic (4 days, set 2 static): gate (c) 1 of 4 (113 passes); day-4 ensemble/other 1.80 to 1.91 (D45 1.80 to 1.92); seed 113 ran a transient runaway (CA3 0.450, 0.573, 1.587, 0.452 Hz) with set 3 0.648/0.968/1.473 on day 2, 0.020/1.019/2.000 on day 3, 0.170/1.023/1.894 on day 4 (other seeds 0.90/1.00/1.11); set 2 1.000 every day. Predictions P8, P9, P10 MATCHED; P6 (110), P7, P11, P14, P15 MISSED. Declared readings: 109's slip is D41's edge risk (P6 held for 109); P15 fails, so set 2 was not the D45 redistribution and Q6 (set 3) is next; one in four seeds runs a set-3 runaway in the base. Step 4 waits for the owner's machine choice.

2026-11-02 (D46 step 4 on the PC overnight, started 20:19, AION2 guard on, one job at a time, PC at 84% RAM with it): projection after the first measured day: S1 including the build 322 s; one measured day 146.5 s (against 4.5 to 5 min drafted); per job 322 + 16 x 147 = 2,674 s, about 45 min; 6 jobs about 4.5 h: **finish about 00:50**, 0 EUR.

2026-11-02 (D47 built on branch d47 in worktree D:/PP/cell-place-memory-a0-d47 so the running D46 step 4 keeps its code and version): switch q6_set3_pstdp_off in a0/d36.py (set-3 wstep and wstep_orig 0 at construction, per-call check, L-N guard); smoke at construction: 63,827 set-3 synapses zeroed, L-N refused, a nonzero set-3 wstep raises the harness fault; version fb12afd2 (D46 e353a6b3). Harness a0/d47.py (checks, step2, job, evaluate3, step5), a0/d47_cloud.sh, neura-cloud/run_d47.sh, overnight chain a0/d47_chain.sh: waits for D46 step 4 DONE, fast-forwards stage-a0 to d47, C1 to C6 (14 to 18 min), then neura-1 step 3 + O2 (51 to 64 min, 0.21 to 0.26 EUR) beside PC step 2 (37 min) and step 5 (77 to 85 min); any fail stops.
2026-11-02 (D46 step 4 FAIL 21:30): 101 s complete; 101 i4cm- repetition 1 hit the D27r runaway stop (CA3 max1s 397.7 Hz at sim 129.5 s); chain stopped, 102 and 103 not run, no gains file. D47 chain stopped by hand before any merge or run. To the owner: audits/2026-11-02_d46_step4_fail.md.

2026-11-02 (D47 C1 to C6 PASS 21:35 to 21:46, 612 s, P1 MATCHED; step 3 + O2 on neura-1 from 21:50 at commit 0dee0d3; step 2 on the PC from 21:46). Margin literature: audits/2026-11-02_ca3_disinhibition_margin_literature.md (no CA3 dose-response found; neocortical anchor 10 to 20%; size dependence not supported, gain dependence is). Sweep script a0/d46_margin.py ready (0% control plus -2.5, -5, -7.5%), runs after step 2.

2026-11-02 (CRCNS hc-3 tables, owner download): data/ git-ignored; owner rates re-computed (n and means exact; percentile differences are method only); model CA3 0.43 to 0.48 Hz at the 68th to 71st cell percentile, CA3i 7.2 to 14.6 Hz at the 52nd to 75th, both IN; Q14 queued; a0/hc3_rates.py.

2026-11-02 (owner follow-ups, report-only): hc-3 caveats added (silent cells missing, so the model ratio is a lower bound; CA3i 2.04 x across seeds and days). Spread check: no per-cell counts saved in D46 3b (job and run files keep population rows; run files not fetched); substitute S1 wake rates, seed 101: log10 SD 0.383 against 0.468, under 1 Hz 0.872 against 0.933, silent 0.001. D36 R2 check: top-level pass renamed armA_C_hold_rule_pass with a scope line and arm_B_verdict (writer a0/d36_r2.py, not a version file; 6 local copies rewritten, originals .orig).

2026-11-02 (spread follow-up): HN1 declared (per-cell CA3/CA3i counts per day split wake, sleep, probe; npz fetched; version hash unchanged, harness files not in VERSION_FILES); tails on S1 seed 101: under 0.1 Hz 0.078 against 0.232, p95/p5 16.6 against 24.3; owner hypothesis (homogeneous parameters and inputs) recorded, linked to Q14.

2026-11-02 (spread correction, owner): within-session hc-3 (28 sessions, 879 cells, ddof 0) DERIVED in a0/hc3_rates.py: pooled 0.437, median 0.409 (0.255 to 0.710), session-mean SD 0.197, within-animal 0.465, matching the owner. Model 0.383 IN (11 of 28 as narrow); p95/p5 16.6 against median 16.8 IN; share under 0.1 Hz 0.078 against median 0.217, 1 of 28 as low. Reading: the spread gap is small; the slow tail is the gap.

2026-11-02 (margin sweep 22:27 to 22:42, seed 101, S10c, Q5 base): 0, -2.5, -5, -7.5% no runaway, CA3 peak 0.640/0.665/0.668/0.669 Hz; -9.5% (step 4) ran away; edge between -7.5 and -9.5%, a cliff (owner prediction MATCHED). D47 gate (c) detail and confirmation proposal (8 seeds, about 0.20 EUR) in audits/2026-11-02_d47_followups.md.

2026-11-02 (HN1 built): per-cell CA3/CA3i counts per day in wake/sleep/probe via a wrapper on the job's c.run (sleep replay bypasses _run); version fb12afd2 unchanged; 1% smoke seed 111: counts and rates equal the population rows exactly, run bit-identical to D47's cloud smoke. Option A (115 to 122) and step 4 at +-0.05 declared in DEVIATIONS.

2026-11-03 (D47 option A on neura-1, commit 455f6d9, 68 min job, server 1.13 h x 0.2452 = about 0.28 EUR, server deleted 00:06; results/d47a_cloud/results/d47a/evaluate_a.json): seeds 115 to 122, all 8 complete, HN1 row check PASS on all 8, H1 to H6 days 1 and 2 pass on all 8. Runaways 0 of 8 (prediction P 0.7 MATCHED); gate (c) fails 8 of 8 (prediction >= 6, P 0.8 MATCHED). Under raw P7, 4 of 8 exceed 15% (117 day 3 0.572 Hz, +27%; 118 day 3 0.571, +30%; 119 day 2 0.532 then day 4 -19%; 122 day 2 0.538 then day 4 -20%); all 4 are drifts under the owner's pre-result rule (peak 1-s CA3 0.67 to 0.69 Hz against 0.64 to 0.67 on day 2; old runaways 14 Hz). HN1: the bumps are waking only (wake 0.69 to 0.73 Hz against about 0.56; sleep flat 0.022 to 0.026). Day 3 concentration rises on every seed (top 1% of cells' spike share 0.14 to 0.18 on day 2, 0.22 to 0.27 on day 3, back to 0.17 to 0.18 on day 4). With D47: 0 runaways in 12 seed-runs; P(0 of 12 | rate 0.25) = 0.75^12 = 0.032 (DERIVED).

2026-11-03 (D46 step 4 re-declared, i4cm+-0.05, PC 22:56 to 02:40, 5 jobs x 44.5 min, 0 EUR; results/d46/step4b/analysis.json): all 6 files complete, no runaway on any arm. G_I,pop 101 2.949, 102 3.559, held-out 103 2.295; G_I,pop ref (101, 102) 3.254, kappa_pop 0.307 (800 cells: G_I,pop 0.363, kappa_pop 2.754). G_ref,S 11.58 (90th pct of single-cell secants), kappa_S 0.0432. Held-out K_pop(103) 0.705 (report-only, no declared band). Owner prediction "measurable on 101 to 103", P 0.6: MATCHED (finite, same-sign gain on all three, no runaway). Written to a0/params_q5_s10c_gains.json. Step 5 (D47 P10) launched after, pointed at step4b and +-0.05 (a0/d47_step5_chain.sh).

2026-11-03 (owner, step 4 accepted): **weak reference.** The S10c reference gain G_I,pop 3.254 rests on 2 seeds (101 2.949, 102 3.559); held-out 103 (2.295) is 30% below it (K_pop(103) 0.705). kappa_pop 0.307 and kappa_S 0.0432 from step 4b are NOT package values until declared (a0/params_q5_s10c_gains.json is written by the analysis and read by nothing). Audit of kappa use: no S10c run so far has run pkg_v2 with a non-zero loop (D46/D47 step 3 are base runs with no package; D46/D47 step 2 are 800-cell runs with 800-cell gains, kappa_pop 2.754 x G_I,pop 0.363 = 1.00; step 4 ran kappa_pop 0 with the slow rules off on S1). Latent: a0/params_pkg_s10c.json still carries the 800-cell G_ref,S 15.89 and G_ref,I 5.15 (D35 check f'); any future S10c package run would use them unless replaced by a declared S10c value.

2026-11-03 (D47 step 5, P10, PC 02:44 to 03:32, 47.5 min, 0 EUR; results/d47/step5.json): i4cm+-0.05 on held-out 103, Q6 base. G_I,pop 1.893 against step 4b's 2.295 on the Q5 base; K_pop(103) 0.582 against 0.705; ratio 0.825, inside the declared 0.8 to 1.2 (IN, 2.5 points from the lower edge). P10 (P 0.8) MATCHED. Declared consequence "within +-20% keeps the Q5 values" applies, but the Q5 values are not package values until declared (owner note above). Set-3 STDP off lowers the inhibitory gain on 103 by 17.5%, one seed.

2026-11-03 (S10c gains on the Q6 base, option C, neura-1 commit c15a7f8, server 1.92 h x 0.2452 = about 0.47 EUR, deleted 08:44; results/q6g_cloud/results/q6g/analysis.json): 9 of 9 jobs complete, plus D47 step 5's 103 i4cm joined (q6 flag added at the join; all files pkg version 1a182cb0). G_I,pop 101 1.514, 102 2.337, 104 1.530, 105 3.773 (reference mean 2.288, kappa_pop 0.437); held-out 103 1.893, K_pop(103) 0.827 (17.3% below the reference). Step 4b (Q5 base): 101 2.949, 102 3.559, 103 2.295. Single-cell s+- secants p10/p50/p90 about 6.4 to 6.8 / 9.6 to 9.9 / 12.7 to 13.1 on every seed (G_ref,S 12.85, kappa_S 0.0389). Predictions: G_I,pop on 101 and 102 10 to 25% below step 4b, P 0.6: MISSED (-48.7% and -34.3%); held-out 103 within 20% of a 4-seed reference, P 0.5: MATCHED (0.827). The population inhibitory gain varies 2.5-fold across seeds (1.51 to 3.77; CV about 40% over the 4 reference seeds) while single-cell secants agree within about 3%: the reference is still weak for G_I,pop. Not a package value (written to a0/params_q6_s10c_gains.json, read by nothing). **Server times per step-4 job (first measured):** 8 at a time on cpx62 3,435 to 3,543 s (57.3 to 59.1 min); the 9th, mostly alone, 3,139 s (52.3 min); PC alone 44.5 min.

2026-11-03 (redistribution diagnostic, neura-1 commit 8202841, 8 jobs about 24 min each, server 0.48 h, about 0.12 EUR; audits/2026-11-03_redistribution_diagnostic_result.md): continued set-1 BTSP (with its sum normalisation) causes the redistribution and the cue fading; the schedule and the decay do not. Day-4 ensemble/other ON 1.90 to 2.00, B 1.03 to 1.06, F 1.07 to 1.11; p95/p5 days 3-4 ON up to 91, B and F at most 29.6 (IN hc-3); cue mean holds at 0.11 to 0.12 in B and F. R1 (and the owner-added twin) MISSED (F day-3 top 1% 0.107 to 0.147); R2, R3, R4 and the owner-added R2 twin MATCHED. Single-day CA3 bumps (+38% at most) also occur in frozen arms: not plasticity.

2026-11-03 (per-repetition check, PC 09:17 to 10:06, 2 jobs about 48 min each, 0 EUR; results/gain_reps.json): i4cm+-0.05, Q6 base, 101 and 105, each repetition saved. 8-rep sums equal the q6g files bit for bit (determinism holds). Per-repetition G_I,pop (mean of cells): 101 SD 1.92 (0.36 to 5.96), SE of the 8-rep mean 0.68; 105 SD 3.75 (-1.47 to 8.93), SE 1.33. Between-seed SD over the 5 seeds 0.93 (1.51 to 3.77). **Within-seed scatter of the 8-rep mean (SE 0.68 to 1.33) is as large as the between-seed spread: the measure is too noisy to set a reference.** kappa_pop option (b) (0.265 from 105's 3.773) rests on a value with SE about 1.3.

2026-11-03 (Q16, PC 10:06 to 10:25, 0 EUR; results/q16/sweep.json): seed 105, Q6 base, D46 margin protocol. CA3 peak 1-s rate 0% 0.638, -4.9% 0.650, -6% 0.664, -7.5% 0.668, -9.5% 0.640 Hz; **no runaway at any cut, including -9.5%** (seed 101 on the Q5 base ran away at -9.5%). Prediction (Claude: 105's edge closer, runaway at -7.5% or less, P 0.55): MISSED. The owner's shrink rule (runaway at -6% or less) is not triggered, so the intended 4.9% floor and 2.5% daily step stand. The edge on 105 / Q6 lies beyond -9.5% and was not found. Seed and base both changed against the 101 / Q5 sweep, so this run cannot say which moved the edge. The seed with the highest measured G_I,pop (105) has the widest margin seen, which fits the per-repetition finding that G_I,pop is too noisy to rank seeds.
2026-11-03 (per-rep detail): per-repetition G_I,pop is bimodal. 101: 5.96, 1.00, 0.77, 0.36, 0.42, 0.39, 0.61, 0.52 (one large rep); 105: 8.93, 5.75, 0.37, 6.07, -1.47, 0.54, 0.36, 5.69 (four large reps). The 8-rep value mostly counts how many repetitions hit a large disinhibition response, so the between-seed ranking reflects that count. Arm N job time (BTSP on, 4 in parallel): 3,346 to 3,560 s (56 to 59 min), like option A (about 61 min at 8 in parallel); the B and F jobs (no plateaus) took about 24 min, which is the wrong reference for a BTSP-on job.

2026-11-03 (arm N, BTSP on, normalisation off from day 2, neura-1, 4 jobs 56 to 59 min, server 1.07 h, about 0.26 EUR): like ON and worse: day-4 ensemble/other 2.76 to 2.97, p95/p5 131 to 138, cue mean 0.084 to 0.088; peak 1-s 0.64 to 0.69 Hz (no runaway). BTSP itself drives the erosion; the normalisation is a partial brake. Predictions: 2 MISSED, set-1 p5 MATCHED. Plateau counter fault (reads 0). Launcher incident: a stopped launcher survived and deleted the server at teardown; results intact.

2026-11-03 (seed 101 on the Q6 base, PC, 0% and -9.5%; results/q16b/sweep.json): 0% peak 0.588 Hz, -9.5% **runaway** (397.5 Hz at sim 171 s), as on the Q5 base. Prediction (101 on Q6 survives -9.5%, P 0.55): MISSED. Reading (declared): the edge is seed-dependent (105 survives -9.5%, 101 does not, both on Q6); the controller limits remain essential.
2026-11-03 (plateau trigger): the R6a form runs the D18 threshold trigger, not the D36a scheduler (d36_set2 unset in load_cand); plateaus only on event-ensemble cells, fixed per cell, no familiarity fall-off. Counter fixed (circuit plat_n in HN1); 1% smoke 256 plateaus on 255 ensemble cells. Ensemble cells (about 13% of CA3) carry 0.62 to 0.76 of spikes on days 3-4 in ON against 0.29 to 0.47 frozen. audits/2026-11-03_plateau_trigger.md.
2026-11-03 (correction): Priestley 2022 "about 60% then under 40%" is the share of new fields classed BTSP-like (Fig. 5E), not a per-cell plateau or new-field probability; new fields accumulate exponentially, tau 3.9 (familiar) to 6.4 (novel) trials (audits/2026-11-03_plateau_bound_literature.md). Earlier mentions (redistribution literature addendum, diagnostic Why section) carry the wrong reading.

2026-11-03 (A36 test, neura-1 commit 48a2125, 8 jobs, server 1.13 h, about 0.28 EUR; audits/2026-11-03_a36_result.md): ON-C equals option A bit for bit. D18 plateaus 360 / 480 / 1,320 / 840 per day; A36 3 to 27 per day (about 1/50). A36: no drift (p95/p5 day 4 19.5 to 20.2 IN, top 1% 0.05, ensemble/other 0.99 to 1.00) but no place-to-event association for any memory (per-memory 0.79 to 1.11 on every day; ON-C 1.3 to 2.8 by day 4); set 1 unchanged. Predictions: ens/other MATCHED (no association), p95/p5 MATCHED, cue mean MISSED (A36 higher), P-ONC MISSED (34 to 35%). By the owner's rule, A36 weakens learning: to the owner. Cue mean is not a learning readout. Job time A36 about 27 min, D18 about 60 min.

2026-11-03 (B1R, neura-1 commit 0044dcd, version 26aca771, 4 jobs, server 0.58 h, about 0.14 EUR; audits/2026-11-03_b1r_result.md): no recall (0 of 180 memory rows; 0 of 154 with the core silenced; 0 false recall). CA1r plateaus fired as expected (median 17 per window), but set-5 W barely moved (p99 1.005; 0.2% above 1.01): the ET scale (full at 40 Hz, from set 1) puts potentiation near 10 Hz sustained, and model CA3 inputs fire about 4 Hz (real in-field 5 to 7 Hz, peak 12 to 13.5, Mizuseki 2012, F0034 to F0036). Core silencing works. L1 MISSED, L2 MATCHED (trivially), L3 MATCHED, L4 MATCHED as restated; owner-added two MISSED. ET scale for set 5 goes to the owner.
