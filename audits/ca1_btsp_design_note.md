# CA1 learning design note: BTSP on CA3 -> CA1 (Item 36a, 0 EUR, no run)

2026-11-10 22:55. Approved in OWNER_QUEUE (review of 35c).

**Status 2026-11-11 01:40 (Item 36b, audits/2026-11-10_item36b_report.md): line 4 FAILS.** The dW check passed (gate median 1.457; 5-day median 1.61, 3.2% potentiated), but r_B on L1 is 0.466 against g1 0.522, r_B at the wrong place is 0.512 (not lower), and CA1 day 5 / day 2 is 1.258 on L1. CA1 learned the cores' activity, not which half belongs at which place. Next step awaits the reviewer (research first recommended).

**Why:** without learning, CA1 receives CA3's completion as an amount, not as a pattern. In 35c, r_B was 0.485 on L1 against 0.516 on g1, because the EC place input decides which CA1 cells respond (audits/2026-11-10_item35c_report.md). Learning on CA3 -> CA1 is what can make a CA3 memory pattern drive a specific CA1 pattern.

L1 stays the fixed CA3 reference. Python only, with a flag that is off by default and bit-identical when off. **No kernel change is needed** (see 5).

## 1. The idea (facts)
- **Plateau-gated potentiation:** in CA1, a dendritic plateau potentiates the CA3 (Schaffer) inputs active within seconds of it, through behavioral timescale synaptic plasticity, BTSP.
  - Fields form in 1.4 laps naturally and 5.1 when induced (F0037, F0038, F0156, F0157).
  - Plateau 300 ms, refractory 500 ms (F0056, F1072).
  - Eligibility trace and instructive-signal time constants: tau_ET 864 ms, tau_IS 543 ms (F0601).
  - Weight rule: Milstein 2021 eq. 1 (F1118). Bounded W, 1 to 2.5, a MODEL-ASSUMPTION (F0001).
- **Plateaus need EC layer III input** (the instructive signal; F0603, F1084, F1121, F1036, F1305) and a well-timed EC plus CA3 input (F1127). EC3 inhibition lowers plateau probability (F0047, F0053, F0164).
- **So, in the model:**
  - a CA1 cell can plateau during a visit window in which an event group is on and EC carries the place input;
  - the chance is higher for cells with strong EC drive at that place;
  - the plateau then potentiates the CA3 inputs that were active, which are the memory's CA3 cells at that place.
  - After learning, those CA3 cells (cued directly, or recruited by completion) should drive those CA1 cells.

## 2. What is plastic and what is fixed
- **Plastic, in Python after each plastic visit window:** CA3 -> CA1 excitatory synapses onto the 400 "ca1" cells (pre in CA3, post in CA1, kind 0, plastic 0 in the kernel). Call this set 6. The kernel never changes it; a0 integrates btsp_dw over the window, as a0/ca1btsp.py does for set 5 (CA3 -> CA1r).
- **Fixed:**
  - EC -> CA1, CA1 <-> CA1i, and every CA3, DG and EC synapse;
  - L1's CA3 learning, unchanged (the flag does not touch CA3);
  - the CA1r route and its set 5 (B1R stays off).

## 3. The rule (a0/ca1btsp.py adapted to set 6; one new module a0/ca1learn.py)
- **When:** in each plastic visit window with event groups on and a place visited, during the 5 lived days.
- **Who plateaus:**
  - Candidates: each CA1 cell not yet formed for (place, group), the same "formed" bookkeeping as B1R.
  - Chance per window: pw = 1 - exp(-h_s x window), D36a's hazard as in B1R, times an EC-drive factor. The factor is 1 for the CA1 cells in the top 20% of EC input weight from that place's active EC cells, and 0 otherwise.
  - Onset: uniform in the window.
  - Draws from rng [seed, 39, window].
  - [MODEL-ASSUMPTION: the EC-drive gate stands for EC3 instructive input; the 20% cut and its sharpness are set before results, not tuned.]
- **Update:**
  - Milstein eq. 1 at 1 ms over the window: ET from the presynaptic CA3 spikes recorded in the window, IS from the plateau.
  - W is bounded in [0, 2.5 x w0]. Its depression term (km q-) keeps weights bounded with no extra normalisation.
- **Scale (the B1R lesson, HANDOFF.md:182-184):**
  - With ET full at 40 Hz, B1R gave W p99 1.005 (no learning), because model CA3 fires about 4 Hz.
  - Set 6 uses **ET full = 12.4 Hz**: the owner-declared B1R scale (a), matching the model's active-CA3 rate.
  - Under the "reused constants are checked first" rule, the expected dW is computed on a 1-day run before any wave (section 6). If the median W of potentiated synapses is not between 1.2 and 2.5, the item stops for review.

## 4. Readout and lines (CA1 checklist lines 2, 4, 5, 6; 35c's scorer reused)
- **Line 4 (recall from CA3 output, now learned):** mean r_B on L1 above g1 by > 2 SE.
  - g1 gets the same CA1 learning, but it has no CA3 memory core to bind.
  - Also: r_B_lesion <= 0.5 x r_B.
- **Specificity across places (review):** r_B at the wrong place Q lower than at the own place P. New probe bB, the uncued half B at Q, so that r_B_Q = corr(b - b0, bB - b0).
- **Line 2, stability:** CA1 day 5 / day 2 <= 1.25 and CA1i day 5 / day 2 <= 1.25. Rates near the S10c targets: CA1 0.55 Hz, CA1i 12.9 Hz (L1 sat at 0.30 to 0.34 Hz without learning).
- **Line 5:** g1 r_B shows no rise above its 35c value by > 2 SE.
- **Line 6:** line 4 on world 1170 alone.
- **CA3 unchanged:** CA3 recall and strict precision equal to 35c's L1 runs on the same seeds (the flag touches only set 6).

## 5. Kernel question
- **None needed.** Set 6 is a Python update of c.w after each window. It uses the window's recorded CA3 raster (run(record=True)), exactly as B1R did for set 5.
- **Cost:** recording the CA3 raster in plastic windows adds memory and time. B1R ran it at full scale (0.14 EUR wave), so the wave is expected to fit the 12-job rule.

## 6. First test (Item 36b), to be declared before launch
- **Build:** a0/ca1learn.py (set 6), behind env NEURA_CA1LEARN; a0/ca1rec.py gains the bB probe.
- **Pre-launch checks:**
  - 1% flag on against off: bit-identical, with no plateaus at 1% if the cores are absent. Also a dry mode: update computed, not written, run equal to flag off.
  - A full-scale 1-day content check on the PC: the plateau count per window, and the W distribution after day 1 (the dW check above), with CA1 non-zero.
- **Jobs:** L1 and g1, each with CA1 learning and the recorder, on the 9 seeds (w1001 119, 125 to 128; w1170 116, 117, 119, 120). 18 jobs, 2 rounds.
- **Cost:**
  - fast: 2 x 52 + 25 = 129 min, about 0.53 EUR, plus the raster overhead (say + 20%, about 0.64 EUR);
  - slow: about 1.2 EUR.
  - Cap 2 EUR.

## 7. Predictions (for 36b; repeated in its declaration)

| Prediction | P |
|---|---|
| The dW check passes (median potentiated W in 1.2 to 2.5) at the 12.4 Hz scale | 0.55 |
| r_B on L1 above g1 by > 2 SE after learning | 0.45 |
| r_B at the wrong place lower than at the own place | 0.60 |
| CA1 stays stable (day 5 / day 2 <= 1.25) | 0.70 |
| CA3 results unchanged | 0.95 |

## 8. Item 38 design (2026-11-11, after audits/ca1_specificity_research.md and the review of Item 37)
- **What 36b showed:** the set-6 rule learned the cores' activity on the same 20% of CA1 cells for every memory at a place. Nothing depressed the inputs of other memories.
- **Item 38 = candidate 1 only** (review):
  - **NEURA_CA1L_CAP=6.7:** the learned mean depolarisation per CA1 cell is at most 6.7 mV, the ramp per induction (F0002).
  - **NEURA_CA1L_CONS=1:** heterosynaptic sum conservation, c = 0. When a plateau cell's set-6 sum rises above its start, the inputs silent in that window are scaled down until it is back [MODEL-ASSUMPTION: strength].
- **The review's direct test of the hypothesis "the core alone is suprathreshold at the wrong place"** (NEURA_CA1L_DRIVE=1 in a0/ca1rec.py):
  - per-cell mean-field core drive in mV at P and Q, with theta and G, measured on the 1-day gate run before any wave;
  - if the core (learned, or at the 2.5 w0 bound) plus EC at Q is not over theta for at least 10% of the memory's plateau cells, the item stops with no wave and candidate 1 is re-planned.
- **Expected from the numbers** (declaration): drive 1.35 to 4.3 mV at w0 and 3.4 to 10.7 mV at the bound, against theta about 15 mV. So a STOP is the likely outcome (P 0.75).
- **Candidate 2** (per-memory gate, NEURA_CA1L_GATE=mem:rho) is built and unit-checked, but unset. It is Item 39, only if 38 fails on r_B while wrong place and stability improve.
- **Not changed:**
  - the 36b plateau draws, hazard, ET scale and Eq. 1;
  - the CA3 side and the kernel.
  - With all sub-flags unset, the run is the 36b run bit for bit (checked on the server before the wave).
- **Declaration:** audits/2026-11-11_item38_declared.md.
