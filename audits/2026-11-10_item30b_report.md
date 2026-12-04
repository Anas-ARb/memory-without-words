# Item 30b report: level levers for G2 on K6

2026-11-10 10:15. Wave i30b on neura-1, commit 414e75c. STATUS DONE, 22 of 22 jobs, 0 tracebacks, 1.18 EUR. Declared in audits/2026-11-10_item30b_declared.md. Scores: audits/scores/2026-11-10/score30b.json (scratchpad score30b.py).

Case set: 10 memory-seeds, all with IL references:
- world 1001 seeds 119, 125, 126;
- world 1170 seeds 116, 117.

K6 rows are the earlier K6 runs: Item 26 for 119, i27 for world 1170, and this wave for 125 and 126.

## Results (means over the 5 seeds)

| Arm | G2 IN (<= 1.25) | G2 max | Strict (>= 0.90) | Recruited (>= 0.5) | Recall cost vs K6 | g1 on 119 | Line 7 gap (not worse than K6) | Pass |
|---|---|---|---|---|---|---|---|---|
| K6 (reference) | 6 of 10 | 1.89 | 0.916 | 0.568 | | | 0.152 | |
| **L1: CA3i x 2.0** | **10 of 10 IN** | 1.11 | **0.926 IN** | **0.517 IN** | -0.051 | quiet (0.050) | **0.130 IN** | **PASS** |
| L2: DG core 1.4 | 7 of 10 OUT | 1.51 | 0.910 IN | 0.571 IN | +0.003 | quiet (0.079) | 0.145 IN | FAIL (G2) |
| L3: both | 10 of 10 IN | 1.17 | 0.926 IN | 0.537 IN | -0.031 | quiet (0.066) | **0.174 OUT** | FAIL (line 7) |

G1 is IN on 10 of 10 for every arm.

World-1170 danger, the memory that failed G2 on every seed:

| Seed | K6 | L1 | L2 | L3 |
|---|---|---|---|---|
| 116 | 1.89 | 0.83 | 1.51 | 0.78 |
| 117 | 1.57 | 1.04 | 1.34 | 0.99 |

## Reading
- **L1 (CA3i to CA3 x 2.0) passes every declared line.** More inhibition onto CA3 brings the cores down everywhere: G2 at most 1.11 and every world-1170 danger case IN.
  - Strict goes up (0.916 -> 0.926), and false strict goes down.
  - Cost: recall drops about 0.05 against K6 (0.568 -> 0.517). The mean stays above 0.5, but **two world-1170 seeds are at or under the line on their own (s116 0.404, s117 0.504)**. On world 1001, L1 keeps 0.535 to 0.598.
  - So L1 fixes G2 at a real recall price on the new world. The pass is on the mean.
- **L2 (core dose 1.4) helps G2 only partly** (7 of 10; world-1170 danger 1.51 / 1.34). It costs no recall.
- **L3 (both) fixes G2** but widens the line-7 gap (0.174, OUT against K6's 0.152). Its recall cost (-0.031) is between L1 and L2.
- **K6 on the new seeds 125/126:** danger s125 is OUT (1.42). This is one more G2 failure for K6 on a new seed, so the G2 problem is general, not a feature of the earlier seeds.
- **This confirms 14d and 30a:** G2 is a level (excitability) problem. Raising CA3i inhibition fixes it; lowering the DG dose does less.

## Status and proposal
- **Item 30 DONE: L1 passes on its declared lines.**
- **Proposal (conservative):** make L1 the candidate reference, not the reference, until it is replicated on unseen seeds of both worlds. The pass rests on a mean recall of 0.517 with two world-1170 seeds at or under 0.5. A replication wave would cost about 1 EUR.
  - Arms: L1 and K6.
  - Seeds: unseen world 1001 seeds 127 and 128, and unseen world 1170 seeds 119 and 120.
  - It needs world-1170 IL references for 119 and 120.
- Line 7 stays open for every arm.

## Brier

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| L1 passes | 0.25 | 1 | 0.563 |
| L2 passes | 0.25 | 0 | 0.063 |
| L3 passes | 0.30 | 0 | 0.090 |
| Every lever lowers w1170 danger G2 below K6 on both seeds | 0.60 | 1 | 0.160 |
| L3 keeps mean recruited >= 0.5 | 0.50 | 1 (0.537) | 0.250 |
| K6 on 125 and 126 has G2 IN on all 4 memories | 0.55 | 0 (s125 danger 1.42) | 0.303 |

Mean 0.238.

## Run notes
- **Speed:** the host was slow again (about 1100 s per lived day).
- **Cost:** 4.80 h x 0.2452 EUR/h = 1.18 EUR, against the declared 1.01. OUT by 0.17, mostly from the last pair of jobs.
- **Day total:** 7.68 EUR.
- **Scorer fixes:** two bugs were caught before reporting.
  - It used the wrong IL folder for 119; the reference is in i27/il.
  - It picked the K5 run from the mixed i27 w1170 folder; it now restricts to g6 files.
- K6's numbers now match the 27b part 1 values.
