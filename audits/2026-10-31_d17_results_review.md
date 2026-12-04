# D17 results review (neuro-auditor, before any claim is written)

Scope: D17 with D17a on D16 (77c57dc7), world 1, seeds 101 to 105, arms C (M3, istdp_wmax 3.0) and N (15.0).
Read only. Every number is SHOWN (recomputed by me from the named json) or ESTIMATE. Scripts were run from my
scratchpad with the project venv on the run files in results/d17/77c57dc7.../, results/reach_check/77c57dc7.../ and
results/d17_logs/. File hashes match results/d17_logs/sha256.txt (d17_record.json a8e74070...). No world-1 sealed
recall file was opened.

## Verdict in short

- **Stop (1) fails in arm C, as the builder says. Departure (c) as M3 fails under the declared rule.** Every number
  in the TUNING_LOG entry recomputes exactly.
- **The harness implements D17 items 1 to 3 and D17a.** I found no bug that could make the arm C drop by itself. At
  the freeze, the only state that differs from D15's 2.02 state is the set-4 weights. One check is weak: check (ii)
  is close to tautological. That does not change the verdict.
- **The causal reading is right in direction and wrong in one detail.** More inhibition reaches the ensembles that
  lost read, through a CA3i rate rise. But the weights were not "unchanged": under M3 the ensemble's set-4 weights
  fell 24% below D15's 3.0 mV. The pooled net inhibition is about equal to D15's. The loss comes from the spread
  across rounds, together with a read that cannot gain above 10 of 10. So a pooled mean conversion would miss it
  even with the rate route included.
- **Declared consequence:** S10c's first step is next. S10c carries the set-4 rule unchanged, so the erosion is
  carried unresolved.

## 1. The two stops, recomputed (SHOWN)

| Arm | Hit (150 cues) | D15 same cues | b (D15 hit, arm miss) | c (reverse) | One-sided exact p | Stop (1) | Lost increment, pooled mean of 15 rounds (per-round range) | Stop (2) under 11.8% | A1, reported (mean; seeds at or above 0.80) |
|---|---|---|---|---|---|---|---|---|---|
| C | 118 | 135 | 20 | 3 | 0.000244 | FAIL | -3.10% (-15.5% to +13.8%) | holds | 0.787; 3 of 5 (0.90 0.97 0.63 0.90 0.53) |
| N | 54 | 135 | 83 | 2 | 9.5e-23 | fail | 31.1% (-32.3% to +78.7%) | fails | 0.36; 0 of 5 |

- The fixed 8.26 mV denominator gives -3.0% (C) and 30.8% (N).
- Every round counts in both arms and in D15.
- Report-only measures:
  - control false: at most 0.033 per seed (0.0 in C);
  - L0: at most 0.033;
  - cross reads: at most 0.033;
  - loop gain intact/cut: at most 1.501 (C) and 1.24 (N);
  - ECi day rate: at most 47.6 Hz (C) and 42.6 Hz (N);
  - eci_to_event false; n_dropped_eci_to_event 2057.
- The builder's numbers are all confirmed: 118/150 vs 135/150, 20 vs 3, p 0.00024, -3.1%; 54/150, 31.1%.

**Clustering check (mine, not the declared test).** The declared McNemar treats the 150 cues as independent, but cues
inside a round share one state. The result survives at the coarser units too:
- Rounds: 7 lower, 1 higher, 7 tied; one-sided sign test p = 0.035.
- Seeds: all 5 lower (-3, -1, -6, -2, -5 hits); p = 1/32 = 0.031.

So the stop (1) failure is not an artefact of counting cues as independent.

## 2. The harness against the declaration

| Item | Declared | In a0/d17_harness.py | Judgement |
|---|---|---|---|
| 1 | istdp_wmax 3.0 (C) and 15.0 (N) by run-time substitution; arm hash recorded | Set after days 1 and 2 (`h.c.p["istdp_wmax"] = ARMS[arm]`); run() reads p each call; arm_params_sha256 recorded (C 2de2052c..., N 2e8c8a86...) | Faithful. The arm C population set 4 never exceeds 3.0 (daily max 3.0) |
| 2 | Days 1 and 2 with sets 1 to 3 held (a = 0, homeostasis and decay off), set 4 at gain 0, r0 measured | a_plus = a_minus = 0, `c.homeostasis` and `c.decay` replaced; days 1 and 2 at 15.0 in both arms (gain 0, so the value is irrelevant) | Faithful. Check (iii) passed on all 10 jobs: day 1 and 2 rates are bit-equal to D15s, so the a = 0 plastic path behaves as plasticity-off |
| 2 | Day 3: set 4 on, no plant | live((3,)) | Faithful. The faulted first launch's day 3 equals the final run's (s101 C set-4 mean 2.5923 in both) |
| 2 | Plant 2.41 at the start of day 4 with D15's compensation; re-planted from w0 at every lived advance at 1 + 1.41 x (1.02/1.41)^(age/2 d); exactly 2.02 at the freeze | set_plant resets sets 1 to 3 to w0 and calls RC.plant_level; the schedule replaces c.decay with t0 = 3 x 86400 s; 23 schedule updates per round; freeze sets 2.02 | Faithful |
| 2 | Cap raised to 3 x w0 for sets 1 to 3 only | `wcap[plastic > 0]`. Set 4 is selected by pre/post (inh4), not by the plastic label, so it is not affected; set-4 sums change in both arms, so set 4 is not reset by set_plant | Faithful |
| 2 | D15 battery: mapping cues, aged state and its L0 (sets 1 to 3 at w0, lived set 4 kept), 100-cue baseline, G2 set, 10 P, 10 P', 10 loop-cut | Same calls as RC.battery; per-round probe counts recomputed (100 + 24 + 12 + 10 + 10 + 10 + 1 per state) | Faithful |
| D17a | Rounds from D15's run file; day-3 draw reported only | As declared. The first launch stopped at the round check on day 3, with no day 4 or 5 data (launch1_faulted logs) | Faithful. Reading the rounds from D15 is what stop (1)'s pairing needs anyway |
| check (ii) | Sets 1 to 3 at the freeze equal plant_level(w0, 2.02) | Compared right after set_plant(2.02), which first resets sets 1 to 3 to w0 | **Weak (by construction).** It recomputes the same function, so it cannot detect drift in sets 1 to 3 during days 3 to 5; the reset erases any drift. Risk is low: no route of change remains with a = 0, and the bit-equal days 1 and 2 show none there. It confirms the frozen state; it does not confirm the lived days |
| check (iii) | Days 1 and 2 rates equal D15s | Exact equality of ca3, ca3i, ca1, dg, ev | Passed |

**Could any harness detail produce the arm C drop?**
- **Deepcopy per round.** Each round lives days 4 and 5 from a copy of the end-of-day-3 state. The numba global
  random state is not copied, so noise differs between rounds. This adds noise but no bias.
- **Probe noise differs from D15.** The cue noise in D17 is not D15's realisation, so pairing by k gives no variance
  reduction. Under the null (the same per-cue hit probability), losses and gains are exchangeable, so b and c are
  symmetric. Independent noise cannot produce 20 against 3 in expectation.
- **The state at the freeze.**
  - Check (ii) and the reset fix sets 1 to 3, and set_plant's checks give set 2 at w0 in every state.
  - Theta is retired at 0 (D13).
  - alpha acts only when eta4 > 0, which is 0 in probes, and pbar is reporting only.
  - So the dynamic state at read differs from D15's 2.02 state only in the set-4 weights, over the whole CA3 and not
    only the ensemble. The drop is caused by the lived set-4 state (SHOWN by elimination, given the code).
- **Schedule and rehearsal.** With a = 0, rehearsal and sleep replay move no set 1 to 3 weight. Sleep gain for set 4
  is 0.
- **Thresholds.** The p99 thresholds are equal on average (0.189 in all three).

No bug found that could manufacture the result.

## 3. The causal reading, tested

All values are means over the 15 rounds (SHOWN). "Inhibition index" = set-4 mean per synapse on the ensemble at the
freeze x CA3i rate during the P cues. It is a proxy: it uses the population CA3i rate, not each cell's presynaptic
interneurons.

| | D15 2.02 | Arm C | Arm N |
|---|---|---|---|
| CA3i during P read cues (Hz), mean (per-round range) | 11.7 (10.1 to 14.6) | 15.9 (14.0 to 19.7) | 10.1 (9.1 to 10.9) |
| CA3i day rate, days 4 and 5 (Hz) | 7.56 to 8.62 | 8.85 to 11.3 | 7.02 to 7.93 |
| CA3 day rate, days 4 and 5 (Hz) | 0.41 to 0.47 | 0.44 to 0.52 | 0.39 to 0.44 |
| CA3 during P cues (Hz) | 0.60 | 0.69 | 0.56 |
| Ensemble set-4 mean per synapse at the freeze (mV) | 3.0 | 2.29 (1.49 to 2.86) | 5.32 |
| Ensemble cells below 3.0 mV mean | none | 99.4% | 10% |
| Population set-4 mean (mV), end of day 3, 4, 5 | 3.0 | 2.59, 2.46, 2.29 | (3.09 on day 3), 3.31 on day 5 |
| Inhibition index | 35.0 | 35.9 (+2.5%) | 53.3 (+52%) |
| Ensemble drive intact / cut (spikes/s) | 210.4 / 171.2 | 196.5 / 157.1 | 81.0 / 78.1 |
| ECi during P cues (Hz) | 22.5 | 21.3 | 4.7 |
| Ensemble r0 / waking rate day 5 (Hz) | | 1.38 / 2.88 | 1.38 / 1.53 |

**Per round, arm C minus D15 (15 rounds):**
- Hit change against the inhibition-index change: r = -0.74.
- Cut-drive change against the inhibition-index change: r = -0.88, slope -5.3 spikes/s per unit, intercept -9.5.
- Hit change against the cut-drive change: r = 0.66 (the builder's figure).
- Hit change against the threshold change: r = -0.25.
- Hit change against the ensemble r0: r = 0.19.
- Hit change against D15's own cut drive (the margin): r = 0.45.

**Split by the ensemble's set 4 at the freeze:**
- Five rounds with ensemble set 4 under 2.0 mV: the inhibition index falls 35.1 to 29.0, cut drive rises 181 to 212,
  and hits go 49 to 50 (they are already at the ceiling).
- Ten rounds at 2.0 mV or more: the index rises 35.0 to 39.3 (+12%), cut drive falls 166 to 130, and hits fall 86 to
  68.

**What I conclude.**
1. Confirmed in direction. Arm C's CA3i is higher during the read (+36%) and across the days (+17%). This is the
   draft's declared M3 risk, realised.
2. Corrected in detail. The rise does not reach the ensemble "through unchanged weights". The ensemble's weights
   fell 24%, and the two nearly cancel when pooled (+2.5%). The read is lost in the rounds where the ensemble's own
   weights fell least, so the rate rise wins there. In the rounds where they fell most, the extra drive buys nothing,
   because those reads were already 10 of 10. The loss is one-sided because the read has a ceiling and a cliff
   (2.02 is near the cliff), not because inhibition rose on average.
3. Why CA3i rose (ESTIMATE, mechanism by logic plus SHOWN trends). M3's lift-only bound rectifies each cell's
   ordinary day-to-day rate fluctuation around r0:
   - below r0, set 4 falls;
   - above r0, set 4 is held at 3.0;
   - so the population mean ratchets down (3.0 to 2.59 to 2.46 to 2.29 mV over days 3 to 5), even though the mean
     CA3 waking rate is above r0 (0.62 against 0.53 Hz on day 5);
   - CA3 rises, and CA3i, which is driven by CA3 feedback (D4b), rises with it.
   The ratchet has no stop inside the rule, so I expect it to continue after day 5 (not measured).
4. Alternatives:
   - Probe noise is excluded by symmetry (section 2) and by the sign tests (section 1).
   - The 2.02 margin is an amplifier, not the cause. Weaker D15 rounds lost more (r 0.45), but 3 rounds at D15
     10/10 also lost (101 r3, 104 r3, 105 r2).
   - The ensemble r0 is a weak correlate (0.19).
   - Thresholds and ECi are unchanged on average.
   - The -9.5 intercept leaves a part of the cut-drive loss that the proxy does not explain (for example the CA3
     recurrent or interneuron mix). I do not name it.

**Confidence:**
- High that the drop is real and caused by the lived set-4 state.
- Medium-high that it acts through inhibition reaching the ensemble, rate times weight (15 rounds, a proxy measure).
- Medium on the ratchet as the reason CA3i rose.

## 4. Verdict under the declared rules, and the interpretation of stop (2)

- Declared rule: both must hold. Stop (1) fails (p 0.00024 < 0.05), and stop (2) holds (-3.1% < 11.8%). **Arm C
  FAILS.** Departure (c) as M3 fails, and S10c's first step is next (D17 item 3).
- The result stands as declared. Nothing is rescored, rerun or tuned.
- Stop (2)'s conversion is in question as a measure, not as a rule. It counts only the weight change since the plant,
  at the arm's own CA3i rate. So it misses:
  - (a) the rate route;
  - (b) the day-3 change before the plant.
- My post hoc, rate-inclusive form (ESTIMATE, not a stop): per cell, (w at the freeze x arm CA3i rate - 3.0 x D15
  CA3i rate) x 8 ms over the increment. It gives:
  - +4.1% pooled at read-cue rates, with 5 of 15 rounds above 11.8%;
  - -3.7% pooled at day rates.
  So even with the rate route included, a pooled mean passes. The failure is in the spread across rounds and in the
  read's ceiling. A pooled-mean weight or inhibition measure cannot stand in for the read itself.
- Arm N is not in question. Its index rose 52%, its weight-only loss is 31%, and its read collapsed (83 against 2).
  The unfixed erosion is real and large.
- Prediction scoring (D17 item 5):
  - arm N erosion 12% to 100% (31%): matched;
  - stop (2) fails in N: matched;
  - arm C erosion 0% to 5% (-3.1%): matched in direction;
  - stop (1) holds in C (P 0.85): missed. My draft named this risk ("CA3 and CA3i rates may rise") but priced it
    low;
  - arm C A1 (P 0.5): did not hold.

## 5. What a pass would have left, and what this failure does and does not show

**What a pass would have left.** An aged cap-3 association still at the readout cliff:
- D15's own 2.02 holds A1 on a rerun with P only about 0.60.
- A pass licenses nothing under D11.
- It is not readable recall and not stability.
- Given the ratchet, the 48-day gate would very likely have exposed drift (ESTIMATE).

**What this failure shows:**
- With no fix, set 4 erodes an aged planted association badly within 2 lived days (arm N).
- M3 removes the weight route on the ensemble but creates a population route: lift-only homeostasis ratchets
  inhibition down everywhere, raises CA3i, and costs the near-cliff associations more than it saves.
- Rate and weight must be read together. A measure that sees only one of them misjudges inhibitory homeostasis.

**What it does not show:**
- that departure (c) cannot be solved;
- that M1, M2 or M4 to M8 would do better or worse;
- anything about learned (not planted) associations, other worlds, or scale.

**For S10c.**
- S10c carries the set-4 rule's form and r0 window unchanged. Its BTSP associations raise the potentiated cells' rate
  at P in the same way, so arm N's erosion applies to them per cell, and M3 is not a carry that works.
- S10c's first steps (timing pilot, scope, amendments) do not depend on it. But no S10c learning run should be read
  for aged recall while departure (c) is open.
- Any later fix must be judged by the read itself (stop (1) form), with a rate-inclusive inhibition measure reported
  per round, not by a pooled weight-only conversion.

## 6. The sentence the project may write

"D17 (report-only; licenses nothing under D11): with the set-4 ceiling held at its 3.0 mV start (M3), an aged 2.02 x
w0 planted association read 118 of 150 cues against 135 of 150 on the same cues with set 4 frozen (D15), 20 losses
against 3 gains, one-sided exact McNemar p = 0.00024, so stop (1) fails and departure (c) as M3 fails as declared;
stop (2), which counts set-4 weight change only, held at -3.1%. Without the fix (arm N), set 4 cost 31% of the increment
and the read fell to 54 of 150. Under M3 the ensemble's set-4 weights fell, but population set 4 ratcheted down
(3.0 to 2.29 mV by day 5), CA3i rose by about a third, and the ensembles whose own weights fell least received more
inhibition and lost read. S10c's first step is next; S10c carries the set-4 rule, so the erosion is carried
unresolved."
