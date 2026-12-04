# Item 21: stricter, whole-window and short-lived DG tags for the hard gate. Declared before running (2026-11-09 05:42 PC clock)

Approved by the review assistant at 05:25 (OWNER_QUEUE.md). Python only, PC, 0 EUR, no server, flag off by default. The soft-gain route is closed. **[MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells; a day-long engram priming trace after a plateau; for 21b, a short-lived DG-driven synaptic tag, minutes, against that day-long trace.]**

## Build (`a0/dgt.py`, ':'-tokens after `hard`; Item 20 specs unchanged)

- `pN`: tag the top N% of CA3 by active granule inputs, instead of 8%.
- `visit`: the tag comes from a DG probe of the whole window, with plasticity off and all state restored (the `a0/dgi.py` probe, now exposed as `r._dgi_probe`), instead of the 6 s probe.
  - Windows run 4.0 to 8.9 s and add up to 228.9 s over 38 windows. So the change touches only the windows longer than 6 s, and adds at most about 229 s of simulation to the 550 s run, roughly 40% more wall time.
  - The DGI plateau choice still uses the 6 s probe, so the plateau cells are the same as in Item 20.
- `tK`: a DG tag lives K plastic windows, counted over all windows, with the window it was set in counting as 1. Before, tags never expired. The engram tag stays at 1 day.
- Files touched: `a0/dgt.py` and `a0/dgi.py` (two lines that expose the probe and the window length).

## Arms (as Item 20: g66d50, cap 12, TC s3, cue30, PC1, RP, iLTD, `--dg-e3 --dg-instruct core:1.7`, world 1001, 5 days, exact stream, seed 115)

| Arm | `--dg-gate` | Lever |
|---|---|---|
| 21a1 | `hard:p5` | 1: stricter tag |
| 21a2 | `hard:p5:visit` | 1 and 2: plus the whole-window counts |
| 21b1 | `hard:t1` | 3: tag lives 1 window (top 8%, 6 s probe, as Item 20 A) |
| 21b2 | `hard:t2` | 3: tag lives 2 windows |
| 21c | only if 21a/b leave false strict > 20 or CA3 > 1.5 x D50: the best arm plus CA3i to CA3 weight x 1.5, as a separate flag, declared before it runs | |

- A g1 control (`--cf g1 --ref-arm g66d50`, same gate) runs only for an arm that passes strict >= 0.9 with the safety lines on seed 115. That arm then gets seeds 116 to 118 (the stop rule).
- **Jobs:** at most 4 at once, the 3 (b) jobs included.
  - A 1-day full-scale check (`hard:p5:visit:t2`, every new code path) must show the gate counters with no traceback.
  - Chain A: 21a1, then 21a2, one at a time alongside (b).
  - After (b) ends: 21b1 and 21b2 together.
  - Expected time: about 60 to 70 min per job, so done about 08:30 PC clock.

## Lines (as Item 20; seed 115, x 0.75, f 0.5)

- recruited >= 0.5, strict >= 0.9; G1 and G2 <= 1.25 x IL; CA3 per day within 2 x D50; no traceback.
- g1 quiet: recruited <= 0.10 and false strict <= 20.
- References: Item 20 A (hard, top 8%) 0.812 / 0.674, false strict 126.5; oracle core-ON 0.828 / 0.916.

## Predictions

| Prediction | P |
|---|---|
| 21a1 strict > 0.674 (Item 20 A) | 0.65 |
| 21a1 strict >= 0.9 | 0.10 |
| 21a2 strict > 21a1 strict | 0.50 |
| 21b1 strict >= 0.9 | 0.20 |
| 21b1 recruited >= 0.5 | 0.55 |
| Some arm reaches strict >= 0.9 with recruited >= 0.5 | 0.25 |
| The best arm's false strict <= 20 | 0.15 |

## Result 21a and 21b (2026-11-09 07:55 PC clock; 05:55 to 07:50, 4 jobs, rc 0, 0 tracebacks; 0 EUR; results/i21, results/i21/score21.json)

### Summary

- **No arm passes.** The best is 21a1 (hard gate, top 5%): recruited 0.809, strict 0.737, false strict 94.75 (x 0.75). That is up from Item 20 A's 0.674 / 126.5, but far from 0.9 and 20, and below the oracle's 4-seed 0.888.
- Lever 2 (whole-window DG counts) does not help: 21a2 gives 0.710, below 21a1's 0.737.
- Lever 3 (short tag life) does not help either: 21b1 and 21b2 both give 0.756 / 0.710. The two runs are identical, down to the gate counters (22,929 passed).
  - This is not a bug. A tag is keyed by (memory group, place), and in this world the same key comes back only after 5 to 11 plastic windows, never in the next one (0 of 37 consecutive pairs). So a tag life of 1 or 2 windows both mean "tagged in this window only".
  - Neighbouring windows of other memories already never shared a key, so the near-in-time leak does not come from tag carry-over across windows. It comes from cells inside the current window's top 8%.
- Safety: CA3 within 1.36 x D50 on every day in every arm, IN.
  - G1 IN on 2 of 2 in a1 and b1, 1 of 2 in a2.
  - G2 1 of 2 in every arm, the second memory at 2.76 to 3.39. This is inherited from the DG cores ((b): the oracle arm fails G2 on 6 of 8 too), so it is reported beside the result, as the reviewer asked.
- No g1 control was run, because no arm reached strict >= 0.9 (stop rule).
- **21c is triggered** (false strict > 20 in every arm): the best arm 21a1 plus CA3i to CA3 x 1.5. It is declared below.

### Table (seed 115, x 0.75, f 0.5)

| Arm | Recruited | Strict | Adjusted | False strict | CA3 x D50 max | G1 | G2 | Passed raises |
|---|---|---|---|---|---|---|---|---|
| Item 20 A (top 8%, ref) | 0.812 | 0.674 | 0.871 | 126.5 | 1.37 | 1.33 0.82 | 1.11 4.48 | 27,714 |
| 21a1 top 5% | 0.809 IN | **0.737** OUT | 0.932 | 94.75 OUT | 1.34 IN | 0.91 0.63 IN | 0.87 2.89 (1/2) | 24,844 |
| 21a2 top 5%, whole window | 0.840 IN | 0.710 OUT | 0.930 | 103.75 OUT | 1.33 IN | 1.28 0.92 (1/2) | 0.83 2.76 (1/2) | 23,680 |
| 21b1 top 8%, tag life 1 | 0.756 IN | 0.710 OUT | 0.925 | 96.75 OUT | 1.36 IN | 1.07 0.58 IN | 1.19 3.39 (1/2) | 22,929 |
| 21b2 top 8%, tag life 2 | identical to 21b1 | | | | | | | 22,929 |
| oracle core-ON, 4-seed mean | 0.807 | 0.888 | 0.964 | 28.1 | 1.33 | 8/8 | 2/8 | |

### Brier (21a and 21b; the last two are scored now, before 21c)

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| 21a1 strict > 0.674 | 0.65 | 1 (0.737) | 0.1225 |
| 21a1 strict >= 0.9 | 0.10 | 0 | 0.0100 |
| 21a2 strict > 21a1 strict | 0.50 | 0 (0.710 < 0.737) | 0.2500 |
| 21b1 strict >= 0.9 | 0.20 | 0 | 0.0400 |
| 21b1 recruited >= 0.5 | 0.55 | 1 (0.756) | 0.2025 |
| Some arm reaches strict >= 0.9 with recruited >= 0.5 | 0.25 | 0 | 0.0625 |
| The best arm's false strict <= 20 | 0.15 | 0 (94.75) | 0.0225 |

Mean = 0.710 / 7 = 0.101.

## 21c declared (2026-11-09 07:55 PC clock, before running)

- **Arm:** 21a1 (`--dg-gate hard:p5`) plus `--w-ca3i-ca3 4.5` (3.0 x 1.5; the flag from Item 22, `a0/d47.py`), seed 115, 5 days, as above.
- **Why:** the reviewer's condition (false strict > 20) is met in every arm. 14d suggested a level problem. Item 22b tests the same flag on the oracle arm, so the two results can be read side by side.
- **Jobs:** 1, about 60 min. Its wrapper waits until the Item 22 runner has started all 6 of its jobs and fewer than 4 run, so the PC never holds more than 4. ETA about 09:50 PC clock.
- **Lines:** as Item 21. If strict >= 0.9, a g1 control follows, then seeds 116 to 118.

| Prediction (21c) | P |
|---|---|
| 21c strict > 21a1 (0.737) | 0.55 |
| 21c false strict <= 20 | 0.10 |
| 21c recruited >= 0.5 | 0.80 |

## Result 21c (2026-11-09 09:55 PC clock; neura-1 08:56 to 09:46, rc 0, 0 tracebacks; results/i22s_cloud/results/i22s/c)

- **21c FAILS.** Hard DG-tag gate top 5% plus CA3i x 1.5, seed 115, x 0.75: recruited 0.764, strict 0.741, adjusted 0.958, false strict 85.5. That is the same as 21a1 (0.809 / 0.737 / 94.75) within noise.
- Inhibition lowers the level (CA3 0.85 to 1.05 x D50, against 1.02 to 1.34 in 21a1) and improves G2 (0.78, 1.31 against 0.87, 2.89). It does not fix the gate's wrong raises.
- So the label-free gate's false firing is not a level problem: it is which raises the DG tag lets through.
- Gate counters: 38 windows, 5% tagged, 24,055 passed raises.

| Prediction (21c) | P | Outcome | (P - o)^2 |
|---|---|---|---|
| 21c strict > 21a1 (0.737) | 0.55 | 1 (0.741, by 0.004) | 0.2025 |
| 21c false strict <= 20 | 0.10 | 0 (85.5) | 0.0100 |
| 21c recruited >= 0.5 | 0.80 | 1 (0.764) | 0.0400 |

Mean = 0.2525 / 3 = 0.084.

**Item 21 closed.** No label-free DG-tag gate reached strict 0.9. The best is 0.741 (top 5%), against the oracle's 4-seed 0.888.
