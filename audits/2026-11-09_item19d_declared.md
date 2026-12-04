# Item 19d: the DG tag combined with the label-free pieces, log-only. Declared before running (2026-11-09 03:45)

Approved by the review assistant at 03:35. PC, 0 EUR, minutes. Runs: 19b core-OFF and dose-OFF (seed 115). Script: `a0/dg_tag4.py` (uses `a0/dg_tag3.load`). Raises, right/wrong and the 14a groups as in 19c.

## Pieces (a raise passes only if every piece in the arm passes it)

- **DG tag:** q is in the top p% of CA3 by active granule input in a visit to P with event g, within tau_DG before p's plateau window. p = 3, 5, 8; tau_DG = 1 day and unlimited. **[MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells]**
- **Engram tag (14c):** q itself plateaued (any memory) in a window within tau_p = 1 day before p's window (0 <= t_n - t_m <= tau_p). This uses only the cell's own history, so it is label-free. **[MODEL-ASSUMPTION: a plateau leaves a day-long priming trace in the cell (14c)]**
- **Epoch gate (14a): this is not a label-free rule, it is the 14a upper bound.** It blocks every wrong raise in the time-overlap groups (same window, near in time) and never blocks a right raise.
  - No mechanism was specified that does this without the memory label, so this arm shows the best an ideal "when, not which" epoch signal could add.
  - **[MODEL-ASSUMPTION and optimistic bound: an epoch signal that separates time-adjacent memories perfectly.]**

## Arms

1. DG tag alone.
2. DG tag AND epoch bound.
3. DG tag AND engram tag.
4. All three.

## Line

DG7: block >= 0.90 and kept >= 0.9. Reported per arm, p and tau_DG: block, kept, and block per 14a group.

## Predictions

| Prediction | P |
|---|---|
| Arm 3 (DG + engram, label-free) passes DG7 on core-OFF at some setting | 0.25 |
| Arm 2 (DG + epoch bound) passes DG7 on core-OFF | 0.75 |
| Adding the engram tag raises block by >= 0.05 at the same p | 0.50 |

## Result (2026-11-09 03:50, log-only, seconds, 0 EUR; results/i19/*/dg_tag4.json)

### Summary

- **No label-free combination passes DG7. The best is within 0.01 of the line on block:**
  - DG tag (top 5%, unlimited) AND engram tag (1 day): dose-OFF block 0.892 / kept 0.924; core-OFF 0.865 / 0.869.
  - For the core-matched arm, the best with kept >= 0.9 is top 8%: 0.813 / 0.924.
- **The arms that pass all use the 14a epoch bound, which is optimistic and not a rule:**
  - DG + epoch, top 5% unlimited, core-OFF: 0.924 / 0.905 PASS.
  - All three, top 8% unlimited: core-OFF 0.960 / 0.924 PASS; dose-OFF 0.967 / 0.951 PASS. dose-OFF top 5% also passes at 0.975 / 0.924.
  - So a real time-separating signal is the missing piece, if one can be found that works without the label.
- **The engram tag adds block at a small kept cost:** at top 5% unlimited, block +0.067 (core) and +0.099 (dose), kept -0.036 / -0.028.
- Model assumptions: LEC-like event input and mossy-drive plateau choice (the DG tag); a day-long priming trace after a plateau (the engram tag); a perfect epoch signal (the epoch arm, a bound only).

### Table (top p%, tau_DG unlimited; block / kept; line 0.90 / 0.9)

| Arm | core-OFF p 3 | core-OFF p 5 | core-OFF p 8 | dose-OFF p 3 | dose-OFF p 5 | dose-OFF p 8 |
|---|---|---|---|---|---|---|
| 1 DG alone | 0.864 / 0.797 | 0.798 / 0.905 | 0.718 / 0.963 | 0.859 / 0.885 | 0.793 / 0.952 | 0.716 / 0.980 |
| 2 DG + epoch bound | 0.952 / 0.797 | **0.924 / 0.905 PASS** | 0.889 / 0.963 | 0.930 / 0.885 | 0.890 / 0.952 | 0.844 / 0.980 |
| 3 DG + engram (label-free) | 0.909 / 0.760 | 0.865 / 0.869 | 0.813 / 0.924 | 0.922 / 0.857 | 0.892 / 0.924 | 0.860 / 0.951 |
| 4 all three | 0.983 / 0.760 | 0.973 / 0.869 | **0.960 / 0.924 PASS** | 0.983 / 0.857 | **0.975 / 0.924 PASS** | **0.967 / 0.951 PASS** |

tau_DG of 1 day gives a slightly higher block and a lower kept at every setting (full table in the json).

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| Arm 3 passes on core-OFF | 0.25 | FALSE (best 0.813 / 0.924) | 0.0625 |
| Arm 2 passes on core-OFF | 0.75 | TRUE (0.924 / 0.905) | 0.0625 |
| Engram tag adds >= 0.05 block at the same p | 0.50 | TRUE (+0.067 / +0.099 at p 5) | 0.25 |

Brier = 0.375 / 3 = **0.125**.

### Setting carried to Item 20 (core-matched arm)

- The label-free gate is DG top 8% (tau unlimited) AND engram tag (1 day). On core-OFF this gives 0.813 / 0.924, the best label-free block with kept >= 0.9.
- (A) uses it as a hard gate. (B) uses the soft gain g = 0.1, 0.25, 0.5 on the pairs it would block.
