# What hippocampal models need beside CA3 to keep memories apart: DG clamp, write mode, allocation size (2026-11-07)

Literature first, then paper only. No run, no model change. Searches: `audits/2026-11-07_dg_clamp_literature.md`, `audits/2026-11-07_write_recall_literature.md`, `audits/2026-11-07_allocation_size_literature.md`; Opus check `audits/2026-11-07_dg_switch_alloc_check.md` (34 claims: 27 confirmed, 2 corrected, 4 overstated, 1 unverifiable). New offline numbers: `a0/nonmember_drive.py`, `results/nonmember_drive.json`.

## Summary

- **Much of the non-member wiring is driven by place, but the bound for B is wide.** Of all non-member raises, 41 to 50% come from cells that already fired at that place on day 1 (place-driven); 8 to 19% from cells that did not; and 40 to 42% happened at places not visited on day 1, so they have no baseline. A write mode that suppresses recurrent input (B) can therefore remove **between 8 to 19% (the known non-place share only) and 50 to 59% (if every unbaselined raise were recurrent-driven)** of non-member raises. The saved files cannot say which of the unbaselined raises are place-driven: that needs a day-1 visit to every place, or a run with recurrent input switched off at the probe. (Corrected 2026-11-07: the earlier 68 to 86% counted only raises with a baseline.)
- **Most false cells under the member gate belong to memories experienced in the same visit.** At cap 12 x 0.75: danger's 72 false cells per read are 50 same-visit memory, 21 its own other places, 2 other. Bite's 24 are 12, 6 and 6. No rule acting at write time can separate two memories that really happened together. **So the strict line may be out of reach by design for memories that co-occur**, whichever of A, B or C is used.
- **A (DG clamp):** the strongest published idea and the best fit. In the only spiking test with and without DG (Aguiar 2006, 200 CA3 cells), CA3 overlap roughly halves. But our DG is place-driven and does not choose the memory core, so a clamp would first need DG to carry memory identity.
- **B (write mode):** weak support. 3 models with full text, none spiking at our scale; and the place-driven share above caps its effect.
- **C (allocation size):** interference depends on the share of cells two memories have in common (Gastaldi 2021, a rate model: 22% in one parameter set, 50% in another). Ours: danger's own cores share 32%, bite's 21%, and bite passes G2 while danger fails. That is consistent with a line near 22%, but it does not test it: see the Gastaldi section.
- **First diagnostics, if approved:** C first (one parameter, PC or server), then A, then B.

## Literature after the Opus check

| Topic | Meets the bar | Most useful | Tag |
|---|---|---|---|
| A, DG clamp | 2 full (Aguiar 2006, Myers and Scharfman 2011), 2 partial | Aguiar: spiking, CA3 200, DG 1,000, 16 mossy fibres per CA3 cell, DG 1% active; CA3 overlap 0.16 with DG vs 0.36 without at input overlap 0.6, and 0.33 vs 0.61 at 0.8 | FIGURE-READ, about +-0.05 |
| B, write mode | 3 with full text, 3 abstract-only | Hasselmo, Wyble and Wallenstein 1996: P >= 0.8 only with Schaffer suppression 0.575 to 0.8; Hasselmo 1991: weak suppression worse than none (1.29 at c 0, 1.13 at 0.1, 1.67 at 0.9) | VERIFIED; FIGURE-READ |
| C, allocation | 3 | Gastaldi 2021 (rate model): c_max 22% without inhibition, 50% with J0 0.5; Treves and Rolls 1991: capacity per synapse proportional to (a ln(1/a))^-1 | VERIFIED |

None of the sources counts other memories' cells wired onto a new memory with the mechanism on against off.

**Opus corrections:** our DG gives 4.06 mV per spike against a 15 mV gap to threshold, so about 4 DG spikes at once fire a resting CA3 cell. It is not a one-spike detonator, and the docstring in `cpm/circuit.py` is misleading. Chua and Tan compare two ways of choosing DG cells, not DG on against off.

## Comparison with our model

| | Ours | Aguiar 2006 | Myers and Scharfman 2011 | Hasselmo 1996 | Gastaldi 2021 |
|---|---|---|---|---|---|
| Spiking | yes | yes | no | no | no (rate) |
| CA3 cells | 8,000 | 200 | 300 | 10 E + 2 I | large, coding 0.2% |
| DG | 1,600 cells (0.2 per CA3 cell), 3.25% active, place-driven, does not pick cores | 1,000, 1% active, 16 mossy fibres per CA3 cell | 1,000 granule cells, mossy gain >= 5 needed | none | none |
| Write/recall switch | none | none | recurrents off in storage | ACh lowers Schaffer and recurrent input during writes | oscillating global inhibition |
| Memory share of CA3 | cores 3 to 5%; one ensemble 7% | patterns of 10 cells, 5% | 10% input density fails | small | 0.2% |
| Shared cells | own cores 21 to 32%, other memories at chance | similar pairs | | | up to 22% / 50% |

## What each would change (paper)

| | A: DG write clamp | B: write mode | C: allocation size |
|---|---|---|---|
| Change | During plateau windows, DG (mossy) input picks the CA3 cells that may fire, and inhibition silences the rest. DG must first carry memory identity (event plus place), not place only | During plateau windows, recurrent set-3 input scaled by (1 - c), c 0.6 to 0.8, as Hasselmo | Smaller main cores relative to their ensemble: lower salience gain, or a larger event ensemble (now 560 cells, 7% of CA3) |
| Expected on the 80% other-visit wiring | Large, if DG carries identity: non-member cells are silent during writes, near the member gate | 8 to 59% of non-member raises removed: 8 to 19% known, the rest unknown (no day-1 baseline) | None directly; it lowers own-core sharing |
| Expected on false cells, cap 12, x 0.75 | Toward the member gate (strict 0.832), not past it: same-visit memories stay | Small | Removes part of the own-other-place share: 21 of 72 for danger, 6 of 24 for bite. G2 for danger may pass if sharing falls below about 22% |
| Cost to test | Model change: DG identity plus clamp. Several runs | 1 parameter plus a window switch | 1 parameter (gain or ensemble size) |
| First diagnostic | 1 PC or server job: DG input gated by event ensemble during plateau windows, cap 12, seed 115 | 1 job, c 0.7 at cap 12, seed 115 | 2 jobs: danger gain lowered so danger@1 holds at most about 30% of its ensemble; or ensemble doubled; cap 12 member gate, seed 115 |
| Line it can reach | Adjusted, maybe; strict unlikely (same-visit memories) | Neither alone | Adjusted G2; strict no |

**MINE:** "most false cells are same-visit memories" means the strict line asks the model not to recall what happened in the same visit. That is a definition question, not a mechanism one, and it is the owner's call.

## Predictions for the first diagnostics (if approved)

| Prediction | P |
|---|---|
| C: lowering danger's main-core share brings danger's G2 to 1.25 x or below at cap 12 x 1.0 | 0.5 |
| C: it cuts danger's own-other-place false cells by at least half | 0.5 |
| B: c 0.7 cuts non-member raises by at most 30% (the bound is 8 to 59%) | 0.6 |
| A: a DG clamp keyed to the event ensemble reaches the member gate's strict precision within 0.05 | 0.25 |

## Addendum (2026-11-07): memory-level gate, Gastaldi limits

### Memory-level gate, estimated from the S12 logs (cap 12, seed 115, no run)

The member gate is **visit-level**: a pre cell counts if it had a plateau for any memory of this visit at this place. So when danger and sale happen in one visit, sale's cells may wire onto danger's plateau cells, and the same-visit false cells left under the member gate are a property of that definition, not of gating as such.

A memory-level gate asks that the pre cell had a plateau for the same memory as the post cell's plateau in this window. Same estimate method as the member gate (`a0/memgate_est.py`, `results/s12/memgate_est_s115.json`); the method overstates at cap 12 (member: recruited x 1.15, false x 1.54 against the real run), so a calibrated column is given (DERIVED).

| x 0.75, cap 12, seed 115 | Raises kept | Recruited | False | Strict precision | Adjusted precision | Same-visit false | Own other places false |
|---|---|---|---|---|---|---|---|
| No gate | 100% | 0.702 | 484 | 0.334 | 0.400 | 57.0 | 53.6 |
| Member (visit-level), estimate | 22.9% | 0.614 | 86 | 0.720 | 0.851 | 38.5 | 11.6 |
| Member, real (MG12 seed 115) | | 0.535 | 56 | 0.819 | 0.966 | | |
| **Memory-level, this place, estimate** | **19.1%** | **0.612** | **42** | **0.832** | 0.870 | **0.45** | 11.6 |
| Memory-level, this place, calibrated (DERIVED) | | about 0.53 | about 27 | about 0.89 | | | |
| Memory-level, any place, estimate | 31.2% | 0.643 | 94 | 0.705 | 0.831 | 0.88 | 49.6 |

- **The memory-level gate removes almost all same-visit false cells (38.5 to 0.45 per read) and keeps recruitment** (0.612 against 0.614 estimated).
- **Strict precision, calibrated: about 0.89, at the line.** This rests on one seed and a calibration from one gate, so it is a lead, not a result.
- **Same memory at any place is worse:** it wires the memory's other-place cores in (49.6 own-other-place false cells).
- Like the member gate, a memory-level gate uses a label (which memory the post cell's plateau belongs to). No synaptic mechanism for it is known. MODEL-ASSUMPTION.

At x 1.0, memory-level this place: recruited 0.432, false 12.2, strict 0.935 (raw estimate).

### Gastaldi 2021: what the 22% line can and cannot say

- **It is a rate model with fixed, designed weights,** not learned spiking weights. Its 22% (Fig 1E: b 100, h0 0.25, no adaptation) and 50% (Fig 3: J0 0.5, b 500, h0 0) cases differ in gain and threshold as well as inhibition (Opus check C2). So "inhibition moves the line from 22 to 50%" is not established.
- **For our two memories:** danger (32% shared between its own cores) fails G2 and bite (21%) passes. This is consistent with a line between 21 and 32%, but two points cannot place a line, and danger also differs in main-core share (59% against 41%), core size and event.
- **To test the C lead:** at least 4 to 6 memories whose own-core sharing spans about 10 to 40%, each with its own G2. That needs (1) G2 measured for every memory, not only bite and danger (a harness change: the PC1 probe for all memories, no model change), and (2) memories with large main cores, from salience gains on more groups or more exposures at one place, across 4 or more seeds. Our 9 memories today give only 2 points above 16% main-core share.

### Predictions (memory-level estimate)

| Prediction | P | Outcome |
|---|---|---|
| Removes at least half of the same-visit false cells | 0.6 | **MATCHED**, 38.5 to 0.45 |
| Recruited at least 0.05 below the member estimate | 0.5 | did not happen, 0.612 vs 0.614 |
| Estimated strict precision at least 0.85 | 0.3 | did not happen raw (0.832); about 0.89 calibrated |
