# DG design note (Item 40b, 0 EUR, no run)

2026-11-11. Approved in OWNER_QUEUE ("ITEM 40 APPROVED: DG stage, research then design note"), after the CA1 close-out (Item 38 review).
- Research:
  - audits/dg_stage_research.md: biology targets (Sonnet agent, web reading only; facts F1783 to F1819) and the working DG models (section "Working DG models", second Sonnet agent).
  - Earlier DG work: audits/2026-11-08_item15_dg_design.md and _literature.md, plus Items 16 to 26.
- **Caveat on the sources:** every number from the 2026-11-11 research went through WebFetch's page summariser. Any number that becomes a pass line is marked here. The reviewer or a later Opus check may re-open it.
- L1 stays the fixed reference: DG-chosen cores at 1.7 x dose; the label-free gate (DG tag top 5% AND engram 1 day AND group argmax K6); CA3i to CA3 x 2.0.

## 1. What DG does in the model now (from the code and Items 7 to 26)
- **Size:**
  - 1,600 granule cells (GC) and 80 DG interneurons (DGI) against 8,000 CA3 cells. Biology is about 4.8 GC per CA3 cell; Item 16 showed that size alone changes nothing.
  - Mossy fibres: p 0.0125, w 25, fixed. Unitary EPSP about 4 mV against 9.6 in biology (Vyleta 2016). No facilitation, no bursts.
- **Inputs:**
  - EC place input: p 0.20, w 4.0, rates from the world's place encoder.
  - LEC-like event input (E3, `--dg-e3`): each GC takes event synapses from 1 of 9 groups (p 0.2, w 4.5, 2.5 Hz when the group is on). There is no event-to-DGI path. [MODEL-ASSUMPTION: LEC-like event input]
  - Biology: lateral EC gives about 4.6 x the labelled input of medial EC to the DG (52.8% against 11.5%; F1815, starter-type caveat). Unitary EPSPs are alike (0.43 against 0.47 mV; F1765).
- **Inhibition:** EC to DGI feed-forward and GC to DGI to GC feedback; no mossy cells.
- **Plasticity:** none. EC to DG, event to DG and mossy weights are fixed, so the DG code depends only on the input.
- **Measured so far (Items 17b and 18a, 300 ms and 6 s reads, untrained circuit):**
  - event separation 0.82 (same event against different event at the same place);
  - repeat Jaccard 0.84;
  - active 5.0 to 5.2% at 300 ms, near-line against the old 5% line;
  - rate 0.30 to 0.42 Hz.
- **What DG drives:**
  - The memory cores: the top CA3 cells by the visit's group-specific DG drive (`--dg-instruct core:1.7`, Item 19).
  - The DG tag in the label-free gate (Items 20 to 26).
  - At the cue30 read, place and event input are off, so DG is silent. Recall is CA3 completion, not DG feed-forward (Item 19b).
- **Never measured:**
  - the reviewer's separation line (DG overlap against input overlap, for similar inputs);
  - DG against CA3 overlap on the same pairs;
  - any DG line in lived visit windows of the trained 5-day runs.

## 2. What the stage adds
- DG's job (biology, facts): sparse, decorrelated codes at encoding.
  - DG silencing impairs acquisition and the discrimination of similar contexts, but not recall in the trained context (Bernier 2017 F1812, abstract; Nakashiba 2012 F1810, F1811; Lee and Kesner 2004 F1808, abstract; McHugh 2007 F0800).
  - DG is less coherent than CA3 under cue conflict: clustered ensembles 3% in DG against 28% in CA3 (Neunuebel and Knierim 2014, F1786; F1784).
- The model already uses DG for encoding (core choice, tag). **This stage tests whether that DG code has the biological properties:**
  - sparse;
  - separates similar inputs below their input overlap;
  - more separated than CA3;
  - stable for repeats;
  - holds on a second world.
- It adds no new mechanism until a line fails. If a mechanism is needed later, the candidates from section 7 are listed first and nothing is built without a new item.

## 3. DG checklist (lines declared before any DG outcome on lived windows)
All lines are measured on lived visit windows. Each visit window is one row of `visit_counts_dg` (GC spike counts) and `visit_counts` (CA3 counts) in each job's `_keep.npz`, with place, groups and day in `_keep.json`. Means are over jobs; pass rules judge means within 2 SE across seeds, never per seed (Item 37 review).

**Input overlap of a visit pair** is the Pearson correlation of the presynaptic rate vectors.
- The vector is the EC place rates (1,284 cells, the encoder's R[place]) joined to the event cells (9 x 1,000, at 2.5 Hz for the visit's groups and 0 otherwise).
- [MODEL-ASSUMPTION: rates, not drive. A drive-weighted version (rate x w x p) is reported beside it, not used for pass.]

**Output overlap** is the Pearson correlation of the GC count vectors (or the CA3 count vectors). Jaccard of the active sets (count >= 1) is reported beside it.

| # | Line | Rule | Basis |
|---|---|---|---|
| D1 | Form: sparse | median per-visit GC active fraction (>= 1 spike) in 2 to 10% | mouse belt 7.3 +- 2.7% (F1797); rat 9% per environment (F1279); reviewer 2 to 5%; older estimates "likely high" (F1761 to F1764). The upper bound is set by the in-vivo values, which are measured over whole sessions, longer than our windows |
| D2 | Separation (reviewer's line) | over visit pairs with input overlap in 0.5 to 0.99 (similar; identical-input repeats are D4, not D2), the mean GC overlap is below the mean input overlap by > 2 SE, AND D2b holds | the core pattern-separation definition (output overlap below input overlap); working models in research section 2 |
| D2b | The code still follows its input | Spearman rank correlation of GC overlap with input overlap over all visit pairs > 0 by > 2 SE (without it, D2 would pass for a random code) | monotonic input-output curves in pattern-separation work (research section 2) |
| D3 | DG more separated than CA3 | on the same similar pairs (0.5 to 0.99), mean GC overlap below mean CA3 overlap by > 2 SE | CA3 more coherent than DG: F1784, F1786 |
| D4 | Repeat stability | mean GC Jaccard for repeats (same place and same event group) >= 2.5 x the mean for pairs with input overlap < 0.1 | GC rate overlap 0.51 against 0.21 (2.4 x), spatial correlation 0.56 against 0.20 (2.8 x); Kim 2022, F1788, F1789; preprint, one lab, summariser-read |
| D5 | Unrelated inputs not above chance | mean GC Jaccard for pairs with input overlap < 0.1 <= the chance Jaccard (from the two active fractions) + 2 SE | Deng 2013 reactivation: same context at chance, different below chance (F1803) |
| D6 | Stability over days | GC active fraction, day 5 / day 1, in 0.8 to 1.25 | as CA3 line 2 and CA1 line 4; DG weights are fixed, so this guards later changes |
| D7 | Second world | D1 to D5 also on world 1170 (4 seeds) | CA3 line 9 practice |
| D8 | Control | with the GC rows permuted across visits within a job, D2b and D4 must FAIL. This checks that the lines measure input structure, not the method. D2 alone is not a control target: a random code passes it trivially, hence D2b | g1-style control for a log-only measure |
| (D9) | Link to CA3 recall | the cores are DG-chosen and CA3 line 5 passes on L1 (0.532 / 0.932) | carried from the CA3 stage, not a new test |
| (D10) | DG off at recall | by construction (DG is silent at the cue30 read); matches "recall in the trained context unimpaired" (F1812) | documented, not tested |

**Score:** D1 to D7 count once each (7 lines; D2 counts only with D2b). D8 must hold for D2 and D4 to count.

Note (2026-11-11, before any DG output was read): the first draft had D8 on D2 and no D2b. A permuted code lowers output overlap, so it would pass D2; corrected before the tool was written.

Not lines, but reported:
- the overlap curve (GC, CA3 against input overlap in 5 bins);
- pairs with the same event at different places, and the same place with a different event;
- GC Pearson against Jaccard;
- the drive-weighted input overlap.

## 4. The first test (Item 41): log-only, 0 EUR, PC
- **Data:** the L1 jobs of Item 38 (results/i38_cloud/results/i38): world 1001 seeds 119, 125 to 128 and world 1170 seeds 116, 117, 119, 120, 53 visits each.
  - The 9 g1 jobs are scored beside them as a second arm (same DG, different cores). They are not for pass.
  - DG does not depend on set 6, so Item 38's CA1 flags do not touch the DG code except through the shared random stream (Item 37b).
- **Tool:** a0/dg_sep.py (new, read-only). It rebuilds R[place] from the world file with cpm.encoder (no simulation, no kernel), builds the input vectors, and computes D1 to D8 and the reported curves.
  - Unit check first, on a synthetic case with known overlaps: identical vectors give 1, disjoint sets give a Jaccard of 0, and the chance Jaccard matches a simulation.
- **No model change, no flag, no kernel.** Bit identity does not apply: the tool only reads saved files.
- **Why not a server:** the data already exist. Approval allows up to 2 EUR, but 0 EUR is enough.
- **Time:** 9 + 9 keep files of about 50 MB each, loaded and scored in about 2 s per job, so about 1 to 3 min in all, plus the tool build. Check >= 4 GB free on the PC first.
- **Brakes:**
  - If the unit check fails, fix the tool before any real file is read.
  - If D8 does not fail on the permuted labels, the measure is broken: report and stop.
- **Next step, after the report and review:**
  - if D2 or D3 fails, the mechanism options in section 7, each as its own item;
  - if all pass, the combined check (CA3 lines 7, 8, 9 plus CA1) as the reviewer set it.

## 5. Cost
- Item 41: 0 EUR (PC, log-only), about 30 min with tool, unit check and report. Day total stays 11.87 EUR.
- A later mechanism item would be declared with its own cost; nothing is planned now.

## 6. Predictions (before any lived-window DG number is computed)
- The input side only was checked while writing this: place-pair EC correlations are mostly near 0, with 14 pairs per world at or above 0.5 (max 0.93).
- Visits per job: 53, of which 38 have an event.
- No DG or CA3 overlap on lived windows has been computed.

| Prediction | P |
|---|---|
| D1 passes (median GC active 2 to 10% per lived window) | 0.45 |
| D2 passes (GC overlap below input overlap on similar pairs) | 0.55 |
| D3 passes (GC overlap below CA3 overlap on similar pairs) | 0.50 |
| D4 passes (repeat >= 2.5 x unrelated) | 0.85 |
| D5 passes (unrelated not above chance) | 0.60 |
| D6 passes (day 5 / day 1 in 0.8 to 1.25) | 0.85 |
| D2b passes (GC overlap rises with input overlap) | 0.85 |
| D8 control behaves (D2b and D4 fail on permuted rows) | 0.85 |
| At least 5 of D1 to D7 pass | 0.35 |

- **Why D1 is uncertain:** lived windows are 1 to about 7 s long (window_ms = 1000 x (1 + log2(1 + dwell))), against the 300 ms read that gave 5%. Longer windows count more cells.
- **Why D2 and D3 are uncertain:**
  - E3's event drive per chosen group (2,250) is above the place drive (1,920; Item 17b). Visits with the same event at similar places may then share more GCs than their mostly-EC input overlap says.
  - CA3 cores are DG-chosen, so CA3 overlap may track GC overlap closely.

## 7. If a line fails: mechanism candidates (not built; each needs its own item)
- **D1 too dense:** stronger GC to DGI to GC feedback. This was tried in Item 16, where it lowered repeat overlap. Or a GC threshold shift. Python parameters only.
- **D2 or D3 fails:** (a) more EC divergence (expansion: more GCs, sparser EC contacts); (b) mossy cells or hilar feedback (models in research section 2); (c) the E3 event drive per group lowered toward the place drive.
  - All are construction parameters (Python, flag off by default, bit-identical when off).
  - Bursting GCs and mossy facilitation (Item 15 D2) need kernel work. The owner's approval of 2026-11-08 holds only "if it's the best approach and you already checked all other ways". It stays NOT started.
- **D4 or D5 fails:** the code is unstable or broad. Look first at the window length (the read) before any mechanism.
- **Adult neurogenesis:** listed by the reviewer as a possible later item; not in this stage.

## 8. Working models (from the research, section 2)
See audits/dg_stage_research.md, "Working DG models (40a part 2)", for the table of settings and the input-output overlap numbers. They are compared with ours in the Item 41 report.

## Working models against the Item 41 result (added after the second Sonnet agent; facts F1820 to F1836)

| Model | GC count, active | Input | Separation result | Ours (L1, Item 41) |
|---|---|---|---|---|
| Chavlis 2017 | 2,000 GC; about 5% active; winner-take-all per cluster of 20 GCs | 400 EC at 40 Hz, 10% active; each GC samples 20% | output distance above input at f1 0.1 to 0.4 (0.43 to 0.64) | 1,600 GC; 16.6% active per lived window |
| Braganza 2020 (eLife) | 2,000 GC, 60 MC, 24 BC, 24 HC | 400 perforant path afferents | R_out below R_in; feedback inhibition adds 0.04 to 0.09 at R_in 0.9 to 1 | similar pairs 0.840 to 0.226 |
| Myers and Scharfman | 1,000 GC, 30 MC, 12 HIPP | 200 EC | separation at 5% input density, none at 10%, failure at 20% | (our GC density is in the failing range) |
| Madar 2019 (slices, biology) | 28 GCs, 102 sets | input spike trains | R_out below R_in in 102 of 102 | |

Read with care: WebFetch summaries; Madar's decorrelation figure is worded ambiguously (F-note).
- None of the four has an input that switches on a fixed ninth of the GCs, as E3 does.
- All of them keep GC activity sparse (about 4 to 5%) by inhibition.
- This supports the Item 42 proposal (lower the event drive), and section 7 (b) (feedback inhibition, hilar cells) as the alternative.
