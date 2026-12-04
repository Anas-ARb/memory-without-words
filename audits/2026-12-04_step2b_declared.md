# Step 2B declared (owner 4 Dec "go ahead"; reviewer: 2B first): CA3 spike-frequency adaptation in the rest copy. Does rest replay become bounded events that replay stored memories, instead of silence or runaway? Declared before any number

Written 2026-12-04 PC clock. Design audits/2026-12-04_step2b_design.md; research audits/research/2026-12-04_adaptation_selective_inhibition.md; earlier rest tests Items 69 to 69d (silence or runaway; reviewer 69c ruling: a 100% bin is runaway, not replay).

## Brain-way lines
1. Region: CA3 pyramidal cells, intrinsic spike-frequency adaptation (the afterhyperpolarisation family).
2. Separate module: a switch in the rest copy only (a0/rest69.py ADAPT_B, set by NEURA_ADAPT_B in a0/rest69_rung1.py); default 0 = code path unchanged; the lived days never use it.
3. If missing: rest as in Item 69 (silence or runaway).
4. Not 100%: adaptation only lowers excitability after firing; whether events stay bounded and which memories replay is measured.
5. Connections, not scripts: nothing scheduled; events start from the circuit's own activity and kicks/synaptic input (as in Item 69b) and must end by the circuit's own adaptation.

## Mechanism and constants (design note)
w per CA3 pyramidal cell, in mV of drive, applied as v_rest - w once per 1 ms chunk; decays with tau 84.9 ms (Ecker 2022 tau_w 84.93 ms); each spike adds b_a. b_ref = 14.1 mV (Ecker's 47.9 mV per spike over a 50.8 mV gap = 0.94 of the gap, times our 15 mV gap). MODEL-ASSUMPTION: the translation and the omitted voltage-coupling term. Ladder b_a = 0, 3.525, 7.05, 14.1 mV (0, 0.25, 0.5, 1.0 x b_ref).

## Run (one cpx62, fast noise throughout: owner 4 Dec; no mixing)
1. Pre-launch gate (clean export, 1%): flag-off L1 bit-identical to 47b (world_dir only); 1% fast-noise working-design smoke with --save-replay clean.
2. States: the working-design jobs (L1 + two-feature gate, --save-replay, --noise zig) for w1170 s117 and s119 with NEURA_SAVE_STATE=5 (as Item 69r).
3. Rest rungs: as soon as a seed's day-5 state is complete, a0/rest69_rung1.py on it at each b_a (8 runs), Item 69d settings except short-term depression off: NEURA_BAND_LO=0.10, NEURA_ABORT_FULL=1, NEURA_STEP=0.9,1.11,0.25, NEURA_MAX_STEPS=60, NEURA_REST_STD unset. Each run: variants A (kicks) and B (synaptic input); calibration to the band, then 5 blocks of 20 s. A rung starts only when the server has at least 6 GB free.
4. Scorer a0/score_step2b.py (written before the data) on the server.

## Lines (per seed s in {117, 119}, b_a, variant v; R = blocks that end in a 100% bin, of 5; Nb = bins in (10%, 30%]; rep_b = replay bins of a memory counted only in bounded bins, core >= 50% active)
- **B0 control:** at b_a = 0, for at least one variant, R >= 4 on both seeds (the old runaway is reproduced). If not, the test cannot show an improvement and is reported as uninformative.
- **B1 bounded:** some (b_a > 0, v) reaches the band and has R <= 1 on both seeds.
- **B2 events:** for that (b_a, v), Nb >= 5 on each seed.
- **B3 replay:** for that (b_a, v), rep_b >= 4 for bite and >= 4 for danger on each seed (the Item 69d count, now only in bounded bins).
- **"Supported"** = B1, B2 and B3 at the same (b_a, v). If several qualify, the smallest b_a is reported as the result.
- Reported, no line: runaway count against b_a; neutral ignitions; adaptation drive at block ends.

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | B0 holds (control runs away) | 0.80 |
| 2 | B1 holds | 0.40 |
| 3 | B1 and B2 hold | 0.30 |
| 4 | "supported" | 0.15 |
| 5 | In variant A, R falls (not rises) from b_a = 0 to b_a = 14.1 on both seeds | 0.55 |

## Time and cost
Gate about 6 min; fast-noise 5-day state builds about 25 to 30 min (Speed 2: whole fast-noise job about 29 min); 8 rest rungs in parallel about 15 to 25 min (Item 69d took 22 to 28 min per run on the PC with exact noise and short-term depression; fast noise is about 2x faster); fetch about 3 min. Total about 0.8 to 1.1 h x 0.2452 = 0.20 to 0.27 EUR. Cap **0.45 EUR**. Envelope (2.0, hard stop 1.80): 1.20 used + at most 0.45 = 1.65.
