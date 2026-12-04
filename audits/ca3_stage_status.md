# CA3 stage status on L1 (2026-11-10, Item 33a)

The reference arm is **L1**: DG-chosen cores at 1.7 x the dose, the label-free gate (DG tag top 5% AND engram tag 1 day AND group argmax K6), and **CA3i to CA3 x 2.0** (`--w-ca3i-ca3 6.0`). It was adopted after 30b and 31. K6 (CA3i x 1.5) is kept as a column. The earlier page, audits/2026-11-09_ca3_stage_status.md, stays as the K6-era record with arms A, B and C.

Seed sets:
- **L1:**
  - world 1001: 119, 125, 126 (30b) and 127, 128 (31);
  - world 1170: 116, 117 (30b) and 119, 120 (31);
  - line 8: the same 9 seeds (32).
- **K6:** world 1001 115 to 128 across Items 25, 26, 29, 30b and 31; world 1170 115 to 122 (27b) and 119, 120 (31).

All runs: 5 lived days, 50% cue read at x 0.75, exact stream, no oracle anywhere.

## The 10 checklist lines

| # | Line | L1 (reference) | K6 (on record) |
|---|---|---|---|
| 1 | Form: cores in the band | **PASS**: cores 218 to 256 (bite) and 270 to 313 (danger) cells, 9 seeds; the same factor as the earlier PASS (212 to 259) | PASS |
| 2 | Stability: no runaway over 5 days | **PASS** on level: CA3 day 5 / day 2 is 1.01 to 1.11; day-5 rate 0.317 to 0.349 on 9 seeds. G3 not computed | PASS on level; G3 not computed |
| 3 | Control: g1 quiet | **PASS**: 2 of 2 (30b s119 recruited 0.050; 32 under the strong recall dose 0.047) | PASS (4 of 4, Item 26; 2 of 2, Item 29 mixed) |
| 4 | Specificity: G1 and G2 IN | **PASS**: G1 18 of 18, G2 18 of 18 (9 seeds, both worlds; G2 max 1.11) | **FAIL**: G2 14 of 18 on the same seeds (max 1.89); line-9 world G2 3 of 8 |
| 5 | Recall: recruited >= 0.5 and strict >= 0.9 | **PASS**: world 1001 (5 seeds) 0.571 / 0.917; all 9 seeds 0.532 / 0.932; false strict 15.0 | PASS: 0.609 / 0.908 (6 seeds); 0.646 / 0.914 (121 to 124) |
| 6 | Recall adjusted plus G1 to G3 | **PROVISIONAL**: adjusted 0.982, G1 and G2 IN; G3 not computed | FAIL (G2) |
| 7 | Add: later-visit cells recalled (gap <= 0.10) | **FAIL**: gap 0.130 (30b) and 0.150 (31); older cells recalled more | FAIL: 0.156 (27a), 0.185 (121 to 124) |
| 8 | Update on recall | **FAIL, CLOSED as a documented trade-off** (32, 33b). Dose-response over the control: P (10 cells) +0.002, B (30) +0.005, A (69) +0.018; all under 0.03. G2 is 16 to 17 of 18 at every dose; w1001 s125 danger is OUT even with no plateau. Strict and the other memory are unchanged at every dose | FAIL (27b): +0.006, G2 10 of 12 |
| 9 | Lines 5 and 6 on a second world (1170) | **FAIL on recall only**: mean recruited 0.483 (s116 0.404, s117 0.504, s119 0.538, s120 0.486); strict 0.951, adjusted 0.984, G1 and G2 8 of 8 IN. g1 not run on world 1170 | FAIL: G2 3 of 8 and K5's g1 leak (27b) |
| 10 | Gate signal from a modelled source | **PROVISIONAL**: the label-free gate gives strict 0.932, above the oracle arm's 0.914, with no oracle. The checklist's raise-blocking accuracy (>= 97%) is not measured directly | PROVISIONAL (0.908) |
| | **Score** | **5 of 10 firm PASS** (lines 1 to 5); **7 of 10** counting the PROVISIONAL lines 6 and 10 | **4 of 10 firm** (1, 2, 3, 5); 5 with line 10 |

How it is computed: each line counts once. PASS = 1; FAIL = 0; PROVISIONAL is shown separately.

## Reading
- **L1 closes the place guard (G2) that held back every arm before it, oracle arms included.**
  - It passes specificity and recall on 9 seeds of two worlds, with no oracle.
  - The cost is recall: about 0.53 against K6's 0.57 to 0.65.
- **Lines 7, 8 and 9 remain:**
  - **Line 7:** a recency bias the other way (older cells recalled more). It is stable across seed sets and arms; the mixed-K rule (Item 29) did not fix it.
  - **Line 8:** a documented trade-off; a dose with a measurable gain costs G2. 33b tests one intermediate dose before closing it.
  - **Line 9:** fails on world-1170 recall alone (0.483). The place guard and precision pass there.
- **What is a model assumption** is unchanged from the 2026-11-09 page, plus CA3i x 2.0 (Item 30b; a model parameter, 3.0 -> 6.0).

## Brier (33a)

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| L1 scores at least 6 of 10 firm PASS | 0.55 | 0 (5) | 0.303 |
| Line 9 FAILS on L1 on recall alone | 0.55 | 1 (0.483) | 0.203 |
| Line 1 PASSES on L1 | 0.85 | 1 | 0.023 |

Mean 0.176.
