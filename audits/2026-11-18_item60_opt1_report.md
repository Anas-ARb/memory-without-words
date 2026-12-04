# Item 60 option 1 report (reviewer 18 Nov): Curve A (descriptive), static drive check, PRIME pre-check, from saved logs, 0 EUR

Written 2026-11-18 23:5x PC clock. Script a0/item60_opt1.py (definitions in its docstring, committed 9e936b4 before its first run). Scores audits/scores/2026-11-18/item60_opt1.json. Arms on w1170 s117: L1 (45c), se (47c), sd50 (47d), ii6.25 (48), se + hb (58).
Cost: 0 EUR. **TODAY (18 Nov): 0.84 EUR. CUMULATIVE: about 18.03 EUR (unchanged).**

## Curve A (recall trials; descriptive only, no SHARED CURVE call)
x = cued cells firing above baseline / core size; y = recruited (share of non-cued core cells above baseline). 48 trials per arm (cue fraction 0.3 / 0.5 / 0.7 x drive 0.5 / 0.75 / 1.0 / 1.5 x 2 memories x 2 repeats).

| arm | y at f 0.3 / 0.5 / 0.7 (drive 0.75) | y by drive 0.5 / 0.75 / 1.0 / 1.5 (all f) |
|---|---|---|
| L1 | 0.44 / 0.50 / 0.51 | 0.67 / 0.48 / 0.31 / 0.12 |
| se | 0.57 / 0.57 / 0.62 | 0.80 / 0.59 / 0.43 / 0.20 |
| sd50 | 0.58 / 0.58 / 0.66 | 0.78 / 0.61 / 0.43 / 0.19 |
| ii6.25 | 0.55 / 0.59 / 0.61 | 0.77 / 0.58 / 0.41 / 0.18 |
| se + hb | 0.56 / 0.59 / 0.59 | 0.78 / 0.58 / 0.41 / 0.16 |

- Every cued cell fires in every trial (x equals the cue fraction exactly: 0.30, 0.50, 0.70).
- y hardly depends on how much of the core is cued (L1: +0.07 from 30% to 70%; the se family: +0.03 to +0.08). Recall is already near its plateau at a 30% cue. So, in the saved range, Curve A is flat, not a sigmoid; its rise (if any) lies below x = 0.3, where no trials exist.
- y depends strongly on the cue drive, in the opposite direction to what one would expect (stronger drive, fewer recruited: L1 0.67 at 0.5 down to 0.12 at 1.5). Not explained here; reported as found.
- The logistic fits are not informative: at drive 0.75 the fitted x50 sits at the edge of the grid (about -0.15 for the se family, 0.60 for L1, with k about 0.5 to 0.8, a near-flat curve). Fit values are in the json; I do not use them.
- Consequence for Item 61: a SHARED CURVE test needs Curve A points at small x. If the place-seed fractions in Curve B fall below 0.3, they lie where Curve A has no data, and the 90% band will be wide. This is noted now, before any Item 61 result.

## Step 3c: static drive from the day-5 weights (Item 49 seed and weight definitions)
D_Q = summed set-3 weight (x w_start) from Q's seed cells onto the non-seed core cells, arm minus L1; e_Q = core_Q (pc1 f = 0) arm minus L1. Spearman over the wrong places.

| memory, arm | rho(e, D) | rho(e, n seeds) | rho(D, n seeds) | sum D | mean e (Hz) |
|---|---|---|---|---|---|
| danger, se | 0.05 | 0.05 | 0.62 | +6405 | 0.243 |
| danger, sd50 | 0.33 | 0.09 | 0.72 | +7496 | 0.255 |
| danger, ii6.25 | 0.26 | 0.08 | 0.68 | +4381 | 0.167 |
| danger, se + hb | **0.56** | 0.14 | 0.73 | +4165 | 0.331 |
| bite, se | -0.31 | -0.08 | 0.28 | +1317 | 0.024 |
| bite, sd50 | 0.23 | -0.03 | 0.07 | +604 | 0.012 |
| bite, ii6.25 | -0.10 | 0.33 | -0.05 | -522 | -0.029 |
| bite, se + hb | -0.17 | 0.07 | -0.16 | -1162 | 0.018 |

- Danger: the added static drive from a place's seed cells into the rest of the core tracks the excess at that place in se + hb (0.56) and weakly in sd50 and ii6.25 (0.33, 0.26), not in se (0.05). The added drive itself follows the number of seed cells (0.62 to 0.73), but the excess does not (0.05 to 0.14), so the e-D relation is not simply seed count. 20 places, one seed: a lead, not a test (that is Item 61's cell-level test).
- se + hb added LESS total seed-to-core drive than se (4165 vs 6405) yet leaked more (mean e 0.33 vs 0.24): where the added drive lands matters more than how much.
- Bite: no consistent relation.

## Step 4: PRIME pre-check (Item 60 line: PRIME closed if under 30% of missed cells were DG-driven)
| memory | encoding visits | granules active at encoding | missed cells (f 0.5, drive 0.75) | missed DG-driven | recruited DG-driven |
|---|---|---|---|---|---|
| bite | 4 | 539 | 130 | 100% | 100% |
| danger | 4 | 651 | 131 | 100% | 100% |
- **PRIME closed: NO by the declared line (100%, not under 30%).**
- But the measure as I defined it is saturated: with 539 to 651 granules active and about 20 mossy contacts per CA3 cell (159608 / 8000), every core cell has at least one contact from an active granule, missed and recruited alike. So this pre-check cannot tell missed from recruited cells. Logged, not redefined (Item 60 stop rule: no threshold change after seeing results). A useful version needs the mossy drive per cell during encoding (weights or counts of active contacts), declared before it is computed; that is the reviewer's call.

## Predictions
Item 60's "prime closed" (0.50) scores by the declared line: outcome 0, Brier 0.50^2 = 0.25, with the caveat above (the measure is saturated). The other Item 60 predictions are carried to Item 61 and scored there.
