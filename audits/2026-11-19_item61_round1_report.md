# Item 61 round 1 report: the curves DIFFER (0 of 2 failing arms on the recall curve); GAP passes; BRIDGE lines ambiguous, not scored

Written 2026-11-19 01:0x PC clock. Declaration audits/2026-11-18_item61_declared.md; scorer a0/score61.py; scores audits/scores/2026-11-19/score61.json. Round 1 runs results/pcl_61_pc (L1, se, se + hb, w1170 s117, PC).
Cost: 0 EUR. **TODAY (19 Nov): 0 EUR. CUMULATIVE: about 18.03 EUR (unchanged).**

## Gate
- Declared rule: "any difference: stop and report, no scoring". The only difference was last-digit rounding (<= 2.7e-15, relative 6.7e-16) in run.json d13 set4_mean_per_post between PC and cloud; all 274 arrays and all G2 values identical; the PC flag-on vs flag-off pair identical in everything (audits/2026-11-19_item61_round1_gate_report.md).
- Reviewer ruling (19 Nov, OWNER_QUEUE): gate PASSED. The scorer records the ruling in its output (`--gate-ruled`).

## Two scorer fixes after the first run (code, not lines; logged)
- Index base: pc1 saves core cell ids as global circuit indices (CA3 offset 2964); visit counts and weights are CA3-local. Converted with the run's own `q6b.ca3_0`.
- Each run's pc1 core is its own (danger: 263 of 309 L1 cells shared with se, 257 with se + hb; bite: 178 and 174 of 228). Curve B uses each arm's own core (as G2 does); the seed test uses L1's visit rates, which exist for every cell; T uses L1's own core.

## Curve B against Curve A (w1170 s117)
Curve A: the arm's cue trials at drive 0.75 (x = cue fraction, every cued cell fires; y = recruited). Curve B: one point per (memory, wrong place Q): x = Q seed cells firing in the f = 0 probe / core; y = share of non-seed core cells above T = 95th percentile of L1 core counts at the memory's own places [MODEL-ASSUMPTION, Item 60].

| arm | A: x 0.3 to 0.7, median y | B bite: x median (range) | B bite: y median (max) | B danger: x median (range) | B danger: y median (max) | B inside A's 90% band | gap (90% CI) |
|---|---|---|---|---|---|---|---|
| L1 | 0.50 | 0.044 (0 to 0.61) | 0 (0) | 0.112 (0 to 0.24) | 0 (0.013) | 0% | 0.415 (0.241 to 0.600) |
| se | 0.61 | 0.042 (0 to 0.50) | 0 (0.005) | 0.136 (0 to 0.31) | 0 (0.040) | 0% | 0.449 (0.262 to 0.597) |
| se + hb | 0.60 | 0.052 (0 to 0.51) | 0 (0) | 0.123 (0 to 0.32) | 0 (0.017) | 0% | 0.424 (0.230 to 0.603) |

- At a wrong place, place input drives a median 4 to 14% of the core directly (up to 61% for bite in L1), but the non-seed core cells almost never reach their in-place firing level (share above T: median 0, max 0.04). A recall cue of 30% recruits 44 to 61% of the rest of the core.
- Caveat, reported, not redefined: y differs in strictness between the curves by Item 60's design (A: count above the cell's own baseline; B: count above L1's in-place 95th percentile). Part of the distance between the curves may come from this asymmetry.

## Lines (Item 60's text)
- **SHARED CURVE: 0 of 2 G2-failing arms** (se, se + hb; line >= 3 of 4). Even if both round-2 arms were shared, the count could reach only 2 of 4, so the line FAILS whatever round 2 shows.
- **GAP: passes in all three arms** (0.42 to 0.45, CI above 0).
- **BRIDGE confirmed / BRIDGE general: AMBIGUOUS, not scored.** "Arm count minus L1 count per core cell" has no L1 count for the 15 to 25% of each arm's core outside L1's core (the probe saves only each run's own core). Per the reviewer's ruling, reported as ambiguous, not redefined.
- **PRIME closed:** scored in Item 60 option 1 (no, by the line; the measure was saturated).

## Decision rule (Item 60)
- shared curve AND gap -> activity-scaled threshold; shared, no gap -> literature question; **curves differ -> the leak is not completion, reopen the diagnosis first.** Round 1 gives "curves differ".
- Reading: by this measure, the wrong-place excess does not come from the rest of the core completing to its in-place level. It sits in the seed cells and/or in sub-threshold rises of the other core cells (below the in-place 95th percentile). G2 (the core mean) can rise without completion.
- Round 2 (sd50, ii6.25) started 01:0x on the PC (2 jobs, about 70 min, 0 EUR), as the ruling allows on a clear result with a stable PC (8.1 GB free, no owner app). It cannot change the SHARED CURVE outcome; it shows whether "curves differ" holds in all four failing arms.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | shared curve | 0.60 | 0 (cannot reach 3 of 4) | 0.60^2 = 0.36 |
| 2 | gap exploitable | 0.40 | GAP line passes (1) by the line; but not exploitable by the decision rule since the curves differ | (1 - 0.40)^2 = 0.36 by the line |
| 3 | bridge confirmed | 0.50 | not scored (ambiguous) | n/a |
| 4 | bridge general | 0.30 | not scored (ambiguous) | n/a |
| 5 | bite reversal by seed count | 0.30 | not scored (depends on the bridge test) | n/a |
| 6 | prime closed | 0.50 | 0 (Item 60 option 1) | 0.25 |
Mean over the 3 scored: (0.36 + 0.36 + 0.25) / 3 = 0.97 / 3 = 0.323.
