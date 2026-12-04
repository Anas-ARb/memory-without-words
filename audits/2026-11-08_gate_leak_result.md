# Item 10 result: gate leak, how accurate must the top-down memory signal be? (2026-11-08)

Declared in `audits/2026-11-08_gate_leak_declared.md` before any run. Arm g66d50, cap 12, TC s3, base i, cue30, world 1001, 5 days, exact stream, drive x 0.75 at scoring.

## Summary

- **Answer: the largest eps that passes strict is 0; the largest that passes adjusted is 0.1.** So the top-down memory signal must be at least 90% accurate per blocked raise to pass the adjusted line. To pass the strict line it must be close to perfect: 0.1 already fails, and nothing between 0 and 0.1 was tested.
- **eps 0.1 passes adjusted on both seed groups:** precision 0.933 (115 to 118) and 0.931 (119 to 122), recruited 0.545 and 0.546, G1 to G3 pass, g1 quiet. **IN.**
- **eps 0.1 fails strict on both:** precision 0.838 and 0.833, against the 0.9 line. **OUT.**
- **eps 0.25 and 0.5 fail both lines** (adjusted 0.885 and 0.771, and G2 fails). **OUT.**
- **The leak trades precision for recruitment, roughly linearly:** each 0.1 of eps gains about 0.02 recruited and loses about 0.06 strict precision (it adds about 23 false cells).
- **eps 0 is bit-identical to D50 arm a** on 4 of 4 seeds. No runaway in any of the 20 jobs.
- **Cost:** 0.22 EUR (wave 1, 16 jobs, server) + 0.19 EUR (seed 122, server) + 0 EUR (seeds 119 to 121, PC) = **0.41 EUR**, under the 2 EUR cap.

## Results (x 0.75)

| eps | Seeds | Recruited | Precision strict | Precision adjusted | False cells (strict) | Gates G1 / G2 / G3 | Strict | Adjusted |
|---|---|---|---|---|---|---|---|---|
| 0 | 115 to 118 | 0.511 | 0.923 | 0.976 | 15.6 | 8/8, 8/8, pass | IN | IN |
| 0 | 119 to 122 (D50 files, see checks) | 0.519 | 0.931 | 0.980 | 14.1 | | IN | IN |
| 0.1 | 115 to 118 | 0.545 | 0.838 | 0.933 | 37.8 | 8/8, 8/8, pass | OUT | IN |
| 0.1 | 119 to 122 | 0.546 | 0.833 | 0.931 | 39.7 | | OUT | IN |
| 0.25 | 115 to 118 | 0.587 | 0.741 | 0.885 | 70.7 | 8/8, **7/8**, pass | OUT | OUT |
| 0.5 | 115 to 118 | 0.608 | 0.607 | 0.771 | 132.1 | **5/8**, **1/8**, pass | OUT | OUT |

- g1 quiet holds in every arm: the reference cores equal D50's on every seed, so D50's g1 controls apply.
- G1 and G2 are counted on seeds 115 to 118, as declared.

**Per memory, recruited / strict precision, seeds 115 to 118:**

| eps | bite | danger |
|---|---|---|
| 0 | 0.453 / 0.938 | 0.570 / 0.909 |
| 0.1 | 0.494 / 0.875 | 0.596 / 0.802 |
| 0.25 | 0.533 / 0.797 | 0.641 / 0.686 |
| 0.5 | 0.557 / 0.657 | 0.659 / 0.557 |

At eps 0 and 0.1, bite recruited is under 0.5 per memory. The line is on the mean, so this does not fail the arm, but it is close.

## Leak draws (checks that the flag did what it says)

| eps | Raises let through / blocked candidates (s115) | Share |
|---|---|---|
| 0.1 | 68,191 / 693,241 | 0.098 |
| 0.25 | 171,029 / 693,241 | 0.247 |
| 0.5 | 342,249 / 693,241 | 0.494 |

## Checks

- **eps 0 = D50 arm a, seeds 115 to 118:** 273 of 274 items identical. The keep.npz and percell.npz arrays, keep.json and run.json all match. The one difference is `/hn1_percell/file` in the result json, which is the output file name (it contains `_lk0`). The `gate_leak = 0` key I expected was not written to the run json. **PASS.**
  - So for seeds 119 to 122, eps 0 was not re-run. D50's files were copied under the `_lk0` name (`README_lk0_119_122.txt` in the results folder).
- **Venue check, seed 122 run twice** (PC and server; see "Run notes"):
  - All 273 npz arrays and keep.json are identical.
  - The run json and result json differ only in summary floats, at most 3.2e-14 relative (rounding order in summary statistics), plus the world folder path.
  - So the simulation is identical on both venues, and PC and server seeds may be pooled. The PC copy is the one scored. The server copy is kept in `results/leak2_cloud/full/leak2`.
- **No runaway:** all 20 jobs ran 5 days. CA3 daily rate 0.40 to 0.52 Hz in every arm.
- **Near-line rule:** recruited 0.545 / 0.546 is 0.045 above the 0.5 line, just outside 2 SD (2 x 0.021 = 0.042), so no extra noise seeds were run. Precision has no declared SD. Adjusted 0.933 / 0.931 is 0.03 above its line, and the two seed groups agree to 0.002.

## Predictions, scored

**Wave 1 (declared before the run):**

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| eps 0 bit-identical to D50 arm a, 4 of 4 | 0.95 | TRUE | 0.0025 |
| Recruited rises with eps | 0.80 | TRUE | 0.04 |
| eps 0.1 passes strict | 0.20 | FALSE | 0.04 |
| eps 0.1 passes adjusted | 0.40 | TRUE | 0.36 |
| eps 0.25 passes strict | 0.05 | FALSE | 0.0025 |
| eps 0.5 passes adjusted | 0.10 | FALSE | 0.01 |
| Largest strict-passing eps is 0 | 0.75 | TRUE | 0.0625 |
| No runaway | 0.85 | TRUE | 0.0225 |

Brier = 0.54 / 8 = **0.068**. The miss: adjusted precision held up better under the leak than I expected.

**Wave 2 (stated before launch):**

| Prediction | P | Outcome |
|---|---|---|
| eps 0.1 passes adjusted on 119 to 122 | 0.55 | TRUE |
| Strict passes | 0.05 | FALSE |
| Recruited >= 0.5 | 0.75 | TRUE |
| No runaway | 0.90 | TRUE |

Brier = (0.2025 + 0.0025 + 0.0625 + 0.01) / 4 = **0.069**.

## What it means

- **A top-down context signal can stand in for the oracle only if it is very accurate.** At least 90% of wrong-memory raises must be blocked for the adjusted line, and close to 100% for strict.
- **Wrong-memory raises cost precision faster than they buy recruitment.** Between eps 0 and 0.1, each extra 1% of eps adds about 2.2 false cells ((37.8 - 15.6) / 10) and gains about 0.003 recruited ((0.545 - 0.511) / 10).
- This fits Item 11: our precision losses come from co-written storage. The leak is exactly that cross-writing, put back in a controlled dose.
- **Open, not run:** eps between 0 and 0.1. The strict line would be crossed near eps 0.03, by linear interpolation: (0.923 - 0.9) / ((0.923 - 0.838) / 0.1) = 0.023 / 0.85 = 0.027. That would be a new item.

## Run notes

- **Wave 1:** neura-1, 16 jobs, 55 min, about 0.22 EUR, from commit 0928c57. Preflight smokes ran from a clean export.
- **Wave 2:** 4 jobs from commit 3da44f8 (`a0/leak2_pc.sh`, `a0/leak2_cloud.sh`).
  - The PC was chosen because a server would have saved only about 12 min, under the 15 min rule.
  - The first PC launch used a Python without numba and failed in 40 s. Those logs are kept in `wave2_failed_env/`.
  - The relaunch with the project venv was flagged as stopped by Claude Code's low-memory guard about 11:30. I moved seed 122 to neura-1 (0.78 h, 0.19 EUR).
  - In fact only the shell wrapper was flagged. The PC jobs and the bash runner both kept going: seeds 119 to 121 finished, and the runner then started seed 122 on the PC too. That duplicate gave the venue check above for free.
- **Results:** `results/leak_cloud/full/leak/` (`evaluate_leak.json`) and `results/leak2_cloud/full/leak2/`.
