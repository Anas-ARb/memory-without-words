# Item 68 Phase B (offline, 0 EUR, PC light, on the Phase A replay files): a cortex-like gap filler trained on replay-like activity, and the salience test. Declared before any Phase A file is read

Written 2026-11-20 09:09 PC clock (Phase A running on neura-1; no Phase A number seen).

## Brain-way lines
1. Region: a neocortex-like associative store fed by hippocampal (CA3) output; salience = the amygdala-like encoding tag already in the model (per-group gain).
2. Separate module, own weights (offline here).
3. If missing: hippocampus alone = the gated recall (Item 67e design).
4. Not 100%; salient memories expected to be kept better.
5. Learning only: a Hebbian co-activity rule on replay events; no labels, no scripted fill rule.

## The layer (fixed now; no other value)
- One cortical unit per CA3 cell (identity projection, MODEL-ASSUMPTION: a minimal stand-in for the hippocampus-to-cortex projection).
- Replay event = the recalled set of one saved recall-time probe: CA3 cells whose final count (stage 2 where the gate fired, else stage 1) exceeds the matching no-cue baseline (state on where it fired, else low state; drive of the probe; place probes use drive 1.0), plus the cue cells. Events of a seed: the 48 bite/danger cue trials, the neutral cue trials, the 24 place probes.
- Learning (presynaptically normalised Hebbian co-activity): C_ij = n_ij / n_i over the training events (n_i = events with i active, n_ij = events with i and j active; C_ij = 0 if n_i = 0).
- Filling: from an input set S (the probe's own recalled set, the hippocampal output), cortical drive h_j = mean over i in S of C_ij; every j not in S with h_j >= 0.5 is added (j was co-active with the S cells in at least half of their replays). Threshold 0.5 fixed now.
- Held out: for a cue trial, training excludes every event with the same memory, cue fraction and repeat (the same cue; all 4 drives). For a place probe, training excludes that probe.

## Measures (per seed; bite@4 and danger@1 cue trials, all 48)
- Gated recall = share of B (core minus cue) in the gated recalled set (the official recall measure). Filled recall = share of B in the gated set plus the added cells. Strict as k44 on the filled set (inside = core cells active or cued; false = active non-core cells). Per seed: mean over each memory's 24 trials, then over the two memories.
- Added-core share = added cells that are core cells / all added cells, pooled over the seed's 48 trials (0 added cells: reported, counted as not meeting).
- Guard with filling: at each wrong place Q of a memory (as Item 67), the core mean of (final count + 1 for every added cell) / the old IL's ordinary median (as score67 G2): G2 filled; line 1.25.

## Lines (owner's, interpretation stated)
- **GAP LINE (all three):** (1) filled recall >= gated recall + 0.05 AND filled strict >= 0.88 on >= 4 of 5 seeds; (2) added-core share >= 0.70 on >= 4 of 5 seeds; (3) G2 filled <= 1.25 on 10 of 10 memory-seeds.
- **SALIENCE (reported only unless met):** per seed, cortex gain (filled recall - gated recall) averaged over the high-salience memories (bite, danger) minus the same over the neutral memories saved in Phase A (sleep / talk, gain 1). Met if the mean over the 5 seeds is >= +0.05. Filled recall high vs neutral reported too. Seeds with no neutral memory saved: reported, excluded from the mean.

## Predictions (owner's / reviewer's) and scoring
| # | Prediction | P | Scored as |
|---|---|---|---|
| 1 | Phase A identity passes | 0.90 | Phase A report |
| 2 | gap filling meets its line on >= 4 of 5 | 0.30 | condition (1) |
| 3 | added cells >= 70% core | 0.45 | condition (2) |
| 4 | salience effect >= +0.05 | 0.35 | the salience mean |
| 5 | guard 10 of 10 holds with filling | 0.60 | condition (3) |

## Reading rule (owner's)
- GAP LINE met -> report to the reviewer; a closed-loop run is a new item.
- Not met -> option 1 applies: "two-feature gate adopted as working design, owner pre-approved 20 Nov"; no further paid item without the owner.
