# What TC does in the harness, and how it compares with the consolidation literature (2026-11-07)

Code read directly; literature from `audits/2026-11-04_consolidation_literature.md`. Sleep was measured (`a0/sleep_weights.py`, `results/sleep_weights_i.json`, `_ii.json`; seed 115, 2 lived days, live noise, TC s3).

## 1. What the code does

**Where:** `a0/tc.py`. Capture `mark` lines 44 to 60; hook on the Q6b update 62 to 73; decay 86 to 98. Constants: `P_CAP` 0.30, `FLOOR` 0.20, `TAU_CAP_D` 42, `TAU_FAST_D` 1. Lived-time decay is called from `cpm/run.py:86` (`_advance`).

**When capture is decided:** immediately, at the plateau update, right after the plastic visit window in which the plateau fired. There is **no day boundary, no delay and no later step**. A kernel window runs; `q6b._update` sets synapses onto plateau cells to W = 1; TC compares weights before and after; every synapse that rose gets one draw at once.

**What is random:** one uniform draw per raised synapse, `u < 0.30`, from its own generator `[seed, 77, 3, event counter]`. It is independent of everything: the cell, the memory, how much the synapse rose, other synapses, the place, the day. It does not touch the model's noise stream.

**What each outcome does:**

| Marked | Target | Tau | Left after 1 day | After 4 days |
|---|---|---|---|---|
| Captured (30%) | start + 0.20 x the change | 42 days | 98% of the distance to target | 91% |
| Uncaptured (fast, 70%) | start | 1 day | 37% | 2% |
| Never raised by a plateau | start | 6 days (base decay) | 85% | 51% |

**Repeats:** a synapse raised again draws again. A captured synapse stays captured and its change is updated. A fast one can be captured on a later raise. A synapse already at W = 1 is not raised, so it gets no new draw.

**Lowering:** a plateau update that lowers a synapse clears its marks, and it returns to the 6-day decay.

**Decay timing:** decay runs at each visit for the lived time since the last, not at a day boundary. The lived hours of a night are applied at the next morning's first visit.

**Interaction with the normalisation (base i):** the sum normalisation scales marked weights but `delta` is not updated, so a captured weight pushed under its floor target is pulled back up. This is an artefact of how the two rules combine; no paper describes it.

**Set 4:** arm s3 keeps the IL 6-day restore. Arm s34 draws the same 0.30 on each iLTD step and uses the same two decays.

## 2. Does sleep change weights? Yes, but only through normalisation

Sleep is `cpm/run.py:197`: 1 s settle, then 20 s of noise-driven activity, both with plasticity on at half gain, recorded in 100 ms bins. **There is no replay of memories, no capture, no decay and no TC step in it.** About 3,600 to 3,900 CA3 spikes occur.

| Set | Base i, day 1 / day 2 | Base ii, day 1 / day 2 |
|---|---|---|
| Set 3 (CA3 to CA3), synapses changed | 103,062 / 218,530 | **0 / 0** |
| Set 3, largest change | 1.0% / 17.5% | 0 |
| Set 3, mean change | +0.014% / -0.017% | 0 |
| Set 1, synapses changed | 40,592 / 85,640 | the same |
| Set 2 and set 4 | 0 | 0 |

Since base ii has normalisation off for set 3 and nothing changes, that normalisation is the only thing moving set 3 in sleep. (Set 1 keeps its normalisation in both bases.) The STDP that plast_gain scales is switched off on these sets. So sleep records, plus one homeostatic adjustment that barely shifts the mean.

## 3. TC against the literature

| Mechanism | Literature (fact, tag) | TC | Verdict | Could it change a reported result? |
|---|---|---|---|---|
| **What decides capture** | Tag at the synapse + PRPs from a strong event in the same cell (F1408 VERIFIED) | Fixed 0.30 coin per raised synapse | **Simplified** | **Yes.** Share and pattern set own-core W (about 0.5), the main TC result. See competition, size |
| **Share kept** | 25% (F1410 VERIFIED), 30% (F1412 VERIFIED), 57% strong protocols (F1423, share DERIVED); 0 of 6 weak (F1421 VERIFIED) | 0.30 for all | **Simplified** | Yes, but bounded: at 0.57, W is only about 0.65 on paper (DERIVED), so no completion |
| **Timing window** | About 2 h before to 1.5 h after a strong event (F1408 VERIFIED); none at 3 h (F0231 ABSTRACT-ONLY) | None: capture is instant, every potentiation is at its own plateau | **Absent** | **Probably no in our runs.** All set-3 change comes from a plateau, and exposures are a day apart. It would matter for weak changes without a plateau, which we don't have |
| **Novelty or dopamine** | D1/D5 block stops capture; novelty works 1 h before to 15 to 60 min after (F1417, F1418, F1419 VERIFIED); about 2 x (F1485 DERIVED) | None. Salience gain affects eligibility, not capture | **Absent** | **Yes, moderately.** Bite and danger would capture at about 0.60: W about 0.65 (DERIVED), not 0.8 |
| **Sleep** | 5 h sleep deprivation stops capture at weak synapses (F1420 VERIFIED) | No role. Sleep only normalises (measured) | **Absent** | **Unknown.** No replay either; literature here is about weak inputs only |
| **Competition between synapses** | Spines on one branch compete for limited PRPs (F1410 VERIFIED) | None: draws are independent | **Absent** | **Yes.** Could change which cells keep strong inputs. Recruitment follows the count of strengthened inputs (0.45 to 1.0, measured), so uneven capture would matter |
| **Size of the change** | Small spines 55%, large 5% (F1412 VERIFIED) | Not used; every raise lands at W = 1 | **Absent** | **Possibly.** Our rule has no graded sizes |
| **Branch locality** | Barely any capture at 70 um on a branch, none on a sister branch (F1409 VERIFIED) | No branches: the whole cell is one unit | **Absent** | **Yes for the dendritic question,** no for TC as reported. On paper capture alone does not cluster (F1503 VERIFIED; MINE) |
| **Uncaptured decay** | Tau 0.7 to 1.0 d in vivo DG (F1422 VERIFIED); hours in slice and spines (F1411, F1414 VERIFIED) | 1 day | **Matches** in vivo DG | **Slightly.** At about 3 h, the day-4 fast share would be gone by day 5, about -0.03 W (DERIVED). DG, not CA3 |
| **Consolidated decay** | Tau 42 to 127 d, floor 10 to 24% (F1423 VERIFIED, DG); CA3 multi-day recurrent data NOT FOUND | 42 d to a 20% floor | **Matches** in form | No within 5 days: only about 9% decays |
| **What erodes kept changes** | Experience reverses LTP (F1424 VERIFIED), not the clock | Clock, plus clearing if a plateau lowers the synapse | **Simplified** | **No in 5 days,** yes for "memory lasts 6 days" and beyond |
| **Set-4 handling** | NOT FOUND for inhibitory capture; cross-tagging is excitatory LTD (F1407 ABSTRACT-ONLY) | s3: 6-day restore. s34: same coin (MODEL-ASSUMPTION) | **No source** | **Yes for s34.** Its false recall 14.6% and specificity gain rest on an assumption |

"Absent" or "simplified" is how all of this reads for CA3 specifically: nearly all these numbers come from CA1 or DG. CA3 tagging is NOT FOUND (F1428 covers AC-CA3 LTP only).

## 4. What matters most

- TC's central finding, W of about 0.5 being too low to complete, depends on a flat coin. The likeliest real changes are competition per cell or branch and salience. By paper arithmetic, neither average level reaches about 0.8, but they would change who keeps what, which a mean cannot show.
- TC tests **how much** is kept, not **which synapses**. That is its largest gap with the biology, and the measured dose-response says "which" matters.
- MINE: the normalisation and `delta` interaction in base i has no biological source. It is small but should be removed in any adopted form.
