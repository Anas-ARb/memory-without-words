# Item 22: fix the DG-core arm's G2, with the oracle gate on. Declared before running (06:56 PC clock)

Approved by the review assistant at 06:50 (OWNER_QUEUE.md). Python only, PC, 0 EUR, no server, flag off by default. The aim is a DG-core reference arm that passes all lines before the gate is swapped. Item 21 keeps running. **[MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells.]**

## Build

- **22a** needs no code: `--dg-instruct core:1.2` and `core:1.4` already work (a0/dgi.py).
- **22b:** new `--w-ca3i-ca3 W` in `a0/d47.py`. It is a parameter override merged into the run params, as `--w-dg-ca3` is; file tag `_ii{W}`.
  - The run's value, read from `load_cand` plus `CF.params('g66d50')`, is 3.0, so x 1.5 = 4.5. Nothing else rewrites it after the merge (`a0/d45.py` line 325).
  - It changes only the inhibitory weight value, not the wiring draw, so the stream stays exact.
- Files touched: `a0/d47.py` (flag only).

## Arms (g66d50 `--memory-gate --dg-e3`, cap 12, TC s3, cue30, PC1, RP, iLTD, world 1001, 5 days, exact stream)

| Arm | Change | Seeds |
|---|---|---|
| 22a-1.4 | `--dg-instruct core:1.4` | 116, 117 |
| 22a-1.2 | `--dg-instruct core:1.2` | 116, 117 |
| 22b | `--dg-instruct core:1.7 --w-ca3i-ca3 4.5` | 116, 117 |
| 22c | both together (the best 22a factor plus 4.5), only if each helps G2 but neither passes; declared before it runs | 116, 117 |

- **References** on seeds 116 / 117 (from (b), core 1.7):
  - strict 0.855 / 0.897;
  - G2 1.82, 1.40 / 1.62, 5.13 (all OUT);
  - recruited 0.787 / 0.831.
- **Stop rule:** the first arm that passes on both seeds 116 and 117 then runs seeds 115 and 118, plus g1 controls (`--cf g1 --ref-arm g66d50`, same flags) on all four seeds.
- **Jobs:** 6, at most 4 at once counting Item 21, with at least 2 GB free before each start.
  - A queue runner (`results/i22/run22.sh`) starts the next job when a slot is free.
  - Order: 22a-1.4, 22a-1.2, 22b, seed 116 before 117.
  - About 60 min per job: 1 slot now, 4 once Item 21 ends (about 08:10), so done about 10:00 PC clock.

## Lines (x 0.75, f 0.5)

- recruited >= 0.5 and strict >= 0.9 on each of seeds 116 and 117;
- G1 and G2 <= 1.25 x IL on all 4 (seed x memory). G3 is provisional and reported only once 4 seeds exist;
- CA3 per day within 2 x D50; no traceback;
- g1 quiet (recruited <= 0.10, false strict <= 20), for the arm that advances.

## Predictions

| Prediction | P |
|---|---|
| 22a-1.4 G2 IN on all 4 | 0.30 |
| 22a-1.2 G2 IN on all 4 | 0.40 |
| 22a-1.2 strict >= 0.9 on both seeds | 0.30 |
| 22b G2 IN on all 4 | 0.35 |
| 22b recruited >= 0.5 on both seeds | 0.75 |
| Smaller cores lower G2 (mean G2 1.2 < 1.4 < 1.7) | 0.65 |
| Some arm passes all lines on seeds 116 and 117 | 0.30 |

## Result 22a and 22b (2026-11-09 09:55 PC clock; 5 jobs on the PC 06:56 to 09:00, b_117 on neura-1 08:56 to 09:46; rc 0, 0 tracebacks; results/i22, results/i22s_cloud/results/i22s/b_117)

### Summary

- **No arm passes on both seeds 116 and 117.**
- The nearest is **22b** (1.7 cores, CA3i to CA3 x 1.5):
  - seed 116 passes every line: 0.764 / 0.909, G2 1.22 and 0.95;
  - seed 117 has strict 0.927, but G2 on the second memory is 2.42 (OUT).
- **22a-1.2** (smaller cores): G2 falls but stays over the line (1.33 to 1.57), and strict is 0.889 / 0.900.
- **22a-1.4** is between the two: G2 up to 3.03, strict 0.861 / 0.895.
- Both levers help G2: the mean G2 over the 4 seed-memory pairs is 2.49 at 1.7, 2.05 at 1.4, 1.44 at 1.2, and 1.39 with 22b. Neither passes alone, so **22c (core 1.2 plus CA3i x 1.5) is triggered**, as approved. Declared below.
- CA3 stays at most 1.31 x D50 in every arm, and 22b brings it down to 0.95 to 0.98. G1 is IN everywhere.

### Table (x 0.75, f 0.5; seeds 116 / 117)

| Arm | Recruited | Strict | Adjusted | False strict | CA3 x D50 max | G1 | G2 | Core size |
|---|---|---|---|---|---|---|---|---|
| ref 1.7 ((b)) | 0.787 / 0.831 | 0.855 / 0.897 | 0.948 / 0.963 | 37.5 / 26.0 | 1.20 / 1.31 | IN | 1.82 1.40 / 1.62 5.13 OUT | 57 |
| 22a-1.4 | 0.768 / 0.743 | 0.861 / 0.895 | 0.942 / 0.956 | 29.5 / 22.5 | 1.27 / 1.14 | IN | 1.58 2.24 / 1.34 3.03 OUT | 47 |
| 22a-1.2 | 0.784 / 0.745 | 0.889 / 0.900 | 0.964 / 0.961 | 19.5 / 17.75 | 1.11 / 1.17 | IN | 1.45 1.57 / 1.33 1.39 OUT | 40 |
| 22b CA3i x 1.5 | 0.764 / 0.797 | **0.909 / 0.927** | 0.985 / 0.983 | 22.75 / 17.75 | 0.98 / 0.95 | IN | **1.22 0.95** / 0.96 **2.42** | 57 |

### Brier

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| 22a-1.4 G2 IN on all 4 | 0.30 | 0 | 0.0900 |
| 22a-1.2 G2 IN on all 4 | 0.40 | 0 | 0.1600 |
| 22a-1.2 strict >= 0.9 on both seeds | 0.30 | 0 (0.889, 0.900) | 0.0900 |
| 22b G2 IN on all 4 | 0.35 | 0 (2.42) | 0.1225 |
| 22b recruited >= 0.5 on both seeds | 0.75 | 1 | 0.0625 |
| Smaller cores lower G2 (1.2 < 1.4 < 1.7) | 0.65 | 1 (1.44 < 2.05 < 2.49) | 0.1225 |
| Some arm passes all lines on seeds 116 and 117 | 0.30 | 0 | 0.0900 |

Mean = 0.7375 / 7 = 0.105.

## 22c declared (2026-11-09 09:55 PC clock, before running)

- **Arm:** `--dg-instruct core:1.2 --w-ca3i-ca3 4.5` with the oracle gate (`--memory-gate`), the rest as 22a, seeds 116 and 117. No new code.
- **Where:** PC, 2 jobs at once (the reviewer's 08:35 limit). Free memory is 9.3 GB with no study jobs and about 1.5 GB per job, so 6.3 GB stays free. A server would not save 15 min: 2 jobs take about 50 min on the PC against 58 min plus boot on the server. 0 EUR. ETA about 10:50 PC clock.
- **Stop rule:** if 22c passes on both seeds, seeds 115 and 118 follow, plus g1 controls on all four seeds (6 jobs, declared before launch, on a server if the PC has under 4 GB free). If it fails, report and stop Item 22.

| Prediction (22c) | P |
|---|---|
| 22c G2 IN on all 4 | 0.45 |
| 22c strict >= 0.9 on both seeds | 0.55 |
| 22c recruited >= 0.5 on both seeds | 0.85 |
| 22c passes all lines on seeds 116 and 117 | 0.35 |

## Result 22c (2026-11-09 11:30 PC clock; ran on neura-1 10:31 to about 11:09 after the PC runner was stopped on low memory; rc 0, 0 tracebacks; results/i22c_cloud/results/i22c)

- The owner's PC restarted during the copy step, about 11:00 to 11:20. The server was still up at 11:22. The keepalive was touched, the results came home by the tar copy (2 of 2 keep files, checked), and the server was deleted at 11:25. Nothing was lost.

### Summary

- **22c FAILS; Item 22 is closed** (stop rule: report the best arm, no wider sweep).
  - Seed 116: G2 IN (0.92, 1.09), but strict is 0.887 (OUT by 0.013).
  - Seed 117: strict 0.929, but G2 is 1.55 on one memory (OUT).
- 22c gives the lowest G2 of all arms: a mean of 1.13 over the 4 seed-memory pairs, 3 of 4 IN. The cost is lower recall (0.724 / 0.663) and strict just under the line on seed 116.
- **The two nearest arms each miss one line on one seed:**
  - 22b (1.7 cores, CA3i x 1.5) misses G2 on seed 117 (2.42).
  - 22c (1.2 cores, CA3i x 1.5) misses strict on seed 116 (0.887) and G2 on seed 117 (1.55).
- **No DG-core reference arm passes every line on both seeds.** The next step (seeds 115 and 118, then the DG-tag gate on a reference core) is not run. That needs the reviewer's choice.

### Table (x 0.75, f 0.5; seeds 116 / 117)

| Arm | Recruited | Strict | False strict | CA3 x D50 max | G1 | G2 | Mean G2 |
|---|---|---|---|---|---|---|---|
| ref 1.7 | 0.787 / 0.831 | 0.855 / 0.897 | 37.5 / 26.0 | 1.20 / 1.31 | IN | 1.82 1.40 / 1.62 5.13 | 2.49 |
| 22a-1.2 | 0.784 / 0.745 | 0.889 / 0.900 | 19.5 / 17.75 | 1.11 / 1.17 | IN | 1.45 1.57 / 1.33 1.39 | 1.44 |
| 22b 1.7 + CA3i x 1.5 | 0.764 / 0.797 | 0.909 / 0.927 | 22.75 / 17.75 | 0.98 / 0.95 | IN | 1.22 0.95 / 0.96 **2.42** | 1.39 |
| **22c 1.2 + CA3i x 1.5** | 0.724 / 0.663 | **0.887** / 0.929 | 19.25 / 12.25 | 0.90 / 0.90 | IN | 0.92 1.09 / 0.96 **1.55** | **1.13** |

### Brier (22c)

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| 22c G2 IN on all 4 | 0.45 | 0 (1.55) | 0.2025 |
| 22c strict >= 0.9 on both seeds | 0.55 | 0 (0.887) | 0.3025 |
| 22c recruited >= 0.5 on both seeds | 0.85 | 1 | 0.0225 |
| 22c passes all lines on seeds 116 and 117 | 0.35 | 0 | 0.1225 |

Mean = 0.65 / 4 = 0.163.

### For the reviewer

- **Reading:** CA3 inhibition and a smaller core each lower off-place core firing. With both, G2 is close (3 of 4 IN). But recall and strict precision then sit at the line, so the margin left is small.
- **Options, not run:**
  - (a) 2 more seeds (115, 118) for 22b or 22c, to see whether each miss is one unlucky seed (noise rule: near-line arms get 2 extra seeds);
  - (b) an in-between setting (core 1.4 plus CA3i x 1.5, or CA3i x 1.25);
  - (c) accept 22b or 22c as the reference with its miss stated, and go on to the DG-tag gate test.
- My recommendation is (a) for 22b: it has the better recall and strict, and its one miss is a single G2 value. On a server that is 2 jobs, about 0.24 EUR.
