# Item 33 declared (two parts; review of Item 32 in OWNER_QUEUE)

## 33a: CA3 checklist re-scored on L1 (log-only, 0 EUR, PC)
Declared 2026-11-10 15:05.

Source data: the L1 runs of 30b (w1001 119, 125, 126; w1170 116, 117), 31 (w1001 127, 128; w1170 119, 120) and 32 (line 8).

New numbers, read from the saved files:
- core size per memory (pc1 n_core), for line 1;
- the CA3 level drift, day 5 over day 2, for line 2;
- adjusted precision, for line 6.

Each of the 10 lines is marked PASS, FAIL or PROVISIONAL, with its number and seed set. K6 is kept as a column. Output: audits/ca3_stage_status.md, a new file. The 2026-11-09 page stays as the K6-era record.

| Prediction | P |
|---|---|
| L1 scores at least 6 of 10 firm PASS | 0.55 |
| Line 9 (second world) FAILS on L1 on recall alone (world-1170 mean recruited < 0.5) | 0.55 |
| Line 1 (cores in the 3 to 5% band) PASSES on L1 | 0.85 |

## 33b: one intermediate recall dose B on L1
Declared separately before launch, in the 33b section below.

## 33b: one intermediate recall dose B on L1 (declared 2026-11-10 15:30, before launch)
- **New code:** mode `--rcu B:<mem>` in a0/rcu.py and a0/d47.py. It is a fixed draw of N_B = 30 recruited cells of the cued memory: rng [seed, 36, 9, g, P], env NEURA_RCU_NB, default 30. That puts it between P (about 10) and A (about 69). Raises use the same label-free gate as A and P. No other mode's code path changes.
- **Code identity (flag-off):** on the server, a 1% save at day 1 then a resume under P:bite and C:bite, run on the old commit b0b51ee (Item 32's code) and on the new commit. Outputs must be bit-identical (a0.bitid_cmp), or the wave stops.
- **Jobs:**
  - L1 save at day 5 on the 9 seeds of Item 32: world 1001 119, 125, 126, 127, 128; world 1170 116, 117, 119, 120. 9 jobs.
  - B recall cued on bite and on danger: 18 jobs.
  - Item 32's states were deleted, so the saves rerun. They must reproduce Item 32's saves, checked on the PC by comparing the keep files. Only then is Item 32's control C reused (the review: "do not rerun C"). If they differ, I say so and the C reuse is invalid.
  - Save and resume run on one commit, recorded in STATE_COMMIT.
- **Time and cost:**
  - slow: saves 108 + B 2 rounds x 13 = 26 + identity 10 + overhead 25 = 169 min, x 0.2452 EUR/h = **about 0.69 EUR**;
  - fast: 52 + 12 + 10 + 25 = 99 min, about 0.40 EUR.
  - Cap 2 EUR, limit 340 min.
- **Pass:** gain of B over C >= 0.03 and > 2 SE (18 pairs); G2 of the cued memory IN on all 18; strict >= 0.90; other memory within 0.02. If B fails, line 8 is closed as a documented trade-off, with no more doses.

| Prediction | P |
|---|---|
| Code identity holds (P and C, old vs new commit) | 0.95 |
| The new saves reproduce Item 32's (C reuse valid) | 0.90 |
| B shows a measurable update | 0.15 |
| B keeps G2 IN on all 18 | 0.45 |
| B keeps strict >= 0.90 | 0.85 |
| Line 8 passes with B | 0.10 |
