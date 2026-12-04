# Item 69b Rung 1 (reviewer 20 Nov 16:05; PC, 0 EUR, on the saved day-5 states of the dev seeds w1170 s117 and s119): a rest state calibrated by a feedback rule, and whether its bursts carry the memories' cores. Declared before any run on the states

Written 2026-11-20 16:37 PC clock (the cloud job saving the states is running; no state number seen).

## Brain-way lines
1. Region: CA3 in rest, where sharp-wave bursts start (F0959). 2. A rest state of the existing CA3 (on a copy), no new region. 3. If missing: no replay (Items 68e and 69). 4. Not 100%: some memories ignite, others not. 5. No hand tuning: the rest state finds its own working point by a homeostatic feedback rule (activity-dependent regulation of inhibition and excitability; Vogels 2011 inhibitory homeostasis toward a target activity, F0963, abstract only; the hippocampal time constants are not known, F1130); the target is a burst size, not a memory.

## Code (harness only; defaults leave Item 69 unchanged)
- a0/rest69.py gains three module settings, all off by default: V_SHIFT (mV added to every CA3 pyramidal cell's resting potential in rest), SYN_HZ (real synaptic Poisson input onto every CA3 pyramidal cell through the circuit's own external-drive channel, weight w_ev_in = 80, the event-input weight), BLOCK (an extra seed term for repeated rest blocks). With the defaults the code path, draws included, is the declared Item 69 rest.
- a0/rest69_rung1.py (written before any run): loads a state (exact resume), runs the adaptation and the measurement below, stops before any guard probe.

## Variants (both start at P3's inhibition scale 0.30, V_SHIFT 0)
- **A: 2 ms kicks at 0.1 Hz** (the Item 69 input).
- **B: real synaptic input at 0.1 Hz** (P1: 0.1 Hz Poisson input to excitatory cells, READ), no kicks.

## Feedback rule (fixed now)
- One adaptation step = 1 s of rest on a copy; m = the largest share of CA3 pyramidal cells active in any 100 ms bin of that second.
- If m < 0.04: inhibition scale x 0.8 and V_SHIFT + 0.5 mV. If m > 0.30: inhibition scale x 1.25 and V_SHIFT - 0.5 mV. If 0.04 <= m <= 0.30: in band, adaptation stops.
- Bounds: inhibition scale in [0.05, 1.0]; V_SHIFT in [0, +5 mV] (CA3 rest -65, threshold -50: at most 5 of the 15 mV). At most 40 steps.
- **Stop: not in band after 40 steps -> that variant fails; reported, nothing else tried.**
- Target band 4% to 30% (reviewer's), burst threshold 10% (F0593), runaway above 30%.

## Measurement (after adaptation, with the final values frozen)
- "5 nights" = five 20 s rest blocks on copies of the same day-5 state (BLOCK 1 to 5, new kick and noise draws per block; 100 s in all, the same rest time as 5 nights).
- Burst bin = a 100 ms bin with > 10% of CA3 pyramidal cells active.
- A burst replays memory m (bite@4, danger@1) if >= 50% of m's reference core is active in that bin (the Item 68e / 69 rule).
- **Line (reviewer's check, interpretation stated):** >= 4 burst bins replaying bite and >= 4 replaying danger, summed over the 5 blocks, on both dev seeds, for at least one variant. (The reviewer wrote "core share of each burst >= 50%"; read here as >= 50% of the core active in the burst, the rule used since Item 68e. The other reading, the share of the burst's active cells that are core cells, is reported for every burst too.)
- Reported per variant and seed: adaptation path (steps, final inhibition scale and V_SHIFT), burst share per bin (distribution), which memory ignites in each burst (the (group, place) reference core with the largest active share), core share both ways, and whether neutral memories (sleep, talk cores) ignite.

## Predictions (mine)
| # | Prediction | P |
|---|---|---|
| 1 | variant A reaches the band on both seeds | 0.55 |
| 2 | variant B reaches the band on both seeds | 0.45 |
| 3 | the line (core bursts for bite and danger) met by some variant | 0.25 |
| 4 | bursts, when present, are mostly one large core (bite or danger) | 0.60 |

## Reading rule (reviewer's)
- Bursts appear and carry cores -> report; the 5-seed Item 69 wave with the cortex needs a cap above the 0.30 left: the owner's, asked when this report is in.
- No variant gives core bursts -> report; the reviewer moves to Rung 2 (CA3 rest-plasticity consolidation) as a new declared item.

## Amendment 19:17 (before any Rung 1 number; owner answer to the agent's question, about 17:47: "Run it on the cloud")
- The PC run was stopped at its start by the memory reaper (about 5.6 GB free; nothing measured). Rung 1 now runs on one cpx62: the two day-5 states are rebuilt there (same command as Item 69b; no uploads), and a0.rest69_rung1 starts on each state as soon as its file is complete, while the job finishes its own tests. Rule, variants, lines, predictions and reading unchanged.
- Cost: the owner raised the Item 69 cap by about 0.10 (0.60 -> 0.70 EUR); spent 0.29; wave cap **0.41 EUR** (estimate about 1.3 to 1.7 h x 0.2452 = 0.32 to 0.42 EUR). States are deleted on the server after Rung 1 (the PC already has them).
