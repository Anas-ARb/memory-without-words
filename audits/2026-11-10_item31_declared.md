# Item 31 declared: replicate L1 (CA3i to CA3 x 2.0) against K6 on unseen seeds

Declared 2026-11-10 10:20, before any launch. Approved in OWNER_QUEUE (review of 30b). One cpx62, 12-job rule, cap 2 EUR. Python flags only (as 30b); no new code.

## Arms (all with `--dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7`)
- **K6:** `--w-ca3i-ca3 4.5` (CA3i x 1.5, the current reference).
- **L1:** `--w-ca3i-ca3 6.0` (CA3i x 2.0, the candidate).

## Jobs (12, one round)

| Job | Seeds | n |
|---|---|---|
| L1 | w1001 127, 128; w1170 119, 120 | 4 |
| K6 | w1001 127, 128; w1170 119, 120 | 4 |
| IL reference (world 1001) | 127, 128 | 2 |
| IL reference (world 1170) | 119, 120 | 2 |

- The IL references make G2 and G1 computable on all 8 memory-seeds.
- **g1 control for L1:** not in this wave. It would be a 13th job, so a second round, about doubling the wall time. L1's g1 control was quiet in 30b (s119: recruited 0.050, false strict 2.0).
- This is the conservative choice; I will say so in the report.

## Time and cost (one round of 12)
- **At the slow host speed** (about 1100 s per lived day, as in 30b): a 5-day job is about 5 x 1100 s = 92 min, plus probes, so about 108 min.
- **Overhead:** about 20 min (boot, venv, guard, pull). No 1-day check: L1 is not new code; it ran 22 jobs in 30b.
- **Total, slow:** about 128 min = 2.13 h x 0.2452 EUR/h = **about 0.52 EUR**.
- **At the fast speed** (52 min per job): about 72 min, about 0.29 EUR.
- Cap 2 EUR, limit 260 min.

## Pass for adoption (review)
For L1, on the 4 seeds:
- mean strict >= 0.90;
- mean recruited >= 0.5;
- G2 IN on all 8 computable memory-seeds;
- line 7 gap (a0/add_split2) not worse than K6's on the same seeds.

g1 quiet is carried from 30b, as above. Per-seed recruited and the recall cost against K6 are reported. If recruited is under 0.5 on both world-1170 seeds again, that is reported as a recall limit of L1 on world 1170, and L1 stays a candidate.

## Predictions

| Prediction | P |
|---|---|
| L1 passes the adoption lines | 0.40 |
| L1 G2 IN on all 8 | 0.65 |
| L1 mean recruited >= 0.5 | 0.55 |
| L1 recruited under 0.5 on both world-1170 seeds | 0.40 |
| L1 mean strict >= 0.90 | 0.80 |
| K6 has at least one G2 OUT on these seeds | 0.70 |

## Checks before launch
- A 1% smoke of L1 on each world, from a clean export.
- Then the wave. No checkpoint resume is involved.
