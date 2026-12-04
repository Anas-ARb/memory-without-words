# D13 smoke review (neuro-auditor, 2026-10-31)

Read only, except this file. No run, no code edit, no git change. World-1 sealed recall files not opened. Sources:
DEVIATIONS.md D13 (b244ef3), TUNING_LOG.md (fb1550f), results/d13/d8b96d72.../smoke_w1_s101 and s102 (.json and
.verdict.json), results/d13_logs/smoke_101.log and smoke_102.log, cpm/circuit_d13.py and a0/d13.py (7327d39), plan
audits/2026-10-31_learning_side_plan_and_scale.md. Place visits from cpm/world.build(1) (synthetic, no file read).
Counts below are CA3 cells with at least 1 spike in a guard cue (800 cells; 40 cells = 5.0%).

## Verdict

1. The day-3 dip is neither shown to be exhausted inhibition nor a transient caused by switching set 4 on. It is
   the D4b state the rule starts from (set 4 cannot act before day 3), plus the spread of one probe per cue per day
   near a 40-cell threshold. The failing pattern was already there on day 2 with set 4 off. Seed 101 cue 0 was at
   39 cells (4.875%), and on seed 102 cues 0 and 19 were at exactly 40. On its first day the rule stopped the
   decline. By day 4 it had reversed it, mostly at the places visited that day.
2. Per-cell set-4 weights, per-cell r0 and per-cell rate minus r0 were not saved. Only the aggregates were. So
   exhaustion cannot be tested cell by cell. A counting bound makes it unlikely for seed 101 but cannot exclude it for
   seed 102.
3. One justified change: a correction to the smoke gate (D13b below). The gate was mis-specified by the planner
   (this auditor's plan, step 4). No circuit or rule change is justified by these data. D13 stays recorded as FAILED
   at the smoke.

## 1. Was the day-3 dip inhibition exhausted?

### What the files contain

| Needed for the per-cell answer | Saved? |
|---|---|
| Per-cell CA3 spike counts in every guard cue, each day | yes (probes, tag guard_place, 800 values) |
| Per-cell set-4 weights (or number at 0 per post cell) | NO. Only the set-wide mean, sd, frac_at_0, frac_at_15 and a 20-bin histogram (daily_report) |
| Per-cell r0_i | NO. Only the mean, frac_zero and 5 quantiles (out["d13"]["r0"]) |
| Per-cell waking rate per day (rate minus r0) | NO. Only the mean, sd and 5 quantiles |
| Test-retest of a cue (2 probes, same state) | NO. One probe per cue per day |

To answer per cell, the file needs these arrays at the end of each day: the 800-value r0 vector, the 800-value
waking rate per day, and per post cell the set-4 weight mean and the number of inputs at 0. All can be read from
existing state with no random draw.

### Per-cue evidence (confirmed from the files)

Cells active per cue, days 1/2/3/4:

| Seed | Cue | Days 1/2/3/4 | Visited on day 2/3/4 (min) |
|---|---|---|---|
| 101 | 14 | 68 / 47 / 36 / 72 | 2 / 2 / 21 |
| 101 | 15 | 64 / 41 / 39 / 67 | no / no / no |
| 101 | 16 | 55 / 40 / 32 / 79 | 25 / 2 / 26 |
| 101 | 17 | 69 / 45 / 39 / 77 | no / no / 32 |
| 102 | 1 | 46 / 43 / 39 / 58 | 241 / 244 / 244 |

- Day 2, set 4 off (pure D4b): seed 101 cue 0 = 39 (4.875%). Seed 102 cues 0 and 19 = 40 (5.0%).
- Per-cue mean (%), days 1/2/3/4:
  - seed 101: 8.52 / 7.23 / 7.08 / 8.21
  - seed 102: 8.44 / 7.16 / 7.35 / 8.07
- Change at places visited that day, against places not visited (cells per cue):

| Seed | Day 1 to 2 (rule off) | Day 2 to 3 (rule day 1) | Day 3 to 4 (rule day 2) |
|---|---|---|---|
| 101 | -11.0 vs -8.0 | -1.4 vs -0.8 | +14.2 vs +3.0 |
| 102 | -11.9 vs -5.3 | +2.1 vs -1.8 | +9.9 vs +0.8 |

### Cell turnover (confirmed)

Cells per cue between day 2 and day 3:

| Seed | Group | Kept | Dropped | New | Dropped cells back on day 4 |
|---|---|---|---|---|---|
| 101 | failing cues 14 to 17 | 30.75 | 12.50 | 5.75 | 7.75 |
| 101 | passing cues | 35.65 | 25.15 | 25.00 | 7.65 |
| 102 | failing cue 1 | 31 | 12 | 8 | 9 |
| 102 | passing cues | 36.26 | 21.65 | 23.39 | 6.52 |

- The failing cues did not lose more cells than the passing ones. They lost fewer, but recruited few new cells, and
  they started low.
- For comparison, turnover from day 1 to day 2 with the rule off:
  - seed 101: failing cues dropped 27.5 and gained 6.75; passing cues dropped 30.35.
  - seed 102: cue 1 dropped 9 and gained 6 (net -3), against net -4 on day 3.
- The same cue on the next day overlaps 0.69 to 0.70. Different cues on the same day overlap 0.34. So about 30% of a
  cue's cells change from one day to the next, with or without the rule.
- Cues can also move by 10 cells or more with no visit in between (seed 101 cue 15: 39 to 67 on day 4). Probe
  sampling and neighbour learning together are large at this size.

### Set 4 against the dropped cells (aggregates, confirmed; the bound is inferred)

- There are about 30 set-4 inputs per CA3 cell (24,137 / 800 = 30.2).
- Day-3 weights at 0:
  - seed 101: 0.01305 x 24,137 = 315
  - seed 102: 0.01243 x 23,809 = 296
- Day 4: 369 and 355.
- For a cell's inhibition to be exhausted, most of its about 30 inputs must be at 0. With 315 zeros, at most
  315 / 30 = about 10 cells can be fully at 0.
  - Seed 101: 50 cells dropped out of the failing cues (12.5 x 4). Exhaustion cannot account for most of them.
  - Seed 102: only 12 cells dropped out of cue 1, so the bound (about 10) cannot exclude it.
- Direction of the rule: a weight reaches 0 only when the cell's rate stays below its own set point while CA3i
  fires. Zeros mark cells being disinhibited, which pushes them up. Cells with r0 = 0 (1.9% and 2.3% of cells) can
  only gain inhibition (alpha = 0).
- A rough size check (inferred): one CA3i spike onto a silent cell changes the weight by -eta x alpha =
  -0.0616 x 2 x r0 x 0.020. At r0 = 2.7 Hz (95th percentile) that is -0.0067 mV. At about 10 Hz over about 72 s of
  waking time, that is about 720 spikes, or about -4.8 mV per day. So a high-r0 cell that went quiet can reach 0 from
  3.0 mV within one day. The zeros are what the rule should produce for quiet, high-r0 cells.
- Proxy only, NOT r0: mean guard-cue spikes per cue on days 1 and 2.
  - Seed 101: cells that dropped out of the failing cues averaged 0.42, against 0.97 for the kept cells.
  - Seed 102: 0.24 against 0.42.
  - The dropped cells were weakly driven cells, which fits sampling turnover more than a loss at high-r0 cells. This
    is a weak inference.
- Rate minus r0 across all cells (per-cell values not saved):
  - day 3 median -0.008 Hz (seed 101) and -0.008 Hz (seed 102); 5th to 95th percentile -0.62 to +0.73
  - day 4 median -0.021 and -0.021
  - The population sits near its set points.

### Day 4

- The failing cues recovered: seed 101 to 72 to 79 cells, seed 102 cue 1 to 58.
- The recovery is concentrated at places visited on day 4 (seed 101: 14, 16 and 17 were visited for 21 to 32 min).
- The day-4 minimum passed by margins of 3 cells (seed 101, 43 cells) and 0 cells (seed 102, cue 3 at exactly 40).
  Day 4 also sat on the knife edge.

### Answer

- Seed 101: not exhausted, as far as the aggregates can show.
- Seed 102: not decidable from the saved data.
- Not a switch-on transient either: there was no extra drop on day 3. The mean held flat while under D4b it had
  fallen by 1.3 points per day.
- It is a lag. The rule cannot act on days 1 and 2, when D4b's visit-driven sparsening lowers the cues. It needs
  about a day of waking time to undo that. The 5% floor on day 3 then reads D4b's state through one noisy probe per
  cue.

## 2. Proposed change: D13b (a correction found after seeing the smoke)

**D13b (2026-10-31, written after the D13 smoke FAIL was seen; a correction to the smoke gate, not to the circuit;
D13 stays recorded as FAILED at the smoke).**

Why:

- The smoke gate "every guard cue >= 5% on days 3 and 4" was set by the planner without checking D4b's own day-2
  state. With set 4 off, that state already had a cue under 5% (seed 101 cue 0, 4.875%) and two cues at exactly 5.0%
  (seed 102).
- By the plan's own figures (section 2.4: minimum 5.0 to 6.5%, P(all cues >= 5%) about 0.6 per check), four
  day-and-seed checks pass together with a probability of about 0.6^4 = 0.13, if they are independent. This is rough
  and an assumption. The gate was more likely to fail than pass even if D13 worked as predicted.
- The 5% floor is already a D13 decision item at day 38 (item 4), and it stays there unchanged.

What changes, and nothing else:

- The smoke gate for each seed becomes:
  - (a) test 7 rates on days 3 and 4 (as declared);
  - (b) on day 4: CA3i at or under 60 Hz, and set-4 weights at 0 or at 15 mV at or under 25% (the D13 item 4 and
    item 9 thresholds);
  - (c) the per-cue mean on day 4 at or above the per-cue mean on day 2 (the rule ends the sparsening).
- The per-cue values stay reported in full.
- Report only, no rule change: save each day the per-cell r0, the per-cell waking rate, and per post cell the set-4
  weight mean and the number of inputs at 0. This needs no random draw.
- This edits a0/d13.py, so the version hash changes. A build check must show the state hashes of seed 101 on days
  1 to 4 equal to the D13 smoke.
- Circuit, parameters, r0 window, sleep gain, D13 item 4 decision items and every threshold: unchanged.

Predictions (written before any D13b run), for fresh seeds 103 and 104:

| Measure | Prediction |
|---|---|
| CA3 | 0.47 to 0.53 Hz |
| CA3i | 9 to 11.5 Hz |
| Per-cue mean, day 2 | 7.0 to 7.5% |
| Per-cue mean, day 4 | 7.8 to 8.5% |
| Day 4 above day 2 | on both seeds (P about 0.85) |
| At least one cue under 5% on day 2 or day 3 | on at least one of the two seeds (P about 0.6; reported, not a gate) |
| Visited-on-day-4 cues | gain more than unvisited cues |
| Set 4 at 0 on day 4 | 1.2 to 2.0% |
| Set 4 at 15 mV | under 0.1% |
| Ensemble/other | 1.0 to 1.25 |

- The ensemble/other prediction already missed D13's 0.85 to 1.0 on seeds 101 and 102 (1.07 to 1.18, in the
  better direction). Record it as a missed prediction.
- With per-cell data, the cells that drop out of cues under 5% will not have most of their set-4 inputs at 0.

If the owner does not accept a gate correction after seeing data, the honest alternative is no change: D13 stops,
as declared.

## 3. What a re-smoke on seeds 101 to 104 could and could not show

Could show:

- On 103 and 104 only, whether the rule runs without runaway (rates, bounds), and whether it reverses D4b's
  day-1-to-2 sparsening by day 4.
- With the new per-cell logging, whether the cells under 5% are cells with inhibition exhausted.
- Whether the build is faithful: 101 and 102 must reproduce the D13 smoke bit for bit.

Could not show:

- Seeds 101 and 102 were seen and pass gate (c) by construction (8.21 against 7.23, and 8.07 against 7.16). They
  are no evidence.
- Two fresh seeds cannot estimate P(day-38 per-cue pass), which stays a knife edge at about 0.6.
- With one probe per cue it cannot separate probe noise from real change.
- It says nothing about recall, the D12 measure, the D10 licence (D13 has none) or the scorer blocker (TUNING_LOG,
  2373c65).
