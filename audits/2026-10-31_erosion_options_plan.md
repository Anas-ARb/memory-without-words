# Erosion options between the D13 per-cell brake and M3 (neuro-auditor, text-only plan, no runs)

Scope: owner decision 2026-10-31, plan 1. Repo D:\PP\cell-place-memory-a0 at ab75298 (stage-a0). Read only; this
file is the only output. Every number is SHOWN (recomputed by me from the named json with the project venv) or
ESTIMATE. Sources: results/d17/77c57dc7.../w1_s10x_{C,N}.json (per_round, per_cell_days_4_5, battery_probes),
results/reach_check/77c57dc7.../ (D15 2.02, ev_ensembles), DEVIATIONS D13, D13b, D17, D17a, cpm/circuit_d13.py,
a0/d13.py, a0/d17_harness.py. Citations checked on PubMed records (E-utilities, no email, no key) on 2026-10-31.

## Verdict in short

- **Pick: O2, per-cell lift with a population (network) brake.** Each cell keeps the D13 Vogels rule for losing
  inhibition only (bounded at its start); the gain of inhibition is one shared term driven by the population rate
  against the population set point (mean of the frozen r0_i). No new free value: the shared term is the same Vogels
  rule applied to population means, same eta, same window.
- **How it avoids the ratchet:** M3 had no upward force anywhere, so rectified lifting drove population set 4 down
  and CA3i up. In O2 any population rise is returned by the shared brake, which has a two-sided restoring force at
  the population set point. The planted ensemble (12 of 800 cells) drives that brake by only 1.5%.
- **What it still risks (ESTIMATE):** a slow mirror windup. Needy cells (the event ensembles, already +0.9 mV above
  start after day 3 in arm N, SHOWN) keep the shared term rising by about 0.1 mV per synapse per day, and every
  ensemble gets that rise. Predicted ensemble erosion 2% to 8% of the increment, CA3i near D15's.
  **P(stop holds) about 0.4** (0.2 to 0.7).
- **Second, conditional only:** O3, arousal-segregated per-cell homeostasis (lift in wake, brake in sleep; Torrado
  Pacheco 2021). It is the best-sourced per-cell form, but it cannot be tested on this circuit. Sleep is 1.0 s per
  lived day against 72.4 s waking (SHOWN), so the brake would have 1/72 of the lift's time, and in practice it would
  be M3.
- **Measurement:** one gated arm (O2) in the D17 harness, five jobs, about 57 min PC, money 0. The stop is the read
  only: exact one-sided McNemar against D15's 2.02. The rate-inclusive inhibition and the population means are
  reported per round. If it holds, the D13-style 48-day stability gate must follow before any learning run.

## 1. What the D17 data say about the mechanism (SHOWN unless marked)

| Measure (days 4 and 5, 15 rounds) | Arm N (D13, ceiling 15) | Arm C (M3, ceiling 3) |
|---|---|---|
| Per-cell waking rate minus own r0, mean / median (Hz) | -0.01 / -0.02 | +0.06 to +0.10 / -0.05 |
| Cells above own r0 | 38% to 49% | 26% to 35% |
| Per-cell day spread of (rate - r0), sd (Hz) | 0.28 to 0.43 | 0.50 to 0.89 |
| Population set-4 mean, end of day 3 / 4 / 5 (mV) | 3.09 / 3.17 / 3.31 | 2.59 / 2.46 / 2.29 |
| Ensemble set-4 at plant (start of day 4) / freeze, mean (mV) | 3.89 / 5.32 | 2.39 / 2.29 |
| Ensemble (rate - r0) on day 5, mean (Hz) | +0.2 | +1.6 |
| CA3 / CA3i day rate (Hz) | 0.39 to 0.44 / 7.0 to 7.9 | 0.44 to 0.52 / 8.9 to 11.3 |
| CA3i during P read cues (Hz) (D15: 11.7) | 10.1 | 15.9 |
| Inhibition index vs D15 (set-4 mean x read CA3i), mean | +53% | +2.9% |

Readings:
1. **The D13 rule is a sound homeostat at the population.** In arm N the population error is about zero. The
   erosion is per cell: the learned excess at P is braked (ensemble +1.4 mV over days 4 and 5).
2. **The ensemble cells are needy before any plant.** In arm N, day 3 alone took them from 3.0 to 3.89 mV. So
   against D15's flat 3.0 reference part of the "erosion" is a day-3 circuit change and not loss of the
   association. The design in section 4 separates the two.
3. **The ratchet in M3 is a reflecting barrier plus a loop.** Cells needing more than 3.0 mV are pinned at the
   ceiling and run above r0 (about 30%). Their excess raises CA3 and so the feedback-driven CA3i. The other cells
   lift. Synapses at the barrier also diffuse below it under spike-level noise (needy ensembles read 2.6 to 2.95, not
   3.0).
4. **The read follows the index per round.** Arm C: hit change against index change gives r = -0.75, a fit of -0.93
   - 6.9 x dIdx hits per round. Pooled with N, r = -0.82. In C an unexplained loss of about 0.9 hits per round
   remains beyond the index (ESTIMATE meaning: the proxy uses the population CA3i rate, not each cell's own
   interneurons).

## 2. Options

Free values are fixed before data from existing values or measured windows. A value that could only be chosen to
meet the 11.8% budget or the read counts as tuning and is rejected.

| | Option | Biological source (checked) | Free values, fixed how | Ratchet | Erosion by age 2 (ESTIMATE) | Main risks | Judgement |
|---|---|---|---|---|---|---|---|
| O1 | Symmetric bound around start, [0, 6.0] mV (mirror of the 3.0 mV floor distance) | None for a bound. A modelling form only | None (mirror of D13's floor) | None: N-like, about 2% of synapses would reach 6.0 by day 5 (N day-5 per-cell q95 5.1 to 5.5 mV, SHOWN) | 25% to 31%, as arm N | Fails the read like N (P hold < 0.02) | Rejected: it does not bite |
| O1b | Tight symmetric band [3 - d, 3 + d] | None | d. To protect the read d must be about 0.4 to 0.5 mV (0.97 mV drive budget / 1.93 to 2.4 mV drive per mV per synapse at 8 to 10 Hz) | Bounded by d | Under 12% by construction | It is homeostasis switched off outside +-d; losers lift only 0.5 mV | Rejected: d is chosen to pass |
| **O2** | **Per-cell lift, population brake.** w_ij = 3.0 + u_ij + g. u_ij: D13's Vogels update, clipped to [-3.0, 0] (lift only, M3's bound). g: one network scalar with dg = eta [ (Ybar - alphabar) at each CA3i spike / N_I + Xbar at each CA3 spike / N_E ], mean drift 2 eta rI tau (R - R0), clipped to [0, 12] | Population control of hippocampal firing: Slomowitz et al. 2015 (eLife 4:e04378, PMID 25556699; culture; "global homeostatic mechanisms ... without achieving local homeostasis at the single-neuron level"). GABAergic synapses set by the activity of surrounding neurons, not the cell's own: Hartman et al. 2006 (Nat Neurosci 9:642, PMID 16582905; developing culture). Per-cell upward recovery: Hengen et al. 2013 (PMID 24139038), 2016 (PMID 26997481). Hippocampal set point as a mean: Styr et al. 2019 (Neuron 102:1009, PMID 31047779). **Against:** Torrado Pacheco et al. 2021 (Neuron 109:530, PMID 33232655) find downward homeostasis around an individual set point in V1 in vivo | None new: eta 0.0616, tau 20 ms, R0 = mean r0_i (D13 window), the [0, 15] total range kept. Declared choices: additive g, population = all 800 CA3 cells, g bidirectional above 0 | **Avoided.** Any population rise is returned by g, and g has a two-sided restoring force at R0. Endpoint bounded: u in [-3, 0], g at most the needy tail's need. Risk of a slow mirror windup: g rises while needy cells run above r0. Time constant about 10 d = 1 / (1.42 mV per syn per day per Hz x 0.07 Hz per mV) | Own excess: 12/800 x 1.6 Hz = 0.024 Hz of population error, so under 0.5%. Shared rise over days 4 and 5, 0.1 to 0.3 mV per synapse x 30.2 x 8 to 10 Hz x 8 ms = 0.2 to 0.7 mV of drive, **2% to 8%** of 8.26 mV | Needy cells (13.5% of CA3 are event-ensemble cells) stay above own r0 (D13 item 9 winner path); windup over 48 days; it contradicts Torrado Pacheco 2021 for V1 | **Chosen** |
| O3 | Arousal-segregated per-cell homeostasis: lift in wake, brake in sleep, each against the own set point | Torrado Pacheco 2021: downward homeostasis "occurred during sleep, not during wake"; Hengen 2016: upward homeostasis promoted by wake. D13's present wake rule brakes in wake, which this paper contradicts | Brake sensor not fixed by the source: (a) waking error applied in sleep, or (b) sleep rate against a sleep r0 | (a) none; (b) effectively M3, because the brake gets 1.0 s of sleep against 72.4 s of wake per day (SHOWN, r0 record) | (a) as arm N, about 31% (the learned excess is in the waking error); (b) as arm C plus sleep-replay braking | Scaling eta by 72 for (b) is a free value and gives 4.4 mV steps, above the 3.0 mV start | Second, conditional: worth testing only after sleep is given real duration (S10c timing) |
| O4 | Interneuron-side set point: CA3 to CA3i drive scaled to hold CA3i at its days 1 and 2 rate | FS cells regulate with their own time course (Hengen 2013, "cell type specific"). The hippocampal source points the other way: more network activity strengthens excitation onto PV cells and raises inhibition (Chang et al. 2010, Nat Neurosci 13:1090, PMID 20729843) | A new set point and rate constant (window could be fixed as D13's) | Moves the ratchet into CA3. With M3 below it, the CA3i rise was the only brake left on needy cells. Two integral controllers on coupled variables can wind up against each other (control logic, ESTIMATE) | Read could hold for the wrong reason (index -15% to -25%, P hold about 0.65) while CA3 rates climb | 48-day gate likely fails (test 7 or per-cue 30% ceiling; P fail about 0.7). It also qualifies the owner's rule "interneurons are feedback-driven by the D4b rule" | Rejected |
| O5 | Set-4 updates gated by place, time or neuromodulatory state | Place: needs a field label (M6). Time: tags decay in under 3 h (Frey and Morris 1997, PMID 9020359; M4). Neuromodulation: the circuit has no such state, and no CA3 iSTDP gate was found | Gate window, label | Unchanged from the base rule | A novelty gate protects encoding, not ages 0 to 2 days. The excess is expressed at every familiar visit to P | New world variable with no source in this circuit | Rejected |
| O6 | Slower brake than lift, or a deadband | None for the factor. In the Vogels spike form the CA3-spike term is not an error sign: scaling it by 1/k moves the set point to 2k r0 / (k + 1). A true sign split needs a new per-cell slow rate estimate | k, the band, and the rate time constant | Bounded offset (cells sit above r0 by about the noise) | A band wide enough to protect the ensemble (+1.6 Hz day mean, SHOWN) is 4 to 6 times the ordinary per-cell sd (0.28 to 0.43 Hz), so it switches the brake off for nearly all cells | Two or three tuned values | Rejected |
| O7 | Saturating error sensor (brief place-locked bursts discounted against sustained excess) | Not found | The saturation rate | Depends | It is the only class that separates learned bursts from overactivity | No source | Rejected now; note for the literature |
| O8 | Accept erosion and read by disinhibition | Vogels et al. 2011 (PMID 22075724): memories "indiscernible from the background state but can be reactivated by external stimuli" | Changes the read, not the brake | | | Out of this plan's scope | Flag for the owner: erosion is the source rule's published function |

**Ranking.** O2 first, O3 second, and O3 only after sleep has real duration.
- O2 is the only option with no new free value that both removes the per-cell brake on learned excess and keeps an
  upward force.
- O1, O5 and O6 either do not bite or need tuned values.
- O4 trades the ratchet for CA3 runaway.

## 3. Why O2 avoids the ratchet, in steps (ESTIMATE logic, checkable in the run)

1. At equilibrium every non-needy cell sits at its own r0, through u.
2. Needy cells sit at 3 + g with u near 0.
3. g settles when the needy excess equals the floored deficit. Below R0, g falls, because it is bidirectional above
   0.
4. There is no state in which the population mean drifts while the population rate stays off R0. That is the M3
   signature (rate +0.09 Hz above r0 while set 4 fell 0.7 mV), and O2 forbids it by construction.
5. The planted ensemble's learned excess moves g by its share only (1.5% per ensemble), so its own brake is about
   67 times weaker than in D13. Its inhibition still rises with g.
6. Predicted day-5 values:
   - population set-4 mean 2.9 to 3.1 mV;
   - g 0.2 to 0.4 mV;
   - CA3 day rate 0.42 to 0.47 Hz, CA3i 7.5 to 9 Hz;
   - CA3i during read cues 11 to 12.5 Hz;
   - ensemble set 4 at the freeze 2.9 to 3.3 mV;
   - inhibition index against D15: -9% to +18%, central +3%.

## 4. Measurement design (reuses a0/d17_harness.py)

Fixed exactly as D17 and D17a:
- D16 (77c57dc7) plus run-time substitution; world 1, seeds 101 to 105.
- Days 1 and 2 shared, sets 1 to 3 held, set 4 at gain 0, r0 from waking plastic time.
- Day 3 with the option on and no plant.
- Per round, from a copy of the end-of-day-3 state: plant 2.41 at the start of day 4, schedule 1 + 1.41 x
  (1.02/1.41)^(age/2 d), exactly 2.02 at the freeze at the end of day 5.
- D15's battery; rounds from D15's run file; sleep gain 0; probes off.

Changes:
1. **One arm, O (= O2), gated.** D17's arms C and N are cited as SHOWN context and not rerun. Their per-round noise
   is not reproducible anyway, because the numba random state is not copied per round.
2. **The stop is the read only.** Paired cue-level exact McNemar against D15's 2.02 reading: 150 cues, same seeds,
   rounds and k. b = D15 hit and arm O miss, c = the reverse, p = P(X >= b) with X ~ Bin(b + c, 0.5). Fail if
   p < 0.05. No weight conversion is gated, and A1 is reported only. Integrity faults stop the run as in D17. Nothing
   is tuned or rerun to rescue a result.
3. **Report per round (not gated):**
   - Rate-inclusive inhibition onto the ensemble: per cell of ens(G), sum over its set-4 inputs of w_ij x r_j x
     tau_i (8 ms), with r_j the spike rate of interneuron j during the 10 P read cues of the aged state. This needs
     per-interneuron spike counts per probe, a logging addition only. Against D15 it is given in the population
     proxy, 3.0 x 30.2 x D15 read CA3i (D15 logged only the population rate). Arm O is given both ways.
   - Population set-4 mean per day (days 3, 4, 5), g per day, and u fractions at 0 and at -3.
   - CA3 and CA3i day rates, days 1 to 5.
   - Ensemble w at the plant and at the freeze, and the ensemble's (rate - r0).
   - ECi, loop gain intact/cut, and the run-file fields.
4. **Report-only pre-erosion read.** At the start of day 4, the 2.02 plant is read in the day-3 state: 3 battery
   states per job, entered and left under the existing state-hash checks. Paired against D15 it gives the day-3
   circuit effect, and against the freeze read it gives the days 4 and 5 erosion. It informs the stop and does not
   change it.
5. **Build checks:**
   - (a) With g frozen at 0, the seed 101 day-3 set-4 array equals arm C's exactly (day 3 is reproducible: D17
     review, mean 2.5923 in both launches).
   - (b) With the switch off, the result equals D16 and D13, bit-identical to arm N's day-3 state.
   - (c) A 1% dry run shows g's drift matching 2 eta rI tau (R - R0) within sampling error.
   - (d) D17's weak check (ii) is fixed: sets 1 to 3 are compared to plant_level(w0, scheduled level) before the
     reset, so that drift during lived days is caught.
   - (e) Days 1 and 2 equal D15s, as D17 (iii).
6. **New circuit version (D11)**, behind a switch whose default reproduces D16. Parameter hash recorded.
7. **48-day gate: yes, it must follow before any learning run if arm O holds.** The harness freezes sets 1 to 3, so it
   cannot show stability, windup or the winner path. The gate is D13 item 4 on D16 plus O2, world 1, seed 101, with
   these additions declared now:
   - g on day 38 reported;
   - at most 25% of u at -3 (the floor item, read on u);
   - CA3i at or under 60 Hz;
   - the per-cue 5% to 30% band;
   - test 7.

## 5. Predictions (ESTIMATE, written before any run)

Noise floor of the stop itself (my simulation, 20,000 draws: D15's 150 cue outcomes fixed, the rerun drawn per round
from a posterior on D15's k):
- **McNemar false fail against D15 with zero true effect: 2% to 30%, central about 15%.** The empirical-Bayes prior
  over the 15 rounds (Beta(0.69, 0.08), U-shaped) gives 2.4%. The Jeffreys prior per round gives 29.5%; it is the
  same model that gives D15's own A1 rerun 0.60 (0.599 recomputed).
- The test is far less margin-bound than A1, because 12 of 15 D15 rounds read 10/10. But it is one-sided against
  rounds at the ceiling, so a rerun can only lose there.
- With D17 arm C's index-to-hit slope (-6.9 hits per round per unit index) and no intercept, the same simulation
  gives P(hold) 0.98 / 0.85 (EB / Jeffreys) at index -5%, 0.61 / 0.26 at +5%, and 0.07 / 0.01 at +15%.
- It is optimistic: applied to arm C's measured index it gives 0.55 / 0.29, while C actually failed at p = 0.00024.

| Option | Ratchet (population set 4, day 5) | CA3i read (Hz) | Erosion of increment, days 4 and 5 | P(stop holds) |
|---|---|---|---|---|
| O2 (chosen) | none; 2.9 to 3.1 mV, g 0.2 to 0.4 | 11 to 12.5 | 2% to 8% | **0.4 (0.2 to 0.7)** |
| O1 mirror [0, 6] | none; about 3.3, N-like | about 10 | 25% to 31% | under 0.02 |
| O3 (b) in this circuit | as M3 | about 15 | about 0% | about 0.05 |
| O4 on M3 | CA3 rate rises instead | 11 to 12 | negative (gain) | about 0.65 on the read; 48-day gate fails, P about 0.7 |
| Rerun of D15 itself | | 11.7 | 0 | 0.85 (0.70 to 0.98) |

Further predictions for O2:
- the pre-erosion read loses 0 to 4 cues against D15;
- the freeze read loses a further 0 to 6;
- ECi at or under 48 Hz;
- loop gain at or under 1.5;
- the fraction of u at 0 is 25% to 45% (the needy cells).

## 6. Cost (PC; money 0)

- **D17 SHOWN:** 10 jobs, 720 to 771 s each, mean 734 s; two queues of 5 in about 61 min (5 x 734 = 3,670 s).
- **Per O2 job:** 734 x 1.05 (population term and logging, ESTIMATE) = 771 s, plus the pre-erosion read of 3 x 126 =
  378 s, gives 1,149 s.
- **Five jobs on two processes (3 then 2):** 3 x 1,149 = 3,447 s, **about 57 min**. Without the pre-read it is
  3 x 771 = 2,313 s, about 39 min.
- **Build checks:** 2 x (107 + 55) s for days 1 to 3 twice, plus a 1% dry run of about 30 s, gives about 354 s, about
  6 min.
- **If it holds, the 48-day gate:** 7,142 sim s x 0.48 to 0.51 wall s per sim s (SHOWN, D15) x 1.05 = 3,600 to
  3,820 s, about 1 h on one process.
- **Total:** about 1.1 h, plus about 1 h if it holds.
- **PC rules:** Below Normal, AION2 not running, Unreal closed.

## 7. What it cannot claim

- **Planted, not learned.** The association is planted, sets 1 to 3 are frozen, it covers world 1 and 5 seeds, and
  ages 0 to 2 days only. Nothing about BTSP, learned weights, other worlds, scale or ages past 2 days.
- **A pass is narrow.** It means the aged 2.02 read was not significantly worse than D15's frozen read (one-sided,
  15% false-fail floor). It is not stability (the 48-day gate is), not readable recall, and it licenses nothing under
  D11. The association is still at the readout cliff.
- **A failure does not separate the causes by itself.** It does not split the day-3 circuit change from erosion
  proper; the pre-erosion read informs this. It does not condemn the class: the windup rate is an ESTIMATE.
- **Biology.** O2's population brake rests on hippocampal culture evidence (Slomowitz 2015, Hartman 2006; abstracts)
  against in vivo V1 evidence for a per-cell downward set point (Torrado Pacheco 2021; abstract). It is a declared
  modelling choice, not a shown property of CA3.
- **The index is a proxy.** It is a proxy even with per-interneuron rates. Arm C showed a loss of about 0.9 hits per
  round that the index did not explain.
- **The probabilities are ESTIMATES.** Every probability here rests on 15 D15 rounds and on D17's 15-round slope.
