# Item 29: the mixed-K gate live on unseen seeds, with K5 and K6 references. Declared before running (2026-11-09 18:45 PC clock)

Approved by the review assistant at 18:55 (OWNER_QUEUE.md). It launches only after the i27 wave ends, its results are home and the Hetzner list is empty (one server at a time). 12-job rule, cap 2 EUR. **The mixed rule is a new knob chosen after looking (27a and 28a).** Seeds 121 to 124 have never been run. [MODEL-ASSUMPTION: as the K6 arm, plus a plateau-history-dependent argmax threshold.]

## Build (`a0/dgt.py`, new token `gYmO`; every earlier spec unchanged)

- `--dg-gate hard:p5:g5m6` adds the per-cell first plateau time (first_t, kept like the engram time) and a second argmax tag at the old-cell threshold.
  - A raise onto a young post cell (first plateau ever in this window) needs the argmax tag at 5.
  - A raise onto an older post cell needs it at 6.
  - DG tag (top 5%) and engram tag (1 day) as before.
  - In the recall window (a0/rcu.py) the old-cell tag (6) is used.
- **Checks before launch:**
  1. 1% runs on the last commit against this change, for K6 and K5 specs: identical outputs except wall time and path.
  2. A 1-day full-scale check of `g5m6`, run on the server before the wave, as in Item 25. The wave is refused unless:
     - there is no traceback;
     - the counters show gK 5, gKo 6, gtag_frac_mean > 0 and checked > 0.

## Jobs (one cpx62; DG cores 1.7 + CA3i x 1.5, `--dg-e3`, cap 12, TC s3, cue30, PC1, RP, iLTD, world 1001, 5 days, exact stream)

| Arm | Seeds | Jobs |
|---|---|---|
| mixed `hard:p5:g5m6` | 121, 122, 123, 124 | 4 |
| K5 `hard:p5:g5` | 121, 122, 123, 124 | 4 |
| K6 `hard:p5:g6` | 121, 122, 123, 124 | 4 |
| g1 control, mixed (`--cf g1 --ref-arm g66d50`) | 121, 122 | 2 |

- **Packing:** 14 jobs at most 12 at a time (12-job rule; 14 x 2 GB would exceed 30 GB), so the last 2 start when slots free.
- **Time and cost, at the speed observed in i27** (about 19 min per lived day with 11 jobs, twice Item 26):
  - one round about 100 min, with the last 2 jobs adding about 100 min more;
  - plus 10 min check, 10 min boot, 5 min copy;
  - about 225 min = 3.75 h x 0.2452 = **about 0.92 EUR** (cap 2).
  - At Item 26's speed it would be about half that.
- **No IL reference exists for seeds 121 to 124**, so G1 and G2 are not computable there (stated, not hidden). They are reported where computable: none in this wave.

## Lines (review): for the mixed rule on seeds 121 to 124

- mean strict >= 0.90;
- line 7 gap <= 0.10 (a0/add_split2.py);
- mean recruited >= 0.5;
- g1 quiet (121, 122);
- G1 and G2 where computable (none here).
- **If it passes, it becomes the reference arm.** If it lands between K5 and K6 without passing both, I report that plainly, keep K6 as reference, and go on to the lines 8 and 9 results.

## Predictions

| Prediction | P |
|---|---|
| Flag-off identical and the 1-day check passes | 0.85 |
| Mixed mean strict >= 0.90 on 121 to 124 | 0.35 |
| Mixed line 7 gap <= 0.10 | 0.45 |
| Mixed mean recruited >= 0.5 | 0.85 |
| Mixed passes all its lines | 0.15 |
| Mixed lies between K5 and K6 on both strict and recruited (seed means) | 0.65 |
| K6 on 121 to 124 again has strict >= 0.90 mean (replicates Item 26) | 0.60 |
