# S12 (no gate, cap 12), membership literature, and a local membership signal on paper (2026-11-07)

0 EUR, PC, keep on. No model change. Literature: `audits/2026-11-07_membership_literature.md` (Opus check `audits/2026-11-07_membership_overlap_check.md`), `audits/2026-11-07_encoding_gating_dg_literature.md` (check `audits/2026-11-07_gating_dg_check.md`), `audits/2026-11-07_ca3_overlap_data.md`. Readout line: `audits/2026-11-07_readout_line.md`.

## Summary

- **Without a gate, cap 12 recruits but floods:** x 0.75 recruited 0.691, strict precision 0.333, adjusted 0.397, 484 false cells.
- **Members still fire harder, but less clearly at cap 12:** AUC 0.776, OUT against 0.80 (cap 8: 0.83).
- **Measured burst estimate replaces the paper one, and the paper one was off:** T 1.5 at x 0.75 is recruited 0.485 and precision 0.566 from the S12 logs, against 0.37 and 0.77 on paper. Recruited is 0.115 higher, precision 0.20 lower.
- **The estimate method is weaker at cap 12:** for the member gate on seed 115 it gives 0.614 and 0.720, against 0.535 and 0.819 measured. At cap 8 it was within 0.04.
- **No local membership signal found that comes near the member gate.** The 3 published examples carry membership as postsynaptic excitability, and that gives more sharing between memories, not exclusion. CA3 excitability after learning was not detected at 3 h.
- **On paper:** the best local candidate is a membership carried by each cell's own event input (set 2, which is not plastic today, so this part is new), plus a burst gate. It can only be bounded, not estimated: between the burst gate alone and the member gate.

## S12 measured, seed 115, cap 12, no gate

| | Recruited | Strict precision | Adjusted precision | False strict | False adjusted | Allowed |
|---|---|---|---|---|---|---|
| x 1.0 | 0.512 IN | 0.400 OUT | 0.475 OUT | 322 | 240 | 25 |
| x 0.75 | 0.691 IN | 0.333 OUT | 0.397 OUT | 484 | 381 | 27 |
| Member gate, real, seed 115, x 0.75 | 0.535 | 0.819 | 0.966 | 56 | 6.5 | 24 |

Near-plateau trace peak: members median 1.55, p90 3.29; non-members 0.74, 1.55. AUC 0.776. Kept at T 1.0: members 73%, non-members 35%; at T 1.5: 53% and 11%.

## Burst gate: measured estimate against paper, cap 12

| | Recruited | Strict precision | False | Adjusted precision |
|---|---|---|---|---|
| T 1.0, x 0.75, from S12 logs | 0.605 | 0.409 | 329 | 0.496 |
| T 1.0, x 0.75, paper | 0.49 | 0.64 | 118 | |
| T 1.5, x 0.75, from S12 logs | 0.485 | 0.566 | 159 | 0.668 |
| T 1.5, x 0.75, paper | 0.37 | 0.77 | 58 | |
| T 1.5, x 1.0, from S12 logs | 0.304 | 0.714 | 74 | 0.808 |
| T 1.5, x 1.0, paper | 0.26 | 0.85 | 33 | |

The paper estimate scaled cap 8 ratios and missed by 0.04 to 0.12 on recruited and 0.14 to 0.23 on precision.

**Calibration (seed 115, member gate):** estimate over measured is 0.614 / 0.535 = 1.15 on recruited and 86 / 56 = 1.54 on false cells. DERIVED, applying it to burst T 1.5 at x 0.75: recruited about 0.42, false about 103, strict precision about 0.66. One seed and one gate, so this is rough.

## Membership literature, after the Opus check

- **3 meet the bar:** Kastellakis, Silva and Poirazi 2016; Sehgal 2025; Delamare, Tome and Clopath 2024, which has a real on/off test (excitability held fixed: no overlap forms, Fig 7c). O'Donnell is borderline.
- **All three carry membership as postsynaptic excitability, and its effect is more sharing between memories close in time, not exclusion.**
- None gates presynaptic cells by membership, and none is a spiking recurrent model that does this (NOT FOUND).
- **CA3 data:** no excitability difference at 3 h (2.64 +- 0.65 vs 3.59 +- 0.62 Hz, p 0.51, Cupolillo 2025).

## Encoding gating and DG, after the Opus check

- **Encoding-phase gating:** 4 meet the bar, none confirmed spiking, none counts other memories' cells. Hasselmo 1991 Fig 4, read by eye: 1.29 at no suppression, 1.13 at weak, 1.67 at strong, so weak suppression is worse than none. Kim and Kim 2025 states a gate but never tests it off.
- **DG sparsity:** 4 meet the bar, none counts CA3 core overlap. In Chua and Tan 2017 the DG change raised engram cells and did not lower off-engram cells.

## CA3 overlap data, after the Opus check

- Rat CA3, two different rooms: overlap at chance (ratio about 1.1). Same room twice: 84% of an ensemble, DERIVED, assuming 18% active.
- **Ours:** cued cells in another core are about 3.3 x chance, mostly the memory's own cores at other places (about 12 to 13 x chance). The earlier "14% union matches chance" is withdrawn.
- No CA3 engram-tag overlap against chance for two memories was found.

## Design on paper: a local membership signal

**Idea:** a cell's plateau would also strengthen its set-2 inputs (event cells to CA3). So on the next visit with the same event, that cell gets more event drive and fires harder. Membership is then carried by the cell's own event input, and a burst threshold at the synapse can read it. Both parts are local. The excitability literature points the same way, a member firing harder later, but it also warns that this shares cells with memories close in time.

**Correction while writing:** set 2 is not plastic in these runs. Its pair STDP is off (`q5_set2_pstdp_off`), and the sleep check found 0 set-2 changes. So today members fire harder for another reason, probably their strong recurrent inputs from each other, not a learned event input. Part (1) is new, not a reuse.

**Parts:** (1) a plateau potentiates set-2 inputs from the active event cells onto the plateau cell (new, MODEL-ASSUMPTION); (2) the Q6b test asks for a trace peak of at least T, as the burst gate.

**Why I can't estimate it yet:** the estimate method reads existing logs, and no log has stronger set-2 learning. It can be bounded:

| Cap 12, x 0.75 | Recruited | Strict precision | Basis |
|---|---|---|---|
| Lower bound: burst T 1.5 alone | about 0.42 to 0.49 | about 0.57 to 0.66 | S12 estimate, raw and calibrated |
| Upper bound: member gate | 0.537 | 0.832 | MG12 real, 4 seeds |

Neither bound passes strict. The upper bound passes adjusted on recruited and precision but fails G2 on danger.

**Tested as a stand-in, paper:** pre in the event ensemble of a memory in this visit, at cap 12 x 0.75: recruited 0.695, precision 0.538. Ensemble alone is far too loose: non-members are in an ensemble 46% of the time.

**Risk, from the literature:** excitability shared across close-in-time memories adds sharing. Danger's G2 failure already comes from its own other-place cores.

**If approved:** this needs a model change (a set-2 learning factor and a trace threshold), so it needs your approval. A first test would be 1 PC job at cap 12 with a sweep of the set-2 factor, then a wave.

## Predictions

| Prediction | P | Outcome |
|---|---|---|
| Ungated cap 12 x 0.75 recruited at least 0.5 | 0.6 | **MATCHED**, 0.691 |
| Its strict precision at most 0.6 | 0.7 | **MATCHED**, 0.333 |
| Member against non-member AUC at least 0.80 | 0.7 | **MISSED**, 0.776 |
| Burst T 1.5 recruited within 0.05 of the paper estimate | 0.4 | **MISSED**, +0.115 |
| Search finds at least 3 examples meeting its bar | 0.3 | **MATCHED**, 3 |
