# A0c results review (A0c item 11 step 6)

Neuro-auditor, 2026-10-31. Read only: no run, no code edit, no git state change; no world-1 sealed file opened.
Stage A0. Mechanism only, synthetic data. Not a Stage A result. Exploratory (A0c; measure declared in D12 and
declared for A0c before the run).

## Verdict

- Integrity: PASS. Every check I could make holds, and I recomputed every reported number from the raw files
  with my own code. All of them match the analysis output to full float precision.
- The declared wording rule (D12 item 9 as adopted by A0c item 9) selects the "did not hold / no reliable bias"
  branch. The exact sign-flip p is 0.00085, but the declared hierarchical interval includes 0
  ([-0.032, 0.541]). The rule needs both conditions, so the positive sentence may not be written.
- The sentence the script printed must NOT be used as it stands. Its first clause, "the pooled difference reported
  in the diagnosis did not hold under per-run pairing", is D12's A0b template. Applied to A0c it is false: A0c has
  no pooled diagnosis, and the A0b pairing result (T 0.340, p 4.8e-06) stands. A corrected sentence is in
  section 5.
- A1 interval includes 0. "Above the control" may not be written.
- A3: the point estimate hit the prediction (-0.210, inside -0.55 to -0.05), but its interval reaches +0.009, and
  two of five worlds show no loss. A3 is not shown to be reliably below 0. The set-1 sparsening itself is shown
  more directly by the per-set lesion states (section 6).
- Predictions: 13 hits and 3 misses (P5 narrowly, P8's wording outcome, P13 clearly). The P13 miss (Told vs N
  0.72 cells) is the most informative new finding, and it is a probable artefact of D13's r0 window.

## Table of findings by severity

| # | Severity | Finding |
|---|---|---|
| F1 | High (wording) | The printed T sentence keeps D12's A0b clause "the pooled difference reported in the diagnosis did not hold". For A0c this is untrue and reads as a retraction of D12. It must be replaced (section 5). a0c_trace.json "wording.text" also holds the raw D12 text, "By this measure A0b shows no reliable...", which contradicts the committed D12 result. It must never be quoted. |
| F2 | Medium (interpretation) | The p (0.00085) and the interval (includes 0) disagree. Any statement must give both and say why. The sign-flip treats the 25 pairs within these 5 worlds as exchangeable. The bootstrap resamples worlds, and world 22 is negative in all 5 seeds (-0.11 to -0.30). Do not write "no effect" without the p, and do not write a positive result. |
| F3 | Medium (prediction miss, mechanism) | Told vs N = 0.720 [0.375, 1.109] (A0b 0.13 [-0.06, 0.31]; predicted about 0.1, interval including 0). Pairs lived on days 1 and 2 now show more relative activation than the recent T02 pairs (0.26). This is an inverted age gradient. Inferred cause: those pairs were lived inside D13's r0 window, so their potentiated cells' raised rates became their own set points, while cells potentiated on days 3 to 5 fire above their set point and set 4 pushes them back down. This is a property of the homeostasis window, not of memory age. Told has only 10 to 13 items per world, the same across seeds. Descriptive only. |
| F4 | Medium (owner's A3 trigger) | A3 = -0.210 [-0.425, +0.009]. By world: 12 -0.47, 18 -0.50, 14 -0.20, 22 0.00, 19 +0.12. The point is in the predicted range. The direction is not shown with an interval wholly below 0, and it depends on the world. |
| F5 | Low | The lowest G1 cue is on day 3 overall (3.625%, w14_s103), as predicted. But in 15 of 25 runs a run's weakest day is day 2 (before set 4 acts), and only 7 have it on day 3. |
| F6 | Low (provenance) | Cloud env.txt says "repo commit: unknown (not a git checkout)" and "cpus: 1". Code identity on the cloud therefore rests on the sha256 pins in integrity.json and in every run file. These match e0e3bf5, so this is acceptable. The cpus line looks like a logging artefact: 15 jobs ran in parallel at about 800 s each. |

## 1. Integrity (confirmed from the data)

- Version: a0.d13_version = 80c1c1fa44d8...4a1e in all 25 main files, and in all 5 fresh 3b files.
  params_sha256 is ce6552a0...83d5 in every main file.
- Item 2 hashes: runner.py 907a167f, guards.py 91c734b0, score.py f2881300, d11.py 25ae3029, trace_measure.py
  88d5b7e0, worlds.py 8aa90246. They are the same in integrity.json, in each run's a0.pinned_sha256 and on disk.
  git diff 92b81d3 on these six files is empty, and git diff e0e3bf5 on a0/ is empty. The a0c_*.py sha256 values
  in the run files equal the files committed at e0e3bf5.
- trace_measure.py: at 287daf5, at e0e3bf5 and on disk the sha256 is 88d5b7e0fa55...7e75f84. a0c_trace.py imports
  it (`from a0 import trace_measure as TM`), refuses a different hash, and the JSON records it.
  a0c_trace.py at e0e3bf5 is 21953b2d.
- D6h world hashes: check_hash passed for 12, 14, 18, 19, 22 in my own run.
- Completeness and freeze: all 25 main runs are "complete", L = 5, no fallback. The paired A0b controls are L = 5,
  no fallback. ev_ensembles are identical, and the 24 freeze-probe times are identical in each pair.
- G1: all 5 days pass in all 25 runs (cue minimum 3.625% to 6.5%). G2 main intact: 25 of 25 pass.
  No pair was excluded.
- 3a: the 25 A0b control files re-hash to D12's logged sha256 (checked again by me).
- 3b, re-verified by me on all five worlds, not only one: fresh plastoff s101 against the A0b file. Zero
  differences in rates, templates_ca1, templates_ca3, sleep, ev_ensembles, theta_final, a0.g1, freeze L and t,
  n_hash_checks, and every probe record (tag, state, place, groups, t, dg, ca3, ca1, ev_hz; 368 to 373 probes per
  file). w_equals_w0_every_synapse, set4_all_3mV and alpha_all_zero are all True. Limit (as declared): 3b covers
  seed 101 only. For the other seeds, seed independence of the code path is inferred.
- Reproduction check (item 6): repro.log shows repro_equal true, so the wrapper reproduces D12 exactly.
- Output sha256: a0c_trace.json 558baa15...3205, a0c_trace.md 830c7d98...a452. These match the .sha256 file.

## 2. Recomputed numbers (my own code: own truth from world moments, own items, a meet-in-the-middle exact sign-flip, a bootstrap in the declared draw order)

Every value equals the analysis output exactly.

| Quantity | Value | 95% interval |
|---|---|---|
| T (cells of 12) | 0.2602 (0.0217 of 12) | [-0.0317, 0.5414] |
| Exact two-sided sign-flip p | 28,610 / 33,554,432 = 0.000853 | |
| d_z | 0.79 (MDE 0.59) | |
| Main only (T02 - N) | 0.2357 | [-0.0529, 0.5402] |
| Control only (T02 - N) | -0.0246 | [-0.2217, 0.1660] |
| Main T02 / main N | 1.305 / 1.069 | [1.054, 1.601] / [0.865, 1.277] |
| Control T02 / control N | 1.254 / 1.279 | |
| A1 = main T02 - control N | +0.026 | [-0.229, 0.324] |
| A2 = main T02 - control T02 | +0.051 | [-0.263, 0.418] |
| A3 = main N - control N | -0.210 | [-0.425, 0.009] |
| Told vs N (descriptive) | 0.720 | [0.375, 1.109] |
| Event-group rate (descriptive) | +0.0001 Hz | [-0.0098, 0.0096] |
| T(A0c) - T(A0b), descriptive | -0.079 | |

Per world T: 12 0.166, 14 0.350, 18 0.463, 19 0.522, 22 -0.200. Pairs positive: 17 of 25. Worlds positive: 4 of 5.
Leave one world out: 0.19 to 0.38, all positive.

## 3. Predictions (A0c item 8), scored

| # | Predicted | Found | Score |
|---|---|---|---|
| P1 | 25 pairs | 25 | hit |
| P2 | G1 all pass; lowest cue day 3, 3 to 4.5% | all pass; lowest 3.625% on day 3 (w14_s103) | hit (see F5) |
| P3 | G2 intact all pass; margin 0.60 to 0.85 | 25/25; margin 0.719 to 0.791 | hit |
| P4 | cue mean 8.0% (7.3 to 8.6) | 7.96% (runs 7.44 to 8.52) | hit |
| P5 | ensemble/other 1.0 (0.85 to 1.20) | 1.203 (runs 0.73 to 1.71) | miss (just above) |
| P6 | main N 0.95 (0.75 to 1.20) | 1.069 | hit |
| P7 | main-only 0.35 (0.10 to 0.65) | 0.236 | hit |
| P8 | T 0.37 (0.12 to 0.68); P(first sentence) 0.75 | T 0.260 in range; first sentence NOT reached (interval includes 0) | value hit, outcome miss |
| P9 | main T02 1.30 (0.90 to 1.70) | 1.305 | hit |
| P10 | A1 +0.02 (-0.35 to +0.40); P(wholly above 0) 0.2 | +0.026 [-0.229, 0.324] | hit (interval includes 0) |
| P11 | A2 +0.05 (-0.35 to +0.45) | +0.051 | hit |
| P12 | A3 -0.33 (-0.55 to -0.05) | -0.210 [-0.425, 0.009] | hit on the point; interval touches 0 |
| P13 | Told vs N about 0.1, interval includes 0 | 0.720 [0.375, 1.109] | miss |
| P14 | event rate within 0.02 Hz of 0, interval includes 0 | 0.0001 [-0.0098, 0.0096] | hit |
| P15 | L0 cue mean 9 to 13% | 10.81% | hit |
| P16 | L1 within 1.5 points of intact | -0.39 to -1.49 points in every run | hit (narrow) |

## 4. A1

The interval [-0.229, 0.324] includes 0. "Above the control" is banned by item 9 and may not be written. The item 9
"includes 0" sentence applies. A descriptive note is allowed with no test and no causal word: in A0b, A1 was
-0.52 [-0.66, -0.38] (wholly below 0), on the same worlds, seeds and verified controls.

## 5. Sentences the project may write (verbatim)

The T sentence follows the item 9 rule (the "no reliable bias" branch). Its first clause is corrected (F1), because
the mechanical substitution would assert something false about A0c. Record this change as a wording correction,
not a rule change:

> "Exploratory: in A0c (D13, circuit version 80c1c1fa), relative to the plasticity-off control (the A0b control
> runs, verified identical under 80c1c1fa, A0c item 3), place cues at the freeze activated T = 0.260 of 12 more
> cells of the CA3 ensembles of events at that place in the last 0 to 2 lived days than of ensembles of events
> never there (95% hierarchical interval [-0.032, 0.541], exact sign-flip p = 0.00085, 25 pairs, 5 worlds). The
> interval includes 0, so by the declared rule A0c shows no reliable stored place-to-ensemble bias in CA3. The
> sign-flip p speaks only to circuit seeds within these five synthetic worlds; world 22 was negative in all five
> seeds."

> "In absolute terms, main true-pair activation was not distinguishable from the control's never-true level
> (A1 = 0.026 [-0.229, 0.324])."

> "A2 = 0.051 [-0.263, 0.418] (interval includes 0). A3 = -0.210 [-0.425, 0.009] (interval includes 0)."

Optional, descriptive: "T(A0c) minus T(A0b) = -0.079, descriptive only, no test. Nothing reached the event cells
(event-group rate +0.0001 Hz [-0.0098, 0.0096]). Told against N was 0.72 [0.37, 1.11] cells, against a predicted
value of about 0.1; descriptive only."

Must not be written: "recall", "memory", "retrieval", "fixes", "restores", "above the control", "significant"
(even with p 0.00085), "D13 removed the loss", or any sentence built from a0c_trace.json "wording.text".

## 6. A3 and the owner's set-1 trigger

- Strictly, A3 "holds as predicted" only as a point estimate (-0.210, in range, below 0). It is not shown with an
  interval wholly below 0 (upper end +0.009), and it varies by world (two of five show none).
- The set-1 sparsening has stronger, truth-free support in the lesion states of the same runs. Per-cue CA3 mean:
  - intact 7.96%;
  - set-1 reset (L0_s1) 10.80%;
  - L0 10.81%;
  - set-2 reset 7.91%; set-3 reset 7.91%;
  - A0b control intact 10.69%.
  Resetting set 1 alone brings participation back to the control level, and the other sets do nothing to it. The
  ensemble/other ratio falls from 1.20 (intact) to 0.96 (L0_s1). So set 1 sparsens all cells, and ensemble cells
  less than the rest.
- My reading for the owner: planning the set-1 sparsening as the next learning-side item is justified. Cite the
  L0_s1 evidence above as the reason, and say that A3 itself was not shown to be reliably negative. Planning makes
  no claim. Any later test of it should declare the A3 interval, not only its sign, as the outcome. Also weigh
  F3: D13's r0 window shapes which pairs keep their activation, and a set-1 change will interact with it.

## 7. What A0c can and cannot claim; confounds

- Can: a paired, exploratory difference in CA3 ensemble-cell activation on D13 in 5 synthetic worlds x 5 seeds,
  reported with both the p and the interval, and with the absolute levels against the verified control.
- Cannot: recall, memory, retrieval, any readout alive (the event-cell difference is 0), stability after day 5,
  anything about test 7 or Stage A, or that D13 fixed A0b. The A0b to A0c comparisons are descriptive only.
- Confounds:
  - At the freeze, set 4 has acted on exactly the T02 days, so T02 and Told differ in age and also in whether
    homeostasis acted while they were lived (F3).
  - Told items are few and fixed per world.
  - The interval is driven by 5 world clusters, and world 22 points the other way.
  - "In CA3" means expressed in CA3 spikes, not where the change is stored.
  - The 3b equality covers seed 101 only.

Report written by the neuro-auditor. Files read: DEVIATIONS.md (D12, D13, D13b, A0c), TUNING_LOG.md,
a0/a0c_trace.py, a0/trace_measure.py, a0/a0c_verify.py, the A0c cloud folder, the A0b controls, results/a0c_trace,
results/a0c_checks/repro.log. Auditor's scripts are outside the project (session scratchpad).
