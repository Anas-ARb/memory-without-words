# Item 14c: priming tag from mossy bursts. Precheck before any build: NEEDS-OWNER (2026-11-08 21:15)

14c may start because 14b failed alone (audits/2026-11-08_item14b_branch_gate_declared.md). Its rule needs two things from the model:
1. a priming tag p per CA3 cell, set by **mossy fibre bursts**;
2. tags that differ between memories (raise only if both cells have p > 0.4).

## What the model has (measured, Item 7, audits/2026-11-08_item7_event_dg_result.md)

- **Granule cells almost never burst:** 11 doublets and no triplets in 1,616 spikes (seed 115). A burst-driven tag would almost never be set.
- **DG activity does not separate memories:**
  - Same place and event, repeated: Jaccard 0.19 to 0.23.
  - Different event: Jaccard 0.18 to 0.23.
  - Separation 0.001 to 0.011, against a 0.1 line, with and without the flagged event path to DG. Item 7 stopped at that brake.
- **Mossy transfer is weak:** 0.11 x biology at the default weight.

**So 14c as written cannot work here:** the mossy signal it relies on carries neither bursts nor memory identity. Building it would test the DG problem again, not the gate.

## Options (owner's or reviewer's call; none started)

| Option | What it is | Cost | Caveat |
|---|---|---|---|
| A | Prime from the cell's own event input (set-2 drive by the visit's event group above a threshold), decay tau_p, reset by drive from other groups | 1 PC pilot day (0 EUR), then a 9-job screen of about 0.2 EUR | The identity then comes from which event input drives the cell. That is the same source the D36a plateau already uses, so it is closer to a modelled member gate than to a new mechanism. MODEL-ASSUMPTION. |
| B | Fix DG first (Item 7 phase 2: event separation in DG, burst-capable granule cells), then 14c as written | Several builds and checks, days | Out of the item's limits |
| C | Stop Item 14 here and record the result: a local gate needs a memory-specific pre-cell signal, and the model has none besides the oracle tag | 0 | none |

Recommendation: **C, with A as an optional cheap test** if the reviewer wants a number for "how much a self-input tag blocks".
