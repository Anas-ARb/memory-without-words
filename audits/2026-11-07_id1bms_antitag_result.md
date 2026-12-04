# Identity tests: few-ms timing (1b proper) and the anti-tag, declared properly (2026-11-07)

## Declared before any run (owner approved 2026-11-07: both, PC, 0 EUR; no model change)

**Runs (folder `results/w1c`):** three logger-only jobs, same command as w1a (r6a, g66, cap 12, no gate, live noise zig, world 1001, 5 days, rp, iltd, TC s3, pc1, cue30), seeds 115, 116 and 117. A new read-only coincidence logger is on (`A0_LOG_COINC=1`, `a0/q6b.py` and `a0/keep.py`; off by default).
- **PC memory:** 5.5 GB free, about 1.7 GB per job, so two jobs at once (115 and 116), then 117.
- **Expected wall time:** about 2 x 1,794 s (w1a) = about 60 min, plus about 7 min for a 1-day full-scale logger check first.
- **Bit identity:** seed 115 must equal S12 seed 115 in the result json (timing fields dropped), the percell file, and every keep array S12 has. Any difference stops both tests.

### Test 1b proper: few-ms timing

**Logged per raise:** pre spikes during the 300 ms plateau (wp); pre spikes within +/- 5 ms and +/- 10 ms of any post spike during the plateau (c5, c10); and the plateau ms covered by that +/- W mask (cov5, cov10), the chance baseline.

**Measures:** c5 / wp and c10 / wp (the coincident share), and the excess over chance, c5 / wp - cov5 / 300 (likewise for 10 ms). AUC with own-memory raises (same_memory_core) as positives, against same-visit other-memory raises (the declared comparison) and against across-visit false inputs (own_other_place + other_core), per seed.

**Kill line:** 1b is killed if every measure has AUC under 0.6 against same-visit raises on every seed. It survives only if the same measure reaches >= 0.6 on at least 2 of the 3 seeds.

| Prediction | P |
|---|---|
| 1b proper killed | 0.75 |
| Best same-visit AUC (any measure, any seed) between 0.45 and 0.65 | 0.80 |
| Median cov5 above 80% of the plateau (the post bursts fill the mask, leaving little room) | 0.50 |
| Seed 115 bit-identical to S12 | 0.95 |

### Anti-tag

**Rule under test:** a pre cell that plateaued for a DIFFERENT memory in the last N hours is less likely to be an own-memory input. The score is A = sum over the pre cell's plateaus for any memory h other than the post plateau's memory g, before this event, of exp(-dt / N), with N = 3 h. Same-event plateaus are excluded, as in the post-hoc finding. Only plateaus in the schedule log count.

**AUC_anti** is the probability that a false input's A exceeds an own-memory input's A (ties count half).

**Seeds:** 116 and 117 are the test seeds. Seed 115 is the discovery seed: reported, not counted.

**Primary line:** AUC_anti >= 0.6, own against across-visit false inputs, on both 116 and 117. Own against same-visit inputs is reported beside it.

**Controls (all must pass on both test seeds for the anti-tag to survive):**
- **(a) Position match:** AUC_anti computed within each encoding window (own and false inputs from the same window, so the same time and the same position in the visit and the day), pooled over windows weighted by pairs. Line >= 0.6.
- **(b) Own repeats:** a synapse cannot know the memory label, so a buildable rule would read any recent plateau. Two parts:
  - The label-free score (prior plateaus for any memory, N = 3 h) must give AUC_anti >= 0.6.
  - At the threshold A_any >= 0.5 (one plateau about 2 h ago or more recent), the rule must block at most 20% of own-memory raises.
  - Reported beside: the share of own-memory raises whose pre cell had a same-memory plateau within 3 h (the repeats the rule would hit).
- **(c) By day:** primary AUC_anti for days 2, 3, 4 and 5 separately (day 1 has few pairs). It survives only if no day with at least 100 own and 100 false inputs is below 0.5.

**Also reported, not lines:** N = 1, 6 and 12 h.

**If it survives on both seeds:** propose it as a candidate rule with the model change it needs. Do not build it.

| Prediction | P |
|---|---|
| Primary AUC_anti >= 0.6 on both 116 and 117 | 0.65 |
| (a) Window-matched AUC_anti >= 0.6 on both | 0.35 |
| (b) Label-free AUC >= 0.6 and own blocked at most 20%, on both | 0.30 |
| (c) No eligible day below 0.5, on both | 0.60 |
| Anti-tag survives everything | 0.15 |

**Amendment before the test seeds were read (after checking the code on the discovery seed 115):** the anti-tag AUC is the same for N = 1 to 12 h, and at N = 3 h the 0.5 threshold blocks only 6.6% of false inputs. So the separation comes from whether a cell has had an earlier other-memory plateau at all, not from how recent it was. Added as REPORTED, NOT A LINE: a label-free curve of own, false and same-visit inputs blocked at A_any >= 0.5, for N = 1, 3, 6, 12, 24, 48 and 120 h. This shows the trade-off between blocking false inputs and blocking a memory's own repeats across days. Lines, seeds and controls are unchanged.

**Also noted before reading the test seeds:** the label-bound "different memory" score is partly circular. False inputs are defined as cores of other memories, and cores are plateau cells, so a false pre cell has an other-memory plateau by definition, often an earlier one. Control (b), the label-free score, is the meaningful number for a buildable rule.

## Run notes

- **Seeds 115 and 116 ran on the PC** together (22:13 to 23:08, 55 min). The run wrapper's shell was stopped by Claude Code for low memory, but the jobs and the wrapper itself survived. Seed 117 started on the PC at 23:08, alone, with 5.4 GB free.
- **Server attempt:** a server launch for 117 was refused at the clean-export preflight (3.8 GB free, needs 4), with no server started. A second, chained launch was cancelled at 23:09:53 before it booted, to avoid a duplicate (hcloud: no servers). 0 EUR.
- **Bit identity: PASS.** Seed 115 equals S12 in the result json, run json, percell file, keep json and all 253 keep arrays S12 has. The w1c file only adds arrays. The local_est output for seed 115 is byte-identical to w1a.

## Result, test 1b proper (seeds 115 and 116; seed 117 cannot change the verdict)

**Summary:**
- **KILLED:** every measure is under 0.6 on both seeds against same-visit inputs. Survival needed >= 0.6 on 2 of 3 seeds for one measure, so seed 117 cannot reverse it.
- **Close to the line, and the same on both seeds:** the +/- 10 ms coincident count gives 0.588 and 0.598. Own-memory pre cells fire a little more often within a few ms of a post spike than same-visit other-memory pre cells do, but the effect is weak.
- **Against across-visit false inputs there is nothing:** 0.47 to 0.51.
- **Coincidences are rare:** the median coincident count is 0 in both groups. The +/- 5 ms mask covers a median of 11 of 300 plateau ms (cov10: 21 ms), so post spikes are sparse and the mask has room.

| Measure | Same-visit AUC, 115 | Same-visit AUC, 116 | Across-visit AUC, 115 | Across-visit AUC, 116 |
|---|---|---|---|---|
| c5 (count within +/- 5 ms) | 0.582 OUT | 0.592 OUT | 0.499 | 0.500 |
| share5 (c5 / plateau spikes) | 0.578 OUT | 0.592 OUT | 0.480 | 0.478 |
| excess5 (share5 minus chance) | 0.533 OUT | 0.551 OUT | 0.475 | 0.477 |
| c10 | 0.588 OUT | 0.598 OUT (at the line) | 0.503 | 0.505 |
| share10 | 0.584 OUT | 0.598 OUT | 0.484 | 0.484 |
| excess10 | 0.540 OUT | 0.558 OUT | 0.474 | 0.476 |

Own-memory raises: 10,714 (115) and 9,928 (116); same-visit: 1,837 and 1,847; across-visit: 25,066 and 24,184.

**Why the excess is lower than the raw count (checked):** posts receiving own-memory raises spike about twice as much during the plateau. The mean +/- 5 ms mask is 22.5 vs 11.2 ms (seed 115) and 22.3 vs 10.3 ms (116), while pre plateau spikes are the same (5.04 vs 4.74, 4.87 vs 4.89). So most of the near-line raw AUC is post activity, not pre to post timing. The timing-only part (excess5) is 0.53 to 0.55.

**Prediction scores (1b):**

| Prediction | P | Outcome |
|---|---|---|
| 1b proper killed | 0.75 | HIT |
| Best same-visit AUC between 0.45 and 0.65 | 0.80 | HIT (0.598) |
| Median cov5 above 80% of the plateau | 0.50 | MISS (11 of 300 ms, 3.7%) |
| Seed 115 bit-identical to S12 | 0.95 | HIT |

## Result, anti-tag (test seeds 116 and 117; 115 is the discovery seed)

**Summary:**
- **The anti-tag passes every declared line on both test seeds:** primary 0.833 and 0.822; (a) window-matched 0.826 and 0.804; (b) label-free 0.734 and 0.736 with 0.2 to 0.3% of own inputs blocked; (c) every day 0.748 or more.
- **What it really measures is freshness:** a label-free rule cannot tell "plateaued for a different memory" from "plateaued at all". Own-memory inputs mostly come from cells plateauing for the first time, because the schedule picks a new random set of about 21 of 560 ensemble cells at each encoding (1a: same-memory Jaccard 0.08). False inputs come from older cores of other memories. So the label-free signal is "prefer inputs from cells that have not plateaued before". That follows from how the model schedules plateaus, and may not be biology.
- **Seeds vary the network, not the life:** all three seeds live world 1001. Control (a) rules out event order within a window, but not this one schedule. A second world is needed.
- **The buildable (label-free) version has a steep trade-off.** The AUC is the same for N = 1 to 120 h (each cell has about one earlier plateau, so the ranking does not change). A threshold has to pick a window:

| Window N (label-free, threshold 0.5) | Own inputs blocked (116 / 117) | Across-visit false blocked | Same-visit false blocked |
|---|---|---|---|
| 3 h | 0.2% / 0.3% | 7.2% / 7.6% | 0.5% / 0.3% |
| 12 h | 4.0% / 3.9% | 30% / 30% | 2.7% / 2.5% |
| 24 h | 13% / 14% | 46% / 48% | 16% / 20% |
| 48 h | 44% / 46% | 75% / 77% | 59% / 61% |
| 120 h | 62% / 63% | 90% / 90% | 83% / 86% |

**The same-visit case, where the model fails, is barely blocked until about 48 h, and there own inputs are blocked almost half the time.**

| Seed | Primary, across (>= 0.6) | Same-visit | (a) window-matched (>= 0.6) | (b) label-free AUC (>= 0.6) | (b) own blocked at 3 h (<= 20%) | (c) lowest day (>= 0.5) | Passes |
|---|---|---|---|---|---|---|---|
| 115 (discovery) | 0.825 | 0.885 | 0.835 | 0.727 | 0.4% | 0.767 (day 2) | all |
| **116** | **0.833 IN** | 0.890 | **0.826 IN** | **0.734 IN** | **0.2% IN** | **0.748 IN** | **all** |
| **117** | **0.822 IN** | 0.891 | **0.804 IN** | **0.736 IN** | **0.3% IN** | **0.756 IN** | **all** |

By day (primary), 116: 0.748, 0.825, 0.915, 0.849; 117: 0.756, 0.810, 0.900, 0.809 (days 2 to 5, every day over 680 own and 2,300 false inputs). Own inputs with a same-memory plateau in the last 3 h: 0.1% on every seed.

**1b on seed 117:** best same-visit AUC is 0.553 (c10). Still killed.

**Prediction scores (anti-tag):**

| Prediction | P | Outcome |
|---|---|---|
| Primary >= 0.6 on both | 0.65 | HIT |
| (a) window-matched >= 0.6 on both | 0.35 | HIT (0.826, 0.804) |
| (b) label-free and own blocked, on both | 0.30 | HIT |
| (c) no eligible day below 0.5 | 0.60 | HIT |
| Survives everything | 0.15 | HIT |

These predictions were too low. Seed 115 already showed the size of the effect, and the circularity noted before the test seeds made a pass likely; I under-weighted both.

## Candidate rule (proposed, NOT built; owner approval needed)

**Rule (label-free):** each CA3 cell keeps a slow plateau-history trace h. It rises at each of the cell's plateaus and decays with time constant N (lived time). At a Q6b raise, an input whose pre cell has h >= theta (before this event) is not potentiated, or potentiated less. No memory labels.

**What it changes in the model:**
- **New state:** one float per CA3 cell (8,000), updated at plateau schedule time on lived time.
- **Rule change:** one more condition on `pot` in `a0/q6b.py` `_update`, next to the existing MG and MM gate checks. This is the Python plasticity path, not the compiled spiking kernel.
- **Flag:** off by default and bit-identical when off, like `--memory-gate`.
- **Status:** MODEL-ASSUMPTION, a plasticity rule change.

**Before building, these need settling (in this order):**
1. **Does freshness reach the precision line?** A log-only estimate with the step 1a method: strict and adjusted precision at N = 12, 24 and 48 h on the w1c logs, against the oracle's 0.93. 0 EUR, seconds. The table above suggests the same-visit gain is small unless N is long.
2. **Is it the schedule?** One logger run on a second world (a different life). Without it, "freshness" may be a property of world 1001.
3. **Biology:** presynaptic history gating potentiation is not a standard form. Postsynaptic metaplasticity (a sliding LTP threshold after strong activity, Abraham and Bear 1996) is standard, but it acts on the post cell. A Sonnet literature check before any design.
4. **Cost to repeats:** a memory encoded again after more than N hours would lose its own repeat inputs (own blocked 13 to 14% at 24 h). Its effect on recall over days needs the full model, not logs.
