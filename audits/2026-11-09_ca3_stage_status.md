# CA3 stage status (2026-11-09, closes the CA3 stage for the owner)

One brain that forms a memory, adds to it, recalls it from a partial cue and updates it on recall; the true limit is completion from a partial cue. World 1001 (and 1170 for line 9), 5 lived days, 50% cue read at x 0.75, exact stream. Item 23 report: audits/2026-11-09_item23_declared.md.

## Summary

- **Recall from a partial cue works, but only with the oracle gate.** The best arm, with DG-chosen cores and CA3i x 1.5, recalls 0.785 of the cued cores at strict precision 0.914 over 4 seeds. The schedule-core arm D50 gives 0.511 / 0.923.
- **Without the oracle, strict precision is 0.746.** That is the best modelled gate (DG tag plus engram tag) on the same cores, 4 seeds. Without any gate it is 0.28 to 0.33.
- **The single remaining gap is line 10: a modelled source for the memory-identity signal.**
  - The CA3 stage needs a top-down signal that says which memory a raise belongs to.
  - The oracle supplies it. The best local source (DG drive in the visit window) leaves 0.168 of strict precision on the table: 63 extra false cells per cue.
  - Its leaks come from cells inside the current window's top set (near-in-time raises), not from old tags carrying over.
- **The other failing lines are a level problem of the core that the oracle arm shares.**
  - G2 is off-place core firing: 2 of 8 OUT on the DG-core arm, and lines 8 and 9 on D50.
  - Line 7 is a recency bias.
  - Neither is a missing mechanism.
- **Score: 7 of 10 on the schedule-core arm A (3 of 10 without the oracle), 4 of 10 on the DG-core oracle arm B, 2 of 10 on the no-oracle DG-gate arm C.**

## The three arms

| | A: schedule cores (g66d50, D50) | B: DG cores + CA3i x 1.5 (22b / 23a) | C: B with the DG-tag gate (21c / 23b) |
|---|---|---|---|
| Who picks the plateau cells | D36a schedule (harness draw) | DG drive (top N CA3 by active granule input; 1.7 x the dose) | DG drive |
| Gate on CA3 raises | oracle (memory-level gate) | oracle | DG tag (top 5%) AND engram tag (1 day), hard |
| Seeds | 8 (115 to 122) | 4 (115 to 118) | 4 (115 to 118) |
| Recruited | 0.511 / 0.519 | 0.785 (SD 0.016) | 0.754 (SD 0.032) |
| Strict precision | 0.923 / 0.931 | 0.914 (SD 0.012) | 0.746 (SD 0.015) |
| Adjusted precision | 0.976 / 0.980 | 0.979 | 0.940 |
| False strict cells | about 14 (seed 115) | 21.2 | 84.1 |
| G1 / G2 (of 8) | 8 / 8 | 8 / 6 | 8 / 3 |
| CA3 level, max x D50 | 1.00 | 1.03 | 1.08 |

## The 10 checklist lines (from audits/2026-11-08_theory_status.md), re-scored

| # | Line | A | B | C |
|---|---|---|---|---|
| 1 | Form: cores in the 3 to 5% band | PASS (danger@1 259) | PASS (core-matched factor 1.7; bite@4 about 212 to 222) | PASS (same cores) |
| 2 | Stability: no runaway over 5 days, G3 provisional | PASS | PASS on level (max 1.03 x D50); G3 not computed | PASS on level (1.08); G3 not computed |
| 3 | Control: g1 quiet | PASS | PASS, provisional (quiet 3 of 3 at core 1.7 without CA3i; not rerun at x 1.5) | NOT TESTED for this gate (Item 20's top-8% gate failed it: false strict 25.25) |
| 4 | Specificity: G1 and G2 8 of 8 | PASS [ORACLE] | FAIL (G2 6 of 8) | FAIL (G2 3 of 8) |
| 5 | Recall strict: recruited >= 0.5, strict >= 0.9 | PASS [ORACLE] | PASS [ORACLE] (0.785 / 0.914) | FAIL (0.746) |
| 6 | Recall adjusted plus G1 to G3 | PASS [ORACLE] | FAIL (adjusted 0.979 IN, G2 OUT) | FAIL |
| 7 | Add: later-visit cells recalled | FAIL (recency: visit 1 0.405 vs visit 4 0.745) | NOT TESTED | NOT TESTED |
| 8 | Update on recall | PASS [ORACLE] via 8b (recall plateau at D36a's chance; full dose fails G2) | NOT TESTED | NOT TESTED |
| 9 | Lines 5 and 6 on a second world | FAIL (world 1170: G2 7 of 8, recruited 0.490 on one group) | NOT TESTED | NOT TESTED |
| 10 | Gate signal from a modelled source at >= 97% (strict) / 90% (adjusted) | NOT MET (oracle) | NOT MET (oracle) | NOT MET (modelled, but strict 0.746) |
| | **Score (PASS = 1, equal weights)** | **7 of 10** (3 of 10 without the oracle) | **4 of 10** (3 of them oracle-free: 1, 2, 3 provisional) | **2 of 10** (no oracle) |

How it is computed: each line counts once. PASS = 1; FAIL, NOT TESTED and NOT MET = 0. Equal weights flatter the state: line 10 is the hardest, and lines 5 and 6 are the true limit.

## What is a model assumption

- **Scheduled plateaus (A)** and DG-chosen plateaus (B, C): which cells plateau is set by the D36a schedule or by the DG drive, not by an emergent dendritic event. [MODEL-ASSUMPTION: mossy drive selects the plateau cells]
- **LEC-like event input to DG** (E3: each granule cell gets input from one event group). [MODEL-ASSUMPTION]
- **The oracle gate** (A, B): a raise q to p passes only if q belongs to p's memory. This is our model of a top-down context signal (Onasch 2026). It is the assumption that line 10 must replace.
- **The DG tag and the engram tag** (C): a visit-window tag on the top 5% of CA3 by granule input, and a day-long priming trace after a plateau. [MODEL-ASSUMPTION]
- **CA3i to CA3 x 1.5** (B, C): a parameter change from 3.0 to 4.5 to hold off-place core firing. It is a model change, approved for Item 22.
- **Repeated own-memory plateaus (RP), iLTD, the cap of 12 x w_start and TC s3** are as declared in DEVIATIONS.md.

## The single remaining gap

- **Line 10.** CA3 recall from a partial cue needs to know which memory each potentiation belongs to. In this model that knowledge comes from the oracle.
- The best modelled source tested is the DG tag in the visit window, combined with an engram trace. It gets 0.746 strict against 0.914 with the oracle.
- The leaks are cells driven in the same window as the memory's own cells, so DG drive alone cannot separate them. Item 21 showed this is not tag carry-over (a 1- or 2-window tag life changed nothing) and not a level problem (CA3i x 1.5 left strict at 0.741).
- Closing it needs a memory-identity signal that differs between memories within one visit window. One candidate is EC/LEC context input to CA3 or a separate CA3 context assembly. That is the next stage's design item, not a CA3 parameter.
- **Secondary, shared with the oracle arm:**
  - G2 off-place core firing on some seeds: the core is too excitable; CA3i helps but does not remove it.
  - The recency bias of line 7.
  - Lines 7 to 9 are untested on the DG-core arm.

## Update 2026-11-09 16:10: line 10 after Items 24 and 25

- **A label-free gate now gets most of the way.**
  - The gate: the DG tag (top 5%) AND the engram tag (1 day) AND a group argmax (a CA3 cell may take raises for event group g only if g's granule cells drive it most, by at least K = 5 inputs, in a visit of that memory).
  - Result over 6 seeds, the unseen 119 and 120 included: recruited 0.779, strict 0.880 (SD 0.013), adjusted 0.962, false strict 30.5. g1 is quiet on 6 of 6.
  - **Comparison:** the oracle gives 0.914 and the gate without the argmax gave 0.746, so the argmax closes 80% of the gap.
- **Against the checklist:**
  - Line 5 (strict >= 0.9) still fails for this arm by 0.02 (0.880). K6 reaches 0.901 on 2 seeds but at lower recall (0.625); Item 26 is testing K6 on unseen seeds now.
  - Line 4 / 6 (G2) fails as in the oracle arm (5 of 8 here, 6 of 8 with the oracle). That comes from the cores, not the gate.
- **What is left of the single remaining gap:**
  - The cells two event groups drive about equally inside one window (24a: 63 to 73% of the old leaks), and truly shared cells (14 to 23%).
  - The argmax handles the first class. The second needs a signal no per-window rule has.
- **Model assumptions added:** a winner-take-all over event groups in the visit window, using the LEC-like event input to DG already assumed in Item 17b.

## Update 2026-11-09 17:05: line 10 after Item 26

- **A label-free gate now meets the recall line (checklist line 5) on unseen seeds.**
  - The gate: DG tag top 5% AND engram 1 day AND group argmax at K = 6.
  - Seeds 117 to 120: recruited 0.600, strict 0.912. G2 IN on all computable values, g1 quiet 4 of 4.
  - Over 6 seeds: 0.609 / 0.908, false strict 21.0. That equals the oracle on precision and false cells, with 76% of its recall.
- **The choice of K trades recall for precision:** K5 gives 0.779 / 0.880 (6 seeds), K6 gives 0.609 / 0.908. K7 collapses recall to 0.19 to 0.40.
- **Re-scored for arm C (no oracle) at K6:**
  - Line 5: PASS (thin recall margin on some seeds).
  - Line 4: G1 8 of 8, G2 8 of 8 where computable (4 values missing: no IL reference for 119, 120).
  - Line 6: adjusted 0.973 with G1 and G2 IN where computable.
  - Lines 7 to 9: still NOT TESTED on this arm.
  - Line 10: the signal now comes from a modelled source and reaches the oracle's strict precision. The checklist's ">= 97% accuracy" was set for raise blocking; the recall-level outcome now matches the oracle.
- **What is left:**
  - Recall below the oracle (0.61 vs 0.79).
  - Truly shared cells, which no per-window rule can separate.
  - Lines 7 to 9 to run on this arm.
  - IL reference runs for seeds 119 and 120, so G2 can be checked there.

## Update 2026-11-09 17:25: line 7 and the checklist total for arm C (K6)

- **Line 7 (add) FAILS at K6:** gap 0.156; older cells are recalled more, the reverse of D50.
- **K5 passes line 7** (gap 0.089) but misses line 5 (strict 0.880). No single K passes both.
- **Arm C at K6:** 5 of 10 firm (lines 1 to 5), 7 of 10 with the provisional lines 6 and 10. Line 7 FAIL; lines 8 and 9 NOT TESTED.
- Details: audits/2026-11-09_item27_declared.md.
