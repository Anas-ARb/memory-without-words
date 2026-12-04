# Item 42a: E3 event-drive grid on the untrained circuit (PC, log-only, 0 EUR). Declared before running

Written 2026-11-11 12:24 (PC clock), before any grid point was simulated. Smoke at 12:25 (2 visits, 1 EA group, point R, results/dg42/smoke, not scored): build 4.3 s, 55 s wall, so about 8.5 s wall per 6 s probe and about 12.6 min per run (89 probes); the estimate below stands. Approved in OWNER_QUEUE ("ITEM 42 APPROVED (two parts, no stop)").

## What is varied (one construction parameter)
- `w_ev_dg`, the event cell to granule cell weight of the E3 path (`--dg-e3`: 1 of 9 groups per granule cell, p 0.2, no event-to-DGI path).
- Drive per chosen group = 1,000 cells x p 0.2 x 2.5 Hz x w.

| Point | w_ev_dg | Drive per chosen group | Against the place drive (1,920) |
|---|---|---|---|
| R (reference, as shipped) | 4.5 | 2,250 | 1.17 x |
| P1 | 3.84 | 1,920 | 1.00 x |
| P2 | 3.0 | 1,500 | 0.78 x |
| P3 | 2.0 | 1,000 | 0.52 x |

- 0.5 x place (960, w 1.92) is not run as a separate point: it is 4% from P3, well inside one grid step.
- No other parameter changes. No shipped code changes for 42a: the tool `a0/dg_grid.py` sets `p["w_ev_dg"]` after the L1 parameters are built, in its own process. So the flag-off identity holds by construction (shipped files untouched).
  - The 1% bit-identity check belongs to the `--w-ev-dg` job flag. That flag is built for 42b only, and only if a point passes.

## Method (a0/dg_grid.py)
- **Runner:** the Item 38 L1 runner, built exactly as `a0.d47 job` builds it (same arguments as `a0/i38_cloud.sh` L1 / L1w; `a0.d45._run_job` patched to stop before the lived run).
  - 9 jobs: world 1001 seeds 119, 125 to 128; world 1170 seeds 116, 117, 119, 120.
  - The circuit is untrained. Plasticity is off and every probe is weight- and state-restored.
- **Visits:** each job's 53 (world 1001) or 49 (world 1170) lived visits of days 1 to 5, replayed in order.
  - Each probe uses the visit's place input, its event groups and its own window_ms(dwell): mean 5.9 s and 6.0 s.
  - The visit list is checked against the Item 38 `_keep.json` (reported as keep_match).
- **Measures:** a0.dg_sep (Item 41) on the GC and CA3 counts of these probes: D1 to D6, D2b, D8 control. D7 = world 1170 repeats D1 to D5 as on world 1001, with D1 and D5 passing there.
- **New, same-event-different-place (SEDP):** GC and CA3 Pearson for pairs at different places with the same event group, against the baseline of different-event, different-place pairs with events (DEDP).
- **New, event addressability (EA):** for each event group g, at the place of its first lived visit, 4 probes with that visit's window: place only, place + full g, place + half g (a fixed random half of g's event cells silenced, generator [seed, 42, g]), and half g without place (reported only).
  - Own GCs are the granule cells wired to g (`ev_dg_own[g]`).
  - ratio = (own GCs active with half cue - with place only) / (own GCs active with full cue - with place only).
  - share = fraction of the GCs newly active under the half cue that belong to g (chance 1/9 = 0.11).
- **Caveat, stated now:** CA3 here is untrained, so D3 and the SEDP CA3 values compare GC with untrained CA3, not with Item 41's trained CA3. CA3 on trained runs is 42b's job.

## Lines, per grid point (means +- SE over jobs; the same 2 SE rules as Item 41)
- D1 to D6, D2b, D8: exactly as in a0.dg_sep.lines (Item 41).
- D7: world 1170 gives the same verdicts on D1 to D5 as world 1001, and D1 and D5 pass on world 1170.
- **SEDP:** (GC r - input r) + 2 SE <= 0.2, AND GC r above the DEDP baseline by > 2 SE (the event still counts, but the place must count too).
- **EA:** ratio - 2 SE >= 0.5 AND share - 2 SE >= 0.5.
- **42b gate for a point:** D1 AND D5 pass, D2 (with D2b), D3, D4, D6 kept, D7, D8 control behaves, EA passes. SEDP is reported, not part of the gate (the review's gate list does not include it).
- **Choice of the best point (declared now):** among the lowered points that pass the 42b gate, the one with the HIGHEST drive, i.e. the smallest change from the shipped reference (conservative). If none passes: report the table and close the DG line; next stage CA2, design note first, 0 EUR (review rule).
- **Sanity, not a line:** point R should reproduce Item 41's lived DG values (D1 16.6%), because the DG paths are fixed. A gap is reported, with its cause if one is found.

## Cost and time
- **Per job and point:** about 313 s simulated for the visits plus 9 groups x 4 probes x about 6 s = 216 s, so about 530 s simulated.
  - Speed from Item 17b: 926 s wall for 114 probes of 6.5 s, so 1.25 s of wall per simulated second.
  - Per run: 530 x 1.25 = about 660 s, plus about 100 s build = about 13 min.
- **Total:** 36 runs (9 jobs x 4 points) x 13 min / 3 in parallel (3 PC jobs rule) = **about 2.6 h** (range 1.5 to 4 h). 0 EUR.
- **PC:** 10.4 GB free at 12:20 (the rule needs at least 4 GB). AION2 is not running. Runs drop to 2 in parallel if free memory falls under 4 GB with 3 running.
- Running scripts are not edited once launched.

## Predictions (Brier after the run)

| # | Prediction | P |
|---|---|---|
| 1 | R reproduces Item 41's lived D1 (16.6%) within 1.5 points | 0.65 |
| 2 | The active fraction does not fall as the drive falls: P3's D1 value is at least R's minus 1 point | 0.65 |
| 3 | Some lowered point passes D1 (2 to 10%) | 0.15 |
| 4 | Some lowered point passes D5 | 0.55 |
| 5 | SEDP GC r is below 0.30 at P3 | 0.60 |
| 6 | EA passes at R | 0.80 |
| 7 | EA passes at P3 | 0.45 |
| 8 | D2, D2b and D4 pass at every point | 0.70 |
| 9 | Some lowered point passes the 42b gate | 0.12 |

- **Why 3 and 9 are low:** in Item 17b, place input alone gave 17.5% active at 6 s, and E3 events lowered it to 10.4% through the granule-to-interneuron loop.
  - Lowering the event drive should therefore leave the place-only density in place, or even raise it.
  - Item 41's D1 failure may be mostly the place-only visits and place-driven density, which this grid does not touch. That is said now, before the run.

## Amendment 2026-11-11 12:55 (before any result was read): moved to neura-1
- **Why:** at 12:52 the PC had 1.9 GB free (DD2, an owner app, started 12:48 at 5.6 GB; left alone). Owner rule 08:31 says not to run on the PC under 4 GB, and the standing rule says to move a blocked PC run to neura-1 without asking. The 3 PC runs in progress were stopped.
- **What finished on the PC:** 3 runs (point R; world 1001 seeds 119, 125, 126; results/dg42/*.npz, written 12:39). They are not opened before the server copy arrives. Then they serve only as a PC-against-server reproducibility check of the same runs; the scored set is the 36 server runs.
- **How:** a0/i42a_cloud.sh, launched by /d/PP/neura-cloud/run_i42a.sh. One cpx62, 36 runs, at most 12 at once (12-job rule). Same code commit, the world files and the Item 38 keep json files shipped.
  - Gate on the server: world guard, then one smoke run (2 visits) with no traceback and the visit list matching the keep file.
  - No bit-identity gate: no shipped code changed (section "What is varied").
- **Cost:** 3 rounds x about 13 min, plus about 15 min setup and sync, so about 1 h x 0.2452 EUR/h = **about 0.25 EUR**.
  - Deadline 120 min, so at most 2 h x 0.2452 = 0.49 EUR. Cap 2 EUR.
  - Day total so far 11.87 EUR.
- No change to the lines, the grid or the predictions.
