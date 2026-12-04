# Item 68g design note v2 for the owner: a taught cortex (cells and synapses that learn during rest replay). No code, no run; the owner decides

Written 2026-11-20 10:27 PC clock. Extends Item 68f. Parameter sources: P1 Liao et al. 2024 Nat Neurosci (PMC11583836), P2 "Selective inhibition in CA3" (bioRxiv 2024.08.16.608240), P3 bioRxiv 10.64898/2025.12.09.693276 (sleep disinhibition), P4 arXiv 2604.20679. **READ** = read in the paper's full text by a research agent on 20 Nov (relayed through a page reader; to be copied into the fact library with section ids before any declaration). **TO VERIFY** = not readable (tables or equations shown as images, supplements) or not in the paper: must be checked before use. **CHOICE** = a design value with no source, fixed before any run.

## Why Item 68's layer was not "taught"
One unit per CA3 cell, a fixed 0.5 threshold and a co-activity count: a coded rule. v2 replaces it with cells that have their own plastic synapses, so the same rules learn whatever memory each brain stores.

## (a) The cortex module (cells and synapses)
- Cells: 2,000 excitatory + 500 inhibitory (4:1, CHOICE), the same neuron model as our CA3. CA3 itself has 8,000 excitatory cells, the same size as P1's network (8,000 pyramidal, 150 interneurons, READ).
- CA3 -> cortex: sparse random, p = 0.05 (each cortex cell samples about 400 CA3 cells; CHOICE), weights start small and are learned. Not one unit per CA3 cell.
- Cortex recurrence: E-E p = 0.1, E-I 0.1, I-E 0.25, I-I 0.25 (P1's probabilities, READ). E-E weights start near zero (P3, READ).
- Cortex -> CA3 back-projection (for the later closed loop): sparse random p = 0.05 (CHOICE), learned the same way, delivered as input current only.
- Plasticity (every rule a published form, one set of constants for every brain):
  - E-E (CA3 -> cortex and cortex -> cortex): symmetric STDP, dw = A exp(-|dt| / tau) (P1 Eq 7, form READ; A and tau not stated in P1). Constants from P2: A = 0.2 nS, tau = 62.5 ms, w in [0, 3 nS] (READ, but cited there to Mishra 2016 and assigned to E-E by inference: TO VERIFY). Alternative: triplet STDP (P3, form READ; its constants are an image: TO VERIFY).
  - Runaway guard on E-E: BCM sliding threshold, dw = eta r_i r_j (r_j - theta_j), theta_j tracks the mean of r_j squared (P4 Eq 2, form READ; eta and the time constant not stated: TO VERIFY).
  - I -> E: symmetric Hebbian inhibitory plasticity, so competing assemblies are suppressed during replay (P1 Eq 8, form READ; time window about 3 ms READ; learning rate and target rate not stated: TO VERIFY). P1 reports inhibition onto cue cells 38.9% higher than onto place cells after learning, in its biophysical model (READ).
  - State gating: cortex plasticity ON only in rest (low acetylcholine), OFF during waking encoding and all tests. Note: P4 gates the other way (Hebbian in high ACh, anti-Hebbian in low ACh, READ); this design follows P3 (cortex potentiation during sleep replay, READ). The choice is stated, not hidden.

## (b) Replay from weaker inhibition in a rest state of the existing CA3
- Each night (rest after each learning day): EC and DG drive off; CA3 inhibition onto pyramidal cells scaled down (P3 lowers inhibition through a sigmoid of extracellular potassium, 3.5 -> 3.0 mM, READ; its minimum scale l_f not stated: TO VERIFY, so the factor is a CHOICE fixed before any run); random 0.1 Hz Poisson input to excitatory cells (P1, READ). Replay then starts by itself and samples the learned set-3 weights (P1, READ). Partial replays outnumber full ones (P3, READ).
- Rest length: 20 s per night (P1 used 10 s of spiking rest, READ) x 5 nights.
- Why >= 4 replays per memory: not guaranteed. The large, salient cores (bite 228, danger 309 cells) have the strongest learned recurrence, so they should ignite most often; neutral memories may get none. The replay count is therefore the first test line, not an assumption.
- Step 1 runs rest on a copy of the circuit state, with CA3 plasticity off, and restores it: learning and every existing test stay bit-identical to wave 3. Only the cortex learns.

## (c) Gap filling at recall, from the cortex's own weights
- At a recall, the CA3 recalled set drives the cortex through the learned CA3 -> cortex weights; the cortex's learned recurrence completes its assembly; I -> E plasticity keeps competing assemblies down. The filled cells are read out through the learned cortex -> CA3 projection.
- Step 1: open loop (count which CA3 cells the cortex drives above threshold; score as Item 68). Step 2 (later item): closed loop, the back-projection enters CA3 as input current only, never forced spikes.

## (d) The owner's five questions
1. Region: neocortex-like store taught by CA3 rest replay (CA3 sharp-wave origin, F0959; burst > 10% of CA3 in 100 ms to drive CA1, F0593). 2. Separate module (cortex cells and synapses) plus a rest state of CA3. 3. If missing: today's circuit, no consolidation, no fill. 4. Not 100%: memories replayed more are taught more; weak and neutral ones less. 5. Learning only: no replay list, no memory labels, no fill rule; the same rules and constants for every brain.

## (e) Learned vs fixed (so it works for any brain)
- Fixed (one set for all brains): cell counts, connection probabilities, rule forms and constants, rest-state factors, rest length.
- Learned (per brain, from its own activity): every CA3 -> cortex, cortex -> cortex, cortex I -> E and cortex -> CA3 weight. Nothing names a memory, a place or a cell.

## (f) Test lines, cost, predictions, risks
- Lines (declared before any run): (1) replay supply: >= 4 replays re-firing >= 50% of the core for bite and danger on >= 4 of 5 seeds; (2) open-loop fill: gain over the gated recall >= +0.10 AND strict >= 0.88 on >= 4 of 5; (3) guard: G2 with the fill <= 1.25 on 10 of 10; (4) no runaway: no CA3 burst above 30%, cortex rate below 2x its waking rate; (5) learning and tests bit-identical to wave 3 (state restored).
- Cost: building and PC smoke tests free. Step 1, one cpx62 wave: last waves 1.10 to 1.57 h; the cortex adds 2,500 cells (about +25% to +35% simulation time) and 100 s of rest: about 1.6 to 2.3 h x 0.2452 = **0.39 to 0.56 EUR** (needs an owner cap; Item 68 has 0.33 left). Step 2 (closed loop): a second wave of about the same.
- Predictions (mine): identity 0.90; replay supply 0.40; open-loop fill line 0.25; guard 0.70; runaway on some seed 0.35.
- Risks: STDP runaway in the cortex (BCM and I -> E plasticity are the counter; untested here); all memories merging into one cortical assembly; the two large cores taking every replay; many constants TO VERIFY (the papers' tables are images); and the project's closed inhibition levers (Items 40s to 50s, under G2): this design lowers inhibition only in rest on a copy, never during the guard tests, so it does not reopen them.
