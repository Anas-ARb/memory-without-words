# Item 64 (OWNER DECISION 19 Nov 07:46; model change approved for this item only; cloud runs, hard cap 1.00 EUR): recall-mode switch (oracle state). Declared before any code or run

Written 2026-11-19 07:5x PC clock. Source of the idea: carbachol 100 uM cuts the CA3 recurrent (radiatum) EPSP by 89.1 +- 3.0% vs 40.1 +- 4.1% for entorhinal input (Hasselmo and Schnell 1994 line, via the reviewer's literature note 19 Nov); Hasselmo, Bodelon and Wyble 2002 (state-dependent gating of recurrent excitation).

## The piece
- Flag `--rmode G` (file tag `_rmG`), off by default; off = today's circuit, bit-identical to L1.
- Where: ONLY the recurrent CA3 E-to-E synapses (set 3, plastic code 3; the indices `r.q6b["s3"]`). Not CA3 -> CA3i, not CA3i -> CA3, not DG -> CA3, not the cue drive, not EC input.
- How: the set-3 weights are multiplied by G for the duration of a recall-state probe and restored exactly afterwards (Python side, as a0/cue30.py already does for the CA3 -> CA3i drive; no kernel change). Learning, homeostasis and every other probe are untouched.
- When (the recall state, an ORACLE): (i) every cue30 cue trial (the recall measure: recruited, strict) and its matching no-cue baseline read (so "recruited" compares state-on with state-on), at all four CA3i drives; (ii) one extra pc1 f = 0 place probe at every place with the state ON and no cue (for G2 b). The state is switched by the test harness, not by anything the character detects. **This is an upper bound on what a real switch can do; a real character-side trigger ("this is a recall") is a separate, later question.**
- G values: wave 1 A = 1.5; wave 2 B = 2.0 only if wave 1 shows a recall gain and the cap allows. [MODEL-ASSUMPTION: the sizes. The literature ratio (1 - 0.401) / (1 - 0.891) = 5.5 is the recurrent-vs-external suppression ratio under carbachol at encoding, measured in slices; our low state is the calibrated circuit, not a suppressed one, so a modest first step is used. No source gives a retrieval gain to copy.]

## Measures (5 seeds: w1170 s117, w1170 s119, w1001 s128, w1001 s127, w1170 s120; bite and danger)
- Recall: recruited and strict exactly as k44 (cue30 rows at f = 0.5, drive 0.75), in the recall state. Reference: the saved L1 run of the same seed (45c/47a, score47c RUNS).
- G2 (a), low state: the ordinary G2 from the ordinary pc1 f = 0 probe (vs the old IL). Identical to L1 by construction; checked.
- G2 (b), recall state forced ON at wrong places with NO cue: median over the wrong places of the core mean in the state-on f = 0 probe, divided by the old IL's ordinary median (the IL has no state). Reported as numbers; NO pass line (owner reads it). Never quote (a) alone as a pass.

## Lines (fixed now)
- R: recruited (recall state) >= L1 recruited + 0.05 on >= 4 of 5 seeds, AND strict >= 0.88 on those seeds.
- Tripwire: recruited < 0.40 on the first finished job -> stop the wave.
- G2 (a): bite and danger <= 1.25 on 10 of 10 memory-seeds (by construction; any difference from the saved L1 G2 is a fault and stops scoring).
- G2 (b): reported per seed and memory, no line.

## Identity gate
- PC (light, one job at a time; the owner is using the PC): 1% flag-off vs the 47b cpx62 1% L1 reference (a0.bitid_cmp, as every launch); 1% flag-on clean (at 1% the cores are under 4 cells, so cue30 has no rows; the gate there is only "runs clean").
- Server: the same 1% identity check first, from the clean export; any difference stops the wave.
- Full size: the arrays other than the cue-trial arrays (`c{i}_y`, `c{i}_base`) and the new state-on probe must equal the saved L1 run; G2 (a) must equal the saved L1 G2.

## Money (hard cap 1.00 EUR for the item)
- Wave 1: 5 jobs on one cpx62 (neura-1, 0.2452 EUR/h). L1 jobs take about 70 to 80 min on the cloud plus about 5% for the extra probes; with boot, 1% gate and fetch about 1.6 h x 0.2452 = about 0.39 EUR. Job cap 0.60 EUR.
- Wave 2 (G = 2.0) only if wave 1 meets R or shows a recall gain, with its cap = 1.00 - wave 1's actual cost. Server deleted after each wave; Hetzner list checked empty; TODAY and CUMULATIVE reported.

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | recall gain >= 0.05 on >= 4 of 5 seeds (wave 1, G = 1.5) | 0.55 |
| 2 | G2 (b) danger still <= 1.25 (wave 1, median over seeds) | 0.15 |
