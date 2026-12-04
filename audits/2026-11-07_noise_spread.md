# Noise-only spread of every gate, and what it means for earlier verdicts (2026-11-07; no run, thresholds unchanged)

Source: NZ arms on CX base ii. Exact and control differ only in the noise seed. `a0/noise_spread.py`, `results/noise_spread.json`, `results/noise_spread_slopes.json`.

**Main result:** G3's CA3 half cannot separate anything: noise SD 0.18 on a line of 1.15. **TC ii s34's two G3 fails were noise-level bumps, not drift**, and CX ii's drift is real, shown by CA1r and CA3i. Upper-cue "5 of 8" means 3 to 7 by noise. A slope on CA1r and CA3i would separate these runs cleanly.

**How much to trust the SDs:** 4 seeds, 3 streams, one case. That is about 8 degrees of freedom, so a true SD could be about 0.7 to 1.9 x these values. They come from CX ii, the leakiest state; TC may be quieter. Treat them as a working scale, not a constant.

## 1. Noise-only spread (one run, CX ii, g66)

| Measure | Value | SD per run | Largest control - exact |
|---|---|---|---|
| Upper rise, per memory | 1.11 | **0.07** | 0.16 |
| Steady rise, per memory | 0.47 | 0.08 | 0.22 |
| G1 ratio vs IL, per memory | 2.67 | **0.12** | 0.26 |
| G2 ratio vs IL, per memory | 2.30 | **0.20** | 0.70 |
| RR ratio, per memory | 2.19 | **0.22** | 0.76 |
| RR rise (Hz) | 5.4 | 1.1 | 3.5 |
| False recall, per seed | 4.9% | **1.9 points** | 2.4 |
| G3 CA3, day 5 / day 2 | 1.30 | **0.18** | 0.23 |
| G3 CA1r, day 5 / day 2 | 2.00 | **0.11** | 0.16 |
| CA3i, day 5 / day 2 | 1.64 | 0.02 | 0.04 |

SD for G3 uses 3 streams (exact, control, live). Others agree within about 0.03 either way, except false recall (1.5 to 1.9).

Which memories flip on noise alone:
- **Upper pass:** control flips none; live flips 2 of 8 (115 bite, 118 danger) in opposite directions, so the count stays 5.
- **RR pass:** control flips 1 of 8 (115 bite).

## 2. Earlier verdicts against that spread

| Verdict | Against noise | Reading |
|---|---|---|
| **CX ii fails G3 (CA1r 1.82 to 2.11)** | 5 to 8 SD over the line | **Real.** CA3 alone (1.22 to 1.33, 0.4 to 1.0 SD) would not have shown it |
| **TC ii s34 G3 fails** (116: CA3 1.22; 117: CA3 1.45, CA1r 1.29) | 0.4 and 1.7 SD | **Within noise.** Its CA3i slope is negative. I reported this as "s34 costs drift in base ii", and that claim is withdrawn |
| IL ii G3 fails (115, 117: CA1r 1.25 to 1.29) | 0.0 and 0.3 SD | Within noise |
| IL i G3 fail (116: CA3 1.25) | 0.6 SD | Within noise |
| CX i passes (CA1r 1.19 to 1.25) | 0.0 to 0.5 SD | Within noise: pass is not established either |
| TC i, TC ii s3 passes | CA1r 1.7 to 3.8 SD under the line | Real on CA1r |
| CX ii G1 (1.8 to 3.5) and G2 (2.0 to 2.7) fails | at least 4.6 and 3.8 SD over 1.25 | **Real leak** |
| TC G1 worst 1.14, G2 worst 0.97 | 0.9 and 1.4 SD under 1.25 | Most pass; TC i s3's worst memories are within noise |
| CX ii upper 5 of 8 | 4 rises (0.92 to 1.06) within 2 SD of 1.0 | **3 to 7 of 8**; 3 certain passes |
| CX ii RR 5 of 8 | 3 of the passes and 2 of the fails within 2 SD of 2.0 | **2 to 7 of 8** |
| RR "8 of 8 -> 5 of 8" | Failures driven by background, 1.7 to 4.2 SD | Effect real in size; exact count isn't |
| False recall, TC ii s34 14.6% against 9 to 10% | about 2.6 SD, on a 4-seed mean about 5 SE | Probably real |
| False recall, CX ii 4.9% against RP 4.3% | under 1 SD | No difference |

Because CA3's SD is so wide, nearly every CA3 G3 call is within 2 SD of its line. Those verdicts rest on CA1r or on nothing.

## 3. Proposed G3 rule (for your decision; nothing changed)

Why CA3 is noisy: the day bumps of about +20% fall on random days. A ratio of two single days reads them directly. CA3i, which follows the whole population, barely moves (SD 0.02).

**Proposal:** replace day 5 / day 2 with the **slope across all 5 days** (relative per day), on **CA1r and CA3i**, judged on the **mean over seeds**, with CA3 reported only.

| Slope per day | SD per run | SE, 4 seeds |
|---|---|---|
| CA3i | 0.004 | 0.002 |
| CA1r | 0.017 | 0.009 |
| CA3 (reported only) | 0.033 | 0.017 |

Lines: **CA1r at most 0.075 and CA3i at most 0.05.** These are today's limits carried over: a 1.25 rise across 3 days is about 0.075 per day, and 1.15 is about 0.05.

| Run | CA3i slope | CA1r slope | Proposed | Today's G3 |
|---|---|---|---|---|
| CX ii | 0.114 | 0.191 | **fail** | fail 4 of 4 |
| CX i | 0.020 | 0.057 | pass | pass 4 of 4 |
| IL ii | 0.024 | 0.056 | pass | fail 2 of 4 |
| IL i | -0.012 | 0.018 | pass | fail 1 of 4 |
| TC ii s34 | -0.013 | 0.024 | pass | fail 2 of 4 |
| TC ii s3 | -0.018 | 0.008 | pass | pass 4 of 4 |
| TC i s3 | -0.030 | -0.005 | pass | pass 4 of 4 |
| TC i s34 | -0.034 | -0.015 | pass | pass 4 of 4 |

The nearest pass is about 2 SE under the CA1r line (IL ii and CX i). CX ii is about 13 SE over. Three runs that failed G3 change verdict, all of them ones the noise table marks as within noise.

**Limit:** I picked this rule after seeing these same runs, so its fit here is not evidence for it. It should be confirmed on the next waves. If you adopt it, the first test should be a real one.

Also worth noting: a 3-stream repeat per seed for near-line calls would replace these estimates. The cost is about 4 jobs per arm.

## 4. Live noise policy (owner 2026-11-07, recorded)

Off by default, a per-wave choice. Screening waves may use it. Anything declared a result, and any pass or fail near a gate line, is confirmed on the exact stream. NZ limits: 4 seeds, one case, one control seed.
