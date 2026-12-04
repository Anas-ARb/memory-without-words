# What a run does, why it takes that long, and how to do more per day (2026-11-07)

## Summary

- **One job is 30 min on the PC because it simulates 550 s of brain activity at 0.25 ms steps, on one core, 3.4 x slower than real time.**
- **The biggest loss is not computing.** Today 5.5 h went by between R34's report and the next run. Next is rerunning jobs only to read something we did not save: all 4 PC jobs today were that.
- **Best three fixes:** keep everything from the first run, save the trained state, and agree the next step in advance.

## What one job does (FO2, seed 116, PC, measured)

| Stage | Wall | Model time |
|---|---|---|
| Day 1: build the network, compile, visits, sleep | 262 s | 109 s |
| Day 2 | 288 s | 103 s |
| Day 3 | 385 s | 109 s |
| Day 4 | 348 s | 103 s |
| Day 5, with all recall tests at the end | 587 s | 127 s |
| **Total** | **1,870 s (31 min)** | **550 s** |

Each lived day runs visits with place input, plateaus and weight updates, walks, sleep of about 21 s, then guard probes. Of the 550 s: visits 363 s (229 s in the 38 plateau visits), sleep about 105 s, the rest about 82 s (DERIVED). Recall tests on day 5 cost about 587 - 335 = 250 s, 13%; they add no model time.

**Why so slow:** 1 s of model time is 4,000 steps, and in each step every cell gets noise and a voltage update. 1,870 / 550 = 3.4 x slower than real time on the PC, about 2.4 x on the server (1,337 s). 82% of the time is the compiled kernel (1,147 of 1,406 s in the profile), 18% Python. Each job uses one core, so results reproduce exactly from one random stream.

## What a wave does (R34, 16 jobs, measured)

| Stage | Time | Share |
|---|---|---|
| Server boot, install, guard, smoke, teardown | about 9.5 min | 19% |
| Starting jobs 60 s apart, for memory | 15 min | 31% |
| The last job's run | about 24.5 min | 50% |
| **Total** | **49 min, 0.20 EUR** | |

**Why 2 or 3 hours happened:** waves before the lean path ran about 8 jobs per round, so 16 jobs meant 2 rounds or more, and they ran the exact random stream, about 1.9 x slower than live noise (3.99 against 2.06 x real time). Those older figures are from the session record, not re-measured here. With lean and live noise, 16 jobs now take 49 min.

## Today, from the commit times

| Work | Time |
|---|---|
| R34: launch to report | 01:12 to 02:09, 57 min |
| **Waiting for the next decision** | **02:09 to about 07:38, 5.5 h** |
| FC: 2 jobs to report | 07:41 to 08:17, 36 min |
| FO: 1 job to report | 08:29 to 09:09, 40 min |
| FO2 plus literature, design and this note | 09:21 to 09:58, 37 min |

When decisions come quickly, the pace is one check every 35 to 40 min, and the job is 30 min of that. All 4 PC jobs replayed one job to read more data.

## Ways to speed up, ranked

"Saves" is my estimate unless marked measured.

| Rank | Fix | Saves | Effort | Risk |
|---|---|---|---|---|
| 1 | **Agree the next step in advance:** before you stop, approve "if result A do X, if B do Y", and I run overnight | up to about 5 h a day, at 0.2 EUR per wave within your cap | None | A wrong branch costs one wave |
| 2 | **Keep everything every run:** raises, per-cell spikes, weights on day 5. The raise log is 0.35 MB and added no measurable time | Would have avoided 3 of today's 4 jobs, about 1.5 h | About 1 h | Low |
| 3 | **Save the trained state** on days 4 and 5, and rerun only from there for anything that does not change learning | Those tests go from 31 min to under about 5 min, about 6 x | 2 to 3 h, with an exact resume check | Low to medium |
| 4 | **Run 3 jobs at once on the PC** instead of 1: (11 GB free - 4 GB) / 1.8 GB = 3 jobs. 2 jobs together took 33 min each against 30 alone (measured) | 3 x per half hour, 0 EUR, when the PC is free | None | Slows the PC |
| 5 | **Shorter stagger:** 60 s to 20 s. Lowest free memory was 7.3 GB at 60 s (measured) | 10 of 49 min, 20% | One test | Memory; the guard catches it |
| 6 | **2-day screen** before 5 days: 550 of 1,870 s, 3.4 x faster. In the cap checks day 2 kept the order of arms but ran high (cap 8 x 0.75: 0.65 and 0.75 on day 2, 0.51 and 0.62 on day 5) | 22 min per job | Small | Ranks only, never a pass |
| 7 | **Skip non-plateau time** for rules on set 3 only: at most 550 / 229 = 2.4 x | up to 18 min per job | Days, needs proof | Medium: G1, G2, G3 need that activity |
| 8 | **Faster kernel:** plastic path, then multi-core, about 4 to 8 x (estimate) | Large | Days | Multi-core breaks exact reproduction |

**What 1 to 5 would do (rough):** learning tests stay about 45 min per wave, but one wave holds 16 tests, and overnight waves add about 5 to 6 a night. Tests on a saved state go from 2 an hour to about 12. So 3 to 5 runs a day could become 10 or more, with no extra hardware.

## Results of the fixes (2026-11-07, later)

| Fix | Result |
|---|---|
| Keep everything | Done. S1 rows equal R34, 48 of 48 on 2 seeds, so results are unchanged. About 14 MB per job |
| 3 PC jobs at once | Done. 644 s against 550 s at day 2, 17% slower per job, about 2.6 x more work |
| 20 s starts | PASS on 12 jobs: lowest free 13,960 MB, guard 2,000 MB. Wave billed 0.55 h. 16 jobs not yet measured |
| Saved trained state | Exact-resume check PASS on seed 115, same machine, cap 8, live noise: all keep arrays, 48 rows and day rates equal. Built and loaded in 28.6 s against 304 s to live day 1. File 1.17 GB, so saved only when asked. Resume from day 5 not yet timed; about 5 min expected against 31 |
