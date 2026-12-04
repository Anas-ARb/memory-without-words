# D4 build check, before the 48-day seed 1 stability run

Neuro-auditor, 2026-10-30. Read only, except this file. Read: audits/2026-10-29_d4_ca3_events_design.md (my design),
audits/2026-10-29_d4_build_notes.md, the working-tree diff of cpm/circuit.py, cpm/run.py, DEVIATIONS.md, TUNING_LOG.md,
tune/d4_build_checks.py, tune/d4_stability.py, cpm/tests.py (t7), TESTS_DECLARED.md. Ran tune/d4_build_checks.py
(ALL PASS, 34 checks) and four auditor diagnostics of 1 or 2 lived days each on seed 1 days 1 to 2 (scripts and outputs
in the session scratchpad, not in the repo). No recall score was computed and no ev_hz was read. No world generated, no
git change, no 48-day run.

## Verdict

**NO GO for the run as D4 is written.** The code matches the design, the gap fillers are acceptable, the decision
script applies test 7 as frozen code does, and no frozen file changed. But measured on days 1 and 2, the D4 rule cannot
reach its set point for most CA3 cells. About 55% of all CA3 cells will sit at the +5 mV bound by about day 6 and
stay there. So "D4 not holding" (more than 25% at a bound on day 38) will trip, and `decision_pass` will be false, by
construction. The 1.5 mV/day cap is **not** the cause, and days 1 to 37 do not fail test 7 (see section 5). No constant
change in the code fixes this. It needs a design decision before the run (section 6), because no constant may change
once the run has been seen.

## Findings by severity

| # | Severity | Finding |
|---|---|---|
| 1 | Blocking | The theta rule saturates. Even with theta held at +5 mV, 69% of the cells that were silent at 0 mV stay silent in every visit window. With +10 mV for every cell, 71% of cells are still silent. Expected theta_at_bound on day 38 is about 0.55 to 0.6, against a limit of 0.25. |
| 2 | Note, owner | Test 7 "active fraction per place cue 5 to 30%". Frozen t7 checks the mean over the 24 cues. Read per cue, day 38 would likely fail (minimum single cue 2.8% at theta 0 and 3.6% with +5 mV for every cell). The decision follows the frozen code, but the owner should know the text can be read the other way. |
| 3 | Note | cpm/tests.py did not exist at ff5082e. It came in with 4d4e273 and has not changed since (no diff from 4d4e273 or HEAD). TESTS_DECLARED.md has no diff since ff5082e. |
| 4 | Note | d4_stability.py folds d4_not_holding into decision_pass. That matches TUNING_LOG (2026-10-29 evening). My design said the flag is "reported ... even when test 7 passes". Both fields are written separately, so nothing is lost. |
| 5 | Minor | "all weights in [0, w_max]" is enforced by clipping in the kernel and in _scale, and w_min and w_max_ratio are logged, but the decision script does not check them. A one-line check would make it explicit. |
| 6 | Minor | Only 10 to 11 visit windows a day (TESTS_DECLARED section 8 assumed about 25). p_i therefore moves in steps of about 0.1, and the set point 0.10 means one active window a day. The rule dithers. |
| 7 | Minor | The 4,446 cells in my design was wrong. 4,494 holds before and after D4, as the build checks confirm. Also, EC inputs per CA3 cell are 0.15 x 1,284 = 193, not 184. |

## 1. Code against the design (all confirmed)

- Ensembles: `rng.choice(CA3, 12, replace=False)` per group in W.GROUPS order, at the old draw point, with overlap
  allowed (circuit.py 130 to 145). The union is 103 and 101 cells (seeds 101 and 102), and 5 and 7 cells are shared over
  the 36 pairs. Design: about 102 and about 6.5.
- Event to ensemble: p `p_ev_ca3` 0.75, start weight `w_ec_ca3` read from the same parameter (4.5 mV), plastic set 2,
  wcap = w0 x 2 = 9 mV. There are 1,654 and 1,622 synapses (design about 1,620). `w_ev_ca3` is deleted.
- Return path: every ensemble cell to all 20 cells of its group, fixed, 40/12 = 3.3333 mV, no RNG draw, 2,160
  synapses. Using the exact quotient instead of 3.33 is right, because it keeps the 40 mV sum that was the reason for
  the value.
- No reserved cells and no LEC to DG input: confirmed.
- Theta rule (circuit.py 213 to 228, run.py 104 to 116 and 264 to 279):
  - A cell is active in a visit window if count x 1000 / ms >= 3.333 Hz, counted for every visit window only.
  - pbar = p on the first update, then pbar += 0.5 (p - pbar).
  - theta += clip(10 x (0.10 - pbar), +/-1.5), clipped to +/-5 mV, applied to CA3 v_rest only.
  - The update runs once a day, after the rates are logged and before the probes, and only with plasticity on.
  - Probes never call it, so theta is frozen in acute lesions.
  - D3 slots, rehearsal, sleep, the dose arm and probes are separate `_run` calls and are not measured.
- Old population factor: `rate_homeostasis`, `homeo_log` and the four rate_* parameters are gone (grep finds no
  reference anywhere in the repo).
- Sum conservation: `target` is set once in `_build` and only read afterwards.
- Guard: behind `theta_mean_guard`, default off. It runs after all other day-48 probes and restores theta.
- One property of the constants, not a code fault: the upward step can never exceed 1.0 mV/day, because the gain is
  10 mV and the largest error is 0.10 (pbar = 0). So the 1.5 cap binds only downward (pbar above 0.25).

## 2. Gap fillers

| Gap filler | Judgement |
|---|---|
| No theta update on a day with no visit window | Acceptable. No measurement means no evidence, and pbar keeps its value. It cannot occur on seed 1 (10 to 11 windows a day). |
| Theta keeps updating in 8c from day 39 | Acceptable and correct. 8c is a chronic lesion, so homeostasis keeps running, as it does in main. The "no homeostasis" note in TESTS_DECLARED belongs to the acute 8a. D4's text ("frozen in acute lesions") already covers it. |
| Dose arm re-presentation not measured | This is the design itself (section 2.1), not a gap filler. Correct. |
| Sub-1 s windows give no 1 s bins | Acceptable. Bins are whole 1 s bins from each call's start, the partial last bin is dropped, and sleep (20 s) is included. The measured maximum 1 s bin is 0.46 to 0.92 Hz for DG, CA3 and CA1 and 4.7 Hz for event cells. That is a factor of about 10 to 100 from 50 Hz, so the bin alignment cannot change the outcome. |
| Cell count 4,494 | Correct. The design's figure was wrong (finding 7). |

## 3. tune/d4_stability.py decision

- tests.t7 runs on the rates of days 1 to 38 and on the place probes with tag "place", place < 24, day 38. This is the
  frozen code (finding 2 covers mean versus per cue).
- The extra items are checked too:
  - any day's `max1s_*` above 50 Hz (DG, CA3, CA1, event cells);
  - any visit window in which DG, CA3 or CA1 was fully silent, or all on-groups of an event visit were silent;
  - any day-38 place cue with DG, CA3 or CA1 fully silent.
- `d4_not_holding` = day-38 theta_at_bound above 0.25. `decision_pass` also requires that day 38 exists.
- Days 39 to 48 go in a separate "reported_only_days_1_48" block.
- No recall score: the script never reads ev_hz and calls no recall test. The result JSON will still hold raw ev_hz
  from the Runner's probes, so nobody should open the probe records.
- It refuses to run when AION2 is running or when the output file already exists.

## 4. Frozen files

- TESTS_DECLARED.md: no diff since ff5082e.
- cpm/tests.py: unchanged since it was created in 4d4e273 (finding 3).
- No threshold appears in the diff.

## 5. Smoke readings and the theta ramp (the owner's question)

I reproduced the smoke exactly:

| Day | CA3 | ca3i | Visit active fraction | Theta mean | Theta max | Theta min |
|---|---|---|---|---|---|---|
| 1 | 0.250 Hz | 16.2 Hz | 0.0231 | 0.77 mV | | |
| 2 | 0.295 Hz | 18.7 Hz | 0.0256 | 1.53 mV | 2.0 mV | -3.0 mV |

No windows were silent and w_max_frac was 0. After day 2, pbar is exactly 0 for 72.4% of CA3 cells, at least 0.10
for 7.3%, and above 0.25 for 0.4%.

**Does the cap make days 1 to 38 fail by construction? No.**
- The ramp is limited by the gain, not by the cap: a silent cell rises 1.0 mV a day.
- On days 1 to 37, test 7 checks rates only. Place probes run first on day 38, so the active-fraction limit is judged
  only on the day-38 probes.
- The day 1 and 2 rates are inside every limit: CA3 0.25 to 0.30 Hz against 0.05 to 20, ca3i 16 to 19 Hz against 1 to
  60, DG 0.09 Hz against 0.02 to 2.
- For responsive cells the loop settles. The linearised day map has determinant 0.5 (moduli 0.71 per day) and is
  stable while 1 mV changes a cell's p by less than 0.6, so it settles within about 10 to 15 days.

**But the bound fails by construction.** Auditor diagnostics, 1 lived day each, update disabled, same seeds:

| CA3 theta | Cells silent in every visit window | Place-cue CA3 active (mean of 24) | Single cues (min to max) | ca3i |
|---|---|---|---|---|
| 0 | 79.5% | 4.45% | 2.8% to 6.9% | 16.2 Hz |
| +2.5 mV, every cell | 76.5% | 5.36% | | 18.8 Hz |
| +5 mV, every cell | 74.1% | 5.84% | 3.6% to 8.3% | 21.4 Hz |
| +7.5 mV, every cell | 71.8% | 6.91% | | 24.0 Hz |
| +10 mV, every cell | 70.8% | 7.54% | | 26.8 Hz |
| Rule endpoint: +5 for cells silent at 0, -5 above 0.25, else 0 | 70.4% | 6.55% | | 19.7 Hz |

In the endpoint emulation, 636 cells were silent at theta 0. At +5 mV, 69.2% of them were still silent and only 7.4%
reached p >= 0.10. So about 0.69 x 636 / 800 = 55% of CA3 is at the upper bound for good, plus the few hot cells at
the lower bound.

Nothing in the 38 days can rescue these cells:
- A cell that never spikes gets no STDP potentiation.
- Sum conservation holds its input sums.
- Decay pulls its weights back to w0.

Likely cause (inferred, arithmetic): the CA3 interneurons fire tonically (rest -52 mV, threshold -50 mV). ca3i is at
16 Hz while CA3 is at 0.25 Hz. Each CA3 cell gets about 30 ca3i inputs x 16 Hz x 3 mV x 8 ms = 11.5 mV of mean
inhibition, rising to 19 mV at 27 Hz. Raising rest is therefore largely cancelled by the inhibition it recruits.

Likely run outcome (inferred):
- Test 7 itself probably passes on day 38: mean active about 6.5%, all rates in range.
- `d4_not_holding` is true, so `decision_pass` is false and the owner's stop applies.
- Cost of learning this: 6,542 simulated s / 1.7 to 2.1x = 3,100 to 3,850 s, about 1 hour of PC time.

## 6. The fix (owner decision, before any run)

There is no constant fix inside D4. A per-cell participation set point of 0.10 cannot be reached by most cells, at
+5 mV or at +10 mV. It is also not what real CA3 does. In one environment most CA3 cells are silent, and the per-neuron
set points in Hengen 2016 are each cell's own firing rate over the whole day, not a common spatial participation.
Sources to verify by paper-lookup before any new text: Thompson and Best 1989, J Neurosci (silent cells); Leutgeb et
al. 2004 and Alme et al. 2014 (sparse, room-specific CA3 maps). My design's forecast of "under 10% at a bound" was
wrong, and that is my error.

The owner chooses one, before the run:
- **(a) Run D4 unchanged,** declaring now in TUNING_LOG that the saturation flag is expected to trip (about 55%), that
  it is reported, and that the decision is test 7 alone. Predicted: test 7 passes narrowly on the mean (about 6.5%
  against a 5% floor) and would likely fail if read per cue. The rule then works only as a cap on hot cells plus a
  near-uniform +5 mV for the rest.
- **(b) Recommended:** stop here and give D4 back to me for a revision (D4b) of the homeostasis term: the measured
  quantity and set point, and the tonic CA3 interneuron drive that the diagnostics point to. Check it with the same
  2-day smoke and endpoint emulation before any 48-day run.

Whichever is chosen, it must be written into TUNING_LOG before the run starts.

## What the build did right

- The code matches every item of the design.
- The 40/12 return weight is exact.
- The build notes are honest, including the cell-count correction and the heredoc slip.
- The guard is off and restores state.
- The decision script keeps days 39 to 48 out of the decision and reads no recall.
- The 1 s window and silent-layer items, which frozen t7 omits, were added as checks rather than left out.
