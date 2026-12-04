# D10 result review: positive control of the recall readouts on circuit version 697c5a79

Neuro-auditor, 2026-10-31. Read only, except this file. No run, no code edit, no git change. Neither world-1 sealed
recall file was opened. No D13 file and nothing under results/d13_checks/ was read or touched. No email or personal
data was sent to any service; no outside service was used.

Inputs: DEVIATIONS.md D10 and D11; audits/2026-10-31_positive_control_declaration.md (section 4);
a0/positive_control.py and a0/d11.py (identical at bbadb48, HEAD and the working tree); a0/guards.py, a0/stats.py and
cpm/tests.py helpers; results/positive_control/697c5a79e032f7871ff2d9478592bea5a74177a93d3ec2a45023dd70a8ea8742/
(d10_record.json as committed in fafec0b, w1_s101_d10.json to w1_s105_d10.json); results/positive_control_logs/d10_run.log.
Recompute: an independent script in the session scratchpad (d10_recompute.py) that reads the run files, rebuilds V from
bbadb48's blobs with git show, and recomputes every arm item with its own threshold, decoder, correlation, McNemar and
sign-flip code (it imports nothing from a0 or cpm). Not a result file.

## Verdict in short

- **Integrity holds.** The code that ran equals bbadb48's files; V recomputed from bbadb48 equals the record's V; all 5
  seeds and 3 rounds per seed are complete; every plant check passed; 4,117 hash checks per seed without a fault; G2
  passed in all 60 states; seed 101's G1 record equals A0b's w1_s101_plastoff exactly.
- **The record is confirmed.** Every arm item recomputed from the run files matches the record to the printed digit.
- **Arm A (event-group hit rule): FAIL.** Planted hit 0.627 (94 of 150), below 0.80 in all 5 seeds.
- **Arm B (CA1 place decoder): FAIL.** Planted correct 0 of 150; every event cue in every state gave no answer (CA1 had
  0 spikes on every event cue).
- **Arm C (CA3 half-cue correlation): PASS.** Planted minus control 0.386 (all 5 seeds 0.365 to 0.410); L0 0.010; sign-flip
  p 0.0003 on 15 round values, all positive.
- **Predictions:** B and C as declared. A failed as declared, but the hit (0.627) was above the declared 0.05 to 0.5 band,
  and the A3 drop item failed although the declaration said A3 would pass. That second point is an error in my own
  declaration (see section 4).
- **Licence under D11 on V 697c5a79:** only the CA3 half-cue correlation (tests 4 and 8b). Nothing else may be scored on
  this version.

## Problems found, by severity

| # | Severity | What | Confirmed or inferred |
|---|----------|------|-----------------------|
| 1 | Medium | a0/d11.py version() hashes 4 fixed files and the default parameter file from runner.load_params(). A new circuit in a new file (or run with a new parameter file passed elsewhere) may compute the same V and so inherit arm C's licence silently. D13 must be checked against this before any score. | Code read: confirmed. Effect on D13: inferred (D13 files not read, by instruction) |
| 2 | Medium | Arm C's plant is far stronger per place than A0b learning: 1,069 to 1,543 synapses per state, of which 796 to 999 are set-1 at cap for ONE place, against A0b's 1,000 to 1,700 set-1 top-bin synapses summed over all places. D10 item 2's "at or above A0b, never below" argument was made for the AB plant only. The pass shows the readout responds to a strong place pattern; it does not show it can see A0b-strength learning. | Confirmed (plant counts in the run files; A0b counts from D10 item 2) |
| 3 | Low | D11 item 4's event-group liveness rule (at least 6 of 215 readings) cannot see a single association: in the 15 planted AB states it counted 0 to 4, while arm A hit 63% on the planted pair. Only reported in D10, so no verdict changes. It is a guard against a fully silent state, not a detector, and it should be read that way in sparse-memory states. | Confirmed |
| 4 | Low | The declaration predicted A3 would pass while A1 fails. But A3's drop item (hit minus L0 at least 0.70) cannot pass unless the hit is at least 0.70. My error; the prediction was internally inconsistent. | Confirmed |
| 5 | Low | The record's commit field (b244ef3) is HEAD at the time the record was written, not when the run started. The run began about 05:02, when HEAD was 39d7f43, and three commits landed during it. None touches a file the run imports (bbadb48 to b244ef3 changes only docs, TUNING_LOG, a0/trace_measure.py and its test). The run files' code_sha256 covers 9 files but not a0/positive_control.py or a0/d11.py themselves. | Confirmed; that these two were unchanged during the run is inferred (equal at bbadb48, HEAD and the working tree) |
| 6 | Low | D10 item 6 (and my declaration) says "cross false = cue P read G", which is the planted hit itself. A typo; the builder's reading is the only sensible one (section 5). | Confirmed |

## 1. Integrity

- **Code.** In every run file, a0.code_sha256 (cpm/circuit.py, run.py, world.py, encoder.py, tests.py; a0/runner.py,
  guards.py, score.py, stats.py) equals the LF sha256 of bbadb48's blobs. a0/positive_control.py and a0/d11.py are the
  same at bbadb48, HEAD and the working tree, and git diff --stat bbadb48 HEAD touches no file under a0/ or cpm/ except
  the new trace_measure.py and test_trace_measure.py. The untracked D13 files are not imported by the D10 path, and
  runner.py's hash equals bbadb48's.
- **Version.** V rebuilt from bbadb48 (the four version files plus params bd90f720...) = 697c5a79e032f787...a8742 =
  record.version = the directory name. version_files and params_sha256 in the record equal bbadb48's.
- **Completeness.** 5 seeds, each status "complete", dry_run false, time_scale 1.0, 12 states, 3 rounds; every round has
  10 + 10 arm A cues, 10 + 10 arm B cues, 100 baseline cues per state, and 1 + 10 full and half cues per place in arm C.
  Wall time 3,630 s (60.5 min), close to the declared 61 min; peak 211 to 219 MB.
- **No valid pair.** Never needed: every round found its pair on draw 1 or within the draw limit; the overlaps of
  P and P', and of Q and Q', are at most 0.30.
- **Plants.** All 30 planted states have plant_checks_pass true. Sum deviation at most 5.7e-13 (limit 1e-9). Cells over
  target: 0 (expected 0). Cells not compensable: 0. Fraction of plastic weights at cap: at most 0.0070 (limit 0.20). Set 2
  and the control synapses stay at w0. AB plants: S1 88 to 126, S3f 64 to 87, S3b 57 to 89, matching D10's estimates.
  All 30 L0 states have l0_equals_w0 true.
- **Hashes.** 4,117 hash checks per seed, no fault; every state has its own hash.
- **G2.** Passes in all 60 states (planted states on the A0b learned-role band, L0 states on the D6f band), so every
  round counts for every arm. G2 is taken from the record (guards.py at bbadb48's hash); I did not recompute it.
- **G1.** All 5 days pass in all 5 seeds. Seed 101's days 1 to 5 equal A0b's w1_s101_plastoff on every compared key
  (equal true, 0 mismatches). The plasticity-off path reproduces across the two machines bit for bit.

## 2. Arms recomputed from the run files (5-seed mean; seeds passing; item verdict)

**Arm A, event-group hit rule: FAIL**
- A1 planted hit: per seed 0.667, 0.667, 0.700, 0.500, 0.600. Mean 0.627, 0 of 5 seeds at 0.80 or above. FAIL.
  Pooled 94 of 150, Clopper-Pearson 0.544 to 0.704: the interval excludes 0.80.
- A2 control false: mean 0.007 (one false hit, seed 101), 5 of 5. PASS.
- A2 cross false, P read G': 0.000, 5 of 5. PASS.
- A2 cross false, P' read G: 0.000, 5 of 5. PASS.
- A3 L0 hit: 0.000 (0 of 150), 5 of 5. PASS.
- A3 hit minus L0: mean 0.627, 1 of 5 seeds (seed 103 at exactly 0.70). FAIL.
- A3 McNemar: 94 discordant pairs against 0, p = 1.0e-28. PASS.
- Mechanism (reported numbers):
  - The planted ensemble fires strongly: 41 to 56 spikes per P cue against 2.2 in L0 (about 14 Hz per cell, inside
    the declared 3 to 15 Hz).
  - Group G's 20 event cells give only 2.3 spikes per P cue (L0 0.06; other groups 0.07).
  - The threshold is one spike (99th percentile 0.178 Hz), so a hit needs 2 spikes. A Poisson count of mean 2.3 gives
    P(at least 2) = 0.67, which is what was observed.
  - So this is the declared case "detection gated by the event cells' own background noise": the stage from the
    ensemble to the event cells limits the readout.

**Arm B, CA1 place decoder: FAIL**
- B1 planted correct: 0.000 in every seed. FAIL.
- B2 control false and cross false: 0.000, 5 of 5. PASS (trivially).
- B3 L0 correct: 0.000, 5 of 5. PASS (trivially).
- B3 McNemar: no discordant pair, p = 1.0. FAIL.
- No-answer fraction: 1.0 in every seed, in both the AB and AB_L0 states. CA1 spikes per event cue: 0.0 in every
  seed.
- D11's no-answer rule ran end to end. Before D11, the old tie-break would have returned place 0 here: a fake answer
  that would have been right whenever P = 0.

**Arm C, CA3 half-cue correlation: PASS**
- C1 planted difference: per seed 0.388, 0.410, 0.365, 0.381, 0.387. Mean 0.386, 5 of 5. PASS.
- C2 L0 difference: per seed 0.024, -0.057, 0.023, 0.030, 0.032. Mean 0.010, 5 of 5. PASS. One single round reached 0.130
  (seed 105, round 1), but D10 items are judged per seed, pooled over its rounds.
- C3 sign-flip:
  - T = 0.376 over 15 round values, all positive (smallest 0.256). p = 0.0003 (10,000 draws, default_rng(20261031),
    the same stratification as a0/stats.py: seed as world, round as item). PASS.
  - With all 15 values positive, only the all-plus and all-minus sign patterns reach |T|. The exact p is
    2 / 2^15 = 6.1e-5; the Monte Carlo value is consistent with it.
- Absolute r, reported against test 4's 0.80 and 0.81: planted r(Q) 0.627 to 0.675 per seed; r(Q') 0.21 to 0.31.
- Every half cue had at least one CA3 spike (at least 4) in every C and C_L0 state, so ca3_half is alive everywhere.

Every number above matches d10_record.json (items, per-seed lists, pooled counts and intervals, McNemar and sign-flip).

## 3. Against D10's criteria

I applied each item exactly as written: on the 5-seed mean AND in at least 4 of 5 seeds, per seed pooled over 3 rounds
and 30 cues. Each arm is a PASS only if every item holds.
- Arm A fails 2 of 7 items: A1 (mean and seed count) and the A3 drop (mean and seed count). A failure is final for D4b.
  D10 item 8 forbids explaining it away and forbids tuning anything in response.
- Arm B fails 2 of 5 items: B1 and the B3 McNemar.
- Arm C passes all 3 items with wide margins. C1 is 3.9 times its threshold; the lowest seed is 0.365 against 0.10.
- No seed was a borderline coin flip in a way that would change a verdict. Arm A's best seed (0.70) is still below 0.80,
  and its pooled upper bound is 0.704.

## 4. Against the declared predictions (declaration section 4, D10 item 8)

- **B, "FAIL, certain":** confirmed in every detail (CA1 at 0 spikes, every cue no answer, B2 and B3 trivial).
- **A, "most likely FAIL on A1, A2 and A3 pass":**
  - The verdict and A2 were as predicted.
  - The hit of 0.627 was above the declared 0.05 to 0.5 band and below the 0.82 ceiling. The event-cell stage passed
    about 2.3 of the 3.1 spikes the ceiling allows, more than I estimated.
  - The A3 drop item failed. My declaration should not have said "A3 passes", because the drop (at least 0.70) cannot
    hold when A1 fails below 0.70. L0's own items (L0 hit 0, McNemar) did pass, as predicted.
- **C, "most likely PASS":** confirmed. The size (0.386) is about twice A0b's trained minus novel (0.19). This fits a
  plant that is much stronger per place than learning made it (problem 2).

## 5. Rulings on the builder's readings

1. **Cross false read as "cue P read G'" and "cue P' read G": accepted.**
   - The written "cue P read G" is the planted hit itself, so it is a typo in D10 item 6 (copied from my declaration).
   - The two readings the builder used are the two off-diagonal cells of the 2 x 2 pair design. That is the only
     reading under which "each cross false" tests specificity.
   - Both are 0.000, so the reading changes no verdict.
2. **Plant conflicts left at w0, with the count recorded: accepted.**
   - A conflict is a synapse that belongs both to the planted set and to the protected control set. AB states had 0;
     C states had 2 to 67 out of about 1,250 to 1,550 (at most about 4.5%). They come from EC cells and assembly cells
     that Q and Q' share.
   - D10 item 3 says the control synapses "stay exactly at w0". Letting the control win is the reading that keeps the
     control clean. It can only weaken the plant, and arm C passed anyway.
3. **D10's G2 on the A0b bands, with D11 liveness reported only: accepted.**
   - D10 item 5 names the bands: planted states use the learned-role (A0b) band, L0 states the loss-expected (D6f)
     band. The code passes rule "a0b" for AB and C, and "d6f" for both L0 states.
   - D11 item 4 governs runs that score recall. D10 scores no recall, and its planted states are neither a main intact
     state nor a loss-expected state.
   - Gating would have changed nothing:
     - arm B's decoder is dead in every state, so B fails either way;
     - arm A's event-group liveness reads 0 to 4 in every planted state, so gating would only have removed every arm A
       round and still failed A;
     - ca3_half is alive in all 30 C states, so C is unchanged.
   - Problem 3 is a note on how D11 item 4 should be read, not an objection to this reading.

## 6. Licences under D11 on circuit version 697c5a79

- **Licensed:** the CA3 half-cue correlation, readout ca3_half: tests 4 and 8b.
- **Not licensed:**
  - the event-group hit rule: tests 1, 1b, 5, 5b, 5c, 6, 6b, 8c, the base-rate comparison, the shuffled-label control
    for test 1, the "who" report and the test 8a lure readout as mapped in a0/d11.py;
  - the CA1 place decoder: test 2, its shuffled-label control, and the Stage C word-memory comparison.
  - On this version, every one of these writes "not scored: readout not shown alive (D11)".
- **Never gated by D10:** test 6a has no arm and stays unscored. Tests 3, 3a, 7, 8a (overlaps) and 9 are not gated.
- **What the C licence means:**
  - Test 4's readout can see a strong planted place pattern and loses it under L0.
  - It does not say test 4 would pass. The absolute r (about 0.65) is below test 4's 0.80.
  - It does not say the readout can see a place memory as strong as A0b learning made one (problem 2).
  - It does not say anything about 8b's recurrent completion: the arm C plant includes the input weights, and the
    declaration noted that the gain comes from them.
- **Records already committed:** A0, A0b, D6i and D12 are not rescored. D12 is not a recall score.

## 7. What this means for the held route and the learning work

- **The diagnosis is now a declared result.**
  - On D4b, a strong hand-planted place-event association is invisible to the CA1 decoder: CA1 stays silent.
  - The event-group rule sees it only through background noise, at 0.63.
  - The weak point is between the ensemble and its readers (the ensemble itself fires about 23 times above L0). This
    is the stage the held return route targets.
  - D10 does not test that route; it only shows that a fix is needed. Nothing may be tuned in response to D10 on D4b.
- **The held route stays held.** If it is taken up, it is a new deviation on a new circuit version and needs its own D10
  record:
  - seeds 101 to 105;
  - and, if any tuning used D10 or these seeds, also 106 to 110 (D10 item 8);
  - before any test 1 or test 2 score.
  - The route plan's A3 row says "holds whenever A1 holds". That is right, and it is the correct form of the statement
    my declaration got wrong.
- **D13 is a new circuit version (D13 item 10).**
  - None of the licences above carries over to it, including arm C's.
  - D13 needs its own D10 record for its own V, with every arm run, before any recall score on it.
- **Check before any D13 score (problem 1):** confirm that D11.version() on the D13 path gives a V other than 697c5a79.
  - version() hashes cpm/circuit.py, run.py, encoder.py, tests.py and the parameter file that runner.load_params()
    returns by default.
  - A circuit in cpm/circuit_d13.py with a0/params_d13.json would change V only if those files enter the hash.
  - If the D13 V comes out equal to 697c5a79, the D13 run would inherit arm C's licence silently. That would be a D11
    breach: a fix to version() (with its own entry) before any D13 score, not after.
  - I did not read the D13 files, by instruction, so this is a risk to verify, not a finding about D13.
- **Smaller fixes for the next D10 run (own entry, no rescoring of this one):**
  - record the start commit as well as the end commit;
  - add the runner script and d11.py to the run file's code hashes;
  - state the arm C plant's strength against A0b per place, the way D10 item 2 does for the AB plant.

## 8. What was done right

- The run went as declared: version hash, plant checks, a hash on every state, an L0 check, and the G1 cross-machine
  check, all recorded.
- The pairs were fixed by seed.
- The predictions were committed before the run, and the result was recorded before any statement.
- The no-answer rule removed a fake decoder answer.
- Failures were recorded as failures, and nothing was tuned.

## 9. The sentence the project may write

"On circuit version 697c5a79 (D4b at ab6f156 with the D11 no-answer rule; code of bbadb48; world 1; circuit seeds 101 to
105), the D10 positive control failed for the event-group hit rule (planted hit 0.627, 94 of 150, under 0.80 in all
five seeds) and for the CA1 place decoder (0 of 150 correct, every event cue without an answer). It passed for the CA3
half-cue correlation (planted minus control 0.386, L0 0.010, sign-flip p 0.0003). Under D11, only tests 4 and 8b may be
scored on this version. D10 measures the detection of a hand-planted weight pattern, not memory of anything lived."
