# Item 47c: the 47b se gate on 9 seeds. Declared before any run

Written 2026-11-13 (PC clock, see AGENT_LOG). Authority: the 47b declaration's gate statement (condition 4): "If B1, B2 and B3 pass, go to 9 seeds (cap 0.80) without waiting." 47b passed B1, B2 and B3 (audits/2026-11-13_item47b_report.md). No new model change: the same `--dg-gate hard:p5:g6:se` at the same code.

## Wave (one server, one round, 6 jobs at once)

| Job | Args | Seeds |
|---|---|---|
| se arm, world 1001 | 47b se args | 127, 128 |
| se arm, world 1170 | 47b se args, `--world 1170` | 116, 117, 119, 120 |

- **The 9 seeds are the 45c set.** They are paired against the L1 reference: 45c for the 6 new seeds, 47a for the 3 47b seeds. These references are bit-identical across 45c, 47a and the 47b rerun.
  - The 3 47b seeds (w1001 119, 125, 126) are not rerun; their se results come from 47b.
- **IL references for G1 and G2:**
  - w1001 127, 128: results/i31_cloud/results/i31/il_127, il_128;
  - w1170 119, 120: i31 ilw_119, ilw_120;
  - w1170 116, 117: results/w2_cloud/results/w2.
- **Gate recorder off.** Condition 5 was answered in 47b, and the recorder slowed the se jobs.
- **Pre-launch gate (clean export, 1%):** the 1% reference and the 1% se arm must both be bit-identical to 47b's 1% smoke runs (a0.bitid_cmp). This shows the code is unchanged in both arms.
- **Tripwires (a0.trip47b):**
  - CA3 day-3 rate se/ref < 0.60 on w1001 s127 (ref = 45c's job log) stops the wave;
  - on the first finished se job, recruited < 0.40 or strict < 0.88 stops it.
- **Launcher:** neura-cloud/run_i47c.sh, with the new single-instance lock and live-server refusal (reviewer 12 Nov 23:10, dry run passed). No watcher.
- **Cost:**
  - setup 8 + gate 2 + jobs 58 (47b se jobs, 6 at once on 16 vCPU) + fetch 4 = 72 min = 1.2 h x 0.2452 = **0.29 EUR**;
  - JOB_CAP_EUR **0.45** (inside the declared 0.80);
  - worst case 0.45.
- **Spend before:** TODAY (13 Nov) 0.26 EUR; CUMULATIVE about 16.37 EUR.

## Lines (9 seeds, per-seed paired differences se minus reference, mean +- SE)

| # | Line | Measure | Pass |
|---|---|---|---|
| C1 | recruited up | recruited (f 0.5, drive 0.75, k44) | mean diff > 2 SE AND up on >= 7 of 9 seeds |
| C2 | strict precision | mean strict of se over 9 seeds | >= 0.90 |
| C3 | place guard G2 | core off-place / IL, 2 memories x 9 seeds = 18 | <= 1.25 on >= 14 of 18 (0.75 x 18 rounded up) |
| K watch | CA3 rate | ca3_d5 mean diff | \|diff\| <= 0.03 Hz (about 9% of 0.34). 47b showed +0.012 (3.4%); this line is declared now, before the 9-seed result |

- **Reported beside:** per-world means (1001 and 1170 separately), false_strict, G1, dg_d5, ca3_bin_d5.
- **Decision after scoring:**
  - **C1, C2 and C3 pass:** write se up as a candidate for the reference arm. Adopting a model change into the reference is the owner's or reviewer's decision, so no further paid step without a queue entry.
  - **C1 passes but C2 or C3 fails:** the 47b one-fix rule applies (one weaker-margin variant, run once, cap 0.40).
  - **C1 fails:** the 47b result does not generalize; the C2 lever is closed.

## Amendment before any run (reviewer "ITEM 47c APPROVED", 13 Nov; the first launch refused at 00:21 on the uncommitted queue edit, 0 EUR)
These replace the matching lines above. They are written before the wave starts, and no result exists.

- **(1) Lock built and dry-run tested** before any wave: A/B/C passed (AGENT_LOG).
- **(2) References reused, stated:** the model code (cpm/, a0/d47.py, a0/dgt.py, requirements.txt) is unchanged since 47b's commit 586f973 (`git diff --stat` empty). So the 45c/47a references are reused; the in-wave 1% gate re-checks bit identity at this commit.
- **(3) Lines:**
  - **C3 is now G2 <= 1.25 on >= 15 of 18.** I report the exact count and every memory-seed above 1.25.
  - **New C4, g1 quiet:** a g1 control job (se args, `--cf g1 --ref-arm g66d50`, w1001 s127) is added, making the wave 7 jobs. Pass: recruited <= 0.10 and false_strict <= 20.
  - **K watch is now:**
    - the mean CA3 day-5 rate se/ref - 1 is within +-5% over 9 seeds;
    - AND the CA3i day-5 rate ratio se/ref is in [0.5, 2] on every seed.
  - **World 1170 recruited** (se) is reported on its own (the old limit: 0.483 vs the 0.5 line).
- **(4) Tripwires unchanged.**
- **(5) If C3 fails while recall holds:** no retuning. ONE fix (for example both cells in the same engram AND a minimum co-tag margin), run once, cap 0.40.
- **(6) If it passes:** rescore the older weak-wiring limits from the same run files, if cheap, at 0 EUR (CA3 line 7 add-to-memory gap, line 9 world 1170, line 8 update on recall).
- **Cost with 7 jobs:**
  - still 72 min (7 single-thread jobs on 16 vCPU, as 47b ran 5 at about 58 min) = **0.29 EUR**;
  - cap 0.45.

## Predictions (Brier after scoring)

| # | Prediction | P |
|---|---|---|
| 1 | Pre-launch gate passes (both 1% runs identical to 47b's) | 0.95 |
| 2 | No tripwire fires | 0.85 |
| 3 | C1 | 0.85 |
| 4 | C2 | 0.60 |
| 5 | C3 (>= 15 of 18, amended) | 0.70 |
| 6 | K watch holds (amended: +-5% and CA3i in [0.5, 2]) | 0.85 |
| 7 | C1, C2, C3 and C4 all pass | 0.35 |
| 8 | World 1170 mean recruited diff >= +0.10 | 0.60 |
| 9 | C4 g1 quiet (added) | 0.85 |
| 10 | World 1170 se recruited mean >= 0.50 | 0.55 |

- **Why:**
  - 47b's gain (+0.12 to +0.18) was the same on all 3 seeds, so C1 is likely.
  - World 1170's reference strict is higher (0.93 to 0.96 in 45c), which helps C2. But 47b's se strict sat at 0.905 to 0.912, only just above 0.90, so a few low seeds can pull the mean under.
  - G2 was 5 of 6 in 47b (one 1.46), so 14 of 18 is likely but not certain.
