# Plateau trigger, counter fix and plateau proxy (2026-11-03, no new runs)

## 1. Counter fix

- **Why the old counter read 0:** it summed the D36a scheduler's log (`r.sched_log`), but that scheduler is not active in the R6a form. `self.sched` needs `c.d36` (`a0/d36.py` line 156), which needs `d36_set2` in the parameters (`cpm/circuit_d36.py` line 203). The R6a form loads `D36.R.load_cand()`, where `d36_set2` is unset, so the full run files have no `d36a` key at all. The frozen arms' `self.frozen` is not the cause (it is set only at an A0 freeze, `a0/runner.py` line 282, which the R6a form never reaches).
- **Fix (harness only, `a0/d45.py` HN1):** after every run call with plateaus allowed (plastic, visit bins, `trig_off` false) the harness adds the circuit's own per-window count `c.last_window["plat_n"]` (set in the circuit run whenever plateaus are allowed) per CA3 cell and lived day. Saved as `ca3_plateaus` (days x cells) in each `_percell.npz`, totals per day in the job JSON. The freeze checks now use it.
- **Check:** version fb12afd2 before and after. 1% smoke (seed 111, D47 R6a form): run bit-identical to the HN1 smoke (rates and cue means equal); row check pass; **256 plateaus on 255 cells on day 1, all 255 in an event ensemble** (1,009 ensemble cells). The old counter would have said 0.
- **Existing files:** the ON, B, F and N files were made before the fix, so they hold no per-cell plateau counts. Arm B's freeze rests on its weights check (every set-1 weight moved only toward w0, set 1 stayed at 1.0), which does not need the counter, and `trig_off` does reach this trigger (`cpm/circuit_d36.py` line 349). B and F stand.

## 2. What decides when and where a set-1 plateau fires

**In the R6a form (D45, D46, D47, option A and the B/F/N arms): the D18 threshold trigger, not D36a.**
- **Where:** only CA3 cells with set-2 inputs (event-cell to CA3) have a threshold above 0: `thr = btsp_trig_frac x n2 x ev_on_hz x btsp_trig_ms / 1000`, and 0 where n2 = 0 (`cpm/circuit_d18.py` lines 177 to 178). Those are the event-ensemble cells (about 1,000 of 8,000).
- **When:** in a visit window, a cell fires a plateau as soon as its set-2 spike arrivals in the last 50 ms reach the threshold, which is half the count expected with the event on (`cpm/circuit_d18.py` line 105 counts arrivals, line 141 fires), at most once per window (`plat_done` reset per window, line 218).
- **So:** the chance depends on the cell's **event input** (presynaptic event-cell spikes), not on its own rate. It is **fixed per cell** (the threshold depends only on its set-2 in-degree, and set 2 is static in the D47 base). It **does not fall with familiarity**: every visit window with the event on gives a plateau to every ensemble cell whose event inputs reach the threshold, every day.

**The D36a scheduler (where `d36_set2` is set: the D36-series, T1-S and step-4 runs built from `d36_params`):**
- Per (event, place) memory, a fixed eligible share q of the ensemble (`eligibility`, `a0/d36.py` line 79 to 81; used at line 228).
- Per window, plateau probability pw = 1 - exp(-h x m x t) (line 235), with the hazard h from btsp_h_window and t_ref (`hazard_s`, line 91 to 92) and m = clip((D / D0)^k, 1/clip, clip) (`modulation`, line 95 to 96; used at line 234), where D is the cell's current set-2 drive from that event and D0 its starting drive. So it **rises with the cell's own event drive** (relative to its start).
- `hit = eligible and not formed and u < pw` (line 236), and a cell that plateaued for a memory at a place is marked `formed` (line 245) and never plateaus for that memory and place again. So it **falls to zero once that memory is formed at that place**: a one-shot familiarity cut-off per memory and place, but no gradual fall.

## 3. Plateaus in ON, from existing files (proxy; per-cell counts need a run with the new counter)

- **Plateau-capable cells:** the event-ensemble cells (1,005 to 1,034 per seed, about 12.8% of CA3). The smoke confirmed plateaus only there.
- **Plateaus per day:** not countable from the existing files. Proxy from the schedule (world 1): event groups met per day are 4 (day 1), 4, 7, 6; of days 2, 3 and 4, 3 of 4, 3 of 7 and 3 of 6 groups were already met on day 1, so their ensembles were plateau-capable on day 1 and get repeat plateaus on every later event visit.
- **Share of day 2 to 4 plateau cells that had a day-1 plateau:** not countable; the proxy above (3 of 4, 3 of 7, 3 of 6 groups repeated) bounds it from the group side.
- **Do plateau cells sit in the high-rate tail?** Yes. In ON the top 1% of cells by whole-session rate are **100% ensemble cells on every day and seed**. The ensemble cells' median rate percentile goes from 0.69 to 0.73 on day 1 to 0.94 on days 3 and 4. Their share of all CA3 spikes:

| Arm | Day 1 | Day 2 | Day 3 | Day 4 |
|---|---|---|---|---|
| ON | 0.29 to 0.31 | 0.39 to 0.41 | 0.65 to 0.76 | 0.62 to 0.63 |
| N (no normalisation) | 0.29 to 0.31 | 0.40 to 0.42 | 0.76 to 0.78 | 0.68 to 0.69 |
| B (BTSP frozen) | 0.29 to 0.31 | 0.31 to 0.33 | 0.42 to 0.47 | 0.29 to 0.34 |
| F (all frozen) | 0.29 to 0.31 | 0.31 to 0.33 | 0.37 to 0.47 | 0.32 to 0.36 |

- **Reading:** about 13% of cells (the ensembles) end up with about two thirds of all spikes when BTSP keeps running, against about one third when it stops. The trigger keeps re-potentiating the same ensemble cells on every event visit, with no familiarity fall-off in this base.
- **Exact per-cell plateau counts per day** (and the day-1 overlap) need one run with the new counter: one ON job set (seeds 115 to 118), from measured BTSP-on times 56 to 61 min per job, about 1.07 h of server time, about 0.26 EUR. Not run.
