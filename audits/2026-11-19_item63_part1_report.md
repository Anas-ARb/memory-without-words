# Item 63 part 1 report: decision line MET (4 of 4 failing arms) by the declared line, WEAKLY INFORMATIVE: most of the danger core already has direct place drive (base rate 64%), so this describes the core, it is not a cause; shared-core recall ruled out

Written 2026-11-19 02:1x PC clock. Declaration audits/2026-11-19_item63_declared.md (cad815c); scorer a0/score63p1.py (committed before its first run). Scores audits/scores/2026-11-19/score63p1.json. Data results/pcl_61_pc (w1170 s117, 5 arms).
Cost: 0 EUR. **TODAY (19 Nov): 0 EUR. CUMULATIVE: about 18.03 EUR (unchanged).**

## Decision line (declared): direct-or-shared share of the danger excess >= 0.50 in >= 3 of 4 failing arms
| arm | direct-or-shared share | of which seed cells | weak-field share of the non-seed excess | shared-at-Q share |
|---|---|---|---|---|
| se | 0.700 | 0.338 | 0.547 | 0.003 |
| se + hb | 0.786 | 0.304 | 0.693 | -0.020 |
| sd50 | 0.748 | 0.284 | 0.649 | -0.010 |
| ii6.25 | 0.698 | 0.270 | 0.587 | 0.011 |
- **4 of 4: MET by the declared line, weakly informative (reviewer 19 Nov): the excess lies mostly in cells with some direct place drive at Q (seed cells >= 1 Hz there, weak-field cells below 1 Hz), but so does most of the core (base rate below); this describes the danger core and is NOT a cause. Shared-core recall: ruled out (share about 0). The dose-response test is Item 63b.**
- **Base-rate caveat (descriptive, not a line):** in the danger core, 20.5% of (cell, wrong place) pairs are seed and 43.4% weak-field, so 63.9% of pairs have direct drive by these definitions. They carry 70 to 79% of the excess: about 1.1 to 1.2 x their share of pairs. Seeds are enriched about 1.5 x (27 to 34% of the excess from 20.5% of pairs); weak-field cells only 1.0 to 1.3 x (55 to 69% of the non-seed excess from 54.6% of the non-seed pairs). So the line is met largely because most of the core has some direct drive at most wrong places; the "direct drive" category is not much more leaky per cell than the rest. The weak-field proxy is real-visit firing, which can itself include recurrent drive (per-synapse place-input weights are not saved).

## ii. Concentration (top 10% of cells' share of the net excess)
| memory | se | se + hb | sd50 | ii6.25 |
|---|---|---|---|---|
| danger | 0.502 | **0.396** | 0.479 | 0.585 |
| bite | 2.19 (net excess small) | 2.35 (small) | n/a (net < 0) | n/a (net < 0) |
- "Broad" (< 40%) holds only in se + hb danger, and only just; in the other three failing arms the top 10% of cells carries 48 to 59%. So the excess is moderately concentrated, not evenly spread. Bite numbers above 1 come from a small net excess with large positive and negative cells.

## iii. Shared cores
- Danger core: 32 of 309 cells also belong to another memory's core; bite: 22 of 228. Share of the excess in cells shared with a memory whose place is that Q: -0.02 to 0.01 (danger), -0.05 to 0.02 (bite). Correct recall of another memory does not explain the excess.

## iv and v. Robustness of the Item 62 c ratio (danger)
| arm | Item 62 c | iv: fixed cell set (206 cells) | v: small denominators dropped | v: pooled ratio |
|---|---|---|---|---|
| L1 | 0.163 | 0.165 | 0.154 | 0.163 |
| se | 0.211 | 0.214 | 0.209 | 0.216 |
| se + hb | 0.245 | 0.240 | 0.229 | 0.233 |
| sd50 | 0.247 | 0.235 | 0.233 | 0.237 |
| ii6.25 | 0.233 | 0.235 | 0.228 | 0.242 |
- All within 0.02 of Item 62: robust. Item 62 a on the fixed set: danger seed share 0.31 to 0.33 (Item 62: 0.27 to 0.34). Bite ratio 0.02 to 0.05 throughout.

## Reading
- The declared verdict is "direct place drive at the wrong place, not shared-core recall". The base rates say this is mostly a description of where the core's cells already get input: about two thirds of the danger core fires at least a little at a typical wrong place in real visits. The se variants raise their firing there by about +5 to +8 points of their in-place rise (Item 62 c, robust).
- The Opus helper's checks: (b) shared cores: ruled out; (c) small denominators: ruled out; (e) different cell sets: ruled out; (f) concentration: partly true (top 10% carries 40 to 59%); (a) direct place drive: the line says yes, with the base-rate caveat above; (d) baseline drive level: not tested here (declared baseline kept).

## Part 2 (seed replication)
- Running since 02:1x on the PC (8 jobs, 3 at a time, about 3.5 to 4 h; results/pcl_63_pc). The decision "stop" applies to the diagnosis and Item 64; part 2 is a separate approved replication and keeps running unless the reviewer writes STOP (a STOP file in results/pcl_63_pc stops new jobs).

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | mostly direct place drive or shared-core (decision line met) | 0.40 | 1 | 0.60^2 = 0.36 |
| 2 | broad (top 10% < 40%), se + hb danger | 0.55 | 1 (0.396) | 0.45^2 = 0.2025 |
| 3 | ratio survives iv and v within 0.05 | 0.60 | 1 | 0.40^2 = 0.16 |
| 4 | part 2 replicates | 0.35 | pending | |
Mean over the 3 scored: (0.36 + 0.2025 + 0.16) / 3 = 0.7225 / 3 = 0.241.
