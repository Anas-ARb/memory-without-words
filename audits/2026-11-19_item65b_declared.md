# Item 65b (reviewer APPROVED 19 Nov ~11:00; offline, saved logs, 0 EUR, PC light): two declared output rules for the cortex-like layer. Declared before any number

Written 2026-11-19 10:5x PC clock. Same data, layer, scoring, seeds, inputs (MAIN = Item 64 G = 1.5 runs; SECONDARY = saved L1 runs) and controls (SHUFFLED, RANDOM; applied to both variants on the MAIN input) as audits/2026-11-19_item65_declared.md. Only the output rule changes.

## Brain-way lines (owner rule)
1 to 3, 5: as Item 65 (neocortex-like region; separate module with its own slow learning and competition; if missing, the recalled pattern is not cleaned; no scripted rule, no true-core labels). 4: mistakes expected; stronger-supported cells win.
- Why clean-only / size-matched is brain-plausible (one line): cortical competition is limited by inhibition that scales with the input activity, so the output cannot be much larger than the activity it receives.

## Shared training statistics (no peeking: training episodes only)
- Training episodes of memory m = its encoding visits (as Item 65). Held-out scheme: leave-one-out over m's encoding visits: W from the other visits (p = mean over all 49 visits, as Item 65), tested on the left-out visit.
- Corruption of a held-out pattern x (active cells, rate >= 1 Hz): drop 20% of its active cells and add the same number of random inactive cells (numpy default_rng(651)). [MODEL-ASSUMPTION: 20% / 20%. Disclosure: I chose it after seeing that the Item 64 recall-state input runs at strict 0.81 to 0.86; it was not tuned on Item 65b numbers.]
- Field of a set s: h = W s (Item 65's formula, diagonal removed).

## V1 CLEAN-ONLY (remove only)
- Cleanup strength q (fraction of the set to remove): for each candidate q in {0.00, 0.05, ..., 0.50}, on every held-out corrupted pattern c: remove the round(q x |c|) cells of c with the lowest h (ties by cell index); score the Jaccard index between the cleaned set and the true held-out pattern x; q* = the q with the highest mean Jaccard over all held-out folds of m (ties: the smaller q).
- Recall: s = cued cells A + cells with count > 0 (as Item 65); remove the round(q* x |s minus A|) cells of s minus A with the lowest h (cued cells are never removed: they are driven from outside); F = s minus removed. No additions.

## V2 SIZE-MATCHED (swap)
- Ratio r = mean over held-out folds of |x| / |c| (true pattern size over corrupted input size). With the symmetric corruption above, r = 1 exactly; stated now.
- Recall: k = round(r x |s|); O = the k cells with the largest h over all CA3 cells (ties by cell index); F = O + A.

## Also reported (no line)
- Share of each encoding-visit training pattern that lies outside the memory's true core (labels used only for this report): how much non-memory activity the whole-visit training pattern carries.

## Lines (unchanged from Item 65), per variant
- MAIN: recall >= L1 + 0.05 AND strict >= 0.88 on >= 4 of 5 seeds (Item 64 input).
- SECONDARY: on L1 input, recall >= L1 + 0.05 AND strict >= 0.88 on >= 3 of 5 seeds.
- CONTROLS (SHUFFLED, RANDOM): pass MAIN on <= 1 of 5 seeds each.

## Reading rule (reviewer, declared)
- A variant passes MAIN -> the cortex-like cleaner works; next is putting it inside the circuit (reviewer + owner; model change).
- Neither passes, controls clean -> the whole-visit training pattern is the limit; the reviewer asks for replay-like memory activity to be saved and uses the Opus helper.

## Predictions (reviewer's)
| # | Prediction | P |
|---|---|---|
| 1 | V1 MAIN | 0.35 |
| 2 | V2 MAIN | 0.30 |
| 3 | either variant SECONDARY | 0.20 |
| 4 | a control passes MAIN on >= 2 seeds | 0.10 |
