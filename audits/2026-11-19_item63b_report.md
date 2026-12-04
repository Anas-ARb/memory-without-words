# Item 63b report: FLAT (0 of 4 arms): the danger-core rise does not grow with place drive; under a far-places baseline the rise shrinks a lot. Reading rule: a core-wide excitability offset (Item 64 is the natural test)

Written 2026-11-19 02:1x PC clock. Declaration audits/2026-11-19_item63b_declared.md and scorer a0/score63b.py (both committed before any number). Scores audits/scores/2026-11-19/score63b.json.
Cost: 0 EUR. **TODAY (19 Nov): 0 EUR. CUMULATIVE: about 18.03 EUR (unchanged).**
**Same-seed note: all of Item 63b is one seed (w1170 s117) and one danger memory; no line is closed on it.**

## 1. Dose-response (non-seed danger-core cells; pairs binned by the cell's L1 real-visit rate at the wrong place, 4 equal-count bins)
Mean rise per pair = (count at Q - drive-1.0 baseline) / in-place rise.

| arm | bin 1 (0 Hz) | bin 2 (0 to about 0.09 Hz) | bin 3 (about 0.09 to 0.33 Hz) | bin 4 (about 0.32 to 0.99 Hz) | top >= 2 x bottom |
|---|---|---|---|---|---|
| L1 | 0.294 | 0.226 | 0.135 | 0.254 | no |
| se | 0.328 | 0.292 | 0.152 | 0.304 | no |
| se + hb | 0.353 | 0.298 | 0.251 | 0.404 | no |
| sd50 | 0.392 | 0.315 | 0.212 | 0.332 | no |
| ii6.25 | 0.342 | 0.348 | 0.203 | 0.372 | no |
(About 940 to 1000 pairs per bin.)
- **Line: DOSE-RESPONSE needs top >= 2 x bottom in >= 3 of 4 failing arms: 0 of 4. FLAT.**
- The shape is U, not rising: pairs with NO firing at that place in real visits rise as much as the most driven ones; the middle bin is lowest. Place drive does not predict the rise.

## Added rise (arm minus L1 on shared cells), share of the summed added rise per bin
| arm | bin 1 | bin 2 | bin 3 | bin 4 | bins 3 + 4 |
|---|---|---|---|---|---|
| se | 0.376 | 0.544 | -0.116 | 0.196 | 0.080 |
| se + hb | 0.068 | 0.284 | 0.371 | 0.278 | 0.648 |
| sd50 | 0.280 | 0.299 | 0.238 | 0.183 | 0.421 |
| ii6.25 | 0.139 | 0.331 | 0.193 | 0.336 | 0.529 |
- No consistent pattern: se adds its rise almost entirely in the low-drive bins; se + hb mostly in the high ones; sd50 and ii6.25 about evenly.

## 2. Baseline check (Opus point d)
Far places = the 5 wrong places farthest from the danger places (places 3, 14, 15, 19, 23; at least 211 units from the nearest danger place). Baseline per cell = its mean probe count there; the ratio is taken over the other wrong places.

| arm | Item 62 c (drive-1.0 no-cue baseline) | far-places baseline | moved > 0.05 |
|---|---|---|---|
| L1 | 0.163 | 0.097 | yes |
| se | 0.211 | 0.133 | yes |
| se + hb | 0.245 | 0.054 | yes |
| sd50 | 0.247 | 0.024 | yes |
| ii6.25 | 0.233 | 0.112 | yes |
- The ratio moves by more than 0.05 in every arm, and the ordering changes: against the far-places baseline the failing arms are not above L1 (se + hb 0.05 and sd50 0.02 are below L1's 0.10).
- Reading: most of Item 62 c's "rise" is a level that the danger core holds at all wrong places, far ones included (measured against a no-place, no-event baseline), not a rise specific to the places near the memory. Opus point (d) is confirmed: the Item 62 c number depends on the baseline and is not robust to it.

## Reading rule (reviewer, declared): FLAT -> a core-wide excitability offset independent of place drive; Item 64 (uniform threshold lift) is the natural test.
- Both parts point the same way: the excess does not follow place drive (1), and it is mostly a level present at every wrong place (2).
- Not started: Item 64 (the reviewer declares it after part 2 reports).

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | DOSE-RESPONSE | 0.60 | 0 | 0.60^2 = 0.36 |
| 2 | se's added rise mostly in the top two bins | 0.55 | 0 (0.08) | 0.55^2 = 0.3025 |
| 3 | median ratio moves < 0.05 under the other baseline | 0.65 | 0 (moved in all arms) | 0.65^2 = 0.4225 |
Mean: (0.36 + 0.3025 + 0.4225) / 3 = 1.085 / 3 = 0.362.

## Part 2 (seed replication) status
Running on the PC since 02:04 (8 jobs, 3 at a time). Its lines (P2a to P2c) use Item 62 c's drive-1.0 baseline as declared before this result; they are scored as declared, and the far-places baseline (not a declared part-2 line) will be reported beside them.
