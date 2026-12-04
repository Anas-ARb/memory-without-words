# Item 65 (OWNER DECISION 19 Nov 10:37; offline, saved logs, 0 EUR, PC light): a cortex-like cleaning/filling layer over the recalled CA3 set. Declared before any number

Written 2026-11-19 10:4x PC clock. Base: the Item 64 recall switch (G = 1.5) stays as it is; this item adds a separate module offline, no change to the circuit, the guard or any pass line.

## Brain-way lines (owner rule 19 Nov 10:33; reviewer's answers, my checks)
1. Region: neocortex (parahippocampal / retrosplenial for context and place, medial prefrontal for schema and checking); CA3 holds the index, cortex holds contents and learns slowly from hippocampal replay (complementary learning systems: McClelland, McNaughton and O'Reilly 1995). I have not re-read the paper in this item (no download); the attribution is the reviewer's.
2. Separate module: yes: its own slow Hebbian/covariance learning and its own sparse competition; nothing in CA3 changes.
3. If missing: the hippocampus still completes what it can, but the recalled pattern is not cleaned or filled (the present model).
4. Not 100%: expected; it should clean (drop cells that do not fit the learned pattern) and fill (add strongly supported cells), with mistakes; stronger-supported cells win. No salience input here (a separate, later module).
5. No scripts: output = learned weights + competition; the true core is used only for scoring, never to learn or to choose.

## The module (exact rules)
- Units: one per CA3 cell (CA3-local index 0 to 7999).
- Training data (per seed, per test memory m; "the memory's own experience", the reviewer's wording): the run's saved wake visits (`visit_counts`, 49 visits, days 1 to 5, all before the day-5 recall test) whose event groups include m (its encoding visits). Pattern x_v = 1 for a cell whose rate in visit v is >= 1 Hz (the project's seed rule), else 0.
- Learning (covariance, Hebbian): W = sum over m's visits of (x_v - p)(x_v - p)^T, diagonal 0, with p = each cell's mean of x over ALL 49 wake visits (the background rate; using only m's visits would zero out cells active in all of them). "Slow, many passes" with a small step gives the same W up to a scale, which the competition ignores. W is never stored: the field is h = sum_v ((x_v - p) . s) (x_v - p) minus the diagonal term.
- Sparsity (own training activity, never the true core size): k = median, over m's encoding visits, of the number of active cells (x_v = 1).
- Recall: input s = cued cells A plus every CA3 cell with count > 0 in the saved cue trial (the active set as k44 counts it). Output O = the k cells with the largest h (ties by cell index). Final active set F = O plus A (cued cells stay on: they are driven from outside). Kept = s within F; removed = s minus F; added = F minus s.
- Scoring (same functions as k44 / a0.fcheck2_eval.scores and a0.mg12_eval.group): per trial, recruited = share of B (uncued core) cells in F; strict = inside / (inside + false), inside = core cells in F, false = non-core cells in F. Trials: f = 0.5, drive 0.75; mean over the trials of each memory, then mean over the two memories (k44's group()). The true core (`c{i}_core`) is used only here.

## Runs
- MAIN input: the Item 64 recall-state runs (G = 1.5; results/i64_g1.5_cloud for s117, results/i64_g1.5r_cloud for s119, s128, s127, s120).
- SECONDARY input: the saved L1 runs of the same 5 seeds (score47c RUNS).
- Controls, each on the MAIN input: (i) SHUFFLED: the cells' identities permuted (one permutation of the 8000 columns of `visit_counts`, numpy default_rng(65)) before patterns, p, k are built; (ii) RANDOM (no learning): training patterns replaced by random binary patterns with the same number of active cells per visit (default_rng(65)), p from the randomised visits.
- L1 reference for every line: the saved L1 recruited of the same seed (k44).

## Lines (reviewer's text, kept)
- **MAIN:** after the cortex layer, recall >= L1 + 0.05 AND strict >= 0.88 on >= 4 of 5 seeds (Item 64 recall-state input).
- **SECONDARY:** on L1 input, recall >= L1 + 0.05 with strict >= 0.88 on >= 3 of 5 seeds.
- **CONTROLS:** shuffled and random cortex pass MAIN on <= 1 of 5 seeds each.
- Reported per seed and variant: recall, strict, cells removed and added (means per trial), share of removed cells outside the true core (cleaner precision) and share of added cells inside it.

## Reading rule (reviewer, declared)
- MAIN passes -> the cortex-like part works as a cleaner; next is the same module inside the circuit (reviewer and owner decide).
- MAIN fails, SECONDARY passes -> it fills gaps but does not clean; combine with Item 64b's smaller G.
- Both fail, controls clean -> a learned layer on these inputs is not enough; report what the removed cells looked like.

## Predictions (reviewer's)
| # | Prediction | P |
|---|---|---|
| 1 | MAIN | 0.25 |
| 2 | SECONDARY | 0.30 |
| 3 | a control passes MAIN on >= 2 seeds | 0.10 |
