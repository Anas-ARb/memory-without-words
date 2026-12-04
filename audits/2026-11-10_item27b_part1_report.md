# Item 27b part 1 report: line 9 (world 1170), IL 119/120, resume identity

2026-11-10 01:45. Wave i27 on neura-1 (commit 48f87ad9). It ran 480 min and was stopped by the 2.0 EUR money cap at 01:21. The 64 line-8 recall jobs were cut; they rerun as i27f (audits/2026-11-10_item27f_declared.md), after Item 29. Scores: audits/scores/2026-11-10/score27_part1.json.

## Resume identity (phase 2a): PASS
The flag-off resume of seed 115 from the day-5 state is bit-identical to the uninterrupted save run on both arms (K6 277 of 277, K5 277 of 277).
The save runs on seeds 115 to 117 are identical to Items 25 and 26.

## Line 9, world 1170 (seeds 115 to 122; g1 on 115 to 118)
Each cell is the mean, with SD and range in brackets.

| Arm | Seeds | Recruited (>= 0.5) | Strict (>= 0.9) | False strict | G1 IN | G2 IN (<= 1.25) | g1 quiet | Line 9 |
|---|---|---|---|---|---|---|---|---|
| K6 | 115-118 | 0.604 (SD 0.105, 0.495-0.727) IN | 0.934 (SD 0.026, 0.903-0.960) IN | 14.8 | 8 of 8 IN | **3 of 8 OUT** | 4 of 4 IN | **FAIL** |
| K6 | 119-122 | 0.569 (SD 0.045, 0.502-0.597) IN | 0.928 (SD 0.024, 0.908-0.963) IN | 16.4 | (no IL ref) | (no IL ref) | | |
| K5 | 115-118 | 0.698 (SD 0.070) IN | 0.911 (SD 0.018, 0.893-0.932) IN | 21.4 | 8 of 8 IN | **2 of 8 OUT** | **3 of 4 OUT** (s115 recruited 0.113) | **FAIL** |
| K5 | 119-122 | 0.681 (SD 0.017) IN | 0.919 (SD 0.027, 0.879-0.937) IN | 19.6 | | | | |

Per-seed values:
- K6 recruited: one seed is OUT (s117, 0.495).
- K6 strict: every seed is IN (lowest 0.903).
- K5 strict: two seeds are OUT (s118 0.893, s121 0.879).

### Reading
- On a new world, the label-free gate keeps precision and recruitment above the lines.
- The only K6 miss is G2: the core's off-place rate against the IL reference.
- The second test memory is OUT on every seed: K6 1.26, 1.89, 1.57 and 1.40. The first test memory is OUT once (s118, 1.32).
- So, on world 1170, the K6 cores fire off-place more than IL's own cores for that memory. This matches the interim look (one memory per seed OUT).
- K5 is worse on G2 (2 of 8, up to 2.68) and lets one g1 control leak (s115 recruited 0.113).

## Re-score of Items 25/26 with the new IL references (world 1001, seeds 119 and 120)

| Arm | Seed | G1 | G2 |
|---|---|---|---|
| K6 | 119 | 0.59, 0.41 IN | **1.36 OUT**, 0.99 IN |
| K6 | 120 | 0.56, 0.56 IN | 0.95, 0.57 IN |
| K5 | 119 | 0.70, 0.45 IN | **1.32, 1.62 OUT** |
| K5 | 120 | 0.61, 0.66 IN | **1.29 OUT**, 0.86 IN |

- K6 G2 is IN on 3 of 4; the prediction was 4 of 4.
- Item 26 had G2 IN on 4 of 4 computable memories (seeds 117, 118). With seeds 119 and 120 added, Item 26's K6 G2 is 7 of 8.

## Brier (4 of 6 predictions scorable now; line 8 waits for i27f)

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| Flag-off check identical and resume bit-identical on both arms | 0.85 | 1 | 0.023 |
| Line 9 passes on K6 | 0.35 | 0 | 0.123 |
| Line 9 passes on K5 | 0.20 | 0 | 0.040 |
| K6 G2 IN on 119 and 120 (4 of 4) | 0.60 | 0 | 0.360 |

Mean so far: 0.136.

## Run notes
- **Speed:** a 5-day job took about 108 min with 11 running at once, against about 87 min with 7 to 9.
- **Cap:** this put phase 2 past the cap.
- **States:** the i27 EXIT trap deletes states, so the 16 day-5 states were hard-linked on the server before it could run. They are kept on the neura-1 snapshot for i27f.
- **i27f script:** it deletes states only after a clean finish.

## Status
- Item 27b: line 9 FAIL on both arms (G2 on the second test memory). IL 119/120 done. Line 8 pending (i27f).
- K6 stays the reference; Item 29 (mixed rule) runs next.
