# D44 draft (text only, for the owner's approval before any build or run): the settling rate clause measured on an identical daily probe block

Date 2026-11-02. Nothing built, nothing run. No code, DEVIATIONS or result file was edited. Tags: SHOWN [file], DERIVED (my arithmetic from shown numbers), VERIFIED (I checked it in code or data), NOT VERIFIED, OWNER-READ (from the owner's text), ESTIMATE, MINE (my judgement or probability). Predictions are labelled B1 to B20.

Owner specification (OWNER-READ, 2026-11-02): the identical daily probe block (Hengen 2013 fixed block, Mankin 2012 identical sessions) becomes the rate clause's measure; the 5% threshold is unchanged; the whole-day rate change is reported beside it, report-only; the block's content is declared before any run; the test uses fresh seeds and the varied schedule, predictions first.

## 0. Facts this draft rests on

1. **What the D31/D43 rate clause measures in the code.** D31 item 6.5 says "population CA3 waking rate" [SHOWN DEVIATIONS.md line 3011]. The code (a0/d43.py settle, `rr["ca3"]`) uses `_rates(day, counts - c_start, sim_s - s_start)` from a0/runner.py `_live_day`, which divides by **all simulated time of the day, sleep included** (cpm/run.py `_sleep`: 1 s settle + SLEEP_MS 20 s) [VERIFIED in code]. So the clause is (waking spikes + sleep spikes) / (waking time + 21 s).
2. **Consequence, DERIVED from the pilot files** (waking plastic time per day = sum of `t` in `epop_log`; waking rate = mean of `pkg_daily.waking_rate`) [SHOWN results/d43/pilot_s101.json]:
   - Seed 101 waking plastic time S3 to S8: 56.6, 69.5, 86.1, 85.6, 64.6, 84.4 s. Same on seed 103 (S3 to S6), because the nursery's visit times and event counts are the world's and the circuit seed only redraws event groups (a0/pkg.py rewire_events) [VERIFIED].
   - Waking share = t / (t + 21): S3 0.729, S4 0.768. Ratio 1.053.
   - Seed 101 S4: waking rate 0.5272 to 0.5718 Hz = +8.5%; whole-day 0.3884 to 0.4431 Hz = +14.1%. Check: 1.085 x 1.053 = 1.142, so +14.2% against +14.1% shown. The D43 S4 failure is about 8.5 points of waking-rate rise and 5.3 points of waking-share rise.
   - Implied sleep rate: constant schedule S3, 0.4263 x 105.8 s minus 0.528 x 84.8 s = 45.10 minus 44.77 = 0.33 spikes per cell in 21 s, about 0.016 Hz (DERIVED). The whole-day rate is essentially waking rate x waking share.
   - Waking share alone (schedule-fixed, every seed): S2 -5.0%, S3 -4.3%, S4 +5.3%, S5 +4.7%, S6 -0.1%, S7 -6.0%, S8 +6.1% (DERIVED; S1 and S2 waking time estimated as visit-window seconds x 1.17, the S3/S4 ratio of plastic time to visit-window time, 56.6 / 48.6 = 1.165 and 69.5 / 59.5 = 1.168).
3. **Nursery day 1** (world 9003, the template every day follows in form): 12 visits, 12 places, 6 events, visit windows 72.8 s, one home sleep at 22:00 [VERIFIED by building the world schedule only, no simulation]. Day 4 has 16 events in 10 visits against 6 in 8 on day 3 [VERIFIED].
4. **Existing probes and guard cues.** cpm/run.py `_probe` and a0/runner.py `_probe` / `_guard_cues`: snapshot, cue (CUE_MS 500 ms: 200 ms settle, 300 ms read), plastic=False, restore weights and V, Ie, Ii, ref, xpre, ypost; D6f guard = 24 place cues + 1 no-cue [VERIFIED]. D31 item 6.2: no guard cues and no probes in settling [SHOWN DEVIATIONS.md]. **What restore does not reset** [VERIFIED in cpm/circuit.py, cpm/circuit_d36.py, a0/run paths]: `c.rng` (every run call draws the kernel seed from it), `c.eli_win` (incremented by every run call; it indexes the ELI rasters of later windows), `c.counts`, `c.max1s`, `c.last_rec`, the runner's `sim_s`, `d37_checks`. Any probe that leaves these moved would change every later window's noise and ELI input. With plastic=False the package's `_waking` is false, so no rbar, S, E_pop, H_bg, `_wake` or Jensen accumulation happens [VERIFIED].
5. **Population gains** [SHOWN results/d43/gains.json]: G_I,pop 0.363, G_S,pop 0.893. **Set-4 factor by day** (mean w4 / 3 mV) [SHOWN pilot_s101.json, pilot_s103.json]: 101: 1.000, 1.000, 0.940, 0.812, 0.934, 0.902, 1.006, 0.864; 103: 1.000, 1.000, 0.891, 0.823, 0.943, 0.804.
6. **Noise yardstick from the constant schedule** [SHOWN pilot_constfull_s10?.json]: whole-day day-to-day changes 101: 0.3, 0.8, 0.2, 0.9, 1.4, 2.3, 1.2%; 103: 0.4, 0.7, 0.9, 1.6, 1.1, 0.3, 0.1%. RMS = sqrt(15.60 / 14) = 1.06% (DERIVED). Spikes per day about 800 x 0.425 Hz x 105.8 s = 36,000, Poisson SD of a day-to-day ratio sqrt(2 / 36,000) = 0.75%. Ratio 1.06 / 0.75 = 1.41, so an effective Fano factor up to about 2.0 (DERIVED; an upper bound, because real slow drift is in the RMS too).

## 1. The probe block, fully declared (recommended design)

| Item | Declaration |
|---|---|
| Content | The 24 places of the nursery world 9003 (place index 0 to 23, the nursery encoder patterns `self.R` set by enter_nursery; the 6 novel patterns excluded). **No events** (`set_events([])`, so the ELI raster is empty). No lesion, no half cue. |
| Order | Place index 0, 1, ..., 23, every day. |
| Each item | Weight-restored cue in the project's probe form: snapshot, `set_place(R[p])`, 200 ms settle (discarded), **1,500 ms read**, `set_place(None)`, restore. 1.7 s per item. |
| Total | 24 x 1.7 s = **40.8 s simulated**, of which 24 x 1.5 = **36.0 s read** per day (DERIVED). |
| Where | At a fixed lived point: **the end of every settling day S1 to S8**, after `_live_day(k)` returns (after the day's last moment, the 22:00 home sleep) and before `log_day` and `boundary(k)`. No lived time passes (`_advance` not called, no decay). |
| Plasticity and package rules | **Off.** plastic=False: no STDP, no BTSP trigger (needs plastic and bins), set-4 eta 0, `_waking` false so no rbar, S, E_pop, H_bg or O1 update; `_visit` not called, so no D3 slots, D4 bins, routes or templates. |
| Sensor | **Its spikes do not enter rbar**, `_wake`, the Jensen log, E_pop, `rr` rates or D4. |
| Random streams | For item i the circuit's generator is swapped for `default_rng([circuit seed, 44, i])` and `c.eli_win` is set to a fixed base 10^9 + i; both are put back afterwards. The block's input and noise are therefore bit-identical every day (common random numbers); only the network state differs. |
| Restore | After the block: `c.rng` (the original object), `c.eli_win`, `c.counts`, `c.max1s`, `c.last_rec`, the runner's `sim_s`, and every array the snapshot covers. Build check C3 proves nothing else moved. `d37_checks` keeps counting (C2 must hold in block calls) and is reported as base + 24 per block. |
| Stored per day | Per item, per CA3 cell and per CA3i cell, the integer read counts (24 x 800 and 24 x 100); the block rate r_B; the block hash. |
| Block rate | r_B(k) = (sum of the 24 x 800 read counts) / (800 x 36.0 s). One integer sum, one division. |

**Why this design.**
- Literature (as verified in audits/2026-11-02_rate_stability_literature.md): Hengen 2013 compares a fixed daily block (noon to 8 pm) in the same chamber; Torrado Pacheco 2021 matches circadian phase; Mankin 2012 and 2015 compare identical 10 min sessions in a fixed enclosure, with normalised CA3 rate unchanged across 16 sessions over 2 days. The common element is identical conditions; the D31 clause had none (input load and the day's waking share both vary, item 0.2).
- Model: a nursery day is about 49 to 73 s of visit windows plus D3 slots and rehearsal (56.6 to 86.1 s plastic waking) and 21 s of sleep (item 0). The day's own events are the load the clause should not see, so the block carries no events; the 24 places cover every place input the network lives with.
- **The block does not change the dynamics the other clauses measure:** plasticity off, full restore and its own random streams make it a pure read. With the block on, every settling record must equal the block-off run to every digit (C3). This is a stated departure from Mankin: their sessions were lived (plastic); ours is a read. A plastic block of 40.8 s would add 47 to 72% to a day's plastic waking time (40.8 / 86.1 to 40.8 / 56.6, DERIVED) and would itself be a daily dose; that is not accepted.
- **Placement at the end of the day** reads the state that day k's plasticity produced, the same state |E_pop,day| and |delta ln H| at the advance describe. The block is identical every day, so the time-of-day match is exact (Hengen's point).
- **Per-item restore** makes each item start from the same end-of-day state, so order cannot leak into the reading; the fixed order only fixes the seeds.

**Spikes needed (Poisson arithmetic).** Block CA3 rate r_B ESTIMATE 0.40 to 0.55 Hz (no-event place cue; R7 plasticity-off day rates 0.46 to 0.59 Hz with events [SHOWN results/d42/f2_s101_allp_allm.json: 251,186 and 195,155 spikes over 800 cells x 531.75 s]; "other" waking cells 0.40 to 0.47 Hz [SHOWN d43 report]).

| r_B (Hz) | Spikes N r T (800 x r x 36.0) | Per-day rel. SD, Fano 1 / 2 | Day-to-day SD, Fano 1 / 2 | 5% in SDs, Fano 1 / 2 | P(false fail per day), Fano 2 |
|---|---|---|---|---|---|
| 0.40 | 11,520 | 0.93% / 1.32% | 1.32% / 1.86% | 3.8 / 2.7 | 0.007 |
| 0.45 | 12,960 | 0.88% / 1.24% | 1.24% / 1.76% | 4.0 / 2.8 | 0.005 |
| 0.55 | 15,840 | 0.79% / 1.12% | 1.12% / 1.59% | 4.5 / 3.1 | 0.002 |

All DERIVED: rel. SD = sqrt(F / (N r T)); day-to-day x sqrt(2); P = 2(1 minus Phi(5 / SD)). Common random numbers lower the day-to-day SD further if the spiking does not decorrelate fully (NOT VERIFIED; C5 measures it). A 1.0 s read (24 s) would give 2.3 SDs at Fano 2 (P 0.02 per day), which is why 1.5 s is declared.

Honest note on strictness: the threshold is unchanged, but the block has about 13,000 spikes against about 36,000 in the whole day, so its own sampling noise is larger (day-to-day SD 1.2 to 1.9% against 0.75%, DERIVED). The false-fail rate from noise alone rises from about 0 to at most about 0.7% per day.

## 2. The new rate clause (a gate change in what is measured, not in strictness)

Settling closes on the first day k from S4 such that days k minus 1 and k each pass:
- |E_pop,day| < 0.06 (unchanged, D43 item 3);
- median over cells of |delta ln H| < 0.06 (unchanged);
- **|r_B(k) / r_B(k minus 1) minus 1| < 0.05** (replaces the whole-day CA3 rate change; threshold unchanged);
- reader median |delta ln H_bg| < 0.06 (unchanged).

At most S8; no closure is a W8 failure as before; D24b's runaway stop stays active. r_B(S1) and r_B(S2) are taken (rules off on both), so S3's clause has its reference.

Reported beside it, report-only, every day: (a) the whole-day CA3 rate change exactly as D43 computed it (`rr["ca3"]`, all simulated time, sleep included); (b) the waking plastic CA3 rate change (`_wake`), which is what D31's words said; (c) the waking share t / (t + sleep time); (d) block CA3i rate and block ensemble/other rates.

This changes what is measured and nothing about how strict the rule is: 5% and the three 0.06 clauses stay as they are.

## 3. Build checks (PC, gated; a fail stops and comes to the owner)

- **C1 check-gen.** No kernel change: D36 and package kernels as D43.
- **C2 block off = D43.** New runner, block switch off, seed 101, settle S1 and S2: `daily[0:2]`, `pkg_daily[0:2]`, `boundaries[0:2]` equal results/d43/pilot_s101.json to every stored digit.
- **C3 block on is a pure read.** Same, block on: the same three records equal D43 to every digit, and a fingerprint over every numpy array and scalar attribute of the circuit and runner (log containers excluded), including `c.rng` state and `c.eli_win`, is bit-equal before and after each block. A leak into rbar would show in `pkg_daily[1].rbar` and in S2's frozen r*.
- **C4 block identity.** The block hash (sha256 over item index, place id, settle and read ms, kernel seed, ELI index, events, noise_mv and the 24 encoder patterns' bytes) is equal on S1 and S2. Run twice on the same state, the block gives equal count arrays (determinism).
- **C5 noise floor.** On the end-of-S2 state of C3, the block 6 more times with other streams `default_rng([seed, 44, 1, j, i])`, j = 1 to 6. Gate: SD of r_B over the 7 runs at most 1.25% of their mean (so the day-to-day SD at most 1.77%, 5% at least 2.8 SDs). Reported: effective Fano factor and r_B.
- **C6 exact rate.** r_B recomputed from the stored integer counts equals the stored r_B bit for bit; the clause value recomputed equals the history entry.
- **C7 closure function.** On synthetic 5-tuples: the D43 cases (5, 4, 6) still hold with the block entry in the rate slot; a series with a 14% whole-day change and a 1% block change closes; the whole-day entry never affects closure.
- **C8 D37 C2** holds in every run call, block calls included.

## 4. Test (after C1 to C8 pass)

- **Seeds.** Used in D42 or D43 pilots or gain runs: 101, 102, 103 [SHOWN DEVIATIONS D42, D43]. Not used there: 104 to 110 (some used in D36 to D41 for BTSP and T1 work, never in a package or settling run, as far as the DEVIATIONS text shows), 111 and up not found anywhere. Recommended: **104 and 105 gated, 106 and 107 report-only.**
- **Run.** Varied nursery schedule (as D43 4.3), pkg_v2, kappa_pop 2.754 (a0/params_redesign_800.json), block on, the new clause. Each run continues to S8 after its first closure (as D43 addendum 3), so that every day can be scored; the gated result is the first closure day. Saved: everything D43 saves plus the block records. T1 report-only after S8 as D43.
- **Gate.** Both 104 and 105 close by S8. 106 and 107 report-only.
- **Control (report-only, recommended).** 104 and 105 on the constant schedule (D43 addendum 2 construction) with the block, run to S8.
- **Reading, declared now (MINE).** If the block clause passes on the varied schedule, D43's fail came from what was measured (input load and waking share). If it fails on the varied schedule and passes on the constant one, the network state itself swings with daily load through the population inhibitory loop (tau_I 1 day follows a one-day load step by about 63%, per the literature note), and the next item is the tau_I / kappa_pop question with its own entry, not a change of measure.

## 5. Predictions (MINE unless marked; each scored MATCHED or MISSED)

Why the block clause is predicted marginal: at fixed input, a change of set 4 by delta ln w4 moves the rate by about minus G_I,pop x delta ln w4. Applied to the D43 pilots (set 4 and mean ln H only, DERIVED): seed 101 block changes S3 to S8 about +2.4, +5.6, -5.1, +1.4, -4.0, +6.0%; seed 103 S3 to S6 about +4.4, +3.0, -5.0, +6.2%. The controller's set-4 factor of 0.80 to 1.15 per day [SHOWN] is a real state swing near the 5% line. Under this estimate 101 would close on S7 and 103 on S4.

| ID | Prediction | P |
|---|---|---|
| B1 | C2 block off equals D43 | 0.95 |
| B2 | C3 block on equals D43, fingerprint bit-equal, first try | 0.75 (risk: an attribute not listed in item 0.4) |
| B3 | C4 hash equal and deterministic | 0.97 |
| B4 | C5 SD at most 1.25% | 0.75 |
| B5 | r_B at S2 in 0.35 to 0.65 Hz | 0.7 |
| B6 | C6 exact; C7 cases as declared; C8 holds | 0.97 |
| B7 | Seed 104 closes by S8 | 0.6 |
| B8 | Seed 105 closes by S8 | 0.6 |
| B9 | Gate (104 and 105 both) passes | 0.4 (correlated seeds; 0.6 x 0.6 = 0.36, raised a little) |
| B10 | At least 3 of 4 fresh seeds close by S8 | 0.4 |
| B11 | First closure day per seed: S4 0.25, S5 to S6 0.15, S7 to S8 0.2, none 0.4 | as listed |
| B12 | |E_pop,day|, |delta ln H| and H_bg pass every day S3 to S8 on every seed (as on 101 and 103) | 0.8 |
| B13 | Block change S1 to S2 (rules off) under 1.5% on every seed | 0.8 |
| B14 | Block change S3: +1 to +5% on every seed (set-4 factor 0.89 to 0.94 on S3 in D43) | 0.65 |
| B15 | Block changes S4 to S8 alternate in sign at least 3 times per seed; per seed 2 to 4 of S4 to S8 exceed 5% | 0.6 |
| B16 | Per day, the block change is within 1.5 points of minus G_I,pop x delta ln(set-4 mean) + G_S,pop x delta(mean ln H), on at least 4 of 6 days per seed (report-only) | 0.6 |
| B17 | Whole-day change (as D43) S4: +10 to +16% on every seed | 0.8 |
| B18 | Whole-day change S2 to S8, every seed: S2 -2 to -8, S3 -1 to -7, S5 -3 to +8, S6 -6 to +5, S7 -2 to -10, S8 +2 to +10 (%) | 0.5 for all six bands on a seed |
| B19 | Waking-rate change S4 +5 to +11% on every seed | 0.7 |
| B20 | Constant control with the block: block change under 1.5% every day S2 to S8 and closure on S4, on both seeds | 0.8 |

## 6. Costs and machines (0 EUR on the PC)

Measured [SHOWN results/d43]: pilot 101, 8 days + T1, 1,108 s; 103, 6 days, 819 s; constant to S8 1,063 and 1,018 s; 2 jobs in parallel on the PC.

- Per settling day about 1,108 / 8.5 = 130 s wall for about 106 s simulated (85 s waking + 21 s sleep), so about 1.2 wall s per simulated s (DERIVED; T1 day counted as half a day, ESTIMATE). Plasticity-off simulation ESTIMATE 0.8 to 1.2 wall s per simulated s.
- Block per day: 40.8 s x (0.8 to 1.2) = 33 to 49 s. Per seed, 8 blocks: 260 to 390 s.
- Varied pilot per seed, run to S8: 1,108 + 260 to 390 = **1,370 to 1,500 s**. Constant control per seed: 1,063 + 260 to 390 = 1,320 to 1,450 s.
- Build checks: job A (C2, S1 and S2) 2 x 130 = 260 s; job B (C3 + C5: S1 and S2 with 2 blocks, then 6 more blocks) 260 + 8 x (33 to 49) = 520 to 650 s. In parallel: **9 to 11 min**.
- Pilots on the PC, 2 at a time: 4 varied seeds = 2 rounds x (1,370 to 1,500) = 2,740 to 3,000 s = **46 to 50 min**; constant control 2 seeds = 1 round, 22 to 24 min.
- PC total: 9 to 11 + 46 to 50 + 22 to 24 = **77 to 85 min**, 0 EUR. Without the control: 55 to 61 min. At 3 at a time (needs about 3 x 330 MB = 1.0 GB free, measured at launch): the 6 pilot jobs in 2 rounds, 46 to 50 min, PC total 55 to 61 min.
- neura-1 (cpx62, 0.2452 EUR/h), all 6 pilot jobs at once, per-job speed assumed equal to the PC (NOT VERIFIED): 1,370 to 1,500 s + 9 min boot and setup + about 2 min fetch = 34 to 36 min. Earlier than the PC at 2 at a time (69 to 75 min for 3 rounds) by 33 to 41 min, so the server; earlier than the PC at 3 at a time (46 to 50 min) by 10 to 16 min, so the PC. Server cost 0.57 to 0.60 h x 0.2452 = 0.14 to 0.15 EUR (0.25 EUR if a started hour is billed whole, NOT VERIFIED). Build checks always on the PC first.
- Rule applied at launch: measure free RAM; if 3 jobs fit, all on the PC; if only 2 fit and the control is run, neura-1 for the pilots.

## 7. Open decisions for the owner

1. **Block read length.** 24 x 1.5 s (36 s read, 2.7 to 3.1 SDs at Fano 2, +260 to 390 s per seed) or 24 x 3.0 s (72 s read, about 3.9 to 4.4 SDs, about +520 to 780 s per seed). Recommendation: 1.5 s, with C5 as the gate on its noise.
2. **Gate shape.** Two gated fresh seeds (104 and 105, both must close by S8) plus two report-only (106, 107), or all four gated with at least 3 of 4. Recommendation: two gated, as D43's gated-plus-report form, with the declared reading of item 4 for a fail.
3. **Constant-schedule control on 104 and 105 with the block (report-only).** It is what separates "the measure" from "the loop following load" if the gate fails, and it decides the machine (item 6). Recommendation: run it.
