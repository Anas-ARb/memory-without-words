# Item 19c and the core-ON seed check. Declared before running (2026-11-09 03:15)

Approved by the review assistant at 03:05, in this order: (a) 19c, then (b). Both PC only, 0 EUR, no server. **[MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells.]**

## (a) 19c: the DG-made tag, log-only, on the 19b gate-OFF runs (core-OFF and dose-OFF, seed 115)

- New script `a0/dg_tag3.py`: the 18d tag rules on the saved granule counts per visit, with the right and wrong raises defined against the DG-made cores (grp["dg_cells"]) instead of the D36a hit masks.
  - Count rule: q is tagged in visit v if at least k of its granule inputs fired in v, for k = 2, 4, 6, 8, 12.
  - Top-p rule: the top p% of CA3 cells by active granule inputs in v, for p = 2, 5, 10 (jitter rng [115, 18] as 18d).
  - Gate rule as 18b: a plateau of p for (g, P) at window n may raise q -> p only if q was tagged in a visit to P with event g within tau before; tau 30 min, 1 h, 6 h, 1 day, unlimited.
  - A check in the script: the logged DG cells, shifted to local ids, must equal keep's reference cores.
- **Line (as 18d): block >= 0.90 and kept >= 0.9 at some setting.**
- Reported: block and kept per setting, and block per 14a source group (same window, same memory later, near in time, shared cell, other memory far, never tagged).
- Wall time: under 5 min per run.
- If it passes: propose Item 20 (5-day learning run with the DG tag as the gate, replacing the oracle; seed 115, PC). If it fails: the numbers, the leak sources, and the next lever.

## (b) core-ON on seeds 116 to 118 plus the g1 controls

- Arms: core-ON (g66d50, `--memory-gate --dg-e3 --dg-instruct core:1.7`, the rest as 19b) and the g1 control (`--cf g1 --ref-arm g66d50`, same flags), on seeds 116, 117 and 118. That is 6 jobs, run in 2 rounds of 3 (the PC's 3-job rule): about 2 x 100 min = 200 min. Free memory is 8.7 GB, and each job needs about 1.5 GB.
- **Harness fix for the g1 control (`a0/dgi.py`, `a0/cp_probe.py`):**
  - The reference cores must be the ones the g66d50 arm would form.
  - With `--ref-arm` different from the run's own arm, `dgi.py` replays the reference arm's D36a counts (the `reference_cores` replay, with g66d50 gains) and chooses round(1.7 x count) cells by the same DG drive. These are logged as grp["dg_ref_cells"], and `reference_cores` reads them when present.
  - The run's own plateau cells (grp["dg_cells"], which feed the gate tags) are unchanged.
  - For core-ON, the reference arm is the run's own arm, so this branch never runs and core-ON is unchanged.
  - A 1-day full-scale g1 check, run before launch, must show dg_ref_cells being logged.
- **Lines:**
  - core-ON: mean over seeds 115 to 118 of recruited >= 0.5 and strict >= 0.9 at x 0.75; G1 and G2 <= 1.25 x IL; G3 provisional (4 seeds now);
  - g1 quiet: recruited <= 0.10 and false strict <= 20 (mg12_eval rule);
  - reported: the SD over seeds and the N-of-8 counts.

## Predictions

| Prediction | P |
|---|---|
| 19c passes (block >= 0.90 and kept >= 0.9) on core-OFF | 0.25 |
| 19c: the best block on core-OFF is above 18b's 0.076 | 0.70 |
| core-ON, mean over seeds 115 to 118: recruited >= 0.5 and strict >= 0.9 | 0.70 |
| core-ON: G1 and G2 pass on all 8 (4 seeds x 2 memories) | 0.45 |
| g1 control quiet | 0.70 |

## Result (a): 19c (2026-11-09 03:20, log-only, about 5 s per run, 0 EUR; results/i19/*/dg_tag3.json)

### Summary

- **19c FAILS the line, but the DG tag now works as a selective signal, which it never did on the D36a cores.** Its best setting with kept >= 0.9 is the top 5% of CA3 cells by active granule input, with unlimited tau:
  - core-OFF: block 0.798, kept 0.905;
  - dose-OFF: block 0.793, kept 0.952;
  - line: block >= 0.90 and kept >= 0.9.
  - In 18d, on the D36a cores, the same setting gave block 0.891 but kept 0.108, and at kept >= 0.9 the best block was 0.076.
  - The reason: the cores are now the cells the DG drives most, so the tag and the core agree.
- **The trade-off is smooth, and the line sits just beyond it:**
  - top 2%: block 0.906 / kept 0.689;
  - top 10%: block 0.676 / kept 0.975 (core-OFF);
  - count k 6: block 0.61 / kept 0.95; k 8: block 0.86 / kept 0.58.
- **Where the leaks come from** (core-OFF, top 5%, unlimited; 30,713 wrong raises, of which about 6,200 leak):

| 14a source | Wrong raises | Blocked | Leaks (share of all leaks) |
|---|---|---|---|
| near in time (another memory's window within 6 h) | 14,529 | 0.831 | about 2,460 (40%) |
| same window (pre and post share a plateau window) | 2,160 | 0.345 | about 1,410 (23%) |
| other memory, far | 5,757 | 0.834 | about 960 (15%) |
| never tagged (pre never a plateau cell) | 3,997 | 0.839 | about 640 (10%) |
| shared cell (pre in 2 or more cores) | 3,986 | 0.872 | about 510 (8%) |
| same memory, later | 284 | 0.204 | about 230 (4%) |

  - The same-window and same-memory-later leaks are pre cells that the DG drives in the very visit of the memory. A visit-level tag cannot separate them from right pre cells, so about 27% of the leaks are out of reach of any tag rule of this kind. Even if those two groups were excused, the rest are blocked at 0.84, still under 0.90.
  - The leaks are not tau-limited: 30 min and unlimited differ by under 0.03.

### Predictions (a), scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| 19c passes on core-OFF | 0.25 | FALSE (0.798 / 0.905) | 0.0625 |
| Best block on core-OFF above 18b's 0.076 | 0.70 | TRUE (0.798 at kept 0.905) | 0.09 |

### Next levers (for the reviewer, not started)

- **The DG tag as a soft gain instead of a hard gate,** recommended: an untagged q -> p raise is scaled by a factor (for example 0.2) rather than blocked. Since block 0.80 at kept 0.9 already holds, a soft gain may push strict precision near the line in a learning run without losing recall. It needs the learning run (Item 20 form) with a new gate mode in `a0/mg.py`: Python harness only, behind a flag, PC.
- **A lower plateau dose:** fewer plateau cells per window means fewer same-window pairs, the second-largest leak.
- **More inhibition for the gate-OFF runaway** (core-OFF CA3 3.66 x D50): this is a model change, so it needs owner approval.

## Result (b): core-ON seeds 115 to 118 plus g1 controls (2026-11-09 06:45; PC 05:09 to 06:43 by the PC clock = 94 min, against about 105 min expected; 0 EUR; results/ib, results/ib/score_b.json)

### Summary

- **core-ON does not hold its seed-115 pass.** Over seeds 115 to 118 at x 0.75:
  - recruited 0.807 (SD 0.026), IN;
  - strict 0.888 (SD 0.026), OUT by 0.012. Per seed: 0.916, 0.855, 0.897, 0.885, so only seed 115 is over 0.9;
  - adjusted 0.964 (SD 0.014); false strict 28.1 (SD 7.2).
- **G2 fails on 6 of 8** (seed and memory) at 1.40 to 5.13 x IL (line 1.25). D50 passes G2 on all 8 on the same seeds (0.73 to 0.90). So the DG-chosen cores raise off-place core firing, and seed 115 (1.09, 0.89) was the lucky seed. G1 is IN on 8 of 8.
- CA3 stays within 1.33 x D50 on every day and seed: no runaway.
- **The g1 control is quiet on all 3 seeds:** recruited 0.068 / 0.066 / 0.083, false strict 2.75 / 4.0 / 3.25 (lines 0.10 and 20). The reference-core fix works. Item 20's g1 fail (false strict 25.25) therefore comes from the DG-tag gate, not from the harness.
- **Noise rule:** strict is near the line, which would call for 2 extra seeds. But the arm already fails G2 on 6 of 8, which extra seeds cannot reverse, so I did not run them. That saves about 2 x 50 min of PC time.

### Table (x 0.75, f 0.5)

| Seed | Recruited | Strict | Adjusted | False strict | CA3 x D50 max | G1 | G2 | g1 recruited / false strict |
|---|---|---|---|---|---|---|---|---|
| 115 | 0.828 | 0.916 IN | 0.983 | 20.25 | 1.23 | 0.70 0.45 | 1.09 0.89 IN | (19b: not run) |
| 116 | 0.787 | 0.855 OUT | 0.948 | 37.5 | 1.20 | 0.94 0.59 | 1.82 1.40 OUT | 0.068 / 2.75 IN |
| 117 | 0.831 | 0.897 OUT | 0.963 | 26.0 | 1.31 | 1.20 0.87 | 1.62 5.13 OUT | 0.066 / 4.0 IN |
| 118 | 0.783 | 0.885 OUT | 0.961 | 28.5 | 1.33 | 1.06 0.64 | 1.52 2.19 OUT | 0.083 / 3.25 IN |
| mean (SD) | 0.807 (0.026) | 0.888 (0.026) | 0.964 (0.014) | 28.1 (7.2) | | 8/8 IN | 2/8 IN | 3/3 quiet |
| D50, same seeds | | | | | | 8/8 IN | 8/8 IN (0.73 to 0.90) | |

### Brier (the three (b) predictions)

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| core-ON mean over seeds 115 to 118: recruited >= 0.5 and strict >= 0.9 | 0.70 | 0 (strict 0.888) | 0.4900 |
| core-ON: G1 and G2 pass on all 8 | 0.45 | 0 (G2 2 of 8) | 0.2025 |
| g1 control quiet | 0.70 | 1 (3 of 3) | 0.0900 |

Mean = 0.7825 / 3 = 0.261.

### Reading

- The oracle gate with the DG-chosen cores recalls better than D50 (0.807 vs 0.512 recruited), and its precision is close to the line (0.888 vs 0.9). The cost is off-place firing of the core cells (G2).
- So the target for Item 21 is now 0.888 / 0.964 on the oracle, not 0.916. A label-free gate cannot be expected to beat the oracle.
- The G2 cost is a property of the DG cores themselves. A gate change will not fix it; a plateau dose or inhibition change might, and both are model changes for the reviewer.
