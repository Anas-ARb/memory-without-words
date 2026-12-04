# D4 build notes

Built 2026-10-29 and 2026-10-30 from audits/2026-10-29_d4_ca3_events_design.md. Nothing committed or pushed. No
48-day run, no recall score computed or read, worlds 2 to 6 not generated. neura-brain-v2 and every neura server or
copy untouched. TESTS_DECLARED.md, cpm/tests.py and every threshold unchanged.

## Python

requirements.txt pins numpy 2.4.6 and numba 0.67.0. The system Python 3.11 has numpy 1.26.4 and no numba. The only
interpreter on the PC with the pinned versions is the neura-brain-v2 venv, which this task must not touch. So I made a
repo-local venv, `build/venv` (inside `build/`, already in .gitignore), with
`python -m venv build/venv` and `build/venv/Scripts/python.exe -m pip install -r requirements.txt`
(numba 0.67.0, numpy 2.4.6, Python 3.11.0, the same base as before).

## Changes (file:line in the working tree)

Logs, written before any D4 code or run:
- DEVIATIONS.md:36 to 56: D4, the text of design section 4 word for word (it amends D2's 40 CA3 cells).
- TUNING_LOG.md:99 to 106: dated note. The D4 decision uses seed 1 days 1 to 38 and the day-38 probes only, and the
  v1 to v3 checks already looked at seed 1 days 39 to 48 (the design's protocol note).

cpm/circuit.py:
- 1 to 27, module docstring: D4 wiring and the theta rule. 10 to 11: the owner's point that sum normalisation counts
  as part of the plasticity rule (a heterosynaptic weight bound), not as a homeostasis rule.
- 32: `EV_CA3 = 40` replaced by `EV_ENS = 12`.
- 44: `w_ev_ca3` (20 mV) deleted. Added `p_ev_ca3` 0.75 and `w_ca3_ev` = 40 / EV_ENS (3.333 mV, was 2.0).
- 48 to 51: `rate_target_hz`, `rate_scale_exp`, `rate_scale_lo`, `rate_scale_hi` deleted. Added `theta_active_hz`
  1000/300 (3.333 Hz), `theta_setpoint` 0.10, `theta_avg` 0.5 (2-day running mean), `theta_gain_mv` 10,
  `theta_step_mv` 1.5, `theta_bound_mv` 5.
- 91 to 99: `homeo_log` removed. Added `v_rest0` (base resting levels), `theta` (800 zeros), `pbar` (None until the
  first update), `layer` (DG, CA3, CA1, event cell index for the 1 s window check) and `max1s`.
- 130 to 145, `_build`: per group in W.GROUPS order, `rng.choice(CA3, 12, replace=False)` at the same point as the old
  40-cell draw (overlap between groups allowed). Then one `rng.random` mask with p 0.75 for event cell to ensemble
  cell at `w_ec_ca3` (4.5 mV), plastic set 2, cap w_max_factor x start = 9 mV, and the return path from every
  ensemble cell to all 20 cells of its group (p 1.0, fixed, 3.333 mV, no RNG draw). No reserved cells and no LEC to
  DG input.
- 208 to 211, `homeostasis`: unchanged code (per-window weight-sum conservation). The targets are set once in `_build`
  and are never multiplied again, because `rate_homeostasis` is gone.
- 213 to 223, `excitability_homeostasis(active_frac)`: replaces `rate_homeostasis` (deleted, together with the
  population weight factor of v1 to v3). pbar = p on the first update, after that pbar += 0.5 (p - pbar).
  theta += clip(10 (0.10 - pbar), -1.5, +1.5), theta clipped to [-5, +5] and added to CA3 v_rest. The kernel is
  unchanged in this respect: it already read a per-cell v_rest.
- 225 to 228, `apply_theta`. 230 to 237, `theta_stats` (mean, sd, min, max, fraction at the lower bound, at the
  upper bound and at either bound, mean pbar).
- 245 to 259 and 280 to 319, `run` and `_kernel`: each spike of a DG, CA3, CA1 or event cell is counted into whole
  1 s bins of the window, and `max1s` keeps the highest bin mean rate per layer. This is for test 7's "no 1 s window
  above 50 Hz", which cpm/tests.py t7 does not check. Network dynamics are unchanged.

cpm/run.py:
- 1 to 17, docstring.
- 104 to 116, `_visit`: per visit window, a CA3 cell counts as active if count x 1000 / ms >= 3.333 Hz (1 spike in a
  300 ms read). This applies to every visit, with or without events. D3 slots (`_d3`), rehearsal (`_rehearse`), sleep
  and the dose arm (`_sleep`) and all probes are separate calls and are not measured. Also counted: visit windows in
  which DG, CA3 or CA1 were fully silent, and event visits whose on-groups were fully silent. The old event-free and
  all-visit counters are removed.
- 238 to 241: the per-day counters are reset and `max1s` is zeroed.
- 264 to 279, end of day: after the rates are logged and before the day's probes, `excitability_homeostasis` runs
  if plasticity is on and the day had at least one visit window. The day's rates record gets `n_visit_windows`,
  `ca3_visit_active_frac` (mean over cells of p_i), the theta stats after the update, `max1s_*` and `silent_win_*`.
  The theta vector is saved on day 38 (`theta_day38`).
- 281 to 282: `theta_final` and `ev_ensembles` saved in the result JSON.
- 329 to 343: the D4 guard (every place cue again with every CA3 theta set to the CA3 mean, tag `place_theta_mean`)
  sits behind the condition switch `theta_mean_guard`, default off (owner: not run now). It runs after all other
  day-48 probes, so turning it on changes no earlier result. theta and v_rest are restored afterwards. No scoring
  code for it was added.

New files (untracked):
- tune/d4_build_checks.py: wiring, theta-rule and smoke checks (the repo had no unit tests).
- tune/d4_stability.py: the 48-day seed 1 stability run, test 7 only (below).

## Tests run and results

The repo has no unit test suite. cpm/tests.py holds the test verdicts, and the results_pipeline_check logs came from
48-day runs started by inline commands that were not saved. I ran:

1. `py_compile` on cpm/*.py, run_all.py, report_stage_a.py, tune/*.py: OK.
2. `NUMBA_NUM_THREADS=1 build/venv/Scripts/python.exe tune/d4_build_checks.py <scratch>/smoke`: ALL PASS (34 checks).
   - Deleted parameters are gone, and the D4 constants are as designed.
   - Circuit seeds 101 and 102: 9 ensembles of 12 distinct CA3 cells. Union 103 and 101 cells (design about 102).
     Shared cells over the 36 pairs: 5 and 7 (design about 6.5).
   - Set-2 synapses: 1,654 and 1,622 (design about 1,620). Every one goes from an event cell to its own ensemble at
     4.5 mV with a 9 mV cap.
   - Return path: exactly 2,160 fixed synapses at 3.333 mV, and every ensemble cell reaches all 20 cells of its group.
   - The sum targets equal the initial sums.
   - Theta rule on synthetic input: first-day pbar = p; +1.0 mV for silent cells, -1.5 mV (capped) for always-active
     cells, 0 at the set point; running mean 0.5; bound +5 mV; v_rest changes for CA3 only.
   - 2-day smoke run (world 1, seed 101, main condition): all D4 fields are logged and theta moves. The guard is off
     by default (no `place_theta_mean` probes). The guard code path was checked with the probe stubbed out: 24 cues at
     mean theta, then theta and v_rest restored exactly.
   - 1-day plasticity-off run: theta stays 0 and pbar stays None. Peak RAM 260 MB.
   - First version of this check: the cell-count check failed (I expected 4,446 from the design). The actual count is
     4,494 both before D4 (verified on the HEAD circuit) and after it, because the encoder grew for the 6 never-visited
     places. D4 changes no cell count. The design's 4,446 is the older figure. The check was corrected and rerun.
3. `tune/d4_stability.py <scratch>/smoke/stab_1day.json --days 1`: the summary path runs (exit 0). With no day 38,
   `decision_pass` is false, as intended. Day 1: 42 s wall for 96 simulated s, peak RAM 187 MB.

Smoke physiology (days 1 and 2 only, in the tuning window; no constant changed): CA3 0.25 and 0.30 Hz, ca3i 16 and
19 Hz, CA3 visit active fraction 0.023 and 0.026, theta mean 0.77 then 1.53 mV, none at a bound, no 1 s bin above
5 Hz in any layer, no silent windows.

## The 48-day stability run (not started)

First check that AION2 is not running (the script refuses if it is), then from Git Bash:

```
cd /d/PP/cell-place-memory && NUMBA_NUM_THREADS=1 build/venv/Scripts/python.exe tune/d4_stability.py results/pipeline_check/w1_s101_main_d4.json > results_pipeline_check_d4.log 2>&1
```

What the run does:
- World seed 1, circuit seed 101, condition main (sleep replay), 48 days, theta_mean_guard off.
- Per day, the log shows the rates plus the D4 fields.
- It writes `results/pipeline_check/w1_s101_main_d4.t7.json`:
  - `decision_days_1_38_and_day38_probes`: tests.t7 on days 1 to 38 rates and the day-38 place probes, plus the test 7
    items t7 does not check (1 s bins above 50 Hz, layers fully silent in visit windows or day-38 place cues).
  - `theta_at_bound_day38` and `d4_not_holding` (more than 0.25).
  - `decision_pass`.
  - `reported_only_days_1_48`.
- It computes no recall score and reads no ev_hz.

Expected runtime: about 50 to 65 min wall.
- Earlier 48-day seed 1 runs (6,542 simulated s each): 3,066 s (v4, 2.13x), 3,894 s (v1, 1.68x), 6,972 s (v2, 0.91x,
  when the PC was short of memory).
- D4 day 1 took 42 to 45 s wall against 43 s for v4.
- Arithmetic: 6,542 s simulated / 1.7 to 2.1x = 3,100 to 3,850 s, plus the probe time inside the totals above. More
  CA3 activity as theta rises could add a few minutes.

Expected peak RAM: about 300 to 350 MB (v1 to v4: 277 to 330 MB; D4 smoke 260 to 292 MB). The result JSON is about
45 MB.

## Not done as written, or interpreted

- "Run the repo's existing unit tests and the pipeline check": no unit tests and no saved pipeline-check script exist.
  I used tune/d4_build_checks.py and a 1 to 2 day run through the same Runner path instead.
- w_ca3_ev is 40/12 = 3.3333 mV exactly. The design and D4 text round it to 3.33. I used the exact quotient so that
  the summed return drive stays at 40 mV, which is the design's stated reason.
- On a day with no visit window, theta is not updated (the design does not cover this case).
- The 1 s window check uses whole 1 s bins aligned to the start of each simulated call. Visits are 1 s or longer and
  sleep is 20 s. D3 slots, 500 ms rehearsal cues and probes are shorter than 1 s, so they contribute no bins.
- Test 8c (event plasticity off from day 39) is not acute, so theta keeps updating there. Acute lesions (8a, 8b) run
  only in probes, which never change theta.
- In the dose arm, visits are measured as in main, and the dose re-presentation is not.
- The guard's scoring function was not written. It is a recall measure, and the owner said not now.
- A process slip with no effect: one early edit attempt used a Bash heredoc, against the rule. It failed to parse and
  changed nothing. All edits were then made with scripts written by the Write tool, or with Edit.
