# CA1 stage: design note (Item 34, 0 EUR, no run)

2026-11-10 18:30. CA3 is fixed at the reference arm L1 (audits/ca3_stage_status.md; CA3 stage closed by the review, with lines 7, 8 and 9 carried as documented limits). The survey of code, facts and notes is summarised here with file:line and fact ids. Every CA1 addition is a Python flag, off by default and bit-identical when off. **No kernel change is needed for the first test.**

## 1. What CA1 is in the model today
- **Population:** 400 CA1 pyramidal cells and 50 CA1i interneurons (cpm/circuit.py:38). S10c does not scale CA1 (circuit_s10c.py:25-28).
- **Inputs, all fixed (plastic = 0; circuit.py:134-137):**
  - CA3 -> CA1 (Schaffer collaterals): p 0.10, w 9.0 (S10c base w 2.85);
  - EC -> CA1 (the direct entorhinal path): p 0.08, w 4.5;
  - CA1 <-> CA1i: feedback inhibition.
  - The model has one EC input layer ("ec"), not separate layers III and V.
- **Readout used so far:**
  - The route region CA1r(G) (circuit_route.py:34-114) is a fixed labelled line: CA3 ensemble -> CA1r -> EC5 -> event cells. HANDOFF.md:78 calls it "non-biological, to be replaced later".
  - G1 and G3 read CA1r (tc_eval.py:51-53; gates.py:3-16).
  - The 400 "ca1" cells are read only as per-place visit templates (cpm/run.py:77, 266; templates_ca1).
- **Plasticity:** no CA1 synapse learns. The only CA1 learning tried was B1R, a Python BTSP update on CA3 -> CA1r (a0/ca1btsp.py, set 5). It found no recall (HANDOFF.md:182).

## 2. What CA1 adds on top of CA3 (the stage's aim)
1. **Recall output:** CA1 reads CA3's completed pattern through the Schaffer collaterals.
   - Question: does a partial cue's completion in CA3 reach CA1 as the memory's CA1 pattern?
   - This is the first test. It needs no learning in CA1, because the CA3 -> CA1 projection is fixed and random.
2. **Place code with an entorhinal partner:** CA1 cells combine CA3 input with direct EC input.
   - Facts:
     - removing CA3 input broadens CA1 fields but keeps them (F0789 to F0796, Brun 2002);
     - removing EC layer III makes fields larger and more dispersed (F0799, Brun 2008);
     - plateau initiation needs well-timed EC plus CA3 input (F1127).
3. **Comparator / mismatch (later):** CA1 as the place where the recalled CA3 pattern meets the current EC input. A match gives recall; a mismatch gives a novelty signal.
   - The fact library has no row on comparator or mismatch. It does have novelty in CA1: CA1, not CA3, doubles its spikes in novel environments (F0378, F1096); CA1 interneurons drop in novelty (F0428, F0880).
   - **Before any comparator test, a literature check is required** under the research rules: a Sonnet agent with paper-lookup, the user's email never sent to any service, and new facts added to facts.csv. This part is a [MODEL-ASSUMPTION] until then.
4. **Update (later):** CA1 BTSP on CA3 -> CA1 and EC -> CA1 (Bittner/Milstein facts F0037 to F0601, F1118). It can be done in Python like a0/ca1btsp.py. It enters only after line 4 below shows what CA1 receives without learning.

## 3. CA1 checklist (7 lines, from the review)

| # | Line | Measure | Pass line (provisional, from facts) |
|---|---|---|---|
| 1 | Form | CA1 cells with a memory- or place-selective response (templates_ca1) | share of CA1 cells active in 25 to 35% and place-selective in 10 to 15% (F0533 31% / 12%; F0325 30.5%) |
| 2 | Stability | CA1 and CA1i rates over 5 days, day 5 / day 2 | no runaway (<= 1.25); rates near the S10c targets (CA1 0.55 Hz, CA1i 12.9 Hz; s10c.py:239) |
| 3 | Specificity against CA3 recall | the cued memory's CA1 pattern is closer to that memory's full-cue CA1 pattern than to the other test memory's | selectivity not worse than CA3's on the same cue (paired over memory-seeds) |
| 4 | Recall from CA3 output | the CA1 response to the 50% cue correlates with the CA1 response to the full cue, minus the correlation from a no-cue baseline | above the g1 control by a margin, with a 2 SE rule over 18 pairs; must drop when CA3 -> CA1 is cut during the probe |
| 5 | g1 control | the same score on the g1 network | quiet: below a declared ceiling |
| 6 | Second world | lines 3 and 4 on world 1170 | as line 4 |
| 7 | Update | CA1 learning on recall (later, with BTSP) | after lines 1 to 6 |

## 4. The first test (Item 35): does CA1 carry CA3's completion?
- **Build (Python only):** flag `--ca1rec`, off by default. Through cue30's existing HOOK (a0/cue30.py:79), it records the CA1 slice of the probe counts (cnt and base; the probe returns full-length counts) for each cue probe.
  - Cue fractions: the 50% cue (f = 0.5) and the full cue (f = 0), whichever cue30 runs.
  - **Lesion probe:** with `--ca1rec lesion`, one extra probe per memory repeats the 50% cue with CA3 -> CA1 weights set to 0, then restored.
  - Like every probe, the lesion probe restores the dynamic state afterwards (bs0.probe), so the run's other outputs are unchanged. This is checked by bit identity: flag on against flag off, on everything except the new output.
- **Score:** CA1 recall r = corr(CA1 at the 50% cue minus baseline, CA1 at the full cue minus baseline), per memory-seed. Compare it with r for the other memory's full-cue pattern (line 3), with the lesioned r (line 4), and with g1 (line 5).
- **Runs:**
  - L1 on 5 seeds of world 1001 (119, 125 to 128) and 4 of world 1170 (116, 117, 119, 120): 9 jobs;
  - g1 for L1 on w1001 119 and w1170 116: 2 jobs;
  - total 11 jobs, one round. These are full 5-day runs, because CA1 must see the learned CA3; the flag only adds probe recording.
- **Expected cost:**
  - one round at the slow speed: 108 + 25 = 133 min = 2.2 h x 0.2452 = **about 0.54 EUR**;
  - at the fast speed, about 0.32 EUR.
  - Cap 2 EUR.

## 5. Predictions for the first test (to be repeated in the Item 35 declaration)

| Prediction | P |
|---|---|
| Flag off is bit-identical, and flag on leaves all other outputs identical | 0.85 |
| CA1 recall r on L1 is above g1 by at least 2 SE (line 4, first half) | 0.70 |
| Cutting CA3 -> CA1 during the probe lowers r by at least half (line 4, second half) | 0.75 |
| The cued memory's CA1 pattern is closer to its own full cue than to the other memory's on at least 16 of 18 pairs (line 3) | 0.55 |
| Line 4 holds on world 1170 too (line 6) | 0.55 |

## 6. Limits and assumptions
- CA1 has no learning in this test. CA1 recall here is a fixed random projection of CA3's state, so it can only be as good as CA3's completion. CA1 learning (BTSP) is a later item, once this baseline exists.
- There is one EC layer, no layers III and V. Any comparator work needs the EC split, which is a design item for later.
- The CA1r route stays as the existing readout; this stage reads the 400 CA1 cells directly.

## Status 2026-11-10 20:20 (after Item 35b)
- **Line 2 (stability): PASS.** CA1 and CA1i day 5 / day 2 are 0.82 to 1.04.
- **Line 4: FAIL as scored.** On L1, r_own is 0.518 against g1's 0.568. The lesion part (0.16 x) and specificity (18 of 18) pass.
- **The match score is confounded by the cue cells' direct drive.** A completion-specific score is proposed: Item 35c, probing the uncued half B (audits/2026-11-10_item35b_report.md).
- **CA1 needs EC input to fire at all** (Item 35 check).

## Status 2026-11-10 22:45 (after Item 35c)
- **Line 4 (recall from CA3 output): FAIL with the completion-specific score.** r_B on L1 is 0.485, against 0.516 on g1, which has no completion (CA3 recall of the uncued half 0.19 against 0.58).
- **Without learning, CA1 receives the completed CA3 activity as an amount, not as a pattern.** The responding CA1 cells are set by the EC place input. 35b's specificity is place-specificity.
- **This branch stops, per the review.** The next branch is CA1 learning (BTSP on CA3 -> CA1), with a 0 EUR design note first; 35c's r_B against g1 is its readout. Report: audits/2026-11-10_item35c_report.md.
