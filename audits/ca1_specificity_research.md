# CA1 specificity research (Item 37a, 2026-11-11, 0 EUR, no code, no run)

## 1. The question
How does CA3 -> CA1 plasticity become place-specific AND memory-specific, in real hippocampus and in working models? Our set-6 BTSP (top 20% EC gate per place, ET from all CA3 spikes, potentiation to 2.5 w0, no heterosynaptic depression) learned "the cores' CA3 cells are active", not "this half belongs at this place" (audits/2026-11-10_item36b_report.md: wrong place +30.6 vs own +22.6 added spikes; r_B 0.466 vs g1 0.522; CA1 rate day 5 / day 2 = 1.258).

## 2. Fact-library hits used (facts/facts.csv)
- Rule and parameters: F0001, F0601, F1118, F1132, F1176, F1177, F1179 (no weight-sum normalisation in Milstein), F1178 (feedback inhibition stabilises), F1074, F1119, F1070.
- Plateau gating: F0047, F0053, F0164, F0165 (EC3 inhibition lowers plateau probability 2.24 fold), F0051 (tuft Ca: 600 pA alone 50, plus EC 151, plus CA3 60), F1127 (plateau needs timed EC + CA3), F0603, F1036, F1084, F1121 (EC3 sets plateau probability).
- Inhibition: F1124 (Rolotti induction success), F1125 (Milstein 2015 NPY inhibition of dendritic spikes), F1126 (Grienberger 2017 uniform inhibition limits out-of-field excitation), F0571, F0754, F0985 to F0988 (Udakis 2020).
- Heterosynaptic and normalisation: F0248, F0375 (Field 2020 -21.7 +- 4.1% of strongest unpaired inputs, onset 15 to 20 min, cortex), F0371, F1171 (Royer and Pare), F0372, F1172, F0373, F1173 (Chistiakova), F1181, F1182 (Oh 2015 spine shrinkage 21 +- 4%, within 3.4 um), F1174, F1183, F1185, F1188 (no CA1 record of total weight conserved after BTSP), F0364 to F0368 (van Rossum, Rubin, Gutig, Song-Abbott, Billings).
- Magnitudes: F0002 (ramp 6.73 +- 0.73 mV per induction), F0042, F1199 (model spike threshold 15 mV above rest), F1198 (w_ca3_ca1 0.9), F0114 and F0115 (Wu-Maass f_q 0.005).
- New this session: F1771 to F1782 (12 rows, section 7).

## 3. Queries run (all web reading, no email, no downloads)
| # | Database | Query | Used |
|---|---|---|---|
| 1 | Europe PMC | "behavioral timescale" AND CA1 AND (heterosynaptic OR normalization OR competition) | PMC8973416 abstract (F1782) |
| 2 | Europe PMC | "CA3" "CA1" Schaffer plasticity "place field" model "plateau" inhibition SOM | OLM paper PMC12606138 |
| 3 | Europe PMC | ABSTRACT: plateau AND CA1 AND (disinhibition OR somatostatin OR OLM) | J Neurosci 2026 plateau termination (F1779) |
| 4 | Europe PMC | TITLE "behavioral time scale" AND (model OR network) | Wu-Maass PMC11695864; Fan 2023 PLoS CB (CA3 recurrent, not used as example) |
| 5 | Europe PMC | (ABSTRACT CA1 AND plateau) AND (winner OR lateral inhibition OR competition) | 0 hits |
| 6 | Europe PMC | CCK/cholecystokinin AND CA1 AND (place cell OR plateau) | Neuron 2024 CCK abstract read, no plasticity gating number (limit, section 8) |
| 7 | PubMed | BTSP[tiab] AND (heterosynaptic OR normalization OR competition) | 1 hit read (beta-adrenergic CS-burst LTP 2025), not used |
| 8 | PubMed | heterosynaptic plasticity hippocampus CA1 normalization | 6 hits, titles only, none used |
| 9 | PubMed | two queries (Schaffer plateau model; heterosynaptic depression plateau inactive synapses; plateau dendritic inhibition place field) | eutils returned no result object: counted as failed, not as 0 hits |
| 10 | OpenAlex | behavioral timescale synaptic plasticity network model CA1 competition feedback inhibition | Nat Neurosci 2025 representational shifting (F1781) |
| 11 | OpenAlex | CA3 to CA1 plasticity memory specific pattern completion model BTSP | Wu-Maass; Dong 2021; BTSP binding preprint (abstract only, not used) |
| 12 | OpenAlex | synaptic weight normalization place field formation CA1 plateau potential model heterosynaptic | none new |
| 13 | OpenAlex | CA1 place cell memory-specific ensemble CA3 input plasticity instructive entorhinal layer III engram | none new |
| 14 | WebSearch | Rolotti 2022 Neuron local feedback inhibition ... SOM | Rolotti abstract (F1780) |
| 15 | WebSearch | Wu Maass 2025 BTSP content addressable memory | citation details |
Also read in full text: Milstein 2021 (PMC page and facts/papers/text/elife-73046-v3.txt), Grienberger and Magee 2022 (PMC9668747), Wu-Maass 2025 (Europe PMC XML), Udakis 2025 (Europe PMC XML). Full text of Rolotti 2022 and PMC8973416 could not be retrieved (HTTP 500 / browser check page): their rows are ABSTRACT-ONLY. Not found with these 15 queries: a CA3 -> CA1 model that reports place-specific AND memory-specific readout with a heterosynaptic depression term and an explicit measured wrong-place control.

## 4. Working examples
| # | Source (location) | Rule | Plastic synapses | Plateau gate / selection | Depression / normalisation | Sizes and rates | Specificity measured and result |
|---|---|---|---|---|---|---|---|
| A | Milstein 2021 eLife, doi:10.7554/eLife.73046, Results "Weight-dependent model", Methods Eqs. 1, 10-16, 19-21 (F1118, F0601, F1119, F1178) | dW/dt = (Wmax - W) k+ q+(ET x IS) - W k- q-(ET x IS), sigmoids q+, q- with alpha+ 0.24, alpha- 0.09 (depression has the lower threshold) | CA3 place cell -> CA1, 200 inputs per cell, W0 = 1, weight-dependent | Stochastic: p_basal 0.0075 per s, 300 ms plateau, 500 ms refractory; raised by EC (goal), lowered by feedback inhibition R_INH (Eq. 19-20, alpha_basal 0.5) | Depression only for inputs with ET x IS overlap (lower threshold); inputs with no overlap unchanged; no sum normalisation (F1179). Stability from weight scaling and from R_INH cutting plateau probability once population target is reached | 500 CA1 cells; 200 CA3 place cells over ~185 cm; 10 ms step | Place-specific: change only within +-2 to +-6 s of the plateau, so only inputs active at the plateau place move; fields shift toward the goal; text gives no wrong-place control analysis (not found) |
| B | Wu and Maass 2025 Nat Commun, doi:10.1038/s41467-024-55563-6, Results Eq. 1, Figs. 3-5, Methods (F1771 to F1774, F0114) | Binary weights; active input in -6 to +4 s window: 0 -> 1 or 1 -> 0 each with prob 0.5; inactive inputs unchanged | CA3 (m = 25,000) -> CA1-like memory neurons (n = 39,000), f_w 0.6 | Plateau drawn at random per memory item per cell, f_q 0.005, independent across items | Depression of active inputs only (1 -> 0); inactive untouched; no normalisation | f_p 0.005 active inputs; 30,000 items stored | Memory-specific: recall of the stored CA1 trace from a cue with 33% of bits masked; items with up to 30% shared 1s separated; same error for first 100 and last 100 of 10,000 items. Authors state post-firing-dependent rules recruit the same neurons for many traces; stochastic per-item gating avoids it |
| C | Rolotti et al. 2022 Neuron, doi:10.1016/j.neuron.2021.12.003 (abstract; F1780, F1124) | Optogenetic induction of BTSP-like fields (real experiment) | CA3 -> CA1 in vivo | Optogenetic: chosen cell subsets | Recurrent (feedback) inhibition limits how many CA1 cells in a neighbourhood can gain fields; relief of inhibition lets larger ensembles form | In vivo imaging; 2p induction success 42.6% vs 77.8% widefield (F1124) | Single cells reliable, larger co-activated sets fail until inhibition is relieved: competition between CA1 cells is set by inhibition. No place-specificity numbers read |
| D | Grienberger and Magee 2022 Nature, doi:10.1038/s41586-022-05378-6, Fig. 3, 4, 6, Methods model (PMC9668747; F1036, F1084, F1121, F1305) | Plateau-probability model only, no weight rule | EC3 inputs (2,000 Markov chains, 100 per cell) | Plateau = summed EC3 input crosses a threshold set so 20 to 25% of 10,000 cells cross; EC3 tuning near reward or cue enriched; independent draw per cell and time | Subtractive feedforward inhibition (0.05 x sum of chains) | 50 laps of 10 s, 0.1 s step | Over-representation of reward/cue place fields reproduced (about 2 fold predicted, about 3 fold observed); ArchT on EC3 removes it (chi2 P = 8.8e-19). Shows that WHICH cells plateau comes from EC3, drawn per event, not fixed per place |
| E | Udakis et al. 2025 Nat Commun, doi:10.1038/s41467-025-64859-0, Fig. 1D (F1778) | Slice: EC + SC pairing; in vivo OLM manipulation | SC and TA pathways onto CA1 | OLM (dendrite-targeting) activity gates EC-initiated dendritic Ca | With OLM stimulation SC LTP blocked, TA LTD: 0.94 +- 0.22 (SC), 0.46 +- 0.12 (TA), n = 7; OLM activity falls in novel environments | Mouse slice and in vivo | Raising OLM in novel environments raised place-cell stability; inhibition gates where and when plasticity occurs |

## 5. What the sources say about the three failures (reading, not proof)
- **Depression arm of Eq. 1 (check requested).** Eq. 1 depresses a synapse only through W k- q-(ET x IS), so it acts only on inputs whose ET overlaps the plateau within about 2 to 6 s; inputs with no overlap are not changed (Milstein Fig. 6 supp. 3 text, F1775). q- has the lower threshold (alpha- 0.09 vs alpha+ 0.24, F0601), so a small overlap gives depression and a large overlap gives potentiation. In ca1learn each window is one visit, so all CA3 spikes of the window are in-window: no input is "far from the plateau", and the depression arm can only act on weakly active inputs. Inputs of other places and other memories are never in the window and are never depressed. That matches the lack of any place-specific depression we see. Real BTSP gets place-specificity from the inputs' timing (place-tuned CA3 cells), not from depression.
- **Memory specificity** in the working example with a real memory test (B) comes from plateau draws that are independent per memory item. Our gate is the same 20% of cells for every memory at a place, i.e. exactly the "same neurons recruited" case B warns about (F1774).
- **Place specificity.** In real CA1 a learned CA3 ramp is subthreshold (6.73 mV mean per induction, F0002, against about 15 mV from rest to threshold in our model, F1199); firing needs EC coincidence (F1127, F0051). Our W up to 2.5 w0 on all core synapses can make the core alone suprathreshold, which would explain "wrong place >= own place" [MODEL-ASSUMPTION: not measured; needs the dW check below].
- **Rate climb.** Milstein stops the climb by lowering plateau probability as population activity rises (F1178, Eq. 19-20) and Rolotti shows recurrent inhibition limits co-induction (F1780). Our set 6 has neither.

## 6. Ranked candidates (all inside a0/ca1learn.py, set 6 only, new env sub-flags default off, new rng stream so flag off is bit-identical)

### Candidate 1: calibrated weight cap plus heterosynaptic sum conservation on plateau cells
- **Equations.** After the Eq. 1 update of plateau cell j (Milstein Eq. 1, F1118), for its set-6 weights W_ji:
  - cap: W_ji <- min(W_ji, w0_ji (1 + G)), with G chosen so the full core (all N_core synapses at the cued rate) adds at most V_ramp = 6.7 mV at the soma: sum_i (W_ji - w0_ji) u_ji <= V_ramp. u_ji = mV per unit weight per spike. V_ramp from F0002 (6.73 +- 0.73 mV); threshold distance 15 mV (F1199). u, G: [MODEL-ASSUMPTION], from the existing dW check (compute, do not tune on outcomes).
  - conservation: S_j = sum_i W_ji; if S_j exceeds S_j,0 (1 + c): W_ji <- W_ji (S_j,0 (1 + c) / S_j) over all inputs of cell j, or only over inputs with ET below a floor (unpaired inputs). c = 0 (strict) as default; Field 2020 gives a magnitude for unpaired-input depression, -21.7 +- 4.1% of the strongest (F0375, cortex slice, 15 to 20 min delay), useful as an upper bound on per-update depression of unpaired inputs [MODEL-ASSUMPTION for CA1 and for the update timing].
- **Source status.** Cap: F0002 and F1199 (sourced scale). Conservation: concept in F0371, F1171, F1172, F1173 (qualitative, abstract only); no primary record that CA1 BTSP conserves total weight (F1188, F1179), so the strength is a model choice.
- **Predicts.**
  - Wrong place not lower: should improve; the core alone can no longer cross threshold, so own place (EC coincidence) beats wrong place. Main prediction, falsifiable by the 1-day dW check.
  - r_B not above control: little direct effect (target cells still the EC top 20%); may rise slightly because non-core place-driven inputs are depressed relative to the core.
  - CA1 rate climb: should drop; the sum cannot grow, so mean CA3 drive per CA1 cell is bounded.
- **Main risk.** If the cap is set so low that learning vanishes (median potentiated W under 1.2 fails the old gate); and conservation depresses the place-driven CA3 inputs that carry place information, which could lower r_B at the own place too.

### Candidate 2: per-memory plateau gate (independent EC3 draw per memory event)
- **Equations.** Replace the fixed per-place gate by a per-(group g, place p) gate: score_gj = rho z(D_pj) + sqrt(1 - rho^2) xi_gj, with D_pj the EC drive to CA1 cell j at place p (as now), z a z-score over cells, xi_gj ~ N(0,1) from rng [seed, 40, g] (new stream); plateau-eligible = top 20% of score_gj; then pw and onset as now. Grounding: plateau = EC3 sum crossing a threshold with per-event random chains (Grienberger and Magee Methods, F1084, F1121), per-item independent plateaus (Wu-Maass f_q 0.005, F0114, F1771, F1774). rho: [MODEL-ASSUMPTION], suggested 0.5 stated before any run; rho = 1 reproduces the current gate (flag-off check).
- **Predicts.**
  - Wrong place not lower: no direct effect (the cap in candidate 1 is what acts on it); small gain only because fewer cells share all memories.
  - r_B above control: the main target; CA1 patterns of different memories at one place become different, so r_B (own memory) separates from r_B_other and from g1 if completion adds the memory-specific cells. Expected gain unknown; g1 also gets the same gate, so a gain should show as L1 minus g1 widening.
  - CA1 rate climb: neutral (same number of plateaus).
- **Main risk.** Cells outside the EC top 20% have weak EC drive at the place, so at the own place they may not fire when the core is cued unless W is large; this can lower r_B at the own place and interacts with the cap of candidate 1.

### Candidate 3: feedback-inhibition control of plateau probability, with a per-window cap on plateau cells (competition between CA1 cells)
- **Equations.** p_plateau = p_base(h_s, window) x s_desc(R_CA1 / R_target; alpha = 1, beta) where R_CA1 is the CA1 population rate of the previous plastic window (recorded) and R_target = 0.55 Hz (S10c). Same form as Milstein Eq. 19-20 (F1119, F1074: R_INH = lambda sum_k R_CA1,k; p_k = s(R_INH, alpha_basal 0.5, beta_basal) when R_INH < alpha_basal, else 0). Alpha_basal is Milstein's normalised value; our R_target mapping is [MODEL-ASSUMPTION]. Optional k-winner cap: at most k_max plateau cells per (g, window), k_max from Rolotti's ensemble-size limit (qualitative only, F1780) so [MODEL-ASSUMPTION].
- **Predicts.**
  - Wrong place not lower: none.
  - r_B above control: none or slightly negative (fewer plateaus, slower learning).
  - CA1 rate climb: directly reduced; plateaus stop when CA1 reaches target, as in Milstein (F1178).
- **Main risk.** Only treats the rate failure; as built, CA1 is below target (0.464 vs 0.55 Hz) so the factor is near 1 and the effect may not show. Would matter only with longer runs.

Suggested order of a next test (for the reviewer): candidate 1 first (sourced scale, direct test of the wrong-place failure via the dW check), then candidate 2, tested separately so the effects are not confounded. Candidate 3 only if the rate climb persists.

## 7. Facts added
facts/facts.csv rows F1771 to F1782 (12 rows): F1771 Wu-Maass sizes; F1772 Wu-Maass rule; F1773 Wu-Maass recall tests; F1774 same-neuron recruitment statement; F1775 Milstein unaffected inputs; F1776 Milstein depression at depolarised inputs; F1777 Milstein Eqs. 19 to 21; F1778 OLM slice numbers (Udakis 2025); F1779 plateau termination by dendritic inhibition (J Neurosci 2026); F1780 Rolotti 2022 abstract; F1781 Nat Neurosci 2025 representational shifting; F1782 CS-burst competition (J Neurosci 2022). VERIFIED: F1771 to F1778; ABSTRACT-ONLY: F1779 to F1782.

## 8. Limits
- Wu-Maass and Milstein are model papers; none reports a wrong-place control, so no source shows our exact failure mode being fixed by any of the three candidates. Not found with these 15 queries: a CA3 -> CA1 model with measured wrong-place versus own-place cue response after BTSP.
- Rolotti 2022 and the J Neurosci 2022 competition paper were read at abstract level only; PubMed eutils failed for three queries (no result object), so PubMed coverage is thin. CCK and SOM interneuron gating of plateaus: only OLM (Udakis 2025, J Neurosci 2026) read; no CCK number found.
- Field 2020 (F0375) is cortex, slice, minutes-to-hours; applying it per update window is a model choice.
- The explanation that the core alone is suprathreshold at the wrong place is a hypothesis from the report's numbers, not a measurement; the dW check should record the per-cell core drive (mV) at the wrong place.
- Why CA3 "recruited" moved per seed when only set 6 changes is not addressed here.
- Section 4: A, B, D and E are from full text read this session or from local facts; C is abstract level plus F1124.
