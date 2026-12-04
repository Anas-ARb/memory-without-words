# A0b review: the per-cue 5% CA3 floor and what may gate the pipeline

Neuro-auditor, 2026-10-31. Review only. No run, no world generated, no code, config, brain or git state changed; this
file is the only write. World-1 recall stays sealed: nothing under results/a0_cloud/results/a0/sealed/ was opened, and
no recall field was read (the guard file's t4 per-place r spread key was not read either). No key used; no email or
personal data sent to any service (Europe PMC REST and NCBI efetch/PMC pages, anonymous requests only).

Inputs read: audits/2026-10-31_stage_a0_plan.md (sections 1.6, 1.7, 2.3, 3), DEVIATIONS.md D6 to D6h and D7,
TUNING_LOG.md (last entry, A0 world-1 pipeline STOPPED), TESTS_DECLARED.md (test 7 row), a0/guards.py, a0/score.py
(guards, recall_run, core verdict, pipeline), cpm/circuit.py POP (CA3 = 800 cells), audits/2026-10-29_tests_review.md
item 10. Guard data: results/a0_cloud/results/a0/w1_pipeline_guards.json (G1 and G2 fields only) and
w1_s101_main.log (per-day G1 lines).

## Verdict in short

- **(a) The per-cue 5% floor belongs to test 7's stability claim, not to A0's storage claim as an absolute gate.** In
  CA3 of rats the fraction of cells active in one environment is about 14% on average and ranges from 3% to 32% across
  rooms and animals (Alme et al. 2014, verified full text). 4.5% to 4.625% per cue is inside that range, and the model's
  per-cue reading (a 300 ms window) is stricter than the biological per-session reading. On world 1 the low cues sit in
  a code that is cue-driven (no-cue 0%) and more selective than the control (margin 0.84 against 0.50), the opposite of
  a silent code. A floor still has a job in a storage test, but the job is asymmetric: in states whose expected result
  is "recall is lost" (control, L0, L2, resets, 8b) a quiet state could fake that loss, so 5% should stay there; in the
  intact state and L1 a weak cue can only cost recall, which the recall test itself measures. **Recommend A0b: per-cue
  floor 3% (24 of 800 cells, the lowest per-room CA3 fraction Alme reports) in G1 and in G2 for intact and L1, with the
  mean over cues held at 5% to 30%; 5% to 30% per cue kept for every loss-expected state; the test 7 per-cue reading
  reported every day.**
- **(b) A report-only state should not stop the pipeline.** In the A0 worlds the code already gates only what it should
  (score.py: a failed state is "not shown"; the core needs intact G2 of main and control, and L0 and L2 recall). Only
  the world-1 pipeline line "all states must pass G2" lets L1 stop everything. **Recommend A0b: the pipeline stops on G1
  (main or control) or on G2 in main intact, control intact, L0 or L2; G2 in L1, the per-set resets and 8b on recall is
  reported and makes only that state "not shown".** The main risk of this (losing L1 hides an excitability share of the
  memory) is closed by one added claim rule, given in the text below.
- **A rerun under A0b is honest only as "attempt 2".** It can be a confirmatory storage test on the five D6h worlds
  (never run, recall never seen, recall thresholds unchanged). It cannot claim that A0 as first declared passed, cannot
  use world 1 as evidence, cannot say the new floor was chosen blind (it was chosen knowing world 1 clears it), and does
  not touch test 7, which D4b still fails.

## 1. The guard data (world 1, seed 101; no recall)

CA3 has 800 cells, so one cell is 0.125 points: 5% = 40 cells, 4.875% = 39, 4.625% = 37, 4.5% = 36, 3% = 24.

G1, main, weakest of the 24 guard place cues per day: 6.0, 5.75, 5.75, 6.125, 4.625%. Mean cue: 8.88, 7.77, 7.49, 7.67,
7.27%. No-cue 0% every day. Day 5 trips on one cue (place 23, 37 cells). Theta at bound 0, 0, 0, 1.5, 2.75%.

G2 per state (weakest cue, mean cue, no-cue, selectivity margin, dissimilar-pair CA3 overlap):

| state | role | weakest | mean | no-cue | margin | dissimilar overlap | G2 |
|---|---|---|---|---|---|---|---|
| main intact (L 4) | core | 5.25% | 7.64% | 0 | 0.840 | 0.024 | pass |
| control intact (L 5) | core | 8.50% | 10.45% | 0 | 0.504 | 0.097 | pass |
| L0 weights reset | core | 10.00% | 12.13% | 0 | 0.475 | 0.102 | pass |
| L2 changes shuffled | core | 11.13% | 12.45% | 0 | 0.497 | 0.103 | pass |
| L1 theta reset | reported | 4.50% | 6.40% | 0 | 0.814 | 0.045 | fail (cues 4, 19 at 4.50%, 8 at 4.875%) |
| reset set 1 | reported | 9.88% | 11.93% | 0 | 0.485 | 0.097 | pass |
| reset set 2 | reported | 5.25% | 7.74% | 0 | 0.818 | 0.024 | pass |
| reset set 3 | reported | 5.38% | 7.53% | 0 | 0.818 | 0.023 | pass |
| 8b on recall | reported | 5.50% | 7.61% | 0 | 0.839 | 0.025 | pass |

What the numbers say (confirmed from the data): learning made the CA3 code sparser and more distinct at the same
time. Learned against control: mean cue 7.64% against 10.45% (2.81 points lower), dissimilar overlap 0.024 against
0.097, margin 0.84 against 0.50. Removing or scrambling the learned weights (L0, L2) brings the fraction back up to 12%
and the margin down to 0.48 to 0.50. Resetting theta (L1) lowers the mean by 1.24 points (7.64 to 6.40%), so the learned
excitability was propping up the weakest cues, which is what a homeostatic rule does. Every state has no-cue 0%, no
seizure, no event cells globally on. Nothing here looks like a silent or background code.

Inferred, not confirmed: the falling mean over days 1 to 5 (8.88 to 7.27%) is a drift of D4b, and it would continue;
it is the test 7 problem already on record (per cue 4.875% on day 38 in D4b's 48-day run).

## 2. (a) Does a per-cue 5% floor belong in a storage test?

### 2.1 Biology: how much of CA3 is active in one place

| Source | Check | What it says | Reading |
|---|---|---|---|
| Alme, Miao, Jezek, Treves, Moser, Moser 2014, PNAS 111:18428, PMID 25489089, PMC4284589 | full text read (PMC page) | 11 rooms, 342 CA3 cells including cells silent in behaviour. At 0.10 Hz threshold, probability a cell is active in a given room 0.14 (1.49 rooms per cell); "range across rooms and rats: 0.03 to 0.32"; 39% silent in all 11 rooms; 30% active in one room | per-environment fraction, 15-min session, cells sampled including silent ones |
| Vazdarjanova and Guzowski 2004, J Neurosci 24:6489, PMID 15269259, PMC6729865 | full text read (PMC page) | Arc catFISH: context representation "more sparse in CA3 (about 18%) than in CA1 (about 35%)" | whole population (imaging), per 5-min epoch |
| Mizuseki, Royer, Diba, Buzsaki 2012, Hippocampus 22:1659, PMID 22367959, PMC3718552 | full text read (PMC XML) | linear track: "only 20% of CA3 pyramidal cells" had well-defined place fields (about half in CA1); open maze 37.9% with rate and coherence criteria | among spike-sorted (active-biased) cells, so an upper estimate |
| Thompson and Best 1989, J Neurosci 9:2382, PMID 2746333 | abstract only (full text not served) | nearly two thirds of pyramidal units isolated under anaesthesia were silent in behaviour; many place cells fire in one environment and are silent in others | region mix not stated in the abstract; supports that recording-based fractions overstate activity |
| Karlsson and Frank 2008, J Neurosci 28:14271, PMID 19109508, PMC2632980 | abstract read (full text not served as XML) | "less than half" of CA1 and CA3 cells active in an environment; sparsening with familiarity is in CA1, "not evident in CA3" | CA3 activity level does not fall as a place becomes familiar |
| Mankin et al. 2012, PNAS 109:19462, PMID 23132944 | abstract only | CA3 population patterns "highly reproducible" over hours to days; CA1 drifts | rat, repeated sessions |
| Hainmueller and Bartos 2018, Nature 558:292, PMID 29875406, PMC7115829 | full text read (PMC XML) | head-fixed mice in VR: CA1 to CA3 representations context-specific "but continuously changing" over days (the CA3 window may include some CA2) | identity of active cells can drift over days |
| Leutgeb et al. 2004, Science 305:1295; Leutgeb et al. 2007, Science 315:961; Guzowski, Knierim, Moser 2004, Neuron 44:581 | abstracts only; **numbers not verified** | distinct CA3 subsets per room; new CA3 populations recruited as environments differ; CA3 discontinuous, CA1 graded | no CA3 percentage taken from these |

What this means for 4.5% per cue:

- The typical per-environment CA3 fraction is about 14% to 20% (Alme; Vazdarjanova and Guzowski; Mizuseki), and the
  spread across rooms and animals reaches down to 3% (Alme). 4.5% to 4.625% is inside the measured range, near its low
  end. It is not a biological outlier.
- The model's reading is "at least 1 spike in a 300 ms cue window". A per-moment reading counts fewer cells than a
  per-session reading (a cell with a field elsewhere in the room is counted by Alme but would be silent at this one
  cue). So the biological per-moment fraction is lower than the per-room figures above, and a per-cue floor of 5% in
  the model is, if anything, stricter than biology, not looser.
- The fraction varies several-fold by place in rats (0.03 to 0.32); the model's intact range is 5.25% to 11.5% (2.2x).
  Variation across cues is normal.
- Over days the evidence is mixed on cell identity (Mankin: stable; Hainmueller: drifting), but CA3 does not show the
  steady fall in activity with familiarity that CA1 shows (Karlsson and Frank). D4b's falling CA3 mean is therefore not
  the CA3 pattern; that is a stability defect, and it belongs to test 7.
- The project's own 5% edge: the tests review (2026-10-29, item 10) gives DG sources (2 to 4%) but I found no CA3
  source there for the 5% lower edge. It is a design band, not a cited biological minimum.

### 2.2 What the floor protects against in a storage test, and what already covers it

| Risk | Direction of error in A0 | Already covered by | Needs the 5% per-cue floor? |
|---|---|---|---|
| a cue too weak to retrieve anything, intact state | conservative: that place's true pairs count as misses, lowering test 1 hit and test 2 | the recall test itself (A0-1a, 1c, 1e) | no; a low floor is enough to keep a cue from being read on noise |
| a silent or background code (recall from noise, not the cue) | could fake a pass | background rule (no-cue <= half mean cue, cue minus no-cue >= 2.5 points; world 1: no-cue 0%), selectivity margin >= 0.30 (0.84), event cells not globally on, seizure items, shuffled labels at chance, false recall <= 0.10 | no |
| a dense, seizure-like code (everything recalls) | could fake a pass | the 30% upper edge, seizure items, false recall, selectivity | no (upper edge stays) |
| a quiet state whose expected result is "recall lost" (control, L0, L2, per-set resets, 8b) | could fake the claim: a silent control fakes "control fails", a silent L0 fakes "removing weights removes memory" | only partly: L0/L2/control fail is read against the same items, but nothing else requires that state to be as cue-driven as intact | **yes: keep 5% per cue there** |
| very sparse codes flatter separation measures (test 3, 6b lures) | could flatter reported tests | 3 and 6b are reported, not core; the plasticity-off value is printed beside them | a low floor plus the mean band is enough |
| a cue fully silent in a layer | either | G1 "silent_guard_cue" (sum = 0 in DG, CA3 or CA1) | no |

Conclusion for (a): in the intact state and L1 the absolute 5% per-cue floor protects nothing that the recall test,
the background rule and the selectivity rule do not already protect, and its failure direction is conservative. In
the loss-expected states it protects the core claim and should stay. In G1 during learning it is a stability item:
learning in a pathological regime (runaway, seizure, cap or bound pile-up, background firing) is already blocked by
G1's other items; one cue at 37 of 800 cells is not pathology. A low floor (3%) still blocks a truly collapsed cue,
and holding the mean over cues inside 5 to 30% keeps the code as a whole in the test 7 band.

Why 3% and not another number: it is the lowest per-room CA3 fraction in Alme 2014, the one study that samples silent
cells and many environments; it is above the background rule's 2.5 points; and it is 24 cells, well above one stray
spike. Honest note: it was chosen after seeing 4.5% and 4.625%, and any value from 2.5% to 4.5% would let world 1 pass.
The choice rests on the biology table, not on world 1, but a reader must be told world 1 was seen.

## 3. (b) Should a report-only state (L1) gate the pipeline?

What the code does now (confirmed, a0/score.py): in the A0 worlds, a state failing G2 gives "not shown (G2)" for that
state only (recall_run), and the core verdict's guard item needs G1 and intact G2 of main and control
(core, guards_ok); L0 and L2 being not shown fails A0-L0/A0-L2. L1 never touches the core there. Only the world-1
pipeline uses "every state passes G2" (pipeline, g2_ok = all states), so L1 stopped all 60 runs.

Recommendation: G2 should gate the pipeline only in the states whose recall decides the core verdict or validates it:
main intact, control intact, L0, L2. (The frozen 8b test is read on cues inside the intact state, so intact covers it.)
L1, the three per-set resets and 8b on recall are reported; their G2 is printed, and failing makes only that state not
shown. Reasons: (1) L1 is an acute manipulation of a homeostatic variable; its activity says nothing about whether the
intact, control, L0 or L2 states are valid. (2) L1 dropping under the floor is L1's own result (theta was supporting
weak cues), not a harness or physiology failure; stopping on it hides the very effect L1 exists to measure. (3) The plan
declared L1 "reported, not core"; letting it veto the whole study gives a report-only measure more power than any core
measure has in the A0 worlds.

What gating only those states would risk, and the remedy for each:

| Risk | Remedy in A0b |
|---|---|
| L1 not shown hides an excitability share of the memory, so "memory in synapses" is claimed when it is "synapses plus excitability" | claim rule: the words "stored in synapse strengths" without qualifier need L1 shown in at least 4 of 5 worlds and passing its prediction; otherwise the claim reads "synapses, excitability share not measured" or, per D6e, "synapses plus intrinsic excitability" |
| a reported state failing on world 1 warns that a core state may fail elsewhere | no remedy needed: core states still gate per world and count as fails there |
| reported states quietly dropped from tables | every state's G2 result and not-shown count printed in every table |
| predictions of per-set resets left "consistent" when not shown | not shown is reported as "not shown", never as consistent with the prediction |
| money spent on runs whose reported states are blank | accepted; owner's call |

With the A0b floor of section 2, L1 on world 1 would also pass G2 (weakest 4.50% >= 3%), so its recall would be read.
Both changes are still needed: the floor fixes the rule's biology, the gate fixes the rule's scope, and either can
recur on other worlds without the other.

## 4. A related gap found (not asked, flagged)

D6g item 8 pairs a main run with its control only if both froze at the same L. On world 1 the main fell back to L 4
and the control ran to L 5, so every paired comparison for that seed is "not shown" anyway. Any G1 fallback (from any
G1 item, not only the floor) blanks the seed's pairs. Proposed below as A0b item 5: the control is analysed at the main
run's L from its own saved end-of-day state. This favours neither side; it removes an inconsistency between the stop
rule's fallback and the pairing rule. The runner then needs a freeze and battery for the control at that L (a code
change, to be built and checked before any D6h run).

## 5. Proposed deviation A0b (exact text)

> ## A0b (2026-10-31, after the A0 world-1 pipeline stopped and before any run on the D6h worlds; no recall score
> read on any run; nothing tuned): per-cue CA3 floor by state role, pipeline gate on core states, paired L
>
> Record kept: A0 as declared in D6 to D6h stopped by D6f on the world-1 pipeline run (world 1, seed 101; G1 failed on
> day 5, weakest cue 4.625% < 5%; G2 failed in L1, cues 4, 8, 19 at 4.50%, 4.875%, 4.50%). That is the result of A0
> attempt 1 and is printed in every A0 table and report. A0b is attempt 2. A0b was written after seeing the G1 and G2
> guard data of that run and the neuro-auditor's review (audits/2026-10-31_a0b_floor_and_gate_review.md), without any
> recall data. Superseded: D6f's per-cue CA3 item (G1 and G2), D6f's pipeline stop sentence, D6g items 6, 7 (as below),
> 8 and 19 for the attempt-1 file. Unchanged: every recall threshold of D6 and plan 2.3, the circuit and its frozen
> parameter file (D6a), the D6h worlds and seeds, every other G1 and G2 item, the core verdict.
>
> 1. G1, every lived day, main and every control: each of the 24 guard place cues has a CA3 active fraction of at least
>    3% (24 of 800 cells) and at most 30%, AND the mean over the 24 cues is inside 5% to 30%. The frozen test 7 per-cue
>    reading (every cue inside 5% to 30%) is computed and reported every day, with the cues outside it; it does not
>    gate A0. A0 claims nothing about test 7 (D6 stands).
> 2. G2, CA3 per place cue, by the state's role: in the states whose expected result is loss of recall (plasticity-off
>    control, L0, L2, the three per-set resets, 8b on recall) every cue inside 5% to 30%, as D6f. In the main intact
>    state and L1, every cue inside 3% to 30% AND the mean over cues inside 5% to 30%. Every other G2 item unchanged.
> 3. Pipeline stop (replaces "if the world-1 pipeline run trips G1 or G2 at all"): stop before any run on the D6h worlds
>    if G1 (item 1) fails on any day in main or control, if any harness check fails, or if G2 fails in the main intact
>    state, the control intact state, L0 or L2. A G2 failure in L1, a per-set reset or 8b on recall is reported and makes
>    only that state not shown (D6g item 7); it does not stop the pipeline.
> 4. Claim rule for L1: the A0 storage claim may say "stored in synapse strengths" without qualifier only if L1 is shown
>    in at least 4 of the 5 worlds and its hit stays within 0.10 of intact there (D6e). If L1 falls by more than 0.10 the
>    claim reads "synapses plus intrinsic excitability" (D6e). If L1 is not shown in 2 or more worlds the claim reads
>    "synapse strengths; the excitability share was not measured". A not-shown state is never reported as consistent
>    with its prediction.
> 5. Pairing at a fallback L (replaces D6g item 8): when a main run is frozen at L = d - 1 by the stop rule, its paired
>    plasticity-off control is frozen and analysed at the same L from its saved end-of-day L state (G2 and battery at
>    that L); its later days are reported, not scored. Shuffled labels and 8c at seed 101 follow the main run's L the
>    same way.
> 6. Sensitivity column: every A0b table also shows which runs and states would have been not shown under the original
>    D6f per-cue rule and the core verdict computed under that rule. If the two verdicts differ, both are printed and the
>    report says the result depends on A0b.
> 7. Sealed files: the attempt-1 world-1 recall file (sha256 52e93bd4b9a8...) stays sealed; it is never used for any
>    claim, and if ever opened, only after the A0b verdict is committed, labelled "attempt 1, tuning world, not
>    evidence". The world-1 pipeline is rerun under A0b (world 1, seed 101, same circuit hash); its days 1 to 4 G1
>    records must equal attempt 1's exactly (a determinism check, a mismatch is a harness fault); its recall goes to a new
>    sealed file, read only as D6g item 19 says. Then the D6h worlds 12, 14, 18, 19, 22 run.
> 8. Nothing else changes; any further change is a new deviation, declared before the run it affects.

## 6. What a rerun under A0b can and cannot claim

Can claim, if it passes: on five worlds that have never been run (D6h, generated and committed before attempt 1, recall
never computed on them), with recall thresholds declared before any data and unchanged, under guard rules written
before those worlds ran, the storage result of A0 (memory formed online is held in the learned synapse changes, absent
without learning, removed by reset or shuffle). That is a confirmatory test of the storage claim, labelled "A0b,
attempt 2, mechanism only, synthetic data".

Cannot claim:
- that A0 as first declared passed; attempt 1 stopped by its own rules, and that stays the result of attempt 1;
- anything from world 1; it was seen, and A0b's floor and gate were set knowing world 1 clears them;
- that the 3% floor was chosen blind; it rests on biology, but any value from 2.5% to 4.5% would have passed world 1,
  and the report must say so;
- anything about test 7 or D4b's stability; D4b fails test 7 (bound by day 7, per cue by day 38) and its falling CA3
  mean (8.88% to 7.27% in five days, learned 7.64% against control 10.45%) is not the CA3 pattern in rats (Karlsson and
  Frank 2008); A0b moves that problem to where it belongs, it does not dissolve it.

How to keep it honest: the A0b decision rests only on guard data and the cited biology; world-1 recall stays sealed;
the D6h worlds have never been run; recall thresholds and circuit are untouched; the attempt-1 stop is printed beside
every A0b result; the sensitivity column (item 6) shows whether the verdict depends on the change. One residual bias
to state: A0b admits runs with weaker intact cues, which can only lower intact recall on average (a conservative
bias), while the loss-expected states keep the stricter floor, so the change cannot make a false storage pass easier
through the floor.

## 7. What went right

The guards did their job: the stop happened on stability data, before any recall was read, exactly as declared, and the
plan had named this risk in advance. The world-1 code is cleanly cue-driven (no-cue 0% in every state and day), learning
raised selectivity, L0 and L2 removed the learned structure as designed, and the plasticity-off control is not silent
(weakest cue 8.5%), so it cannot fake a "control fails".
