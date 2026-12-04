# D21 results review (neuro-auditor, 2026-11-01)

Scope: D21 (DEVIATIONS.md D21, with D18 and D20), version 98c46746..., commit 31c916d, branch stage-a0. Read only;
this file is the only output. Every number below was recomputed from the run files with an independent script
(thresholds, hits, McNemar, controls, extras, ECi, windows, decay), not taken from d21_record.json, unless marked.
SHOWN = recomputed from the json now. ESTIMATE = my arithmetic or inference.

## Verdict in short

- The primary, A1, the gates and every scored prediction recompute exactly. The record and the TUNING_LOG entry are
  correct on every number I checked.
- The gate in the kernel does what D21 item 1 says: both branches, set 1 only, only in visit windows with plateaus
  enabled, from onset (one 0.25 ms step late, harmless), reset at window start. The twin is bit-identical to D18's
  twin on all 252 probes of every seed. The single-cell check is a real test.
- The read-level miss is mine. I used one read/post ratio (0.93, taken from P 8 rounds). The ratio is lived decay
  toward w0 at tau 6 days, set by when each place was visited. P 8 is visited at 11.5 h and keeps 0.86 to 0.88 of
  its excess. P 6 and P 19 are visited near 18 h and keep 0.90 to 0.95. A smaller scaling step than I assumed adds
  about 0.03. ET at onset is not the cause: W at window end matched.
- Hit 0.58 is on the low side of the D15/D15s planted curve (about 0.71 expected at these levels) but inside the
  round-to-round spread. The log's "inside D18's original 0.52 to 0.69" is true in number but comes from two errors
  that cancel. It is not a confirmation.
- What D21 shows: with set-1 pair STDP off after the plateau, the pairing is still detected far above the twin, but
  it is not readable by the D10-style bar. ECi at read stays under 60 Hz. ECi in the event windows does not.

## Table of findings by severity

| # | Severity | Finding | Status |
|---|---|---|---|
| 1 | Medium | The read-level prediction used one read/post ratio for all places, but lived decay differs by visit time | My error; SHOWN cause |
| 2 | Medium | "Hit 0.58 sits inside D18's 0.52 to 0.69" reads as agreement, but the level was higher and the hit per level lower than that band assumed | Wording to change in any summary |
| 3 | Medium | ECi over event windows is still 79 to 124 Hz in B (twin 77 to 93) | Open item (D16 property), unchanged by D21 |
| 4 | Low | The ECi fall at read (max 106.9 to 50.6 Hz) tracks the weaker read; it is not an independent fix of ECi | INFERRED from coupling |
| 5 | Low | The similar-partner fall (72 to 31 of 100) is mostly the lower level on a steep readout, not a sharper code | ESTIMATE |
| 6 | Low | The fixed CA3i-before-onset metric is now computed correctly but mostly reports the window-start ramp | Report-only caveat |
| 7 | Low | The single-cell check's "after" sum starts on the onset step, which is still ungated; it passed with 0, so the one-step lag never mattered | Harmless; note only |
| 8 | Info | The window reset of plat_done is inherited from D18 and is not tested separately (the round ensembles are disjoint) | Code read; no defect found |

## 1. Primary, A1, gates, predictions (SHOWN, recomputed)

- **Primary.** BTSP hit and twin miss c = 87, the reverse b = 0, out of 150 paired cues. One-sided exact McNemar
  p = 0.5^87 = 6.46e-27. Detected above the twin. Confirmed.
- **A1 (reported).** Per seed 0.900, 0.433, 0.500, 0.767, 0.300. Mean 0.580. 1 of 5 seeds at or above 0.80. Fails,
  as predicted. Confirmed.
- **Per round hits (of 10).** P 6 rounds 10, 3, 5, 9, 0 (27 of 50); P 8 rounds 7, 9, 3, 8, 6 (33 of 50); P 19 rounds
  10, 1, 7, 6, 3 (27 of 50). Seed 105 P 6 reads 0 of 10 at level 1.864, higher than most rounds that read 7 to 10.
  Within D21, level and hit are uncorrelated (r = 0.06 over 15 rounds; the level range is only 0.08 wide).
- **Gates, every seed.** Status complete for both arms. Day-1 ECi B 16.1 to 22.3 Hz, T 11.1 to 16.0 Hz; CA3i B 9.4 to
  9.9 Hz, T 8.8 to 9.0 Hz (all under 60). Loop gain B 0.93 to 1.34, T 0.67 to 1.75 (under 2.0). Set 4 exactly 3.0 mV at
  the freeze. Largest set-1 weight at the freeze 2.82 to 2.86 x w0 in B (under 3), 1.93 in T. Run-file fields present.
  977 hash checks per B file. C3: accounting at most about 2e-14; BTSP 0 outside set 1 and on non-plateau cells.
  Set-1 STDP into ens(G) after the last onset bin: exactly 0 in all 15 windows.
- **Plateaus.** 12 of 12 ensemble cells, 0 non-ensemble, at most 1 per cell, in all 15 event windows. Onset median
  45.8 ms, 7 of 180 after 100 ms, maximum 860 ms. ET at onset 0.17 to 0.73, median 0.28.
- **Scored predictions (D21 item 7).** All seven scores are right:

| Prediction | Measured (SHOWN) | Score | Comment |
|---|---|---|---|
| EC(P) W end pre-scale 1.96 to 2.08 | 1.962 to 2.014 | MATCHED | at the bottom of the band; BTSP +0.952 to +1.023, STDP net -0.000 to +0.019 |
| After scaling 1.87 to 1.99 | 1.906 to 1.969 | MATCHED | upper half; the scaling step is -0.04 to -0.06, not my -0.08 to -0.09 |
| Read level 1.74 to 1.86 | 1.831 to 1.908 | MISSED (high) | 5 of 15 rounds above 1.86, all P 6 |
| A1 fails | fails (0.58, 1 of 5) | MATCHED | |
| Twin unchanged | bit-identical | MATCHED | a build check more than a prediction |
| CA3i in-window lower than D20 B | 15 of 15 (14.9 to 19.1 against 15.6 to 21.1 Hz) | MATCHED | small, -0.1 to -2.5 Hz |
| ECi in-window lower than D20 B | 15 of 15 (79.1 to 123.9 against 84.6 to 136.1 Hz) | MATCHED | small, -2 to -15 Hz |

The TUNING_LOG entry's numbers all match. The one change I ask for is in finding 2.

## 2. The gate, the single-cell check, the metric fixes, the ECi label

**Kernel against D21 item 1 (code read, cpm/circuit_d21.py):**
- *Both branches.* Pre-spike LTD is skipped when `plastic[k] == 1 and plat_done[post[k]]`. Post-spike LTP is skipped
  when `plastic[k] == 1 and plat_done[i]`. Correct.
- *Set 1 only.* Both tests require plastic == 1. Sets 2 and 3 and the set-4 iSTDP lines are untouched.
- *Only in plateau windows.* The kernel gets `gate = trig and self.gate`, with trig = plastic and bins and not
  trig_off. Probes (plasticity off), sleep, rehearsal and lived-time steps get gate false. The T arm has
  d20_trig_off true, so its gate is always false.
- *From onset.* plat_done is set in the BTSP block at the end of the onset step. Spikes in that same step were already
  handled ungated, so the gate starts 0.25 ms after onset. This is negligible.
- *Reset at window start.* `plat_done[:] = False` runs when trig is true, the D18 line unchanged. Between windows
  plat_done stays true, but there the gate is false. The data cannot test the reset separately, because the pair rule
  makes round ensembles disjoint. A reset failure would have stopped plateaus in a later window of a reused cell, and
  no such cell exists here.
- *C0.* check_c0 removes the "# D21 gate" lines and restores the signature line, then compares the text with
  _kernel_d20. main() refuses to run unless it passes, so every counted file implies C0 passed.
- *Twin bit-identical (SHOWN, my own compare).* For all five seeds, T's frozen hash, levels, day-1 rates and all 252
  probe records equal D18's twin exactly. This agrees with the record's C1.

**Single-cell check (results/d21_logs/check_cell.json) is a real test (SHOWN):**
- The post cell fires after onset, 225 spikes gated and 229 ungated.
- Pre-onset STDP is live: W at onset is 0.83 to 1.61 x w0, against 1.0 at the start, and is equal in both kernels.
- Ungated set-1 LTP and LTD after onset are 298.9 and 292.4 mV summed over 20 synapses. That is about 7.5 x w0 per
  synapse, the gross size D20 measured in the circuit. Gated, both are exactly 0.
- BTSP still acts after onset (37.9 and 34.1 mV).
- The five D19 BTSP anchors are reproduced with a maximum difference of 0.0.
- The one caveat is finding 7: the "after" accumulator includes the ungated onset step. It passed with exactly 0, so
  no set-1 spike fell in that step.

**Metric fixes.**
- *CA3i before onset.* It now divides by the bins actually counted (2 to 5 bins of 10 ms; None if onset is in the
  first bin). That is correct as declared. The values still jump within a round, for example 0.33 Hz with 3 bins
  beside 22.5 Hz with 4 bins (seed 101, P 8). So the early bins of a window are almost silent, and the metric mostly
  reports the window-start ramp (finding 6). Report it, do not interpret it.
- *STDP split at onset + 2 s.* Implemented from the first ens(G) onset. After onset + 2 s, set-1 STDP into EC(P) is
  exactly 0 in every window, as the gate requires.

**ECi label.** ECI_LINE now reads "max 106.9 Hz over the 146 detected P cues (mean 39.4, 22 of 146 above 60 Hz)". I
recompute D18's detected cues as n 146, max 106.94, mean 39.40, 22 above 60, and the other seeds' max 50.1 to 62.5 Hz.
D21's record uses detected cues only: n 87, mean 15.27. Over all 150 P cues the mean would be 10.43. The fix is applied.

## 3. Why the read level came out at 1.83 to 1.91, not 1.74 to 1.86

- **ET at onset is not the cause (SHOWN).** It is higher than D20's own prediction (median 0.28), but that was
  already inside my D21 band for W at window end, built from D20's measured ET. W end pre-scale matched, at the bottom
  of the band.
- **Scaling, about +0.03 (SHOWN).** Sum conservation took 0.043 to 0.056. I carried D18's 0.08 to 0.09, which was
  measured at W 2.4 to 2.6. A smaller excess is scaled less.
- **The read/post ratio, the main cause (SHOWN).** The read level equals the mean W at the freeze to four decimals.
  The ratio is lived decay, `w0 + (w - w0) exp(-t / 6 d)` (cpm/circuit.py decay), plus small later changes. The
  fraction of the excess kept at the freeze is:
  - P 8 (visited 11.5 h, about 18 h before the 06:00 freeze): 0.861 to 0.880, so read/post 0.93 to 0.94.
  - P 6 (visited 17.9 h, about 12 h before): 0.897 to 0.949, so read/post 0.95 to 0.98.
  - P 19 (visited 18.3 h, dwell 60 min): 0.902 to 0.936, so read/post 0.95 to 0.97.

  Pure decay over those gaps gives 0.88, 0.92 and 0.93 (ESTIMATE). That agrees within about 0.03; the rest is later
  sum conservation and sleep plasticity. My 0.93 was 2.16 / 2.33 from D18, the P 8 minimum over the P 8 minimum,
  applied to every place. With per-place ratios, the band would have been about 1.74 to 1.93 (ESTIMATE).
- **The miss is on P 6 only (SHOWN).** It has the highest ET at onset and the largest BTSP gain, and it was visited
  late. All 5 P 6 rounds exceed 1.86; no other round does.

**Hit against the D15/D15s curve.** The planted points are 1.61: 0.35, 1.8: 0.62, 1.9: 0.79, 2.02: 0.90 (SHOWN in
TUNING_LOG). Interpolated at each round's level, the curve expects a pooled 0.713 (about 107 of 150); D21 observed 87.
- Per round, observed minus expected is -0.13 (sd 0.32, t = -1.60 over 15 rounds); per seed, t = -1.23 over 5 seeds
  (ESTIMATE, rough tests, rounds not independent). So the hit is low for its level but inside the spread.
- On the curve, 0.58 sits at a planted 1.77, about 0.08 x w0 below the read level.
- Plausible reasons (INFERRED, not tested):
  - The lived pattern is uneven across inputs (per-input ET), while a plant is uniform; the read level matches only the
    mean drive.
  - Lived day 1 changes sets 2 and 3, other ensembles and excitability; a plant on w0 does not.
  - D15 used its own rounds, not the D18 pair list.
- D18's match to the curve (0.973 against 0.968 expected) was on the flat top, so it never tested the steep part.

## 4. Selectivity and ECi

- **Similar partner (SHOWN).** P 6 to place 7: 13 of 50 (D18 29). P 8 to place 9: 18 of 50 (D18 43). Pooled 31 of
  100 against 72. The place before the tavern (2): 0 of 50 (D18 1).
- As a share of the P read, the similar read went from 72 / 97 = 0.74 (P 6 and P 8 rounds) to 31 / 60 = 0.52. A
  partial-overlap cue carries less drive, and it falls off a steep threshold sooner when the trace is weaker. So most
  of the fall is level, not a sharper code (ESTIMATE).
- The similar place is also route_prev for P 6 and P 8. Route BTSP is positive for P 6 (+0.011 to +0.047) and
  negative for P 8 (-0.012 to -0.017), yet P 8's partner reads more. This points to the shared inputs, EC(sim) and
  EC(P) overlap, not the backward BTSP spread (INFERRED). The two are confounded by design.
- **Controls (SHOWN).** Control false, both cross reads and L0 are each at most 1 of 10 per round, and at most 1 of 30
  per seed (0.033). Twin 0 of 150.
- **ECi at read (SHOWN).** Detected cues: max 50.6 Hz, mean 15.3, 0 of 87 above 60 (D18 106.9, 39.4, 22 of 146). ECi
  at read follows read strength. Seed 101's strong rounds (ensemble 6.5 to 11.6 Hz) carry 40 to 51 Hz; rounds that
  barely read carry 3 to 9 Hz. So the drop comes with the weaker trace and is not a separate fix (finding 4).
- **ECi in-window (SHOWN).** B 79.1 to 123.9 Hz, against D20 B 84.6 to 136.1. The twin is 77 to 93 (D20 T, identical
  by C1). It stays above 60 Hz in every window: the logged D16 open item, unchanged.

## 5. What D21 shows and does not show

**Shows:**
- On world 1, seeds 101 to 105, with set-1 pair STDP off on a cell from its plateau onset to the end of that visit
  window, the three day-1 pairings are detected at a fresh day-2 06:00 read above a twin that reads nothing (87 against
  0).
- The window gain is then BTSP alone (about +1.0 x w0).
- At cap 3 that leaves the trace on the steep part of the readout: detected above the twin, not readable by the
  D10-style bar.

**Does not show:**
- Any aged read, interference from later days, or erosion: set 4 is inactive by rule on day 1 to 2.
- Anything beyond departures (a) cap 3 and (b) the deterministic one-plateau trigger.
- Anything beyond world 1 and the three common pairs.
- Anything on fresh seeds: 101 to 105 have been seen through D15 to D21, and the gate was chosen after D18 and D20 on
  these seeds, though on literature grounds.
- That the onset-to-window-end boundary is biological: it is an inference (D21 grounds).
- Anything on the open item of the CA1-fitted asymmetric rule applied to EC to CA3 (Li et al. 2024).
- Recall of any kind.

**What a failed A1 means here.** The pairing left a trace the readout separates from the twin on 87 of 150 cues, but
at its level the per-cue read is unreliable. Rounds range from 0 to 10 of 10, and only 1 seed reaches 0.80. It does not
mean the pairing was not learned. It does not show the readout bar is wrong. It does not license any recall wording.

**Next steps (reasonable, owner to choose):**
- (i) The Wmax 4.02 judgement, being written separately. Its bearing only: at the paper's cap, BTSP alone was
  estimated at about 2.6 x w0 at window end (review section 6, ESTIMATE). After decay that sits where D18's reads were
  readable. So under O5a the A1 outcome depends mainly on departure (a). That choice must rest on Bittner 2017's
  in vivo range, not on A1.
- (ii) Optional and report-only: a D15-style plant of the lived per-synapse W at the freeze, on w0 with no lived day.
  It would separate trace shape from lived-day context in the 0.58 against 0.71 gap. Cheap, similar to D15s.
- (iii) Fresh seeds and a fresh world before any claim beyond world 1.
- (iv) The two logged open items: ECi in event windows, and CA3 BTSP symmetry.

## 6. The sentence the project may write

"D21 (report-only; licenses nothing under D11; world 1, seeds 101 to 105, previously seen; set 4 inactive by rule;
departures a and b; one plateau per ensemble cell per visit window; set-1 pair STDP off on a cell from its plateau
onset to the end of that visit window): the three day-1 event-place pairings were detected at the fresh day-2 morning
read in 87 of 150 cues against 0 of 150 for the BTSP-off twin on the same cues (one-sided exact McNemar p = 6.5e-27),
and A1, reported as the readability bar, failed as predicted (mean 0.58, 1 of 5 seeds): the pairings are detected
above the twin but not readable by the D10-style bar. The window gain was BTSP alone (EC(P) W at window end 1.96 to
2.01 x w0, read level 1.83 to 1.91); the similar-partner read fell from 72 to 31 of 100, and control, cross and L0
reads stayed at most 1 of 10 per round. ECi during detected read cues reached at most 50.6 Hz (mean 15.3, 0 of 87 above
60 Hz; D18 106.9 Hz), while ECi over event windows stayed 79 to 124 Hz (twin 77 to 93 Hz), an open D16 property. Of 7
scored predictions 6 matched; the read level missed high because lived decay differs by visit time. Nothing is said
about aged reads, erosion, other worlds or fresh seeds."

Replace the log's "Hit 0.58 sits inside D18's original single-plateau prediction" with: "Hit 0.58 is below the D15/D15s
planted curve at these levels (about 0.71 expected) but within the round-to-round spread."

## 7. What was done right

- The single-cell gate check ran first, and it is live (spikes, pre-onset STDP, nonzero ungated terms).
- The twin is bit-identical on every probe, and the gate is inert by construction outside plateaus.
- Both D20 metric fixes and the ECi label fix are in.
- The predictions were declared before the run and scored honestly, including the miss.
- The primary is unchanged from D18.
- Run cost: 10 jobs in 240 s wall; CPU 1,141.6 s for B plus 782.0 s for T = 1,923.6 s, about 32 CPU-min (SHOWN wall
  times). Money 0, as estimated.
