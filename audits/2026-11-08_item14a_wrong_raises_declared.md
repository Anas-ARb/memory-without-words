# Item 14a: where do the wrong-memory raises come from? Log-only, 0 EUR, PC. Declared before looking (2026-11-08)

Approved in Item 14, and started in parallel with line 8b as the reviewer asked (20:15). Shares only. No tuning.

## Source files (no g66d50 no-gate run with keep files exists)

- **Primary: Item 10 leak runs, arm g66d50 with the memory gate at eps 0.5 and 0.25,** world 1001, exact stream, seeds 115 to 118 (`leak_cloud/full/leak`). At eps e, each wrong-memory raise candidate passes with probability e, drawn at random. So the wrong raises present are a random sample of what the no-gate arm would raise in that network.
- **Check: no-gate arm cfg66 (danger gain 6.6), cap 12,** noise stream, seeds 115 to 117 (`w1c`). This is the true no-gate case at a different gain.
- **Classifier check: eps 0 (the oracle gate),** seeds 115 to 118. Wrong raises there must be about 0. If more than 2% of strong inputs come out wrong, the classifier is wrong and the result is not reported.

## Definitions

- **Raised input:** a set-3 synapse with final w > 1.5 x w_start (keep.npz; the "strong" measure of `a0/g2_split.py`).
- **Plateau events:** from the D36a log. Each window n, at place P and time t_n (that visit's start), lists for each event group g the cells that plateaued.
- **Right:** the post cell p plateaued for (g, P) in some window n, and the pre cell q was tagged for (g, P) in window n or earlier. That is the oracle gate's rule.
- **Wrong:** every other raised input. Each wrong input is put in the first group that fits, in this order:
  1. **same window:** q plateaued in the same window as p's plateau, for another memory of that visit (time overlap, the "when, not which" case);
  2. **same memory, later:** q was tagged for p's (g, P), but only in a later window (an order problem, not identity);
  3. **near in time:** q plateaued in another window within 6 h of p's plateau (REUSE_TAU, Cai 2016);
  4. **shared cell:** q is tagged for 2 or more memory-places;
  5. **other memory, far in time:** q is tagged only for other memories, more than 6 h away;
  6. **never tagged:** q never plateaued.

## Reported

- The share of each group among wrong raises, per run set.
- The wrong share of all raised inputs.
- What a global "when, not which" epoch gate could block: groups 1 + 3, the time-overlap share. That is the review assistant's question.

## Predictions

| Prediction | P |
|---|---|
| Classifier check: eps 0 gives <= 2% wrong | 0.80 |
| Time overlap (groups 1 + 3) carries >= 0.5 of wrong raises (eps 0.5) | 0.45 |
| Same window (group 1) alone carries >= 0.3 | 0.50 |
| Never-tagged pre cells (group 6) carry >= 0.2 | 0.35 |
| The no-gate check (cfg66) gives the same leading group as eps 0.5 | 0.70 |

## Result (2026-11-08 20:50, PC, 0 EUR, 8 s, `a0/wrong_raises.py`, output `results/wrong_raises.json`)

### Summary

- **A "when, not which" epoch gate can block only about a fifth to a quarter of the wrong-memory raises:** 0.19 at eps 0.5 and 0.28 in the true no-gate run, against the 0.90 the adjusted line needs. So timing alone cannot replace the memory label. **OUT** for the epoch-gate idea on its own.
- **The largest single source is pre cells that never plateaued at all:**
  - 0.41 of wrong raises at eps 0.5, and 0.22 with no gate.
  - A label-free rule ("a raise needs a pre cell that has ever plateaued") would block these.
  - Together with the epoch gate that is about 0.60 / 0.50, still short of 0.90.
- **The rest needs memory identity:**
  - pre cells tagged only for other memories, far in time: 0.29 / 0.35;
  - shared cells: 0.08 / 0.13;
  - same memory, but tagged later: 0.03 / 0.03.
- **Classifier check IN:** eps 0 (oracle gate) gives 0 wrong of 17,300 raised inputs.

### Table (raised = final w > 1.5 x w_start; shares of the wrong raises)

| Group | eps 0.25 (g66d50, 4 seeds) | eps 0.5 (g66d50, 4 seeds) | No gate (cfg66, 3 seeds) |
|---|---|---|---|
| Wrong share of all Q6b-raised inputs | 0.521 | 0.680 | 0.791 |
| 1. Same window (another memory of the same visit) | 0.042 | 0.039 | 0.035 |
| 2. Same memory, tagged later | 0.029 | 0.027 | 0.031 |
| 3. Near in time (other window within 6 h) | 0.126 | 0.155 | 0.243 |
| 4. Shared cell (tagged for >= 2 memory-places) | 0.077 | 0.083 | 0.129 |
| 5. Other memory, far in time | 0.268 | 0.291 | 0.345 |
| 6. Pre never tagged | 0.458 | 0.405 | 0.217 |
| **Time overlap (1 + 3): what an epoch gate could block** | **0.169** | **0.194** | **0.278** |
| Never tagged + time overlap (label-free rules together) | 0.627 | 0.599 | 0.495 |

- Counts: eps 0.5 has 39,122 wrong and 18,436 right; no gate has 73,388 wrong and 19,441 right. No raised input lacked a post plateau.
- The no-gate run differs from eps 0.5 in two ways: a higher danger gain (6.6) and the noise stream. With no gate the raised cores grow and fire more, so more raises come from tagged cells of other memories and fewer from never-tagged cells.

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| Classifier check: eps 0 gives <= 2% wrong | 0.80 | TRUE (0%) | 0.04 |
| Time overlap >= 0.5 of wrong (eps 0.5) | 0.45 | FALSE (0.194) | 0.2025 |
| Same window alone >= 0.3 | 0.50 | FALSE (0.039) | 0.25 |
| Never tagged >= 0.2 | 0.35 | TRUE (0.405) | 0.4225 |
| No-gate check has the same leading group as eps 0.5 | 0.70 | FALSE (other-memory-far vs never-tagged) | 0.49 |

Brier = 1.405 / 5 = **0.281**.

### What it means for 14b

- **Wrong raises are mostly not a timing problem.** Inputs from other memories' cells, active hours or days apart, make up 0.29 to 0.35, and the never-tagged inputs need no timing to block. So the branch gate of 14b, which gives each memory its own branch through allocated ownership, is the right kind of test.
- **A cheap label-free part exists:** "pre must have plateaued" removes 0.22 to 0.41 at no identity cost. 14b's ownership rule includes it by construction, since a synapse gets a branch only when its pre cell fires there during a plateau window.
