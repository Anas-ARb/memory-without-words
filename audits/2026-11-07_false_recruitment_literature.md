# False recruitment under a partial cue: who kept non-memory cells quiet (2026-11-07)

Literature only. No code change, no run. Facts added to facts/facts.csv as F1618 to F1634 (used-in = this file). Tags: VERIFIED (read in full text), ABSTRACT-ONLY, DERIVED (my arithmetic, shown), NOT FOUND. Preprints are marked "not peer reviewed". No email or personal detail was sent to any service (generic client name "lit-search-client/1.0", no mailto, no Unpaywall).

**Correction (Opus check, `audits/2026-11-07_tiny_models_check.md`):** the plain statement below overstates the three tiny models. No model shows a counted zero false cells under a partial cue with shared cells. Bush patterns are disjoint and its zero-background test measures spike order; de Almeida ran the criterion on the complete pattern; Aguiar in-degree is 120, not 80.

## Plain statement

**No published model found reports a numeric count or fraction of non-memory cells that fire under a partial cue in a spiking network of 1,000 cells or more (F1634, NOT FOUND).** What exists falls in two groups.

1. **Explicit false-firing criterion under a partial cue: 3 examples, all tiny, all report "zero".** Bush 2010 (100 cells, cue 5 of 10), de Almeida 2007 (30 cells, cue 6 of 7), Aguiar 2006 thesis (200 cells, cue 80%; from the 2026-11-05 audit). None prints a nonzero false-cell count or a precision number. They show that false cells can be absent; they do not show the size of a trade-off like ours (8,000 cells, core 281).
2. **Precision-like measure (a correlation or rate contrast that false cells lower), partial cue: 5 examples.** Mishra 2016 (3,000 cells, cue 50%), Guzman 2016 (330,000 cells), Luboeinski and Tetzlaff 2021 (1,600 E, cue 50%), Kopsick 2024 (about 84,000 cells, cue 50% down to 30%), Berger and Agnes 2026 preprint (100 cells). None gives a false-cell count; the false-cell content has to be inferred. I show below (F1631, F1632, DERIVED) that a positive Kopsick-style accuracy at our geometry still allows up to about 100 false cells (precision about 0.68), so none of these five demonstrates precision of 0.9.

**Number that meets the owner's bar (a false-recruitment or precision-like measure under a partial cue): 8 (3 explicit at 30 to 200 cells, 5 indirect). Number with a false-cell count at network size we use: 0.** Fewer than 3 examples give a false-recruitment value that could be compared with our 140 cells: only the three zero-statements. Near misses are listed separately (section 4) and are not counted.

## 1. Our model and what it does (from audits/2026-11-07_r34_result.md and 2026-11-07_target_cue.md; not re-run)

8,000 E and 1,000 I (one interneuron type, no I to I), core 281 (3.5%), cue 50% of the core, recruited 0.51 of the uncued core with 140 false cells (precision 0.62, DERIVED in r34 audit: 210 true / 350 active = 0.60) at cap 8, drive 0.75; target recruited at least 0.5 with precision at least 0.9 (at most about 23 false cells). Raising cap or lowering CA3 to CA3i drive moves along one line (r34 table).

## 2. Comparison table

Row order: ours first; then group 1 (explicit false-firing criterion); then group 2 (precision-like measure). "Spiking" says what the model really is. NF = NOT FOUND in what I read.

| Model and citation | Spiking or not | Network size | Active fraction / memory size | Cue fraction | Completion measure and value | False-recruitment measure and value | Inhibition (type, timing, interneuron types) | Weight normalisation | Sparse coding | Dendritic or nonlinear rule | WTA or equivalent | Connection prob. | Recurrent weight / strength ratio | What they say keeps false cells quiet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Ours** (S10c, r34) | spiking LIF | 8,000 E, 1,000 I | 3.5% (281 cells) | 50% | recruited 0.51 of uncued core (cap 8, drive 0.75) | 140 false cells; precision 0.62 | global CA3i feedback, one type, no I to I; E to I 0.04 x 8, I to E 0.12 x 3 (from 2026-11-05 note) | per-cell incoming sum conservation + excitability homeostasis | none beyond core size | none | none | 0.057, in-degree 456 | cap 8 on 4x baseline (note) | open: cap and drive move along one line |
| **Bush et al. 2010** PLoS CB (F1547, F1548, F1622) | spiking (IF) | 100 E, no I cells | 10% (10 of 100) | 50% (5 of 10), 1 ms, scored 20 ms | over 90% accurate recall | erroneous firing (any cell outside the pattern) none in 1000 simulations (VERIFIED) | global theta-modulated input, switched off at recall; no interneuron types | STDP; soft bounds (NF) | patterns 10% | none | none | full | mean auto weight about 0.7 wmax; background about 0.01 wmax (DERIVED ratio about 70, 2026-11-05) | zeroing all background weights removed all incorrect firing (dual-coded test); background weight scale mattered more than assembly weight scale |
| **de Almeida et al. 2007** Learn Mem (F1549, F1550) | spiking (IF) | 30 E | 23% (7 of 30) | 86% (6 of 7), not swept | recall in 1 to 2 gamma cycles | pass = no non-memory cell fires and no memory cell fires twice (VERIFIED), zero | one synchronous GABA pulse after the first spikes (gamma, E%-max); delay 0 to 5 ms and amplitude 0 to -300 pA all pass; no interneuron cells | Willshaw weights 0 or 0.71 imposed | 23% | none | gamma winner-take-all by one inhibitory pulse | learned/imposed, none fixed | 0 to 0.71 | cells outside the pattern receive no learned weight, and the first-spike-triggered inhibition cuts later cells; robust to delay |
| **Aguiar 2006** thesis (F1556 to F1560) | spiking | 200 E, 20 I | 5% (10 cells) | up to 80% perfect; 60% cue 70 to 90%; under 40% none | all pattern cells fire | pass = no spurious cell; failures are partial recall (counts NF) | feedback interneurons hold CA3 at 5%; EC volleys 10 Hz imposed | soft-bound STDP | 5% | none | feedback I fixing activity at 5% | in-degree 80 of 200 (40%) | threshold set so 6 to 7 active recurrent inputs fire a cell | recurrent peak conductance sized so only cells with at least 6 to 7 active inputs fire; interneurons clamp total activity |
| **Mishra et al. 2016** Nat Commun (F1620) | IF neurons in discrete recall cycles (not a continuous spiking simulation) | 3,000 | 10% (300 cells) | 50% valid firings, 0 spurious | correlation of original and retrieved: perfect after 3 cycles (symmetric STDP, g1 0.3); capacity 58.1 vs 4.5 patterns (asymmetric, g1 0.1) | spurious firing "expected to increase" in failures; count NF; Pearson-type measure | global inhibition proportional to total activity of the previous cycle (g1 x S) | bounded weights 0 to 1 | 10% | none | activity-proportional global inhibition (soft k-WTA) | 0.5 | binary 0/1 synapses | g1 x S inhibition; confounded with rule change (g1 and STDP rule changed together) |
| **Guzman et al. 2016** Science (F1621) | threshold model in recall cycles, real-size | 330,000 | 0.1% (330 cells); 0.2% rescues at p 1% | degraded cues (level in supplement, NF) | pattern correlation; capacity about 45,000 patterns at p 3% | no false count; correlation | activity-proportional inhibition factor g1 = 0.0072; recall only in a narrow g1 range | clipped Hebbian (0 or 1) | 0.1% | none | g1 x S | 3% (1.5% impaired, 1% abolished) | binary; 3 inputs fire a cell | sparse activity plus activity-proportional inhibition |
| **Luboeinski and Tetzlaff 2021** Commun Biol (F1538 to F1542, F1623) | spiking (current-based LIF) | 1,600 E, 400 I | 9.4% (150) | 50% (75 of 150), 0.1 s | Q = (mu_ans - mu_ctrl) / mu_as; pass mean Q at least 0.03 | control (non-assembly) rate relative to the stimulated rate; control "should remain relatively silent"; basal 0.5 to 1.0 Hz; values only in figures (NF) | constant I weights, one I type; strong I kills recall, weak I runaway | STC, early and late plasticity | 9.4% | none | none | 0.1 | w_ei 2 h0, w_ie 4 h0; assembly weights NF in text | moderate constant inhibition window; control still partly recruited |
| **Kopsick et al. 2024** J Comput Neurosci (F1543 to F1546, F1624) | spiking | 84,053 (about 75,600 PC DERIVED), 7 interneuron types | 0.33% (275) | 50% default; holds to 30%; weak at 5% | accuracy = (PCC out - PCC in) / (1 - PCC in); positive to 30% cue | "pattern specificity" = cued assembly vs non-cued assemblies (numbers in Fig 7 only); overlap 20% leaves accuracy flat, specificity drops | constant; axo-axonic, basket, basket CCK+, bistratified, ivy, MFA-ORDEN, QuadD-LM; no gamma-gated inhibition | downscaling; max weight cap scaled 1/size (about 6000/size) | 0.33% | none | none | NF in text | cap 10 to 40 | no interneuron ablation; keeps assemblies sparse and caps the sum of weights |
| **Berger and Agnes 2026** bioRxiv, not peer reviewed (F1626, F1627) | spiking, compartmental dendrites | 100 (80 E, 20 I) | 20% | initial cue fraction swept; reliability R = 1 minus smallest cue giving overlap above 0.9 | Pearson overlap; 100 ms cue matches a binary net; 1 s matches clamped | non-members "remain inactive and hyperpolarised" (qualitative); no count | local dendritic E-I balance; blanket vs matched inhibition; branch-selective shunting (NOS neurogliaform-like); WTA readout | perceptron-derived weights | 20% | NMDA plus GABA-B/KiR bistability; soma-only cell cannot reach the depolarised state | lateral-inhibition WTA readout | sparse (perceptron constrained) | nS values in supplement | dendritic bistability makes binary-like states; branch gating limits cross-set interference |

## 3. Mechanism by mechanism: who uses it, and the evidence that it lowers false recruitment

Evidence ranks: **A** = the paper removed or varied the mechanism and reports false or spurious activity or a measure that false cells lower; **B** = comparison with a confound, or only the measure moves; **C** = present or argued, no test in what I read.

| Mechanism | Used by | Evidence in the paper | Rank and tag |
|---|---|---|---|
| **Weak background weights (non-memory synapses)** | Bush 2010; de Almeida 2007 (weights exactly 0); Kopsick (SNR assembly vs non-assembly weight, plateau above 94%) | Bush: setting all background weights to 0 removed all incorrect firing; background scale mattered more than assembly weight scale (F1622). Kopsick: overlap raises false-ish activity (specificity drops) but weights not varied alone | A for Bush (dual-coded test, 100 cells), VERIFIED |
| **Global feedback inhibition tied to total activity** | Mishra 2016; Guzman 2016; Aguiar 2006 (holds 5%); Kamijo 2026 | Mishra: g1 0.3 vs 0.1 differs in spurious firing but STDP rule differs too (B). Guzman: recall only in a narrow g1 range (qualitative). Kamijo: an 8x range of inhibition shifts recall 0.71 to 0.82 at C_RC 150 and does not move the collapse boundary (F1619) | B, VERIFIED. Strength of inhibition alone does not rescue (Kamijo, preprint) |
| **Inhibition window (too strong kills recall, too weak runaway)** | Luboeinski 2021 | high II with low IE gives runaway and lost recall (Fig 2.4) | B, VERIFIED |
| **Gamma timing / E%-max (first-spike-triggered delayed inhibition)** | de Almeida 2007; Renno-Costa 2014 (3.3 +- 0.4 ms vs excitation 1 ms; F1630); Kim and Kim (120 ms phases) | de Almeida: zero non-memory firing for delays 0 to 5 ms and amplitudes 0 to -300 pA, but weights are 0 outside the pattern, so the robustness may be structural. Renno-Costa: no false-cell test | B for de Almeida (confounded by 0 weights, 30 cells); C for Renno-Costa |
| **Feedforward-driven (input-scaled) dendritic inhibition** | Andreakos 2021 and 2025 (CA1 spiking, near miss) | strengthening CA3 drive to the bistratified cell eliminated all spurious activity and kept C = 1; the two other pathways were worse; removing BSC inhibition gave virtually all PCs firing and recall quality 0.25 (F1628, F1629) | A as a lesion/comparison, but CA1, full-pattern cue, 100 to 300 PCs, so near miss, VERIFIED |
| **Perisomatic (basket, axo-axonic) inhibition** | Kopsick (present, constant); Andreakos (switched off at retrieval) | no test of removing it for false cells in either | C |
| **Dendritic O-LM inhibition** | Andreakos 2025 | OLM removal matters only when spurious EC input reaches the distal tuft (Case 2: EC drives 40% engram, 60% non-engram cells); it did not control false cells from the CA3 input path | A (for tuft input only), VERIFIED, CA1 |
| **Disinhibition** | Andreakos (MS1 inhibits MS2, which disinhibits BSC and OLM during recall); Bush and Hummos use ACh to switch recurrence | no false-cell comparison | C |
| **Weight normalisation / heterosynaptic** | Zenke 2015 (heterosynaptic off: rates rise irreversibly; iSTDP off: higher rates, recall still works; F1552); Kopsick (downscaling, cap 1/size); Kim and Kim (heterosynaptic) | effects on firing rate and survival of recall, not on a false-cell count at partial cue | B, VERIFIED |
| **Sparse coding** | Kamijo 2026 (fraction 0.026 keeps recall 0.90 to 0.96 across C_RC 18 to 400; fraction 0.11 collapses; k-WTA immune, F1618, F1619); Guzman (f 0.001 vs 0.002); Andreakos 2021 (5 vs 20 active cells); Kopsick (0.33%) | sweeps of active fraction in Kamijo and Guzman; Kamijo is not peer reviewed and reports cosine, not false cells | B, VERIFIED. Strongest quantitative statement: product of active fraction and in-degree |
| **Dendritic threshold / NMDA nonlinearity** | Berger and Agnes 2026 (preprint) | single-neuron fixed points need NMDA and GABA-B/KiR; a soma-only spiking cell cannot reach the depolarised state (Fig 1B,C); no network lesion of NMDA on false cells in the text read | C at network level, VERIFIED at single-neuron level, not peer reviewed |
| **Branch-selective inhibition** | Berger and Agnes 2026 | "limits interference between sets" (magnitudes only in figures) | C, not peer reviewed |
| **k-WTA / WTA** | Kamijo (binary k-WTA immune at C_RC 90, recall 1.0; spiking E/I is not); Berger and Agnes (WTA readout); de Almeida (E%-max); Mishra/Guzman (g1 x S, soft) | Kamijo compares k-WTA and E/I spiking directly (A for the comparison, not peer reviewed). Hard k-WTA is not a spiking mechanism | B, VERIFIED |
| **Selective E to I plasticity (engram-specific inhibition)** | Kim and Kim 2025 | control with E to I plasticity off ("global only") loses selectivity as engram overlap rises (F1354); measure is which engram wins, not false-cell count | B, VERIFIED |
| **Short-term depression + OLM instead of basket** | Hummos 2014 (F1566, 2026-11-05) | runaway stopped by STD and OLM, not basket cells | B for runaway; no false-cell measure |
| **Nonlinear input rule (threshold-power activation)** | Cohen 2026 (rate model, F1633) | stable recall of stored patterns; no partial-cue false cells | C, not spiking, not peer reviewed |

Ranking by strength of evidence (not a recommendation): (1) background weight level (Bush, A but 100 cells); (2) dendrite-targeting thresholding inhibition scaled by input (Andreakos, A but CA1 and full cue); (3) sparse active fraction times in-degree (Kamijo, B, preprint); (4) activity-proportional global inhibition (Mishra, Guzman, B); (5) the rest are C.

### Derived checks on the measures (DERIVED, arithmetic)

Binary vectors over our 8,000 cells, core A = 281, cue 140 (corr_in = 0.699 with only the cue). With o true active cells and B total active cells: phi = (n*o - A*B) / sqrt(A (n-A) B (n-B)); accuracy = (phi_out - phi_in) / (1 - phi_in).

| Case | True active | False | Precision | phi | Kopsick-style accuracy |
|---|---|---|---|---|---|
| Our current point (cap 8, drive 0.75) | 140 + 70 = 210 | 140 | 0.60 | 0.656 | -0.14 |
| Target (precision 0.9) | 210 | 23 | 0.90 | 0.815 | +0.38 |
| No false cells | 210 | 0 | 1.00 | 0.861 | +0.54 |

Largest false count with accuracy still above zero, recruited 0.5: ours up to 100 false cells (precision 0.68); Kopsick geometry (n about 75,600, A 275, cue 137, 69 recruited) up to 103 (precision 0.67); at recruited 0.25 both allow 42 (F1632). **So a positive accuracy in the literature is compatible with a precision near 0.68, and Kopsick-type success is not evidence of precision 0.9.** Our own 2026-11-07 target-cue audit already found accuracy turning negative at 50% cue for the same reason.

## 4. Near misses (not counted, with the reason)

| Paper | Why it misses |
|---|---|
| Andreakos, Yue and Cutsuridis 2021 and Andreakos et al. 2025 (F1628, F1629) | Spiking and the clearest lesion evidence on spurious firing, but CA1 (not CA3), cue = the full stored pattern, 100 to 300 cells |
| Kamijo, Nakajima and Aihara 2026 (F1618, F1619) | Spiking CA3, cosine overlap only, no false-cell count, preprint; reports loss of specificity at active fraction 0.11 with the active fraction clamped |
| Kim and Kim 2025 (F1625) | Scores which engram wins; 25 Hz criterion filters "spurious or background firing" so false cells are removed by the analysis; no cue-fraction curve |
| Zenke et al. 2015 (F1552) | Background rate 1 Hz or less stated, recall "in most cases"; no false-cell count; ablations affect rates |
| Renno-Costa et al. 2014 (F1630) | Spiking CA3, delayed global inhibition; rate remapping on morphing, no completion measure |
| Chua and Tan 2017; Hummos 2014 (2026-11-05 audits) | Completion scored by SNR or correlation; weak or tiny; no false-cell count |
| Cohen et al. 2026 (F1633) | Rate/voltage model of stable recall, no partial-cue false-cell measure |
| Rolls 2013 (PMC3691555) | Theory and review; threshold-linear nets (rate), not read beyond a keyword scan |
| Jahnke 2015 | Replay trigger, not cue completion |

## 5. Not obtained

- Cutsuridis 2010 original CA1 paper, Kunec Hasselmo Kopell 2005, Hasselmo 2002, Hunt 2018, Cerasti and Treves 2010, Pilly 2018, Rolls and Mills 2019: not read (not open or not reached). Cutsuridis 2010 is likely the most informative missing source for interneuron-type roles; its two follow-ups (Andreakos 2021, 2025) were read.
- arXiv 2305.07656 (sparsely connected balanced memory network): API answered "Rate exceeded", not read.
- de Almeida 2007 full text: Europe PMC and NCBI efetch returned errors on 2026-11-07; its numbers come from the 2026-11-05 audit (F1549, F1550).
- Hummos 2014 PMC9121438: Europe PMC returned HTTP 500; numbers from 2026-11-05 audit (F1565, F1566).
- Zenke 2015 supplementary weight tables; Guzman 2016 supplement (cue degradation level); Kopsick Fig 7 values; Luboeinski mu values (figures only).
- Fig-level numbers in Berger and Agnes 2026 (basin curves).

## 6. Every search run (2026-11-07)

Engines: OpenAlex `/works?search=` (10 hits requested, count = meta.count) and Europe PMC REST `search` (lite, hitCount). Both run for every query. No mailto or email. Useful = led to a paper I read or classified.

| # | Query (exact) | OpenAlex | Europe PMC | Useful |
|---|---|---|---|---|
| 1 | spiking CA3 model pattern completion spurious activation non-memory neurons | 143 | 63 | yes (Mishra 2016, Kim and Kim, Aguiar, Kopsick) |
| 2 | spiking attractor network partial cue false positive neurons sparse patterns inhibition | 161 | 28 | partial (Rolls 2013, de Almeida) |
| 3 | CA3 network model pattern completion feedback inhibition basket cells sparse activity | 208 | 83 | yes (Kamijo 2026 preprint) |
| 4 | associative memory spiking network Willshaw spurious ones inhibition threshold | 56 | 9 | no new |
| 5 | hippocampal CA3 model dendritic inhibition O-LM pattern completion | 793 | 119 | no (experimental papers) |
| 6 | CA3 model interneuron types pattern completion spiking theta gamma | 589 | 140 | yes (Kopsick, Kim and Kim; survey) |
| 7 | balanced memory network spiking retrieval sparse coding false activation | 664 | 150 | no (noise) |
| 8 | k-winners-take-all spiking associative memory hippocampus | 1331 | 29 | partial (Renno-Costa 2014 listed) |
| 9 | CA3 recurrent network NMDA nonlinearity pattern completion model | 204 | 23 | yes (Cohen 2026 listing) |
| 10 | disinhibition engram recall specificity spiking network model | 262 | 33 | no |
| 11 | CA3 sparsity stabilises high-connectivity recurrent autoassociation binary and spiking | 2 | 1 | yes (Kamijo 2026, read) |
| 12 | activation function of CA3 pyramidal neurons optimal stable recall memory patterns | 1157 | 339 | yes (Cohen 2026; Berger and Agnes 2026 listed) |
| 13 | integrate-and-fire attractor network sparse patterns inhibition retrieval spurious firing non-selective neurons | 134 | 16 | no |
| 14 | cell assembly recall spiking network selective neurons versus non-assembly neurons activation pattern completion | 936 | 164 | partial (Zenke, Kopsick) |
| 15 | inhibitory plasticity assembly recall specificity spiking network non-assembly neurons silent | 650 | 115 | partial (Zenke) |
| 16 | hippocampal CA3 spiking model feedforward inhibition pattern completion cue partial false | 55 | 50 | no new |
| 17 | dendritic nonlinearity spiking network associative memory capacity sparse | 1577 | 49 | yes (Berger and Agnes 2026 listed) |
| 18 | interneuron diversity attractor network memory retrieval model parvalbumin somatostatin | 126 | 24 | no |
| 19 | sparse coding hippocampal model spiking memory cue partial recall inhibition gamma oscillation | 285 | 82 | no new |
| 20 | Hopfield sparse patterns inhibition threshold retrieval quality spurious activity spiking neurons | 49 | 10 | no |
| 21 | pattern completion spiking neural network precision recall false activations neurons outside the stored pattern | 277 | 85 | no (noise) |
| 22 | Encoding and retrieval in a model of the hippocampal CA1 microcircuit Cutsuridis | 130 | 17 | yes (Andreakos 2021 and 2025 found) |
| 23 | Encoding and retrieval in the CA3 region of the hippocampus: a model of theta-phase separation Kunec Hasselmo Kopell | 47 | 2 | no (paper not open) |
| 24 | A signature of attractor dynamics in the CA3 region of the hippocampus Renno-Costa | 31 | 4 | yes (read) |
| 25 | Hippocampal CA1 microcircuit model recall performance spurious cells theta basket OLM bistratified axo-axonic | 4 | 4 | yes (Andreakos 2021, 2025) |
| 26 | Cutsuridis Graham Cobb Willshaw associative memory CA1 spiking inhibition recall noise | 4 | 1 | no |
| 27 | Hasselmo Wyble feedback inhibition CA3 recall spurious activity cholinergic suppression | 9 | 1 | no |
| 28 | sparse activity CA3 model output sparsification recall of partial cue interneuron threshold | 13 | 3 | no |
| 29 | quantitative theory of the functions of the hippocampal CA3 network in memory Rolls sparseness inhibition | 395 | 13 | partial (Rolls 2013 keyword scan) |
| 30 | Memory Storage and Retrieval in Sparsely Connected Balanced Networks | 5554 | 180 | found arXiv 2305.07656, not read |
| 31 | spiking Hopfield sparse attractor cue incomplete retrieval silent neurons remain silent excitation inhibition balance | 23 | 7 | no |
| 32 | Willshaw spiking network threshold control inhibition retrieval partial cue false ones | 11 | 5 | no |
| 33 | subthreshold dendritic spikes CA3 pyramidal neuron network model sparse recall detonator | 20 | 2 | no |
| 34 | E%-max winner-take-all gamma oscillations selects which cells fire | 324 | 15 | found de Almeida 2009 (abstract-only in facts, F0333) |
| 35 | excitatory-inhibitory balance cell assemblies spiking network assembly-specific inhibition partial cue recall non-assembly neurons | 354 | 45 | no new |
| 36 | Litwin-Kumar Doiron formation and maintenance of neuronal assemblies through synaptic plasticity | 247 | 19 | no (assembly formation, not completion) |
| 37 | hippocampal CA3 attractor spiking network model false positive rate pattern completion | 111 | 31 | no |
| 38 | CA3 engram sparse recall inhibition model basket cell lesion pattern completion false activation | 15 | 8 | no |
| 39 | attractor network partial cue completion specificity inhibition-stabilized assemblies spiking | 268 | 10 | no new |

Other retrievals (not searches):
- Local: grep of facts/facts.csv for spurious, false, precision, non-memory, non-assembly, non-engram, noncore, off-target (6 hits, only F1527, F1550 relevant); grep of local full texts (Kim and Kim, Wu and Maass 2025, Guzman, Li 2024, Luboeinski dissertation) for the same terms: Wu and Maass and Li 2024 gave 0 hits; Kim and Kim gave 3 (threshold line used); Guzman model section read; Luboeinski dissertation Q definition read. Audits read: 2026-11-05 partial_cue_models, hippocampal_snn_sources, working_examples_design_note; 2026-11-07 r34_result, target_cue; a0/our_ca3_settings.py and cpm/circuit.py lines for parameters (not re-run).
- bioRxiv full-text PDFs (direct download, pdftotext): 10.64898/2026.07.09.737637 (Kamijo), 10.64898/2026.09.17.752025 (Cohen, first pages only), 10.64898/2026.03.27.714865 (Berger and Agnes).
- Europe PMC fullTextXML: PMC11470887 (Kopsick), PMC4869174 (Mishra), PMC4411307 (Zenke), PMC2895637 (Bush), PMC4031055 (Renno-Costa), PMC8106564 (Andreakos 2021), PMC12650219 (Andreakos 2025), PMC3691555 (Rolls 2013, keyword scan). Failed: PMC9121438 (HTTP 500), PMC2080581 (HTTP 500; NCBI efetch returned an empty body).
- arXiv API id_list 2305.07656: "Rate exceeded".
- Known limits: OpenAlex counts are relevance-ranked loose matches, so large counts mean noise; PubMed esearch, Semantic Scholar, CORE and Unpaywall were not used (OpenAlex plus Europe PMC covered the queries; no result was lost to a failed engine on queries 1 to 39).
