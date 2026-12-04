# Item 69d (reviewer 21 Nov 00:20, APPROVED; PC, 0 EUR): one termination mechanism in the rest copy: Tsodyks-Markram short-term plasticity on CA3 E-E. Declared before any run

Written 2026-11-21 00:25 PC clock. No Item 69d number seen.

## Brain-way lines
1. Region: CA3 in rest, where sharp-wave bursts start (F0959). 2. A rest state of the existing CA3 (on a copy), no new region; learning and tests untouched; off by default. 3. If missing: no bounded bursts (Item 69c: all-or-none). 4. Not 100%: some memories ignite, others not. 5. No hand tuning: the synapse rule and its constants are P3's (Table 1); the working point is found by the same feedback rule; the target is a burst size, not a memory.

## Mechanism (implementation form stated; constants P3 Table 1, audits/2026-11-20_item68i_constants.md: U 0.2, tau_d 20 ms, tau_f 1500 ms)
- One (x, u) pair per presynaptic CA3 pyramidal cell, applied to all its CA3 E-E synapses (Markram 1998 form): at rest x = 1, u = U. Efficacy of a spike = u x / U times the stored weight (a rested synapse = stored weight). At a spike: x <- x - u x, then u <- u + U (1 - u). Between spikes: x recovers to 1 with tau_d, u relaxes to U with tau_f. Updated every 1 ms chunk (the rest's own step); stored weights restored after each rest.
- Code: a0/rest69.py STD (off by default) and ABORT_FULL (off by default); a0/rest69_rung1.py reads NEURA_REST_STD, NEURA_ABORT_FULL, NEURA_STEP, NEURA_MAX_STEPS (defaults = Item 69c unchanged).

## Check before the run (reused constants, computed now): with these constants the synapse FACILITATES at moderate rates
Efficacy of spike n in a regular train (computed from the rule above):
| ISI | spike 2 | spike 5 | spike 10 | spike 30 |
|---|---|---|---|---|
| 1 ms | 1.46 | 0.57 | 0.25 | 0.24 |
| 3 ms | 1.49 | 0.94 | 0.71 | 0.70 |
| 5 ms | 1.52 | 1.25 | 1.10 | 1.10 |
| 10 ms | 1.58 | 1.83 | 1.90 | 1.95 |
| 50 ms | 1.74 | 3.04 | 3.81 | 4.09 |
Because tau_f (1500 ms) is far longer than tau_d (20 ms), u builds up over seconds and each spike becomes stronger, up to about 4 x at 10 to 20 Hz. Depression appears only at intervals under about 5 ms (over about 200 Hz). So in this rest the mechanism mostly strengthens CA3 E-E drive at ordinary rates; it can only cut the very fast firing inside a runaway. This is reported before any run, not changed: the item is run exactly as approved (the reviewer chose P3's constants and the TM form), and the reviewer reads the result.

## Run (as approved)
- Same variants (A kicks 0.1 Hz, B synaptic 0.1 Hz), same measurement (5 x 20 s blocks; burst bin > 10%), same replay rule (>= 50% of the core active in a burst bin), same line (>= 4 bite and >= 4 danger replay bins on both seeds, some variant).
- Feedback rule: band 10% to 30%; below: inhibition x 0.9 and V_SHIFT +0.25 mV; above 30%: inhibition x 1.11 and V_SHIFT -0.25 mV; at most 60 steps; bounds inhibition [0.05, 1.0], V_SHIFT [0, +5 mV]; not in band after 60 steps = that variant fails.
- Declared stop: any rest (an adaptation step or a measurement block) ends at once when a 100 ms bin reaches 100% of CA3 pyramidal cells (in an adaptation step this gives m = 1.0, the same decision as a full second). Reported per block.
- PC, saved day-5 states (results/i69b_cloud, w1170 s117 and s119), script a0/i69d_pc.sh. Expected wall time 20 to 60 min per state (Item 69c: 18 and 51 min); started when PC memory allows (00:17: 1.3 GB free; each job needs about 3 GB). Reaper: wait and retry on the PC; no cloud.

## Predictions
| # | Prediction | Mine | Reviewer |
|---|---|---|---|
| 1 | a bounded burst bin (10% to 30%) on both seeds, some variant (in band and a measured bin in 10% to 30%) | 0.20 | 0.40 |
| 2 | the line (>= 4 bite and >= 4 danger replay bins, both seeds, some variant) | 0.07 | 0.15 |
| 3 | still all-or-none (every path: largest bin under 10% or 100%) | 0.65 | 0.50 |
| 4 | runaway reached at a higher inhibition scale than in Item 69c on some seed (facilitation) | 0.55 | |

## Reading rule (reviewer's)
Core bursts -> report; the five-seed wave needs a cap above the 0.12 EUR left: the owner's. Bounded bursts without cores, or still all-or-none -> report; then option 1 (owner's pre-approval 20 Nov 10:47): record "two-feature gate adopted as the working design" and put the next decision to the owner (Rung 4 scale test with a cap, or retrieval-driven reactivation as a new design). Cost 0 EUR; TODAY 0, CUMULATIVE about 20.62 EUR.
