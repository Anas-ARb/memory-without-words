# Check of the membership and CA3 overlap audits (2026-11-07)

Adversarial check, Opus. Read-only except this file and facts/facts.csv. No model code, no run, no design. Primary texts fetched from Europe PMC full-text XML or the PMC HTML page (generic client name, no email, no key, no .env opened): PMC5149530, PMC11893454, PMC11112642, PMC9612916, PMC12705066, PMC3929854, PMC6729865, PMC4284589, PMC5300955, PMC5063500, PMC10611715, PMC4169172; Bahar 2011 from facts/papers/text/zns12270.txt. Model numbers from results/fcheck/post_fc.json (seed 115, cap 8, g66, x 0.75) and audits/2026-11-07_g2_split_and_burst_design.md.

Verdicts: CONFIRMED 27, CORRECTED 8, OVERSTATED 3, UNVERIFIABLE 1 (39 claims).

## A. Membership literature (audits/2026-11-07_membership_literature.md)

| # | Claim | Source says (place) | Verdict |
|---|---|---|---|
| 1 | Kastellakis: 400 E, 100 I; stimulus-to-E synapses the only plastic ones; ISIs of 1 h or more, no spiking in between; 36 h consolidation; excitability = less somatic spike adaptation (F1696) | all four sentences found, Experimental Procedures | CONFIRMED |
| 2 | Kastellakis: interaction 1 to 5 h enhanced vs 1 to 2 h static (F1697) | Results, Fig 5 text | CONFIRMED |
| 3 | Kastellakis: coding population +20% to 60% at 1 h, listed as an enhanced-vs-static result (F1697, audit table) | "under all conditions ... 20%-60% increase at 1 hr"; first-memory gain "independent of the PRP condition and neuronal excitability"; overlap rises under static excitability too | CORRECTED: not an excitability effect; capture gives the 1 to 2 h sharing, excitability only extends the window |
| 4 | Kastellakis: overlap above baseline at 5 to 10 h only with enhanced excitability; 24 h at baseline; window "does not extend beyond 12 hr" | Results, Fig 6 text; the 12 h is the imposed AHP reduction (Fig 1 text), not a result | CONFIRMED |
| 5 | Kastellakis weak-strong window -5 to +2 h vs -2 to +2 h (F1506) | Results, Fig 4 text | CONFIRMED |
| 6 | Sehgal 2025 Fig 7: F(2,36) = 17.8, 54.7, 344.4, 61.9 (c to f), all p < 0.0001; separate dendrites F(2,36) = 25.49 encoding, 66.2 recall; 10 trials (F1713) | Fig 7 legend, word for word. 61.9 is the model x interval interaction for co-recall (panel f); "equal at 5 h, 2 d, 7 d" is the authors' Dunnett reading within the lesioned model | CONFIRMED |
| 7 | Sehgal 2025: lesion sets X_dend = 0 and p_LTP = 0.32; a_exc +10%, beta_adapt +28% when X_soma > 0.1; somatic excitability kept | Methods, Eq 9 paragraph | CONFIRMED |
| 8 | Sehgal 2025: plastic synapses described are the memory inputs, no recurrent plasticity | Methods describe only memory synapses onto random dendrites (weights 0.16 to 0.36, Suppl Table 2); absence of recurrent plasticity cannot be proven from the text | CONFIRMED (as "described") |
| 9 | Delamare JN: rate model, N 60, 30 inputs, E 3.5, tau 24 h, theta 6 Hz, eps_0 half-normal SD 0.5, jump 2.9 s after tagging, I0 6, I1 0.9; CA1 set E 4, tau 12 h, theta 4 Hz (F1698) | Methods Eq 4 paragraph; parameter table | CONFIRMED |
| 10 | Delamare: overlap higher at 6 h than 24 h; falls with higher I0 and shorter tau_eps; fear to 5 h context not 7 d (F1699) | Results; Figs 2, 3, 6 text | CONFIRMED |
| 11 | Delamare: the fixed-excitability scenario (Fig 7c) "not read"; test rated "A-by-delay" | Results text: "In contrast, no overlap was observed when excitability was kept fixed (Fig. 7c)" | CORRECTED: a true rule-off run exists; Delamare is strength A |
| 12 | Fuchsberger model: 10 x 10, tau_e 10 min, burst trace tau 5 ms, burst threshold 1.1, firing threshold 0.4, 0.25 on neurons 3 and 6 (F1703) | Methods, Computational modeling | CONFIRMED. Note: the cells that get LTP are picked by lower firing threshold, i.e. postsynaptic excitability again |
| 13 | Fuchsberger experiment: NMDA-dependent silent trace converted about 10 min later by bursts with dopamine (F1704) | Abstract; Results first section (135% +- 14.9%, n = 9) | CONFIRMED |
| 14 | Cupolillo 3 h: 2.64 +- 0.65 vs 3.59 +- 0.62 Hz at 200 pA, p = 0.51; Ri 253 +- 35 vs 210 +- 19 MOhm, p = 0.57; RAM+ more excitable at 24 h (F1710) | Results, Fig 3 text. 200 pA is "just above rheobase"; FLEN+ is numerically lower. RAM Ri 323.7 +- 14.1 vs 396.1 +- 15.2, "p = 0.68" as printed (odd for those SEMs; not resolved) | CONFIRMED |
| 15 | Cupolillo RAM fraction 3.54% (F1301) | "% RAM+ vs. mCherry+ neurons, HC 1.13 +- 0.18%, CFC 3.54 +- 0.77%, n = 5, p = 0.03", Fig 3 suppl 1B, C | CONFIRMED (value) |
| 16 | 3.54% "matches the model core" (ca3_overlap audit) | it is a share of virus-infected cells, the home-cage background is 1.13% (learning excess about 2.4%), and the authors say labelling was "not to the same extent as in previous reports" | OVERSTATED: a tag fraction, likely a lower bound, not an engram size |
| 17 | Sehgal 2014: 9 of 28 changed at 24 h; AHP smaller at 1 h (n 13) and 24 h (n 28); adaptation reduced at 24 h only; only changed cells had the smaller AHP (F1709) | Results, Figs 3, 4, 6, 7 legends | CONFIRMED. Caveat: unlabelled LA cells, so 32% is not tied to memory membership |
| 18 | Count meeting the bar = 3 (Kastellakis, Sehgal 2025, Delamare JN), O'Donnell borderline | see recount | CONFIRMED (Delamare stronger than stated) |
| 19 | All three carry membership as postsynaptic excitability | Kastellakis: somatic excitability plus PRP capture (capture alone gives the 1 to 2 h sharing); Sehgal: branch excitability plus branch cluster bias, both postsynaptic; Delamare: postsynaptic threshold | CONFIRMED, with the capture nuance |
| 20 | Effect is MORE sharing, not exclusion | all three report raised neuronal overlap. Delamare Fig 5 also shows competition through global inhibition, which excludes non-excitable cells from the new engram, not other memories' cells | CONFIRMED |

Recount (bar: a membership-carrying rule switched on vs off, effect measured on other memories):
- Kastellakis 2016: meets (enhanced vs static excitability; overlap of memory 2 with memory 1).
- Sehgal 2025 Fig 7: meets (dendritic excitability and cluster bias removed; co-recall lost).
- Delamare JN 2024: meets, now on a true off run (fixed excitability: no overlap), plus the delay and tau sweeps.
- O'Donnell and Sejnowski 2014: not rechecked in depth; stays borderline.
- Fuchsberger 2022, Auth 2020, Delamare eLife, Luboeinski 2022, Tully 2014: do not meet (no second memory, no on/off of a membership rule, or the lesion was LTD).
Count: 3 meet, 1 borderline. Unchanged in number. In all three the carrier is postsynaptic and the effect is more sharing; none gates presynaptic cells.

## B. CA3 overlap data (audits/2026-11-07_ca3_overlap_data.md)

| # | Claim | Source says (place) | Verdict |
|---|---|---|---|
| 21 | Vazdarjanova: CA3 A/A 0.81 +- 0.03, A/B 0.02 +- 0.06 (p = 0.61); CA1 0.76 +- 0.10, 0.18 +- 0.08 (p = 0.02); n = 4 per group; 20 min rest (F1657, F1658) | Results para on Fig 4; Methods (6 min epochs, 20 min home cage) | CONFIRMED |
| 22 | Similarity formula (F1659) | Methods, "Calculation of similarity scores", steps 1 to 6 | CONFIRMED |
| 23 | A/A' groups equal (p > 0.82); CA3 > CA1, F(1,22) = 14.16, p = 0.001 (F1660) | Results, Fig 4 legend | CONFIRMED |
| 24 | "about 243 CA3 cells per rat" | not in the text read (HTML page; tables not seen) | UNVERIFIABLE |
| 25 | Derived 84% and 19.6% (F1661) | see arithmetic below | CONFIRMED |
| 26 | Alme: 342 cells, 210 active, 30 per animal, 46.1 +- 8.6 per room summed, 39 / 30 / 13%, 21/342 (F1665) | Results, Fig 3B text (full text, PMC HTML) | CONFIRMED; tag UNCHECKED-SUMMARY to VERIFIED |
| 27 | Alme: rooms "within a day" (audit Table 1) | "recorded over two consecutive days ... Five new rooms were introduced each day" | CORRECTED |
| 28 | Alme: "overlap of active-cell samples" Z = 0.51, P = 0.61; same room Z = 10.4; PV r 0.08, 0.65, 0.49 (F1666) | numbers exact (Z = 10.4, df 477); the measure is overlap of normalised firing rates (mean product across cells) | CORRECTED (measure label); tag to VERIFIED |
| 29 | GoodSmith: 29% CA3 active per room; overlap 0.13 +- 0.01 = shuffle (p = 0.43); 7/227 = 3.08% (F1662, F1663) | Results; Fig 7B, C | CONFIRMED. The 29% rests on 28 histology-assigned CA3 cells (6/28 silent) |
| 30 | GoodSmith ratio "about 0.6 of the 5% line" | 7/227 counts session pairs whose ratemap correlation beat the shuffle 95th percentile; expected 11.35, SD about 3.3; authors: "not ... any more than expected by chance" | OVERSTATED: it is "at chance", not a 0.6 overlap ratio |
| 31 | GoodSmith chance 0.331 for 2 or more of 4 rooms (F1664) | 0.71^4 = 0.2541; 4 x 0.29 x 0.3579 = 0.4152; 1 - 0.6693 = 0.331 | CONFIRMED |
| 32 | Bahar: CA3 stable 62% vs chance 25%, CA1 32%, chi2 22; binary 60% CA1, 80% CA3; CA3 rate index 0.85 +- 0.05 vs independent 0.77 (KS p 0.8); CA1 stable 29% (F1667, F1668) | local text, Results (Figs 3, 4d, 7) | CONFIRMED |
| 33 | Schmill 2023 species "not checked" (F1670) | Methods: nineteen male C57BL/6J mice | CORRECTED (mouse) |
| 34 | Cai t7 = 3.00, p = 0.02 (F1669); Denny CA3 A > B p = 0.03, 4.04% vs 1.63% (p = 0.1), 5 d (F1671); Schmill p = 0.0273, CA3 about 3x DG | Extended Data Fig 1 legend; Denny Results, Fig 3H; Schmill Results | CONFIRMED |

Arithmetic for 25. Assumption: both epochs have the same active share p (paper: epoch 1 and 2 shares not different, CA3 p = 0.57) and p = 0.18, the abstract's rounded all-group value, not the A/A or A/B group values (Fig 3c, not read). Then min(E1,E2) = p and joint D = p^2 + S(p - p^2), so D/p = p + S(1 - p).
- A/A: 0.18 + 0.81 x 0.82 = 0.18 + 0.664 = 0.844 = 84%; D = 0.152; D / p^2 = 0.152 / 0.0324 = 4.7.
- A/B: 0.18 + 0.02 x 0.82 = 0.196 = 19.6%; D / p^2 = 1.09. With S at +- 1 SEM (-0.04 to 0.08): 14.7% to 24.6% of one ensemble. Chance is 18%.

## C. Comparisons with our model

Facts from post_fc.json (seed 115): bite test core 219 cells, danger 358 (not 281; 281 is the across-seed mean, g2 audit: 225 and 339). Cells outside the test core but in some other core: bite 102 + 804 = 906, danger 178 + 589 = 767, so union = 219 + 906 = 358 + 767 = 1,125 = 14.1% (CONFIRMED). The model has at least 15 cores (9 groups at several places: danger@1, 10, 12, 23; bite@4, 6, 11; sale@1, 3, 23; meal@0, 14; sleep@4; talk:nell@4; talk:mara@11 seen in the top lists), sized about 20 to 358 cells; danger's other-place cores are 61 to 79, bite's 59 and 69.

| # | Claim | Recomputed | Verdict |
|---|---|---|---|
| 35 | Union 14% vs 13.3% for 4 independent cores of 3.5%, ratio 1.05 | 0.965^4 = 0.867, so 13.3% is right arithmetic, but the model is not 4 equal cores. The independent union needs every core's size; post_fc.json keeps only the top 8 per cue | CORRECTED: the 1.05 and "union is what independence gives" are withdrawn; UNVERIFIABLE from saved files |
| 36 | 40% of cued cells in another core | (43 + 39 + 78 + 68) / (110 + 110 + 179 + 179) = 228 / 578 = 39.4%; per cue 39.1, 35.5, 43.6, 38.0% | CONFIRMED |
| 37 | Chance about 10% (k = 3 cores of 3.5%), ratio 4.0 | Chance is the share of CA3 in the union of the other cores, U. U = cells outside the test core in other cores + test-core cells in other cores; the second term estimated from the cued half: bite 0.373 x 219 = 82, danger 0.408 x 358 = 146. U = 906 + 82 = 988 (12.4%), 767 + 146 = 913 (11.4%). Ratios 37.3 / 12.4 = 3.0 (bite), 40.8 / 11.4 = 3.6 (danger); pooled 39.4 / 11.8 = 3.3 | CORRECTED: about 3.3x, range 3.0 to 3.6 (1 seed) |
| 38 | Danger core shared with its own other-place cores 32%, chance 6.9 to 10.1%, ratio 3.2 to 4.6; bite 21%, 2.1 to 3.0 | those cores are 61, 67, 79 cells (danger) and 59, 69 (bite), not 281. Independent chance: 1 - (1 - 79/8000)(1 - 67/8000)(1 - 61/8000) = 2.57%; 1 - (1 - 59/8000)(1 - 69/8000) = 1.59%. Ratios 32 / 2.57 = 12.5, 21 / 1.59 = 13.2 (sizes seed 115, shares from the g2 audit's means) | CORRECTED: about 12 to 13x, not 2 to 5x |
| 39 | Core 3.5% is 5.1x sparser than catFISH 18% | 18 / 3.51 = 5.1 holds for the test cores only; other cores are about 0.3 to 1% of CA3 | OVERSTATED as a model-wide figure |

Is the chance model right? No, on three counts:
1. Wrong cores: equal 3.5% cores with an assumed k do not describe the model; chance must come from the actual union of other cores (row 37).
2. Wrong analogue: the bridge-cell count mixes same-memory cores. Summed per-core counts (overlaps not removed) put up to 28 of 43 bridge cells (bite rep 0: bite@6 12, bite@11 16) and up to 70 of 78 (danger rep 0: 22 + 23 + 25) in the memory's own other-place cores. The data analogue, two different rooms, compares different experiences. The other-memory-only share and its chance cannot be computed from post_fc.json (top 8 cores only).
3. Independence ignores built-in sharing. Cores at the same place share EC drive, and same-memory cores share by design, so random placement is a floor, not the expected value.

Corrected reading: cued cells sit in other cores about 3.3x as often as random placement predicts (rat CA3 between rooms: about 1.0 to 1.1). Most of that excess is likely the memory's own other places, where sharing is about 12 to 13x chance. Whether other-memory sharing is above chance is open; it needs per-core membership, which the run did not save.

## D. facts/facts.csv changes (F1673 to F1695 not touched)

- Values or tags changed: F1665 (tag to VERIFIED, value completed, two days), F1666 (tag to VERIFIED, measure renamed, values completed), F1670 (species to mouse), F1697 (20 to 60% is under all conditions), F1699 (fixed-excitability off run: no overlap).
- checked_by and used_in updated after a primary-text check, values unchanged: F1657 to F1664, F1667 to F1669, F1671, F1696, F1698, F1703, F1704, F1709, F1710, F1713.
- Not changed: F1301 (value confirmed, caveat here), F1106 (outside range; its "about 30 active cells per animal" is confirmed, tag still ABSTRACT-ONLY).

## E. Unreachable or not done

- Vazdarjanova "about 243 CA3 cells per rat" and per-group active shares (Fig 3c): not in the text read.
- Figure values: Kastellakis Figs 5, 6, Delamare Figs 2, 6, 7, Sehgal 2025 Fig 7, Cupolillo RAM+ firing rates: not read.
- O'Donnell and Sejnowski 2014, Rashid, Cai excitability, Mocle, Auth, Tully, Luboeinski, the abstract-only rows (F1700 to F1702, F1705 to F1708, F1711, F1712, F1714 to F1720): outside this check.
- Other-memory-only bridge share and the independent union: need per-core membership not saved by the fcheck run.
