# Item 47b report: waive C2 for same-engram pairs (`--dg-gate hard:p5:g6:se`)

Declared in audits/2026-11-12_item47b_declared.md before any result. Scorer a0/score47b.py (written and dry-run before results). Output audits/scores/2026-11-12/score47b.json. Wave commit 586f973, one server (cpx62), 5 jobs, 23:12 to 00:10 PC clock (63 min).

## Result: the step passes (B1, B2, B3). Recall up by 0.15 with precision unchanged

Paired se minus 47a reference, world 1001, seeds 119, 125, 126 (mean +- SE, n = 3).

| Line | Measure | Ref | se | Diff | Pass line | Verdict |
|---|---|---|---|---|---|---|
| B1 | recruited (f 0.5, drive 0.75) | 0.558 +- 0.020 | 0.704 +- 0.010 | **+0.146 +- 0.016** | diff > 2 SE (0.033) | **PASS (IN)** |
| B2 | strict precision, mean | 0.911 | **0.909** +- 0.002 | -0.002 +- 0.012 | >= 0.90 | **PASS (IN)** |
| B3 | G2 core off-place / IL | 6 of 6 | **5 of 6** (max 1.462, s119 danger) | | <= 1.25 on >= 5 of 6 | **PASS (IN, at the floor)** |
| B4 | g1 control s119 | | recruited 0.053, false_strict 2.75 | | <= 0.10 and <= 20 | **PASS (IN)** |
| K | ca3_d5 | 0.342 | 0.354 | **+0.0116 +- 0.0018** | \|diff\| <= 2 SE | **FAIL (OUT)** |
| K | dg_d5 | 0.250 | 0.249 | -0.0010 +- 0.0005 | | PASS (IN, 1.9 SE) |
| K | ca3_bin_d5 | 0.0441 | 0.0443 | +0.0001 +- 0.0012 | | PASS (IN) |

- **Per seed, recruited ref -> se:** 119: 0.598 -> 0.718; 125: 0.535 -> 0.711; 126: 0.542 -> 0.684. All three rise by 0.12 to 0.18.
- **Per seed, strict:** 119: 0.923 -> 0.912; 125: 0.883 -> 0.905; 126: 0.928 -> 0.910. All three se values are 0.905 to 0.912.
- **For comparison, the 47a probe-drive trade-off:** reaching recruited 0.70 there cost strict about 0.85 (drive 0.5: 0.725 / 0.838). Here se gets 0.704 at 0.909, so the waiver beats the trade-off line rather than moving along it.
- **false_strict:** 19.9 -> 22.3 (+2.4 +- 2.7), inside noise.
- **K fail, in size:** CA3 day-5 rate +3.4% (0.342 -> 0.354). It is consistent on all 3 seeds, so it is real but small; there is no runaway (day-3 tripwire ratio 1.01). It is reported and not hidden; under the declaration K is not part of the step gate.
- **Gate passes:** about +50% passed raises (s119: 10 692 -> 16 056 of about 1.15 M checks). This is the waiver at work.
- **Condition 5, hit windows per B cell:**
  - Missed cells: 1.60 -> 1.38 (-0.22 +- 0.03).
  - Recalled cells: 2.49 -> 2.45 (-0.04 +- 0.03).
  - The missed cells left in se have even fewer windows. The waiver rescued the cells that had windows but failed C2. What remains is the window-count limit, the half-as-many-windows cells from 47a.
- **Flag-off identity:** the full-scale reference rerun s119 is bit-identical to 47a's s119 (keep files). **IN.**
- **Tripwires:** none fired. Day-3 CA3 se/ref 1.012 (line 0.60); first se job recruited 0.718, strict 0.912 (lines 0.40 / 0.88).

## Brier (predictions declared before the run)

| # | Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|---|
| 1 | Ref s119 rerun bit-identical | 0.95 | yes | 0.0025 |
| 2 | No tripwire fires | 0.80 | yes | 0.0400 |
| 3 | B1 | 0.70 | yes | 0.0900 |
| 4 | B2 | 0.50 | yes | 0.2500 |
| 5 | B3 | 0.65 | yes | 0.1225 |
| 6 | B4 | 0.80 | yes | 0.0400 |
| 7 | K holds | 0.45 | no | 0.2025 |
| 8 | Step passes, go to 9 seeds | 0.30 | yes | 0.4900 |
| 9 | Missed cells' windows up > 2 SE | 0.30 | no (down) | 0.0900 |

Sum 1.3275 / 9 = **Brier 0.148**. I underrated B2 and the step: I expected precision to fall along the 47a drive line, and it did not.

## Incident during this item (full account in AGENT_LOG 12 Nov 23:02 and 23:0x)
- **19:50 double launch, void.** Watchers v1 and v2 survived as orphan bash loops after their Claude shells were killed. When DD2 closed (about 19:50), both launched the same wave on one server into one folder: 10 jobs, day 1 at about 3600 s vs 515 s. It hit the 0.40 money cap at 21:18 with no keep files. Cost 1.47 h x 0.2452 = **0.36 EUR**. Kept as results/c2se_47b_dup1950_void and not scored.
- **23:03 duplicate launch.** I launched without first seeing the 19:50 run in the wave log. Killed at server-up and the server deleted at 23:06; one started hour, about **0.25 EUR**.
- **Fixes (new rules for me):**
  - Before any launch, read the wave log tail and the results folder for an earlier run of the same item.
  - After a watcher's shell is killed, check `ps` for orphan watcher loops and kill them.
  - One launcher per item.

**Reviewer 12 Nov 23:10 conditions** (the note was written after the clean relaunch at 23:07):
- **(2) Watchers killed and verified:** done before 23:07. `ps` showed no start_i47b_when_free* or run_i47b process, and the launch was a single one with no duplicate log lines.
- **(3) Clean-run cap 0.40:** held. The clean run cost 0.26.
- **(4) Early check:** done. The first units took 8.7 min (projection line 23:22:57), against 47a's 515 s day 1, so this was not a duplicate wave.
- **(1) Single-instance lock and live-server check:** not in this launcher. It will be built and tested on a 1-minute dry run before the next launch (the 9-seed wave).

## Cost

| Part | Arithmetic | EUR |
|---|---|---|
| This wave | server 23:08 to about 00:12 = 1.07 h x 0.2452 | 0.26 |
| Void 19:50 run | 1.47 h x 0.2452 | 0.36 |
| 23:03 duplicate | one started hour | 0.25 |
| **Item 47b total** | | **0.87** (wave inside its 0.40 cap; 0.61 lost to the launch faults) |

- **TODAY** (since 00:00, 13 Nov PC clock): 0.26 EUR. This wave ran 23:08 to 00:12; I count it on 13 Nov.
- **12 Nov total:** 2.85 + 0.36 + 0.25 = 3.46 EUR.
- **CUMULATIVE** since 11 Nov: about 15.50 + 0.36 + 0.25 + 0.26 = **16.37 EUR**.

## Next (the declared gate, condition 4)
B1, B2 and B3 pass, so the declaration says: go to 9 seeds, cap 0.80, without waiting. K (CA3 +3.4%) is carried as a watch measure into the 9-seed wave, with a declared line.
