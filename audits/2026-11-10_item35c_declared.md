# Item 35c declared: a completion-specific CA1 score (uncued-half probe)

Declared 2026-11-10 20:30, before launch. Approved in OWNER_QUEUE (review of 35b). One cpx62, 12-job rule, cap 2 EUR.

## Build
- **New probe in a0/ca1rec.py:** **aB**, the uncued half B cued alone at the own place P, with EC place input on. It sits next to 35b's a0, a1, a2, b0, b, c0 and c, behind the same env flag (NEURA_CA1REC).
- **Score:**
  - r_B = corr(a1 - a0, aB - a0). The cue A never drives B's CA3 cells directly, so CA1 under A can resemble CA1 under B only if CA3 recruited B from A (completion).
  - r_B_lesion = corr(c - c0, aB - a0): A cued with CA3 -> CA1 cut.
  - r_B_other: the same as r_B against the other test memory's (aB - a0).
- **Checks before launch, on the PC (12.8 GB free, no game):**
  - 1% bit identity, flag on against flag off;
  - a full-scale 1-day content check (seed 119) with aB recorded and non-zero CA1.

## Jobs (NEURA_CA1REC=lesion; 18 jobs, 2 rounds of at most 12)
- **L1:** world 1001 seeds 119, 125, 126, 127, 128; world 1170 seeds 116, 117, 119, 120.
- **g1 for L1** (`--cf g1 --ref-arm g66d50`) on the same 9 seeds, so each arm has 18 memory pairs.

## Time and cost
- **Fast:** 2 rounds x 52 min + 25 min = 129 min = 2.15 h x 0.2452 EUR/h = **about 0.53 EUR**.
- **Slow:** 2 x 108 + 25 = 241 min, about 0.99 EUR.
- Cap 2 EUR, limit 480 min.

## Pass (review)
- **Line 4 (revised):**
  - mean r_B on L1 above g1's mean r_B by > 2 SE (the SE combined from both arms' 18 pairs);
  - AND mean r_B_lesion <= 0.5 x mean r_B on L1;
  - AND r_B > r_B_other on >= 16 of 18 L1 pairs.
- **Line 6:** the same on the 8 world-1170 L1 pairs against the 8 world-1170 g1 pairs.
- **Line 5 (g1 quiet):** r_B on g1 is not above 0 by > 2 SE.
- **Measurement:** the CA1 spikes added at the own place and at the wrong place, with 18 g1 pairs. [MODEL-ASSUMPTION]
- **If r_B on L1 is not above g1:** the report says "CA1 does not carry completion without learning", stops this branch, and runs no extra waves. Next would be CA1 learning (BTSP), with a design note first.

## Predictions

| Prediction | P |
|---|---|
| 1% bit identity and a non-zero aB at full scale | 0.85 |
| Mean r_B on L1 above g1 by > 2 SE | 0.55 |
| r_B_lesion <= 0.5 x r_B on L1 | 0.70 |
| r_B > r_B_other on >= 16 of 18 L1 pairs | 0.45 |
| g1 r_B not above 0 by > 2 SE (line 5) | 0.60 |
| Line 4 passes (all three parts) | 0.30 |

**Checks before launch (2026-11-10 20:35): PASS.**
- 1% flag on against off: bit-identical, 33 of 33.
- Full-scale 1-day content check (seed 119): 0 tracebacks; aB recorded, with CA1 at 44 and 58 spikes.
- Day-1 single-seed values (not part of the result):
  - bite: r_B 0.35, r_B_lesion -0.07, r_B_other -0.05;
  - danger: r_B 0.46, r_B_lesion 0.04, r_B_other 0.06.
