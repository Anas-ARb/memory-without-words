# Item 36b report: CA1 learns, but not which memory belongs where

2026-11-11 01:40. Wave i36b on neura-1, commit d856094. STATUS DONE: gate PASS, then 18 of 18 jobs, 0 tracebacks. Declared in audits/2026-11-10_item36b_declared.md.

Scores:
- audits/scores/2026-11-10/score36b.json and score36b_summary.json (scratchpad score35.py, sum36b.py);
- audits/scores/2026-11-10/extra36b.json (scratchpad extra36b.py: W summaries, CA1/CA1i day 5 / day 2, CA3 against 35c).

Cost: up 1794348534 - 1794340451 = 8083 s = 2.25 h x 0.2452 = **0.55 EUR** (declared fast 0.67: IN; cap 2: IN). Day total 10.26 + 0.55 = 10.81 EUR.

## Gate (1-day L1, seed 119)
- 71 plateaus, 2189 potentiated set-6 synapses.
- Median potentiated W **1.457** (line 1.2 to 2.5: IN); max 2.15.
- CA1 probe spikes 31 to 60 (non-zero: IN).

## Learning after 5 days (mean of 9 jobs per arm; set 6 = 320,326 CA3 -> CA1 synapses)

| | L1 | g1 |
|---|---|---|
| Plateaus per job | 483 | 483 (same draws: same seed, same gate) |
| Synapses potentiated (W > 1.01 x w0) | 10,345 = 3.2% | 12,943 = 4.0% |
| Median potentiated W | 1.61 | 1.48 |
| W p99 / max | 1.76 / 2.18 | 1.71 / 2.18 |

Every job stayed inside the [0, 2.5 x w0] bound.

## Pass lines (18 memory pairs per arm; 9 seeds, both worlds)

| | L1 | g1 | Line |
|---|---|---|---|
| r_B | **0.466** (SE 0.028) | **0.522** (SE 0.026) | L1 above g1 by > 2 SE: **FAIL** (difference -0.056, SE 0.038) |
| r_B with CA3 -> CA1 cut | 0.067 = 0.14 x r_B | -0.033 | <= 0.5 x: **PASS** |
| r_B_other | 0.009; r_B > r_B_other on 18 of 18 | -0.013; 18 of 18 | specific to the memory: PASS |
| r_B_Q (uncued half at the wrong place Q) | **0.512**; lower than r_B on 8 of 18 pairs | 0.527; 9 of 18 | wrong place lower: **FAIL** |
| CA1 day 5 / day 2 | **1.258** (max 1.61; 3 of 9 jobs above 1.25) | 0.977 (max 1.06) | <= 1.25: **FAIL** on L1 (mean just over the line) |
| CA1i day 5 / day 2 | 1.043 (max 1.13) | 0.934 | <= 1.25: PASS |
| CA1 rate on day 5 | 0.464 Hz | 0.369 Hz | target 0.55 Hz: closer than 35c (0.32), still under |
| CA1 spikes added by A: own place / wrong place [measurement] | +22.6 / **+30.6** | +17.7 / +6.1 | |

By world (line 6):
- **World 1001:** L1 0.471 against g1 0.562 (-0.091, SE 0.050).
- **World 1170:** L1 0.460 against g1 0.472 (-0.012, SE 0.057).
- Line 6 fails as well.

Line 5: g1 r_B 0.522 against 0.516 in 35c (+0.006): no rise from learning (PASS).

**Line 4: FAIL.** 3 of 4 pass parts fail: above g1, wrong place lower, and CA1 stable.

## CA3 against 35c (same 9 L1 seeds, x 0.75)
- **Recruited:** 0.540 against 0.532 (paired difference +0.009, SD 0.046, SE 0.015).
- **Strict:** 0.931 against 0.932.
- **Means:** unchanged within noise.
- **Per seed: not identical.** Recruited moves by up to 0.09 (w1170 seed 116: 0.495 against 0.404; w1001 seed 125: 0.623 against 0.535). So the set-6 update does reach CA3 recall through some later path. Not traced yet [open].

## Reading
- **The learning ran and was the planned size.**
  - About 3% of set-6 synapses were potentiated to a median of 1.5 to 1.6 x.
  - L1's CA1 rate rose 0.32 to 0.46 Hz, toward the 0.55 target. g1's did not (0.37), even though g1 had the same plateaus and potentiated more synapses.
  - So the rise comes from the memory cores firing onto the cells that learned them.
- **What CA1 learned is "the memory's CA3 cells are active", not "this half belongs at this place".**
  - The A cue now adds more CA1 spikes at the wrong place (+30.6) than at the own place (+22.6).
  - r_B at the wrong place (0.512) is no lower than at the own place (0.466).
  - r_B on L1 is still not above the network without completion (g1), and it moved slightly down from 35c (0.485).
- **Possible causes, recorded as hypotheses only (rule: research before fixing):**
  - The plateau gate picks the top 20% of CA1 cells by EC drive at a place. Every memory and group at that place binds onto the same cells.
  - ET counts every CA3 spike in the window, not just the memory core's.
  - Potentiation only, with no depression of inactive inputs, so CA1 cells gain a general drive from the cores.
- **CA1 stability:** L1 rises 26% from day 2 to day 5, against a <= 25% line. CA1i holds. This is a slow climb from learning, not a runaway (W is bounded; max 2.18 of 2.5).

## Predictions (Brier)

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| The dW check passes on the gate | 0.55 | 1 (1.457) | 0.2025 |
| r_B on L1 above g1 by > 2 SE | 0.45 | 0 | 0.2025 |
| r_B at the wrong place lower than at the own place | 0.60 | 0 | 0.3600 |
| CA1 stays stable (day 5 / day 2 <= 1.25) | 0.70 | 0 (1.258) | 0.4900 |
| CA3 results unchanged | 0.95 | 1 (means; per-seed not identical, see above) | 0.0025 |

Mean Brier = (0.2025 + 0.2025 + 0.36 + 0.49 + 0.0025) / 5 = 1.2575 / 5 = **0.252**.

## For the reviewer (no run started)
The CA1 line-4 test fails. CA1 learning, as built (set 6), makes CA1 respond to the memory cores, but not to the right place or the right half. Options:
- **(a) Research first:** a literature and working-examples search (rule: at least 3 examples, settings in a table) on how CA3 -> CA1 plasticity becomes place- and memory-specific. Covers depression or heterosynaptic normalisation, a plateau gate per memory rather than per place, and ET from the core only. 0 EUR, Sonnet agents. **Recommended.**
- **(b) Stop the CA1 branch** with line 4 recorded as a documented limit, as was done for CA3 lines 7 to 9.
- Also open: why CA3 recruited moves per seed when only set 6 changes (log-only trace, 0 EUR).

Item 36b: DONE (FAIL on line 4). NEEDS-OWNER/reviewer choice for the next step.
