# Item 30b declared: level levers for G2 on K6 (one server wave)

Declared 2026-11-10 03:55, before any launch. It launches after Item 29: one server at a time, after Item 29's exit, an empty Hetzner list and a clean tree. Approved in OWNER_QUEUE (Item 30, review 01:55). Item 30a named no model lever, so the two default levers are tested. Python flags only, already in a0/d47.py; no new code, no kernel change.

## Arms (K6 base: `--dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 4.5 --dg-gate hard:p5:g6`)

| Arm | Change | Flags |
|---|---|---|
| L1 | CA3i to CA3 x 2.0 (from x 1.5) | `--w-ca3i-ca3 6.0` |
| L2 | DG core dose 1.4 (from 1.7) | `--dg-instruct core:1.4` |
| L3 | both | `--w-ca3i-ca3 6.0 --dg-instruct core:1.4` |

## Seeds

**Failed G2 on K6**, with IL references:
- world 1001 seed 119 (bite 1.36);
- world 1170 seeds 116 and 117 (danger 1.89 and 1.57).

**Unseen:**
- world 1001 seeds 125 and 126;
- IL references run for them in this wave, so G2 is computable;
- K6 run on them too, as the same-seed reference.

## Jobs

| Job | Seeds | n |
|---|---|---|
| L1, L2, L3 | w1001 119, w1170 116, w1170 117, w1001 125, w1001 126 | 15 |
| K6 reference | w1001 125, 126 | 2 |
| IL reference | w1001 125, 126 | 2 |
| g1 control per lever (`--cf g1 --ref-arm g66d50`) | w1001 119 | 3 |
| **Total** | | **22** |

## Time and cost (12-job rule, measured speed)
- In i27, a 5-day job took about 108 min with 11 to 12 at once.
- 22 jobs at 12 at once: 2 rounds, 2 x 108 = 216 min.
- Overhead: about 30 min (boot, venv, guard, 1-day check of L3, pull).
- Total about 246 min = 4.1 h x 0.2452 EUR/h = **about 1.01 EUR**. Cap 2 EUR, limit 400 min.

## Pass (each lever, as approved)
- G2 IN (<= 1.25) on all computable memory-seeds: 10, from 5 seeds x 2 memories.
- Mean strict >= 0.90.
- Mean recruited >= 0.5.
- g1 quiet (recruited <= 0.10 and false strict <= 20).
- Line 7 (a0/add_split2) gap not worse than K6's.
- Report the recall cost of each lever: recruited against K6 on the same seeds.

## Predictions

| Prediction | P |
|---|---|
| L1 (CA3i x 2.0) passes | 0.25 |
| L2 (core 1.4) passes | 0.25 |
| L3 (both) passes | 0.30 |
| Every lever lowers the w1170 danger G2 below K6 on both seeds | 0.60 |
| L3 keeps mean recruited >= 0.5 | 0.50 |
| K6 on 125 and 126 has G2 IN on all 4 memories | 0.55 |

## Checks before launch
- A 1% smoke for L3 from a clean export.
- A 1-day full-scale check of L3 on the server; the wave is refused on a traceback.
- Flag-off is not relevant: no code changes.
