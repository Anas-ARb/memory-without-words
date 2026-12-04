# Item 14c (approved form): own-plateau priming tag, log-only tau_p sweep. Declared before looking (2026-11-08 22:00)

Approved by the review assistant at 21:10.
- **Rule (MODEL-ASSUMPTION):** a plateau of post cell p may raise q -> p only if the pre cell q itself had a plateau, for any memory, within the last tau_p before p's plateau window. The same window counts.
- **Tag:** a cell-level excitability tag from the cell's own plateau history, not a memory label.
- **Source of the plateaus:** the harness's D36a schedule.
- **Cost:** 0 EUR, PC, log-only. Nothing is run or tuned.

## Data (as in Item 14a, `a0/wrong_raises.py`)

- **Raised inputs:** final w > 1.5 x w_start, in:
  - the leak runs at eps 0.5 and 0.25 (arm g66d50, world 1001, exact stream, seeds 115 to 118). The D50 arm itself (eps 0) has no wrong raises to block, so its leaky copies are used;
  - the no-gate check (cfg66, seeds 115 to 117).
- **Right and wrong:** by the oracle rule; wrong raises are split into the 14a groups.
- **tau_p:** 30 min, 1 h, 2 h, 6 h, 1 day (simulated lived time between visit starts).
- **Block fraction:** the share of wrong raises whose pre cell was not primed at any of the post's plateau windows.
- **Kept:** the share of right raises whose pre cell was primed at a window where the raise is right.
- Both are given overall and per 14a group.

## Decision rule (the reviewer's)

- If some tau_p gives block >= 0.85 and kept >= 0.9 at eps 0.5, a pilot (option A) is declared next.
- Otherwise: report, and the reviewer records option C.

## Predictions

| Prediction | P |
|---|---|
| No tau_p reaches block >= 0.85 with kept >= 0.9 | 0.80 |
| Kept falls below 0.9 at tau_p <= 6 h (right raises often use pre cells tagged days earlier) | 0.75 |
| Never-tagged group is blocked 100% at every tau_p (by construction) | 0.95 |
| At 1 day, block is below 0.6 | 0.60 |

## Result (2026-11-08 22:05, PC, 0 EUR, 7 s, `a0/taup_sweep.py`, output `results/taup_sweep.json`)

### Summary

- **No tau_p meets block >= 0.85 together with kept >= 0.9. OUT.** By the reviewer's rule, the pilot is not run; option C applies.
- **The trade-off is sharp:**
  - Short tags (30 min to 2 h) block 0.92 to 0.96 of wrong raises, but keep only 0.58 of right raises.
  - A 1-day tag keeps 0.80 of right raises, but blocks only 0.66 (eps 0.5) or 0.49 (no gate).
- **Why kept stalls at about 0.58:** about 42% of right raises use a pre cell whose own plateau for that memory came on an earlier visit, hours to days before. A short own-plateau tag has expired by then. So in this model the right inputs of a memory are often "old" cells from earlier visits, which is what makes recall work across visits.
- **What the tag cannot block at all:** wrong raises from cells that plateaued in the same window for another memory (0.04 of wrong raises; blocked 0 at every tau_p). They are primed by definition.

### Table (eps 0.5 = g66d50 with half the wrong raises let through, seeds 115 to 118; no gate = cfg66, seeds 115 to 117)

| tau_p | Block (eps 0.5) | Kept (eps 0.5) | Block (no gate) | Kept (no gate) | Both lines? |
|---|---|---|---|---|---|
| 30 min | 0.958 | 0.576 | 0.962 | 0.594 | no (kept) |
| 1 h | 0.953 | 0.576 | 0.955 | 0.594 | no (kept) |
| 2 h | 0.919 | 0.577 | 0.904 | 0.594 | no (kept) |
| 6 h | 0.835 | 0.590 | 0.771 | 0.604 | no (both) |
| 1 day | 0.661 | 0.802 | 0.490 | 0.834 | no (both) |

**Block per 14a group at eps 0.5:**

| Group | 30 min | 6 h | 1 day |
|---|---|---|---|
| Same window | 0 | 0 | 0 |
| Same memory, tagged later | 0.998 | 0.874 | 0.686 |
| Near in time | 0.984 | 0.212 | 0.114 |
| Shared cell | 1.0 | 1.0 | 0.497 |
| Other memory, far | 1.0 | 1.0 | 0.614 |
| Never tagged | 1.0 | 1.0 | 1.0 |

- eps 0.25 gives the same picture: at 30 min, block 0.956 and kept 0.575.

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| No tau_p reaches both lines | 0.80 | TRUE | 0.04 |
| Kept below 0.9 at tau_p <= 6 h | 0.75 | TRUE (0.58 to 0.59) | 0.0625 |
| Never-tagged blocked 100% at every tau_p | 0.95 | TRUE | 0.0025 |
| At 1 day, block below 0.6 | 0.60 | FALSE at eps 0.5 (0.661), TRUE with no gate (0.49) | 0.36 |

Brier = 0.465 / 4 = **0.116**.

### What it means

- **A cell-level "recently active" tag tells recent from old, not this memory from that one.** Right and wrong inputs differ mainly in identity, not in recency. That matches 14a (timing blocks only 0.19 to 0.28) and 14b (ownership by firing is not selective).
- **For the record (option C):** a local gate in this model needs a memory-specific signal on the pre cell. The only such signal the model has is the oracle tag itself. Every label-free or timing-based stand-in tested today trades right raises for wrong ones before reaching the lines.
