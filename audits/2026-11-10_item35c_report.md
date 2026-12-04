# Item 35c report: CA1 does not carry completion without learning

2026-11-10 22:45. Wave i35c on neura-1, commit 9ad66eb. STATUS DONE, 18 of 18 jobs, 0 tracebacks. Declared in audits/2026-11-10_item35c_declared.md. Scores: audits/scores/2026-11-10/score35c.json and score35c_summary.json (scratchpad score35.py, sum35c.py).

Checks before launch: 1% flag on against off bit-identical, 33 of 33; full-scale 1-day check with aB recorded.

Design per memory, at the own place P with EC place input on:
- a0: no cue; a1: the 50% cue A; aB: the uncued half B alone; c0 and c: as a0 and a1 with CA3 -> CA1 cut.
- r_B = corr(a1 - a0, aB - a0). A never drives B's CA3 cells directly, so this was meant to isolate completion.

## Results (18 memory pairs per arm; 9 seeds, both worlds)

| | L1 | g1 (no completion) | Line |
|---|---|---|---|
| CA3 recall of the uncued half under A | **0.581** | **0.190** | |
| r_B | **0.485** (SE 0.022) | **0.516** (SE 0.017) | L1 above g1 by > 2 SE: **FAIL** (difference -0.031, SE 0.028) |
| r_B with CA3 -> CA1 cut | 0.112 = 0.23 x r_B | 0.003 | <= 0.5 x: PASS |
| r_B_other (the other memory, measured at its own place) | 0.024; r_B > r_B_other on 18 of 18 | 0.017; 18 of 18 | PASS (but see the reading) |
| g1 quiet (r_B not above 0 by > 2 SE) | | 0.516: **not quiet** | line 5: FAIL |
| CA1 spikes added by A: own place / wrong place [measurement] | +20.6 / +19.1 | +8.1 / +4.3 | |

By world:
- **World 1001:** L1 0.482 against g1 0.516.
- **World 1170:** L1 0.489 against g1 0.515.
- Line 6 fails the same way.

**Line 4 (revised): FAIL.** Per the review's rule: **CA1 does not carry completion without learning; this branch stops, with no extra waves.**

## Reading
- **The network without completion (g1) gets the same r_B as L1** (0.52 against 0.49), even though its CA3 recruits only 0.19 of B against L1's 0.58.
- **So the CA1 response to an extra CA3 input is set by the CA1 cells the EC place input brings near threshold, not by which CA3 cells fire.**
  - Any added CA3 drive at place P (A, B or the full core) tips the same place-primed CA1 cells.
  - So the CA1 change patterns correlate whatever the CA3 source.
  - The CA3 -> CA1 cut removes the change because it removes the extra drive, not a specific pattern.
- **This also re-reads 35b's "specificity":**
  - r_other and r_B_other are about 0 because the other memory's pattern was measured at its own place.
  - The specificity is place-specificity of the EC input, not memory-specificity carried from CA3.
- **What does differ:** L1 adds more CA1 spikes than g1 (+20.6 against +8.1 at the own place), because its CA3 output is larger, completion included. So **CA1 receives the completed CA3 activity as an amount, not as a pattern.**
- **Mechanism, as a model statement:** the CA3 -> CA1 projection is fixed and random (p 0.10, no learning), and CA1 firing is dominated by the EC place drive. Without learning on CA3 -> CA1, nothing makes a given CA3 memory pattern map onto a given CA1 pattern.

## Next (per the review)
- **The next branch is CA1 learning:** BTSP on CA3 -> CA1, Bittner/Milstein facts F0037 to F0601 and F1118, as in the earlier a0/ca1btsp.py, which ran on CA1r only.
- **A design note comes first, at 0 EUR.** It must say how a CA3 memory pattern would come to drive a specific CA1 pattern (plateau-gated potentiation of the active CA3 inputs at the memory's place). This 35c test, r_B against g1, is reused as its first readout.
- The CA1 recorder (a0/ca1rec.py) and the scorers are ready for that test.

## Brier

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| 1% bit identity and a non-zero aB | 0.85 | 1 | 0.023 |
| Mean r_B on L1 above g1 by > 2 SE | 0.55 | 0 | 0.303 |
| r_B_lesion <= 0.5 x r_B | 0.70 | 1 | 0.090 |
| r_B > r_B_other on >= 16 of 18 | 0.45 | 1 | 0.303 |
| g1 r_B not above 0 by > 2 SE | 0.60 | 0 | 0.360 |
| Line 4 passes | 0.30 | 0 | 0.090 |

Mean 0.195.

## Cost
In the WAVE END line in AGENT_LOG. The fast estimate was 0.53 EUR.
