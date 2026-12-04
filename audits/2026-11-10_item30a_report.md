# Item 30a report: what separates the G2 failures on K6 (log-only, 0 EUR)

2026-11-10 02:25. Declared in audits/2026-11-10_item30a_declared.md. Data: audits/scores/2026-11-10/item30a_g2.json. Script: scratchpad g2_30a.py, which reuses a0/g2_cause.case (Item 14d's measures); a0/ is unchanged.

## Cases
There are 20 memory-seeds: bite and danger, on world 1001 (seeds 115 to 120) and world 1170 (seeds 115 to 118).

**6 fail** (G2 > 1.25):
- world 1170 danger on all 4 seeds (1.255, 1.891, 1.569, 1.395);
- world 1170 bite s118 (1.319);
- world 1001 bite s119 (1.355).

14 pass.

## Separation, per factor
Each row gives the failing values, the passing median and range, and the best single threshold with its count of exceptions out of 20.

| Factor | Failing (6) | Passing median (range) | Best split, exceptions |
|---|---|---|---|
| Main place's share of the memory's visits | 0.50, 0.50, 0.50, 0.50, 0.556, 0.667 | 0.556 (0.556 to 0.667) | <= 0.50: **2** |
| Off-place excess carried by the top 3 places | 0.37 to 0.70 | 0.77 (0.61 to 0.98) | <= 0.654: 3 |
| Real-visit off-place rate, day 5 / day 1 (proxy) | 1.82 to 3.92 | 3.24 (2.66 to 3.79) | <= 2.61: 3 |
| Core own-place rate vs IL (core_P) | 1.39 to 2.07 | 1.38 (1.14 to 1.72) | >= 1.63: 4 |
| Share of core cells first recruited on a later visit | 0.10 to 0.25 | 0.19 (0.10 to 0.26) | 4 |
| Shared cells' share of the excess | 0.66 to 0.94 | 0.82 (0.52 to 0.87) | 4 |
| Core size vs IL | 0.75 to 1.07 | 0.93 (0.82 to 1.08) | 5 |
| Overlap with the other test memory's core (cells) | 6 to 13 | 10 (6 to 15) | 5 |
| Shared cells' share of the core | 0.36 to 0.61 | 0.53 (0.32 to 0.61) | 5 |

## Reading
- **No factor separates with at most 1 exception.** The best, at 2 exceptions, is the memory's visit spread.
  - All 4 world-1170 danger cases have their visits spread evenly over 4 places (the main place has 0.50 of 10 visits). No passing case is that spread.
  - This is a property of the world and memory, not of the model. It mostly marks "danger on world 1170": one memory on one world, seen 4 times.
- **Second best (3 exceptions): the excess is spread over more places.** It is spread, not concentrated on a few neighbours. This repeats Item 14d's finding.
- **The level reading of 14d holds.** On every failing case, the core's own-place rate is above IL (1.39 to 2.07). It is also above IL on all passing cases (1.14 to 1.72). The cores are hotter everywhere, and G2 fails where the memory is spread over many places and the off-place median rises with it.
- **Shared cells carry most of the excess in both groups** (failing 0.66 to 0.94, passing 0.52 to 0.87), so they do not separate. This is again as in 14d.
- **Neither core size nor overlap with the other memory's core is larger in the failing cases.** The failing cores are slightly smaller against IL (median 0.85 vs 0.93).
- **Limitation.** Per-cell rates are stored only for real visits and place-only probes, not for the cued probe that G2 uses. So the cell-level factors use 14d's real-visit proxy, and the overlap is a raw count, not relative to IL.

## Consequence for 30b
30a names no model lever; the separating factor is the world's visit spread. Per the approval, 30b tests the two default levers on K6:
- (i) CA3i to CA3 x 2.0;
- (ii) DG core dose 1.4;
- (iii) both.

These act on the level, which is the reading 30a supports. 30b will be declared after i27f and Item 29.

## Brier

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| One factor separates with at most 1 exception | 0.45 | 0 (best 2) | 0.203 |
| Core overlap with another memory's core is higher in the failing cases | 0.55 | 0 (6 to 13 vs median 10) | 0.303 |
| Over half of the off-place excess comes from shared cells (proxy, all off-places) | 0.50 | 1 (0.66 to 0.94) | 0.250 |
| Core size vs IL is larger in the failing cases | 0.40 | 0 (0.85 vs 0.93) | 0.160 |

Mean 0.229.
