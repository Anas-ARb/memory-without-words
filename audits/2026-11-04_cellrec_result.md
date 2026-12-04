# CELLREC result (2026-11-04): are the never-potentiated own-core pairs the cells silent under the partial cue?

One seed (115), CX base ii g66, rerun on the PC with per-cell recording (`a0/cellrec.py`; commit d84e135). 1 h 50 min, 0 EUR, rc 0, no traceback. Analysis: `a0/cellrec_analysis.py` -> `results/cellrec_analysis.json`.

## Identity with the server run

- Against the server's CX ii g66 seed 115: every spike rate, every PC1 row and every CX mark are identical.
- One value differs: the day-5 minimum plastic weight, in its last digits (0.013758400485253564 against 0.013758400485254008, about 4e-16). This is a floating-point difference between the machines in one weight, with no effect on any spike.
- CELLREC itself was shown transparent on one machine (1% smoke and 800-cell check).

## 1. Why a pair stays unpotentiated: confirmed

Presynaptic spikes within 2 s of the post cell's plateau (maximum over its plateaus):

| | Marked pairs (p10 / p50 / p90) | Unmarked pairs (p10 / p50 / p90) |
|---|---|---|
| Bite | 10 / 64 / 163 | 0 / 0 / 3 |
| Danger | 13 / 65 / 153 | 0 / 0 / 3 |

- An unmarked pair is one whose presynaptic cell was essentially silent in the 2 s around the post cell's plateau. This is the activity threshold (ET at least 0.25, about 3 Hz sustained), not plateau timing.
- Share unmarked: bite 25%, danger 22% (same as the 8-memory analysis).

## 2. Are they the cells silent under the partial cue? Partly

Core cells silent (0 spikes in the read) under the 50% cue: bite 36 of 219, danger 46 of 358.

| | Bite: silent / responding | Danger: silent / responding |
|---|---|---|
| Unmarked share of incoming own-core synapses | 0.35 / 0.23 | 0.40 / 0.19 |
| Unmarked share of outgoing own-core synapses | 0.42 / 0.22 | 0.36 / 0.20 |
| Spearman: spikes at 50% cue vs marked incoming share | 0.29 | 0.52 |
| Spearman: spikes at full cue vs marked incoming share | 0.52 | 0.57 |

**Reading:**
- Silent cells carry about 1.5 to 2 times more never-potentiated pairs, both in and out, so the pairs and the silent cells overlap.
- But even silent cells have 60 to 65% of their own-core inputs potentiated, and the correlation is moderate (0.29 to 0.57). The missing pairs are part of the reason a cell stays silent, not the whole of it.
- The link holds under the full cue too (0.52 to 0.57). These are cells that are weakly place-driven in general: weak at the place during learning (so their pairs were not potentiated), and weak at the place now.
- **Danger:** the core fires as much under the 50% cue as under the full cue (2.73 against 2.66 spikes per cell). This matches the earlier finding that core retention equals non-core retention. The partial cue removes EC input, and the recurrent drive in base ii replaces it unselectively.

## Bearing on TC and the dendritic step

- Raising potentiation coverage (more of the core's pairs above threshold) would help the weakly driven core cells most. Lowering the activity threshold would also potentiate non-core inputs (specificity risk).
- That the core's response does not depend on the cue fraction in base ii (danger) agrees with the off-place firing in (c). It is recurrent self-excitation, not completion from the cue.
