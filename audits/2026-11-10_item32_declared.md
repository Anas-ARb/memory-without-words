# Item 32 declared: line 8 (update on recall) on L1, the reference arm

Declared 2026-11-10 12:45, before any launch. This replaces the 12:40 draft, which was never launched: the launcher refused on a dirty tree, 0 EUR. The design follows the review of Item 31 in OWNER_QUEUE. One cpx62, 12-job rule, cap 2 EUR. Python flags only, no new code.

## Arm and seeds
- **L1:** `--dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0`.
- **Seeds that pass G2 on L1** (30b and 31), 9 seeds:
  - world 1001: 119, 125, 126, 127, 128;
  - world 1170: 116, 117, 119, 120.
- All 9 have IL references:
  - world 1001: 119 in i27/il, 125/126 in i30b, 127/128 in i31;
  - world 1170: 116/117 in w2_cloud, 119/120 in i31.

## Doses (all in this wave, declared before results)
- **P, the safe dose:** a plateau at D36a's per-window chance, on about 11 cells of the cued memory.
- **A, the stronger dose:** a plateau on every recruited cell of the cued memory (about 80). The raises are gated by the label-free gate in the recall window (a0/rcu.py with --dg-gate, as in 27b), not by the oracle.
- **C, the control:** a recall with no plateau.
- **Why A is in the same wave:** the review asks for a stronger dose only if P shows no measurable update. Running it together saves a second boot and a second save phase. If P passes, A is still reported as the recall cost of a larger dose.

## Phases (a0/i32_cloud.sh; save and resume on one commit, recorded in results/i32/STATE_COMMIT)
1. **Save at day 5:** 9 L1 runs, plus 1 g1 control (`--cf g1 --ref-arm g66d50`, world 1001 seed 119). 10 jobs, one round.
2. **Phase 2a, flag-off resume identity:** world 1001 seed 119 must be bit-identical (a0.bitid_cmp); otherwise the wave stops.
3. **Phase 2, recalls:**
   - 9 seeds x {P, C, A} x {bite, danger} = 54 jobs;
   - plus the g1 control resumed with A on bite (g1 must stay quiet under the strongest dose): 1 job;
   - 55 jobs, 12 at once.

**States:** deleted only after a clean finish; no EXIT trap touches them. The pull leaves them on the server.

## Time and cost
- **Phase 1:** one round, 108 min slow (about 1100 s per lived day), 52 min fast.
- **Phase 2a:** about 10 min.
- **Phase 2:** 55 / 12 = 4.6, so 5 rounds; a resumed recall takes 6 min fast (i27g) or about 13 min slow. So 30 min fast or 65 min slow.
- **Overhead:** about 25 min.
- **Totals:**
  - slow: 108 + 10 + 65 + 25 = 208 min = 3.47 h x 0.2452 EUR/h = **about 0.85 EUR**;
  - fast: 52 + 10 + 30 + 25 = 117 min, about 0.48 EUR.
- Cap 2 EUR, limit 400 min.

## Pass (review), per dose, on the cued memory
- **Measurable update:** recall rises against C by at least +0.03, beyond noise. Per memory-seed pair, d = (recruited after the dose) - (recruited after C). Mean d >= 0.03 and mean d > 2 x SE(d), over the 18 pairs.
- **Strict:** >= 0.90 after the dose (mean).
- **Other memory:** unchanged, |mean change against the save run| <= 0.02.
- **G2:** IN for the cued memory on all 18 pairs.
- **g1:** quiet after A (recruited <= 0.10, false strict <= 20).
- **Recall cost of each dose:** reported (strict, G2 and the other memory, against C).

## Predictions

| Prediction | P |
|---|---|
| Flag-off resume bit-identical | 0.90 |
| P shows a measurable update (d >= 0.03 and > 2 SE) | 0.20 |
| A shows a measurable update | 0.65 |
| A keeps G2 IN on all 18 | 0.35 |
| A keeps strict >= 0.90 | 0.60 |
| Line 8 passes with either dose | 0.30 |
| g1 stays quiet after A | 0.85 |
