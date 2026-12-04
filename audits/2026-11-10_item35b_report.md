# Item 35b report: place-gated CA1 probe on L1 (the first CA1 test)

2026-11-10 20:20. Wave i35 on neura-1, commit 87d0ad8. STATUS DONE, 11 of 11 jobs, 0 tracebacks, 0.29 EUR. Declared in audits/2026-11-10_item35_declared.md (35b section). Scores: audits/scores/2026-11-10/score35.json and score35_summary.json (scratchpad score35.py, sum35.py).

Recorder checks before launch: 1% flag on against off bit-identical, 33 of 33; CA1 non-zero under place input.

Design per memory, at the own place P with EC place input on:
- a0: no cue; a1: the 50% CA3 cue; a2: the full core;
- b0 and b: a wrong place Q, without and with the cue;
- c0 and c: P with CA3 -> CA1 cut, without and with the cue.

## Results

| | L1, all 18 pairs | L1 world 1001 (10) | L1 world 1170 (8) | g1 control (4) |
|---|---|---|---|---|
| r_own = corr(a1 - a0, a2 - a0) | 0.518 (SE 0.022) | 0.510 | 0.529 | **0.568** (SE 0.029) |
| r_other (the other memory's full-cue change) | 0.011 | 0.020 | -0.001 | 0.055 |
| r_own > r_other | **18 of 18** | 10 of 10 | 8 of 8 | 4 of 4 |
| r_lesion (CA3 -> CA1 cut) | 0.082 = **0.16 x r_own** | 0.18 x | 0.13 x | 0.13 x |
| CA3 recall of the same cue (a1) | 0.581 | 0.607 | 0.548 | **0.164** |
| CA1 spikes added by the cue, own place (a1 - a0) | +20.6 | +19.2 | +22.2 | +11.8 |
| CA1 spikes added by the cue, wrong place (b - b0) [MODEL-ASSUMPTION, measurement] | +19.1 | +21.8 | +15.6 | +3.5 |
| r_mis = corr(b - b0, a2 - a0) | 0.024 | 0.023 | 0.026 | 0.010 |

**Line 2 (stability):** CA1 day 5 / day 2 is 0.82 to 1.00, and CA1i 0.83 to 1.04, on all 9 L1 seeds. Day-5 rates are CA1 0.30 to 0.34 Hz and CA1i 7.9 to 9.8 Hz. **PASS.**

## Line 4: FAIL
- **r_own on L1 is not above g1** (0.518 against 0.568): **FAIL.**
- The lesion part **passes:** r_lesion is 0.16 x r_own.
- Specificity **passes:** 18 of 18.
- **Line 6 (world 1170) fails the same way:** r_own 0.529 is not above g1.

## Reading
- **CA1 does respond to a CA3 cue when EC carries the place input.**
  - The response is memory-specific: it is unrelated to the other memory's pattern (r_other about 0).
  - It is CA3-borne: it vanishes when CA3 -> CA1 is cut.
  - CA1 rates are stable.
- **The match score r_own cannot separate completion from the cue itself.**
  - The half cue A is part of the full core. The CA1 change from A therefore resembles the change from the full core because the same cued CA3 cells drive CA1 directly in both probes.
  - The g1 network shows it: it has no CA3 completion (recall 0.16) and still gets r_own 0.57.
  - So line 4 as scored tests "CA1 reads the cued CA3 cells", not "CA1 reads the completed pattern".
- **What completion does add on L1: more CA1 spikes**, at both places (+20.6 own, +19.1 wrong, against g1's +11.8 and +3.5). L1's CA3 recruits the uncued half (0.58 against 0.16), and that extra CA3 output reaches CA1. In this probe the CA1 gain is not place-selective. The wrong-place result is reported as a measurement only; there is no comparator claim.

## Proposal (needs review): Item 35c, a completion-specific CA1 score (about 0.3 EUR, same jobs)
- **Add one probe per memory: aB, the uncued half B cued alone at P.** Then r_B = corr(a1 - a0, aB - a0).
- The cue A never drives the B cells directly. CA1 under A can resemble CA1 under B only if CA3 recruited B from A, so r_B isolates completion.
- **Prediction:** r_B on L1 clearly above g1 (where B is not recruited).
- **Also add:** the g1 controls on all 9 seeds, so the g1 comparison has 18 pairs, not 4. With 9 L1 and 9 g1 jobs that is 18 jobs in 2 rounds:
  - fast: 2 x 52 + 25 = 129 min, about 0.53 EUR;
  - slow: about 0.99 EUR.
- No new code beyond one probe line in a0/ca1rec.py, behind the same flag.

## Brier

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| Flag off bit-identical and CA1 non-zero under (a) | 0.80 | 1 | 0.040 |
| r_own on L1 above g1 by > 2 SE | 0.60 | 0 | 0.360 |
| r_lesion <= 0.5 x r_own | 0.70 | 1 | 0.090 |
| r_own > r_other on >= 16 of 18 | 0.50 | 1 | 0.250 |
| The wrong-place cue adds fewer CA1 spikes than the own-place cue | 0.55 | 1 (19.1 < 20.6, a small margin) | 0.203 |
| Line 4 passes | 0.35 | 0 | 0.123 |

Mean 0.178.

## Cost
Up 1.17 h x 0.2452 EUR/h = 0.29 EUR (declared fast 0.31, IN). Day total 9.75 EUR.
