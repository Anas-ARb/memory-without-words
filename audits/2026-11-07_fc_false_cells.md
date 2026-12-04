# FC: who the false cells are (cap 8, seed 115, 50% cue) (2026-11-07)

R34 arm a, and its g1 partner, rerun on the PC with a read-only hook (`a0/fcheck.py`). 2 jobs, not the 1 approved, because R34's g1 job kept no per-cell data. Numbers: `results/fcheck/evaluate_fc.json`, `post_fc.json`. Literature in `audits/2026-11-07_false_recruitment_literature.md`.

**One-seed caveat:** 1 seed, 2 memories, 2 cell subsets each, live noise. Noise SD of false cells is 11.8 per memory (measured at cap 16), and across R34's 4 seeds this arm's mean false cells ran 127.5 to 159. Differences of direction and class are readable; small differences are not. This is a direction, never a result.

**Identity check: PASS.** 48 of 48 cue30 rows equal R34 in both jobs, so the Windows PC replayed the Linux server's job bit for bit, and these are the R34 cells.

## Verdict by the rule fixed before the run

Taking the threshold on dose (or on weighted input) that lets through 50% of the uncued core, non-core cells at or over it are 126, 108, 164, 131 across the 4 cues (better of the two), mean 132 against 23 allowed: **5.7 x OUT.** So **the pattern from the cued cells cannot meet the target by itself. The fix must be on which synapses are strong.** A threshold or inhibition change alone will not do it, which also explains R34.

## 1. Measures (g66, x 0.75; mean of 4 cue medians)

AUC 0.5 means no separation. AUC false vs true is P(false cell > true fired cell).

| Measure | True fired | True silent | False | Silent non-core | AUC false vs silent | AUC false vs true |
|---|---|---|---|---|---|---|
| Cells per cue | 73 | 72 | 159 | 7,553 | | |
| Dose: strengthened inputs from cued | 6.75 | 1.9 | 4.5 | 0 | 0.995 | 0.325 |
| Weighted input from cued | 96 | 43 | 78 | 24 | 0.993 | 0.321 |
| Synapses from cued, any weight | 9.0 | 7.3 | 9.5 | 8.0 | 0.656 | 0.533 |
| Excitation received in the read | 962 | 449 | 868 | 268 | 0.999 | 0.408 |
| Strengthened inputs from anywhere | 24.9 | 10.0 | 28.8 | 0 | 0.974 | 0.605 |
| Set-3 in-degree | 458 | 455 | 459 | 456 | 0.541 | 0.506 |
| Set-4 weight, share of start | 0.70 | 0.85 | 0.70 | 1.00 | 0.023 | 0.466 |
| Inhibition received in the read | 1,288 | 1,612 | 1,310 | 1,905 | 0.040 | 0.476 |
| EC drive at the memory's place | 3,104 | 2,926 | 2,115 | 2,023 | 0.566 | **0.216** |
| EC drive, cell's best place | 3,589 | 3,333 | 3,638 | 3,067 | 0.782 | 0.502 |
| Lifetime rate, Hz | 2.49 | 1.25 | 1.47 | 0.21 | 0.932 | 0.308 |
| v_rest, mV | -65 | -65 | -65 | -65 | 0.5 | 0.5 |
| Theta (set point offset), mV | 0 | 0 | 0 | 0 | 0.5 | 0.5 |
| Spikes with no cue | 0 | 0 | 0 | 0 | 0.5 | 0.5 |

Reading:
- **False cells are not noise.** 0 of 636 fire with no cue, and 636 of 636 fire above that baseline.
- **Intrinsics do nothing.** v_rest and theta are the same for every cell. The literature audit's "excitability homeostasis" for our row does not apply to these runs: theta is 0 throughout.
- **False cells look like true cells on every input measure:** similar dose, weighted input and excitation (AUC 0.32 to 0.41), and much stronger than silent non-core cells (0.99 and up).
- **Set 4 gives no help.** The IL rule cut inhibition onto false cells exactly as much as onto true fired cells (0.70 of start, AUC 0.47). Every plateau cell is disinhibited alike.
- **Place is the one strong separator:** EC drive at this place is 3,104 on true cells, 2,115 on false (AUC 0.216), but the probe has place off, so it plays no part here.
- **Silent true cells are under-learned:** 10 strengthened inputs against 25, set 4 at 0.85 against 0.70. Misses and false cells are separate problems.

## 2. Which memory or place each false cell belongs to

**Every false cell, 636 of 636 over the 4 cues, is a core cell of another memory or place. None is a non-memory cell.** Cells in no core: 0 false of about 6,875 per cue. Union of all cores: about 1,125 cells, 14% of CA3, DERIVED: (636 + 2,710) / 4 = 836 non-core plus mean core 281 = 1,117 to 1,125 by memory.

| False-cell class, x 0.75, 4 cues | False | In class | Fires |
|---|---|---|---|
| Same memory, other place | 136 | 294 | 46% |
| Other memory, same place | 153 | 242 | 63% |
| Other memory, other place | 347 | 2,810 | 12% |
| In an ensemble, no core | 0 | 10,764 | 0% |
| No memory | 0 | 16,736 | 0% |

"In class" is summed over 4 cues, so a cell counts up to 4 times.

Post hoc (not in the fixed rule): "together" below means the same memory at another place, or another memory in one visit with the cued memory in world 1001.

| Cue | False | From together cores | Fires | From other cores | Fires |
|---|---|---|---|---|---|
| Bite, rep 0 and 1 | 105, 91 | 26, 22 of 102 | 24% | 79, 69 of 804 | 9% |
| Danger, rep 0 and 1 | 231, 209 | 138, 133 of 178 | 76% | 93, 76 of 589 | 14% |

Largest contributors: danger cue: sale@1 60 of 88 (same place), danger@23 32 of 32, sale@23 26 of 26, danger@10 20 of 20. Bite cue: danger@1 34 of 346, danger@23 21 of 76, danger@10 18 of 67, meal@0 11 of 69. Some of what we count as false under danger is the model recalling what actually happened with danger, which is a real association, not an error. The precision line counts it as false all the same. That is a decision for the owner, not a finding, and it covers about 60% of danger's false cells and about 25% of bite's.

**Bridge cells:** 40% of cued cells also sit in another core: 43 and 39 of 110 for bite, 78 and 68 of 179 for danger. Cores of one memory share many cells: danger@1 shares 47 cells with danger@23 and with danger@10. UNTESTED: whether the strong inputs onto false cells come from these bridge cells. The run did not save the per-synapse origin.

## 3. g1, same seed

| x 0.75 | True fired | False | No cue | No memory |
|---|---|---|---|---|
| g66, per cue | 36, 43, 102, 110 | 105, 91, 231, 209 | 0 | 0 |
| g1, per cue | 2, 4, 10, 8 | 13, 8, 25, 12 | 0 | 0 |

- **g1 false cells are the same cells:** 53 of 58 (91%) are also false at g66 on the same cue. So they are the same class, on the same structural route, only fewer.
- g1 false cells: dose 4.5, same as g66 (4.5). Set 4 at 0.77 of start (g66 0.70). Strengthened inputs 34 (g66 29). 58 of 58 in a core. So the false route exists at g1 too, where the test memory itself barely formed.
- Classes are even at g1: 19, 19, 20.

## 4. Could place have closed the gap? (post hoc)

Combining dose and EC drive at this place with the best of 5 weightings (0.5 / 0.5), non-core cells over the 50% threshold are 32, 24, 81, 71, mean 52, against 126, 108, 198, 145 by dose alone. Allowed per memory: bite (110 + 55) x 0.111 = 18, danger (179 + 90) x 0.111 = 30. **Still OUT:** bite 28 is 1.6 x, danger 76 is 2.5 x. This is fitted on the same cells, so it is optimistic, and it is a ranking on first-order inputs, not a network run.

## 5. Limits

- The threshold test uses direct inputs from the cued cells only. Recurrent spread is in "excitation received", which also separates poorly (AUC 0.41), but that measure partly reflects firing itself.
- `core` is defined with g66 gains in both runs. At g1 the "true" test core barely formed, so g1 true counts are small.
- Bite and danger differ about 2.3 x in false cells. Two memories cannot show what sets that.
- PC job took 1,963 s (33 min), over my 25 min estimate.

## 6. With the literature

**Correction (Opus check, `audits/2026-11-07_tiny_models_check.md`):** the "tiny zero" claims below are overstated. No model shows a counted zero false cells under a partial cue with shared cells. Bush patterns are disjoint, and its zero-background test measures spike order, not false cells. De Almeida ran the criterion on the complete pattern. So the link drawn below to which synapses are strong rests on our own check, not on these models.

Sonnet agent's audit: 0 published models give a false-cell count under a partial cue at 1,000 cells or more. 3 give a false-firing criterion, all tiny and all "zero" (Bush 2010, 100 cells; de Almeida 2007, 30; Aguiar 2006, 200). 5 give only an indirect measure. Fewer than 3 are comparable with our 140, so the owner's bar of 3 working examples is **not met** in that form. I did not independently check its citations.

What fits this check (MINE): Bush and de Almeida keep false cells quiet with near-zero weights outside the pattern, which is the same axis as the verdict above: which synapses are strong. Their memories do not share cells the way ours do. Inhibition-based routes (Andreakos, Mishra, Guzman) move a threshold, the axis R34 and section 1 show does not separate these cells. Kamijo 2026 (preprint) recall collapses at active fraction 0.11; our union of cores is 0.14, but that is a different measure, so this is only a pointer.

## 7. Open before any design

1. Origin of the strong inputs onto false cells: from bridge cells, or from cells merely active near another memory's plateau. Needs per-synapse data: 1 job on the PC, 33 min, 0 EUR, read-only.
2. Does a real association count as false? Owner's decision; it changes the line for danger by far.

No model change was made.
