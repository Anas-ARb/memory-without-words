# Item 47a: which gate condition blocks the missed cells' cue-to-rest raises. Declared before any logging run or scoring

Written 2026-11-12 (PC clock, see AGENT_LOG). Approved in OWNER_QUEUE ("ITEM 47a APPROVED", 0 EUR log-only; a log-only flag run on 3 seeds is allowed, cap EUR 0.40).

## Can the saved logs separate the conditions? No (checked)
The gate (a0/dgt.py, `hard:p5:g6`) passes a raise q -> p in a plastic window, for p plateauing for group g at place P, only if all three hold:

| # | Condition | Rebuildable from saved files? |
|---|---|---|
| C1 | q is in the top 5% DG-tag of (g, P), cumulative over visits | **no**: needs each window's 6 s DG probe activity, not saved |
| C2 | q has the group argmax for (g, P) with >= 6 granule inputs (gK6) | **no**: needs each window's whole-window DG probe, not saved (visit_counts_dg is the lived activity, not the probe) |
| C3 | q plateaued within the last day (engram tag) | yes (d36a log dg_cells and window times) |

- Two of three cannot be separated, so the rule cannot be applied from saved files.

## The logging change (the cheapest that can)
- **Env var `NEURA_DGT_LOG=<dir>`, read in a0/dgt.py.** When set, every gate check records per synapse:
  - pre and post;
  - the window index;
  - hit, meaning post is plateauing for some group of the window;
  - C1, C2 and C3 for pre, each evaluated over the groups where post is plateauing.
- One npz is written per job at exit.
- **Unset means nothing changes.** Set, it only reads arrays the gate already computed: no rng call, no state change, so the results must be bit-identical. No file-name change.
- **1% check on the PC:** reference L1 args at 1%, with and without the env var. Every output file except the new npz must be bit-identical (a0.bitid_cmp).
- **Run:** reference L1 args plus the env var, world 1001, seeds 119, 125, 126, on one cpx62, 3 jobs at once.
  - The results must reproduce the 45c reference recall exactly (bit-identity of keep files checked on the PC).
  - Tripwires are not needed: the model is unchanged.
  - The new stop guards are active.
- **Cost:** 51 min jobs + 25 boot/setup/fetch = 76 min = 1.27 h x 0.2452 = **0.31 EUR** (cap 0.40). JOB_CAP_EUR 0.40.

## Line (as approved)
- **Data:** for each recall test (f 0.5, drive 0.75), take the missed B cells (y <= base). Take their A -> B synapses' gate checks in windows where the post cell was plateauing for the memory's group (hit) and the raise was blocked.
- **Attribution:** for each blocked check, record which conditions failed. A condition's share is the fraction of blocked checks where it failed.
  - **Sole-failure share** = it was the only failing condition.
  - **Any-failure share** = it failed, possibly with others.
- **Rule:** the named condition is the one whose ANY-failure share is > 50% (mean over 3 seeds), with the mean minus 2 SE > 50%.
  - If two pass, the one with the larger sole-failure share is named.
  - If none passes, no condition is named, and 47b does not run. The reviewer's fallback applies: the gate lever is closed, and the strength/decay top-up idea goes to design.
- **Stated:** 3 seeds (not 9) as approved for the log-only flag run.
- **Reported beside:** the same shares for recalled B cells, and for all blocked checks.

## Predictions (Brier after scoring)
| # | Prediction | P |
|---|---|---|
| 1 | 1% check bit-identical first time | 0.85 |
| 2 | Recall on the 3 seeds reproduces the 45c reference exactly | 0.90 |
| 3 | A condition is named | 0.65 |
| 4 | Named = C2 (group argmax K6) | 0.40 |
| 5 | Named = C1 (top-5% DG tag) | 0.15 |
| 6 | Named = C3 (engram tag) | 0.10 |
| 7 | Missed cells' blocked share is higher than recalled cells' for the named condition | 0.75 |

- **Why C2:** K5 vs K6 (Items 25, 26) moved recruited 0.78 to 0.61. The argmax is the condition that trades recall for precision.
- **Session spend before:** 15.18 EUR.

## Amendment 12 Nov 14:55 (before any wave result; no line or prediction changed)
- **Attempt 3 was stopped by its own gate** (0.04 EUR). The 1% run made 0 gate checks (0 plastic windows in 2.1 s simulated), so it could not write a log. Identity passed (33 of 33 files). The gate rule was wrong, not the recorder. No earlier small-scale run has ever reached a gate window.
- **New gate:** a log is required at 1% only if the 1% run made checks. Bit identity is unchanged.
- **The recorder now flushes its file every 5 windows** (atomic write, read-only, no rng). At 20 min into the wave (about day 2), each job's log must:
  - exist and hold checks;
  - have consistent array lengths;
  - set ok only where C3 holds.
- If any of that fails, the wave writes STOP and stops itself. The worst loss is about 20 min of the wave.
- **Prediction 1** ("1% check bit-identical first time") is scored on the identity alone: PASS on attempt 3.
- **Money:** 0.03 + 0.04 already spent, so this attempt's JOB_CAP_EUR is 0.33 (item total 0.40). The expected attempt is about 65 min = 1.08 h x 0.2452 = 0.27 EUR (setup 8 + gate 2 + jobs 51 + fetch 4). The cap stops it at about 71 min.
