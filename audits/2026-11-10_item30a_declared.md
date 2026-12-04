# Item 30a declared (log-only, PC, 0 EUR)

Declared 2026-11-10 02:05. The order is in OWNER_QUEUE (review 01:55): 30a now on the PC, and 30b after i27f and Item 29.

## Question
G2 compares two numbers: the median firing rate, across the places that are not the memory's own, of the memory's core cells in the recall probe; and the same median in the IL reference run. G2 fails when this ratio is above 1.25.

On K6:
- World 1170: danger fails on every seed (1.26, 1.89, 1.57, 1.40). Bite fails on one seed (s118, 1.32).
- World 1001: bite fails on s119 (1.36).

What separates a failing memory-seed from a passing one?

## Data (existing runs only)
- K6 on world 1001: Items 25/26 for seeds 115 to 120, with IL references in il_cloud (115 to 118) and i27/il (119, 120).
- K6 on world 1170: i27 w1170 for seeds 115 to 118, with IL references in w2_cloud.
- The same factors are computed on the IL reference runs, so each factor is read as K6 relative to IL, like G2 itself.

## Factors, per memory and seed
1. Core size (n_core), and the core's rate at its own place (core_P).
2. The memory's places: how many, and the main place's share of the memory's visits (from the world file).
3. Overlap of the core with the other test memory's core and with the other groups' cores (c*_core in keep.npz), counted in cells.
4. Cross-place weight: the summed CA3 recurrent weight (w_s3) from the core onto cells of the other groups' cores, as a share of the core's total output.
5. Who carries the off-place spikes, at the places where the core fires most: core cells that are shared with another memory's core, core cells that are not shared, and core cells first recruited on a later visit (visit_counts). Uses the per-cell probe rates where the logs have them; if a per-place, per-cell split is not in the logs, I will say so and use the nearest available measure.

## Readout
For each factor:
- the values for the failing memory-seeds (G2 > 1.25) and the passing ones;
- whether the factor separates them (every failing value above, or below, every passing value), or the count of exceptions.

## Predictions

| Prediction | P |
|---|---|
| One factor separates failing from passing with at most 1 exception | 0.45 |
| Core overlap with another memory's core is higher in the failing cases (K6 / IL) | 0.55 |
| At the worst off-places, over half of the core's off-place spikes come from cells shared with that place's memory | 0.50 |
| Core size relative to IL is larger in the failing cases | 0.40 |

No code in a0/ changes. The script lives in the session scratchpad; its output goes to audits/scores/2026-11-10/.
