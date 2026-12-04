# Event path into DG and CA3 (LEC-like): design only (2026-11-08, queue Item 3)

Writing only. Nothing built, nothing run. Every part needs owner approval before code.

## Summary

- **Gap it targets:** CA3 cells already carry memory identity. Test 1a found same-visit memories share 0% of plateau cells, and their ensembles overlap only at chance. But no local signal at a CA3 to CA3 synapse reads that identity.
  - The best timing readout (1b, ±10 ms) reached AUC 0.598, killed.
  - The anti-tag reads freshness, which the schedule makes.
  - The residual false inputs are same-visit other memories and own-memory other-place cells.
- **Proposal:** route each event's input cells to DG as well, through a lateral-perforant-path-like projection with feedforward inhibition.
  - DG would then code place × event, not place only. Today DG gets EC place input only (`cpm/circuit.py:125`).
  - Mossy fibres, the strongest excitatory input (w 25 vs 4.5 for EC), would give the CA3 cells of one memory at one place a shared, strong, few-ms common drive.
  - That makes identity show up as synchrony, which a local timing rule can read.
- **Main test:** repeat 1b proper on the new arm, with the same measures and the same kill line (AUC under 0.6). Then a local coincidence rule replaces the oracle gate and is scored against the reference arm g66d50.
- **Honest prior:** low. P = 0.40 that the timing test passes. P = 0.10 that a local rule then reaches the strict line.

## What it adds to the model

1. **Event cells to DG:** the existing set-2 event population projects to DG granule cells, sparse and random, with fixed weights. This is the lateral perforant path to the outer molecular layer. LEC is the item side (F0065, F0183, abstract only); LEC object cells exist (F0028, F0066).
2. **Event cells to DG interneurons:** feedforward inhibition, so DG stays sparse when events add drive. This mirrors the existing EC to DGI path.
3. **Nothing else in phase 1:**
   - The mossy fibres to CA3, set 2 to CA3, the schedule and the cap are unchanged.
   - Optional phase 2, a separate approval: let the schedule's plateau probability also follow a cell's mossy input. Then the plateau cells of a memory are the ones its DG code drives, not a random draw inside the ensemble.

## What it changes in the kernel (owner approval needed)

- **Changes:**
  - Two new connection blocks in `_build`.
  - New parameters p_ev_dg, w_ev_dg, p_ev_dgi and w_ev_dgi.
  - A DG rate recalibration (target active fraction from the fact library first; none is recorded yet, so a Sonnet lookup comes before sizing).
  - A flag, off by default.
- **Bit identity:**
  - The new blocks draw from their own RNG stream after all existing draws, so flag off is bit-identical to S12 on seed 115 (checked before any wave).
  - Flag on changes every rate downstream of DG, so the reference arm has to be re-run with the flag on. That is a model change, not a logger.

## Test that would show it works (declared now, rerun before running)

1. **Build checks, 800 cells and S10c:**
   - DG active fraction in band.
   - DG place×event overlap: same place, different event, Jaccard well under same place, same event.
   - CA3 rate within 10% of the reference.
   - No runaway in 2 days.
2. **Main test, logger runs:** coincidence logger on, no gate, seeds 116 and 117 (and 115 for identity).
   - Measures: c5, c10 and share AUCs, own-memory raises against same-visit other-memory raises and against own-memory other-place raises.
   - Kill: under 0.6 on 2 of 3 seeds for every measure (the 1b line).
   - Reference without the path: 0.598 / 0.553 best.
3. **Only if 2 passes:** a local rule that potentiates only pre cells with at least k spikes within ±W ms of a post spike (k and W set from the step 2 logs on seed 115, then frozen). It replaces `--memory-gate`.
   - Target: the reference arm, recruited >= 0.5 and precision >= 0.9 at x 0.75, on the exact-stream mean of 2 draws, with G1 to G3 and g1 quiet.
   - Also reported: share of the oracle's gain, (rule - none) / (0.930 - 0.333).

## Predictions (main test)

| Prediction | P |
|---|---|
| Build checks pass with one calibration round (DG sparse, CA3 within 10%, no runaway) | 0.65 |
| Same-visit timing AUC >= 0.6 on 2 of 3 seeds | 0.40 |
| Own-other-place timing AUC >= 0.6 on 2 of 3 seeds | 0.45 |
| Local rule reaches at least half the oracle's gain | 0.25 |
| Local rule passes strict at the reference target | 0.10 |

**Why low:** both memories in a visit are active in the same window. Their DG codes differ, but CA3 post spikes are dense during a plateau, and with the ±5 ms mask at 3.7% chance, 1b could only reach 0.59. Strong shared mossy drive is the one thing not yet tried, but no published local rule picks same-memory inputs among co-active ones (local rule literature, 10 papers).

## Cost to build

| Step | Venue | Time | EUR |
|---|---|---|---|
| Fact lookup (DG sparsity, LPP to DG convergence) | Sonnet agent | about 30 min | 0 |
| Code, flag, bit-identity check | PC | about 2 to 3 h agent time | 0 |
| Build checks, 800 cells + S10c | PC | about 15 min (CF checks took 639 s) | 0 |
| Logger runs, 3 seeds, 5 days | PC if 3 x 1.7 GB + 2 GB headroom fits, else server | about 60 min (w1c: 2 x 1,794 s) | 0, or about 0.15 |
| Rule wave, 8 seeds x 2 exact draws | server | about 75 min | about 0.3 to 0.5 |

Total: under 1 EUR, under the 2 EUR cap per run.

## Which label-free tests it replaces

- **1b proper:** re-run on the new arm. It becomes the primary test.
- **Anti-tag and its candidate rule:** superseded if step 2 passes. The anti-tag reads freshness made by the schedule's `~formed` rule, and it costs 63 to 66% of own repeat raises at N = 48 h (Item 2 Part A).
- **Test 2 (slow tag) and 3a (random branches):** stay killed and are not needed.
- **1a:** stays as the ground truth (identity exists at the cells). With phase 2 it should be re-checked, because plateau cells would then follow DG.
