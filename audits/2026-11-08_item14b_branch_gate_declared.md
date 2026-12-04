# Item 14b: branch gate with allocated ownership (Design A). Declared before any scored run (2026-11-08)

Approved in Item 14 (13:30). Item 14a found that timing alone blocks only 0.19 to 0.28 of wrong-memory raises, so identity is needed. This replaces the ORACLE memory-level gate with a branch rule. It is a Python abstraction of Onasch 2026 (branch-specific dendritic gating, `audits/2026-11-08_gate_source_research.md` row 1). **[MODEL-ASSUMPTION: the context signal is given, not generated.]** It has no SOM or VIP cells. Flag `--branch-gate K:mode` (`a0/bg.py`), off by default; when off, nothing is imported.

## Rule

- **Branches:** every CA3 pyramidal cell has K distal branches.
- **Context:** the context signal opens one branch per memory-place (g, P) on every cell. That branch is chosen the first time the cell meets the context:
  - **alloc:** the cell's least-used branch;
  - **random:** a random branch;
  - **shuffle (control):** the open branch is the branch of a random memory-place, drawn per window.
- **Ownership:** a set-3 synapse q -> p owns the branch that was open on p when q first fired in a context window. When a visit has two memories, the first in group order is used. A synapse with no owner when it first comes up as a raise candidate takes the branch of p's plateau memory at that moment.
- **Gate:** a plateau of p for (g, P) may raise q -> p only if the synapse owns the branch open for (g, P) on p. Everything else is as in g66d50: Q6b rule, cap 12, danger gain 5.0, TC s3, cue30, world 1001, 5 days, exact stream. The memory gate is off.
- **Counters per run:** the raise candidates the oracle gate would block (wrong) or pass (right), and how many of each the branch gate blocks. Block fraction = wrong blocked / wrong candidates.

## Arms

| Arm | K | Ownership |
|---|---|---|
| alloc | 6, 12, 16, 32 | allocated (least-used branch) |
| random | 6, 12, 16, 32 | random branch |
| shuffle | 16 | allocated, but the context is unrelated to the memory |

That makes 9 arms.

## Two stages (to stay well inside the 2 EUR cap)

- **Stage 1, screen:** all 9 arms on seed 115, full 5 days, one cpx62.
  - 9 jobs in one round at about 35 min, plus about 10 min boot and copy, is about 0.75 h x 0.2452 EUR/h = about 0.18 EUR.
  - On the PC it would be 9 / 3 rounds x 31 min = 93 min, so the server saves about 48 min.
  - Reported: block fraction, right-blocked share, and seed-115 recruited and strict precision.
- **Stage 2, lines:** only the arms with block >= 0.90 in stage 1, plus the shuffle control, on seeds 115 to 122.
  - Arms x 8 jobs, with g1 controls (`--ref-arm`) for the best arm.
  - At most 2 arms + control = 24 jobs + 4 g1 = 28 jobs: 2 rounds on one cpx62, about 1.3 h, about 0.35 EUR.
  - If no arm reaches 0.90, stage 2 is not run, and the item stops with the stage-1 report.

## Lines (as D50, `a0/mg12_eval.py` rules)

| # | Line | Rule |
|---|---|---|
| b1 | Block, adjusted | block fraction >= 0.90 |
| b2 | Block, strict | block fraction >= 0.97 |
| b3 | Right raises kept | right blocked <= 0.10 of right candidates |
| b4 | Recall | recruited >= 0.5 at x 0.75, f 0.5 (mean of 115 to 118 AND of 119 to 122) |
| b5 | Precision | strict >= 0.9 (strict line), or adjusted >= 0.9 plus G1, G2 and G3 (adjusted line), plus g1 quiet |
| b6 | Control | shuffle blocks right raises at about 1 - 1/K or more, and recall falls below the alloc arm |

- **14b passes** (adjusted) if an alloc arm meets b1, b3, b4 and the adjusted b5, and b6 holds. It passes strict with b2 and the strict b5.
- **Reported beside:** block against K for alloc and random; the expected 1 - 1/K for random; memory-places per cell (collisions when there are more memories than K).

## Checks

- The flag off gives D50's own floats: the flag only installs when set, so this is by construction. A seed-115 1% run with the flag off equals the known 1% output.
- **Full-scale one-day test on the PC before the server (seed 115, alloc 16):** the counters must be non-zero and the run must have no traceback. This is needed because the 1% world has no plateau windows.

## Predictions

| Prediction | P |
|---|---|
| alloc K = 16: block >= 0.90 | 0.40 |
| alloc K = 32: block >= 0.90 | 0.50 |
| random: block about 1 - 1/K (within 0.05) | 0.55 |
| alloc beats random at the same K by >= 0.05 | 0.70 |
| alloc: right blocked <= 0.10 | 0.45 |
| shuffle: recall below alloc K = 16 | 0.75 |
| An alloc arm reaches stage 2 | 0.50 |
| 14b passes adjusted (if stage 2 runs) | 0.25 |

## Stage 0: PC pilot (seed 115, full scale, day 1 only), run before stage 1. Result 2026-11-08 21:05, 0 EUR

The declared PC check (one full day, to exercise the counters) already settles stage 1, so stage 1 was **not run**. Record of the order of events:
- The rule above was written first and tested with `16:alloc`.
- The first test had a wiring bug: the schedule wrapper was never installed, so all counters were 0. Fixed.
- Then a second ownership variant, `palloc` (ownership only at plateau co-activity), was added and tested. Nothing was scored or tuned on recall.

| Arm (K = 16) | Wrong candidates | Wrong blocked (block fraction) | Right candidates | Right blocked | Synapses owned after day 1 |
|---|---|---|---|---|---|
| alloc, fire ownership (as declared) | 93,401 | 48,900 (**0.524**) | 847 | 347 (**0.41**) | 3,634,994 of 3,645,721 (99.7%) |
| palloc, plateau ownership | 93,401 | 2,217 (**0.024**) | 847 | 17 (0.02) | only candidates |

**Why both fail by construction (arithmetic, not a fit):**
- **Fire ownership:** CA3 cells fire at about 0.28 Hz, and a context window lasts 4 to 9 s. So almost every pre cell fires in the first context window it meets: 99.7% of all set-3 synapses are owned after day 1. Nearly all of them took the branch open in the first window, the first memory met (danger@1 on day 1).
  - **alloc:** any later memory m gets a different branch on each cell (least used), so every raise for m is blocked, right or wrong. Block fraction and right-blocked share then both go to 1 for every memory but the first.
  - **random:** the branch for m equals the first memory's branch with probability 1/K, so a raise passes with probability 1/K whether it is right or wrong. In both cases the gate does not tell right from wrong raises.
- **Plateau ownership:** the first time a synapse comes up as a raise candidate it takes the branch of that plateau and passes. Item 14a found that most wrong raises are such first contacts: pre cells that never plateaued (0.41), or other memories' cells far in time (0.29). A repeat check cannot block them. Block 0.024 on day 1.

**Lines:** b1 (block >= 0.90) **OUT** for both, b3 (right blocked <= 0.10) **OUT** for fire ownership. 14b **FAILS** at stage 0. Stopped as the item says; not tuned. No server money spent.

**What a branch gate would need here (not built, owner's or reviewer's call):** ownership must be set by something sparse and memory-specific, not by firing. For example, a synapse is owned only after its pre cell has itself plateaued for that memory, which is the "pre tagged" part of the oracle. That brings the identity problem back to the pre cell's own label, which is what 14c's priming tag tries to make local.

### Predictions, scored on stage 0 (stage 1 and 2 predictions not scorable)

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| alloc K = 16: block >= 0.90 | 0.40 | FALSE (0.524 day 1) | 0.16 |
| alloc: right blocked <= 0.10 | 0.45 | FALSE (0.41) | 0.2025 |
| An alloc arm reaches stage 2 | 0.50 | FALSE | 0.25 |

Brier = 0.6125 / 3 = **0.204** (3 of 8 scorable).
