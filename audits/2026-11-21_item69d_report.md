# Item 69d report: TM short-term plasticity in the rest copy. Every measured block ends in runaway; the literal replay count meets the line, but only in runaway blocks (ambiguity reported, not resolved)

Written 2026-11-21 01:10 PC clock. Declaration audits/2026-11-21_item69d_declared.md (4c1eba2, before any run; it already stated that with P3's constants the synapse facilitates at 10 to 50 ms intervals). Script a0/i69d_pc.sh. Scores audits/scores/2026-11-21/i69d_s117.json, i69d_s119.json.

## Run
PC, 0 EUR. Waited for memory (1.3 GB free at 00:17), launched 00:33:16. s117 00:33:16 to 00:55:27 (22.2 min), s119 00:33:46 to 01:01:51 (28.1 min). Both rc 0, no traceback, nothing restarted.

## Result
| seed | variant | steps | band reached at (inh, V_SHIFT, max bin) | blocks: runaway (100% bin) at ms | bins > 10% | of them 10% to 30% | replay bins bite / danger |
|---|---|---|---|---|---|---|---|
| 117 | A kicks | 1 | 0.300, 0, 10.5% (step 0) | 1961, 1570, 5372, 1019, 1551 | 6 | 1 | 6 / 6 |
| 117 | B synaptic | 4 | 0.333, +0.25, 13.7% (step 3) | 1019 in all 5 | 10 | 5 | 5 / 10 |
| 119 | A kicks | 3 | 0.243, +0.5, 20.4% (step 2) | 708, 395, 1179, 454, 864 | 5 | 0 | 5 / 5 |
| 119 | B synaptic | 27 | 0.365, 0, 17.0% (step 26) | 1346 in all 5 | 10 | 5 | 10 / 10 |

- Facilitation as computed before the run: runaway now comes at inhibition 0.27 to 0.33 with V_SHIFT 0 to +0.25 mV (Item 69c: about 0.06 to 0.10 with +2.5 to +3.5 mV). At P3's own scale 0.30 with no shift, s117 already runs away (B, step 0).
- Every one of the 20 measured blocks ended in runaway (all of CA3 in one 100 ms bin) within 0.4 to 5.4 s; the declared stop then ended the block (the rest of each 20 s block is counted as empty bins, so the q50/q90 bin fractions are not meaningful here).
- Each block has exactly one 100% bin plus at most one other bin over 10% before it. Whether that other bin (10% to 30%) is a separate bounded burst or the ramp into the runaway cannot be told from the saved output (bin times were not saved). It comes in the same block as the runaway, at most 5.4 s earlier.
- In every counted burst the reference core of danger@1 (or danger@6 / danger@21) is fully active, and bite@4 is at least 50% active (the replay rule): cores are 3.6% to 6.0% of the active cells. "Which memory" cannot be told in a bin where nearly all of CA3 fires.
- Variant B has no kick draws and the circuit's noise generator is restored before each block, so its 5 blocks are the same event five times (identical runaway times 1019 and 1346 ms). This was also true in Rung 1 and Item 69c (variant B there had no bursts). Its counts are 1 event x 5, not 5 events.

## Line: AMBIGUOUS (reported, not resolved)
- Literal count as declared (>= 4 bite and >= 4 danger replay bins, summed over 5 blocks, both seeds, some variant): MET for A (6/6 and 5/5) and for B (5/10 and 10/10).
- But every counted bin lies in a block that ended in runaway, most counted bins ARE the 100% bin, B's counts are one event repeated, and in Item 69c the reviewer ruled a 100% bin "runaway, not replay". On that reading the line is NOT met: no bounded burst carried a core in a block that stayed bounded. The reviewer's call.

## Predictions (Brier)
| # | Prediction | Mine | Reviewer | Outcome | Brier mine | Brier reviewer |
|---|---|---|---|---|---|---|
| 1 | a bounded burst bin (10% to 30%) on both seeds, some variant | 0.20 | 0.40 | yes (B: 5 bins each seed, all in runaway blocks) | 0.6400 | 0.3600 |
| 2 | the line | 0.07 | 0.15 | ambiguous: literal yes / runaway reading no | 0.8649 / 0.0049 | 0.7225 / 0.0225 |
| 3 | still all-or-none (every path's largest bin under 10% or 100%) | 0.65 | 0.50 | no (adaptation bins 10.5%, 13.7%, 20.4%, 17.0%) | 0.4225 | 0.2500 |
| 4 | runaway at a higher inhibition scale than Item 69c | 0.55 | | yes (0.27 to 0.33 vs 0.06 to 0.10) | 0.2025 | |

Mean Brier, mine: without #2 (0.64 + 0.4225 + 0.2025) / 3 = 1.265 / 3 = 0.422; with #2 literal (1.265 + 0.8649) / 4 = 0.532; with #2 runaway reading (1.265 + 0.0049) / 4 = 0.317.
Reviewer: without #2 (0.36 + 0.25) / 2 = 0.305; with #2 literal (0.61 + 0.7225) / 3 = 0.444; runaway reading (0.61 + 0.0225) / 3 = 0.211.

## Reading (reviewer's rule; which branch is the reviewer's call)
- If the literal count stands ("core bursts"), the rule says: report; the five-seed wave with the cortex needs a cap above the 0.12 EUR left: the owner's.
- If the runaway reading stands (no bounded core bursts), option 1 applies (owner's pre-approval 20 Nov 10:47): record "two-feature gate adopted as the working design" and put the next decision to the owner (Rung 4 scale test with a cap, or retrieval-driven reactivation).
- My reading, for the record: with P3's constants this synapse adds drive, not a brake, so it is not the termination mechanism the review asked for; the result is runaway at P3's own sleep inhibition. Not tried (would be a change after results): depressing constants, saving bin times, a variant B with a fresh noise stream per block.

## Cost
Item 69d 0 EUR (PC). TODAY (21 Nov) 0 EUR; CUMULATIVE about 20.62 EUR. Item 69 0.58 of 0.70.

Idle after this report.
