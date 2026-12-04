# Item 55 (reviewer APPROVED 13 Nov 16:05 UTC; PC only, 0 EUR, no download, no email): branch-contribution cap. Declared before any code

Written 2026-11-13 23:xx PC clock. Follows Item 53 S1 (audits/2026-11-13_item53_s1_report.md): under the binary rule one learned set-3 synapse reaches 12.0 x w_start and alone crossed the branch threshold 10 x w_start.

## The piece
- Same as Item 53 (20 branches per CA3 cell, theta_b = 10, tau_b = 5 ms, branch refractory 5 ms, kick 92.6 w after 2.75 ms, random fixed placement, the linear input kept), with ONE change:
- each set-3 spike adds min(w / w_start, 1) to its branch accumulator instead of w / w_start. Learning still changes the linear drive in full; a branch counts arriving inputs, not their learned size.
- **[MODEL-ASSUMPTION]** the cap value (each synapse adds at most w_start to a branch). Not from a source. The sourced numbers stay as they are: F1331 / F1332 (Makara and Magee 2013): 20 to 40 inputs in 6 to 12 ms per thin branch for the NMDA spike; reliable at 1 to 2 ms intervals, much smaller at 5 ms.
- Flag `--dend-cap` (implies `--dend`, file tag `_ddc`). `--dend` alone stays exactly the Item 53 piece (cap at +infinity, min(x, inf) = x).

## On paper first (reviewer step 3)
- With the cap every arrival adds at most 1. The accumulator at the last of N arrivals spread evenly over T ms is the sum over i of exp(-i (T / (N - 1)) / 5).
- Minimum N to reach 10: T = 0 ms: 10; 1 ms: 12; 2 ms: 13; 4 ms: 15; 6 ms: 18; 12 ms: 26.
- So a branch needs at least 10 inputs, about 18 in 6 ms and 26 in 12 ms. That is at the low end of the sourced 20 to 40 in 6 to 12 ms. It holds for any weight the rule can reach (the cap removes the 12.0 x w_start route; Item 53 day-5 count of synapses with w / w_start >= 10: 664 in L1 + dend, now 0 can count above 1).

## Stages (each stops on failure; no retune after results)
- **S0 (0 EUR, PC, about 10 min):**
  - flag off bit-identical: 1% L1 run (w1001 s119, the Item 53 S0 setup) equals the Item 53 S0 flag-off run (arrays);
  - `--dend` alone after the edit equals the Item 53 S0 `--dend` run (arrays), so Item 53 stays reproducible;
  - `--dend-cap` 1%: clean, differs, branch-spike counts printed (new counter, totals by learning and non-learning runs).
- **S1 (0 EUR, PC, 3 jobs, about 90 min):** w1170 s117 only: IL + ddc, L1 + ddc, se + ddc, same arguments as Item 53 S1 with `--dend-cap` in place of `--dend`.
- **S2: NOT approved.** Stop after S1 and write the report.

## S1 lines (reviewer lines, plus the guard)
PASS needs all four on L1 + ddc (the reference arm with the piece):
- R1 recruited >= 0.40.
- R2 CA3 day-5 rate / old L1 (45c, 0.327 Hz by the k44 measure) within 1 / 1.5 to 1.5.
- R3 danger G2 (vs IL + ddc) <= 1.4.
- G (the owner's guard, unchanged): G2 <= 1.25 on bite and danger (vs IL + ddc).
Reported beside, not lines: se + ddc on R1 to R3; the Item 53 lines P1 to P4; G2 against the old IL; branch-spike counts.

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | S0 passes (both identities, cap run clean) | 0.85 |
| 2 | S1 PASS (R1, R2, R3 and G on L1 + ddc) | 0.25 |
| 3 | L1 + ddc recruited >= old L1 + 0.05 (0.554) | 0.15 |
