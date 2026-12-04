# Departure (c), the set-4 erosion: draft declaration D17 (neuro-auditor, before any code or run)

Status: draft for DEVIATIONS.md. Nothing here is built or run. Every number is SHOWN (recomputed by me from the named
file) or ESTIMATE. Sources: results/reach_sweep/77c57dc7.../reach_record.json and run files (D15s, commit 87eb36c),
results/reach_check/77c57dc7.../reach_record.json (D15 on D16), results/d13/80c1c1fa.../decision_w1_s101.json (D13
48-day run, per-cell daily data), a0/positive_control.py rule() line 355, cpm/circuit_d13.py, a0/d13.py.

## Verdict in short

- **Stop (owner, 2026-10-31):** the D10-style rule already declared, A1 = seed mean >= 0.80 AND at least 4 of 5 seeds
  >= 0.80. Measured: it fails at 1.9 x w0 (mean 0.787, 3 of 5) and holds at 2.02 (0.900, 4 of 5). So the threshold
  lies in (1.9, 2.02]. An aged cap-3 association (2.02) tolerates a loss of 0% to under 11.8% of its increment. A
  fresh one (2.41) tolerates 27.7% to under 36.2%.
- **Predicted erosion by lived age 2 days, no fix:** 12% to 100%, central 43% in the measurement harness. In a lived
  plastic run it is 18% to 100%, central 58%. The stop is expected to be hit: P about 0.95.
- **Chosen mechanism M3:** the set-4 ceiling is lowered from 15 mV to its start value, 3.0 mV. Each cell keeps its own
  set point, but it can only lift (lose inhibition), never gain inhibition above where it started. Predicted erosion
  is 0% to 5%. The stop is still expected to be hit with P about 0.5. The main reason is not erosion: 2.02 holds A1
  by one cue on seed 103, and a rerun with cue noise alone keeps A1 with P only about 0.60.
- **Recommended next step:** run the two-arm erosion measurement (arm N with no fix, arm C with M3; about 2.0 h on the
  PC with two processes, money 0). If arm C fails A1, take S10c's first step (section 4). S10c keeps the set-4 rule,
  so the erosion follows it there.

## Correction recorded

The brief, and the D15s TUNING_LOG reading, said "the per-seed rule is met only at 2.41". That is the every-seed
reading (5 of 5), which is not the declared rule. By the declared rule (rule(), >= 4 of 5 seeds), A1 holds at 2.02
and 2.41 and fails at 1.9 and 1.8. Owner decision, 2026-10-31, verbatim: "For the erosion stop, use the D10-style
rule already declared (at least 4 of 5 seeds), not a new rule chosen now." The interpolated points (1.95 in the D15
review, 1.91 here) and the 7%, 10% and 33% margins derived from them are withdrawn as stop inputs.

## 1. The stop, from the measured sweep

Recomputed from the per-round hit lists. Every round counts (G2), and no round is uncounted.

| Level (x w0) | Pooled hit | Clopper-Pearson 95% | Per seed (101 to 105) | Seeds >= 0.80 | A1 (declared rule) | Drive intact / cut (spikes/s) |
|---|---|---|---|---|---|---|
| 1.46 | 19/150 = 0.127 | 0.078 to 0.191 | 0.23 0.17 0.00 0.13 0.10 | 0 | fail | 57.5 / 58.5 |
| 1.61 | 53/150 = 0.353 | 0.277 to 0.435 | 0.37 0.60 0.37 0.17 0.27 | 0 | fail | 88.3 / 83.2 |
| 1.8 | 93/150 = 0.620 | 0.537 to 0.698 | 0.63 0.83 0.40 0.67 0.57 | 1 | fail | 136.0 / 122.6 |
| 1.9 | 118/150 = 0.787 | 0.712 to 0.849 | 0.87 0.93 0.67 0.80 0.67 | 3 | fail | 169.0 / 143.1 |
| 2.02 | 135/150 = 0.900 | 0.840 to 0.943 | 1.00 1.00 0.83 0.97 0.70 | 4 | hold | 210.4 / 171.2 |
| 2.41 | 150/150 = 1.000 | 0.976 to 1.000 | 1.00 x 5 | 5 | hold | 355.7 / 258.2 |

SHOWN. The summary in the brief matches these on every figure. Over 150 cues per level: control false is 0 or 1,
cross reads are at most 2, and L0 is at most 3 (at most 0.033 per seed). All are quiet.

**Stop criterion.** The aged association must still hold A1 by rule() after aging under lived set 4. No pooled
point and no new rule.

**Equivalent-level threshold.** T lies in (1.9, 2.02]. This bracket is all the data give.
- At 1.9 the A1 fail is not marginal on the mean. The pooled upper bound of 0.849 does allow a true pooled rate above
  0.80, but 2 of 5 seeds sit at 0.67.
- At 2.02 the hold is marginal. Seed 103 is 25/30, so one more miss gives 24/30 = 0.80, which still holds, and two
  more give 0.767, which fails. Seed 105 is 0.70, with round 1 at 1 of 10.

**Tolerated loss of a cap-3 increment.** Converted to drive at 8.1 mV per unit of (W - 1): 9 EC(P) inputs x 40 Hz x
4.5 mV x 5 ms (options plan 3.4; ESTIMATE conversion).

| Planted at | Increment | Tolerated loss (w0) | Tolerated loss (% of increment) | Tolerated loss (mV, ESTIMATE) |
|---|---|---|---|---|
| 2.02 (aged 2 days) | 1.02 w0, 8.26 mV | 0 to under 0.12 | 0% to under 11.8% | 0 to under 0.97 |
| 2.41 (fresh) | 1.41 w0, 11.42 mV | 0.39 to under 0.51 | 27.7% to under 36.2% | 3.16 to under 4.13 |

Arithmetic: (2.02 - 1.9) / 1.02 = 11.8%; (2.41 - 2.02) / 1.41 = 27.7%; (2.41 - 1.9) / 1.41 = 36.2%.

**Noise floor of the stop itself (ESTIMATE).** I made a rerun prediction at 2.02 with the same rounds and cue noise
only: per round a Beta(k + 0.5, 10 - k + 0.5) rate, 10 binomial cues, 20,000 draws. P(A1 holds) = 0.60. At 2.41 it is
0.999. So even an association with zero erosion fails this stop about 4 times in 10. I do not loosen the stop for
this. It is the owner's declared rule, and it is the rule D10 itself would apply. The report-only paired comparison
in section 5 exists to say whether a failure came from erosion or from the 2.02 margin.

## 2. Candidate mechanisms

What erodes the association. Set 4 (Vogels et al. 2011, Science 334:1569, PMID 22075724) drifts each synapse by
2 eta r_I tau (r - r0) on average. A BTSP-potentiated ensemble cell fires about 14 to 22 extra Hz (loop cut) whenever
its place P is on. To a homeostat with a frozen own set point, that learned, place-specific excess looks exactly like
overactivity. Set 4 then adds inhibition to the whole cell until its mean rate is back at r0.

SHOWN calibration of the rule's speed (D13 48-day run, seed 101, per-cell daily data, days 3 to 12):
- the change of set-4 mean per post cell against that day's (rate - r0) has slope 0.9 to 1.86 mV per synapse per day
  per Hz (pooled 1.42);
- in the 0.3 to 2 Hz error bins it is 1.9 to 2.1;
- waking plastic time is 144.72 s over days 1 and 2, so 72.4 s per day (the plan assumed 85);
- CA3i runs 9.4 to 10.5 Hz.

On the cell this is x 30.2 inputs x r_I x 8 ms (ESTIMATE):
- 3.4 to 5.1 mV of inhibition per day per Hz at r_I 10 Hz (the plan's 5.0 is the top of this range);
- 2.2 to 3.2 at D16's plasticity-off CA3i of 7.4 to 8.6 Hz (SHOWN, D15s run files; both factors scale with r_I).

| | Mechanism | Biological source | Free values, fixed how | Judgement |
|---|---|---|---|---|
| M1 | Slower set 4 (eta divided by a factor) | Against it: Hengen et al. 2013 (Neuron 80:335, PMID 24139038), rebound in 2 to 3 days; Zenke, Hennequin, Gerstner 2013 (PMID 24244138), homeostasis must be fast | The factor, which could only be chosen to meet the stop: tuning | Rejected. Erosion scales with eta, so a factor of 2 to 10 is needed, and that gives back D13's recovery of the losers |
| M2 | Set point r0 slowly tracks the cell's own rate (time constant tau_r0) | Against it: Hengen et al. 2016 (Cell 165:180, PMID 26997481), a "precise, cell-autonomous set point". A sliding threshold (BCM; Bienenstock, Cooper, Munro 1982, J Neurosci 2:32; not re-checked this session) applies to excitatory plasticity, not to an inhibitory set point | tau_r0 | Rejected. To keep 88% for 2 days, tau_r0 must be well under the homeostat's own 2 to 15 day time constant (section 3), which turns homeostasis off for every cell, losers included |
| M3 | Set-4 ceiling = its start value, 3.0 mV: each cell keeps its own set point but can only lose inhibition below start, never gain above it. Overactivity is left to the feedback-driven CA3i (D4b rule) and to sum conservation, which bounds each cell's excitatory sum | Supported for the direction kept: in vivo, cells return upward to their own set point after deprivation (Hengen 2013, 2016; abstracts only, rat visual cortex). Population-level control in hippocampal culture: Slomowitz et al. 2015 (eLife, PMID 25556699, as cited in the D4 design). A bound at the start value is a published modelling form: Litwin-Kumar and Doiron 2014 (PMID 25395015) used the mirror case, floor = start. NOT VERIFIED: any source showing that potentiated cells escape homeostatic inhibition. That part is a declared modelling choice | One value, the ceiling, fixed at the existing start of 3.0 mV. "Lift only" defines it, so there is nothing to choose | **Chosen** (reasons below) |
| M4 | Plateau tag: set-4 gain 0 on a cell for T after its plateau | Synaptic tagging and capture (Frey and Morris 1997, Nature 385:533; not re-checked this session) gives windows of hours | T | Rejected. Protecting up to age 2 needs T >= 2 days, which no source gives, and it only postpones the erosion to later ages |
| M5 | Exclude plateaued or ensemble cells from set 4 | None | A cell-identity label | Rejected. It is a per-cell exemption, not one rule for every cell |
| M6 | Set 4 senses only the out-of-field rate | None | A field label per cell | Rejected. It needs a field label the circuit does not have |
| M7 | Re-anchor r0 after each plateau or each sleep | None verified. It would generalise the A0c P13 artefact (pairs inside the r0 window kept 0.72 cells, recent pairs 0.26) | Window length and trigger | Rejected. It has no source, and it has free values |
| M8 | One global (population) set point only | Slomowitz 2015 | Global target | Rejected. It removes the per-cell lift that D13 was built for |

Why M3:
- It is one rule for every cell, with no new free value.
- It keeps the part of D13 that fixed the D4b ensemble penalty: losers regain rate through inhibition falling to
  their own set point.
- It removes the shown cause of the erosion, upward per-cell inhibition.
- The SHOWN D13 data show the cost is bounded. On day 5 the 103 ensemble cells sit at a set-4 mean of 4.51 mV, and on
  day 10 at 5.43 mV; only 16% and then 6% are below 3.0, with a mean deficit of 0.16 and then 0.04 mV per synapse.
  So under M3 nearly all ensemble cells sit at the ceiling, where a learned excess cannot add inhibition.

Its risks, declared now:
- With no per-cell brake on winners, CA3 and CA3i rates may rise. Under D13 the set-4 mean rose from 3.0 to 4.0 mV by
  day 8, so that inhibition will be missing.
- The D13 item 9 winner path (heterosynaptic control) becomes likelier.
- D13 item 4's bound item cannot be read as written, because most weights will sit at the 3.0 ceiling. Under M3 it is
  declared now as: at most 25% of set-4 weights at 0. The fraction at the ceiling is reported, not gated.
- M3 is a new circuit version (D11), behind a switch. The value istdp_wmax goes from 15.0 to 3.0, which changes the
  parameter hash.

## 3. Predicted erosion by lived age 2 days (ESTIMATE; inputs x counts = total)

Model. Inhibition accumulates as dI/dt = k x f x max(0, dr0 - g I), over 2 days. The inputs:
- k is section 2's mV per day per Hz.
- f = t_P / 72.4 s, where t_P is the time per lived day with P's input on. D15s shows 9 to 12 visit windows a day
  (SHOWN) over 24 places, so about 0.44 visits per place per day of 2.6 to 6 s, plus D3 slots. I use a range of 1 to
  18 s and a central 3 s.
- dr0 is the mean excess over age 0 to 2: loop cut 21.5 Hz (2.41) down to 14.3 Hz (2.02), minus about 0.5 Hz at
  baseline, so 17.4; intact 29.6 down to 17.5, so 23.0; central 20.
- g is 2.25 Hz per mV, SHOWN from the loop-cut per-cell rates: 1.61 to 2.02 gives 7.34 Hz / 3.32 mV = 2.21, and 2.02
  to 2.41 gives 7.25 / 3.16 = 2.29.
- Loss is reported against the 8.26 mV aged increment, capped at 100%.

| Case | k | t_P (s) | No feedback: k x dr0 x f x 2 d | With feedback | Loss | Time constant 1/(k f g) | Equivalent level |
|---|---|---|---|---|---|---|---|
| Harness (CA3i 8 Hz), low | 2.2 | 1 | 2.2 x 17.4 x 0.0138 x 2 = 1.06 mV | 0.99 mV | 12% | 14.6 d | 1.90 |
| Harness, central | 2.7 | 3 | 2.7 x 20 x 0.0414 x 2 = 4.48 mV | 3.52 mV | 43% | 4.0 d | 1.59 |
| Harness, high | 3.2 | 18 | 36.6 mV | 9.9 mV | 100% | 0.56 d | about 1.0 |
| Lived plastic (CA3i 10 Hz), low | 3.4 | 1 | 1.63 mV | 1.47 mV | 18% | 9.5 d | 1.84 |
| Lived plastic, central | 4.2 | 3 | 6.96 mV | 4.83 mV | 58% | 2.6 d | 1.42 |
| Lived plastic, high | 5.1 | 18 | 58.3 mV | 10.2 mV | 100% | 0.35 d | about 1.0 |

- **No fix.**
  - The plan's 30% to 70% becomes 12% to 100% (harness) and 18% to 100% (lived), central 43% and 58%.
  - Even the low end, 12% (harness) or 18% (lived), is above the largest tolerable 11.8%.
  - Central equivalent level: 1.59 in the harness, between the measured 1.46 (0.13) and 1.61 (0.35).
  - **The stop is expected to be hit: P about 0.95.** (A pass needs erosion inside the unknown 0% to 11.8% window,
    P about 0.1, and then the rerun noise, 0.60.)
  - Fresh (2.41) pairs read soon after forming lose little. The failure is in the aged pairs that A0 tests (ages 0 to
    2 days).
- **M3.**
  - Erosion only reaches cells below their start when the plant forms. From the SHOWN D13 deficits:
    0.04 to 0.16 mV per synapse x 2.41 = 0.10 to 0.39 mV, which is 1.2% to 4.7% of 8.26 mV. Allowing for M3's
    different set-4 distribution, I predict 0% to 5%.
  - Against D15's 2.02 reference, set 4 on the planted ensemble can only be at or below 3.0 mV, so its inhibition can
    only be at or below the reference's.
  - P(A1 holds) = 0.60 (rerun noise) x about 0.85 (other changes: inhibition lowered elsewhere can raise the state's
    99th-percentile baseline or the false reads) = 0.51.
  - **The stop is expected to be hit with P about 0.5, mostly from the 2.02 margin, not from erosion.**

## 4. S10c's first step (outlined because P is about 0.5 under M3 and about 0.95 with no fix)

From audits/2026-10-31_route_and_reach_declarations.md section 3:

1. **Timing pilot (3.1).**
   - Prerequisite: chunked connection drawing and a chunked sleep record, behaviour-identical by state hash on D13
     seed 101 days 1 and 2. That is 220 simulated s x 0.485 = 107 s (rate SHOWN, D13).
   - Then world 1, seed 101, lived day 1 (about 96 simulated s), plasticity on (set 4 at gain 0) and off, at 8,000
     CA3 and 1,000 CA3i, with the route at its present register.
   - PC: 96 x 1.71 to 9.40 wall s per simulated s = 164 to 902 s per process, 2.2 to 3.7 GB (ESTIMATE). Money 0.
     Alternative on neura-1: 0.11 to 0.16 EUR.
   - It decides the real speed factor and the test 9 numbers.
2. **Scope (3.2).**
   - Re-tune on world 1, days 1 to 38 only, with a new frozen file.
   - Unitary excitatory weights kept near biology; inhibition re-balanced.
   - The route re-derived at a 120-cell ensemble: w31 = 0.015 x 13,059 / 1.2 / 120 x 0.68 = 0.93 mV.
   - Grid: 9,029 to 99,264 process s, 0.15 to 1.1 EUR (ESTIMATE).
3. **Cell-limit amendment (3.3).**
   - Count: 12,846 with the present register, about 15,024 at 120 per group.
   - Limit: "the declared S10c count rounded up to the next 500", declared after the register is fixed.
4. **Test 9 amendment (3.4, option ii).**
   - time = ceil(1.2 x measured rate x 7,571 s / 3,600) h; RAM = 1.25 x measured peak RSS.
   - Ceilings of 20 h and 4 GB.
5. **Total before any S10c learning run:** 1.6 to 8.3 EUR, 1 to 3 days elapsed (ESTIMATE).

**Plain caveat.** S10c carries "the set-4 rule's form and r0 window" unchanged (3.2). Its set-3 BTSP association
raises the potentiated cells' rate at P the same way, so the erosion arithmetic of section 3 applies per cell at any
scale. S10c does not escape departure (c). Whatever passes section 5 (M3, or its failure) must be carried into S10c
before its BTSP step (item 7 of 3.5).

## 5. The measurement and the stop rule

**Design: planted states aged under lived set 4 (a "harness"), on D16 (77c57dc7) plus a run-time substitution.**
- **Shared lived days.** World 1, seeds 101 to 105, D10 and D15 pair draws (default_rng(30030 + seed), 3 rounds; the
  draws must equal D15's per seed, else a fault).
- **Days 1 and 2.** Sets 1 to 3 plasticity off (a_plus = a_minus = 0, sum conservation and lived decay off for sets 1
  to 3, by run-time substitution as in a0/d15_on_d16.py). Set 4 at gain 0, and r0 measured as D13 item 2 (waking
  plastic time only).
- **Day 3.** Set 4 on (waking gain 1, sleep 0), no plant. This lets set 4 settle against ordinary day-to-day error.
- **Days 4 and 5, per round.** At the start of day 4, plant the round's S1 synapses (EC(P) to ens(G), about 108) at
  2.41 x w0, with D15's sum compensation. At each lived-time advance, set S1 to 1 + 1.41 x (1.02 / 1.41)^(age / 2 d),
  so it reaches exactly 2.02 at the freeze. I declare this schedule so that the reference is D15's measured 2.02
  state; it differs from the plan's 6-day decay by under 0.01 w0. Set 4 runs freely. Freeze at L 5 (age 2 lived
  days).
- **Read.** At the freeze, D15's battery unchanged:
  - the aged planted state (lived set 4 kept);
  - its L0 (S1 back to w0, lived set 4 kept);
  - 100-cue baseline, G2 counting, 10 cues of P and of P', and 10 loop-cut cues of P.
  The D15 check "set 4 at 3.0 mV" is replaced by "set 4 equals the saved freeze state". S1 above w_max is the
  declared exception, as in D15.
- **Arms.**
  - **C:** M3, ceiling 3.0 mV from day 3 on. **This arm carries the stop.**
  - **N:** D13 rule unchanged, ceiling 15 mV. Report-only; it measures section 3's no-fix prediction.
  - The no-erosion reference is D15's 2.02 reading on the same seeds and rounds (SHOWN 0.900, 4 of 5), not rerun.
- **Build checks.**
  - (i) Seed 101 round 1 with set 4 at gain 0 on days 3 to 5: the freeze-state hash equals D15's 2.02 state for that
    round. If it does not, the reference twin must be run for every seed, adding about 3 x 237 s per seed, and is
    reported.
  - (ii) S1 at the freeze equals 2.02 w0 within 1e-9.
  - (iii) Plasticity-off days 1 and 2 match the D15s run files' rates.
- **Stop rule.** Arm C at the age-2 freeze must hold A1 by rule() (seed mean >= 0.80 and at least 4 of 5 seeds
  >= 0.80).
  - If it fails, departure (c) as M3 fails, the departures path is closed as designed, and section 4 is next.
  - A2 > 0.10 (control or cross) in arm C is reported with D15 row 5's meaning ("not selective; neither path").
  - Nothing is tuned, and no other seeds are run to rescue it. Only integrity faults (plant checks, hashes, version
    refusal, tracebacks) stop the run otherwise.
- **Report-only.**
  - Arm N in full.
  - Per seed, the paired cue-level difference against D15's 2.02 (exact McNemar over 150 cues), to separate erosion
    from the 2.02 margin.
  - Per ensemble cell: set-4 mean and its change over days 4 and 5, its daily (rate - r0), and t_P (seconds with P's
    input on per day). These calibrate section 3's k and f.
  - ECi and CA3i day rates; loop gain intact/cut.
- **Cost (wall times SHOWN, splits ESTIMATE).**
  - Days 1 to 5 took 258 to 278 s per seed with two processes; one D15 state takes about 126 s. D15s run files:
    651 to 690 s per seed for days 1 to 5 plus 3 states; D15: 870 to 906 s for days 1 to 5 plus 5 states.
  - Per seed: days 1 and 2 shared, 2/5 x 268 = 107 s; day 3 per arm, 55 s; per arm per round, days 4 and 5 at
    111 x 1.03 (set-4 branch) = 114 s plus 2 x 126 s = 366 s.
  - Per seed total: 107 + 2 x 55 + 2 x 3 x 366 = 2,413 s.
  - Five seeds on two processes (3 then 2): 3 x 2,413 = 7,239 s, **about 2.0 h PC.** On one process it is 12,065 s,
    about 3.4 h. Money 0.
  - PC rules: Below Normal, AION2 not running, Unreal closed.
- **If arm C holds.** M3's stability gate comes next, before any BTSP code: a 48-day plastic decision run on D16 plus
  M3 (world 1, seed 101) under D13 item 4, with the bound item read as section 2 declares and G2's 1% item.
  - Time: 7,142 simulated s x 0.48 to 0.51 wall s per simulated s (SHOWN from D15: 258 to 278 s / 540 s) = 3,430 to
    3,640 s, about 1 h PC.
  - Then the BTSP deviation (departures a and b) with the named checks of section 6.

## 6. Named checks for any later learning run (kept explicit)

1. **ECi day rate.**
   - Every lived day at or under 60 Hz (test 7's interneuron ceiling); a breach is a test 7 failure.
   - SHOWN on D16 plasticity off: days 3 and 5 are 38.2 to 47.7 Hz, day 4 29.3 to 33.1 Hz (seeds 101 to 105).
   - Inside a 2.41 read, ECi averages 47.9 Hz.
   - It must be predicted before the run.
2. **Loop gain on lived set-2 weights.**
   - Intact/cut ensemble drive from loop-cut probes at every freeze, limit 2.0 (D14 L2).
   - SHOWN with set 2 at w0: 0.98, 1.06, 1.11, 1.18, 1.23 and 1.38 at 1.46, 1.61, 1.8, 1.9, 2.02 and 2.41.
   - It is not yet measured on plastic set 2, where pair STDP may strengthen the loop of exactly the BTSP-strengthened
     groups.
3. **Run-file fields.** params_sha256, eci_to_event and n_dropped_eci_to_event in every run file.
   - SHOWN present in a0/reach_check.py outputs: d7ba0dec..., false, 1,933 to 1,955.
   - SHOWN by grep, still missing eci_to_event and the dropped count: a0/route.py, a0/d16_checks.py, and a0/d13.py
     (the lived learning runner).
   - Any learning runner, including the section 5 harness, must carry all three, and must refuse to run a D16-based
     version unless eci_to_event is false.

## 7. What it cannot claim

- **It is a set-4-only measurement.** Sets 1 to 3 do not learn in the harness. It says nothing about pair STDP at a
  cap of 3, the set-1 sparsening, set-2 loop growth, or similar-pair and route-neighbour false detection.
- **The plant stands in for BTSP.** It is planted at the declared BTSP size and decayed on a schedule. No BTSP rule,
  plateau probability (departure b) or cap 3 (departure a) exists yet.
- **Narrow scope.** World 1 only, one pair planted at a time, 5 seeds, aged 2 days only. Erosion past age 2 (relevant
  under M4-like deferral and in the 48-day run) is not measured.
- **Wording.** "Detected" or "not detected" for a planted pattern. Never recall, memory or readable recall. It
  licenses nothing under D11 and is not a D10 record.
- **What a pass shows.** That M3 holds a cap-3 association's read through 2 lived days in this harness, not that M3
  is stable (that is the 48-day gate) or biologically shown. Escaping upward homeostasis is a declared modelling
  choice (section 2).
- **What a failure in arm C shows.** It cannot by itself separate erosion from the 2.02 margin (P about 0.40 of
  failing with no erosion). The paired comparison informs this; it does not change the verdict.
- **Not re-checked this session.** Bienenstock 1982, Frey and Morris 1997, and any persistence-over-days claim for
  BTSP fields. Before declaration, check every citation in section 2 against its paper. Hengen 2016 rests on the
  abstract only.
