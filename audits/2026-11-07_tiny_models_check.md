# Tiny models check: Bush 2010, de Almeida 2007, Aguiar 2006 (2026-11-07)

Adversarial check of held numbers against primary text. No code, no runs. No email or personal detail sent to any service (generic client name, no Unpaywall).

**Sources read.** Bush: PMC2895637 full text (NCBI efetch) plus PLOS Figs 3, 6, 7 viewed. De Almeida: PMC HTML page read in full (https://pmc.ncbi.nlm.nih.gov/articles/PMC2080581/), Figs 4, 5 viewed. Aguiar: ERA PDF, open access, 9.4 MB, text extracted, pp 124, 125, 132, 140 rendered. All three reachable. FIGURE-READ = read off a plot by eye, low precision.

**Tally of 34 claims:** 14 CONFIRMED, 13 CORRECTED, 5 OVERSTATED, 2 UNVERIFIABLE.

**Bottom line.** "Three tiny models show zero false cells under a partial cue" does not hold as written. Bush is the only counted zero, and its memories share no cells. De Almeida's stated criterion was run with the complete pattern, on patterns selected to pass it. Aguiar states "exclusively" for one 20% noise figure and his capacity law allows one spurious cell. The Bush zero-background test does not measure false cells at all.

## Claims

| # | Claim held | What the source says (where) | Verdict | Tag |
|---|---|---|---|---|
| **Bush** | | | | |
| 1 | 100 cells, no inhibitory cells | "100 simulated excitatory neurons"; global theta input ceased at recall (Methods; Recall) | CONFIRMED | VERIFIED |
| 2 | "spiking (IF)" (false_recruitment table) | Izhikevich model (Methods) | CORRECTED | VERIFIED |
| 3 | 10 patterns of 10 cells | "ten binary and orthogonal activity patterns" (Results; Fig 3a) | CONFIRMED | VERIFIED |
| 4 | Cue 5 of 10, 1 ms, scored 20 ms | Text and Methods agree; Icue 30 | CONFIRMED | VERIFIED |
| 5 | No erroneous firing in 1000 runs | Text: "no erroneous activity ... with any of the STDP rules over a thousand separate recall simulations" (Fig 6d). Number is in text | CONFIRMED | VERIFIED |
| 6 | That zero as evidence for "any rule" | The non-BCM rule with no or theta modulation has near-zero completion (Fig 6d, FIGURE-READ), so its zero is trivial. Gain tuned per rule: phi 0.05, 0.083, 0.05 (Fig 6 caption). No inhibition at recall | OVERSTATED | VERIFIED |
| 7 | Over 90% accurate | In text, triplet rule only. Bars from Fig 6d: triplet about 0.91 to 0.93, pair about 0.6, both 1.0 with inverse modulation (FIGURE-READ) | CONFIRMED | VERIFIED |
| 8 | Auto weight about 0.7 wmax | In text. Mean of a bimodal distribution (Fig 3c inset); Fig 3e 0.67 no modulation, 0.77 theta (FIGURE-READ) | CONFIRMED | VERIFIED |
| 9 | Background about 0.01 wmax | 0.01 is the INITIAL weight of all synapses (Methods). Background "undergo slight but continual potentiation". After learning about 0.025 to 0.035 for triplet (Fig 3e, FIGURE-READ) | CORRECTED | VERIFIED, figure value FIGURE-READ |
| 10 | Ratio about 70 | 0.7 / 0.01 compares learned with initial. Learned auto to learned background: 0.67 / 0.035 = 19, 0.77 / 0.025 = 31 | CORRECTED | DERIVED from FIGURE-READ |
| 11 | Zeroing background removed all incorrect firing | Text: "generally eliminates all incorrect firing" (Fig 7a). DUAL-CODED route, cue 3 of 5, triplet rule only, phi 0.111, set to 0 after learning. Measure = first-spike ORDER relative to the next field; "incorrect" = late or absent. All 100 cells are route cells, so no non-memory cell exists in this test. Values only in Fig 7a. "Contributes more than auto" rests on this one arm. Never run on the 5-of-10 test (already zero). Evidence rank A for false recruitment does not stand | OVERSTATED | VERIFIED as quoted |
| 12 | 15 inputs per cell gave no difference | "data not shown". 5 cued x 15 / 99 = 0.76 cued inputs per uncued cell (DERIVED), so check before relying on it | UNVERIFIABLE | NOT VERIFIED |
| **de Almeida** | | | | |
| 13 | 30 cells, 7 in pattern | "A = 7 and N = 30" (Appendix) | CONFIRMED | VERIFIED |
| 14 | 13 memories | Stated, but "selected for maximal storage"; a pattern that broke storage was discarded (Results, Fig 4) | CORRECTED | VERIFIED |
| 15 | Cue 6 of 7 | Fig 1 caption. Fig 4B says "incomplete" (arrows read as 6, FIGURE-READ). Example rasters only, no sweep | CONFIRMED | VERIFIED |
| 16 | Pass = no non-memory cell fires, at cue 6 of 7 | Criterion wording right, but: "We provided the complete pattern and tested for incorrect responses" (before Fig 5). Partial-cue result across all 13 memories: NOT FOUND | CORRECTED | VERIFIED |
| 17 | Weights 0 or 0.71 (false_recruitment) | "the weights varied between 0 and 0.71", from Eq A1 with modest LTD. F1549 already had "0 to 0.71" | CORRECTED | VERIFIED |
| 18 | "cells outside the pattern receive no learned weight" (false_recruitment) | Wrong. Weight is zero only for pairs that never fired together. Fig 1 trace 3: non-memory cell gets feedback excitation that stays subthreshold | CORRECTED | VERIFIED |
| 19 | One inhibitory pulse, tau 4, -180 pA, 2.5 ms | Appendix, interneurons assumed synchronous. Delay symbol misprinted tdelayAMPA | CONFIRMED | VERIFIED |
| 20 | Robust to delay 0 to 5 ms, amplitude 0 to -300 pA ("all pass") | That is the TESTED range. Fig 5: dark over much of it. All 13 correct at about 100 pA or more and about 3 ms or less, curved border; none below about 75 pA or above about 3.4 ms. Default sits near the edge (FIGURE-READ) | CORRECTED | VERIFIED, borders FIGURE-READ |
| 21 | Recall within 1 to 2 gamma cycles | Simulation: one cycle, about 5 ms. "one to two cycles" is cited for Hopfield nets (Discussion) | CORRECTED | VERIFIED |
| 22 | Reports zero false cells | Discussion: "we have not considered aspects of noise and false positives". No count given | OVERSTATED | VERIFIED |
| 23 | VERIFIED tag provenance | Origin: 2026-11-05 agent, "PMC full text via page fetch". HTTP 500 is the Europe PMC XML route only; efetch gives a stub ("publisher ... does not allow download"). The 2026-11-07 agent read nothing and reused the rows. The PMC page returned 200 today, so the tag had a real source, but the content was misread (16, 20). Retagged after this full read | CORRECTED | VERIFIED, read 2026-11-07 |
| **Aguiar** | | | | |
| 24 | 200 E, 20 I | Fig 6.10 caption p 95; p 124 | CONFIRMED | VERIFIED |
| 25 | 5%, 10 cell patterns | Table 8.1; "ten neuron units" p 133, stated, not only derived | CONFIRMED | VERIFIED |
| 26 | Cue 80% perfect, 60% gives 70 to 90%, under 40% none | Values right (pp 140 to 141), but the cue is on the EC INPUT pattern, one short pulse (Fig 8.12), not a subset of CA3 cells. Learned perforant synapses reach all CA3 pattern cells. Not comparable with our cue | CORRECTED | VERIFIED |
| 27 | Threshold 6 to 7 active inputs | Sec 7.2 p 117. Capacity runs use 5 (p 148) | CONFIRMED | VERIFIED |
| 28 | In-degree 80 of 200 | Simulated model is 120 (Fig 8.1 p 125, Fig 8.6 p 132, Fig 8.15; 6 active p 124). 80 appears only in Table 8.4, which conflicts with the text beneath it. Connectivity 60%, not 40% (DERIVED) | CORRECTED | VERIFIED |
| 29 | Pass = no spurious cell | Inferred. Stated: "No spurious units" at full cue (Figs 8.5, 8.11), "(exclusively)" at 20% noise (Fig 8.12). Nothing on spurious cells at 40% partial noise. Capacity pass = a CA1 classifier cell fires, activity clamped at 5%, which cannot see spurious cells | OVERSTATED | VERIFIED |
| 30 | LTP max 5.5 nS | LTP is a step, roughly 50% of Smax. Smax 11 nS. Recall runs reset steps to 0.5 nS (pp 131, 132, 138) | CORRECTED | VERIFIED |
| 31 | A cued half gives uncued members threshold drive | Not stated. 5 x 0.6 = 3 recurrent inputs (DERIVED), below 6; perforant input is also needed | OVERSTATED | DERIVED |
| 32 | Capacity 97 to 100 | Eq 8.5, Fig 8.15, p 148 to 149. Parameters differ from recall runs (Smax 17 nS) | CONFIRMED | VERIFIED |
| 33 | Volleys 80 to 100 ms, 2 to 3 cycles, under 100 ms | Sec 6.6 to 6.7 pp 94 to 95 | CONFIRMED | VERIFIED |
| 34 | "no synaptic scaling", "no consolidation" (F1560) | Absences inferred; the thesis does not state them | UNVERIFIABLE | NOT VERIFIED |

## Overlap: was zero false firing shown with shared cells?

| Model | Stored | Shared cells, as stated | Sharing, DERIVED | Zero shown with sharing? |
|---|---|---|---|---|
| Bush | 10 of 10 cells in 100 | None: "orthogonal", "non-overlapping". Every cell is in exactly one pattern | 0 cells per pair; each cell in 1 memory | **NO, disjoint only.** Discussion warns "multiple, overlapping cell assemblies - as opposed to the single episodes examined here - could rapidly lead to the saturation of synaptic weights and interference during recall" |
| de Almeida | 13 of 7 cells in 30 | Yes: memory 2 "overlaps with" memory 1 (Fig 4). Shared count: NOT FOUND | 7 x 7 / 30 = 1.6 per random pair; 13 x 7 / 30 = 3.0 memories per cell | **Only partly.** Patterns selected so a clean threshold exists under the complete pattern. Partial cue: two example rasters, memories 1 and 2 |
| Aguiar | Up to about 100 of 10 cells in 200; storage figure had 10 stored before it (p 132). Stored count in Figs 8.11, 8.12: NOT FOUND | Random choice by DG; each neuron in R x A memories on average (Sec 8.7) | 10 x 0.05 = 0.5 per pair; 97 x 0.05 = 4.9 memories per cell at capacity | **Not at load.** "Exclusively" is one example. P 147: "zero activated spurious neurons implies p = 0"; Eq 8.5 sets capacity at one expected spurious neuron |

**Answer.** No model shows a counted zero under a partial cue with shared cells. The Aguiar law is the useful result: zero is the no-storage limit, and capacity is defined by the first spurious cell.

## facts.csv rows changed (all 2026-11-07, tag VERIFIED, checked_by updated, change recorded in note)

- Value and note: F1549, F1550, F1556, F1557, F1559.
- Note only: F1547, F1548, F1558, F1560, F1622.

## Needed in files outside this task's write scope (not edited)

- audits/2026-11-07_fc_false_cells.md line 94: "Bush and de Almeida keep false cells quiet with near-zero weights outside the pattern" and "Their memories do not share cells the way ours do" are wrong for de Almeida (rows 18, overlap). Line 92 "all zero" needs row 22 and 29.
- audits/2026-11-07_false_recruitment_literature.md: group 1 statement; table rows for all three; mechanism table rank A for Bush (row 11) and the ranking that puts background weight first; gamma row "all pass" (row 20).
- audits/2026-11-05_working_examples_design_note.md: line 39 in-degree 80 (row 28); line 54 "about 70 x (Bush)" (row 10).
- audits/2026-11-05_hippocampal_snn_sources.md: in-degree 80, 40%; pass criterion row (rows 28, 29).
- audits/2026-11-05_partial_cue_models.md lines 42, 72 and following: selected patterns, full-pattern test (rows 14, 16).
