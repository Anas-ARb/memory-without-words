# Item 69c (reviewer 20 Nov 20:40, APPROVED; PC, 0 EUR): Rung 1 again with the band floor at the burst size. Declared before any run

Written 2026-11-20 23:20 PC clock. No Item 69c number seen.

## Brain-way lines
1. Region: CA3 in rest, where sharp-wave bursts start (F0959). 2. A rest state of the existing CA3 (on a copy), no new region. 3. If missing: no replay (Items 68e, 69, 69b Rung 1). 4. Not 100%: some memories ignite, others not. 5. No hand tuning: the same homeostatic feedback rule as Rung 1 finds the working point; the target is a burst size, not a memory.

## The only change from Rung 1 (audits/2026-11-20_item69b_rung1_declared.md)
- Band 10% to 30% (was 4% to 30%): stop when the largest 100 ms bin of a 1 s step is in [0.10, 0.30]; below 10%: inhibition x 0.8 and V_SHIFT +0.5 mV; above 30% (runaway): inhibition x 1.25 and V_SHIFT -0.5 mV. Same bounds (inhibition [0.05, 1.0], V_SHIFT [0, +5 mV]), at most 40 steps; not in band after 40 steps = that variant fails, reported, nothing else tried.
- Code: a0/rest69_rung1.py reads the floor from NEURA_BAND_LO (default 0.04 = Rung 1 unchanged); this run sets NEURA_BAND_LO=0.10.
- Same variants (A kicks 0.1 Hz; B synaptic 0.1 Hz), same measurement (5 x 20 s blocks, burst bin > 10%), same replay rule (>= 50% of the reference core active in the burst bin), same line: >= 4 burst bins replaying bite@4 and >= 4 replaying danger@1, summed over 5 blocks, on both dev seeds, for at least one variant.

## Run
- PC, the saved day-5 states in results/i69b_cloud (w1170 s117, s119), the same command as Rung 1 (exact resume), 2 jobs at once from a script file (a0/i69c_pc.sh), Below Normal.
- Expected wall time: Rung 1 took about 15 min per state on the cloud; on the PC with load time and more adaptation steps about 20 to 45 min.
- If the memory reaper stops it: wait for memory, retry on the PC, report. No cloud (reviewer).

## Predictions
| # | Prediction | Mine | Reviewer |
|---|---|---|---|
| 1 | some variant reaches a 10% bin (in band) on both seeds | 0.55 | 0.50 |
| 2 | the line (>= 4 bite AND >= 4 danger replay bins, both seeds, some variant) | 0.15 | 0.20 |
| 3 | runaway (> 30%) seen at the band edge in some adaptation path | 0.35 | 0.25 |
| 4 | bursts, when present, are mostly one large core (bite or danger) | 0.50 | |

## Reading rule (reviewer's)
Bursts appear and carry cores -> report; the 5-seed Item 69 wave with the cortex needs a cap above what is left: the owner's. Bursts without cores, or no bursts -> report; the reviewer moves to Rung 2. Cost: TODAY 0.85, CUMULATIVE about 20.62 EUR (this item 0 EUR).
