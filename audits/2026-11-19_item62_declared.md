# Item 62 (reviewer APPROVED 19 Nov ~01:30; PC only, 0 EUR, saved round-1 and round-2 outputs only, no new run): where the wrong-place excess sits. Declared before any Item 62 number is computed

Written 2026-11-19 01:1x PC clock. Data: results/pcl_61_pc (round 1: L1, se, se + hb; round 2: sd50, ii6.25; w1170 s117, `--probecells`). Scoring waits for round 2 to finish.

## Definitions (fixed now)
- Core of an arm = that run's own pc1 core (as G2 uses). Seed cells at Q = core cells with rate >= 1 Hz in the L1 run's real visits to Q (Item 49 / Item 61). Counts = spikes in the 300 ms read of the pc1 f = 0 probe at Q (`pc1.probecells`).
- **Own baseline count** (needed for b and c; Item 62's "exactly as in Curve A"): Curve A's baseline is the cue30 no-cue read of every CA3 cell (place off, events off, same 300 ms read; a0/cue30.py, `BS.probe`), one per CA3 -> CA3i drive level. The pc1 probe runs the trained network at normal drive, so the baseline used is the one at **drive 1.0** (the saved `c{i}_base` of any drive-1.0 cue trial; checked identical across those trials before use). [Choice declared now; Curve A itself stays at drive 0.75 as in Item 61.]

## a. Step 3a: seed vs rest-of-core split of the excess
- For each arm (se, se + hb, sd50, ii6.25; L1 is the reference) and each (memory, wrong Q): cells = arm core intersect L1 core (the only cells with both counts); coverage = |intersection| / |arm core|, reported. Excess E_Q = sum over those cells of (arm count - L1 count). Seed share at Q = seed-cell part / E_Q, for Q with E_Q > 0 (others reported as n/a). Reported per arm, danger and bite separately: median and range over Q, and the pooled share (sum of seed parts / sum of E_Q over Q with E_Q > 0).

## b. Curve B-matched
- Curve B with y = share of non-seed core cells whose count at Q exceeds their own baseline count (drive 1.0); x unchanged (Q seed cells firing / core). Curve A, its fit and its 90% bootstrap band exactly as in a0/score61.py (drive 0.75 cue trials, 1000 resamples, seed 61).
- **Line (Item 62 text): SHARED if >= 50% of B points fall inside A's 90% band in >= 3 of 4 failing arms, else DIFFER.** Failing arms: se, se + hb, sd50, ii6.25 (danger G2 above 1.25 in their saved runs). B points of both memories count. Stated before scoring: Item 61 gave 0 of 2 with the stricter y.

## c. Sub-threshold rise
- For each arm and memory, per non-seed core cell r: rise at Q = count(Q) - baseline(r); in-place rise = mean count over the memory's own places - baseline(r). Per cell: mean over the wrong Q where r is non-seed of rise(Q) / in-place rise. Cells with in-place rise <= 0 are excluded (count reported). Report the median over cells, per arm and memory.

## d. What G2 counts (from the code)
- a0/pc1.py line 151: `core_Q = {Q: probes[(Q, f)][core].mean() ...}` is the mean over ALL core cells at Q, so the seed cells (core cells with a field at Q) firing at their own field are included in the core mean that G2 (median over Q, divided by the IL's) compares with 1.25. Report only; the line stays as the owner set it.

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | seed cells carry >= 50% of the excess in se + hb danger (pooled share) | 0.45 |
| 2 | Curve B-matched flips to SHARED | 0.25 |
| 3 | median sub-threshold rise < 10% of in-place rise (se + hb danger) | 0.55 |
