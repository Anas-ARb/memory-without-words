# Item 46: why does CA3 recall stop at recruited 0.53? Declared before scoring

Written 2026-11-12 (PC clock, see AGENT_LOG), 0 EUR, PC only, existing keep files, no model change, no server.

## Data
- **Reference:** the 45c reference, 9 seeds (world 1001: 119, 125, 126, 127, 128; world 1170: 116, 117, 119, 120). It is bit-identical to the 44b reference.
- **Oracle arm (recruited 0.785, Item 23 arm 23a):** `--memory-gate`, `ii4.5`, world 1001, seeds 115 to 118.
  - Files: results/i23_cloud/results/i23/a_115 and a_118, results/i22/b_116, results/i22s_cloud/results/i22s/b_117.
  - **Stated confound:** the oracle arm differs from the reference in the gate (oracle vs DG gate hard:p5:g6) AND in CA3i to CA3 (x4.5 vs x6). Its seeds also differ, so the comparison is unpaired.
- **Recall tests:** as a0.k44 and mg12_eval score them: f 0.5, drive 0.75, the B half of each memory core.
  - A B cell is **recalled** if its recall-window count y > its baseline count, which is the recruited definition. Otherwise it is **missed**.

## Measures per B cell (same memory, same cue; final weights from the keep file)

| # | Measure | What it tests |
|---|---|---|
| a1 | W_A: summed CA3 to CA3 weight from the cue (A) cells onto the cell | weak wiring from the cue |
| a2 | W_core: summed weight from all other core cells | weak wiring inside the memory |
| a3 | n_A: number of synapses from A cells (structure only) | wiring count vs weight |
| b1 | D_act: summed weight from the A cells that FIRED in this test (y > base) | cue drive actually delivered |
| b2 | baseline count and day-5 wake rate of the cell | excitability |
| c1 | I_sum: summed CA3i to CA3 weight onto the cell (w_s4 by post) | inhibition received (structure) |
| c2 | seed 119 only: sum over the cell's CA3i inputs of the CA3i day-5 probe rate | inhibition activity proxy. The CA3i pre list is saved only for circuit seed 119, from the 45d smoke file (same circuit seed, topology checked) |
| d1 | K_act: number of co-active core partners presynaptic to the cell (A fired, plus other B recalled) | chain threshold |

- **Limitation, stated:** spike times inside the recall window are not saved, so "fires before the cell" is replaced by "co-active in the same window". d1 is therefore an upper bound on the partners that could have driven it.
- **Per seed:** mean over tests of (recalled mean minus missed mean). Also Cohen's d with the pooled SD within the test, averaged over tests. Then mean +- SE over the 9 seeds.
- **Chain threshold k:** pool B cells per seed and bin by K_act. k50 = the smallest bin where P(recalled) >= 0.5. Report the curve.

## Rule for naming ONE cause (fixed now)
- **Eligible:** a measure whose recalled-minus-missed difference has the expected sign and |mean| > 2 SE.
- **The named cause** is the eligible measure with the largest mean |d|, mapped as follows:
  - a1, a2 or a3 = weak wiring;
  - b1 or b2 = low drive;
  - c1 or c2 = inhibition;
  - d1 = chain threshold.
- **Tie-break for wiring vs drive:**
  - If b1 leads but the a1 difference explains most of it, the cause is weak wiring. "Most" means the D_act / W_A ratio (fraction of cue weight delivered) does not differ by > 2 SE between recalled and missed.
  - If the ratio does differ, the cause is low drive: the cue cells failed to fire.
- **Chain vs wiring:**
  - If d1 leads, also report P(recalled) inside a fixed W_A tertile.
  - If the step in K_act survives within a tertile, the cause is chain threshold. Otherwise it is weak wiring.

## Oracle comparison (reported, not a line)
- Same measures on the oracle arm, B cells: means of a1, b1, c1, d1, k50, and the recalled fraction. This states what the oracle does differently (unpaired; confounds above).

## Predictions (Brier after scoring)

| # | Prediction | P |
|---|---|---|
| 1 | Missed cells have lower W_A by > 2 SE | 0.80 |
| 2 | Missed cells have lower D_act by > 2 SE | 0.85 |
| 3 | Missed cells have higher I_sum by > 2 SE | 0.15 |
| 4 | Named cause = weak wiring | 0.45 |
| 5 | Named cause = chain threshold | 0.30 |
| 6 | Named cause = low drive | 0.20 |
| 7 | Oracle B cells have higher mean W_A than reference B cells | 0.70 |
| 8 | The report proposes a paid test at <= 1 EUR that meets the evidence rule | 0.60 |

- **Why:** the memory gate decides which recurrent synapses potentiate. The oracle reaches 0.79 with the same cue, so the likeliest difference is which B cells got strengthened input from A.
- **Cost:** 0 EUR (PC, reads keep files, under 2 GB).
