# Item 36b declared: the first CA1 learning test (BTSP on CA3 -> CA1, "set 6")

Declared 2026-11-10 23:10, before launch. Approved in OWNER_QUEUE (review of 35c, Item 36). Design: audits/ca1_btsp_design_note.md. One cpx62, 12-job rule, cap 2 EUR.

## Build (Python only, no kernel change)
- **a0/ca1learn.py:** set-6 BTSP, behind env NEURA_CA1LEARN: "1" writes the update, "dry" computes it without writing.
  - Plateaus: D36a's hazard per plastic visit window, gated to the top 20% of CA1 cells by EC input at the place, rng [seed, 39, window].
  - Update: Milstein eq. 1 at 1 ms, ET full 12.4 Hz, W in [0, 2.5 x w0].
  - Output: <tag>_ca1learn.json.
- **a0/ca1rec.py:** new probe bB (the uncued half at the wrong place Q), giving r_B_Q.
- **Fix found in the PC content check (23:00):** this circuit records the CA3 raster at 1 row per ms, not per kernel step as B1R assumed. ca1learn now accepts both layouts.

## Checks
- **1% bit identity, flag off against NEURA_CA1LEARN=dry plus the recorder: PASS** (33 of 33; the dry run had 5 plastic windows and 0 plateaus at 1%).
- **The full-scale 1-day content check on the PC was stopped** (PC low on memory, the Claude Code memory guard). Per the owner rule (08:31, do not load the PC), it moves to the server **as a gate before the wave**: a0/i36b_cloud.sh first runs a 1-day L1 job (seed 119) with learning on. The wave is refused unless:
  - there is no traceback;
  - plateaus are > 0;
  - **the dW check passes:** the median W of potentiated set-6 synapses is in 1.2 to 2.5 (the design note's rule);
  - CA1 is non-zero in the recorder's place-gated probes.
- **If the gate fails:** STATUS FAILED, the server comes down, and the result is reported for review. That costs about 20 min, about 0.1 EUR.

## Jobs (NEURA_CA1LEARN=1, NEURA_CA1REC=lesion; 18 jobs, 2 rounds of at most 12)
- **L1:** world 1001 seeds 119, 125, 126, 127, 128; world 1170 seeds 116, 117, 119, 120.
- **g1 for L1:** the same 9 seeds (the same CA1 learning, no CA3 memory core).

## Time and cost
- **Fast:** gate 15 + 2 x 52 + 25 = 144 min; with + 20% raster overhead on the jobs, about 165 min = 2.75 h x 0.2452 EUR/h = **about 0.67 EUR**.
- **Slow:** 25 + 2 x 108 x 1.2 + 25 = 309 min, about 1.26 EUR.
- Cap 2 EUR, limit 520 min.

## Pass (review)
- **r_B on L1 above g1 by > 2 SE.**
- **Lesion r_B <= 0.5 x r_B.**
- **r_B_Q (wrong place) lower than r_B (own place)**, mean over the 18 L1 pairs.
- **CA1 stable:** day 5 / day 2 <= 1.25, with rates near the targets.
- Also reported:
  - CA3 unchanged against 35c (recall and strict on the same seeds);
  - the per-world results (line 6);
  - the set-6 W distribution.

## Predictions (from the design note)

| Prediction | P |
|---|---|
| The dW check passes on the gate | 0.55 |
| r_B on L1 above g1 by > 2 SE after learning | 0.45 |
| r_B at the wrong place lower than at the own place | 0.60 |
| CA1 stays stable (day 5 / day 2 <= 1.25) | 0.70 |
| CA3 results unchanged | 0.95 |
