# Item 12 (a): how far apart in time are the plateaus of two memories in one visit? (2026-11-08)

Log-only, 0 EUR, no run. Source: the d36a schedule logs of the D50 reference arm (g66d50, memory gate, cap 12), seeds 115 to 122, `results/d5012_cloud/full/d50`. Tool: `a0/plat_timing.py` (output `results/evdg/plat_timing_d50.json`). The same result was first written in the "Part (c)" block of `audits/2026-11-08_gate_leak_declared.md`. This file is the stand-alone table the item asks for.

## Summary

- **Plateau timing carries no memory identity.** Within a visit, the plateau onsets of the two memories are spread at random over the whole encoding window, for both memories alike.
- **Cell pairs:** cross-memory cell pairs fall within 1 s of each other 30.03% of the time. Within-memory pairs: 30.04%. A uniform random onset over each window predicts 29.2%.
- **So a seconds-scale timing rule (Bittner-like asymmetric kernel) could not tell same-visit memories apart here.** Separation needs a signal other than timing, which is the role the top-down gate plays.

## Data

- **Windows:** 64 encoding windows with 2 or more memories (8 per seed x 8 seeds). Each holds exactly one memory pair, so there are 64 pairs.
- **Window length:** median 5.82 s.
- **Plateau cells per memory per window:** median 24.

## Table 1: distance between the two memories' median onsets (64 pairs)

| abs(median onset A - median onset B) | Pairs | Share |
|---|---|---|
| 0 to 0.25 s | 14 | 22% |
| 0.25 to 0.5 s | 12 | 19% |
| 0.5 to 1.0 s | 24 | 38% |
| 1.0 to 1.5 s | 8 | 13% |
| 1.5 to 2.0 s | 6 | 9% |
| **Median / p10 / p90 / max** | 0.62 / 0.11 / 1.45 / 2.0 s | |

- As a share of the window, the median gap is 0.091 and the p90 is 0.243.

## Table 2: cell-pair onset distances (mean over windows)

| Pair type | Within 1 s | Within 5 s |
|---|---|---|
| Cross-memory (64 pairs) | 0.3003 | 0.9508 |
| Within-memory (128 memory-windows) | 0.3004 | 0.9511 |
| Uniform random onsets, same windows (DERIVED: 1 - (1 - 1/W)^2, averaged over windows W) | 0.292 | |

## Caveat

The onsets are the scheduled plateau times of the model, drawn at random within the window. So this shows that the model's schedule gives no timing cue. It is not a statement about biology.
