# D4b build notes

Built 2026-10-30 from audits/2026-10-30_d4b_design.md, on top of the uncommitted D4 build
(audits/2026-10-29_d4_build_notes.md). Nothing committed, pushed or stashed. No 48-day run started, no recall score
computed or read (no ev_hz used anywhere), no world other than seed 1 generated. neura-brain-v2 and every neura server
or copy untouched. TESTS_DECLARED.md, cpm/tests.py and every threshold unchanged (git diff against HEAD is empty for
both). Python: the repo-local venv build/venv (numpy 2.4.6, numba 0.67.0), CPU only, NUMBA_NUM_THREADS=1.

## Changes (file:line in the working tree)

Logs, written before any D4b code or run:
- DEVIATIONS.md:57 to 79: D4b, the text of design section 3 word for word.
- TUNING_LOG.md:126 to 148: the design's section 7 entry word for word, with its placeholder line filled from the
  owner's decision already logged at TUNING_LOG.md:121 to 124 (design section 6 option (a)): CA3 per cue on the day-38
  probes, DG as the mean over cues with its per-cue minimum reported (lines 143 to 145).

cpm/circuit.py:
- 21 to 29, module docstring: the D4b measured quantity and the feedback-driven CA3 interneurons.
- 48: new parameter `ca3i_rest` -65.0 (CA3 interneurons only).
- 49: `w_ca3_ca3i` 4.0 -> 16.0 (unitary EPSP 4 mV); p_ca3_ca3i 0.20 unchanged.
- 55 to 57: `theta_active_hz` deleted, `theta_bin_ms` 300.0 added. Set point 0.10, theta_avg 0.5, gain 10 mV,
  step 1.5 mV/day and bound 5 mV unchanged.
- 87 to 89, `__init__`: after the interneuron rest loop (ca3i and ca1i to `int_rest` -52) and before `_build`,
  `self.V` and `self.v_rest0`, CA3 interneurons are set to `ca3i_rest`. No RNG call added or moved.
- 222 to 223: `excitability_homeostasis` docstring (rule code unchanged).
- 246 to 278, `run`: new argument `bins` (default False). With it, the kernel counts, per CA3 cell, the whole
  theta_bin_ms bins of the window (counted from the window start, partial last bin dropped) with at least one spike,
  and `run` returns (counts, hits, n_bins), plus rec when `record` is also on. Every other caller is unchanged.
- 296 to 298 and 339 to 343, `_kernel`: arguments hits, lastb, bin_steps, n_bins; a CA3 spike in whole bin b counts
  once per (cell, bin). Network dynamics unchanged.

cpm/run.py:
- 11 to 12, docstring.
- 105 to 114, `_visit`: the visit window runs with bins=True; the hits and the bin count go to the day totals. The D4
  window measure (rate >= 1 spike per 300 ms over the window) is kept as a report (`ca3_visit_active_frac`). D3 slots,
  rehearsal, sleep, the dose arm and probes are not measured, as in D4.
- 244 to 245: per-day reset of `bin_hits` and `n_bins`.
- 271 to 278, end of day: `excitability_homeostasis` gets the per-cell bin fraction (hits over the day's whole bins),
  if plasticity is on and the day had visit bins. New logged fields: `n_visit_bins`, `ca3_visit_bin_frac` (mean),
  `ca3_bin_silent` (fraction of CA3 cells with 0 bins).

tune/d4_build_checks.py (untracked, rewritten for D4b; all D4 checks kept):
- D4b constants; `theta_active_hz` deleted.
- Per circuit seed 101 and 102: CA3 to ca3i all 16 mV, fixed, excitatory, in-degree about 160; ca3i excitatory input
  from CA3 only; resting levels (ca3i -65, ca1i -52, dgi and CA3 at v_rest -65, DG -70).
- "No tonic ca3i": 1 s with every synapse onto CA3 off and CA3 clamped at -100 mV gives 0 ca3i spikes. The D4 rest
  (-52 mV) in the same test is printed as a control.
- "Bin count equals a record-based count": on a 1.7 s window (5 whole bins, partial bin dropped) and on the real first
  visit window of seed 1 (8,913 ms, 29 bins), the kernel count equals the count from the per-step record.
- The 2-day smoke on seed 1, circuit seed 101, compared field by field with design section 4, plus the 24 place cues
  after day 2 (weight-restored probes, CA3 and DG counts only).

tune/d4_stability.py (untracked, rewritten for D4b):
- Decision on days 1 to 38 rates and the day-38 place probes: the frozen t7 (DG and CA3 as the mean over cues); plus
  CA3 per cue (every one of the 24 day-38 cues inside 5 to 30%, a missing cue fails); DG per-cue mean, minimum and
  maximum reported, not decided; no 1 s bin above 50 Hz; no layer silent in a visit window or day-38 place cue; every
  plastic weight within [0, w_max] on every day (`w_min` >= 0, `w_max_ratio` <= 1).
- `theta_bound_stop`: more than 25% of CA3 cells at +/-5 mV on day 38 (or no day 38) fails `decision_pass`.
- Days 39 to 48 (rates and probes) are reported only, with the per-cue figures per day.
- No recall score, no ev_hz.

## Checks run

1. py_compile on cpm/*.py, run_all.py, report_stage_a.py and both tune scripts: OK.
2. `NUMBA_NUM_THREADS=1 build/venv/Scripts/python.exe tune/d4_build_checks.py <scratch>/d4b_smoke`: ALL PASS
   (75 checks). No tonic ca3i: CA3 0 spikes, ca3i 0 spikes in 1 s. Control at -52 mV: 17 ca3i spikes in 1 s
   (0.2 Hz), so D4's 16 Hz came from the hair trigger on CA3 input (design section 1), not from rest alone.
3. Synthetic logic check of tune/d4_stability.py (scratch d4b_stab_logic.py): per-cue fail below 5% and above 30%,
   missing cue fails, DG per cue reported only, w below 0 and above w_max flagged, the day-39 to 48 part does not
   enter the decision: ALL PASS.
4. `tune/d4_stability.py <scratch>/d4b_smoke/stab_1day.json --days 1`: exit 0; no day 38, so `theta_bound_stop` true
   and `decision_pass` false, as intended. Day 1: 44 s wall for 96 simulated s, peak RAM 189 MB. Its day-1 numbers
   are identical to the smoke's day 1 (same seeds).

## 2-day smoke vs the auditor (seed 1 world, circuit seed 101, learning on, rule live)

| | Built, day 1 | Auditor, day 1 | Built, day 2 | Auditor, day 2 |
|---|---|---|---|---|
| DG / dgi Hz | 0.093 / 1.92 | 0.092 / 1.91 | 0.090 / 1.82 | 0.091 / 1.81 |
| CA3 / ca3i Hz | 0.484 / 8.95 | 0.48 / 8.95 | 0.516 / 10.63 | 0.52 / 10.7 |
| CA1 / ca1i Hz | 0.656 / 9.75 | 0.65 / 9.7 | 0.728 / 10.68 | 0.73 / 10.6 |
| Event cells Hz | 0.837 | 0.83 | 1.217 | 1.21 |
| Largest 1 s bin DG, CA3, CA1, event | 0.16, 0.74, 1.23, 4.83 | 0.15, 0.76, 1.19, 4.7 | 0.15, 0.82, 1.44, 4.76 | 0.15, 0.84, 1.35, 4.8 |
| Silent windows, w_max_frac | 0, 0 | 0, 0 | 0, 0 | 0, 0 |
| Visit bins | 212 | about 200 | 194 | about 200 |
| Bin mean / CA3 cells silent (bins) | 0.078 / 7.1% | 0.076 / 6.6% | 0.063 / 14.6% | 0.0625 / 16.1% |
| Theta mean / at bound | 0.24 / 0 | 0.26 / 0 | 0.54 / 0 | 0.58 / 0 |

Place cues after day 2: CA3 mean 7.83%, min 5.50%, max 11.25%, 0 of 24 below 5% (auditor 7.71%, 5.12%, 10.1%, 0
below 5%). DG mean 2.86%, min 1.94%, max 3.62% (auditor 2.88%, 2.00%, 3.56%).

The numbers reproduce within run-to-run noise. The only start-up difference: the auditor's script set ca3i V to
exactly -65 after construction, while the built code draws the initial V around the new rest, as the design's code
note asks (same RNG calls, so the networks are identical and only the trajectories differ).

Notes for the owner:
- The DG minimum cue is 1.94% here (31 of 1,600 cells), below 2.00%. The design warned of zero margin. Under the owner's
  reading (DG as the mean over cues) this is reported, not a failure; the mean is 2.86%.
- Design section 2 says dgi rests at -52 mV. In the code dgi was never in the `int_rest` loop and rests at v_rest
  -65 mV (before and after D4b); only ca1i is at -52. Nothing was changed for this. It only corrects the design's
  description.

## The 48-day stability run (not started)

First check that AION2 is not running (the script also refuses if it is), then from Git Bash:

```
cd /d/PP/cell-place-memory && NUMBA_NUM_THREADS=1 build/venv/Scripts/python.exe tune/d4_stability.py results/pipeline_check/w1_s101_main_d4b.json > results_pipeline_check_d4b.log 2>&1
```

It writes results/pipeline_check/w1_s101_main_d4b.json and w1_s101_main_d4b.t7.json (`decision_pass`,
`theta_bound_stop`, `theta_at_bound_day38`, `decision_days_1_38_and_day38_probes` with `per_cue_day38`,
`reported_only_days_39_48`). It refuses to overwrite an existing output.

Expected runtime: about 52 to 65 min wall.
- Simulated time: 6,542 s for 48 days (earlier seed 1 runs).
- Speed: D4b day 1 took 44 s wall for 96 simulated s (2.2x); the 2-day smoke took 86.6 s for 186.7 simulated s
  (2.16x). Earlier 48-day runs ran at 1.7 to 2.1x.
- Arithmetic: 6,542 s / 2.1 = 3,115 s (52 min); 6,542 s / 1.7 = 3,848 s (64 min). The probe time is inside those
  totals. CA3 at about 0.5 Hz against 0.25 Hz in D4 adds a few spikes' work.

Expected peak RAM: about 300 to 350 MB (D4b smoke 319 MB with the 2-day run in the same process; v1 to v4 48-day
runs 277 to 330 MB). Result JSON about 45 MB.

If the run fails on days 1 to 38 (frozen t7, CA3 per cue, the extra items, or the bound STOP), work goes to D5
(design section 8), per the owner's condition 2.
