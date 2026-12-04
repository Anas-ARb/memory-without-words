# Item 6: mossy-fibre strength in the reference arm, log-only (2026-11-08)

## Summary

- **The measured check cannot be done from existing logs.** S12, w1a and w1c hold CA3 spikes (per ms, during plateaus), CA3 per-cell counts, and DG only as layer rates (day 1: 0.106 Hz) and per-probe DG counts. No DG spike times are kept. So the share of single granule-cell spikes followed by a CA3 spike within a few ms cannot be measured. **This part is NEEDS-OWNER**; it needs a logger run, which the item does not allow.
- **What the parameters already show (arithmetic, no run), with a correction to the Item 4 report:**
  - In the kernel (`cpm/circuit.py:318`, DT 0.25 ms), a spike adds w to a current that decays with tau_e 5 ms, and the membrane integrates it with tau 20 ms. So w is not millivolts.
  - The peak PSP is w x 5/15 x (e^(-0.462) - e^(-1.848)) = 0.157 w analytically, and 0.162 w at DT 0.25 ms (numerical, 4.055 mV for w 25).

| Synapse | Model w | Model peak PSP (DT 0.25 ms) | Biology (unitary) | Model / biology |
|---|---|---|---|---|
| Mossy fibre DG to CA3 | 25.0 | 4.06 mV | 9.6 mV (Vyleta 2016, F1766) | 0.42 x |
| EC to DG (MPP-like) | 4.0 | 0.65 mV | 0.47 mV MPP, 0.43 mV LPP (Nozaki 2016, F1765) | 1.4 to 1.5 x |
| EC to CA3 | 4.5 | 0.73 mV | 0.3 mV PP to CA3 (F0022) | 2.4 x |

- **What that means for single-spike firing (bound, not measured):**
  - CA3 rests at -65 mV, plus or minus the homeostatic theta of at most 5 mV, with threshold -50 mV.
  - One mossy spike (4.06 mV) can fire a CA3 cell only if the cell already sits within about 4 mV of threshold. From rest, about 4 coincident mossy spikes are needed, since 15 / 4.06 = 3.7.
  - The kernel has no short-term facilitation (no such term in `cpm/` or `a0/`), while biology facilitates 3.1x by the third spike of a 50 Hz burst.
  - So the model's mossy synapse is weaker than a biological detonator per spike, and it also lacks the burst gain.
  - The biological single-spike value of 0.12 is low because of this burst dependence, so the two are not comparable without the logger.
- **Correction to `audits/2026-11-08_event_path_facts.md`:** its "model 25 mV is 2.6x biology" and "EC to DG 4.0 mV is about 9x" read w as mV. Corrected: mossy 0.42x, EC to DG 1.4 to 1.5x. The report and F1765 / F1766 notes now carry this correction.
- **Effect on the event-path design (Item 7):**
  - The danger is now that synchrony is too rare, not too easy: weaker mossy drive and no facilitation.
  - w_ev_dg sized as LPP 0.43 mV / 0.162 gives w about 2.7. The existing EC to DG weight of 4.0 is 1.5x its biological target, so matching that ratio would give w_ev_dg about 4.0.
  - The second mossy weight for the main test, "sized from 9.6 mV", is w = 9.6 / 0.162 = 59. That is a 2.4x stronger mossy synapse, a run-time parameter only in the flagged arm.

## What a measured check would need (NEEDS-OWNER)

- A logger-only flag that records DG spike times for 1 lived day on seed 115.
- **Measure:** P(a CA3 target spikes within 2 to 6 ms of a single isolated granule spike), the Henze 2002 window, against the same with at least 2 granule spikes within 20 ms.
- **Cost:** PC, about 7 min, 0 EUR.
- This can run inside Item 7's logger runs at no extra cost.
