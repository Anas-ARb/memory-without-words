# Item 38 declared: candidate 1 (ramp cap plus heterosynaptic sum conservation), with the core-drive test first

Declared 2026-11-11 03:55, before launch. Approved in OWNER_QUEUE (review of Item 37: "ITEM 38 APPROVED: candidate 1 ... then candidate 2 once"). One cpx62, 12-job rule, cap 2 EUR. Design: audits/ca1_btsp_design_note.md section 8. Sources: audits/ca1_specificity_research.md.

An earlier draft of this file (commit 76890da) put candidates 1 and 2 together. The reviewer's Item 38 (committed 6add915) asks for candidate 1 alone, with candidate 2 as Item 39. This version follows the review. The per-memory gate code stays in a0/ca1learn.py behind NEURA_CA1L_GATE, unset in this item.

## Build (Python only, set 6 only, sub-flags default off)
- **a0/ca1learn.py, NEURA_CA1L_CAP=6.7:** per plateau cell, the mean depolarisation added by its potentiated set-6 inputs at this window's CA3 rates is held at or under 6.7 mV, by scaling that cell's (W - w0). Formula: dV = u x sum (W - w0) r.
  - u = tau_e / 1000 = 0.005 mV per weight unit per Hz (the kernel's current kick: a weight w adds w x tau_e mV.ms per spike).
  - Sources: the ramp per induction, 6.73 mV (F0002); about 15 mV from rest to threshold (F1199).
- **a0/ca1learn.py, NEURA_CA1L_CONS=1:** heterosynaptic sum conservation, c = 0 (strict, the default). On each plateau cell, if sum W > sum w0, the inputs silent in the window are scaled down (floor 0) until sum W = sum w0.
  - Concept: F0371, F1171 to F1173. Strength: [MODEL-ASSUMPTION] (F1188: no CA1 BTSP record of conserved total weight).
- **a0/ca1rec.py, NEURA_CA1L_DRIVE=1 (the review's added dW-check line):** for each memory, at the recorder's probe time, a mean-field excitatory drive in mV per CA1 cell:
  - the memory's whole core at its rates in probe a2 (core cued at the own place P), through the learned W and through the start w0;
  - the worst case "coremax" = 2.5 x w0 (every core synapse at the bound);
  - the EC place input at P and at the wrong place Q;
  - threshold distance theta = v_th - v_rest.
  - It is reported for the cells that plateaued for (memory, P), and for all CA1 cells.
  - It also gives G = 6.7 / (u x sum w0 r), the allowed (W - w0)/w0 per cell. u and G are thus computed on the gate run, before any outcome.
  - Inhibition is left out: [MODEL-ASSUMPTION: an upper bound on drive].
- **u and G before any outcome (rule: reused constants checked first):**
  - about 25 core synapses per CA1 cell (0.10 x a core of about 250);
  - the core fires at about 12 Hz under a cue;
  - drive at w0: 0.005 x 25 x w0 x 12 = 1.5 w0 mV, i.e. 1.35 to 4.3 mV for w0 0.9 to 2.85 (the two values in the repo's parameter files; the gate reads the real one);
  - so G = 6.7 / (1.5 w0) = 1.6 to 5.0;
  - the 36b median gain (0.6 w0) adds 0.9 w0 = 0.8 to 2.6 mV;
  - coremax = 2.5 x 1.5 w0 = 3.4 to 10.7 mV.
  - **Expected:** under theta (about 15 mV) even at the bound, before EC, so the cap should not bind and the hypothesis should be false.
- **Unit checks** (a0/test38_ca1learn.py and scratchpad test38drive.py, synthetic):
  - the cap binds at 1.0 mV (1.99 mV becomes 1.00 mV);
  - conservation restores the sum exactly (168.15 before and after);
  - the drive matches a hand computation in scale; the learned share is 1/3 at W = 1.5 w0;
  - the gate check script fails cleanly on output without drive data.
  - A 1% 1-day PC run with the flags on (84 s, rc 0, no traceback) forms no memories at 1%, so the drive code was checked only synthetically.

## Gates on the server (before any wave)
1. **Identity:** the 36b gate job (1 day, L1, w1001, seed 119) on this commit with all sub-flags unset must be bit-identical to the shipped 36b gate output (a0/bitid_cmp.py on keep, percell and run, plus cmp of the ca1learn and ca1rec json). It runs alongside gate 2.
2. **Content** (sub-flags on), required:
   - no traceback;
   - plateaus > 0;
   - potentiated synapses > 0;
   - CA1 non-zero in the probes;
   - cap and conservation counters present;
   - drive data for every memory.
   - **The median potentiated W in 1.2 to 2.5 is no longer required** (the review: the cap may lower it). It is reported.
3. **Suprathreshold decision (review rule):** the wave runs only if the core is suprathreshold at the wrong place. The mean over memories (plateau cells) of either of these must be at least 0.10:
   - the fraction with core + EC(Q) >= theta;
   - the fraction with coremax + EC(Q) >= theta.
   - **Otherwise: STATUS "STOP: core not suprathreshold at the wrong place", no wave, server down, report and re-plan candidate 1.**

## Jobs (only if gate 3 passes; same as 36b)
- L1 on w1001 seeds 119, 125, 126, 127, 128 and w1170 seeds 116, 117, 119, 120;
- g1 for L1 on the same 9 seeds;
- NEURA_CA1LEARN=1, NEURA_CA1REC=lesion, CAP 6.7, CONS 1, DRIVE 1;
- 18 jobs, 2 rounds of at most 12.

## Time and cost
- **If it stops at the gate:**
  - boot and setup about 10 min, gates about 15 min (two 1-day jobs at once; the 36b gate took about 15 min), fetch and down about 10 min;
  - 35 min = 0.58 h x 0.2452 = **about 0.14 EUR**.
- **If the wave runs:**
  - fast: 36b's measured 2.25 h plus the cheap update work, about 2.3 h x 0.2452 = **0.56 EUR**;
  - slow (2 x): 4.6 h x 0.2452 = 1.13 EUR.
- Cap 2 EUR, limit 520 min. Day total so far 10.81 EUR.

## Pass (if the wave runs; line 4 as in 36b)
- r_B on L1 above g1 by > 2 SE;
- lesion r_B <= 0.5 x r_B;
- r_B_Q lower than r_B, mean over the 18 L1 pairs;
- CA1 day 5 / day 2 <= 1.25 (and CA1i);
- CA3 means unchanged against 36b within 2 SE (never per seed; audits/2026-11-11_item37b_trace.md).
- **Item 39** (candidate 2, the per-memory gate, on top of candidate 1) runs only if 38 fails on r_B but wrong place and stability improve. Otherwise the close-out rule applies: CA1 line 4 is closed and the next stage is DG.

## Predictions

| Prediction | P |
|---|---|
| The identity gate passes (sub-flags off = 36b, bit for bit) | 0.90 |
| The gate STOPS: the core is not suprathreshold at the wrong place (both fractions < 0.10) | 0.75 |
| The cap binds on fewer than 5% of plateau-cell updates in the gate run | 0.85 |
| If the wave runs: r_B on L1 above g1 by > 2 SE | 0.15 |
| If the wave runs: r_B at the wrong place lower than at the own place | 0.40 |
| If the wave runs: CA1 stable (day 5 / day 2 <= 1.25) | 0.75 |
| If the wave runs: CA3 means unchanged against 36b within 2 SE | 0.90 |
| If the wave runs: line 4 passes as a whole | 0.07 |
