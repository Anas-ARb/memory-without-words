# Item 47b: waive C2 (group argmax K6) for same-memory engram pairs. Declared before any run

Written 2026-11-12 (PC clock, see AGENT_LOG). Pre-approved in OWNER_QUEUE ("ITEM 47b PRE-APPROVED", then "ITEM 47b: GO" with conditions 1 to 5), after Item 47a named C2.

## The change (Python only, no kernel change, flag off bit-identical)
- **New token `se` in `--dg-gate` (`hard:p5:g6:se`, a0/dgt.py).** A raise q -> p in a plastic window, for p plateauing for group g at place P, needs C1 AND C3, as before. C2 (q has the group argmax gK6) is now waived when q is in the same engram as p.
- **Same engram:** q itself plateaued for the same group g at the same place P within the last day (TAU_P, the same day-long window as C3).
  - So a pair counts only if both cells were driven to plateau by the same (group, place) event, p now and q within a day.
  - Raises between different places or different groups still need the argmax.
- **Condition (1), label-free:** the pair is defined only from what the circuit records itself.
  - These are the plateau cells (`dg_cells`) of each lived plastic window, under the window's own group and place keys. They are the same keys C1 and C2 of the L1 gate already use.
  - No memory name, no oracle core and no test label is read. The gate is exactly as label-free as L1. This is a model change, not an oracle test.
  - The recall-side helper `pre_ok` (used only by `--rcu`, not in these args) is unchanged.
- **Flag off:** the parse, the new dict and the branch are all skipped, so the code path is identical by inspection.
  - A 1% run has no plastic window (Item 47a), so a 1% check cannot exercise the branch. That is stated, not hidden.
  - The real flag-off check is a full-scale rerun of reference seed 119 in the same wave. Its keep files must be bit-identical to 47a's reference s119 (scored on the PC). If they differ, the wave result is void.

## Wave (one server, one round, 5 jobs at once)

| Job | Args | Seeds |
|---|---|---|
| se arm | reference L1 args, `--dg-gate hard:p5:g6:se`, gate recorder on (NEURA_DGT_LOG, read-only, identity shown in 47a) | world 1001: 119, 125, 126 |
| g1 control | same se args, `--cf g1 --ref-arm g66d50` (as 30b's g1) | 119 |
| reference rerun | reference L1 args (flag off) | 119 |

- **Paired reference:** 47a's reference jobs on seeds 119, 125, 126. They are bit-identical to the 45c reference, and the s119 rerun confirms them at this commit.
- **IL references for G1 and G2:**
  - s119: results/i27_cloud/results/i27/il;
  - s125, s126: results/i30b_cloud/results/i30b/il_125, il_126.
- **Pre-launch gate (clean export, 1%):**
  - the reference must be bit-identical to 47a's 1% reference (a0.bitid_cmp);
  - the se arm must run clean with the se file name.
- **Tripwires (a0.trip47b, on the server, condition 3):**
  - CA3 day-3 rate se/ref < 0.60 on s119 stops the wave;
  - on the first finished se job: recruited < 0.40 OR strict < 0.88 stops it.
- **Cost:**
  - setup 8 + gate 2 + jobs 53 + fetch 4 = 67 min = 1.12 h x 0.2452 = **0.27 EUR**;
  - JOB_CAP_EUR 0.40 (cap), worst case 0.40.

## Lines (3 seeds; per-seed paired differences se minus reference, mean +- SE)

| # | Line | Measure | Pass |
|---|---|---|---|
| B1 | recruited up | recruited (f 0.5, probe drive 0.75, a0.mg12_eval as k44) | diff > 0 by > 2 SE |
| B2 | strict precision | mean strict over 3 seeds | >= 0.90 |
| B3 | place guard G2 | core off-place rate / IL per memory-seed, 2 memories x 3 seeds = 6 | <= 1.25 on >= 5 of 6 (the 6-of-8 floor as a share, 0.75 x 6 rounded up); L1 baseline 18 of 18 reported beside |
| B4 | g1 quiet | g1 control s119: recruited <= 0.10 and false_strict <= 20 | both |
| K | no harm | k44 measures ca3_d5, dg_d5, ca3_bin_d5 | \|diff\| <= 2 SE each; recall measures are B1 and B2, not K |

- **Reported beside:** G1 (CA1r off-place / IL), false_strict, and the gate counts (passed and checked).
- **Condition (5):** hit windows per missed and per recalled B cell, from the se logs against 47a's logs. Does the half-as-many-windows limit change?
- **The gate statement for the next step (condition 4):**
  - If B1, B2 and B3 pass, go to 9 seeds (cap 0.80) without waiting.
  - If B1 passes but B2 or B3 fails, write ONE fix (for example a weaker argmax margin instead of removing it) and run it once, cap 0.40.
  - If B1 fails, the C2 lever is closed.

## Predictions (Brier after scoring)

| # | Prediction | P |
|---|---|---|
| 1 | Reference s119 rerun bit-identical to 47a (keep files) | 0.95 |
| 2 | No tripwire fires | 0.80 |
| 3 | B1 recruited up by > 2 SE | 0.70 |
| 4 | B2 strict >= 0.90 | 0.50 |
| 5 | B3 G2 on >= 5 of 6 | 0.65 |
| 6 | B4 g1 quiet | 0.80 |
| 7 | K holds | 0.45 |
| 8 | Step passes (B1, B2, B3) and goes to 9 seeds | 0.30 |
| 9 | Missed cells' hit windows per cell up by > 2 SE | 0.30 |

- **Why:**
  - C2 was the only failure in 49% of missed cells' blocked checks, so recall should rise.
  - The 47a L-B look shows recall and precision trade on one line (drive 0.5: 0.73 / 0.84). Stronger within-memory wiring may also recruit the next memory's cells, so precision is a coin flip.
  - G2 should hold better than K5, because the waiver never crosses places.
- **Spend before:** TODAY 2.85 EUR, CUMULATIVE about 15.50 EUR.
