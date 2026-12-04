# Item 69 (owner 20 Nov 10:34: "Sure move the cap"; hard cap 0.60 EUR): the taught cortex, Step 1 (rest replay on a copy + a cortex of cells that learn). Declared before any code or run

Written 2026-11-20 10:40 PC clock. Design: audits/2026-11-20_item68g_taught_cortex_design.md; constants: 2026-11-20_item68h_constants.md, 2026-11-20_item68i_constants.md. Status of every constant: VERIFIED (number read in the paper), READ (rule or value read in full text by the research agent), CHOICE (no source; fixed here, before any run, with the reason). No constant changes after any number.

## A finding first (correction to Items 68e to 68g)
The circuit already has a nightly sleep (cpm/run.py _sleep: 20 s, noise 3 mV, CA3 plasticity at gain 0.5, CA3 spikes saved in 100 ms bins). Items 68e to 68g said "no rest phase"; that was wrong. Checked on the saved Item 68 A run (w1170 s117): CA3 sleeps at about 0.024 Hz per cell, and in 5 nights x 200 bins no 100 ms bin holds >= 50% of the bite or danger core (highest 5% bite, 31% danger once). So the existing sleep exists but produces no replay; the conclusion of 68e (no natural replay) stands, for this reason. Item 69 does not touch the existing sleep: the disinhibited rest runs on a copy right after it.

## Brain-way lines
1. Region: CA3 replays in a disinhibited rest (sharp waves originate in CA3, F0959; low inhibition in sleep, P3); a neocortex-like store learns from it. 2. Separate module (cortex cells and synapses) plus a rest state of CA3 on a copy. 3. If missing: today's circuit. 4. Not 100%: memories replayed more are taught more. 5. Learning only: no replay list, no labels, the same rules and constants for every brain.

## (1) Rest replay in CA3 (inside the run; flag --cortex-rest, off = bit-identical to wave 3)
- When: every night, right after the existing sleep (5 nights).
- On a copy: the full circuit state is saved and restored exactly as in a0/bs0.probe (snapshot, rng states, counts, sim time, every weight); CA3 plasticity OFF. Learning and every test stay bit-identical to wave 3.
- State: place input and events off (as the existing sleep); noise 3 mV (the circuit's own sleep_noise_mv); CA3 inhibition (every synapse from a CA3 interneuron onto a CA3 pyramidal cell or a CA3 interneuron) x **0.30** (P3 Eq 34 with l_f(CA3) = 0.3, s_f 25 per mM, k_f 3.275 mM at [K+] 3.0 mM: f_I = 0.301; VERIFIED).
- Random input: each CA3 pyramidal cell gets Poisson kicks at **0.1 Hz** (P1, READ); a kick = the circuit's own burst mechanism (v_rest to V_BURST 26.9 mV) for **2 ms** (CHOICE: about one spike; the cue bursts' 28 ms would be a strong cue, not background input).
- Length: **20 s** per night (CHOICE: equal to the circuit's own sleep length; P1 used 10 s). Run in 1 ms chunks with record on; saved: every CA3 pyramidal spike (cell, ms) per night in <tag>_keep_rest.npz.

## (2) Recall data for the cortex (inside the run)
- The Item 68 A replay files (--save-replay) are written as before: stage-1 and stage-2 CA3 counts of the 48 cue trials, the 24 place probes, the neutral trials.

## (3) The cortex (PC, after the run, open loop; nothing flows back in Step 1, so simulating it after the run is identical to simulating it inside)
- Cells: 2,000 E + 500 I (CHOICE, 4:1). LIF with the circuit's own constants: E tau 20 ms, rest -65, threshold -50, reset -62, refractory 2 ms; I tau 10 ms, refractory 1 ms; synapses as instant voltage jumps (CHOICE: simplest form); dt 1 ms (CHOICE: the CA3 spike times are kept at 1 ms); noise 3 mV in rest (the circuit's sleep noise).
- Connections (fixed random graph per seed, drawn from the seed number): CA3 -> cortex E p 0.05 (CHOICE); cortex E->E 0.1, E->I 0.1, I->E 0.25, I->I 0.25 (P1, READ); cortex E -> CA3 back-projection p 0.05 (CHOICE).
- Weights: w_max 1.5 mV for every excitatory synapse (CHOICE: 10 coincident maximal inputs reach the 15 mV from rest to threshold); start: CA3 -> cortex and cortex -> CA3 at 0.1 w_max, cortex E-E at 0.01 w_max (P3: "start near zero", READ); E -> I 1.0 mV, I -> E -2.0 mV, I -> I -2.0 mV (CHOICE). In rest the cortex's I -> E and I -> I weights x 0.30 (P3 l_f(CR) = 0.3, VERIFIED).
- Learning (rest only; P3: cortex potentiation in sleep, READ): triplet STDP on CA3 -> cortex, cortex E -> E and cortex -> CA3 (pre cortex, post CA3, using the recorded CA3 spikes): A2- 7.0e-3, A3- 2.3e-4, A2+ 5.0e-10, A3+ 6.2e-3; trace time constants 16.8 / 33.7 / 101 / 125 ms (P3 Table 1, VERIFIED); amplitudes in units of w_max (CHOICE: P3's weights are relative); gated by P3's rate gate (Eq 28: c_eta 16, s_eta 10, k_eta 0.5, rates as 1 s traces, VERIFIED) with the reference rate = each cell's mean rate over the first night (CHOICE); weights clipped to [0, w_max]. Inhibitory plasticity proportional to each E -> E change: E(post) -> I by a = 1 x dw, I -> E(post) by b = 0.05 x dw (P3 Table 1, VERIFIED; applied to the random interneurons here, P3 uses one interneuron per assembly: a stated simplification).
- Order: night 1 to night 5, each night's 20 s of CA3 rest spikes in time order.

## (4) Gap filling at recall (PC, open loop, plasticity off, inhibition x 1)
- For every cue trial and place probe: the CA3 recalled set's spike counts (Item 68 A files) drive the cortex as spikes spread evenly over the 300 ms read window (CHOICE: the files keep counts, not times); the cortex runs 300 ms; a CA3 cell is "added" if the summed back-projected input from the cortex's spikes in that window reaches 15 mV, its own distance from rest to threshold (the neuron's own number, no free threshold).
- Scored exactly as Item 68 (a0/score68.py measures: gated vs filled recall, strict, added-core share, G2 filled with +1 count per added cell).

## Declared lines (owner's text)
1. Replay supply: >= 4 rest bins (100 ms, non-overlapping) re-firing >= 50% of the core, for bite and for danger, summed over the 5 nights, on >= 4 of 5 seeds.
2. Open-loop fill: gain over the gated recall >= +0.10 AND strict >= 0.88 on >= 4 of 5 seeds.
3. Guard: G2 with the fill <= 1.25 on 10 of 10 memory-seeds.
4. No runaway: no rest bin with more than 30% of CA3 active, and the cortex's mean rate in rest below 2x its mean rate during the recall reads.
5. Learning and tests bit-identical to wave 3 (every keep array and the result json except the new files).

## Predictions (owner's / reviewer's)
| # | Prediction | P |
|---|---|---|
| 1 | identity | 0.90 |
| 2 | replay supply line | 0.40 |
| 3 | open-loop fill line | 0.25 |
| 4 | guard 10 of 10 | 0.70 |
| 5 | runaway on some seed | 0.35 |

## Order and stops (owner's)
- PC identity gate (flag off = wave 3) and a PC smoke test on one short run: rest produces bursts, no runaway, cortex weights move. Runaway or no bursts in the smoke: STOP and report; no cloud; no constant changed except as a new declared item.
- One cpx62 wave, 5 seeds, wave 3 flags + --save-replay --cortex-rest; tripwire only recruited < 0.40. Rest adds 5 x 20 s = 100 s simulated per job; projection check before launch from the PC smoke timing; if above 0.60 EUR, stop and report.

## Reading rule (owner's)
- Replay supply AND fill met -> report; closed loop is a new item. Supply met, fill not -> per-seed report; a free redesign may follow. Supply not met -> report where bursts failed; option 1 (two-feature gate) becomes the reviewer's recommendation. The guard stays as is.
