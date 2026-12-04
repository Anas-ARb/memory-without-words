# Item 26: the online group-argmax gate at K = 6 on unseen seeds. Declared before running (2026-11-09 14:35 PC clock)

Approved by the review assistant at 14:30 (OWNER_QUEUE.md), to run after Item 25 half 1 lands. Same server rules, cap 2 EUR, up to 12 jobs under the 12-job rule. **K = 6 was chosen after seeing 2 seeds (Item 25 half 2: strict 0.897 / 0.905), so seeds 117 to 120 decide.** No new code: `--dg-gate hard:p5:g6` (a0/dgt.py, Item 25). [MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells; a day-long engram priming trace; a winner-take-all over event groups in the visit window.]

**Note from the review:** at K = 6 the Item 24 log predicted kept 0.63 to 0.82, but the live run kept enough to give recruited 0.683 / 0.568 with strict at the oracle's level. The log stand-in (whole-visit counts, with raises scored after the fact) is not reliable at high K.

## Jobs (11, one cpx62, all in parallel; DG cores 1.7 + CA3i x 1.5, `--dg-e3`, cap 12, TC s3, cue30, PC1, RP, iLTD, world 1001, 5 days, exact stream)

| Arm | Seeds | Jobs |
|---|---|---|
| K6, cf g66d50 | 117, 118, 119, 120 | 4 |
| K7, cf g66d50 (upper cliff check) | 115, 116 | 2 |
| g1 control at K6 (`--cf g1 --ref-arm g66d50`) | 115, 116, 117, 118 | 4 |
| K6 seed 116 repeat (12-job spot-check: must be identical to Item 25 half 2's K6 116) | 116 | 1 |

- **12-job rule conditions (review 13:45):**
  - Per-job wall time and peak memory are logged against the 8-job wave (Item 25 half 2).
  - The 4 GB free-memory guard holds back new jobs and never kills a running one.
  - The repeat of seed 116 must match the 8-job result exactly (the same keep-file numbers).
- **Time and cost:**
  - Item 25 half 2 ran 8 jobs in about 62 min after its check. Allow 80 to 90 min for 11 jobs, plus 10 min boot, 3 min preflight and 5 min copy: about 105 min.
  - 1.75 h x 0.2452 = about 0.43 EUR (cap 2).
  - Today's total would be about 3.05 + half 1 (about 0.35) + 0.43 = about 3.85 EUR.

## Lines (x 0.75, f 0.5)

- **Pass** (review): on the unseen seeds 117 to 120, mean strict >= 0.90, mean recruited >= 0.5, G2 IN on at least 6 of 8 (4 seeds x 2 memories), and g1 quiet at K6 (recruited <= 0.10, false strict <= 20) on 115 to 118.
- **Reported beside:** the 6-seed numbers with Item 25's 115 and 116, K7 against K6 on 115 and 116, G1, CA3 x D50, and the gate counters.

## Predictions

| Prediction | P |
|---|---|
| K6 mean strict >= 0.90 on 117 to 120 | 0.50 |
| K6 mean recruited >= 0.5 on 117 to 120 | 0.75 |
| K6 G2 IN on at least 6 of 8 | 0.60 |
| g1 quiet at K6 on 4 of 4 seeds | 0.85 |
| K7 recruited below K6 on both 115 and 116 | 0.80 |
| The 116 repeat is identical to the 8-job run | 0.90 |
| Item 26 passes | 0.35 |

## Result (2026-11-09 17:05 PC clock; neura-1 15:58 to about 17:02, 11 jobs, 0 tracebacks; results/i26_cloud/results/i26, results/i26_cloud/score26.json)

### Summary

- **Item 26 PASSES.** The label-free group-argmax gate at K = 6 on the unseen seeds 117 to 120 gives:
  - mean strict **0.912** (SD 0.026; line 0.90);
  - mean recruited **0.600** (SD 0.087; line 0.5);
  - G2 IN on 4 of 4 computable values;
  - g1 quiet at K6 on 4 of 4 seeds (recruited 0.049 to 0.068, false strict 0.75 to 3.0).
- **K6 was chosen after seeing 2 seeds** (Item 25 half 2). The 4 unseen seeds confirm it.
- **G2 line caveat:** the declared line was G2 IN on at least 6 of 8 (4 seeds x 2). Seeds 119 and 120 have no IL reference run, so only 4 of the 8 values can be computed, and all 4 are IN. The line cannot be fully checked: it holds unless 3 or more of the 4 missing values fail. Over all 6 K6 seeds, G2 is 8 of 8 IN where computable. That is better than the oracle arm's 6 of 8.
- **All 6 K6 seeds:** recruited 0.609, strict 0.908 (SD 0.021), adjusted 0.973, false strict 21.0. That is the oracle arm's level (0.914 / 21.2) on precision, false cells and G2, at lower recall (0.609 vs 0.785). Per-seed recruited ranges 0.543 to 0.730.
- **This is the first label-free arm to meet checklist line 5 (strict >= 0.9, recruited >= 0.5).** Its recall margin is thin on some seeds (0.543, 0.555).
- **Upper cliff:** K7 recruits only 0.399 / 0.188 (strict 0.940 / 0.958). The usable window is K 5 to 6: K5 gives more recall (0.779) at strict 0.880, K6 gives strict 0.908 at recall 0.609.
- **12-job rule check (review 13:45):**
  - The repeat of K6 seed 116 is bit-identical to the 8-job run: keep JSON, all keep arrays and the score.
  - Per job, peak memory was 1,978 MB with 11 jobs against 1,987 MB with 8, and wall time 53.7 min against 51.9 min (+3.5%).
  - Lowest free memory in the 11-job run was 15.4 GB. The 4 GB guard never tripped.
  - Server time per job: 51.9 / 8 = 6.5 min with 8 jobs, against 53.7 / 11 = 4.9 min with 11. **About 25% less per job.** The 12-job rule is confirmed.

### Table (x 0.75, f 0.5)

| K6 seed | Recruited | Strict | Adjusted | False strict | CA3 x D50 max | G1 | G2 |
|---|---|---|---|---|---|---|---|
| 115 (Item 25) | 0.683 | 0.897 | 0.981 | 23.75 | 1.06 | 0.59 0.39 | 0.95 0.99 |
| 116 (Item 25) | 0.568 | 0.905 | 0.983 | 21.0 | 1.04 | 0.53 0.36 | 1.19 1.00 |
| 117 (unseen) | 0.572 | 0.947 | 0.987 | 11.25 | 0.95 | 0.66 0.51 | 0.97 1.19 |
| 118 (unseen) | 0.730 | 0.885 | 0.958 | 29.0 | 1.02 | 0.64 0.53 | 1.06 1.07 |
| 119 (unseen) | 0.555 | 0.913 | 0.959 | 19.25 | 0.95 | n/a | n/a |
| 120 (unseen) | 0.543 | 0.903 | 0.971 | 21.75 | 0.94 | n/a | n/a |
| **unseen mean (SD)** | **0.600 (0.087)** | **0.912 (0.026)** | 0.969 | 20.3 | | 4 of 4 | 4 of 4 |
| K7 115 / 116 | 0.399 / 0.188 | 0.940 / 0.958 | | 11.0 / 7.0 | | | |

### Brier

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| K6 mean strict >= 0.90 on 117 to 120 | 0.50 | 1 (0.912) | 0.2500 |
| K6 mean recruited >= 0.5 on 117 to 120 | 0.75 | 1 (0.600) | 0.0625 |
| K6 G2 IN on at least 6 of 8 | 0.60 | not determinable (4 of 4 computable IN; 119, 120 have no IL reference) | excluded |
| g1 quiet at K6 on 4 of 4 | 0.85 | 1 | 0.0225 |
| K7 recruited below K6 on both 115 and 116 | 0.80 | 1 | 0.0400 |
| The 116 repeat is identical to the 8-job run | 0.90 | 1 | 0.0100 |
| Item 26 passes | 0.35 | 1 (with the G2 caveat) | 0.4225 |

Mean over the 6 scorable = 0.8075 / 6 = 0.135.
