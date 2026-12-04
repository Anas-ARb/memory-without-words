# Item 10: gate leak, how accurate must the top-down memory signal be? Declared before any run (2026-11-08)

**Why (review assistant, from Item 9):** the memory-level gate is what biology does with a top-down context signal (Onasch 2026: context disinhibits one branch, so only that memory's inputs can potentiate). So the oracle stands for a modelled top-down signal. What is unknown is how accurate that signal has to be.

## Flag

`--gate-leak eps` with `--memory-gate` (`a0/mg.py`, Python only, compiled kernel not edited).
- At each plateau window, an input the memory-level gate would block (pre cell not tagged for the post plateau's memory at this place) passes anyway with probability eps.
- The draw is per candidate synapse per gate call, from its own generator `default_rng([seed, 41])`. It is used only when eps > 0, so eps = 0 makes no draw and equals the oracle gate.
- **Only inputs that pass the other plasticity tests** (the Q6b near test, the cap) can be raised. So eps is the share of wrong-memory raises let through, among raises the gate would otherwise block.
- **Reference:** in the S12 logs the oracle allows 19% of all raises and blocks 81% (`audits/2026-11-07_local_rule_design.md`). So eps = 0.1 lets through about 8% of all raises as wrong-memory raises, against about 19% right ones.

## Arms and layout

- **Arm:** g66d50 (`--cf g66d50 --cap 12 --memory-gate`), TC s3, base i, cue30, world 1001, 5 days, exact stream (no live noise; noise seed 0 as D50), drive x 0.75 at scoring.
- **eps:** 0, 0.1, 0.25 and 0.5.
- **Wave 1:** 4 eps x seeds 115 to 118 = 16 jobs on one cpx62, 20 s stagger. Expected about 1.0 h (D50: 0.98 h for 16 jobs) x 0.2452 EUR/h = 0.25 EUR, plus boot.
- **Wave 2,** only for arms that pass on 115 to 118: the same arms on seeds 119 to 122, at most 3 x 4 = 12 jobs, about 0.25 EUR.
- **Near-line rule:** an arm within 2 SD of a line (recruited SD of one draw 0.021) gets 2 extra exact noise seeds (as D50X), at most 16 jobs, about 0.25 EUR.
- **Worst case:** about 0.8 EUR in total, under the 2 EUR cap per run.
- **PC alternative rejected:** 16 jobs, 3 at a time x 31 min = about 2.8 h, more than 15 min slower than the server including boot.

## Checks

- **eps = 0 must equal D50 arm a** (`results/d5012_cloud/full/d50`) on all 4 seeds: every keep and percell array, and the json items, with `a0/bitid_cmp.py`. The only expected difference is the parameter key gate_leak = 0 in the run json. Any other difference stops the item.
- **Reference cores** (from the schedule log) must be identical across eps, because set 2 is static. Then g1 quiet uses D50's g1 control jobs (`--ref-arm g66d50`). If the cores differ, g1 quiet is reported as not tested for that arm.
- **Smoke:** 1% smoke from a clean export (`a0/preflight_smoke.sh`) before the server launch.

## Lines (as MM / D50, `a0/mg12_eval.py`, SUF `_mm_lk<eps>`)

- **Strict:** recruited >= 0.5 and precision >= 0.9 at x 0.75, plus g1 quiet.
- **Adjusted:** the same lines with same-visit and own-other-place cores excused, plus G1, G2 (8 of 8) and G3 provisional, plus g1 quiet.
- **Pass** means the mean over 115 to 118 AND the mean over 119 to 122. Per-memory recruited is reported.
- **Answer to Item 10:** the largest eps that passes strict and adjusted. If none passes, the answer is "under 0.1" and the signal must be at least 90% accurate per raise.

## Predictions

| Prediction | P |
|---|---|
| eps = 0 bit-identical to D50 arm a (4 of 4 seeds) | 0.95 |
| Recruited rises with eps (more raises) on 115 to 118 | 0.80 |
| eps 0.1 passes strict on 115 to 118 | 0.20 |
| eps 0.1 passes adjusted on 115 to 118 | 0.40 |
| eps 0.25 passes strict | 0.05 |
| eps 0.5 passes adjusted | 0.10 |
| Largest passing eps (strict) is 0, so the signal must be at least 90% accurate | 0.75 |
| No runaway in any arm | 0.85 |

## Part (c), done before this declaration (log-only)

`a0/plat_timing.py` on the D50 logs, seeds 115 to 122: 64 memory pairs in windows with 2+ memories (median window 5.8 s).
- **Medians:** the median plateau onsets of the two memories differ by a median of 0.62 s (p10 0.11, p90 1.45, max 2.0 s).
- **Cell pairs:** cross-memory cell pairs are within 1 s of each other 30.0% of the time and within 5 s 95.1% of the time. Within-memory pairs show exactly the same, 30.0% and 95.1%.
- **So plateau timing carries no memory identity.** Onsets are spread at random over the window for every memory alike. A seconds-scale asymmetric kernel (Bittner-like) could not separate same-visit memories here.
