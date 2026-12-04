# A0b results review (Stage A0, attempt 2), before any claim

Neuro-auditor, 2026-10-31. Read only, except this file. No run, no git change, no other edit. World-1 sealed recall
files (attempt 1 and A0b) not opened. No key, email or personal data sent anywhere.

_Stage A0. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7._

Inputs: results/a0b_cloud/results/a0b/ (a0_report.md/.json/.log, STATUS, w1_pipeline_guards.json, w1_determinism.log,
the 60 run files and logs, wave_*.json, selection.json, env.txt, results_a0_cloud.log); worktree at 499bbc4
(DEVIATIONS D6 to D6h, D7, A0b; TUNING_LOG; plan 2.3 and 2.4; a0b_floor_and_gate_review; a0/score.py, guards.py,
stats.py, runner.py, worlds.py, count_items.py; cpm/tests.py). Recompute: my own script (scratchpad recompute.py),
using cpm/world.py only to rebuild the worlds; truth, thresholds, test 1, test 2, test 4, 8b and the sign-flip test
written independently of a0/score.py.

## Verdict in short

- **Integrity: clean.** 60 of 60 runs present and complete, plus the 2 world-1 pipeline runs; no harness fault, no
  fallback, every run frozen at L = 5, every control paired at the same L; hash checks 2,708 per main run and 459 per
  other run, all passed; parameter and code hashes match commit 499bbc4; world hashes matched.
- **Core verdict: FAIL**, and it does not depend on A0b (same FAIL under the original D6f rule, where the guards would
  also have failed).
- **The failure is a silent readout, not a measured absence of storage.** Place cues almost never make event cells
  fire (mean 0.011 Hz), and event cues evoke zero CA1 spikes in every run, so test 2's decoder returns its tie-break
  (place 1) in main, control, L0, L2 and shuffle alike.
- **Several "pass" lines in the report are vacuous** (false recall, control fails test 1, L0, L2, shuffle at chance
  for test 1, 8c): they pass because nothing recalls in any condition.
- **The printed L1 wording "stored in synapse strengths" must not be used.** There is no storage claim to qualify.
- **One real learned effect, reported only:** learning raised CA3 half-cue reliability (test 4 r 0.55 against 0.26
  for the control). Resetting or shuffling the learned weights removes it; the recurrent lesion does not. It fails its
  frozen threshold and is not what-where recall.

## 1. Integrity

| Check | Result | Evidence |
|---|---|---|
| Runs present | 60 of 60 (25 main, 25 plasticity-off, 5 shuffle, 5 8c) + 2 pipeline | file list; wave_a0.json n 60, every exit 0, n_failed_process 0 |
| Status | all "complete", none "harness_fault", none "complete_fallback", none dry_run, time_scale 1.0 | a0.status, a0.freeze in every run file |
| Freeze L | 5 in all 60; fallback False everywhere | a0.freeze |
| Pairing (A0b item 5) | pair_L_matches True for all 35 non-main runs | a0.pair_L_matches |
| Weights unchanged by probes | hash checks 2,708 (main) and 459 (others), no mismatch (a mismatch raises HarnessFault and sets status) | a0.n_hash_checks; runner.py lines 123 to 125, 162, 191 |
| Plasticity-off equals w0, theta 0 at the freeze | implicitly passed (runner raises a harness fault otherwise, line 280) | status complete |
| Parameter file | bd90f720... in every run and env.txt, equals D6a | a0.params_sha256 |
| Code | 9 LF hashes in env.txt and run files equal `git show 499bbc4:<file>` (I recomputed all 9) | env.txt |
| World hashes | server re-ran the D6h selection: "matches the committed record: [12, 14, 18, 19, 22]"; runner check_hash before every run exits on mismatch, and every run exists | results_a0_cloud.log line 6; runner.py line 513 |
| World-1 pipeline gate (A0b item 3) | stop False, no reasons; under D6f it would stop (G1 day 5, L1 cues 4, 5, 23) | w1_pipeline_guards.json |
| Determinism (A0b item 7) | days 1 to 4 equal attempt 1 exactly; day 5 also equal (weakest cue 4.625%, mean 7.27%) | w1_determinism.log; w1_s101_main.log |
| Sealed world-1 recall | new file, sha256 7907c371..., not opened | results_a0_cloud.log |

Note on world 1: attempt 1's L1 cues out of band (4, 8, 19) differ from A0b's (4, 5, 23). This is expected, not a
determinism fault: attempt 1 froze at L = 4 (complete_fallback_L4), A0b at L = 5, so the batteries are of different
states.

Provenance gaps (minor, not integrity faults): env.txt says "repo commit: unknown (not a git checkout)" (the code
hashes stand in for it); env.txt and the cloud log say "1 CPUs" with 15 workers, yet wall s per simulated s was 0.61
per run, so the CPU count is misread, not a 15-to-1 overload; the world hash is checked but not written into each run
file; run files carry the short label without "not progress on test 7".

### Guards per run and state

- **G1 (A0b item 1): passed on all 5 days in all 60 runs.** No seed stopped; no world fails A0 by G1.
- **G2 in the core states:** passed in main intact, L0, L2 for all 25 main runs and in the control intact state for
  all 25 controls. Main intact had cues below 5% but at or above 3% in 4 runs (12 s103 4.75%, 19 s103 4.50%, 19 s105
  4.50%, 22 s102 4.75%), allowed by A0b.
- **Not shown under A0b (16 states, none core):** L0_s3 in 8 runs, 8b on recall in 4, L0_s2 in 3 (all per-cue CA3
  below 5%, loss-expected band), and **8c in world 12** (cue 23 at 4.875%, D6f band).
- **Under the original D6f rule (sensitivity):** 15 of 25 main runs would have tripped G1 before day 5 and been frozen
  at another L (whose battery was never run), plus the world-12 shuffle; L1 would be not shown in 8 more runs. Five of
  those trips are on day 2 (12 s103, 14 s102, 18 s105, 22 s101, 22 s102), which D6f calls "unstable during learning";
  world 22 has two of them and would fail A0 outright by G1. So under D6f the guard leg of the core already fails.

### Builder choices, ruled

1. **Shuffled labels and 8c kept the 5% to 30% band.** Accepted. A0b item 2 names only main intact and L1 for the 3%
   band and says every other item is unchanged; both conditions are loss-expected by their own pass rules (shuffle at
   chance; 8c new-pair hit <= false + 0.10). It is the stricter reading and was in committed code (guards.cue_rule,
   431d9da) before any run, but it is not written in DEVIATIONS; add it as a builder reading to the A0b record,
   labelled "recorded after the runs, coded before". Its only effect here: 8c not shown in world 12.
2. **L1 "within 0.10" read in both directions, with "no declared wording" if L1 rises more than 0.10.** Accepted as a
   literal reading of "within", and the fallback is honest. Moot here (section 3.3).

## 2. Recompute (independent)

My numbers equal the report's to the third decimal in every cell I checked.

| World | T1 hit 0-2 main (ctrl) | false main (ctrl) | L0 hit | L2 hit | L1 hit | T2 acc main = ctrl = L0 = L2 / chance | T4 r main (ctrl) | T4 trained-novel main (ctrl) | 8b r lesion (drop) |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 0.000 (0.000) | 0.003 (0.001) | 0.015 | 0.007 | 0.000 | 0.222 / 0.171 | 0.555 (0.273) | 0.205 (0.034) | 0.551 (0.004) |
| 14 | 0.010 (0.010) | 0.000 (0.004) | 0.000 | 0.000 | 0.000 | 0.333 / 0.144 | 0.532 (0.251) | 0.171 (0.001) | 0.537 (-0.006) |
| 18 | 0.000 (0.000) | 0.003 (0.002) | 0.000 | 0.000 | 0.000 | 0.375 / 0.141 | 0.542 (0.254) | 0.204 (-0.014) | 0.538 (0.005) |
| 19 | 0.010 (0.000) | 0.006 (0.004) | 0.020 | 0.000 | 0.000 | 0.111 / 0.153 | 0.543 (0.266) | 0.167 (0.005) | 0.554 (-0.011) |
| 22 | 0.000 (0.011) | 0.004 (0.002) | 0.011 | 0.000 | 0.000 | 0.250 / 0.146 | 0.577 (0.251) | 0.205 (-0.002) | 0.546 (0.030) |
| mean | 0.004 (0.004) | 0.003 (0.003) | 0.009 | 0.001 | 0.000 | 0.258 / 0.151 | 0.550 (0.259) | 0.190 (0.005) | 0.545 (0.004) |

- Test 1 items 0 to 2 days: 27, 21, 17, 20, 18 per seed (515 item x seed pairs). Paired learned minus control, my
  sign-flip (10,000 draws, my own RNG): T = -0.0002, p = 1.0, only 4 discordant items of 515. Report: T = -0.0002,
  p = 1.0, bootstrap 95% CI -0.011 to 0.010. Agree.
- Test 4 learned minus control, per place, pooled (report, checked against my per-world means): T = 0.291, p = 0.0001,
  CI 0.270 to 0.314. 8b intact minus lesion: T = 0.0003, p = 0.96, CI -0.014 to 0.015.
- L0 / L2 test 4 trained minus novel (world means): L0 -0.082 to -0.106 (mean -0.093), L2 -0.047 to -0.097 (mean
  -0.066). L1: 0.319 to 0.348 (mean 0.332), against intact 0.190.

### What the readouts actually did (confirmed from the probes)

- **Event cues: CA1 silent.** In every run and every state (main, control, L0, L2, shuffle), every event cue's CA1
  vector is all zeros (9 of 9 cues in worlds 12, 14, 19; 8 of 8 in 18, 22). The frozen t2 code gives correlation 0 to
  every template and `max` returns the first key, place 1, in all 50 main and control runs. Test 2 accuracy is
  therefore "fraction of groups that ever happened at place 1", identical in every condition. In w12 s101 the event cue
  drives its own group at 24 to 42 Hz and about 1% of CA3 (its ensemble), and nothing beyond.
- **Place cues: event cells nearly silent.** CA3 7.3% active and CA1 active, but event cells average 0.011 Hz; about
  6.5% of group readings contain any spike, almost all a single spike (0.167 Hz). Baseline 99th percentiles are not
  zero, so the threshold is not the problem; there is simply no cue-driven event output.
- So A0 cannot tell "no association stored" from "association stored but too weak to cross the fixed return path".
  Either way the declared tests fail.

## 3. Each declared test against its frozen threshold

Pass rule: 4 of 5 worlds and the mean (plan 1.4, D6), plus the pooled conditions where declared (plan 2.3).

| Test | Threshold | Numbers | Verdict | Note |
|---|---|---|---|---|
| A0-1a test 1 hit 0-2 d | >= 0.80 | mean 0.004, 0 of 5 | **FAIL** | |
| A0-1b false recall | <= 0.10 | mean 0.003, 5 of 5 | PASS (vacuous) | nothing fires, so nothing false fires |
| A0-1c learned minus control | >= 0.30, p < 0.05, CI low >= 0.15 | -0.000; p 1.0; CI -0.011 to 0.010 | **FAIL** | precise null, not low power (plan: power > 0.99 at 0.30) |
| A0-1d control hit minus false | <= 0.10 | 0.002, 5 of 5 | PASS (vacuous) | |
| A0-1e circuit minus base rate | >= 0.20 | 0.004, 0 of 5 | **FAIL** | |
| A0-1f one-shot 1b | >= 0.60 | 0.003 (ctrl 0.003), 0 of 5 | FAIL (reported) | |
| A0-2a test 2 accuracy | >= 0.70 and >= chance + 0.40 | 0.258 vs chance 0.151; margin -0.442; 0 of 5 | **FAIL** | readout degenerate (section 2) |
| A0-2b control test 2 | <= chance + 0.10 | 2 of 5 (12, 19 pass; 14, 18, 22 fail) | **FAIL** (artefact) | control "beats chance" only because place 1 is a true place for many groups |
| A0-4a test 4 | r >= 0.81 and trained - novel >= 0.10 | r 0.550; t-n 0.190; margin -0.260; 0 of 5 | **FAIL** | r is below the half-cue input correlation (0.71): no completion beyond the input |
| A0-4b control trained - novel | < 0.10 | 0.005, 5 of 5 | **PASS** (informative) | |
| A0-L0 weights reset | hit - ctrl <= 0.10, acc - ctrl <= 0.10 (4 of 5), t4 t-n < 0.10, upper95 <= 0.10 | hit 0.005, 5 of 5; acc 0.000, 5 of 5 (degenerate); t-n -0.093, 5 of 5; upper95 0.019 and 0.000 | PASS by the numbers, **uninformative** for test 1 and 2 | the test 4 leg is informative (section 4) |
| A0-L2 changes shuffled | as L0 | hit -0.003; acc 0.000; t-n -0.066; upper95 0.004 and 0.000 | PASS by the numbers, **uninformative** for test 1 and 2 | as L0 |
| A0-8b recurrent lesion | drop >= 0.15 and ends <= 0.71 | drop 0.004 (p 0.96); ends 0.545; 0 of 5 | **FAIL** | completion gain is not carried by the recurrents |
| Shuffled labels, test 1 at chance | hit - false <= 0.10 | 5 of 5 | True (vacuous) | |
| Shuffled labels, test 2 at chance | acc <= chance + 0.10 | 3 of 5 (18, 22 fail) | False (artefact) | same tie-break |
| 8c (reported) | new-pair hit <= false + 0.10 and 3a | pass in 14, 18, 19, 22; world 12 not shown (G2) | PASS (vacuous), NOT SHOWN in world 12 | not evidence that set 2 is needed; nothing recalls anywhere |
| 3a / 3b / 6b / 8a (reported) | frozen | 3a pass 25 of 25; 3b fail 25 of 25; 6b 0.000 (vacuous); 8a fail 25 of 25 | as stated | |

### 3.1 Core verdict (D6e)

G1 and G2: pass under A0b. Test 1: FAIL. Control fails test 1: pass (vacuous). Test 2: FAIL. Control fails test 2:
FAIL (artefact). Test 4: FAIL. Control fails test 4: PASS. L0, L2: pass by the numbers, uninformative. 8b: FAIL.
**Core: FAIL** (four legs fail on their own).

### 3.2 D6f sensitivity

Core under D6f: FAIL, with the guard leg also failing (15 main runs refrozen at another L, 5 day-2 trips, world 22
failing by G1). **The result does not depend on A0b.** A0b changed only whether the failure is read as "guards" or
"recall"; under either rule there is no pass to protect.

### 3.3 L1 wording (A0b item 4)

Mechanically: L1 is shown in 5 of 5 worlds, intact minus L1 is 0.000 to 0.010, so the rule prints "stored in synapse
strengths". **Ruling: the wording does not apply.** Item 4 qualifies "the A0 storage claim", and the core failed, so
there is no storage claim. Both values sit at the floor (intact 0.004), so L1 could not have fallen by 0.10: "within
0.10" is a floor effect, and calling it consistent with the D6e prediction is the same error item 4 forbids for a
not-shown state. Also, on the one measure with a learned effect (test 4), L1 raised trained minus novel from 0.190 to
0.332, a change above 0.10, so theta is not inert in this circuit. The applicable statement is: "No storage claim is
made, so A0b item 4's wording does not apply; L1 was shown in 5 worlds but at floor, so the excitability share of
recall was not measurable."

## 4. What A0b can and cannot claim

Can:
- A0, attempt 2 (A0b), failed its declared core verdict, on five fresh worlds, with clean integrity, and the failure
  does not depend on A0b.
- The null on place-to-event recall is precise (CI -0.011 to 0.010, against a declared margin of 0.30).
- Reported without a threshold, as exploratory: learning raised CA3 half-cue reliability for visited places; resetting
  or shuffling only the learned weight changes (theta kept) removed it, the recurrent lesion did not, so in this circuit
  it is carried by learned feedforward structure (consistent with the world-1 guard note that the set-1 reset returned
  selectivity to control). That is a change in the place code, not memory of what happened where.

Cannot:
- Any storage or "memory in the connections" claim, with or without a qualifier. L0 and L2 passing is not support:
  there was nothing to remove.
- Any statement that 8c "passed" or that event-to-CA3 plasticity is or is not needed.
- Anything about test 7, stability, forgetting, sleep or Stage A. D4b remains a design that fails test 7.
- Generality beyond A0b's conditions: attempt 2; world 1 (tuning world) excluded and its recall sealed in both
  attempts; the 3% floor was chosen after seeing world-1 guard data (no recall data); D4b frozen after 5 days only.

Confounds and limits:
- **Silent readouts.** Both recall directions are read through fixed return paths that produced no cue-driven output,
  so tests 1, 1b, 2, L0, L1, L2 (recall legs), shuffle and 8c measure the readout's silence, not the store. This is an
  inference from the probes, not a tested cause.
- **Test 2 tie-break.** The frozen t2 code turns an all-zero response into a fixed guess that depends on JSON key order.
  Its numbers are not a measure of anything; A0-2b and shuffle_t2 "failing" is that guess landing on a busy place.
  For Stage A, the frozen scorer needs a declared rule for a silent cue (a deviation before any Stage A run).
- G2 checks sparseness and selectivity of CA3 and the event layer not being globally on, but nothing checks that a
  readout is alive at all; a silent readout passes every guard.
- Theta differs between main and control (F-A0-4); for test 4 this is answered by L0 (theta kept, gain gone).

## 5. Report overstatements to fix before anything is written

| # | Severity | Where | Problem | Fix |
|---|---|---|---|---|
| R1 | High | a0_report.md last line; a0_report.json l1_claim | prints "stored in synapse strengths" with no storage claim, at floor | replace with section 3.3's sentence |
| R2 | High | rules table and core dict | A0-L0, A0-L2 "pass", A0-1b, A0-1d "pass", shuffle_t1 True, 8c "pass" with no note that they are vacuous | mark "pass (uninformative: intact recall at floor)" |
| R3 | High | T2 column, A0-2a/2b, shuffle_t2 | no statement that every event cue gave zero CA1 spikes and the decoder fell to place 1 in every condition | state it; treat T2 values as not a measurement |
| R4 | Medium | sensitivity line | says only "the same (core_pass False)"; omits that under D6f the guards fail, 15 main runs refreeze, world 22 fails by G1 | add the counts |
| R5 | Low | header | "Every recall number has the plasticity-off control beside it": L0, L2, L1 and 8b columns do not | add the control or reword |
| R6 | Low | DEVIATIONS | shuffle and 8c band reading not declared | record as a builder reading (section 1) |

## 6. Sentences the project may write as its A0 claim

> Stage A0, attempt 2 (A0b). Mechanism only, synthetic data; not a Stage A result and not progress on test 7. The D4b
> circuit, frozen after 5 lived days, was tested on worlds 12, 14, 18, 19 and 22 with 5 circuit seeds each and a
> paired plasticity-off control; all 60 runs were complete and passed their guards and hash checks. The declared core
> verdict is FAIL, and it is the same under the original D6f guard rule. Place-to-event recall was absent: hit rate
> 0.004 against 0.80 required and 0.004 for the control (paired difference -0.000, 95% CI -0.011 to 0.010). Event cues
> evoked no CA1 activity, so event-to-place recall was not measurable. Completion failed its threshold (r 0.55 against
> 0.81), and the recurrent lesion did not lower it (drop 0.00 against 0.15). Because no recall was present, the weight
> reset, shuffle and excitability lesions are uninformative, and A0 makes no claim that memory is stored in synapse
> strengths.

Optional, only if labelled exactly so:

> Reported without a declared threshold (exploratory): learning raised the CA3 half-cue to full-cue correlation of
> visited places from 0.26 to 0.55 (pooled paired difference 0.29, 95% CI 0.27 to 0.31). Resetting or shuffling only
> the learned weight changes removed it, and cutting the recurrent synapses did not. This is a learned change in the
> place code, not what-where recall, and it passes no A0 test.

## What was done right

- The declared order was kept: A0b written, reviewed and approved before any D6h run; world-1 pipeline and
  determinism check first; recall sealed; no tuning after the stop.
- Integrity is complete and checkable: paired controls at the same L, freeze hashes in every probe, world hashes,
  code and parameter hashes.
- The scorer prints the D6f sensitivity column and the attempt-1 record in every table, as declared.
- The null is well powered and precise, so this is a real FAIL, not an underpowered one.

_Stage A0. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7._
