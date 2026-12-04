# Why danger fails G2, and the burst gate on paper (2026-11-07)

0 EUR, saved files only, no run, no model change. `a0/g2_split.py`, `results/g2_split.json`. Predictions were committed before the analysis.

## Summary

- **Danger's off-place excess sits in core cells that also belong to danger's cores at its other places:** 65% of the excess, from 29% of the core. Per cell those fire 3.95 Hz more on day 5 than day 1, against 1.21 Hz for bite's same group. Bridges to other memories are not the cause: 18% of danger's excess, and bite's bridges rise more per cell than danger's.
- **That group is what cap 12 grows:** danger's same-memory cells rise from 2.27 to 3.95 Hz excess per cell going from cap 8 to cap 12 (+74%); bite's barely move (1.12 to 1.21).
- **Cannot be separated with two memories:** danger is one memory with a larger core (339 against 225 cells), more places (4 against 3), more cells shared between its own cores, and a different event. Any of these, or the memory itself, could be the cause.
- **Burst gate, on paper:** worse than the member gate at cap 12 on both lines. Estimated at x 0.75: recruited 0.37, strict precision 0.77, against 0.537 and 0.832 measured with the member gate. A burst threshold alone is not enough.

## 1. What G2 measures, and the proxy

G2 is the median over non-memory places of the core's mean spikes in the PC1 probe, against IL. It does not depend on the probe-time drive, so x 1.0 and x 0.75 share one G2. PC1 kept no per-cell counts and IL has no keep files, so the per-cell split uses a proxy: each core cell's spike rate in real visits to non-memory places, day 5 against day 1 of the same run.

The proxy keeps the order: day 5 / day 1 for the core is 2.07 to 3.35 for danger and 2.00 to 2.28 for bite, so danger is higher in all 4 seeds. It is not the G2 number itself: G2 compares with IL, the proxy with day 1.

## 2. Split, cap 12 with the member gate, 4 seeds pooled

Excess = day-5 minus day-1 off-place rate, Hz per cell.

| Group of core cells | Bite: share of core | Bite: share of excess | Bite: excess per cell | Danger: share of core | Danger: share of excess | Danger: excess per cell |
|---|---|---|---|---|---|---|
| In another memory's core and the same memory elsewhere | 1.8% | 8% | 4.57 | 3.2% | 9% | 4.62 |
| Bridge: another memory's core only | 8.4% | 31% | 3.69 | 6.9% | 10% | 2.42 |
| **Same memory at another place only** | **18.7%** | **23%** | **1.21** | **29.0%** | **65%** | **3.95** |
| No other core | 71.2% | 39% | 0.54 | 60.8% | 17% | 0.50 |
| **All, per core cell** | | | **1.00** | | | **1.77** |

Same group at cap 8 (gate on, G2 passes for both): bite 1.12, danger 2.27 Hz per cell. From cap 8 to 12, danger's same-memory group gains 1.69 Hz per cell and bite's gains 0.09.

Danger has 4 memory places (1, 10, 12, 23), bite 3 (4, 6, 11). Danger's cores elsewhere are 61 to 79 cells; bite's are 59 and 69. Seed 115: danger@1 shares 47 cells with danger@23 and with danger@10.

**MINE, UNTESTED:** a cap-12 rule strengthens within-memory links across all of danger's places, so the cells shared between danger's cores become a well-connected block that fires wherever any of them is driven. A memory with more places and more shared cells builds a larger block. Not tested: which inputs drive those cells at non-memory places.

## 3. What the data cannot separate

With two memories, these all line up and cannot be told apart: core size (339 against 225), number of memory places (4 against 3), share of the core shared with its own other cores (32% against 21%), the memory itself (its event drive, its places). A test needs more memories, or one memory with its places changed. Not run.

## 4. Burst gate, on paper

**Rule:** a plateau raises an active input only if the presynaptic cell's near-plateau trace peak is at least T, in place of the member test. Local: what the synapse could sense through glutamate summation, NMDA receptors and presynaptic calcium (neuro-auditor, from memory, no sources checked). MODEL-ASSUMPTION.

**What S1 gives (cap 8, no gate):** members fire harder, AUC 0.828 and 0.835. Share kept at T = 1.0: members 74%, non-members 24%. At T = 1.5: 57 to 58% and 8%.

**Estimate at cap 12 (DERIVED, rough):** there are no ungated cap-12 logs, so I scaled the member-gate real values at cap 12 by the burst-to-member ratios of the cap 8 estimates (2 seeds each).

| | Recruited ratio | False ratio |
|---|---|---|
| T = 1.0, from cap 8 estimates | (0.383 + 0.356) / (0.403 + 0.414) = 0.90 | (76.1 + 67.8) / (30.0 + 31.0) = 2.36 |
| T = 1.5 | (0.294 + 0.273) / 0.817 = 0.69 | (37.2 + 33.6) / 61.0 = 1.16 |

Inside cells = allowed x 9; recruited cells scale with recruited.

| Cap 12, 50% cue | Recruited (>= 0.5) | False | Strict precision (>= 0.9) |
|---|---|---|---|
| Member gate, x 0.75, measured | 0.537 | 50 | 0.832 |
| Burst T = 1.0, x 0.75, estimate | 0.49 | 118 | 0.64 |
| Burst T = 1.5, x 0.75, estimate | 0.37 | 58 | 0.77 |
| Member gate, x 1.0, measured | 0.376 | 28 | 0.890 |
| Burst T = 1.0, x 1.0, estimate | 0.34 | 67 | 0.74 |
| Burst T = 1.5, x 1.0, estimate | 0.26 | 33 | 0.85 |

Adjusted precision under a burst gate cannot be estimated from these numbers, since it needs per-cell membership of the new false cells.

**What it means:** a burst threshold loses members (42% at T = 1.5) and keeps some non-members (8%), so it sits below the member gate everywhere. Members fire harder probably because they had plateaus in that visit; excitability that carries membership across visits (neuro-auditor's stand-in) is not in the model.

**If approved, the next step:** one read-only job with no gate at cap 12 on the PC (31 min, 0 EUR) for a proper estimate before any wave.

## Predictions

| Prediction | P | Outcome |
|---|---|---|
| Proxy shows danger above bite | 0.7 | **MATCHED**, 4 of 4 seeds |
| More than half of danger's excess in cells also in another memory's core | 0.5 | did not happen: 18%; 65% is in the same memory's other cores |
| Danger's per-cell excess larger than bite's within the same group | 0.6 | only in one group: same memory elsewhere 3.95 vs 1.21; bridge 2.42 vs 3.69; others equal |
| Burst gate at cap 12 below the member gate on both lines | 0.8 | **MATCHED** on paper |
