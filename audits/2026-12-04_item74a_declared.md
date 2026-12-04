# Item 74 Step 0a (plan audits/2026-12-04_research_plan.md; Step 0 approved by the reviewer, owner: run on the server, nothing on the PC): where do the day-10 wrong cells come from? Declared before any number

Written 2026-12-04 PC clock. Read-only diagnostic on saved files; no model change. Scorer `a0/score74a.py` written before any output, self-contained (numpy only). Runs on one cpx62 (owner 4 Dec: nothing runs on the PC), files shipped from the PC.

## Brain-way lines
1. Region: CA3 recurrent synapses (set 3) and CA3 interneuron-to-CA3 inhibition (set 4). 2. Separate module: none; this only reads the learned weights. 3. If missing: n/a (diagnostic). 4. Not 100%: the quantity measured is the imperfection itself (wrong cells in recall). 5. No script: all weights were learned in lived days.

## Files (same three seeds, same configuration `..._ii6_rg1.25_f1c1.25_srp`)
- Day 5: `results/i68a_cloud/results/i68a/rm_{1170_117, 1170_119, 1001_128}` (Item 68A).
- Day 10: `results/i71s2_cloud/results/i71s2/c_*` (control: no new event) and `t_*` (test arm), Item 71 Stage 2.
- Per file: `_keep.npz` (w_s3, s3_pre, s3_post, w_start, w_s4, w_s4_post, cue trials c{i}_y/base/A/B/core), `_keep.json` (trial meta), `_keep_replay.npz/json` (neutral trials n{j}_*). The large `_run.json` is not shipped.

## Measures (per seed and file; cores are each file's own cue-trial cores)
- M1 set-3 totals: mean w; number potentiated (w >= 1.5 x w_start); check that s3_pre/s3_post are identical between day 5 and day 10 (same wiring).
- M2 core weights: mean set-3 w within each strong memory's core (bite, danger), from it to the other strong core, to neutral-memory cores, and to non-core cells.
- M3 wrong cells on strong-memory cue trials (active, not core, not cue): mean per trial; share that lies in another memory's core (union of the other cores in that file, strong and neutral).
- M4 mean summed set-3 input from the cued core onto (a) wrong cells, (b) silent non-core cells.
- M5 summed set-4 inhibition onto wrong cells and onto core cells.
- Also reported: core sizes, overlap of day-5 and day-10 cores per memory.

## Predictions (control arm vs day 5 unless stated)
| # | Prediction | P |
|---|---|---|
| 1 | potentiated set-3 count rises by >= 20% from day 5 to day 10 on 3 of 3 seeds | 0.60 |
| 2 | wrong cells per strong-memory trial higher at day 10 than day 5 on 3 of 3 | 0.85 |
| 3 | at day 10, >= 50% of wrong cells (mean over seeds) belong to another memory's core | 0.50 |
| 4 | summed set-3 input from the cued core onto wrong cells is higher at day 10 than day 5 on 3 of 3 | 0.65 |
| 5 | inhibition onto wrong cells rises less than core excitation onto them (ratio d10/d5 of M5 < ratio of M4(a)) on >= 2 of 3 | 0.55 |

## Reading rule (declared now)
- P1 and P4 hold: erosion runs through excitatory weight growth onto cells outside the core; supports Step 2A (assembly-specific inhibition) as the first model change.
- P3 holds as well: the wrong cells are other memories' cells, the overlap case Kania 2026 addresses.
- Weights flat (P1 and P4 fail): erosion comes from elsewhere; report and ask the reviewer before 2A.

## Cost and time
One cpx62: boot + upload about 170 MB + scorer under 5 min. Expected wall 15 to 25 min: 0.25 to 0.42 h x 0.2452 EUR/h = 0.06 to 0.10 EUR; cap 0.15 EUR (inside the 23 Nov envelope's remaining 0.32). TODAY 0, CUMULATIVE about 21.60 EUR.
