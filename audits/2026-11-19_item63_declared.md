# Item 63 (reviewer APPROVED 19 Nov ~03:00; PC only, 0 EUR, no model or kernel change): test the "broad partial rise" reading. Declared before any Item 63 number and before the first part-2 run

Written 2026-11-19 02:1x PC clock.

## Part 1 (saved outputs of results/pcl_61_pc, w1170 s117, arms L1, se, se + hb, sd50, ii6.25)
Common definitions (as Items 61 and 62 unless stated): wrong places Q = places not in the memory's own place list; counts from the pc1 f = 0 probe (`probecells`); seed at Q = core cell with rate >= 1 Hz in L1's real visits to Q; excess of a cell at Q = arm count minus L1 count, on cells that the arm core and L1 core share (coverage reported); the drive-1.0 no-cue baseline is the one of Item 62.
- **i. Direct place input at Q.** Per-synapse place-input weights are not saved, so direct input is taken from firing in L1's real visits to Q [MODEL-ASSUMPTION: a cell that fires at all in real visits to Q receives place input there]. Each non-seed core cell at Q is "weak field at Q" if its L1 visit rate at Q is above 0 and below 1 Hz, else "no field at Q". Report the share of the non-seed excess in weak-field cells, per arm and memory (pooled over Q with positive total excess).
- **ii. Concentration.** Per cell, summed excess over the wrong places. Share of the total (net) excess carried by the top 10% of cells (ranked by that sum). "Broad" holds if the top 10% carries < 40%. Per arm, danger and bite.
- **iii. Shared cores.** Other memories' cores = all other (group, place) cores in L1's keep.json `ref`. A danger (or bite) core cell at Q is "shared-at-Q" if it also belongs to another memory's core whose place is Q. Report the overlap (cells of the core that belong to any other core) and the share of the excess at wrong places that is in shared-at-Q cells.
- **iv. Fixed cell set.** Cells in the memory's core in all five runs. Recompute Item 62 a (pooled and median seed share) and c (median ratio) on that set.
- **v. Small denominators.** Drop cells whose in-place rise is below 20% of the median in-place rise (over the memory's non-seed core cells in that arm); recompute the median ratio; add the pooled ratio = sum over cells of their mean wrong-place rise / sum over cells of their in-place rise.
- **Decision line (stated before scoring):** direct-or-shared share = excess at wrong places in cells that are seed at Q OR weak field at Q OR shared-at-Q, divided by the total excess (danger, pooled over Q with positive total). **If >= 0.50 in at least 3 of the 4 failing arms (se, se + hb, sd50, ii6.25): the excess is mainly direct place drive or shared-core recall; name it, stop, report.** Otherwise the broad reading holds and Item 64 (declared by the reviewer) follows.
- **Robustness line (prediction 3):** the danger median ratio of Item 62 c "survives" if, in all five arms, the iv value and the v value each lie within 0.05 of the Item 62 value.

## Part 2 (PC reruns with `--probecells`, no code change)
- Seeds: w1170 s119, w1001 s128 (reviewer's), w1001 s127, w1170 s120 (added; all four are in the 47c 9-seed set and the earlier tripwire sets, so saved cloud runs exist for comparison). Arms: L1 and se (Item 61 arguments; world 1001 uses the same flags). 8 jobs, 3 at a time on the PC (3 rounds, about 3.5 to 4 h). Stop and report if the PC becomes unstable (a reaped job or a crash).
- Identity: each new run's arrays vs its saved run; G2 vs the saved value. Last-digit JSON rounding is the class already ruled on 19 Nov.
- Lines (per seed, danger memory; with w1170 s117 from part 1 = 5 seeds):
  - **P2a excess held:** se danger G2 > L1 danger G2 (vs the old IL, as always). Holds if in >= 4 of 5 seeds.
  - **P2b mostly non-seed:** pooled seed share of the danger excess (Item 62 a) < 0.50. Holds if in >= 4 of 5 seeds.
  - **P2c rise ratio up:** danger median non-seed ratio (Item 62 c) higher in se than in L1. Holds if in >= 4 of 5 seeds. Report the values.
  - "The reading replicates" = P2a, P2b and P2c all hold.

## Predictions (reviewer's numbers for part 1; mine for part 2)
| # | Prediction | P |
|---|---|---|
| 1 | excess is mostly direct place drive or shared-core (decision line met) | 0.40 |
| 2 | top 10% carries < 40% (broad), danger in se + hb | 0.55 |
| 3 | the 0.16 to 0.25 ratio survives iv and v within 0.05 | 0.60 |
| 4 | part 2: the reading replicates (P2a, P2b, P2c all hold) | 0.35 |
