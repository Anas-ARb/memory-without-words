# Item 70 scoreboard: the nine bars and the checklist, re-counted 23 Nov 2026 (report only, 0 EUR, nothing run, no line or rule changed)


Drafted by a reading agent from the records and the artifact; the coding agent checked the neutral figure (score68.json: 10 neutral memories, gated mean 0.221, range 0.000 to 0.396; strong 0.493) and the gated recall range (0.441 to 0.614, equal to Item 70A). Overall stays 41.7% by the formula; the artifact card values sum to 45.0% (bars 2 and 6 differ from their formulas), which is the "45%".
Sources: the artifact "Memory Without Words" (Overview, section "Progress now", read from claude.ai; the bars are NOT in any repo file, searched: audits/, docs/, HANDOFF.md, DEVIATIONS.md, TUNING_LOG.md and the sibling D:\PP\cell-place-memory for "41.7", "nine bars", "bars", "Overview", "checklist"; the checklist is in audits/2026-11-08_theory_status.md and audits/ca3_stage_status.md). Reviewer summary: audits/OWNER_QUEUE.md line 1512; ruling of 21 Nov 01:15 at its end.

## 1. The nine bars (old = 11 Nov artifact; rule = the sentence under each bar)

| # | Bar | Old (formula / card) | New | Reason (one line) | Supporting report |
|---|---|---|---|---|---|
| 1 | CA3, oracle gate: lines passing of 10, schedule-core arm A | 70 / 70 | 70 | Arm A last scored 9 Nov (7 of 10: lines 1 to 6 and 8); not re-run since | 2026-11-09_ca3_stage_status.md |
| 2 | CA3, no oracle: firm lines of 10 (L1) | 50 / 60 | 50 | L1 firm lines 1 to 5 = 5 of 10 (7 with provisional 6, 10); reconfirmed 12 Nov, line 7 gap 0.139 FAIL | ca3_stage_status.md (Item 33a); 2026-11-12_combined_check_part1_report.md |
| 3 | Closing the gate gap: strict precision vs target 0.90 | 100 / 100 | 100 | L1 label-free gate strict 0.932 (9 seeds); gated circuit strict 0.883 to 0.934 (mean 0.917, 5 seeds). Recall gap is NOT part of this bar's rule | ca3_stage_status.md; 2026-11-20_item67e_report.md |
| 4 | Dentate gyrus (card: separation and overlap pass; bursting cells, mossy facilitation not built) | 50 / 50 | 50, rule not recoverable | No stated formula. DG checklist: D2, D2b, D3, D4, D6 pass; D1, D5, D7 fail; DG line closed 11 Nov. No DG item since | 2026-11-12_combined_check_part1_report.md; 2026-11-11_item43a_report.md |
| 5 | Dentate-core arm B, oracle on: lines of 10 | 40 / 40 | 40 | Arm B (4 of 10; lines 7 to 9 untested) not run since; superseded by L1 | 2026-11-09_ca3_stage_status.md |
| 6 | CA1 | 15 / 35 | 15 or 35: CANNOT RE-COUNT | Rule is judgement text. Only record: CA1 line 4 FAIL (carried, not re-run) | 2026-11-12_combined_check_part1_report.md |
| 7 | CA2 ("not started") | 0 / 0 | CANNOT RE-COUNT | Card text is out of date: CA2 stage was run 12 Nov, 4 of 7 lines pass, closed as limit. No rule says how to score that | 2026-11-12_item44b_report.md |
| 8 | Many characters, speed and memory | 25 / 25 | 25, not re-counted | No new speed or scale record since 6 Nov | 2026-11-06 realtime_speed (cited by card) |
| 9 | Adding to and updating a memory | 25 / 25 | 25, not re-counted | Last measured 11 to 12 Nov: adding FAIL (gap 0.139), update closed trade-off (+0.002 to +0.018). Item 71 plan only, no run | ca3_stage_status.md; combined_check_part1_report.md |

**Overall.** Formula in the card: 70+50+100+50+40+15+0+25+25 = 375 / 9 = **41.7%**. Unchanged today: no bar moves from the records. **Card inconsistency to flag:** the cards show 60 (bar 2) and 35 (bar 6), which sum to 405 / 9 = 45.0%; that is where "45%" comes from, not from the formula text. If bar 7 were scored 4 of 7 lines (57) it would give 48.0%, but no rule allows that, so it is not counted. **None of the nine bars contains the recall bar, the gate or the gap filler, so the bars cannot show the work of 12 to 21 Nov.**

## 2. Checklist lines 1 to 10 today

| # | Line | (i) Oracle gate, arm A (9 Nov) | (ii) No oracle, L1 (10 and 12 Nov) | (iii) Two-feature gate, working design (Item 67e, 20 Nov) |
|---|---|---|---|---|
| 1 | Form: cores in band | PASS | PASS (218 to 313 cells) | PASS by inheritance (all arrays equal L1 except cue-trial counts) |
| 2 | Stability, no runaway | PASS | PASS on level; G3 not computed | same as L1 (identity check) |
| 3 | g1 control quiet | PASS | PASS (2 of 2) | NOT TESTED under the gate |
| 4 | Specificity G1, G2 | PASS [oracle] | PASS (G1, G2 18 of 18, max 1.11) | G2 PASS 10 of 10 (max 1.122); G1 not reported |
| 5 | Recall: recruited >= 0.5, strict >= 0.9 | PASS [oracle] (0.511, 0.923) | PASS (0.532, 0.932 on 9 seeds) | Not scored as the line. 48-trial measure: recall 0.441 to 0.614 (mean 0.493), strict 0.883 to 0.934: recall FAIL on 4 of 5 seeds, strict FAIL on s128 |
| 6 | Adjusted + G1 to G3 | PASS [oracle] | PROVISIONAL (adjusted 0.982, G3 not computed) | NOT TESTED |
| 7 | Add: later-visit cells (gap <= 0.10) | FAIL (recency) | FAIL (gap 0.139, 9 seeds) | NOT TESTED |
| 8 | Update on recall | PASS [oracle] via 8b | FAIL, closed trade-off | NOT TESTED |
| 9 | Second world | FAIL (G2 7 of 8; recruited 0.490) | FAIL on recall (0.483) | NOT TESTED as the line (world 1170 seeds s117, s119, s120 are in the 5-seed wave) |
| 10 | Gate signal modelled, >= 97% | NOT MET (oracle) | PROVISIONAL (strict 0.932; accuracy never measured) | PROVISIONAL: signal is the circuit's own F4/F1 history; blocking accuracy not measured |
| | Score | 7 of 10 | 5 firm (7 with provisional) | not scored as a checklist |

**Never tested under any non-oracle gated design:** lines 3, 6, 7, 8, 9 under the gate (iii); line 10's accuracy number was never measured in any arm. Line 7 and 8 were never tested on the gap filler (offline only).

## 3. Against the owner-confirmed bar (OWNER_QUEUE.md line 1526) and the recall gap
- Gated circuit recall per seed (L1 to gated): 0.395 to 0.441, 0.427 to 0.487, 0.551 to 0.614, 0.419 to 0.469, 0.388 to 0.453: gain +0.046 to +0.065, strict 0.883 to 0.934, guard 10 of 10 (max 1.122), 4 of 5 official (item67e_report.md). Bar: >= 0.60 ordinary and >= 0.75 strong: **NOT reached** (strong memories 0.355 to 0.631 per memory). Update test clearly working: **not met**.
- Gap filler offline (open loop, not in the circuit): +0.27 to +0.32, strict 0.875 to 0.935, guard 10 of 10, with about 20 replays (item68_report.md); at the measured natural count (0 to 5) only +0.000 to +0.083, LINE not met (item68e_report.md); k = 4 +0.20 to +0.24 without probes, +0.12 to +0.18 with probes (68e, 68c).
- Replay sources for the filler: four rest routes failed (69, 69b, 69c, 69d); working design = two-feature gate (reviewer ruling 21 Nov 01:15). Owner decision A/B/C still open.

## 4. Neutral memories in the circuit (Item 68 Phase A, 48 neutral trials per seed, 2 memories per seed, gated recall; audits/scores/2026-11-20/score68.json)
- Gated recall (neutral, 10 memories): 0.250, 0.267 | 0.248, 0.199 | 0.000, 0.396 | 0.068, 0.315 | 0.351, 0.113. **Mean 0.221 (range 0.000 to 0.396). Bar 0.60: NOT reached (BAD).** Same seeds, bite and danger: mean 0.493 (range 0.355 to 0.631).
- After the offline fill (open loop): neutral mean 0.468 (range 0.166 to 0.787), neutral strict 0.19 to 0.79 (poor); at k = 2 strict 0.24 to 0.47 (68c); at the measured natural count 0.48 to 0.65 (68e). Salience effect on the fill +0.047, line +0.05 NOT met (item68_report.md).

## Could not find or re-count
- The nine-bar rules as a document: only the artifact card sentences exist; bars 4, 6, 7, 8, 9 have no formula (marked above).
- Raise-blocking accuracy (line 10, >= 97%): never measured.
- Per-line G1 under the gate, and the artifact's later oracle line-7 gap (0.114): no repo file located.
