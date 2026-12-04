# Item 68 Phase A (owner 20 Nov 08:47: option 3 first; cloud, Phase A up to 0.35 EUR, item cap 0.60): save the recall-time (replay-like) activity. Declared before any code or run

Written 2026-11-20 08:50 PC clock. Phase B (offline cortex-like layer + salience) gets its own declaration before any of its numbers.

## Brain-way lines (owner rule, for the item)
1. Region: a cortex-like associative store (neocortex) that learns from hippocampal replay-like activity; salience from an amygdala-like tag (the per-group salience gain the model already uses at encoding, a0/cf.py: bite 6.6, danger 5.0, meal and sale 2.0, sleep and talk 1).
2. Separate module with its own weights (Phase B, offline).
3. If missing: the hippocampus alone (L1 / the gated design).
4. Not 100%: salient memories are expected to be kept better.
5. Connections and learning only (Hebbian on replay), no scripted fill rule, no labels.

## Run
- The wave 3 configuration (L1 + `--rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25`) plus a new flag `--save-replay` (off by default; needs `--rgate`). File tag `_srp`. Seeds s117, s119, s120 (w1170), s128, s127 (w1001); same L1 references.
- No learning change; all saving happens in the day-5 harness after learning.

## What is saved (a separate file `<tag>_keep_replay.npz` plus `<tag>_keep_replay.json`; the existing files are unchanged)
- The model has no separate rest-replay phase; the replay-like activity saved is the CA3 recall-time activity of the harness probes:
  - the 48 cue trials (bite@4, danger@1): stage-1 CA3 counts (low state) and, where the gate fired, stage-2 CA3 counts (state on);
  - the 24 wrong-place probes (no cue): stage-1 CA3 counts and stage-2 counts where the gate fired;
  - the no-cue CA3 baselines per drive, low state and state on.
- Recalled cell ids are derivable exactly from these (count > baseline, plus the cue; the same rule as the monitor); the cue, rest-of-core and core ids of the 48 trials are already in the keep file (c{i}_A, c{i}_B, c{i}_core); reference cores of every (group, place) are already in the keep json ("ref").
- Per-cell salience proxy: derivable from "ref" and the run's salience gains (saved in the replay json): a cell's proxy = the largest gain among the groups whose reference core contains it (no new learning).
- **Neutral memories for the salience test (an interpretation, stated now):** the cue trials only test bite and danger, both high-salience; there is no neutral memory to compare with. So after the existing probes (history frozen, as at wrong places), the same 24 cue trials (f x rep x drive) are also run for two neutral (gain 1) memories, chosen by a fixed rule from the run's own reference cores: sleep at its place with the largest core, and the talk group / place with the largest core (ties to the lowest index; skipped and reported if under 4 cells). Their gate decision uses the frozen two-feature history (F4 percentile and F1 ceiling from the last 40 cue readouts); stage 1 and, where it fires, stage 2 are saved. These probes run after everything else, so nothing already recorded changes. The reviewer may rule otherwise.

## Identity gate
- PC 1% job with `--save-replay`: runs clean, files written. Full size: every array in the keep file and every field of the run json other than the new replay block equals wave 3 (Item 67e) per seed; the run with `--save-replay` off is the wave 3 code path. Arrays recorded at stage 1 equal L1's cue-trial counts where the gate did not fire.

## Cost
- One cpx62 wave, 5 jobs: about 1.15 h x 0.2452 = about 0.29 EUR on a normal host (wave 3's host was 1.38x slower: about 1.6 h = 0.39 EUR). Wave cap 0.35 EUR; if the projection passes the cap I take over the launcher up to the item cap (0.60) so no data is lost, and report it. Tripwire: only recruited < 0.40. Server deleted after; Hetzner list checked.

## Predictions (Phase A)
| # | Prediction | P |
|---|---|---|
| 1 | Phase A identity passes | 0.90 |
