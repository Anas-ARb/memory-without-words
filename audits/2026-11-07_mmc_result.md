# MMC: memory-level gate plus smaller danger main core (2026-11-07)

## Declared before launch (owner pre-approval 2026-11-07)

**Runs only if MM gives, on seeds 115 to 118, strict precision >= 0.85 at x 0.75 AND recruited >= 0.45.** Otherwise MM is reported and work stops.

**DIAGNOSTIC, MODEL-ASSUMPTION:** memory-level gate (as MM) and arm g66d34 (danger gain 3.4, so danger@1 holds about 34% of its ensemble). Same layout as MM: 16 jobs at 20 s starts, cap 12, TC s3, base i, live noise; g66d34 seeds 115 to 118 and 119 to 122 judged separately; g1 seeds 115 to 118 scored against g66d34 cores (`--ref-arm g66d34`); 4 noise repeats. Drives x 1.0 and x 0.75 declared; x 1.5 and x 0.5 undeclared.

**Lines:** strict (the gate), adjusted, readout (a) and (b), G1, G2 and G3 against IL on seeds 115 to 118, exactly as in `audits/2026-11-07_mm_result.md`. G2 does not exist for seeds 119 to 122. Near-line rule and exact-stream confirmation as in MM. The readout is a template match that knows the memories, an upper bound; 2 memories; live noise.

**Also reported:** cells per memory core (danger@1 191 against 358), recruited per memory, and what the 3 to 5% target means at these sizes.

**Predictions:**

| Prediction | P |
|---|---|
| x 0.75 strict precision >= 0.85, seeds 115 to 118 | 0.45 |
| x 0.75 recruited >= 0.45, seeds 115 to 118 | 0.60 |
| Any declared arm passes strict on both seed groups | 0.10 |
| Any declared arm passes adjusted, gates included | 0.30 |
| Danger G2 mean <= 1.25 x | 0.65 |
| Readout (a) passes on any declared arm | 0.15 |
| Readout (b) passes on x 1.0 and x 0.75 | 0.60 |

## Result (live noise; files from `results/mmc12_cloud/results/mmc`)

### Summary

- **Condition met, so the wave ran.** x 0.75 passes strict on seeds 115 to 118 (recruited 0.511, precision 0.923) **but sits 0.003 under the recruited line on seeds 119 to 122 (0.497, precision 0.939)**. That is within 2 SD (SE 0.020 / sqrt 8 = 0.007), so by the near-line rule 16 exact-stream jobs (2 noise seeds per seed) are queued after the MM exact-stream confirmation, about 0.29 EUR. Not declared until then.
- **The smaller danger core fixes danger's off-place leak:** danger G2 0.59 to 0.90 x (mean 0.72), against 1.06 to 1.19 under the memory-level gate alone. All gates pass: G1 0.79 x and G2 0.85 x, both 8 of 8; G3 IN; old G3 4 of 4.
- **Precision goes up and recruitment down slightly** compared with MM: x 0.75 strict 0.923 and 0.939 against 0.928 and 0.932; recruited 0.511 and 0.497 against 0.536 and 0.543.
- **Readout lines pass:** (a) 32 of 32 at x 1.0 and x 0.75, (b) no unrelated wins, margin >= 0.5 in 100%.
- **The smaller core is below the 3 to 5% target:** danger@1 averages 176 cells (2.2% of CA3; 191 on seed 115), bite@4 230 (2.9%). 3 to 5% of 8,000 is 240 to 400 cells. A danger gain between 3.4 and 6.6 would put danger@1 inside the band (DERIVED, untested).

### Lines, 50% cue (noise SD under this setup: recruited 0.020, precision 0.018)

| Drive | Seeds | Recruited (>= 0.5) | N of 8, range | Strict (>= 0.9) | N of 8, range | False strict | Adjusted | Allowed | Strict |
|---|---|---|---|---|---|---|---|---|---|
| x 1.0 | 115 to 118 | 0.362 OUT | 1, 0.29 to 0.50 | 0.971 IN | 8 | 4.0 | 0.991 | 15 | FAIL |
| x 1.0 | 119 to 122 | 0.350 OUT | 0, 0.28 to 0.44 | 0.979 IN | 8 | 2.8 | 0.996 | 15 | |
| x 0.75 | 115 to 118 | 0.511 IN | 5, 0.41 to 0.66 | 0.923 IN | 6, 0.88 to 0.95 | 12.6 | 0.972 | 17 | pass |
| x 0.75 | 119 to 122 | **0.497 OUT, near** | 5, 0.43 to 0.58 | 0.939 IN | 8, 0.92 to 0.96 | 9.6 | 0.984 | 17 | **near: exact stream next** |

g1 controls (scored against g66d34 cores): x 0.75 recruited 0.036, false 1.9, quiet.

### Per memory (8 seeds)

| Memory | Arm | Core cells (share of CA3) | x 0.75 recruited | x 0.75 strict | x 0.75 false / own other places | x 1.0 recruited |
|---|---|---|---|---|---|---|
| Bite | MM | 230 (2.9%) | 0.478 | 0.942 | 10.6 / 5.0 | 0.322 |
| Bite | MMC | 230 (2.9%) | 0.474 | 0.948 | 9.2 / 5.9 | 0.330 |
| Danger | MM | 332 (4.2%) | 0.600 | 0.918 | 24.0 / 21.8 | 0.432 |
| Danger | MMC | 176 (2.2%) | 0.535 | 0.913 | 13.1 / 8.8 | 0.382 |

Danger's G2 by seed: no gate 4.72 (seed 115); member gate 1.21 to 1.48; memory-level gate 1.06 to 1.19; memory-level gate plus smaller core 0.59 to 0.90.

### Predictions

| Prediction | P | Outcome |
|---|---|---|
| x 0.75 strict >= 0.85, seeds 115 to 118 | 0.45 | **MATCHED**, 0.923 |
| x 0.75 recruited >= 0.45, seeds 115 to 118 | 0.60 | **MATCHED**, 0.511 |
| Any declared arm passes strict on both seed groups | 0.10 | did not happen on live noise (0.497); near line, exact stream next |
| Any declared arm passes adjusted, gates included | 0.30 | did not happen (same recruited miss) |
| Danger G2 mean <= 1.25 x | 0.65 | **MATCHED**, 0.72 |
| Readout (a) passes on any declared arm | 0.15 | **MATCHED** |
| Readout (b) passes on x 1.0 and x 0.75 | 0.60 | **MATCHED** |

### Wave

16 jobs, 0 failed, 0 tracebacks; lowest free 8,347 MB; billed 0.55 h x 0.2452 EUR/h = 0.13 EUR; server gone. The second ("full") fetch failed after the first fetch had brought every file home; all 16 keep files load.

## Exact-stream near-line check (MMCX: 16 jobs, seeds 115 to 122 x noise seeds 1 and 2)

| Drive | Seeds | Noise seed | Recruited (>= 0.5) | N of 8, range | Strict (>= 0.9) | N of 8 | Adjusted | False strict / adjusted |
|---|---|---|---|---|---|---|---|---|
| x 0.75 | 115 to 118 | 1 | 0.531 IN | 4, 0.43 to 0.64 | 0.915 IN | 5 | 0.970 | 14.1 / 4.8 |
| x 0.75 | 115 to 118 | 2 | 0.499 OUT by 0.001 | 4, 0.36 to 0.64 | 0.924 IN | 6 | 0.974 | 12.3 / 4.1 |
| x 0.75 | 119 to 122 | 1 | 0.520 IN | 7, 0.39 to 0.61 | 0.934 IN | 8 | 0.980 | 10.5 / 3.2 |
| x 0.75 | 119 to 122 | 2 | 0.509 IN | 5, 0.41 to 0.59 | 0.931 IN | 8 | 0.980 | 11.0 / 3.1 |
| **x 0.75, mean of draws** | **115 to 118** | | **0.515 IN** | | **0.919 IN** | | **0.972 IN** | 13.2 / 4.4 |
| **x 0.75, mean of draws** | **119 to 122** | | **0.514 IN** | | **0.933 IN** | | **0.980 IN** | 10.8 / 3.1 |
| x 1.0, mean of draws | 115 to 118 | | 0.351 OUT | | 0.975 IN | | 0.994 | 3.4 / 0.8 |
| x 1.0, mean of draws | 119 to 122 | | 0.360 OUT | | 0.974 IN | | 0.998 | 3.6 / 0.3 |

Gates (seeds 115 to 118, against IL), both draws: G1 8 of 8 (0.80 x and 0.91 x), G2 8 of 8 (0.83 x and 0.82 x), provisional G3 IN. Danger G2 0.64 to 0.74, bite 0.89 to 1.05.

- **x 0.75 passes strict and adjusted on the mean of the two exact draws on both seed groups** (0.515 / 0.919 and 0.514 / 0.933), gates 8 of 8 on both draws. Declared as a diagnostic (memory-level gate, MODEL-ASSUMPTION; danger gain 3.4 a parameter change).
- **The margin is thin:** recruited is 0.015 above the line on each group, and one of the four group draws (seeds 115 to 118, noise seed 2) sits at 0.499. The plain MM arm has more room on recruited (0.524 and 0.558 exact).
- **g1 quiet comes from MMC (live noise, scored against g66d34 cores):** this wave had no g1 jobs. Not confirmed on the exact stream.
- Live noise said seeds 119 to 122 recruited 0.497; the exact draws give 0.520 and 0.509. The live-noise screen was within noise of the line, as the near-line rule assumed.
- Cores stay below the 3 to 5% target (danger@1 2.2%, bite 2.9%; see above).
- Wave: 16 jobs, 0 tracebacks, span 50 min, billed 0.83 h x 0.2452 EUR/h = 0.20 EUR, server gone (the last copy step broke off after every result was home; the watchdog took the server down).
