# Item 71: update-a-memory re-test, PLAN ONLY (2026-11-23). No run, no code change, 0 EUR

Drafted by a reading agent from the records, checked and corrected by the coding agent (world check and saves, 23 Nov). The queue named the file 2026-11-20_item71_update_plan.md; written today under this name.

Queue text: audits/OWNER_QUEUE.md lines 1515 to 1518 (Item 71). Item 69 keeps priority. Nothing here is started.

## 1. What was last measured (report ids)
The owner's "11 Nov" date was not found in a report. The measurements are dated 8 to 10 Nov (the 11 Nov files are CA2/Item 38 to 44 and do not test update). The artifact count of 11 Nov used these:
- **Adding works, old cells recalled less** (line 7, arm g66d50, oracle memory gate, f 0.5, x 0.75): audits/2026-11-08_line7_add.md. First-visit cells recruited 0.405 / 0.404, visit 4 cells 0.745 / 0.777 (seeds 115 to 118 / 119 to 122); later visits 0.567 / 0.580; gap 0.162 / 0.176 vs line 0.1: FAIL. (The "0.40 vs 0.75" in the queue is this.) On the K6 reference arm the direction reversed (older 0.681 vs 0.525, gap 0.156, FAIL), and K5 passed (0.089): audits/2026-11-09_item27_declared.md and audits/2026-11-10_item27b_part1_report.md (figures as quoted in OWNER_QUEUE.md, not re-read in the reports).
- **Update on recall too weak to measure** (line 8, recall with plasticity on, harness a0/rcu.py): audits/2026-11-08_line8_update.md (code reading: a cue gives no plateau, so no change by construction) and audits/2026-11-08_line8b_declared.md (results section: arm I FAIL on G2, 9 of 16, up to 3.09 x IL; option A recruited +0.076, G2 13 of 16). On K6 and K5: audits/2026-11-10_item27b_part2_report.md. K6 recruited +0.006 (SD 0.011) vs control +0.002, strict 0.906, G2 10 of 12 (FAIL); K5 strict 0.875, G2 4 of 12 (FAIL).
- Scoreboard (Item 70) audits/2026-11-20_item70_scoreboard.md: not found on disk. OWNER_QUEUE.md line 1512 says update/adding was not touched since.
- Never tested: content change (new event on an old place), old content kept after the change, any test on the gated recall state.

## 2. What the circuit does today when a recalled memory meets new information
Code read: cpm/circuit.py (header and decay, homeostasis), a0/q6b.py, a0/d36.py:270, a0/cue30.py lines 63 to 139, a0/rcu.py. a0/d45.py run_lived was grep-checked only.
- **Cells that change:** only CA3 inputs. Set 1 (EC to CA3) and set 2 (event to CA3) have pair STDP, with set 1 pair STDP off in the study base (d37_set1_pstdp_off). Set 3 (CA3 to CA3) is changed only by Q6b: a plateau cell gets its inputs raised or lowered (a0/q6b.py). Plateaus come only from D36a, only in plastic lived visit windows with an event group on. Slow terms (sum normalisation, lived-time forgetting with tau 6 days, CA3 excitability theta once a day) are not memory-specific.
- **Recall cue today:** place and event off, plasticity off (BS0 probe in a0/cue30.py). So a recall changes nothing. The gate (--rgate, gate_f1 of Item 67e) only scales set-3 by G at read time when the monitor fires; weights are restored. It is a reading state, not a writing rule.
- **Five lines:**
  1. Region: CA3 (set 3 recurrent and event ensemble), CA1 only reads.
  2. Separate module: no. Update has no module; it is the ordinary visit-time plateau rule plus slow terms.
  3. If missing: a changed event is stored as a second memory on the same place (new plateau cells), the old core is not edited. Nothing removes or rewrites old cells except forgetting decay.
  4. Imperfect and salient recall: recall is partial (0.40 to 0.61 gated, OWNER_QUEUE.md line 1522). Old cells are recalled less than newest (line 7).
  5. Connections, not scripts: yes, nothing in the test names which cell to change. The only scripted piece (line 8 option A, every recruited cell plateaus at probability 1) is a MODEL-ASSUMPTION [ORACLE] and is NOT used here.

## 3. The test (declared structure, to be built only if the owner approves)
- **Form:** memory M1 = (event g1, place P), 4 visits as in D50 (bite or danger). **Recall:** 50% cue at P, 2 cues, as cue30; score recruited of B cells above baseline.
- **Change:** later lived visits at P carry a different event g2 (changed version, M2 = (g2, P)), through the normal D36a schedule. No plateau at recall (option C of line 8). Control: same days without the g2 visits.
- **Recall again:** 50% cue from g1 cells and from g2 cells at P, same drive 0.75, same arms.
- **"Updated" = all three:** (U1) new content recalled: M2 recruited >= 0.60 neutral (>= 0.75 if salient, the confirmed bar, OWNER_QUEUE.md line 1526); (U2) old content kept: M1 recruited after >= control minus 0.05, and strict >= 0.88; (U3) no wrong-place firing: G2 (core mean at wrong places / IL median) <= 1.25, **10 of 10, fixed, unchanged**, for M1 and M2.
- World check (agent, 23 Nov): the world already gives one place two event kinds: cpm/world.py EVENT_P (road: bite 0.12 and danger 0.04; forest: bite 0.10 and danger 0.15), and the t5b_heavy items add up to 6 later events of other kinds at the item's place within 14 days (world.py lines 315 to 326). So the changed version needs no model change; it needs lived days past the formation (the study runs live 5 days; t5b items fall on days 3 to 24), which sets the run length and cost.

## 4. Declared lines and predictions (before any run)
| # | Statement | P |
|---|---|---|
| 1 | U3 holds, 10 of 10 (danger G2 failed in lines 8 to 9, 27b) | 0.35 |
| 2 | U1 M2 recruited >= 0.60 on the baseline L1 arm | 0.30 |
| 3 | U2 M1 kept within 0.05 of control | 0.55 |
| 4 | Newest (M2) cells recalled more than old M1 cells (recency, line 7) | 0.70 |
| 5 | The two-feature gate adds +0.05 or more on M1 and M2 as in Item 67e | 0.55 |
| 6 | All of U1, U2, U3 pass on L1 | 0.12 |
| 7 | All pass on the two-feature gate | 0.15 |
Scoring: Brier, reported with the table. Reading rule: lines fixed now, a fail is reported and not tuned.

## 5. Cost and designs
- Smoke and identity (flag off equals L1) on the PC, 0 EUR. Day-5 saves exist on the PC for two seeds of the two-feature gate (results/i69b_cloud: w1170 s117, s119; 1.2 GB each); none for L1, and a changed version needs more lived days than day 5, so new runs are needed.
- Real run: one cpx62 (0.2452 EUR/h) wave. Past 5-job waves: 1.1 to 1.4 h (line 8b 1.32 h; Item 67e 1.57 h, 0.38 EUR). Estimate: 5 seeds x 2 gate designs = 10 jobs, over the 8-job cpx62 rule: two 5-job waves, about 0.27 to 0.38 EUR each, so 0.54 to 0.76 EUR, or one wave of 5 on L1 first (0.27 to 0.38 EUR) and the gate second. Owner approves cost.
- Designs: baseline L1 (ungated) and the two-feature gate (Item 67e, audits/2026-11-20_item67e_report.md). Same seeds as 67e (w1170 s117, s119, s120; w1001 s127, s128) so the gate gain is comparable.
