# Item 60 report: inventory of saved logs. STOPPED at step 1 (missing logs: per-cell firing at the wrong places)

Written 2026-11-18 23:5x PC clock. Item 60 (reviewer 18 Nov 23:50): PC only, 0 EUR, saved logs only, no new run. Stop line: "missing logs ... stop and report; do NOT rerun anything". Nothing was analysed beyond the inventory, nothing was rerun, no threshold was chosen after seeing results.
Cost: 0 EUR. **TODAY (18 Nov): 0.84 EUR. CUMULATIVE: about 18.03 EUR (unchanged).**

## What was checked
The five arms on w1170 s117 that Item 60 names: L1 (45c), se (47c), sd50 (47d), ii6.25 (48), se + hb (58). The same writer (a0/keep.py, a0/pc1.py) produced the other seeds, so the answer holds for them too.

| Item 60 needs | Saved? | Where |
|---|---|---|
| per-cell spike counts per window (wake visits) | YES | keep.npz `visit_counts` (49 visits x 8000 CA3 cells); visit place and day in keep.json `visits` |
| per-cell counts at each WRONG place Q in the off-place probe (the G2 probe, pc1 f = 0) | **NO** | pc1 saves only the core MEAN rate per Q (`core_Q`, a0/pc1.py line 151); per-cell counts are saved only with `--cellrec`, which is off in every arm |
| day-5 weight snapshots (set 3) | YES | keep.npz `s3_pre`, `s3_post`, `w_s3`, `w_start` |
| cue and core membership in recall trials | YES | keep.npz `c{i}_A` (cued cells), `c{i}_B` (rest), `c{i}_core`, `c{i}_y` (counts), `c{i}_base` (baseline); 48 trials per run |
| seed membership (core cells with a field at Q) | YES, derivable | from `visit_counts` and the visit places (as a0/g2_cause49.py does) |
| DG-gate drive at encoding | PARTLY | keep.npz `visit_counts_dg` (49 visits x 1600 granule cells) and the mossy wiring `mf_pre`, `mf_post`; per-synapse mossy weights are not saved |
| spike times or lags (step 3d) | NO | counts only |
| cue fractions in saved recall trials | YES: 0.3, 0.5, 0.7 | cue trials (48 per run); pc1 has f = 0.0, 0.5, 0.75 at group level |

## What this means for each step
- Step 2 Curve A (recall trials, several cue fractions): POSSIBLE from saved files (0.3, 0.5, 0.7; so the Item 46 fallback is not needed).
- Step 2 Curve B (fraction of non-seed core cells above the L1 in-place 95th percentile at each wrong place Q): NOT POSSIBLE; needs per-cell counts at each Q in the off-place probe. Not saved.
- Step 3 (a) split of the excess at Q into seed cells and the rest of the core: NOT POSSIBLE (same reason). (b) cell-level bridge test (cell r x place Q): NOT POSSIBLE (same reason). (c) static drive from day-5 weights: POSSIBLE. (d) spike lags: NOT POSSIBLE. (e) other arms: same gaps.
- Step 4 priming pre-check (missed cells in the L1 reference that the DG gate drove at encoding): POSSIBLE from the cue trials (missed = B cells not recruited) and `visit_counts_dg` with the mossy wiring (drive as granule spikes over mossy contacts, unweighted).
- Without Curve B and step 3 (a, b), none of the declared lines SHARED CURVE, GAP or BRIDGE can be scored. Only PRIME closed could be.

## Options for the reviewer (none started)
1. Score only what the saved logs allow, 0 EUR, under 1 hour: Curve A per arm (no shared-curve test), step 3c, and step 4 (PRIME closed line). This leaves the main question (one curve or two) open.
2. A declared substitute for Curve B from saved wake visits: per-cell counts at visits to non-memory places (`visit_counts`). This is a different measure from the G2 probe (natural visits with ongoing learning, not the f = 0 probe after day 5), so it would need its own declared lines before use. 0 EUR.
3. The real data: save per-cell core counts at every Q in the pc1 f = 0 probe (a save-only change next to the existing `--cellrec`, flag off bit-identical), then rerun the needed arms. That is new runs and a code change, so not under Item 60. PC cost 0 EUR, about 70 to 90 min per job; 5 arms on w1170 s117 at 3 PC jobs at a time is 2 rounds, about 3 h of PC time.

## Predictions
Item 60's predictions (shared curve 0.60; gap 0.40; bridge confirmed 0.50; bridge general 0.30; bite reversal by seed count 0.30; prime closed 0.50) cannot be scored; none is scored.
