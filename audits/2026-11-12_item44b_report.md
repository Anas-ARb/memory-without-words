# Item 44b report: CA2 stage, L1 5-day wave (neura-1)

Written 2026-11-12 04:44 (PC clock). Declared in audits/2026-11-11_item44b_declared.md before any wave job. Commit run: 878c0ef.
Results: results/ca2_44b_cloud/results/ca2_44b (18 job folders, scorer files). PC rescore: audits/scores/2026-11-12/ca2_44b.json and k44b.json, identical to the server's scores.

## Verdict: STAGE FAIL (4 of 7 lines; K holds). CA2 is closed as a documented limit (review rule).

## Run
- **Wave:** STATUS "DONE: Item 44b wave finished (18 jobs)". 18 started, 0 failed, no traceback. Lowest free memory on the server was 14,636 MB, with 9 jobs at once.
- **Round-1 probe check (reviewer 23:25 condition):** **probes filled**.
  - The first CA2-on job was on_L1_119. Its probe days were [4, 5], with 21 probe visits.
  - Every probe array had the right size (for example intact CA2 21 x 800, no_ec CA2 21 x 800), and intact CA2 and intact CA1 held spikes.
- **Timing:** the server ran from 23:31 to 04:42. The job took 309 min = 5.15 h, against the declared 4.67 h, so the time is **OUT by +10%**. The projection after the first units said 01:34, which was wrong; the second round took about as long as the first.
- **Server:** deleted at 04:42 and billing stopped (launcher log). Snapshot kept.

## Lines (mean +- SE, 9 seeds unless stated, 2 SE rule)

| Line | Measure | Value | Rule | Result |
|---|---|---|---|---|
| C1 | lived rate CA2 minus CA1; CA2 minus CA3 (Hz) | 2.203 +- 0.024; 2.671 +- 0.024 | both > 2 SE | **PASS** (IN) |
| C2 | (CA1 r) minus (CA2 r), same place, next day | 0.0225 +- 0.0030 | > 2 SE | **PASS** (OUT of prediction) |
| C3 | CA2 r, next day same place minus same day other place | 0.773 +- 0.006 (r 0.927 vs 0.153) | mean + 2 SE < 0.10 | **FAIL** (as predicted) |
| C4 | CA2 spikes with EC and ELI off / intact | 0.000 +- 0.000 | mean + 2 SE <= 0.30 | **PASS** (IN) |
| C5 | CA1 place specificity, CA2 to CA1 off minus intact | +0.0064 +- 0.0016 (0.9226 vs 0.9162) | abs mean <= 2 SE and off > 0 | **FAIL** |
| C6 | (1 - r) CA2 minus (1 - r) CA1, same place, different events | 0.0349 +- 0.0057, **n = 4 seeds** | > 2 SE | PASS, on 4 of 9 seeds only (see below) |
| C7 | replay lead | not computable (declared) | | **FAIL** (counted OUT, declared) |
| K | 6 paired measures, all abs mean <= 2 SE | all 6 hold | | **PASS** |

- **C2 passed, but it is small.** CA2's next-day same-place r is 0.927; CA2 is 0.0225 lower than CA1.
  - CA2 has no plastic synapse, so this is a reliability (noise) difference, not a time code. C3 shows CA2 keeps place almost fully across days.
  - It passes the rule as declared, and I count it as passed.
- **C5 failed.** Cutting CA2 to CA1 raises CA1 place specificity by 0.006, about 4 SE. So CA2's input slightly blurs CA1 place coding.
  - The second half of the rule holds: specificity with CA2 off is 0.92, which is > 0.
- **C6, conservative reading:** world 1001 (5 seeds) has no lived pairs at the same place on the same day with different event sets, so the scorer had n = 0 there. The 4 world-1170 seeds give 0.0349 +- 0.0057.
  - The declaration says 9 seeds. It is reported as a pass on 4 seeds and flagged.
  - It does not change the verdict: with C6 counted OUT the count is 3 of 7, and with it IN it is 4 of 7. Either way it is below 5.

## K (paired CA2 on minus reference, 9 seeds)

| Measure | Reference | CA2 on | Diff +- SE | Holds |
|---|---|---|---|---|
| recruited | 0.532 | 0.540 | +0.008 +- 0.015 | yes |
| strict precision | 0.932 | 0.933 | +0.002 +- 0.004 | yes |
| false_strict | 15.03 | 14.78 | -0.25 +- 0.87 | yes |
| CA3 day 5 rate (Hz) | 0.3361 | 0.3352 | -0.0009 +- 0.0018 | yes |
| DG day 5 rate (Hz) | 0.2383 | 0.2383 | 0.0000 +- 0.0005 | yes |
| CA3 day 5 theta-bin fraction | 0.0395 | 0.0392 | -0.0004 +- 0.0007 | yes |

- CA3 recall is untouched by CA2.

## CA1 rate with CA2 on vs off (reviewer condition 3; prediction 10)

| Region | Day | Reference (Hz) | CA2 on (Hz) | Diff +- SE | Ratio |
|---|---|---|---|---|---|
| CA1 | 2 | 0.353 | 0.694 | +0.341 +- 0.007 | x 1.96 |
| CA1 | 5 | 0.323 | 0.651 | +0.328 +- 0.011 | x 2.02 |
| CA1r | 5 | 0.471 | 0.342 | -0.130 +- 0.009 | x 0.72 |
| EC5 | 5 | 0.077 | 0.072 | -0.006 +- 0.002 | x 0.93 |
| CA3i | 5 | 8.07 | 8.09 | +0.02 +- 0.07 | x 1.00 |

- **Plainly: yes.** CA2 on at g = 0.5 **doubles the CA1 rate** (day 2 and day 5, about 30 to 50 SE). Prediction 10 holds.
- CA1r falls by 28% and EC5 by 7%. The CA1 to EC5 path carries this to CA3's inputs, but CA3 and recall (K) do not move.

## WEAKLY SOURCED constants, and could they explain the failure? (reviewer condition 4)
- **The constants:** CA2 to CA1 p 0.05 and w 2 x w_ca3_ca1, as flagged in the 44a review.
- **C5 (failed): yes, plausibly.** Its effect runs exactly through CA2 to CA1, and that connection doubles the CA1 rate, which looks too strong. A weaker CA2 to CA1 could leave CA1 specificity unchanged.
- **C3 (failed): no.** It comes from CA2 having no plasticity and no drifting input, which is independent of CA2 to CA1.
- **C7 (failed): no.** The model has no measure for it.
- **Stated plainly:** if C5 had passed, the count would be 5 of 7 (C1, C2, C4, C5, C6) with K, which is a stage PASS.
  - That pass would rest on C2 (a small noise-level difference) and on C6 (4 seeds only).
  - So the failure partly rests on a weakly sourced constant.
- I have not retuned it. Lowering w after seeing C5 would be fitting to the line. Under the review rule, CA2 closes as a documented limit.
- **Reopening is the owner's or reviewer's call:** for example, a sourced CA2 to CA1 strength, declared before any run.

## Brier (10 predictions)

| # | Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|---|
| 1 | Pre-launch gate passes | 0.85 | 0 (it stopped twice before passing; counted as a miss, conservative) | 0.7225 |
| 2 | C1 | 0.85 | 1 | 0.0225 |
| 3 | C2 | 0.10 | 1 | 0.8100 |
| 4 | C3 | 0.10 | 0 | 0.0100 |
| 5 | C4 | 0.75 | 1 | 0.0625 |
| 6 | C5 | 0.40 | 0 | 0.1600 |
| 7 | C6 | 0.50 | 1 | 0.2500 |
| 8 | K | 0.60 | 1 | 0.1600 |
| 9 | Stage pass | 0.05 | 0 | 0.0025 |
| 10 | CA1 day 5 rate rises > 2 SE | 0.80 | 1 | 0.0400 |

- Sum 2.24 / 10 = **Brier 0.224**.
- The misses: the gate (my design errors) and C2. I expected noise alone to give no measurable drift, and it gave a small one.

## Cost
- **Wave:** 5.15 h x 0.2452 EUR/h = **1.26 EUR**. Declared 1.14, cap 2: IN.
- **Gate stops:** 2 x 0.08 h x 0.2452 = **0.04 EUR**.
- **Item 44b total:** 1.26 + 0.04 = **1.30 EUR**.
- **Session spend since 11 Nov:** 12.65 (after 44a) + 1.30 = **13.95 EUR**.

## Conservative choices
- Prediction 1 is scored as a miss, because the gate stopped twice before passing.
- C6 is reported as passing on 4 seeds only. The verdict does not depend on it.
- C2 is counted as passed by the declared rule, with the caveat that it is a reliability difference.
- No retuning of CA2 to CA1 after the result. CA2 is closed as a documented limit.
- I scored again on the PC from the fetched files: identical to the server's scores.

## Next (do not wait)
- Item 45c: set eta from these reference outputs (the 9 ref_* folders, commit 878c0ef). Declare with the guard ON.
- The 45c reference arm can reuse these 9 reference jobs only if the 45c commit and arguments give bit-identical files. The server gate checks this; if they don't match, the reference is rerun.
