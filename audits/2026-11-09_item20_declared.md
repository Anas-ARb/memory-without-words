# Item 20: learning runs with the DG-tag gate in place of the oracle. Declared before running (2026-11-09 04:00)

Approved by the review assistant at 03:35, to start right after 19d. PC, 0 EUR, no server. **[MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells; a day-long priming trace after a plateau.]**

## Build (`a0/dgt.py`, flag `--dg-gate hard|soft:G`, needs `--dg-instruct`; off = identical)

- **DG tag:** in each plastic window (one visit with events at P), the top 8% of CA3 by active granule inputs is tagged for every event group of the visit at P. Tags persist, so tau is unlimited.
  - Activity comes from the window's DG probe (`a0/dgi.py`, 6 s, plasticity off). The 19d log-only score used the whole visit's granule counts, so this is a close stand-in rather than the same signal.
- **Engram tag:** the pre cell plateaued (any memory) within 1 day before, this window included.
- **Rule:** a raise q -> p for p's group-g plateau passes if q is DG-tagged for (g, P) and engram-tagged.
  - hard: other raises are blocked, through the existing `gate_fn` hook.
  - soft:G: other raises are scaled by G, through a new `gain_fn` hook in `a0/q6b.py` that scales only increases. It is None in every other run.
- Files touched: `a0/dgt.py` (new), `a0/dgi.py` (exposes the probe activity), `a0/q6b.py` (the hook), `a0/d45.py` and `a0/d47.py` (flag, tag `_dgg...`).
- The 19d log-only setting for this gate, on core-OFF: block 0.813, kept 0.924.

## Arms (g66d50, cap 12, TC s3, cue30, PC1, RP, iLTD, `--dg-e3 --dg-instruct core:1.7`, world 1001, 5 days, exact stream, seed 115)

| Arm | Gate |
|---|---|
| A | `--dg-gate hard` |
| B1 | `--dg-gate soft:0.1` |
| B2 | `--dg-gate soft:0.25` |
| B3 | `--dg-gate soft:0.5` |
| g1 | `--cf g1 --ref-arm g66d50 --dg-gate hard` (g1 quiet control) |

- 5 jobs: 3, then 2, on the PC (the 3-job rule): about 2 x 100 min = 200 min. Free memory 8.7 GB.
- A 1-day full-scale check of hard and soft:0.25 must show the gate counters moving with no traceback.

## Lines (seed 115, x 0.75, f 0.5; as 19b)

- **Recall and precision:** recruited >= 0.5 and strict >= 0.9 (adjusted beside).
- **Safety:** G1 and G2 <= 1.25 x IL; CA3 per day within 2 x D50 (runaway check); no traceback.
- **g1 quiet:** recruited <= 0.10, false strict <= 20.
- **References:** core-ON (oracle gate) 0.828 / 0.916; core-OFF (no gate) 0.884 / 0.281.

## Predictions

| Prediction | P |
|---|---|
| A (hard): strict >= 0.9 | 0.15 |
| A (hard): strict >= 0.6 | 0.45 |
| A: recruited >= 0.5 | 0.65 |
| Some soft arm passes recruited >= 0.5 and strict >= 0.9 | 0.10 |
| Strict precision rises monotonically as G falls (0.5 -> 0.1 -> hard) | 0.70 |
| CA3 stays within 2 x D50 on every day in A | 0.60 |
| g1 control quiet | 0.70 |

## Result (2026-11-09 05:10; PC 03:28 to 05:07 by the PC clock = 99 min, about half the 200 min estimate; 0 EUR; results/i20, scored by the score19b pattern)

### Summary

- **Item 20 FAILS.** No label-free gate arm reaches strict >= 0.9. The hard DG-tag gate (A) is the best, at recruited 0.812 / strict 0.674 (x 0.75). That is up from 0.281 with no gate, but well below the oracle gate's 0.916.
- The soft gains are worse, and get worse as G grows: 0.577 (G 0.1), 0.309 (G 0.25), 0.288 (G 0.5). At G 0.25 and above they are no better than no gate.
- The hard gate holds CA3 within 2 x D50 on every day (max 1.37), but G1 and G2 each pass on only 1 of 2 memories (G2 4.48 on the second).
- The g1 control is not quiet at x 0.75: recruited 0.074 (IN), but false strict 25.25 (OUT, line 20). At x 1.0 it gives 0.041 / 12.75.
- No traceback in any job. The gate acted in 38 of 38 plastic windows and tagged 8% of CA3 each time.

### Table (seed 115, x 0.75, f 0.5)

| Arm | Recruited | Strict | Adjusted | False strict | CA3 x D50 by day | G1 | G2 |
|---|---|---|---|---|---|---|---|
| core-ON (oracle, ref) | 0.828 | 0.916 IN | 0.983 | 20.25 | 1.02 1.07 1.23 1.21 1.21 | 0.70 0.45 IN | 1.09 0.89 IN |
| core-OFF (no gate, ref) | 0.884 | 0.281 OUT | 0.320 | 623.75 | 1.06 1.30 2.40 3.66 3.27 | 8.50 6.02 OUT | 13.76 14.68 OUT |
| A hard | 0.812 IN | 0.674 OUT | 0.871 | 126.5 | 1.26 1.07 1.23 1.34 1.37 IN | 1.33 0.82 (1/2) | 1.11 4.48 (1/2) |
| B1 soft 0.1 | 0.837 IN | 0.577 OUT | 0.726 | 184.0 | 1.02 1.09 1.26 1.46 1.56 IN | 1.93 1.27 OUT | 1.47 6.35 OUT |
| B2 soft 0.25 | 0.838 IN | 0.309 OUT | 0.367 | 502.5 | 1.03 1.08 1.41 1.95 1.93 IN (near) | 4.76 3.62 OUT | 6.53 7.61 OUT |
| B3 soft 0.5 | 0.877 IN | 0.288 OUT | 0.332 | 585.25 | 1.24 1.14 1.83 2.60 2.49 OUT | 7.39 5.08 OUT | 9.80 11.07 OUT |
| g1 control (hard) | 0.074 IN | | | 25.25 OUT | | | |

The strict ranges over cue sets: A 0.58 to 0.76, B1 0.52 to 0.64. Seed 115 only, so no SD.

### Reading

- The log-only 19d setting (block 0.813, kept 0.924 on core-OFF) predicted that about 19% of wrong raises leak. In the learning run, these leaks compound: each leaked raise strengthens a wrong pair, which drives more off-memory CA3 activity in later windows. That lowers strict from about 0.9 to 0.674.
- A soft gain lets every untagged raise through at G times its size, and with about 1.17 M raises checked against 27.7 k passed (2.4%), even G 0.1 lets through, roughly and assuming equal raise sizes, about 4 times the passed raise mass (0.1 x 1.15 M = 115 k vs 27.7 k). So soft gating is no use here at these G values.
- The window probe here is 6 s of DG activity, where the 19d score used the whole visit. This is a known stand-in difference, not yet measured.

### Brier

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| A strict >= 0.9 | 0.15 | 0 | 0.0225 |
| A strict >= 0.6 | 0.45 | 1 (0.674) | 0.3025 |
| A recruited >= 0.5 | 0.65 | 1 | 0.1225 |
| Some soft arm passes | 0.10 | 0 | 0.0100 |
| Strict rises monotonically as G falls | 0.70 | 1 (0.288, 0.309, 0.577, 0.674) | 0.0900 |
| CA3 within 2 x D50 every day in A | 0.60 | 1 (max 1.37) | 0.1600 |
| g1 control quiet | 0.70 | 0 (false strict 25.25) | 0.4900 |

Mean = 1.1975 / 7 = 0.171.

### Next levers (for the reviewer)

1. The hard gate with a stricter tag, top 5% instead of 8% (19d: dose-OFF 0.892 / 0.924 at top 5%), as one PC job (about 50 min).
2. Use the whole-visit DG counts for the tag instead of the 6 s probe, to match 19d's signal.
3. Add the label-free part of the near-in-time leak block (40% of 19c leaks) as its own mechanism. This needs a model change and the reviewer's approval.

(b), core-ON on seeds 116 to 118 plus the g1 controls, starts now as approved.
