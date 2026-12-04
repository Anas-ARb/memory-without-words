# Combined check, Part 1 report (reference, 0 EUR)

Written 2026-11-12 06:54 (PC clock). Declared at 06:53 in audits/2026-11-12_combined_check_declared.md, before scoring.
Data: the 45c reference, 9 seeds (bit-identical to the 44b reference). Scores: audits/scores/2026-11-12/combined_dg.json, k45c.json; add_split2 output below.

## Verdict: every open line stays open. The values reproduce Items 31 and 41 to the digit: the reference has not moved.

| Line | Value (mean +- SE) | Rule | Result | Earlier |
|---|---|---|---|---|
| CA3 7 (add) | gap 0.139 +- 0.023; rec_later 0.460 +- 0.021 (9 seeds). World 1001: gap 0.133, later 0.501. World 1170: gap 0.145, later 0.409 | later >= 0.5 and abs gap <= 0.10 | **FAIL** (OUT) | Item 31 gap 0.150. Now -0.5 SE from it (IN, prediction 2) |
| CA3 8 (update on recall) | carried | | **closed, trade-off** | Item 33b |
| CA3 9 (world 1170) | recruited 0.483 +- 0.028 (0.404, 0.504, 0.538, 0.486); strict 0.951 | recruited >= 0.5 and strict >= 0.90 | **FAIL on recall only** (OUT) | Item 31: the same 4 values |
| CA1 line 4 | carried: r_B 0.485 vs g1 0.516 | above g1 by > 2 SE | **FAIL** (not re-run, 0.52 EUR item if wanted) | Item 35c |
| DG D1 | GC active 16.6 +- 0.1% (9 seeds) | 2 to 10% | **FAIL** (OUT) | Item 41: 16.6% |
| DG D5 | unrelated J 0.109 vs chance 0.0935 (+0.016) | <= chance + 2 SE | **FAIL** (OUT) | Item 41: 0.109 vs 0.093 |
| DG D7 | world 1170: D1 16.6%, D5 0.109 vs 0.0945 | D1 to D5 on world 1170 | **FAIL** (D2, D2b, D3, D4 pass there) | Items 41, 42a, 43a |

- **DG lines passing on the reference (for the record):** D2, D2b, D3, D4 and D6. The permuted controls fail D2, D2b and D4, so those passes are real.

## Brier (7 predictions)

| # | Prediction | P | o | (P - o)^2 |
|---|---|---|---|---|
| 1 | CA3 7 passes | 0.05 | 0 | 0.0025 |
| 2 | CA3 7 gap within 2 SE of 0.150 | 0.60 | 1 | 0.1600 |
| 3 | CA3 9 passes | 0.10 | 0 | 0.0100 |
| 4 | D1 | 0.05 | 0 | 0.0025 |
| 5 | D5 | 0.05 | 0 | 0.0025 |
| 6 | D7 | 0.05 | 0 | 0.0025 |
| 7 | All open lines stay open | 0.85 | 1 | 0.0225 |

- Sum 0.2025 / 7 = **Brier 0.029**.

## Conservative choices
- CA1 line 4 is carried from Item 35c, not re-measured. Whether Item 35c's arguments are bit-identical to today's reference is not checked (stated in the declaration).
- dg_sep read unchanged copies of the keep files under L1_* and L1w_* names.

## What the model reaches (the documented state, for the owner)
- **CA3 (lines 1 to 5 firm, 6 and 10 provisional):** it stores and recalls memories at about 0.54 recruited, with strict precision 0.93.
- **Open as documented limits:**
  - later-visit cells are recalled less (line 7);
  - recall-time updating is a trade-off (line 8);
  - the second world recalls at 0.48 (line 9).
- **CA1:** lesion-dependent and memory-specific. It does not carry completion as a pattern (line 4).
- **DG:** separation, repeat stability and specificity (D2 to D4, D6) hold. It is too dense (16.6%), and unrelated inputs sit above chance (D1, D5, D7).
- **Tried and closed:** DG K (43a), CA2 (44b), CA3 selective inhibition (45c). Lateral inhibition (45d) is running.
- **Part 2:** only if a 45d arm passes.
