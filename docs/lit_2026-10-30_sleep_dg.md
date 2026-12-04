# Literature: sleep gating (Feng et al. 2026, with Delorme et al. 2021) and the dentate inhibition dial (Perez-Montoyo et al. 2026)

Read-only research, 2026-10-31 (file name as set by the owner's task). Nothing in this project was run or changed. No
running job or cloud server was touched. The repository and the Zenodo record were downloaded into new empty folders
under the session scratchpad (litcode/), read as untrusted data, never run, never installed. No .env or secret read.
No email or personal data sent to any service (Europe PMC and Crossref queried without email or mailto). Every claim is
marked SOURCED (paper location, figure, table or file:line) or ESTIMATE (my arithmetic or inference).

## Verdict in short

- **All links and titles checked; all exist and match** (section 0). One correction: the Zenodo "data" record is the
  code archive of the GitHub release, not a dataset.
- **Study 1** (Feng et al., Neuron 2026, Chrm2+ interneurons):
  - **Full text not available to me.** ScienceDirect and Cell.com both answered 403 (bot protection), there is no PMC
    copy and I found no preprint. Only the abstract was read; no unofficial copy was sought.
  - The code is six short MATLAB fibre-photometry analysis scripts. It contains no circuit model and no cell or
    receptor parameters.
  - Licence: the repository has no licence file. The Zenodo record (the same files, md5 identical) carries CC BY 4.0
    in its metadata. Nothing from it is needed or copied.
  - Three script headers say "Deng et al., neuron, 2025": the scripts come from the lab's earlier cAMP paper (verified,
    PMID 40233747).
- **Delorme et al., PNAS 2021** (full text read, CC BY-NC-ND 4.0, no code):
  - sleep loss raises activity of hippocampal SST interneurons and septal cholinergic input;
  - driving either during post-learning sleep silences dentate granule cells and impairs consolidation;
  - inhibiting either improves it.
- **Study 2** (Perez-Montoyo et al., PLOS Biol 2026; full text, statistics tables and source data read, CC BY 4.0):
  - lowering dentate PV inhibition at encoding (not at consolidation or retrieval) raises granule output and fine
    discrimination, but worsens performance under high memory load;
  - raising PV inhibition does the reverse;
  - their model is an abstract k%-max winner-take-all layer, not a spiking model, and its code is not deposited.
- **What maps:**
  - a state signal (acetylcholine) that switches dendrite-targeting inhibition and hence gates sleep consolidation;
  - an encoding-only dentate inhibitory dial that trades separation for interference.
- **What does not map:**
  - neither study measures synaptic weight change during sleep, so neither speaks to our "STDP in sleep only
    strengthens" problem;
  - the 0.015 Hz rhythm (period of about 67 s) does not fit our 20 s sleep window.
- **Two candidate mechanisms** are proposed as future deviations D7 and D8 with measurable predictions (section 5).
  Nothing was built.

## 0. Verification of the owner's links and titles (SOURCED, checked 2026-10-31)

| Item given | Check | Result |
|---|---|---|
| "An acetylcholine-inhibited sleep-active hippocampal interneuron orchestrates memory consolidation", Neuron 2026, DOI 10.1016/j.neuron.2026.09.031 | Crossref and Europe PMC by DOI | exists: Feng Y, Dai Q, Fei X, Yang H, Jiang T, Liu Z, Ye L, Lin Z, Gao S, Hu R, Li X, Liu R, Peng W, Xu M. Neuron, October 2026 (first online 2026-10-19), PMID 42896555, no PMCID. Institute of Neuroscience, CAS, Shanghai. Matches "Min Xu lab". |
| sciencedirect.com/science/article/abs/pii/S0896627326007415 | HTTP | 403 to automated access; doi.org resolves to linkinghub.elsevier.com for this PII. Paywalled for me. |
| github.com/xulabsleep2/chrm2, release V1.0 | git clone, GitHub API | exists; release "V1.0" published 2026-09-23, tag V1.0 = commit 8fbd65ff88a2036245efd68fe7e08ec262516382; HEAD 6c9545ac7b74c02e2a163cee83b9287b39d385f1 adds only CITATION.cff. |
| zenodo.org/records/22919038 | Zenodo API | exists: DOI 10.5281/zenodo.22919038 (concept 10.5281/zenodo.22919037), title "xulabsleep2/chrm2: An Acetylcholine-Inhibited ...", one file chrm2-V1.0.zip (537,765 bytes, md5 fe316ac3c7dce228684c5764af315493), related identifier github.com/xulabsleep2/chrm2/tree/V1.0 ("isSupplementTo"). It is the software archive, not a separate dataset. |
| Delorme et al., PNAS 2021, PMC8364159 | Europe PMC | exists: Delorme J, Wang L, Kuhn FR, Kodoth V, Ma J, Martinez JD, Raven F, Toth BA, Balendran V, Vega Medina A, Jiang S, Aton SJ. "Sleep loss drives acetylcholine- and somatostatin interneuron-mediated gating of hippocampal activity to inhibit memory consolidation." PNAS 118:e2019318118, doi 10.1073/pnas.2019318118, PMID 34344824. |
| "Inhibitory tone in the dentate gyrus dynamically prioritizes memory flexibility or stability by tuning a sensitivity-consistency continuum", PLOS Biol 2026 | Crossref, Europe PMC, journal page | exists: Perez-Montoyo E, Carames JM, Garcia-Hernandez R, Peralta-Canadas M, Canals S, Marcos E, Klausberger T. PLOS Biol 24:e3003956, published 2026-08-18, doi 10.1371/journal.pbio.3003956, PMID 42611930, PMC13506102. Affiliations: Instituto de Neurociencias (CSIC and UMH), Sant Joan d'Alacant; Universidad de Malaga; Medical University of Vienna. Matches "Institute of Neurosciences, Alicante (CSIC-UMH)". |
| Euronews 2026-10-04 | HTTP | exists: "Researchers discover how the brain updates memories with new information"; describes "a joint study by three Spanish institutions" on hippocampal neurons. It is the news item for Study 2. (The paper lists two Spanish institutions plus Vienna; I did not reconcile the news text further.) |

Also cited (verified on Europe PMC): Deng Z, Fei X, Zhang S, Xu M, Xu M. "A time window for memory consolidation
during NREM sleep revealed by cAMP oscillation." Neuron 2025;113:1983-1997.e7, doi 10.1016/j.neuron.2025.03.020,
PMID 40233747 (abstract only). Norimoto et al. 2018, Science 359:1524, PMID 29439023 (metadata only, not read here).

## 1. Study 1: Feng et al. 2026 (Chrm2+ sleep-active interneurons)

### 1.1 What could be read
- **Paper: abstract only (SOURCED, Europe PMC record 42896555).** Claims, verbatim in substance:
  - all known genetically labelled hippocampal interneurons are highly active in wake and REM;
  - Chrm2 (M2 muscarinic receptor) expressing neurons form "a sparse population of GABAergic interneurons" that is
    "preferentially active during non-REM (NREM) sleep and quiet wakefulness";
  - they are "acetylcholine-inhibited";
  - they "inhibited the entire hippocampus in an infra-slow rhythm (~0.015 Hz)";
  - suppressing them "in dorsal CA3 or ventral hippocampus impaired spatial and social memory, respectively";
  - "their activity bidirectionally modulated ripple occurrence via widespread inhibition".
  - Species: mouse.
- The abstract does not give:
  - the direction of the ripple effect (which manipulation raises ripples);
  - firing rates, cell counts, the fraction of interneurons that are Chrm2+;
  - receptor kinetics, effect sizes or n.
  - I give none of them (no ESTIMATE either: there is nothing to estimate from).
- **Code (SOURCED, repo at tag V1.0, read in full).** Six MATLAB files and a readme.docx. Analysis only:
  - fiber_photometry_data_analysis.m: photometry samples every 0.98304 s (line 8). A double-exponential bleaching fit
    on NREM samples only (lines 22 to 32; ffExpFit.m:24 'exp2'). dF/F as (signal - fit)/fit (line 32).
  - ff_brainstate.m: brain state assigned per 5 s epoch (line 4: ceil(t/5)); NREM coded 0
    (fiber_photometry_data_analysis.m:28).
  - ff_df_f_oscillation_PSD.m: sampling 1.0175 Hz (line 6); third-order Butterworth high-pass at 0.004 Hz (line 17);
    spectrum normalised up to 0.1 Hz (lines 24 to 27). This is where an about 0.015 Hz peak would be measured
    (ESTIMATE: the paper's figure is not available to me).
  - ff_gcamp_sigma_correlation.m: EEG sigma power band-passed at 0.01 to 0.03 Hz, FIR order 500 (lines 33 to 36);
    sliding cross-correlation of two photometry channels in 5-sample windows (lines 10 to 23); NREM peak or trough
    phase within pi/12 (lines 60 to 62). Header line 1: "Deng et al., neuron, 2025 - CA1 and mpfc gcmap correlation
    analysis code".
  - ff_phase_of_ripple_spindle.m: phase of each NREM ripple and spindle within the photometry slow cycle (lines 61
    to 98 and 101 to 137). Header: "Deng et al., neuron, 2025 - CAMP phase of ripple and spindle".
  - demo data.zip: five .mat files (brainState, ff_data, ff_sigma_correlation, ff_tosum_n_28_0309,
    ripple_spindle_dataNex). Listed, not opened.
- **Licence, verbatim:**
  - GitHub repository: no LICENSE file; GitHub API "license": null. CITATION.cff: "If you use this software, please
    cite it as below", author XU Min, ORCID 0000-0002-6936-7543, version V1.0, date-released 2026-09-23.
  - Zenodo record metadata: license {"id": "cc-by-4.0"}.
  - Reading: by the owner's rule ("No licence: read only, copy nothing") the GitHub copy is read only. The Zenodo
    copy of the same files is CC BY 4.0, so reuse with attribution would be allowed there. We copy nothing; there is
    nothing in it our circuit needs.

### 1.2 Reported facts we can use (all SOURCED from the abstract unless marked)
| Field | Value |
|---|---|
| Cell type | sparse hippocampal GABAergic interneurons expressing Chrm2 |
| Receptor | M2 muscarinic acetylcholine receptor (inhibitory to these cells: "acetylcholine-inhibited") |
| Brain state | active in NREM sleep and quiet wake; quiet in active wake and REM (the states with high hippocampal ACh, ESTIMATE from general knowledge, consistent with Delorme's Discussion) |
| Output | widespread inhibition of "the entire hippocampus", infra-slow about 0.015 Hz (period about 67 s, ESTIMATE: 1/0.015) |
| Ripples | activity "bidirectionally modulated ripple occurrence" (direction not stated) |
| Memory | suppressing them in dorsal CA3 impaired spatial memory; in ventral hippocampus, social memory |
| Species, methods | mouse; genetic targeting; the code shows fibre photometry with EEG-scored states (5 s epochs) and ripple/spindle detection |
| Model or parameters | none in the abstract or code |

### 1.3 Delorme et al. 2021 (full text, PMC8364159; SOURCED with figure numbers)
- **Species and methods.** Mouse. Single-trial contextual fear conditioning (CFC) at lights on (ZT0), then sleep or
  sleep deprivation (SD) by gentle handling. Activity read by pS6 (Ser244-247) immunostaining, pS6-TRAP RNA-seq, Sst-
  TRAP qPCR and cFos. DREADDs (CNO 3 mg/kg i.p.) in SST-IRES-CRE and Chat-CRE mice.
- **Effects:**
  - 6 h SD after CFC reduced context freezing at 24 h (Sleep n 9, SD n 10; Fig 1A).
  - 3 h SD reduced pS6+ granule cells in DG and pS6 in CA1 and CA3 (Fig 1D). 77 +/- 3.2% of Arc+ DG neurons were
    pS6+ (Fig 1E).
  - SD-enriched transcripts on active ribosomes were cholinergic, orexinergic and GABAergic (Pnoc, Cort) markers
    (Fig 2).
  - After 5 h SD, Sst and Npy on pS6 ribosomes rose two- to fourfold, Gad67 and Pvalb by about 30% (Fig 3A). Cfos rose
    on Sst+ interneuron ribosomes (Fig 3C).
  - 3 h SD raised pS6 in DG hilar Sst+ interneurons, with a trend in CA3 (P < 0.1); Pvalb+ unaffected (Fig 4C).
  - **Chemogenetic activation of SST cells after CFC:** cFos in transduced hilar SST cells 68.0 +/- 15.9% vs 2.0 +/-
    1.4%, fewer cFos+ granule cells, and lower freezing at 24 h (n 6 vs 5, P < 0.001) (Fig 5).
  - **Inhibition of SST cells after CFC:** more cFos+ granule cells, and higher freezing at 24 h (n 8 vs 6, P <
    0.001), in sleeping mice only; under SD no significant rescue (P = 0.27, SI Fig S7A) (Fig 6).
  - **Activation of medial septal cholinergic neurons after CFC:** fewer pS6+ granule cells (P < 0.001), lower
    freezing (n 9 per group, P < 0.05) (Fig 7).
  - **Inhibition of septal cholinergic neurons:** more pS6+ DG cells and better consolidation in sleeping mice (n 10
    per group, P < 0.05); no full rescue under SD (P = 0.21) (Fig 8).
- **Model (Fig 9):** SD raises septal ACh (and orexin), which activates SST interneurons, which inhibit granule and
  pyramidal cells and gate consolidation. Authors' caveat: lifting the gate is "permissive" but not sufficient
  without sleep oscillations (Discussion).
- **Parameters:** none (no rates, kinetics or model). Data availability: "All study data are included in the article
  and/or supporting information"; no code.

## 2. Study 2: Perez-Montoyo et al. 2026 (dentate PV inhibition dial)

### 2.1 Cell type, methods, species (SOURCED, Results, Methods, Fig 1, Table S1)
- **Cells and tools.** Mouse, PV-cre line 129P2-Pvalbtm1(cre)Arbr/J, two months old, both sexes pooled. DREADDs in DG
  PV interneurons: hM4D(Gi) to reduce PV activity ("PV-Gi"), hM3D(Gq) to raise it ("PV-Gq"); CNO 1 mg/kg i.p. 90 min
  before the session.
  - Infection: 92.8 +/- 3.8% (Gi) and 91.2 +/- 3.5% (Gq) of DG PV cells.
  - Specificity: 96.96 +/- 1.13% of infected cells PV+.
  - Spread: DG 93 +/- 3%, CA3 33 +/- 5%, CA1 5 +/- 2% (Results).
  - The authors state that a CA3 PV contribution cannot be excluded (Discussion, "Methodological considerations").
- **Receptor:** the DREADD (Gi or Gq) is artificial; no native receptor is studied.
- **State:** awake behaviour (encoding, 10 min after encoding for consolidation, or before retrieval). Sleep was not
  examined.

### 2.2 Measured effects (SOURCED; means are my arithmetic from S1 Data, marked ESTIMATE where computed)
- **Electrophysiology, urethane, perforant path stimulation** (Fig 1b to d, Table S1, S1 Data "Figure1"):
  - population spike ratio post/pre CNO: Sham 0.98 +/- 0.14, PV-Gi 1.74 +/- 0.34, PV-Gq 0.61 +/- 0.22 (mean +/- SD,
    n 6 each; ESTIMATE from S1 Data). Interaction F(2,15) = 31.26, P < 0.0001, partial eta^2 0.81.
  - EPSP slope unchanged (F(2,15) = 1.58, P = 0.24); LTP intact in all groups (pre vs post LTP F(1,15) = 102.8).
  - So inhibition changed granule output, not synaptic input or LTP.
- **Pathway** (S2 Fig, Table S3): the trisynaptic CA1 EPSP changed with CNO (interaction F(2,15) = 116.4, P < 0.0001);
  the disynaptic (EC to CA3 to CA1) EPSP did not (F(2,13) = 1.71, P = 0.22).
- **c-Fos in DG PV cells after encoding** (S3 Fig, S1 Data): Sham 33.4%, PV-Gi 8.9%, PV-Gq 85.9% (ESTIMATE means; n 8,
  8, 6); ANOVA F = 149.9, P < 0.0001 (Table S3).
- **Novel object location, 15 cm displacement** (Fig 2b to e, Table S2):
  - with manipulation at encoding: group x session F(2,35) = 12.31, P < 0.0001, partial eta^2 0.41. Test: Sham vs
    PV-Gi P = 0.0046 (Gi better), Sham vs PV-Gq P = 0.02 (Gq worse; Gq had no familiarisation-test difference,
    P = 0.81);
  - at consolidation: F(2,39) = 0.04, P = 0.95; at retrieval: F(2,38) = 0.74, P = 0.48;
  - saline control: no difference.
  - 20 cm displacement: all groups discriminated (Fig 2f).
- **Sequential NOL** (Fig 2g,h): PV-Gi under CNO detected the 10 cm shift, while under saline the same animals did
  not (CNO vs saline at 10 cm, P = 0.0034, n 8).
- **Multi-arena NOL (4 contexts, high load)** (Fig 4, Table S2, S1 Data "Figure4"):
  - averaged DI: Sham 0.598, PV-Gi 0.535, PV-Gq 0.554 (ESTIMATE means, n 7 each); ANOVA F(2,18) = 6.65, P = 0.0068
    (Sham vs Gi P = 0.0041, Sham vs Gq P = 0.049);
  - contexts learned: Sham 2.0, PV-Gi 0.86, PV-Gq 1.0 of 4 (ESTIMATE means); F(2,18) = 3.80, P = 0.042.

### 2.3 Model and parameters (SOURCED, Methods "Computational model", Fig 3)
- **Hippocampal-like module.**
  - 200 binary input neurons, each active with p 0.25.
  - Connection p 0.2 to 500 memory neurons.
  - Hebbian dW = Lr a_i a_j with Lr 0.05; "after each training step, the weights are normalized to their mean value".
  - Competition by k%-max winner-take-all: a neuron fires only if its input exceeds k% of the maximum input; its
    activity is the excess over that level, normalised. Higher k% means less inhibition.
- **Decision module:** two rate populations with self-excitation and mutual inhibition, tau 20 ms, sigmoid f_max 40
  spikes/s, theta 4 spikes/s, k 11 spikes/s, noise sigma 0.01; hippocampal sum scaled by 0.1.
- **Protocol:**
  - 20 patterns x 50 training trials; tests 30 runs; 10 repeats.
  - Interference: each weight plus a random value in [0, 1] times 0 to 5.
  - Load: 50 to 1,000 patterns in steps of 50.
- **Result at two inhibition levels** (S1 Data "Figure3", DI at input similarity 1, 0.8, 0.6):
  - 20%-max (more inhibition): 0.496, 0.504, 0.566;
  - 55%-max (less inhibition): 0.502, 0.579, 0.588;
  - (ESTIMATE means of 10 repeats).
  - Less inhibition raises DI at 0.8 similarity; more inhibition protects against weight noise and high load (Fig 3f
    to h).
- **Code:** not deposited. Data Availability lists only source data (S1 Data, xlsx) and the lab's tracking software
  RodEx (doi 10.20350/digitalCSIC/28955, which resolves to digital.csic.es handle 10261/439894). No time constants,
  receptor kinetics or spiking parameters for the dentate exist in this paper.

## 3. What maps onto Cell Place Memory

Our facts (SOURCED from this repository):
- D4b DG: 1,600 granule cells resting at -70 mV, 80 DG basket cells with feedforward (EC, p 0.20, w 2.5) and feedback
  (DG to DGI p 0.10, w 8) drive, DGI to DG p 0.30, w 12 (cpm/circuit.py:46); DG mean active 2.9% at 0.15 Hz
  (TUNING_LOG).
- DG to CA3: p 0.0125, w 25, fixed (circuit.py:47), so about 20 granule inputs per CA3 cell (ESTIMATE).
- CA3 interneurons are fed back from CA3 (D4b).
- Sleep: 20 simulated s with place input off, STDP on at gain 0.5, noise 3 mV (cpm/run.py:9, 213 to 214).
- ca3net: an independent 15 Hz Poisson mossy fibre train per PC at 19.15 nS, always on (vendor/ca3net/model.py:75,
  129).

| Our item | What the studies give | Mapping (ESTIMATE unless marked) |
|---|---|---|
| **DG inhibition (D4b w_dgi_dg 12, dgi drive)** | PV inhibition at encoding sets granule output: PS x1.74 with less, x0.61 with more (SOURCED, 2.2); input synapses and LTP unchanged | Our DGI to DG weight is a fixed "dial" at one setting. A per-state scale on DGI to DG during visits would be the direct analogue. Their effect is on output gain (population spike), which in our circuit is the DG active fraction (2.9%) and so the drive into CA3. |
| **DG to CA3 drive (D4b fixed; ca3net 15 Hz Poisson)** | Granule output changes propagate through the trisynaptic route only (SOURCED, Table S3) | Supports treating DG output, not a fixed Poisson train, as the CA3 driver. Neither study gives granule or mossy-fibre rates, so neither can set ca3net's MF rate; the 15 Hz question stays open. |
| **CA3 inhibition** | Feng: Chrm2+ cells in dorsal CA3 matter for spatial memory and inhibit "the entire hippocampus" in NREM and quiet wake (SOURCED, abstract). Delorme: SST cells in DG hilus (and a trend in CA3) are more active with SD (SOURCED, Fig 4C) | Our CA3 interneurons are one feedback-driven, state-blind pool. Both studies point to a second, state-gated (ACh-sensitive) inhibitory class. Which CA3 cells Chrm2+ neurons target and how strongly is not available. |
| **Sleep and replay gating (test 6, 6a)** | Low ACh in NREM permits consolidation. Raising ACh or SST activity during post-learning sleep silences granule cells and blocks consolidation; lowering either improves it (SOURCED, Delorme Figs 5 to 8). Chrm2+ cells, released from ACh in NREM, modulate ripple occurrence (SOURCED, abstract) | Our sleep differs from wake only by input off, noise and plasticity gain; nothing like an ACh state exists. A "sleep deprivation" control (sleep window with the wake state kept) would test whether our replay depends on the state, as Delorme's does. |
| **CA1 mismatch plan (handoff 2026-10-30, roadmap item 2: mismatch releases ACh, switching to storing a separate memory)** | ACh inhibits Chrm2+ cells (Feng) and drives SST cells via septal input (Delorme). Lower DG inhibition at encoding favours separation of similar inputs (Perez-Montoyo) | A mismatch signal that raises ACh would, by these studies, (i) silence the sleep-active Chrm2+ class and (ii) recruit SST-type dendritic inhibition. Neither study shows ACh lowering DG PV inhibition; the separation effect was produced by DREADDs, not ACh. So the chain "mismatch, then ACh, then DG disinhibition, then separation" is not supported as a single route by these papers. |
| **A0 sparsening (D4b per-cue CA3 under 5% after about 5 lived days)** | More inhibition gives consistency and less sensitivity; less gives sensitivity and more interference at high load (SOURCED, Fig 3, Fig 4) | Our sparsening comes from plasticity and the bounded excitability rule (TUNING_LOG; D5 review), not from a change in inhibitory tone, so these studies do not explain it. A lower DG or CA3 inhibitory setting could raise active fractions, but Study 2 predicts more interference under high load (our 24 places, many events), which would show as lower selectivity (A0 guard G2). |

## 4. What does NOT map, and why
1. **Weight change during sleep.** Neither Feng (abstract) nor Delorme measured synaptic potentiation or depression.
   Delorme measured activity markers and behaviour. So these studies give no support for, or against, our sleep STDP
   strengthening only. (Ripple-induced depression, Norimoto 2018, is outside these papers; not read here.)
2. **The 0.015 Hz rhythm.** Period about 67 s (ESTIMATE). Our sleep window is 20 simulated s
   (TESTS_DECLARED section 2), shorter than one cycle. Expressing it would need a sleep window of at least about
   67 s (x3.3 sleep cost) or a lived-time model of the rhythm.
3. **No parameters.** Neither study gives firing rates, synaptic strengths, receptor kinetics or time constants for
   the interneurons. Any value we chose would be a declared modelling choice, not sourced.
4. **Pharmacogenetic timescale.** CNO effects last hours. Our encoding windows last seconds; a per-window dial is an
   extrapolation.
5. **Species and region spread.** All three are mouse studies. Study 2's virus reached CA3 PV cells (33%), so "DG
   only" is not clean. Delorme's DREADDs were in the dorsal hippocampus broadly.
6. **Study 2's model.** Rate-coded, k%-max, mean-normalised Hebbian weights: no spikes, no recurrent CA3, no decay. Its
   inhibition is a selection rule, not interneurons; it maps to our DG only qualitatively.
7. **Feng's ripple direction is unknown to me**, so no prediction about ripple counts can be signed from it.

## 5. Candidate mechanisms (at most 2), written as future deviations (proposals only; nothing built)

**D7 (candidate): acetylcholine state gate on dendrite-targeting inhibition and on sleep plasticity.**
- **Proposal.** A scalar ACh state, high during visits (wake), low during the sleep window. In the high state, a
  dendrite-targeting inhibitory pool on DG granule cells and CA3 (SST-like, driven by the state) is on. In the low
  state it is off, and a sparse sleep-active pool (Chrm2-like, ACh-inhibited) is on.
- **Sources:** Delorme Figs 5 to 8 (SOURCED); Feng abstract (SOURCED).
- **Choices:** pool sizes, weights and the state values are modelling choices (ESTIMATE, no source).
- **Measurable predictions** (tested with a "sleep-deprivation" arm that keeps the high-ACh state through the sleep
  window, same seeds):
  1. DG active fraction during the sleep window is lower in the SD arm than in the normal-sleep arm (Delorme: fewer
     cFos+ or pS6+ granule cells, Figs 5C, 7A).
  2. Next-day recall (test 1 items learned that day) is lower in the SD arm than with normal sleep. Delorme's
     direction; the size is not transferable, so the threshold would be test 6's frozen 0.10.
  3. Removing the SST-like pool in the SD arm does not fully restore recall (Delorme Fig 6, SI S7A: no full rescue).
  4. A failure of 1 or 2 rejects the mechanism in our circuit.
- **Risk:** it adds inhibitory cells (circuit limits, D5a) and a state variable that every brain must carry (project
  rule: every brain inherits or generates). It does not fix the sleep STDP direction (section 4.1).

**D8 (candidate): encoding-only dentate inhibitory dial.**
- **Proposal.** A per-state scale on DG basket to granule inhibition (D4b w_dgi_dg) during visit windows only:
  lowered, for example by a future CA1 mismatch signal, or held at baseline. Consolidation, sleep and retrieval are
  unchanged.
- **Sources:** Perez-Montoyo Figs 1, 2, 4 (SOURCED).
- **Choices:** the scale values are modelling choices (ESTIMATE).
- **Measurable predictions** (paired worlds and seeds):
  1. Lower inhibition raises the DG active fraction during visits (their PS x1.74, SOURCED; our size unknown).
  2. CA3 place codes of neighbouring places overlap less at low load (few places learned): a higher discrimination
     index for near places, analogue of the 10 cm shift.
  3. At high load (all 24 places and events), recall and selectivity are worse than at baseline inhibition
     (multi-arena: aDI 0.535 vs 0.598, SOURCED means ESTIMATE).
  4. The dial applied at sleep or retrieval only has no effect on next-day recall (their consolidation and retrieval
     nulls, P = 0.95 and 0.48).
  5. If prediction 3 fails (no cost at high load), the trade-off claim does not hold in our circuit.
- **Risk:**
  - a higher DG active fraction raises the drive into CA3 and may raise the CA3 background, which is the D5 problem;
  - the effect in mice was on output gain over hours, not per visit.

## 6. Not verified or not available, in one list
- Feng et al. 2026 full text (paywall, 403 to automated access; no PMC; no preprint found on Europe PMC). All Study 1
  facts are from the abstract; ripple direction, effect sizes, cell numbers and methods details are unknown to me.
- The code-to-paper link: the scripts' headers name Deng et al. 2025, so I cannot confirm which figures of Feng 2026
  they produced.
- Study 2's model code (not deposited).
- The Euronews description ("three Spanish institutions") versus the paper's affiliations (two Spanish plus one
  Austrian), not reconciled.
- All group means in 2.2 and 2.3 are my arithmetic from the authors' S1 Data spreadsheet (ESTIMATE). The statistics
  are as printed in Tables S1 to S3.
