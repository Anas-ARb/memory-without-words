# Non-oracle membership rule: candidates, estimates, budget (2026-11-07)

**Paper only. No model change and no run until the owner approves.**

## Summary

- **Target, in numbers:** the no-gate baseline (cap 12, x 0.75, S12, seed 115 only) is 0.333 strict, and the oracle (memory-level gate, MMX exact, seeds 115 to 118) is 0.930. 80% of the gain is 0.333 + 0.8 x (0.930 - 0.333) = 0.333 + 0.478 = **0.811 strict at recruited >= 0.5.** That is still below the strict line (0.9): reaching the target is not a pass.
- **Only one family comes near on paper: a narrow timing window, where pre must fire within about 140 ms of the plateau (Mishra 2016's CA3-CA3 window), plus a firing threshold.** Its upper bound reaches 79% of the oracle's gain at estimated recruited 0.547 (about 0.47 after the oracle's own run-to-estimate ratio). Borderline on both.
- **Budgets, competition and plateau history stay at 0 to 64% of the gain, and the higher ones only by losing recruitment.** The false cells are other memories' core cells. They have plateau histories and fire hard, so rules that read "is this a member of something" cannot tell which memory.
- **Literature (Sonnet, 10 papers):** no published local rule picks same-memory inputs among co-active ones and reports precision. Every candidate here is MODEL-ASSUMPTION.
- **Ask:** Step 1 on the PC, 0 EUR, about 25 min: one read-only spike-timing log job, then up to 3 one-day real runs. Step 2 on the server only for a rule that passes the screen: 0.15 EUR per rule, plus 0.21 EUR exact confirmation. **Worst case about 0.6 EUR, under the 2 EUR cap.**

## Method

`a0/local_est.py` works from the S12 logs (no gate, cap 12, seed 115, 48,032 raises), the same way as `a0/memgate_est.py`. It keeps a strong set-3 synapse only if at least one of its raises passes the rule, then reads the new dose through the cue's dose-to-firing curve.

**Limits:**
- It ignores recurrent spread, inhibition, and raises a rule would add later.
- On the oracle it gives 0.612 recruited and 0.832 strict, against 0.524 and 0.930 when run. So it overstates recruited and understates precision.
- **Share of the oracle's gain** is (rule - none) / (oracle - none) on the estimate's own precision. It is the number to compare rules by.
- **Predicted real values:**
  - Strict is about 0.333 + share x 0.597.
  - Recruited is about the estimate x 0.856, where 0.856 = 0.524 / 0.612, the oracle's run-to-estimate ratio.

**Key fact:**
- Raises allowed by the oracle are 19% of all raises.
- A local rule helps only if it keeps those and drops the other 81% more strongly. The table shows how much of each group each rule keeps.
- The near-plateau trace separates the two groups with AUC 0.77.

## Candidates

| # | Rule (all local) | Biology it assumes | Source (read by Sonnet; Opus-checked where it feeds a number) |
|---|---|---|---|
| R1 | **Narrow window:** potentiate only if pre fires within W of the plateau (W 142 ms, plateau onset - W to end + W), optionally with at least n spikes there | CA3-CA3 plasticity follows the measured symmetric window, half-duration 142 ms (F0940, VERIFIED full text), not Li's seconds-scale BTSP window. Common event input makes a memory's cells fire together at plateau time; spread-driven cells come later | Mishra 2016 Nat Commun (window). Tests shape, not width; no false-recruitment number |
| R2 | **Per-post competition:** at each plateau only the top K inputs by trace, or inputs at least f x the strongest | Limited plasticity-related proteins per cell or branch, winner-take-all (CA1 slices, 60 to 75 min window) | Sajikumar 2014 PNAS; Field 2020 Neuron. Neither measures overlap; CA3 unverified |
| R3 | **Per-pre output budget:** each pre cell may make at most M strong outputs | Presynaptic resource limit, summed-weight limit on outputs | Fiete 2010 (abstract only, UNVERIFIED) |
| R4 | **Toggle depression:** an input already strong when a new plateau arrives is depressed | Weight-dependent LTD in BTSP | Wu and Maass 2025 Nat Commun (feedforward): repulsion of similar items, LTD needed. **It also erases a memory's own members on a repeat plateau.** The fix needs a memory tag, so it is not local. Not estimable from logs; parked |
| R5 | **Plateau history:** pre must have had its own plateau (today, or ever) | A lasting cell-wide change after a plateau | Excitability papers (Kastellakis, Delamare, Sehgal) give more sharing, not exclusion; CA3 excitability not changed at 3 h (Cupolillo 2025) |

**Biology caveats:**
- Mishra's pairings used single spikes ("in none of the STDP experiments, multiple spiking occurred", F0939). A firing-count threshold n in R1 is our assumption, not a measured burst requirement.
- R1 replaces Li's seconds-scale window for set 3. That is a deliberate model change.

## Estimates, x 0.75, seed 115

| Rule | Same-memory raises kept | Other raises kept | Recruited, est. | Strict, est. | Share of oracle gain | Predicted real strict / recruited |
|---|---|---|---|---|---|---|
| None | 100% | 100% | 0.702 | 0.334 | 0 | 0.333 / 0.60 |
| Oracle (labels) | 100% | 0% | 0.612 | 0.832 | 1.00 | 0.930 / 0.524, measured |
| R2 top 10 | 63% | 28% | 0.561 | 0.469 | 0.27 | 0.49 / 0.48 |
| R2 f 0.5 | 47% | 21% | 0.456 | 0.496 | 0.33 | 0.53 / 0.39 |
| R2 f 0.7 | 28% | 8% | 0.295 | 0.651 | 0.64 | 0.71 / 0.25 |
| R3 M 20 | 73% | 73% | 0.550 | 0.494 | 0.32 | 0.52 / 0.47 |
| R5 today | 49% | 26% | 0.452 | 0.467 | 0.27 | 0.49 / 0.39 |
| R5 ever | 100% | 64% | 0.663 | 0.332 | 0.00 | 0.33 / 0.57 |
| Burst T 1.5 (tried before) | 54% | 13% | 0.485 | 0.566 | 0.47 | 0.61 / 0.42 |
| **R1 upper bound: pre driven by the same event** | 100% | 39% | 0.695 | 0.635 | 0.60 | 0.69 / 0.59 |
| **R1 bound + T 1.0** | 74% | 14% | 0.593 | 0.681 | 0.70 | 0.75 / 0.51 |
| **R1 bound + T 1.25** | 64% | 8% | 0.547 | 0.726 | **0.79** | **0.81 / 0.47** |
| R1 bound + T 1.5 | 54% | 5% | 0.477 | 0.765 | 0.86 | 0.85 / 0.41 |

**The R1 rows are an upper bound, not R1 itself.** They keep a raise if the pre cell is in the event ensemble of the memory the post cell's plateau is for. That uses labels, standing in for what a perfect timing window would pick. Whether a 142 ms window comes near it is unknown: the logs hold trace peaks, not spike times. Step 1a measures it.

**What R1 leaves:**
- It removes the same-visit false cells (57 to 6).
- It keeps the memory's own cores at other places (53 of 54). Those cells are driven by the same event, and only place tells them apart.

## Plan

**Step 1a: read-only spike-timing log, PC, 0 EUR.**
- One job: 1 day at full scale, seed 115, cap 12, no gate.
- Logs each eligible input's pre spike count in windows of +-50, +-142 and +-300 ms around each plateau, beside the trace peak.
- Reports, per window and count, the share kept of:
  - same-memory raises,
  - same-event raises,
  - same-visit-memory raises,
  - own-other-place raises,
  - other raises.
- It also reports which memory each raised pre cell belongs to, as in FC/FO.
- Writes the R1 estimate row from real windows.
- Bit-identical (read-only hook in `on_update`).
- About 10 min.

**Step 1b: 1-day real runs, PC, 0 EUR.** Up to 3 at once, about 12 min:
- an identity job, every switch off, which must equal the 1-day reference;
- R1 at the best window and count from step 1a;
- one alternative, R2 f 0.5 unless step 1a suggests better.

Same raised-cell-by-memory report. A switch in `q6b._update`, off by default.

**Screen to go to step 2, declared now:** on day 1, a rule must keep at least 60% of same-memory raises and at most 15% of other raises. That is a 4 x selection ratio, the R1 bound + T 1.0 level. Otherwise stop and report.

**Step 2: server, MM layout.**
- Per rule, 16 jobs: g66 seeds 115 to 122, g1 seeds 115 to 118, and 4 no-gate jobs on seeds 115 to 118. The no-gate jobs fix the baseline, which today is 1 seed.
- About 0.62 h x 0.2452 EUR/h = 0.15 EUR per rule.
- Exact-stream confirmation if the target is met: 12 jobs, 0.87 h x 0.2452 = 0.21 EUR.
- **Two rules plus confirmation: 0.15 + 0.15 + 0.21 = 0.51 EUR, about 0.6 EUR with boot margin. Under the 2 EUR cap.**

**Lines:**
- **Strict:** unchanged, recruited >= 0.5, precision >= 0.9, g1 quiet.
- **Target:** strict precision >= 0.811 at recruited >= 0.5, on the mean over seeds 115 to 118. 0.811 is recomputed from the 4-seed no-gate baseline once it exists.
- **Adjusted and readout lines:** reported beside, as before.
- **Near-line rule:** applies as before.

## Predictions

| Prediction | P |
|---|---|
| 1a: some window and count keeps >= 60% of same-memory raises and <= 15% of other raises (screen passes) | 0.30 |
| 1a: at +-142 ms, same-event inputs fire inside the window more often than others, AUC >= 0.85 | 0.35 |
| 1a: own-other-place inputs are cut by less than a third at every window (R1 cannot see place) | 0.75 |
| Any local rule meets the target on seeds 115 to 118 (real run) | 0.15 |
| Any local rule passes the strict line (0.9) | 0.03 |
| R2, R3 or R5 meets the target | 0.03 |
| 4-seed no-gate baseline strict between 0.28 and 0.40 | 0.75 |

## Why the odds are low

The oracle's gain comes from two things:
- **Which memory:** the same-visit false cells. Timing can see it.
- **Which place:** the own-other-place false cells, 11.6 left under the oracle against 53 under R1. Nothing local can see place except firing driven by this place's EC input.

A sixth candidate would pair R1 with a requirement that pre also has EC (set 1) drive at this place. It is local, but it needs the pre cell's input source to reach the synapse. No mechanism for that is known. It is not proposed.

## Step 1a result (owner approved step 1, PC, 0 EUR; 2026-11-07)

One read-only job: S12's setup (no gate, cap 12, seed 115, live noise, 5 days) with pre spike counts logged in windows of 50, 142, 300 and 1,000 ms around every plateau (onset - W to end + W). **Identity: every array in the keep file equals S12 bit for bit**; only the new window arrays were added. 48,032 raises: 10,714 from the post memory's own core at this place, 7,074 from its cores at other places, 1,837 from a same-visit memory's core, 17,992 from other cores, 10,415 from no core.

### Summary

- **A narrow timing window does not pick the cued memory's cells.** Over the 5 days the best window rules keep same-memory raises and other raises at nearly the same rate (142 ms, 3 spikes: 82% against 61%; 50 ms, 4 spikes: 71% against 42%). They reach 2 to 15% of the oracle's gain, the same as a trace threshold alone. The same-event bound (60 to 86%) is not reachable by timing: cells of other memories fire within 50 ms of the plateau as often as the memory's own.
- **The declared day-1 screen is passed by 2 window rules (300 ms and 1 s, 2 spikes, trace >= 1.0: 61% / 8% and 65% / 9%), and by the plateau-history rules. This is an artifact:** on day 1 few other-memory cores exist and there are 0 same-visit raises. Over all 5 days the same rules keep 37% of other raises (screen line 15%) and give 15% of the oracle's gain. **No rule passes the screen over all days except the label-based bound.**
- **Recommendation: STOP here, as declared.** The 1b real one-day runs were not started (the identity job was stopped once 1a matched S12 bit for bit). Nothing goes to step 2.

### Rules, x 0.75, seed 115, estimate (all 5 days of raises)

| Rule | Same-memory kept | Others kept | Own other places kept | Same visit kept | Recruited | Strict | Adjusted | Own-other-place false | Share of gain | Predicted real strict / recruited |
|---|---|---|---|---|---|---|---|---|---|---|
| None | 100% | 100% | 100% | 100% | 0.702 | 0.334 | 0.400 | 53.6 | 0 | 0.33 / 0.60 |
| Oracle (labels) | 100% | 0% | 0% | 0% | 0.612 | 0.832 | 0.870 | 11.6 | 1.00 | 0.93 / 0.52 measured |
| R1 50 ms, >= 4 spikes | 71% | 42% | 62% | 71% | 0.603 | 0.395 | 0.479 | 43.4 | 0.12 | 0.40 / 0.52 |
| R1 142 ms, >= 3 spikes | 82% | 61% | 78% | 82% | 0.647 | 0.365 | 0.440 | 47.9 | 0.06 | 0.37 / 0.55 |
| R1 142 ms, >= 2, trace >= 1.0 | 72% | 37% | 57% | 70% | 0.601 | 0.408 | 0.496 | 41.7 | 0.15 | 0.42 / 0.51 |
| R1 300 ms, >= 2, trace >= 1.0 (day-1 PASS) | 72% | 37% | 57% | 70% | 0.601 | 0.408 | 0.496 | 41.8 | 0.15 | 0.42 / 0.51 |
| R1 1 s, >= 2, trace >= 1.0 (day-1 PASS) | 73% | 37% | 57% | 71% | 0.605 | 0.409 | 0.496 | 41.8 | 0.15 | 0.42 / 0.52 |
| R1 1 s, >= 1 spike | 98% | 98% | 99% | 98% | 0.698 | 0.335 | 0.401 | 53.3 | 0.00 | 0.33 / 0.60 |
| R2 trace >= 0.5 x strongest | 47% | 21% | 33% | 38% | 0.456 | 0.496 | 0.592 | 30.5 | 0.33 | 0.53 / 0.39 |
| R3 20 outputs per pre | 73% | 73% | 69% | 52% | 0.550 | 0.494 | 0.561 | 29.2 | 0.32 | 0.52 / 0.47 |
| R5 plateau today (day-1 PASS) | 49% | 26% | 22% | 40% | 0.452 | 0.467 | 0.520 | 23.2 | 0.27 | 0.49 / 0.39 |
| Same-event bound + trace >= 1.25 (labels) | 64% | 8% | 35% | 5% | 0.547 | 0.726 | 0.815 | 29.2 | 0.79 | 0.81 / 0.47 |

Go/no-go threshold 0.811 strict at recruited >= 0.5: no local rule comes near (best predicted 0.53, at recruited 0.39). Pass line (strict 0.9, recruited 0.5): none.

**Why timing fails:** within the 300 ms plateau plus 50 ms, same-visit memory cells are kept at the same rate as the memory's own (71% against 71%). The events of a visit overlap in time at the plateau, so spike timing carries no memory identity in this model. What the same-event bound uses is which event drives the pre cell, and a CA3 to CA3 synapse cannot see that.

### Predictions

| Prediction | P | Outcome |
|---|---|---|
| Some window and count passes the screen | 0.30 | **On the declared day-1 screen: happened** (300 ms and 1 s with trace >= 1.0), but as an artifact; over all days: did not happen |
| At 142 ms, same-event inputs fire inside the window much more often than others (AUC >= 0.85) | 0.35 | did not happen (82% against 61% kept at 3 spikes) |
| Own-other-place inputs cut by less than a third at every window | 0.75 | did not happen: 50 ms with 4 spikes cuts them 38%, but it cuts every kind about as much |
| Any local rule meets the target, real run | 0.15 | not run; estimate says no |
| Any local rule passes strict | 0.03 | not run; estimate says no |

### Cost

PC only, 0 EUR: the 1a job took 1,794 s wall; the identity job was stopped after about 4 min. The estimate tool is `a0/local_est.py w1a`, and its output is `results/w1a/local_est_s115.json`. The new switches (`--win-ms`, `--win-n`, `--rel`) stay in the code, off by default; they have only passed a 1% smoke, which does not reach the plasticity update.
