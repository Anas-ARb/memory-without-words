# Item 61 (reviewer APPROVED 18 Nov; PC only, 0 EUR, no model or kernel change): save per-cell core counts in the G2 probe, rerun, score Item 60's lines. Declared before any code or run

Written 2026-11-18 (PC clock, see AGENT_LOG).

## The change (save only)
- Flag `--probecells` (file tag `_pcl`), in a0/pc1.py next to the existing `--cellrec` block.
- What is saved: for each test memory (bite, danger) of the pc1 probe on day 5, the core cell ids and each core cell's spike count in the f = 0 probe (full place input, no removal) at EVERY place Q (0 to 23), the memory's own places included (needed for the in-place 95th percentile), plus the list of the memory's places. Written into the job json under `pc1.probecells`.
- Size per run: 2 memories x 24 places x core size (about 230 to 305 cells) = about 11000 to 15000 integers, about 60 to 90 KB of json.
- Why it cannot change the simulation: it reads `probes[(Q, 0.0)]`, arrays that the probe already computed and keeps; no random draw, no state change, and it runs after the probes.

## Identity gate (step 2; any difference stops everything, no scoring)
- G1: flag OFF, L1 w1170 s117 rerun on the PC: bit-identical (arrays, a0.arm_cmp) to the saved 45c run results/ca3sel_45c_cloud/results/ca3sel_45c/ref_L1w_117 (the cloud run; PC vs cloud differ only in the world_dir path string).
- G2: flag ON: the same arrays (spike counts, weights) as OFF, and the same G2 numbers (bite and danger vs the old IL) to the last digit.
- Plan to save PC time: round 1 runs L1 with the flag ON, and a flag-OFF L1 run beside it as the identity reference (4 jobs over 2 rounds is too slow; see Runs).

## Runs (step 3; PC, at most 3 jobs at a time)
- Round 1 (3 jobs, about 80 min): L1 + pcl, se + pcl, se + hb + pcl on w1170 s117 (G2 1.039 / 1.476 / 2.307 in their saved runs).
- Identity: G1 is checked on the L1 + pcl run itself against the saved 45c run (arrays must be identical; the json gains only `pc1.probecells` and the tag); se + pcl and se + hb + pcl likewise against their saved runs (47c se_L1w_117, results/hb_58_pc/se_hb_117). G2 numbers recomputed from the new runs must equal the saved ones. This replaces a separate flag-OFF job: if the arrays and G2 equal the saved flag-OFF runs, flag ON changed nothing.
- Round 2 (sd50, ii6.25) only if round 1 gives a clear result by Item 60's decision rule and the PC stays stable.

## Scoring lines (Item 60's text, unchanged)
- Curve B (off-place at each wrong place Q): x = fraction of the core directly driven by place input (active Q seed cells), y = fraction of non-seed core cells firing above the L1 in-place 95th percentile [MODEL-ASSUMPTION]. Curve A (recall trials): x = fraction of the core directly driven by the cue, y = fraction of the rest of the core recruited. Per arm: one logistic fit to A and B together, then separate fits; report the gap (median x of cues minus median x of place seeds).
- SHARED CURVE: B points inside the 90 percent band of the A-fitted curve in at least 3 of 4 G2-failing arms. (Round 1 has 2 G2-failing arms, se and se + hb; with round 1 only, the line is scored as "2 of 2" and reported as not yet decided by the 3-of-4 rule unless round 2 runs.)
- GAP: cue x minus seed x >= 0.15 with bootstrap 90 percent CI above 0.
- BRIDGE confirmed: on danger se + hb at least 60 percent of the excess is in non-seed core cells AND the cell-level partial correlation >= 0.30 with shuffle p < 0.01.
- BRIDGE general: same sign and p < 0.05 in at least 2 of the other 3 failing arms or memories.
- PRIME closed: under 30 percent of missed cells were DG-driven (scored in Item 60 option 1 from saved logs).
- Definitions fixed now: seed cells at Q = core cells with rate >= 1 Hz in the L1 reference run's real visits to Q, days 1 to 5 (exactly as a0/g2_cause49.py builds `seed`; corrected 18 Nov before any Item 61 result: the first text said "above zero", which contradicted "as g2_cause49 builds"); "active Q seed cells" = seed cells with at least one spike in the f = 0 probe at Q; "excess" at Q = arm count minus L1 count per core cell, summed; cell-level test: for each (non-seed core cell r, wrong place Q), r's excess at Q against the added strong weight (synapses with w > 1.5 x w_start, as Item 49's M3; arm minus L1; corrected before any result from the first text's 5 x) r receives from Q's seed cells; partial correlation controlling for the number of Q seed cells and their mean in-place rate; null = 1000 shuffles of the place labels.
- Decision rule (Item 60): shared curve AND gap -> next piece is a fixed, activity-scaled inhibition threshold; shared curve, no gap -> send the literature question; curves differ -> the leak is not completion, reopen the diagnosis.

## Predictions (Item 60's numbers, carried over)
| # | Prediction | P |
|---|---|---|
| 1 | shared curve | 0.60 |
| 2 | gap exploitable | 0.40 |
| 3 | bridge confirmed | 0.50 |
| 4 | bridge general | 0.30 |
| 5 | bite reversal explained by seed-count confound | 0.30 |
| 6 | prime closed | 0.50 |
