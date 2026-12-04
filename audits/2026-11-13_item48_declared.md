# Item 48: gain limit on the se arm via the existing `--w-ca3i-ca3`. ONE value, staged. Declared before any run

Written 2026-11-13 (PC clock, see AGENT_LOG). Authority: "ITEM 48 APPROVED ... STAGED to save money" (reviewer, OWNER_QUEUE). Existing argument, no new code path, no kernel change.

## The value (reviewer (1)): `--w-ca3i-ca3 6.25`, by the declared rule, arithmetic shown
- **Rule:** the value at which the se arm's CA3 day-5 rate equals the reference's.
- **Inputs (a0/pick48.py, audits/scores/2026-11-13/pick48.json, 0 EUR):**
  - same-seed pairs K6 (w 4.5) vs L1 (w 6.0) from Item 31, 4 unseen seeds, 2 worlds;
  - ln(CA3 d5 L1 / K6) / 1.5 per seed: -0.086, -0.114, -0.114, -0.102. Mean b = **-0.104 +- 0.006** per unit w;
  - se raises CA3 d5 by **+2.3%** (47c K watch, 9 seeds).
- **Arithmetic (log-linear in w):** w = 6.0 + ln(1 / 1.023) / (-0.104) = 6.0 + 0.0227 / 0.104 = **6.22**, rounded to the 0.25 grid = **6.25**.
- One value only. No second value, no tuning on results.
- **Plainly:** this is a small step, one sixth of the K6 -> L1 step that cost -0.016 recruited. The rule matches CA3 rate, which se raised only 2.3%, while se raised mean G2 by 0.27. So the rule may give too little inhibition to fix G2. That is a prediction, below.

## Stage 1 (reviewer (2), cap EUR 0.40)
- **Arm:** L1 arguments with `--dg-gate hard:p5:g6:se --w-ca3i-ca3 6.25`. File tag `..._dgghardp5g6se_ii6.25`.
- **7 jobs on one cpx62, one round:** w1001 s119, s127, s128; w1170 s116, s117, s119, s120 (the seeds with a G2 failure under se or sd50).
- **Paired against** the same L1 references as 47c and 47d (45c / 47a), IL refs as 47c.
- **Pre-launch gate (clean export, 1%):** the reference is bit-identical to 47b's 1% reference; the arm 1% run is clean, has the `_ii6.25` tag and differs from 47b's se 1% run.
- **Tripwires:**
  - day-3 CA3 ratio < 0.60 on w1001 s127;
  - first finished job recruited < 0.40 or strict < 0.88;
  - **reviewer early look (a0.trip48, tested on 47d: w1170 s117 1.639 rc 2, w1001 s128 0.961 rc 0, ref w1170 s119 0.810 rc 0):** stop when ANY of w1170 s117, w1170 s119, w1001 s128 finishes with danger G2 > 1.4.
  - The 7 jobs run in parallel and finish within minutes of each other, so stopping saves little.
- **Cost:** setup 8 + gate 2 + jobs 60 + fetch 4 = 74 min = 1.23 h x 0.2452 = **0.30 EUR**; JOB_CAP_EUR **0.40**.
- **Spend before:** TODAY (13 Nov) 0.80 EUR; CUMULATIVE about 16.91 EUR.

## Stage 1 lines -> next step
- **Go to Stage 2 (cap 0.30)** only if G2 is in range (bite and danger <= 1.25) on **>= 6 of the 7 seeds** AND recruited is above the reference by > 2 SE on these 7 (paired).
- **Otherwise STOP (reviewer (5)):** write ONE summary of the recall / place-guard trade-off from 47a, 47c, 47d and Item 48 (arm, recruited, strict, G2 count), 0 EUR. No second value.
- **Stage 2 and final lines (reviewer (3), (4)):** w1001 s125, s126 and the g1 control; recruited up > 2 SE and on >= 7 of 9; strict >= 0.90; G2 >= 15 of 18; g1 quiet; K watch +-5% CA3 d5 and CA3i in [0.5, 2]; w1170 recruited >= 0.5. A pass is reported as L2, and CA3 lines 7 and 9 are re-scored on it at 0 EUR.

## Predictions (Brier after scoring)

| # | Prediction | P |
|---|---|---|
| 1 | Pre-launch gate passes | 0.90 |
| 2 | Early look or a tripwire stops the wave | 0.45 |
| 3 | CA3 d5 arm/ref - 1 within +-1% (the rule's aim), on the 7 seeds | 0.55 |
| 4 | Recruited above the reference by > 2 SE on the 7 | 0.85 |
| 5 | G2 in range on >= 6 of 7 seeds (Stage 2 gate) | 0.15 |
| 6 | Stage 1 passes (5 and 4) | 0.13 |

- **Point predictions:** mean G2 on the 14 memory-seeds about 1.10 (se on the same 7: about 1.17); recruited about 0.65 (se 0.66, ref 0.53).

## Note for the reviewer (not acted on)
- One value per paid run is slow here, because nothing measures G2 against w between 6.0 and wherever G2 comes back.
- Two or three values in one wave (for example 6.25, 7.0, 8.0, on 2 servers, about the same wall time) would draw the trade-off curve in one run. It needs your approval and a cap; not done.
