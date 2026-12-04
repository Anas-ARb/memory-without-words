# Positive control and readout liveness guard: proposed deviations D10 and D11

Neuro-auditor, 2026-10-31. Read only, except this file. No run, no edit to code, declarations or results, no git
change. Neither world-1 sealed recall file was opened (results/a0b/sealed/ and the attempt-1 sealed file). No key,
email or personal data sent anywhere.

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7._

Inputs: audits/2026-10-31_a0b_silent_readout_diagnosis.md, audits/2026-10-31_a0b_results_review.md,
audits/2026-10-31_stage_a0_plan.md, DEVIATIONS.md (D2, D4, D4b, D6 to D6i, A0b), TESTS_DECLARED.md (section 4, tests
1, 2, 4), cpm/circuit.py, cpm/tests.py, a0/runner.py, a0/guards.py, at worktree commit a656604. New facts read for
this declaration (read only, from D:/PP/cell-place-memory/results/a0b_cloud/results/a0b/, run files only):
- the G1 weight histograms at the freeze (report-only item of D6f, guards.weight_hist) of all 25 A0b main runs plus
  the world-1 main run;
- the intact place, event and baseline probes of w12_s101_plastoff.json (CA3 interneuron rate on place cues,
  baseline 99th percentiles).

Owner request (2026-10-31), verbatim: "propose a POSITIVE CONTROL, declared before any run: plant one place-event
association by hand (set the weights a strong learned association would have) and check that the declared readouts
detect it, and that L0 removes it. No learning experiment runs again until the readouts pass this." and "Add a guard
for future runs: a readout must be shown to be alive (positive control passes) before any recall is scored."

## Verdict in short

- D10 and D11 below are written to be committed as they stand, before any code or run. They change no circuit
  constant and no test threshold.
- "Strong" means **the cap of the learning rule** (2 x start weight), on every synapse of the association, with the
  rule's own weight-sum conservation applied. A0b learning reached the cap at single synapses in all three sets, so
  the cap is not beyond what learning does per synapse; for set 3 the plant puts more synapses at the cap than A0b
  learning did (numbers in D10, item 2).
- **Predicted D10 outcome on the current circuit (D4b at ab6f156): FAIL on the test 1 readout (most likely) and FAIL
  on the test 2 readout (certain by arithmetic); the test 4 readout most likely PASSES.** D10 is still required: it
  turns the diagnosis into a declared, recorded result, it is the first time either readout is exercised against a
  known memory, and it becomes the acceptance test any readout fix must pass.
- D11 makes every recall score depend on a passed D10 record for the exact circuit version, adds the no-answer rule
  for test 2 (an all-zero CA1 vector is no answer, not place 1), and adds a liveness item to G2.

## 1. Facts this declaration rests on

Confirmed from code and run files:

| Fact | Value | Source |
|---|---|---|
| Plastic sets | 1 EC to CA3 (p 0.15, w0 4.5, cap 9); 2 event to ensemble (p 0.75, w0 4.5, cap 9); 3 CA3 to CA3 (p 0.10, w0 1.0, cap 2.0) | circuit.py:44-53, 132-151, 172-174 |
| Cap rule | each synapse in [0, w_max_factor x w0], w_max_factor 2.0 | circuit.py:172-174 |
| Sum conservation | after every plastic window each CA3 cell's incoming sum per set moves toward its start sum (rate 0.5); not applied when plasticity is off | circuit.py:225-229, 318-320 |
| Synapse counts per world-1 circuit | set 1 about 154,050; set 2 about 1,650; set 3 about 63,800 | weight histograms, n per set |
| Per CA3 cell | about 193 set-1 inputs (60 of them from a place's active EC cells at p 0.15, so about 9); about 80 set-3 inputs | counts above / 800; encoder ACTIVE 60 |
| A0b weights at the freeze (25 main runs) | every set has synapses in the top bin (0.95 to 1.0 of cap); w_max_ratio 1.0 in 13 runs and >= 0.989 in all; fraction >= 0.75 cap: set 1 2.9 to 3.6%, set 2 16 to 24%, set 3 0.09 to 0.17% (about 60 to 110 synapses); set 3 top bin 1 to 14 synapses | G1 day-5 report.weight_hist |
| Place cue, start weights (w12 s101 control) | CA3 about 85 cells active at about 5 Hz; CA3 interneurons 9.6 Hz | intact place probes |
| Event cue, start weights | cued ensemble about 13 Hz; CA3 interneurons about 1 Hz; CA1 0 spikes | diagnosis section 1; probes |
| Test 1 threshold | baseline 99th percentile 0.167 to 0.168 Hz in every group, i.e. one spike of 20 cells in 300 ms; a hit needs 2 or more spikes | intact baseline probes; tests.py:113 (strict >) |
| Test 2 tie-break | all-zero CA1 vector correlates 0 with every template; max() returns the first key | tests.py:64-66, 150 |
| L0 | every plastic weight back to w0, theta kept | runner.py _enter("L0"); D6e |

## 2. Proposed text: D10 (positive control of the readouts)

> ## D10 (2026-10-31, before any D10 code or run; no learning; no recall of lived experience is scored): positive control of the recall readouts on D4b at ab6f156
>
> Why: the A0b diagnosis (audits/2026-10-31_a0b_silent_readout_diagnosis.md) found both recall readouts silent by
> design: no readout had ever been exercised against a known memory. Owner decision 2026-10-31, verbatim: "propose a
> POSITIVE CONTROL, declared before any run: plant one place-event association by hand (set the weights a strong
> learned association would have) and check that the declared readouts detect it, and that L0 removes it. No
> learning experiment runs again until the readouts pass this." D10 scores the detection of a planted weight pattern;
> it is not a recall score of anything lived, it makes no claim about memory, and it does not pass, replace or soften
> any test of TESTS_DECLARED.md.
>
> 1. Circuit and state. The A0 circuit exactly as D6a fixes it (cpm/circuit.py, run.py, world.py, encoder.py at
> ab6f156, parameter file a0/params_d4b_ab6f156.json, sha256 bd90f720...), world 1 (the tuning world), circuit seeds
> 101 to 105, run through the A0 runner's plasticity-off condition for lived days 1 to 5 and frozen at L = 5 as D6g
> items 1 to 3 (this gives the frozen CA1 templates of each visited place and theta 0). At the freeze the runner's
> existing check holds: every plastic weight equals w0 and theta is 0 (else harness fault). G1 is computed and
> reported; it does not stop D10 (no learning happens). The days 1 to 5 G1 record of seed 101 is compared with the
> A0b file w1_s101_plastoff.json and the comparison is reported (D10 runs on another machine; a mismatch is reported,
> not a fault). Nothing in D10 changes a constant; D10 code lives in a new file (a0/positive_control.py) that
> subclasses the A0 runner without editing it.
>
> 2. Strength. "Strong" is the cap of the learning rule, w_max_factor x w0 (set 1: 9 mV, set 3: 2 mV), on every
> planted synapse, with the rule's weight-sum conservation applied: for each planted post cell and set, the
> unplanted synapses of that set onto that cell are scaled by one common factor so the cell's incoming sum equals its
> start target (if the planted synapses alone would exceed the target, they are set to target / count and the
> others to 0; the number of such cells is reported, expected 0). Reason: A0b learning reached the cap at single
> synapses in every set (G1 weight histograms at day 5: top bin 0.95 to 1.0 populated in all 25 main runs), so per
> synapse the A0b maximum equals the cap; no stronger value is reachable by the rule, and no weaker value would test
> whether a readout can see a strong memory. In count, the set-1 plant (about 108 synapses) is within what A0b put
> near the cap (about 1,000 to 1,700 set-1 synapses in the top bin); the set-3 plant (about 120 to 140 synapses) is
> more than A0b learning put at 0.75 cap or above (about 60 to 110). The plant is therefore at or above A0b
> learning, never below it.
>
> 3. Which synapses. For a planted pair (place P, event group G), with ens(G) the 12 CA3 cells of group G
> (c.ev_ca3[G]), EC(P) the 60 EC cells with R[P] above REST_HZ, and A(P) the CA3 place assembly of P = the CA3 cells
> with at least 1 spike in the 300 ms read of at least 2 of 3 weight-restored full cues of P in the frozen unplanted
> state:
> - S1: set-1 synapses EC(P) to ens(G) (about 12 x 60 x 0.15 = 108): to cap.
> - S3f: set-3 synapses A(P) to ens(G) (place to event; about 0.10 x |A(P)| x 12): to cap.
> - S3b: set-3 synapses ens(G) to A(P) minus ens(G) (event to place; about the same count): to cap.
> - Set 2 (group G's event cells to ens(G)) stays at w0. Reason: each ensemble cell's set-2 inputs come only from its
>   group, so under sum conservation a learned group cannot raise them all; set 2 carries no place, so it is not
>   part of a place-event association.
> - Place learning (EC(P) to A(P), recurrence inside A(P)) is not planted in arms A and B, so any detection there is
>   due to the association alone.
> - Control pair (P', G'): its own synapses (the S1, S3f, S3b sets of P' and G') stay exactly at w0 and are excluded
>   from the sum compensation; compensation is spread over the remaining synapses of each planted cell.
> - Arm C (test 4 readout), a separate planted state per round: for place Q, set-1 synapses EC(Q) to A(Q) and set-3
>   synapses inside A(Q), to cap with the same compensation; control place Q' left at w0.
> After planting, the code checks and records: every planted synapse at its declared value, every touched (cell,
> set) sum equal to its target within 1e-9, the counts per set, the fraction of plastic weights at cap (must be at
> most 20%, G1's rule), and the planted state's hash, which is checked before and after every probe as for the A0
> lesion states. L0 restores w = w0 (checked equal) and gets its own hash.
>
> 4. Pair choice, fixed before any run. Per circuit seed, numpy default_rng(30030 + circuit seed), 3 rounds. In each
> round: draw G and G' among the 9 groups, unused in earlier rounds, with ens(G) and ens(G') disjoint; draw P and P'
> among places 0 to 23 that have a CA1 template at L = 5, unused in earlier rounds, with encoder overlap of P and P'
> at most 0.30; draw Q and Q' among the remaining places with a template, overlap at most 0.30. Redraw until the
> conditions hold (at most 1,000 draws, else the seed is reported "no valid pair" and counts as a fail of every arm).
> The world log's truth is not used: no learning happens, so only the planted pair is "true".
>
> 5. States and cues per round (all weight-restored, plasticity off, 500 ms cue, last 300 ms read, as
> TESTS_DECLARED section 4):
> - Planted AB state (S1, S3f, S3b of (P, G)) and its L0 state; planted C state (Q) and its L0 state.
> - In each state: its own 100-cue baseline (the frozen random place-like cues), the 24 place cues, the no-cue
>   window and the 12 repeat cues of the similar-pair places, so G2 (D6f with A0b item 2: the planted states use the
>   learned-role band, the L0 states the loss-expected band) is computed in every state. An arm's round counts only if
>   G2 passes in both of its states.
> - Arm A (test 1 readout): 10 full cues of P and 10 of P'. Arm B (test 2 readout): 10 event cues of G and 10 of G'.
>   Arm C (test 4 readout): 1 full cue and 10 half cues (the frozen random half of the active input cells) of Q and of
>   Q'.
>
> 6. Readouts, as frozen, plus D11's no-answer rule.
> - Arm A: a reading of group g on a cue is a hit if its rate is above the group's 99th percentile of the state's own
>   baseline (tests.py rule, strict >). Planted hit = cue P, group G. Control false = cue P', group G'. Cross false =
>   cue P read G, and cue P' read G.
> - Arm B: decoded place = the template of highest Pearson correlation with the CA1 read vector (frozen t2), with the
>   no-answer rule of D11 (an all-zero CA1 vector, a vector of zero variance, or a tie at the maximum is no answer and
>   counts as wrong). Planted correct = cue G decodes P. Control false = cue G' decodes P'. Cross false = cue G decodes
>   P'. Chance = 1/24. The no-answer fraction is reported per state.
> - Arm C: r = Pearson correlation of each half cue's CA3 vector with the full cue of the same place in the same state
>   (frozen t4). Difference = mean r(Q) minus mean r(Q').
>
> 7. Pass criteria, per arm, frozen thresholds reused. Each item must hold on the mean over the 5 circuit seeds AND in
> at least 4 of the 5 (per seed: pooled over its 3 rounds, 30 cues per reading).
> - Arm A: (A1) planted hit >= 0.80 (test 1's 0 to 2 day threshold); (A2) control false <= 0.10 and each cross false
>   <= 0.10 (test 1's false recall threshold); (A3) in L0, planted hit <= 0.10 and planted hit minus L0 hit >= 0.70,
>   with exact McNemar p < 0.05 over the 150 cue pairs (planted cue k against L0 cue k, all seeds pooled).
> - Arm B: (B1) planted correct >= 0.70 and >= chance + 0.40 = 0.442 (test 2's threshold with one true place);
>   (B2) control false <= chance + 0.10 = 0.142 and cross false <= 0.142; (B3) in L0, planted correct <= 0.142, with
>   exact McNemar p < 0.05 over the 150 cue pairs.
> - Arm C: (C1) difference >= 0.10 in the planted state (test 4's trained minus novel margin); (C2) difference < 0.10
>   in L0 (D6e's L0 rule for test 4); (C3) planted minus L0 difference > 0 with sign-flip p < 0.05 (D6g item 17
>   method on the 15 round values, 10,000 draws, default_rng(20261031)). Absolute r is reported against test 4's 0.80
>   and 0.81; it is not a D10 item.
> - Reported for every arm: per seed and pooled values, Clopper-Pearson 95% intervals on the pooled 150 cues (arms A
>   and B), the planted ensemble's spikes per cue, event-cell spikes per group per cue, CA1 spikes per event cue,
>   CA3 interneuron rate per cue.
> - Verdict per arm: PASS only if every item of the arm holds. Each arm's verdict stands alone; it licenses only the
>   readouts named in D11.
> Sizing: a working readout is expected near 1.0 against a background near 0.01 to 0.07, an effect of about 0.9;
> with 30 cues per seed the binomial standard error at 0.80 is 0.073, so a seed at a true 0.95 passes A1 with high
> probability and a seed at a true 0.80 is a coin flip (borderline by design: the threshold is test 1's own).
>
> 8. Predicted outcome, written before any run (arithmetic in audits/2026-10-31_positive_control_declaration.md
> section 4): arm B FAILS (every event cue gives no answer); arm A most likely FAILS on A1 (hit expected 0.05 to 0.5,
> ceiling about 0.82), with A2 and A3 passing; arm C most likely PASSES. A failure is reported as the D10 result for
> D4b; it is not explained away and nothing is tuned in response. Any readout fix is a new circuit version with its
> own deviation, and passes only by D10 run on that version (circuit seeds 101 to 105 and, if any tuning used D10 or
> seeds 101 to 105, also 106 to 110, which no tuning has seen).
>
> 9. Where and cost. On the PC, one process at Below Normal, after checking that AION2 is not running and Unreal is
> closed; no cloud, no model calls, money cost 0. Per circuit seed: 5 plasticity-off lived days with the G1 guard
> cues, about 540 simulated s (A0b plastoff runs: 502 to 542 s); 12 states x 137 state cues (100 baseline, 24 place,
> 1 no-cue, 12 repeat) x 0.5 s = 822 s; arm A and B cues 6 states x 40 x 0.5 s = 120 s; arm C cues 6 states x 22 x
> 0.5 s = 66 s; mapping cues 12 places x 3 x 0.5 s = 18 s; total about 1,566 simulated s. Five seeds: about 7,830
> simulated s. At 0.468 wall s per simulated s (PC, TUNING_LOG) that is about 3,660 s = 61 min; at the cloud's 0.61,
> about 4,780 s = 80 min. Peak memory about 300 to 700 MB. Two processes in parallel would halve the wall time at
> about 1.4 GB.
>
> 10. Order: this entry and D11 committed; then D10 code and D11's no-answer rule, build checks (a 1% dry run marked
> not a result; the plant checks of item 3 on seed 101), then the D10 run, then its record (D11) committed with the
> commit hash it ran at. The neuro-auditor reviews the D10 result before any statement about the readouts is
> written.

## 3. Proposed text: D11 (readout liveness before any recall is scored)

> ## D11 (2026-10-31, before any D10 run and before any further recall score): a readout must be shown alive before any recall is scored
>
> Owner decision 2026-10-31, verbatim: "Add a guard for future runs: a readout must be shown to be alive (positive
> control passes) before any recall is scored." Applies to every run that scores recall: A0 attempts, Stage A,
> Stage C and any learning experiment, every condition (main, plasticity-off, shuffled labels, 8c, sleep arms) and
> every lesion state.
>
> 1. Positive control record. A recall score from readout R on circuit version V may be computed only if a D10
> record for V exists in which R's arm passed. Version V = the sha256 of the LF bytes of cpm/circuit.py, cpm/run.py,
> cpm/encoder.py and cpm/tests.py, plus the sha256 of the frozen parameter file; any change to one of them is a new
> version and needs its own D10 pass. The record (results/positive_control/<V>/d10_record.json) holds V, the commit
> the D10 run used, the per-arm verdicts and every D10 item, and is committed before any score that relies on it.
> Readouts and the arm that licenses them: the event-group hit rule (tests 1, 1b, 5, 5b, 5c, 6, 6b, 8c, the
> base-rate comparison, the shuffled-label control for test 1, the "who" report) needs arm A; the CA1 place decoder
> (test 2, the shuffled-label control for test 2, the Stage C word-memory comparison) needs arm B; the CA3 half-cue
> correlation (tests 4 and 8b) needs arm C. Test 6a decodes route sequences from CA3 and has no D10 arm: it is not
> scored until its own positive control is declared and passed. Tests 3, 3a, 7, 8a and 9 are not recall readouts and
> are not gated.
>
> 2. Scorer refusal. a0/score.py, the Stage A scorer and any later scorer check item 1 before reading any probe: if
> the record is missing, belongs to another version, or the arm did not pass, the scorer writes "not scored: readout
> not shown alive (D11)" for every test that needs that readout and computes no number for it; it never writes a
> partial or provisional value. A scorer that cannot verify the record exits with an error. Dry runs may bypass the
> check only with their output marked "not a result".
>
> 3. No-answer rule for the CA1 decoder (fixes the test 2 tie-break, cpm/tests.py lines 64 and 150). For an event
> cue, if the CA1 read vector has no spike, or has zero variance, or its highest correlation is shared by two or more
> templates, the cue gives no answer. A no-answer cue counts as not correct (it stays in the denominator), chance is
> computed as before, and the fraction of no-answer cues is reported beside every test 2 accuracy. This applies to
> test 2, its shuffled-label control and its plasticity-off control. It can only lower an accuracy that the tie-break
> had inflated; it changes no threshold.
>
> 4. G2 liveness item (added to D6f's G2, computed in every state before any recall is read, without truth):
> - Event-group readout: count the readings (24 place cues x 9 groups, minus (home, sleep)) above their group's
>   threshold. The readout is alive in the state if the count is at least 6 (one-sided binomial p = 0.022 against the
>   1% rate a 99th-percentile threshold allows at n = 215; 5 would give p = 0.066).
> - CA1 decoder: alive in the state if at least one event cue gives an answer (item 3).
> - CA3 half-cue correlation: alive if every half cue has at least one CA3 spike (G2's per-cue CA3 band already
>   implies this; recorded explicitly).
> - In the main intact state a dead readout fails G2 for that readout: every test that needs it is "not shown" for
>   that run (D6g item 7: counts as a fail). In loss-expected states (plasticity-off control, L0, L2, per-set resets,
>   8b, shuffled labels, 8c) a dead readout is reported, not failed, because silence there can be the true result; but
>   a "control fails" or lesion verdict for a readout counts only if the same run's main intact state has that readout
>   alive and item 1 holds. A readout that is dead in every cue of every state of a run fails the guard for that run.
>
> 5. What this touches. TESTS_DECLARED section 4 (readouts: a precondition is added, the readout definitions are
> unchanged), test 2's scoring (item 3), section 5.1's controls for tests 1 and 2 (they count only with a live main
> readout), D6f's G2 (item 4) and D6g item 7 (new "not scored" and "not shown" causes). No test threshold changes; the
> only new numbers are guard rules (6 readings, one answer). The A0, A0b and D6i records are not rescored and their
> verdicts stand as committed.

## 4. Predicted D10 outcome, with the arithmetic

Units as in the diagnosis: a jump of w mV peaks at 0.1575 x w mV; a presynaptic rate r gives a mean drive of
r x w x 5 ms; the gap from rest to threshold is 15 mV. All figures below are arithmetic from measured rates, not a
simulation (no run was made for this declaration). Confirmed inputs are marked in section 1; the rest is inference.

**Arm B (test 2 readout): FAIL, certain.**
- The event cue drives ens(G) at about 13 Hz; set 2 is not planted, so this stays.
- ens(G) to an assembly cell of P: about 1.2 planted synapses at the 2 mV cap, so 1.2 x 13 Hz x 2 x 5 ms = 0.16 mV.
  A(P) cannot fire, so CA1 receives no place pattern.
- ens(G) to CA1 directly (fixed, 9 mV, p 0.10): about 0.7 mV, as in the diagnosis.
- CA1 stays at 0 spikes. Under D11's rule every cue gives no answer, so planted correct = 0 against 0.70. B2 and B3
  pass trivially.
- This matches the diagnosis's global upper bound: with every weight at cap and theta +5 mV, CA1 reached only 60
  spikes over 400 cells in 500 ms.

**Arm A (test 1 readout): most likely FAIL on A1.**
- ens(G) cells on a cue of P after the plant:
  - about 9 active EC inputs at 9 mV: 9 x 40 Hz x 9 x 5 ms = 16.2 mV;
  - plus EC rest about 2.0 mV (compensated rest weights about 4.3 mV);
  - plus set 3 from A(P), about 0.4 mV;
  - minus CA3 interneuron inhibition on place cues, 30 inputs x 9.6 Hz x 3 mV x 8 ms = 6.9 mV;
  - net about 11.7 mV of mean drive. That is below the 15 mV gap, so the cells fire only on fluctuations, at an
    estimated 3 to 15 Hz.
- The return path at 3.33 mV then gives each event cell 12 x (3 to 15 Hz) x 3.33 x 5 ms = 0.6 to 3.0 mV of mean
  drive.
- Event cells can fire only when one of their own 0.5 Hz background jumps (12.6 mV peak) lands on top of at least
  about 2.4 mV of drive.
- A hit needs at least 2 spikes in the group in 300 ms, because the threshold is one spike (0.167 Hz, measured).
  Even if every background jump fired a spike, the expected count is 20 cells x 0.5 Hz x about 0.31 s = 3.1, and
  P(at least 2) = 0.82. That is the ceiling of this readout.
- Expected planted hit: about 0.05 to 0.5, so A1 most likely fails. A2 and A3 most likely pass, because unplanted
  readings stay near the 1% baseline rate.
- An above-control planted hit is possible. If it appears, it is reported as detection gated by the event cells'
  own background noise, not as a working readout.
- The diagnosis's global cap bound (28 ensemble spikes in 500 ms) is lower than this estimate, because capping every
  weight also raised inhibition everywhere. A targeted plant keeps inhibition at its measured level. This is why
  arm A is predicted "most likely FAIL", not "certain FAIL".

**Arm C (test 4 readout): most likely PASS.**
- The half-cue correlation is alive: A0b learning moved it (trained minus novel 0.19 against 0.005 in the control),
  L0 and L2 removed it, and the recurrent lesion did not.
- Planting EC(Q) to A(Q) at cap gives each assembly cell about 4.5 active inputs at 9 mV on a half cue. That is the
  same drive an unplanted full cue gives, so the half cue should recall A(Q) better than for Q'.
- Uncertain: per-place cap plants have never been run, and the gain comes from the input weights, not from
  recurrent completion (8b).

**Why D10 is still required although arms A and B are predicted to fail.**
- It makes the diagnosis a declared, recorded result on the frozen circuit.
- It is the first measurement of what each readout does with a known memory.
- It runs D11's no-answer rule end to end.
- It qualifies (or not) the one readout that seems alive (test 4).
- It becomes the acceptance test that any readout fix must pass under D11.

## 5. What a readout fix must achieve to pass D10 (targets only, no design)

A fix is a new circuit version (D11 item 1). It must pass D10 as written, with set 2 at w0 and the plant at the cap.
The numbers below bound what that means.

| Target | Must reach | Now (D4b) | Bound from the diagnosis |
|---|---|---|---|
| A1: planted place cue fires its group | >= 2 spikes in the group's 300 ms read in >= 80% of cues, not from background coincidence (the 0.82 ceiling above) | estimated 0.05 to 0.5 | a full 12-cell synchronous volley peaks at 6.3 mV against a 15 mV gap, so the volley must deliver about 2.4 x more (about 2.5 x D2's summed 40 mV); mean-driven firing needs about 900 ensemble spikes/s into each event cell, against about 5 now and an estimated 36 to 180 under the plant |
| A2: unplanted pairs stay quiet | <= 10% per reading; baseline false rate stays at its 1% definition | about 1% | the event cells' background jump (12.6 mV) already sits 2.4 mV under threshold; a fix that only raises gain moves the false rate too |
| B1: planted event cue decodes its place | an answer in nearly every cue and the planted place decoded in >= 70% | 0 answers | CA1 needs about 15 mV; now ensemble to CA1 about 0.7 mV mean (1.42 mV per spike peak) and set 3 ensemble to assembly 0.08 mV (0.16 at cap), about 100 x short; a place cue gives CA1 about 126 spikes per cue (the templates' scale); the global cap bound gives 60 spikes in 500 ms |
| B2: unplanted groups do not decode the control place | <= 0.142 | 0 (no answers) | |
| C: half-cue gain | planted minus unplanted >= 0.10, gone in L0 | predicted to pass | A0b learned 0.19 |
| All arms: L0 removes it | as items A3, B3, C2 | | the plant is the only difference from L0 |
| Unchanged limits | G1 and G2 pass in every D10 state (CA3 5 to 30% per cue, CA3 interneurons <= 60 Hz, event cells not globally on, no 1 s window above 50 Hz), test 7 rate limits on the 5 lived days | pass | the event cue keeps its group at 24 to 45 Hz; a fix must keep event-driven daily rates inside 0.05 to 20 Hz |

Two cautions for whoever writes the fix deviation:
- Passing D10 at the cap does not show that A0b-sized learning would be seen. The diagnosis measured that learning
  added about 0.3 active ensemble cells and about 0.4 spikes per 300 ms on true pairs. A readout that passes D10 may
  still miss that, and that is a separate question with its own declared measure.
- A fix tuned until D10 passes is fitted to D10. That is why D10 item 8 adds seeds 106 to 110 for the acceptance run
  of any tuned fix. Every tuning step goes to TUNING_LOG on world 1 only.

## 6. Confirmed against inferred

- Confirmed (code and run files):
  - the synapse sets, weights, caps and sum rule;
  - the A0b weight histograms (cap reached in every set);
  - the CA3 interneuron rate on place cues;
  - the one-spike baseline threshold;
  - the tie-break;
  - every diagnosis figure quoted here (taken from the diagnosis, not recomputed).
- Inferred (arithmetic, no simulation):
  - the planted ensemble rate of 3 to 15 Hz;
  - the arm A hit range and its 0.82 ceiling;
  - the arm C outcome;
  - the run time (from measured rates of 0.468 and 0.61 wall s per simulated s).

## 7. What is right already

- The diagnosis isolated the cause without touching the sealed files or tuning anything, and it put a global upper
  bound on the claim that the readouts are not alive.
- The A0 runner already has the parts D10 needs: the plasticity-off freeze check, per-state hashes, lesion entry and
  exit, the per-state baselines and the G2 cue set. D10 can subclass it without changing circuit code.
- D6f's G1 weight histogram, a report-only item, is what made it possible to say from data, not assumption, that
  learning reaches the cap.
