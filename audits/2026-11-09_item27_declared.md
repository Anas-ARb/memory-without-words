# Item 27: checklist lines 7 to 9 on the label-free K6 arm, and the G2 references. Declared before looking (2026-11-09 17:15 PC clock)

Approved by the review assistant at 17:10 (OWNER_QUEUE.md). Arm C = the K6 no-oracle gate (DG cores 1.7, CA3i x 1.5, `--dg-gate hard:p5:g6`). Python only, flag off = identical, server allowed (up to 12 jobs, cap 2 EUR), rules unchanged. [MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells; a day-long engram priming trace; a winner-take-all over event groups in the visit window.]

## 27a (log-only, PC, 0 EUR): line 7 (add) and the checklist total

- **Method:** as Item 13 line 7 (`a0/add_split.py`), on the existing runs. Each test memory's core is split by the visit that first tagged each cell, and the existing per-cell cue30 counts (keep.npz y, base, B; f 0.5, x 0.75, all reps) are scored per split.
  - On the DG-core arms the plateau cells are the DG-chosen cells (grp["dg_cells"], global ids, minus the CA3 offset c0 checked as in `a0/dg_tag3`), not the D36a hits. New script `a0/add_split2.py`, log-only.
- **Line 7 (as Item 13):** later-visit cells recruited >= 0.5, and the gap (first-visit minus later-visit, mean over memories and reps) within 0.1.
- **Runs scored:** K6 (seeds 115 to 120), and for comparison K5 (115 to 120) and the oracle DG-core arm 23a (115 to 118). D50 (Item 13) gave a gap of 0.162 / 0.176, with older cells recalled less (visit 1 0.405, visit 4 0.745).
- **Checklist total for arm C at K6:** the 10 lines re-scored with one number and the computation shown.

| Prediction (27a) | P |
|---|---|
| K6: later-visit cells recruited >= 0.5 | 0.60 |
| K6: gap within 0.1 (line 7 passes) | 0.25 |
| K6: older (first-visit) cells recalled less than later ones, as in D50 | 0.75 |
| The DG-core oracle arm's gap is smaller than D50's (0.17) | 0.50 |

## 27b (one server wave): declared separately before launch, below.

## Result 27a (2026-11-09 17:25 PC clock; log-only, seconds, 0 EUR; a0/add_split2.py)

### Summary

- **Line 7 FAILS on the K6 arm.** Over seeds 115 to 120: first-visit cells recruited 0.681, later-visit cells 0.525 (IN, >= 0.5), gap 0.156 (line <= 0.1).
- **The direction is the reverse of D50.** On the DG-built cores the older cells are recalled MORE than the newer ones. D50 recalled visit-1 cells less (0.405 against 0.745). The DG drive re-selects the same cells on repeat visits (Item 19a overlap 0.42), so first-visit cells are reinforced on every later visit, while cells added later get fewer raises.
- **K5 PASSES line 7:** first 0.820, later 0.732, gap 0.089. This is the trade-off the review asked to show:
  - K5: line 7 PASS, line 5 FAIL (strict 0.880);
  - K6: line 5 PASS (strict 0.908), line 7 FAIL (gap 0.156).
  - No single K passes both.
- **The oracle DG-core arm (23a)** gives a gap of 0.114 (seeds 0.134 / 0.094 / 0.080 / 0.147; later-visit recruited 0.722). It is close to the line but fails narrowly. So the recency gap is mostly a property of the DG cores; the K6 gate widens it.
- **Per the review (27c), stopped before 27b.** Line 7 fails on the chosen arm.

### Table (f 0.5, x 0.75, mean over memories and reps)

| Arm | Seeds | First-visit recruited | Later-visit recruited | Gap | Line 7 |
|---|---|---|---|---|---|
| K6 (no oracle) | 115 to 120 | 0.681 | 0.525 | 0.156 | FAIL |
| per seed K6 | 115 / 116 / 117 / 118 / 119 / 120 | 0.755 / 0.628 / 0.626 / 0.819 / 0.603 / 0.653 | 0.606 / 0.497 / 0.516 / 0.623 / 0.487 / 0.420 | 0.149 / 0.131 / 0.110 / 0.196 / 0.117 / 0.233 | |
| K5 (no oracle) | 115 to 120 | 0.820 | 0.732 | 0.089 | PASS |
| oracle DG-core (23a) | 115 to 118 | 0.836 | 0.722 | 0.114 | FAIL (near) |
| D50 schedule cores (Item 13) | 115 to 122 | older less: visit 1 0.405, visit 4 0.745 | | 0.162 / 0.176 | FAIL |

### Checklist total for arm C at K6 (one number)

| # | Line | Arm C at K6 |
|---|---|---|
| 1 | Form: cores in band | PASS (same DG cores) |
| 2 | Stability | PASS on level (CA3 at most 1.06 x D50); G3 not computed |
| 3 | g1 quiet | PASS (4 of 4 at K6) |
| 4 | G1 and G2 8 of 8 | PASS on seeds 115 to 118 (8 of 8 each); 119 and 120 not computable |
| 5 | Recall strict | PASS (unseen 0.600 / 0.912; 6 seeds 0.609 / 0.908) |
| 6 | Adjusted plus G1 to G3 | provisional: adjusted 0.973, G1 and G2 IN, G3 not computed |
| 7 | Add | FAIL (gap 0.156) |
| 8 | Update on recall | NOT TESTED |
| 9 | Second world | NOT TESTED |
| 10 | Modelled source at the oracle's level | provisional: modelled source reaches the oracle's strict (0.908 vs 0.914), but the blocking accuracy was not measured online |

**Total: 5 of 10 firm (lines 1 to 5). 7 of 10 if the two provisional lines (6 and 10) count.** Line 7 fails; lines 8 and 9 are untested. Equal weights, PASS = 1.

### Brier (27a)

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| K6: later-visit cells recruited >= 0.5 | 0.60 | 1 (0.525) | 0.1600 |
| K6: gap within 0.1 (line 7 passes) | 0.25 | 0 (0.156) | 0.0625 |
| K6: older cells recalled less than later ones, as in D50 | 0.75 | 0 (reversed: older recalled more) | 0.5625 |
| DG-core oracle arm's gap smaller than D50's | 0.50 | 1 (0.114 vs 0.17) | 0.2500 |

Mean = 1.035 / 4 = 0.259.

### 27c: the next lever (stopped for the owner)

- **The open choice is K5 against K6** (do not pick silently):
  - K5 gives recall 0.779, strict 0.880, line 7 PASS (gap 0.089), G2 5 of 8.
  - K6 gives recall 0.609, strict 0.908, line 7 FAIL (gap 0.156), G2 8 of 8.
  - K5 misses line 5 by 0.02; K6 misses line 7 by 0.056.
- **Other levers (not started):**
  1. An intermediate threshold (a fractional K, or K6 on one memory class only). This is a new model knob that needs approval.
  2. A later-cell top-up: let later-visit cells' raises pass at K5 while first-visit cells need K6. This is a rule on visit rank, so it needs a label-free definition of "later" (for example, the engram trace age).
  3. Accept K5 and work on line 5 by another route.
- **27b is prepared but not started.** One finding for its design: the recall-update code (a0/rcu.py) gates its raises with the oracle core of the cued memory. On arm C, line 8 needs the label-free gate in the recall window too, which is new code behind a flag. I will declare it before any launch.

## 27b declared (2026-11-09 17:45 PC clock, before launch)

The reviewer decided at 17:35 and 17:15 under the owner's delegation: K6 is the reference arm and K5 stays on record. 27b runs on BOTH arms in one wave. Pick the conservative option on open decisions and keep going.

### Build (Python, behind a flag; no kernel change)

- **`a0/dgt.py`:** exposes `r._dgt_pre_ok(g, P)`, the label-free gate's pass mask over pre cells for a plateau of group g at place P. It is the DG tag, AND the group argmax when gK is set, AND the engram tag, as of the last plastic window.
- **`a0/rcu.py`:** in the recall window, a run with `--dg-gate` uses that mask instead of the oracle core of the cued memory. The out record gets `gate: dgt` and the mask sizes. Every run without `--dg-gate` keeps the oracle core path unchanged.
- **Flag-off check before launch:** 1% runs on the last commit against this change must give identical outputs.
  - K6 run, no recall: must be identical.
  - Oracle save at day 1, then resume with `--rcu P:bite`: must be identical.
- **Resume:** the checkpoint (a0/ckpt.py) saves closure cells, so the gate's tag tables (DG tag, group argmax, engram times) are saved and restored. The flag-off resume of seed 115 on each arm must be bit-identical to the uninterrupted save run (`a0.bitid_cmp`), as in line 8b.

### Jobs (one cpx62 wave, 11 at a time with the saves interleaved, as line 8b's memory: about 4 day-5 saves at once)

| Part | Arm | Seeds | Jobs |
|---|---|---|---|
| IL reference, world 1001 (`--cf g66`, as il_cloud arm a) | | 119, 120 | 2 |
| Line 8 phase 1: save at day 5 (`NEURA_SAVE_STATE=5`) | K6, K5 | 115 to 122 | 16 |
| Line 8 phase 2a: flag-off resume, bit-identity | K6, K5 | 115 | 2 |
| Line 8 phase 2: resumed recall, P (plateau at D36a's chance) and C (no plateau), bite and danger | K6, K5 | 115 to 122 | 64 (short, about 6 min each) |
| Line 9: world 1170 | K6, K5 | 115 to 122 | 16 |
| Line 9: g1 control, world 1170 (`--cf g1 --ref-arm g66d50`) | K6, K5 | 115 to 118 | 8 |

- Seeds are as line 8b (115 to 122) and line 9 (arm 115 to 122, g1 115 to 118).
- **G2 for line 8:** on seeds with an IL reference (115 to 120 after this wave). For line 9: on seeds 115 to 118, which have world-1170 IL references.
- **Time and cost:**
  - 42 full runs at 11 at a time = 4 rounds x about 55 min = 220 min;
  - 66 short resumed runs at 11 at a time = 6 rounds x about 6 min = 36 min;
  - plus 15 min boot, smokes and copy;
  - about 270 min = 4.5 h x 0.2452 = **about 1.10 EUR** (cap 2).
  - The review guessed 0.3 to 0.4; the real count of runs makes it 1.1. Today's total would be about 3.64 + 1.10 = 4.74 EUR.

### Lines (as Item 13 line 8 / 8b and line 9, per arm)

- **Line 8 (update on recall, arm P against control C):**
  - the recalled memory's recruited is not lower and its strict precision stays >= 0.9;
  - the other memories' cores are unchanged, G2 8 of 8 for the recalled memory;
  - the added raises are reported by source.
- **Line 9 (world 1170):** recruited >= 0.5 and strict >= 0.9 on both seed groups, g1 quiet, G1 and G2 8 of 8 on seeds 115 to 118.
- **IL 119, 120:** they make G2 computable for the K5 and K6 runs of Items 25 and 26 on those seeds, which are re-scored in the report.

### Predictions

| Prediction | P |
|---|---|
| Flag-off check identical (1% runs) and the flag-off resume bit-identical on both arms | 0.85 |
| Line 8 passes on K6 (P: recruited not lower, strict >= 0.9, G2 IN for the recalled memory) | 0.40 |
| Line 8 passes on K5 | 0.30 |
| Line 9 passes on K6 (world 1170) | 0.35 |
| Line 9 passes on K5 | 0.20 |
| With the new IL references, K6 G2 IN on seeds 119 and 120 (4 of 4) | 0.60 |
