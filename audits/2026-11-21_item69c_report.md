# Item 69c report: Rung 1 with the band floor at 10%. LINE NOT met. CA3 rest is all-or-none: under 10% or the whole of CA3

Written 2026-11-21 00:20 PC clock. Declaration audits/2026-11-20_item69c_declared.md (cd96363, before any run). Script a0/i69c_pc.sh, a0/rest69_rung1.py with NEURA_BAND_LO=0.10. Scores audits/scores/2026-11-21/i69c_s117.json, i69c_s119.json.

## Run
- PC, 0 EUR. s117 23:20:42 to 23:38:54 (18.2 min); s119 23:21:13 to 00:12 (about 51 min; its measurement ran 5 x 20 s at full CA3 activity, which is slow).
- The PC memory reaper killed the launcher shell at about 23:39 (free memory 2.25 GB); the s119 Python job survived and finished by itself (rc not logged by the launcher; its json and log are complete, no traceback). Nothing restarted.

## Result
| seed | variant | steps | in band | final inh, V_SHIFT | steps with runaway (100%) | largest non-runaway bin |
|---|---|---|---|---|---|---|
| 117 | A kicks | 40 | NO (fails) | 0.079, +3.0 mV | 17 | 9.7% |
| 117 | B synaptic | 40 | NO (fails) | 0.123, +2.0 mV | 18 | 4.9% |
| 119 | A kicks | 39 | yes, at 10.04% (step 38) | 0.079, +3.0 mV | 16 | 10.0% |
| 119 | B synaptic | 40 | NO (fails) | 0.079, +3.0 mV | 17 | 7.0% |

- Every path oscillates between two neighbouring settings: at inhibition 0.079 to 0.098 / +2.5 to +3 mV the largest bin is 4% to 10%; one step further (0.063 / +3.5 mV, or sometimes the same setting) the largest bin is 1.0, i.e. every CA3 pyramidal cell fires in that 100 ms. No setting gave a bin between 10.04% and 100%.
- s119 A, the only variant in band, entered it at the edge (10.04%). Its measurement with those values frozen: 995 of 1000 bins at 100% of CA3 (q50 = q90 = q99 = max = 1.0). This is runaway, not replay. The replay rule counts 995 bins for bite and 995 for danger only because every cell is active; the cores are 3.6% of the active cells (core_share_of_burst_cells 0.036), and "danger@1" tops the ignite list only by tie order. Reported as runaway, no core replay.
- Line (>= 4 bite and >= 4 danger replay bins on both seeds, some variant): NOT met (s117 has no variant in band; s119's counts are runaway).

## Predictions (Brier)
| # | Prediction | Mine | Reviewer | Outcome | Brier mine | Brier reviewer |
|---|---|---|---|---|---|---|
| 1 | some variant in band on both seeds | 0.55 | 0.50 | no (s117 none) | 0.3025 | 0.2500 |
| 2 | the line met | 0.15 | 0.20 | no | 0.0225 | 0.0400 |
| 3 | runaway > 30% seen at the band edge | 0.35 | 0.25 | yes (all 4 paths) | 0.4225 | 0.5625 |
| 4 | bursts mostly one large core | 0.50 | | not scored: the only > 10% bins are whole-CA3 events where every core is fully active; one core cannot be told | | |

Mean Brier: mine (0.3025 + 0.0225 + 0.4225) / 3 = 0.7475 / 3 = **0.249**; reviewer (0.25 + 0.04 + 0.5625) / 3 = 0.8525 / 3 = **0.284**.

## Reading (reviewer's rule)
No core bursts at the band edge: the trained CA3 in rest has no stable middle state at these step sizes (asynchronous at most about 10%, or full runaway). By the declared rule this goes to Rung 2 (CA3 rest plasticity), the reviewer's new item. Not tried (would be a change after results): smaller steps, a finer band, a different inhibition model.

## Cost
Item 69c 0 EUR (PC). TODAY (21 Nov) 0 EUR; 20 Nov 0.85 EUR; CUMULATIVE about 20.62 EUR. Item 69 0.58 of 0.70.

Idle after this report.
