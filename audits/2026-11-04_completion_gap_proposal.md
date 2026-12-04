# Closing the CA3 completion gap: literature and proposal (2026-11-04), proposal only, no runs, no model change

Literature: `audits/2026-11-04_ca3_recurrent_literature.md` (research agent; full texts of Guzman 2016, Kowalski 2016, Makara and Magee 2013, Brandalise 2016, Ecker 2022, Raus Balind 2019, the Luboeinski dissertation). New facts F1318 to F1337 added to `facts/facts.csv` (1,337 rows). Pre-build: `a0/burst_prebuild.py` -> `results/burst_prebuild.json`.

## 1. What the literature says (tags as in the library)

| Item | Real CA3 | Model now | Source |
|---|---|---|---|
| Unitary CA3 to CA3 EPSP | 0.56 mV (22 C), 0.27 mV (34 C); failures 37 to 55%; Pr 0.37, about 3 release sites | 0.47 mV at start, 1.0 to 1.1 mV at W 0.55 to 0.6, at most 1.9 mV (Q6b cap) | Guzman 2016 (F0198, F0199, F1318, F1319) VERIFIED |
| Inputs needed to fire | 7.3 inputs, each a 50 Hz train (4.40 mV per train), in slice; 3.3 in vivo, which is the same arithmetic on the smaller in vivo gap (14.6 mV), assuming linear summation | 3 to 4 coincident own-core bursts at W 0.55 to 0.6 (pre-build below) | Guzman 2016 (F0120, F0201), Kowalski 2016 (F1323), DERIVED (F1321, F1326) |
| Rest-to-threshold gap | 14.6 mV in vivo | 15 mV | Kowalski 2016 (F1323) VERIFIED |
| Mean EPSP depolarisation in vivo | 1.3 mV time-averaged | 1.3 mV (CP2 core, asynchronous) | Kowalski 2016 (F1325) VERIFIED |
| Firing pattern | mostly bursts: 6.4 spikes at 4.9 ms ISI, about 3 to 6 Hz overall | single spikes: 1.36 spikes per active cell per 300 ms (hc-3: 2.6) | Kowalski 2016 (F1324) VERIFIED |
| Dendritic NMDA boost | 1.5 to 2 x, needs synchronous clustered input (1 to 2 ms) | none (point neuron) | Makara and Magee 2013, Brandalise 2016 (F1331 to F1334) VERIFIED |
| Short-term plasticity | about linear at physiological temperature | none | Ecker 2022 quoting Guzman fig. S5 (F1322) VERIFIED (text) |
| Completing spiking models | strong unitary drive relative to the gap (Luboeinski: 1.05 mV EPSP against a 10 mV gap), no NMDA or dendrites | | Luboeinski (F1335, F1336) |

**Reading:** the model's synapses after learning, its gap and its mean drive all sit in the real range. What real CA3 has and the model lacks is the timing: cells fire in bursts, and inputs arrive together. Real CA3 reaches threshold on 3 or so coincident bursts, not on the mean.

## 2. Pre-build check (model LIF, measured own-core W; no inhibition, no recruitment)

| Own-core W | Weight (mV) | Coincident 6-spike bursts needed for 15 mV (jitter 0 / 10 / 20 ms) |
|---|---|---|
| 0.55 (CP2 median) | 6.56 | 4 / 4 / 4 |
| 0.60 | 7.15 | 3 / 3 / 4 |
| 1.00 (cap) | 11.92 | 2 / 2 / 2 |

B response (spikes per B cell per 300 ms read; the CP2 rule needs 1.0), A cells at about 5 Hz mean as 0.8 bursts per s:

| W, own-core inputs from A (k) | Bursts, theta-locked (10 ms phase window, 8 Hz) | Bursts, not locked | Single spikes, any timing |
|---|---|---|---|
| 0.55, k 8 | 0.07 | 0.00 | about 0 (14 coincident inputs needed) |
| 0.60, k 8 | 0.55 | 0.007 | about 0 |
| 0.60, k 10 | 1.01 | 0.014 | about 0 |

- **Neither bursts alone nor synchrony alone closes the gap.** Unlocked bursts give about 0.01; locked single spikes cannot reach threshold.
- **Together they reach the CP2 line** for the larger cores (danger: 17 to 21 own-core inputs, so about 8 to 10 from half A), and stay below it for bite (about 13, so 6 or 7).
- Recruitment (B's own bursts feeding further core cells) would raise this, and inhibition would lower it. Neither is counted, so the real test has to measure it.

## 3. Proposal: two stages, stage 0 decides whether stage 1 is worth building

**Stage 0 (harness test, no model change; declare before running):**
- Repeat CP2's probe (place drive off, event off, day 5, world 1001, g66 against g1, seeds 115 to 118), but drive half A with theta-locked bursts instead of a steady rate.
- Each A cell bursts (6 spikes at 4.9 ms ISI, made by a short resting-level pulse, with the achieved spike count reported) in a random 10% of 8 Hz cycles (0.8 bursts per s, about 5 Hz mean), with burst onsets inside a 10 ms phase window.
- Same B measure and the same CP2 pass rule (rise of at least 1 spike per cell per read, at least 2 x silent, above g1 paired).
- **Upper-bound arm:** all of A bursting in every cycle.
- **Cost:** 8 jobs, one round, about 45 min, about 0.2 EUR after the clean-export preflight.
- **Prediction (mine):** g66 passes in at least 4 of 8, P 0.25 (danger likely, bite unlikely); the upper bound passes in at least 6 of 8, P 0.7.

**Stage 1 (model change, only if stage 0 passes; to be declared then):**
- **(a) CA3 pyramidal burst firing:** on a threshold crossing, the cell fires a burst (mean 6.4 spikes at 4.9 ms ISI; Kowalski 2016, F1324), for example a fixed after-depolarisation in the kernel.
- **(b) Theta modulation of EC place input at 8 Hz:** the source of locking, as in the PC1 theta arm.
- Both values are published; no synaptic weight leaves its range.
- **Expected effects (to be measured, not assumed):**
  - **Spikes per active cell:** rises from 1.36 toward the hc-3 2.6 (the sparse/strong mismatch improves).
  - **Mean rate:** would rise about 4 to 6 x unless the drive is rebalanced. So r_on and the T1 calibration must be redone, and T1 moves out of band until then.
  - **H1 to H6:** the rate bands need the same rebalance. Silent and ceiling checks are likely unaffected.
  - **Runaway risk rises:** each recurrent event carries about 4.6 x the drive of a single spike. With the Q6b-potentiated cores that is a positive-feedback path. Gate on P7 and the peak 1-s rule; expect CA3i feedback to matter.
- **Cost:** a kernel change (new version hash), check-gen, 800-cell checks, an r_on recalibration and a 4-seed wave: several PC hours and about 0.5 to 1 EUR.

## 4. What it changes for the game characters

If stage 1 works, an NPC would complete a memory from part of a place (some landmarks gone or changed), as intact animals do. The cost is a CA3 that fires in bursts, which is closer to real CA3 and should leave the per-brain budget unchanged (same cells and synapses).
