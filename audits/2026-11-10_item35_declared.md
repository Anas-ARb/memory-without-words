# Item 35 declared: the first CA1 test: does CA1 carry CA3's completion?

Declared 2026-11-10 19:05, before launch. Approved in OWNER_QUEUE (review of 33b: "after the note, declare Item 35 = the first CA1 test ... and run it"). Design: audits/ca1_design_note.md, section 4. One cpx62, 12-job rule, cap 2 EUR.

## Build (Python only, no kernel change)
- **a0/ca1rec.py:** a read-only recorder, off unless the environment variable NEURA_CA1REC is set. a0/d45.py attaches it after cue30 and chains cue30's HOOK, so keep's hook still runs. Output: `<tag>_ca1rec.json`. Per cue30 probe at drive 0.75 it stores:
  - the CA1 counts (400 cells) and the no-cue CA1 baseline;
  - once per test memory, a probe with the whole core cued (the full-cue CA1 reference);
  - with NEURA_CA1REC=lesion, the f = 0.5 rep 0 cue and a no-cue baseline, each with every CA3 -> CA1 weight at 0 for the probe only, then restored.
- **Bit identity, checked on the PC:** a 1% run with NEURA_CA1REC=lesion against one without has every other output identical (a0.bitid_cmp, 33 of 33). At 1% the cores are below 4 cells, so cue30 has no probes there.
- **Content check:** a full-scale 1-day run on the PC (seed 119) checks that the recorder fills, before launch.

## Jobs (NEURA_CA1REC=lesion on all; 11 jobs, one round)
- **L1** (`--dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0`, cue30, the usual flags):
  - world 1001 seeds 119, 125, 126, 127, 128;
  - world 1170 seeds 116, 117, 119, 120.
- **g1 for L1** (`--cf g1 --ref-arm g66d50`): world 1001 seed 119 and world 1170 seed 116.

## Time and cost
- **Slow:** 108 min (one round) + 25 min overhead = 133 min = 2.22 h x 0.2452 EUR/h = **about 0.54 EUR**.
- **Fast:** 52 + 25 = 77 min, about 0.31 EUR.
- Cap 2 EUR, limit 270 min.

## Score (scratchpad score35.py, per memory-seed: 9 seeds x 2 memories = 18 pairs)
- **r_own:** corr(CA1 at the 50% cue minus baseline, CA1 at the full cue minus baseline), mean over 2 reps.
- **r_other:** the same against the other memory's full-cue CA1 pattern.
- **r_lesion:** with CA3 -> CA1 cut during the probe, each response minus its own baseline.

## Lines
- **Line 4 (recall from CA3 output):**
  - mean r_own on L1 above g1's r_own by > 2 SE (the SE taken from the L1 pairs);
  - and r_lesion <= 0.5 x r_own (mean).
- **Line 3 (specificity):** r_own > r_other on >= 16 of 18 pairs.
- **Line 6 (second world):** line 4 holds on the 8 world-1170 pairs alone.
- **Line 2 (stability):** CA1 and CA1i day 5 / day 2 <= 1.25, from the run's daily rates.

## Predictions (from the design note)

| Prediction | P |
|---|---|
| Flag off bit-identical and flag on leaves all other outputs identical | 0.85 (1% check passed already; full scale is not checked) |
| CA1 r_own on L1 above g1 by at least 2 SE | 0.70 |
| Cutting CA3 -> CA1 lowers r_own by at least half | 0.75 |
| r_own > r_other on at least 16 of 18 pairs | 0.55 |
| Line 4 holds on world 1170 | 0.55 |

## Content check result (2026-11-10 18:40, PC, full scale, 1 day, seed 119): NOT LAUNCHED
- **Result:** the recorder fills, with 0 tracebacks, but **every CA1 count in the cue probes is 0**: the 50% cue, the full-core cue, both baselines and the lesion probe. CA3 recruits 0.47 to 0.67 of the cued core in the same probes.
- **CA1 is not dead elsewhere:** it fires in lived days (0.38 Hz, max 1-s rate 0.99) and in the guard_place probes, where place input is on (38 to 55 CA1 spikes per probe over 400 cells).
- **Reading:** in the BS0/cue30 probe the place input is off and EC is at background. There, CA3's completed pattern alone does not drive CA1 above threshold (320,326 CA3 -> CA1 synapses, about 800 per CA1 cell, S10c weight). In this model CA1 needs its entorhinal input. This agrees with the facts: CA1 fields persist without CA3 input (F0789 to F0796, Brun 2002); plateau initiation needs well-timed EC plus CA3 input (F1127).
- **Consequence:** the declared test would return r = NaN everywhere. **Item 35 is not launched (0 EUR spent).**
- **Proposal for the review, Item 35 revised: a place-gated CA1 probe.** The same cue, delivered while EC carries the place input:
  - (a) at the memory's own place, EC alone and EC plus the 50% CA3 cue;
  - (b) at a wrong place, EC plus the same cue;
  - (c) the lesion (CA3 -> CA1 cut) under (a).
  - What it measures: does the CA3 recall add a memory-specific CA1 pattern on top of the EC place response (a match, own place), and what happens on a mismatch (wrong place)? This is the comparator form in the design note. It needs a probe with place input on, a small Python harness addition; the cost is the same as declared (about 0.3 to 0.55 EUR).

## Item 35b declared (2026-11-10 18:45, before launch; approved in OWNER_QUEUE, review of the Item 35 finding)
- **Build:** a0/ca1rec.py now runs place-gated probes. The probe is BS0's, with the EC place input set to r.R[place] during the probe; everything is restored after.
- **Probes, per test memory, at drive 0.75**, using cue30's f = 0.5 rep 0 cue A and the memory's core:
  - **a0:** own place P, no cue;
  - **a1:** P plus A;
  - **a2:** P plus the whole core;
  - **b0 and b:** a wrong place Q (the first place after P that is neither test memory's place), without and with A;
  - **c0 and c:** P without and with A, with every CA3 -> CA1 weight at 0 for the probe only.
- **Jobs, runs and cost:** as declared above, 11 jobs in one round, with the same env flag. Slow 133 min / 0.54 EUR; fast 77 min / 0.31 EUR; cap 2.
- **Checks before launch, on the PC:**
  - 1% bit identity, flag on against flag off;
  - a full-scale 1-day content check with CA1 non-zero under (a). If CA1 is still near zero there: stop, report, and spend no more EUR.
- **Scores (scratchpad score35.py, per memory-seed, 18 pairs):**
  - r_own = corr(a1 - a0, a2 - a0);
  - r_other: the same against the other memory's (a2 - a0);
  - r_lesion = corr(c - c0, a2 - a0);
  - mismatch: total CA1 spikes (b - b0) against (a1 - a0), and r_mis = corr(b - b0, a2 - a0). [MODEL-ASSUMPTION; measurement only, no comparator claim]
  - Each is shown next to the CA3 recall of the same probe.
- **Pass (line 4):** mean r_own on L1 above g1 by > 2 SE, AND mean r_lesion <= 0.5 x mean r_own, AND r_own > r_other on >= 16 of 18 pairs. Line 2: CA1 and CA1i day 5 / day 2 reported. Line 6: line 4 on the 8 world-1170 pairs.

| Prediction (35b) | P |
|---|---|
| Flag off bit-identical (1%) and CA1 non-zero under (a) at full scale | 0.80 |
| Mean r_own on L1 above g1 by > 2 SE | 0.60 |
| Cutting CA3 -> CA1 gives r_lesion <= 0.5 x r_own | 0.70 |
| r_own > r_other on >= 16 of 18 pairs | 0.50 |
| The cue at a wrong place adds fewer CA1 spikes than at the own place (mean b - b0 < a1 - a0) | 0.55 |
| Line 4 passes (all three parts) | 0.35 |
- **Checks before launch (2026-11-10 19:10): PASS.**
  - 1% flag on against off: bit-identical, 33 of 33.
  - Full-scale 1-day content check (seed 119): 0 tracebacks; CA1 non-zero under (a), with 33 to 69 spikes per probe.
  - Day-1 single-seed values (not part of the result):
    - bite: r_own 0.51, r_other 0.01, r_lesion 0.13;
    - danger: r_own 0.66, r_other 0.02, r_lesion -0.04.
