# Item 7: event path to DG, phase 1: STOPPED at brake 3 (2026-11-08)

Declared in `audits/2026-11-08_item7_event_dg_declared.md`. PC, 0 EUR.

## Summary

- **Built:** the flagged connection blocks (`cpm/circuit_d36.py` `_add_ev_dg`, `a0/d47.py --ev-dg --w-dg-ca3`), OFF by default. The kernel is not edited. Checked at build:
  - 756,882 new synapses = 9 groups x 1,000 x 1,680 x 0.05, as expected.
  - The by-pre order holds, and set 2 is unchanged (1,260,081 synapses, all plastic set 2).
- **Brake 2, flag off bit-identical to S12 seed 115:** PASS. All 267 arrays and JSON items S12 has are identical (`a0/bitid_cmp.py`). The 7 keep arrays added since S12 (w50, w142, w300, w1000, w_s2, w0_s2, s2_post) are identical to w1c seed 115, which was itself bit-identical to S12. Wall time 08:55 to 09:24.
- **Brake 3, build checks: FAIL on (c), place x event separation, after the one allowed calibration round. Stopped as declared.** No main test, no logger runs, no further tuning.
- **Why it fails, from the numbers:**
  - The event input mostly drives the DG interneurons (they rest 2 mV below threshold), so at p_ev_dg 0.05 DG gets quieter, not more specific: active per probe 3.3% to 2.2%, read rate 0.143 to 0.089 Hz.
  - Doubling p_ev_dg brings DG back to 3.0% but still does not separate events.
  - **DG is noisy at this read:** two repeats of the same place and event share only 0.20 to 0.23 of their active cells (Jaccard). With so little repeat overlap, the 0.1 separation line asks for different-event overlap at about half the repeat level.
- **Mossy check (Item 6, measured here, untrained circuit, seed 115, 11.25 s at 1 ms):** a single isolated granule spike is followed by a spike in each target within 2 to 6 ms with P 0.0136 at w 25 (chance 0.0025, so 5.4x). Biology is 0.12, so the model is 0.11x biology. At the 9.6 mV-sized weight (w 59) P is 0.058, 0.49x biology. Granule cells almost never burst (11 doublets, no triplets in 1,616 spikes), so the 0.82 burst value cannot be compared. Each granule cell contacts 100 CA3 cells in the model, against about 15 in rats (F1767).

## Build check numbers (S10c, seed 115, untrained, plasticity off, 6 places x 9 events, 300 ms reads)

| Arm | DG active per probe | DG read rate (Hz) | Jaccard same event (repeat) | Jaccard different event | Separation (line >= 0.1) |
|---|---|---|---|---|---|
| flag off (no event path) | 3.30% | 0.143 | 0.234 | 0.232 | 0.001 |
| flag on, p_ev_dg 0.05 (declared) | 2.17% | 0.089 | 0.189 | 0.178 | 0.011 FAIL |
| flag on, p_ev_dg 0.10 (calibration) | 3.03% | 0.128 | 0.204 | 0.196 | 0.008 FAIL |

- **Line (b), DG rate 0.05 to 0.15 Hz and active fraction at most 1.5x baseline:** IN for both arms.
- **Line (d), CA3 rate and runaway over 2 days:** not run, because (c) failed first.
- **800-cell check:** not run, for the same reason.

## Mossy transfer sample (`a0/mossy_sample.py`, results/evdg/mossy_*.json)

| Arm | w_dg_ca3 | Granule spikes | DG Hz | P(target spike, 2 to 6 ms) isolated | chance (5 ms) | Doublets (P) |
|---|---|---|---|---|---|---|
| flag on | 25 | 1,638 | 0.091 | 0.0136 | 0.0025 | 11 (0.037) |
| flag on | 59 | 1,663 | 0.092 | 0.058 | 0.0026 | 5 (0.014) |
| flag off | 25 | 2,584 | 0.144 | 0.0138 | 0.0023 | 11 (0.051) |

## Prediction scores

| Prediction | P | Outcome |
|---|---|---|
| Flag off bit-identical to S12 s115 | 0.95 | HIT |
| Build checks pass within one calibration round | 0.60 | MISS |
| Place x event Jaccard separation of at least 0.1 | 0.65 | MISS (0.011, 0.008) |
| Timing AUC predictions (w 25, w 59, other place) | 0.25 / 0.40 / 0.40 | not tested (stopped) |
| Isolated-spike transfer at w 25 under 0.12 | 0.80 | HIT (0.0136) |
| No runaway at w 59 in 5 days | 0.55 | not tested |

## What the owner can choose (nothing started)

1. **Stop the event path here.** DG in this model does not separate events at a 300 ms read, with or without the path.
2. **Make the separation test fair to noise first:** compare different-event overlap with repeat overlap as a ratio (here 0.94 to 0.96, so still no separation), or use longer reads. This changes a declared line, so it needs approval.
3. **Fix DG first, a model change:**
   - **Sparseness across places:** 83% of granule cells are active somewhere in the world, against about 9% per environment.
   - **Mossy divergence:** 100 CA3 targets per granule cell, against about 15.
   - **No burst or facilitation:** the model's mossy synapse does not strengthen across a burst as real ones do.
   With these fixed, an event signal in DG could become readable.
4. **Event-to-interneuron weight:** the declared copy of the EC weights for the event-to-interneuron path drove DG down. Lowering it is a new calibration round, which the brakes did not allow.
