# Target cue test (2026-11-07): 30, 50 and 70% of a memory's own cells cued together, per-cell scores

Rank 1 of the working-examples note. PC, 0 EUR, 4 jobs, seed 115 only, exact stream, 5 lived days, about 1.6 h. Harness `a0/cue30.py`, version d616c87c. Each cell of the table below pools 2 memories (bite, danger) x 2 random cell subsets, 4 probes. Cue form: as the upper probe, every cued cell bursting at 0, 125 and 250 ms, onsets within 10 ms, place and event off.

**Result:** by the true per-cell measure, **CX ii recruits 47 to 58% of the uncued core at every cue size, but it also fires 63 to 186 non-core cells.** Kopsick's accuracy is above zero only at the 30% cue (+16%) and falls below zero at 50% and 70%. **TC i recruits only 5 to 8%.** Recruitment does not depend on cue size in the tested range.

**Correction:** the group-mean proxy I gave earlier (CX ii 69%, TC i 7 to 9%) is **withdrawn**. It assumed non-core cells stay silent, and they don't.

## Results

Ranges in brackets are across the 4 probes (2 memories, 2 subsets): **subset and memory spread, not noise spread**. One seed and one noise stream cannot give a noise range for these new measures. The only noise SD on file that applies is rise, 0.07 per memory (CX ii upper).

| Arm | Cue | Accuracy, % | Uncued core recruited | Non-core cells firing | Precision | Rise (SD 0.07) |
|---|---|---|---|---|---|---|
| **CX ii g66** | 30% | **+15.7** (8.1 to 23.2) | **0.47** (0.35 to 0.55) | 109 (68 to 140) | 0.63 (0.60 to 0.64) | 1.12 |
| | 50% | -7.9 (-11.2 to -5.9) | **0.47** (0.32 to 0.59) | 124 (63 to 186) | 0.65 (0.60 to 0.70) | 1.11 |
| | 70% | -49.2 (-61.4 to -32.9) | **0.58** (0.39 to 0.67) | 135 (82 to 185) | 0.66 (0.64 to 0.70) | 1.31 |
| CX ii g1 | 30 / 50 / 70% | +2.6 / -0.5 / -2.9 | 0.04 / 0.04 / 0.05 | 5 / 5 / 7 | 0.95 to 0.97 | 0.06 to 0.10 |
| **TC i g66** | 30 / 50 / 70% | +4.5 / +0.3 / +0.4 | 0.06 / 0.05 / 0.08 | 7 / 8 / 8 | 0.95 to 0.97 | 0.07 to 0.12 |
| TC i g1 | 30 / 50 / 70% | +0.1 / -0.1 / -0.5 | 0.00 | 0 to 1 | 1.00 | 0.00 to 0.01 |

**Definitions:** accuracy = 100 x (corr_out - corr_in) / (1 - corr_in), Kopsick 2024, on whole-read binarised activity, not his 10 ms bins. Recruited: share of uncued core cells firing above baseline. Non-core: cells of the other 7,600 or so that fired. Precision: core share of all active cells.

**Against the literature:** Kopsick holds substantial accuracy down to a 30% cue. Under his measure CX ii matches only at 30%. In this model accuracy turns negative at higher cues for an arithmetic reason as well as a real one: corr_in is already 0.70 to 0.83, so even a few non-core cells take corr_out below it.

## Reading

1. **CX ii does complete, in part.** About half of the missing cells come back, against 0.04 in g1 with the same wiring and cells. That is a learned effect, at about 12 x g1.
2. **The false recruitment is the problem.** About a third of active cells are not in the memory (precision 0.63 to 0.66). These non-core cells are firing at about 30 x below the core's rate of recruitment, so it is not a global ignition (63 to 186 of about 7,600, about 2%), but it is what pulls accuracy down. It is the same fault as the G1 and G2 leak.
3. **Cue size barely matters** between 30% and 70%. Recruitment stays near 0.5 and the rise near 1.1. The memory responds to being pushed, more than it converges on the pattern. A true attractor would recruit more with more cue. Only one seed, so this needs confirming.
4. **TC i keeps precision (0.95 to 0.97) but barely recruits** (0.05 to 0.08). This is the same trade-off, now in per-cell terms.
5. **A clean completion would need both** high recruitment and high precision. No tested state has both.

## What this means for the next step

Rank 3 stands: stronger, repeated within-memory potentiation, with the capture rule keeping the rest quiet, which is the setting where the working examples differ most from us (22 to 70 x against our 4 x). The target measure is now clear: **recruited at least 0.5 with precision at least 0.9 at a 50% cue.** That is my suggestion for a pass line, not a declared gate.

## Limits

One seed and one noise stream, so no noise range for recruited, false cells, precision or accuracy. To get one by the near-line rule: 2 extra noise seeds per arm on 4 seeds, 16 jobs per arm, about 1 h, about 0.26 EUR on one cpx62.
