# Item 45c report: CA3 selective inhibition (Option B, guard ON, eta 0.005), L1 5-day wave (neura-1)

Written 2026-11-12 06:43 (PC clock). Declared in audits/2026-11-12_item45c_declared.md before any run. Commit run: 87be80a.
Results: results/ca3sel_45c_cloud/results/ca3sel_45c. PC scores: audits/scores/2026-11-12/ca3sel_45c.json and k45c.json.

## Verdict: STAGE FAIL (S5 and K fail). The window rule does not give selective competition: it shuts CA3 down.
- Selective inhibition with the window rule is closed as a documented limit (declared).

## Run
- **Gate passed the first time:**
  - Flag-off identity: 33 files, 0 different.
  - Flag-on 1% run: 11 updates, w/w0 in 0.988 to 1.097, per-CA3i sum deviation 2.9e-8.
- **Wave:** 18 of 18 jobs started, 0 failed, no traceback. Lowest free memory 15,514 MB. Each on job made 53 updates, one per lived window.
- **Timing:** server up at 04:52 and gone at 06:42, so the job took 110 min = 1.83 h. The declared figure was 5.2 h: **OUT, 65% faster.**
  - My estimate copied 44b's 309 min. But the CA2 arm was what made 44b slow; plain L1 jobs here took about 51 min each.
  - That is 2 rounds x about 51 min plus gate and boot.
- **Scorer fault, fixed after the wave (no line changed):**
  - a0.ca3sel_score skipped any json whose full path contained "ca3sel". The wave folder is named ca3sel_45c, so it found no run file (IndexError on all 9 seeds).
  - My PC test used a folder without that name, so it missed this.
  - Fix: the filter checks the file name only. The scores below are from the fixed scorer. a0.k44 was unaffected; the PC rescore is identical to the server's.

## Lines (paired on minus reference, mean +- SE, 9 seeds)

| # | Measure | Value | Rule | Result |
|---|---|---|---|---|
| S1a | core w/w0 minus other CA3 w/w0 | +0.607 +- 0.019 | > 2 SE | **PASS** |
| S1b | mean r between cores' CA3i weight profiles | 0.185 +- 0.008 | mean + 2 SE < 0.5 | **PASS** (OUT of prediction) |
| S1 | S1a and S1b | | | **PASS** |
| S2 | false_strict | 15.03 -> 0.61, diff -14.42 +- 1.78 | < 0 by > 2 SE | **PASS** |
| S3 | strict precision | 0.932 -> 0.996, diff +0.064 +- 0.007 | >= -2 SE and on >= 0.90 | **PASS** |
| S4 (target, alone) | recruited | 0.532 -> 0.086, diff **-0.446 +- 0.021** | > 0 by > 2 SE | **FAIL** (falls by about 21 SE) |
| S5 | day 5 CA3i rate on / reference | 0.516 +- 0.008 (mean - 2 SE = 0.499) | inside [0.5, 2] | **FAIL** (just below the edge) |
| S5 | max CA3i cell, day 5 | 62 Hz (worst seed) | < 100 Hz | holds |
| K | day 5 DG rate | -0.0005 +- 0.0003 | abs mean <= 2 SE | holds |
| K | day 5 CA1 rate | -0.204 +- 0.004 Hz | | **FAIL** |
| K | day 5 CA1r rate | -0.333 +- 0.011 Hz | | **FAIL** |

- **Stage:** S1, S2, S3 pass; S5 and K fail, so FAIL.
- **S5, conservative reading:** it fails by 0.001 at the 2 SE edge. It is counted as failed, as declared.

## What happened (reading, not a line)
- **CA3 day 5 rate:** 0.336 -> 0.124 Hz (-63%). The theta-bin fraction went from 0.040 to 0.021. CA3i went from 8.4 to 4.3 Hz.
- **The rule did what S1 asks:** the core-to-CA3i weights rose (+0.61 w/w0) and different cores bound different CA3i cells (r 0.19).
- **But the "precision gain" is not competition.** CA3 nearly stops recalling: recruited 0.09. False cells fall because almost nothing fires.
- **Likely cause (hypothesis, not tested):** CA3i to CA3 is uniform.
  - Each CA3i cell is now driven mainly by its own core. When a core starts to fire, its CA3i cells fire at once and inhibit every CA3 cell, the core included.
  - The learned inhibition is self-inhibition plus global inhibition, not lateral inhibition.
  - Kim and Kim's selectivity comes from timing within a competition between engrams. Here the guard moves all of each CA3i cell's input onto a few active cells, which makes those cells strong triggers of the global brake.
  - CA3i's average rate halves because most CA3 inputs lost weight.
- **CA1 and CA1r fall with CA3.** CA3 drives them, so the K failure follows from the CA3 shutdown.
- **eta:** I declared 0.005 as a lower bound of the growth rule. The guard sets the end state by redistribution, so a smaller eta would mostly slow the same outcome; that is an unverified guess. I am not retuning after the result.

## Brier (9 predictions)

| # | Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|---|
| 1 | Gate passes the first time | 0.85 | 1 | 0.0225 |
| 2 | S1a | 0.85 | 1 | 0.0225 |
| 3 | S1b | 0.25 | 1 | 0.5625 |
| 4 | S2 | 0.20 | 1 | 0.6400 |
| 5 | S3 | 0.75 | 1 | 0.0625 |
| 6 | S4 | 0.10 | 0 | 0.0100 |
| 7 | S5 | 0.80 | 0 | 0.6400 |
| 8 | K | 0.70 | 0 | 0.4900 |
| 9 | Stage pass | 0.05 | 0 | 0.0025 |

- Sum 2.4525 / 9 = **Brier 0.273**.
- **The misses:**
  - S1b: the guard plus spike counts did make core-specific CA3i profiles.
  - S2: false cells did fall, but by shutdown.
  - S5 and K: I did not foresee that CA3 activity would collapse.

## Cost
- 1.83 h x 0.2452 EUR/h = **0.45 EUR**. Declared 1.27, cap 2: IN.
- Session spend since 11 Nov: 13.95 + 0.45 = **14.40 EUR**.

## Conservative choices
- The reference was rerun, not reused (the commit differed).
- S5 is counted as failed at the edge.
- S1's pass is not read as success: the target S4 fell by 0.45.
- No retuning of eta or of the guard after the result.
- The scorer fix is a file-name filter only. Every measure and threshold is as declared.

## Next (declared plan: do not wait)
- The combined check of the open lines: CA3 7, 8, 9; CA1 line 4; DG D1, D5, D7.
- **Not proposed here:** making CA3i to CA3 selective too (lateral, not self, inhibition). It would be a new model change and needs the reviewer.
