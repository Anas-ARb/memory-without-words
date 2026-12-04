# CA2 models research (reading only, 0 EUR, 2026-11-11)

Scope: computational models (spiking preferred, rate accepted) that include CA2 as its own region, or explain a CA2 function. Web reading only; nothing downloaded, no email or identifier sent.

## Headline

Found 3 items with these queries, and only one is a real CA2 model: (1) a single-cell NEURON model of CA2 vs CA1 (Sun 2014), (2) the Hippocampome.org 2.0 knowledge base, which has CA2 cell types but no CA2 simulation, (3) one unverified lead, a PhD thesis chapter (Mankin) known by title only. Found 0 network models (spiking or rate) with CA2 as a region between CA3 and CA1 that give weights, inhibition and plasticity. Nothing is invented below; fields I could not read are marked NOT READ or NOT FOUND.

The project rule asks for at least 3 working examples. They were not reachable. The fallback in this note is: (a) the one CA2 model, (b) the nearest CA3/CA1 network models whose settings a CA2 stage could borrow, (c) the experimental numbers a CA2 design must satisfy (Section 3).

## 1. Comparison table

| # | Model | Authors, year, venue | DOI / PMID / ModelDB | Scope | Neuron model | CA2 inputs and weights | CA2 outputs | Inhibition | Plasticity | Function reproduced | Limits |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CA2 vs CA1 pyramidal cell, dendritic Na+ spikes | Sun Q, Srinivas KV, Sotayo A, Siegelbaum SA, 2014, eLife 3:e04551 | 10.7554/eLife.04551 / PMID 25390033 / ModelDB: an entry citing this paper is indexed as 187107 (live page returned 404, id NOT CONFIRMED) | 1 CA2 cell and 1 CA1 cell (second pair as check); no network | NEURON, multi-compartment, Neurolucida morphologies, 4 conductances (Na, Kdr, KA, Ih) | Distal excitatory synapses only (EC-like): 0.0002 uS each, tau rise 0.2 ms, decay 2 ms, reversal 0 mV; about 75 synapses (weak) or about 1000 (strong), more than 400 um from soma | AP at axon only, no downstream targets | None | None | Strong distal input makes the CA2 dendritic spike propagate and fire an AP; the same input in CA1 fails to reach the soma | No inhibition, no NMDA spikes, rat CA1 conductances borrowed, spines by Cm/Rm scaling, text and Methods disagree on Na/Kdr equality |
| 2 | Hippocampome.org 2.0 knowledge base | Wheeler DW, Kopsick JD, Sutton N, Tecuatl C, Komendantov AO, Nadella K, Ascoli GA, 2024, eLife 12:RP90597 | 10.7554/eLife.90597 / PMID 38345923 | DG, CA3, CA2, CA1, Sub, EC at neuron-type level | Izhikevich-family parameter sets per type, exported for CARLsim or CSV | NOT READ (only stated: CA2 projects preferentially to deep CA1, Kohara 2014) | CA2 to deep CA1 (stated) | NOT READ for CA2 | Not described for CA2 | Resource only; "5 identified CA2 neuron types" (names and counts are in a figure, NOT READ). CA2 simulation named as future work | No CA2 simulation in it. Only CA3 was simulated (Section 2a) |
| 3 | Mankin thesis ch. 3 "A Model of Temporal and Spatial Context Inheritance in CA1" | Mankin E, UC San Diego PhD (advisor S. Leutgeb), eScholarship qt8sd27587 | no DOI read | CA1, CA2, CA3 coding | NOT READ (PDF over the reader's 10 MB cap) | NOT READ | NOT READ | NOT READ | NOT READ | Title suggests CA1 inherits time (from CA2) and space (from CA3) | UNVERIFIED lead. Not shown to be spiking. Worth a manual read by the owner |

### 2a. Nearest network models without CA2 (templates for settings, not CA2 evidence)

| Model | Reference | Scope and settings | Relevance |
|---|---|---|---|
| Real-scale CA3 spiking model | Kopsick et al. (cited in Hippocampome 2.0); CA3 cell assemblies version bioRxiv 10.1101/2024.03.27.586909 | CA3 only; 8 neuron types, 51 connection types, 84,053 neurons, 176 million connections, CARLsim6 (figures from a search summary, not checked in the paper) | Closest spiking template for a recurrent CA3 next to a CA2 |
| CA3 biophysical SWR and replay model | Ecker et al., 2022, eLife 71850 | CA3 | No CA2 initiator |
| CA3 to CA1 ripple reactivation | Malerba, Jones, Bazhenov (PLoS Comput Biol 2016 and later) | CA3 and CA1 | CA3 recurrents plus Schaffer give CA1 sequence reactivation; no CA2 |
| Hummos, Franklin, Nair 2014 Hippocampus (ModelDB 168314) | NEURON; DG and CA3 types; short-term depression at CA3 recurrents; basket and OLM cells | DG, CA3 (page lists no CA2) | Encoding vs retrieval stability; no CA2 |
| Aertsen group 2021 Nat Comput Sci | EC, DG, CA3 network | Hebbian plasticity shifts separation to completion | No CA2 |

## 2. Per-model settings

### Model 1: Sun et al. 2014 (the only CA2 model found)
NEURON. Reconstructed mouse CA1 and CA2 pyramidal morphologies, resting potential -70 mV. Passive: Rm 40,000 ohm cm2, Cm 0.75 uF/cm2, Ri 150 ohm cm. Spines by scaling: CA1 factor 2 beyond 150 um; CA2 factor 2 below and 3 beyond 150 um. Conductances from rat CA1 models (Jarsky 2005, Magee 1998): GNa and GKdr uniform, 0.022 S/cm2 (CA1) and 0.035 S/cm2 (CA2); GKA rises sixfold along the axis, 0.035 S/cm2 at the soma in both; Gh rises sevenfold in CA1, uniform in CA2 and reduced to match measured sag. Excitatory synapses: 0.0002 uS, 0.2/2 ms, reversal 0 mV. Result: about 75 synapses gave local spikes in CA1 but not CA2; about 1000 synapses gave tuft spikes in CA1 that did not reach the soma, while in CA2 a spike at the main apical branch point preceded a somatic AP; 6 of 12 secondary branches had to spike together. Benchmarks quoted: CA2 AP threshold about -44 mV, PP-evoked EPSP up to 15 to 20 mV, spikelets 25.5 mV in CA2 vs under 5 mV in CA1, dendritic spike current threshold 1.7 +/- 0.2 nA (n=10). A reviewer noted a smaller A-type K conductance in the CA2 model could explain part of the difference. Use for this project: it gives a mechanism for why CA2 turns strong EC input into output (EC to CA2 gain much larger than in CA1). It is not a network recipe.

### Model 2: Hippocampome.org 2.0
Knowledge base, not a model. Contains CA2 types (5 identified, counts in Fig 5A) and states CA2 projects to deep CA1. It exports CARLsim files or CSV for other simulators. Its Discussion lists "real-scale models of EC and CA2" for social memory as a future use (citing Lopez-Rojas 2022). It is the only structured source for CA2 type counts and Izhikevich-type parameters, but those were NOT READ (page truncated). Next step if wanted: read the Hippocampome CA2 neuron pages in the browser view (neuron page ids 3003 and 3007 appeared in search).

### Model 3: Mankin thesis chapter 3
Only the title was visible. Do not use as evidence until read.

## 3. Experimental constraints a CA2 design needs (data, not models)

| Fact | Source | Number or statement |
|---|---|---|
| CA3 to CA2 is weak, dominated by feedforward inhibition, no LTP | Chevaleyre and Siegelbaum 2010 (PMC2905041) | Schaffer input to proximal CA2 dendrites shows no LTP. PMC4596021: blocking inhibition makes the PSP about 5 times larger and able to drive firing |
| CA2 plasticity lives in inhibition | PMC4596021, eNeuro 2015, PMC5617141, PMC6563609 | PV interneuron iLTD (delta-opioid) shifts E/I balance; input-timing-dependent plasticity from weak low-frequency pairing |
| RGS14 limits spine Ca2+ and blocks plasticity | Evans et al. 2018 eNeuro (PMC6001268) | WT CA2 spine Ca2+ transients smaller than RGS14 KO or CA1; KO unmasks Ca-dependent LTP; raising extracellular Ca restores plasticity |
| EC input to CA2 is strong, LEC larger than MEC | Lopez-Rojas et al., bioRxiv 10.1101/2021.04.15.440048 (Neuron 2022) | LEC-evoked PSPs about 1.5 to 2 times MEC-evoked; trisynaptic input gives net feedforward inhibition of CA2 (conceptual) |
| CA2 code changes over time more than over context | Mankin et al. 2015 Neuron 85:190, 10.1016/j.neuron.2014.12.001, PMID 25569350 | CA2 PV similarity falls with time to about 0.35 by 18 h; change after 6 h exceeds change from switching box shape; CA2 shape preference not different from shuffle; CA2 the only region where time beats context |
| CA2 needed for CA1 time cells | MacDonald and Tonegawa 2021 PNAS (PMC7826404) | Silencing dCA2 to dCA1 degrades time cells over a 10 s delay |
| CA2 familiarity and identity geometry | Boyle, Posani, Irfan, Siegelbaum, Fusi 2024 Neuron 112:1358, 10.1016/j.neuron.2024.01.021 | Novel animals low dimensional (generalizing); familiar higher dimensional (storage); familiarity direction near orthogonal to identity. Data analysis, not a simulation |
| CA2 as ripple initiator | Oliva et al. 2016 Neuron; Oliva, Fernandez-Ruiz, Karaba 2023 Hippocampus review, 10.1002/hipo.23495, PMID 36575880 | CA2 ensembles precede SPW-R activity in CA3 and CA1; CA2 inhibition lowers CA1 assembly reactivation precision (He et al., bioRxiv 2020.11.26.400655) |
| CA3-CA2 axis graded; CA2 basket cells reach CA1, CA2, CA3 | search summary of Lehr et al. 2021 (PMID 33775693, not opened) | More pattern completion toward CA2 (secondary claim, unchecked) |

## 4. Does adding CA2 make CA1 or CA3 codes more context or place specific?

Not found as a working model. No paper I could reach simulates a CA2 module and reports CA1 or CA3 place or context specificity with and without it. The indirect evidence points the other way or elsewhere:
- Mankin 2015: CA2 itself is the least context specific region and the most time varying. A CA2 feeding CA1 would add a time signal, not context or place specificity, in that data.
- MacDonald and Tonegawa 2021: silencing CA2 to CA1 removes CA1 time cell sequence quality while CA1 place cells were largely unaffected (news summary). CA2 supports time specificity in CA1, not place specificity.
- Mankin thesis chapter 3 title suggests CA1 inherits time from CA2 and space from CA3; not read.
- Boyle 2024: CA2 separates familiar from novel individuals (identity geometry), a social specificity, not place.
- Oliva line: CA2 silencing lowers precision of CA1 ripple reactivation; that is replay precision, not place specificity.

Inference (mine, not a paper claim): the literature does not support CA2 as a fix for place-blind CA3 and CA1 memory cores. It supports CA2 as a source of a slowly drifting time and identity signal and as a ripple and novelty gate. A claim that CA2 adds place specificity would be new and would need its own test.

## 5. Stated gaps
- No CA2 network model found in 23 searches plus page reads. The Hippocampome authors list a CA2 real-scale model as future work (2024), which fits.
- Not read: Hippocampome CA2 counts, Mankin chapter 3, Lehr 2021 full text (PubMed cookie wall), Boyle 2024 (cell.com 403), PNAS 2025 Bin Ibrahim et al. (403; press coverage says CA2 to CA1 metaplasticity boosts CA1 long-term memory after social experience, time limited; no model seen).
- ModelDB 187107 could not be confirmed. The ModelDB citation page for Sun 2014 lists citing models 267311, 206378, 184139, none CA2.

## 6. Queries used (WebSearch unless noted)
1. hippocampal CA2 computational model spiking network CA3 CA2 CA1
2. CA2 network model social memory sharp wave ripple initiation model simulation
3. CA2 temporal coding drift computational model time cells hippocampus model
4. ModelDB CA2 pyramidal neuron model
5. "CA2" "computational model" OR "network model" hippocampus novelty social recognition simulated CA3 CA2 CA1 DG model bioRxiv (extended)
6. Mankin Leutgeb "A model of temporal and spatial context inheritance in CA1" CA2
7. hippocampal model including CA2 region theta gamma biophysical network model Hippocampome Izhikevich
8. "CA2" model "pattern separation" OR "pattern completion" simulation neural network Marr-type model role of CA2
9. computational model of hippocampal CA2 temporal context ... Schaffer collateral CA2 LTP block
10. "CA2" in silico model sharp-wave ripple CA2 initiates ripples biophysical network CA3 CA2 CA1 Soltesz OR Bezaire OR Malerba OR Bazhenov
11. modeldb.science CA2 hippocampus model Sun 2014 dendritic Na+ spikes NEURON accession
12. CA2 calcium extrusion plasticity block mathematical model PMCA RGS14 simulation CA2 LTP resistant
13. spiking neural network simulation "CA2" hippocampal formation full model Brian2 OR NEST OR NEURON (extended)
14. "CA2" "model" "we simulated" OR "we built" OR "in silico" CA2 pyramidal cells social novelty feedforward inhibition network (extended)
15. theory hippocampal CA2 function model bridges DG CA3 CA1 temporal separation Hasselmo OR Treves OR Rolls OR Kesner OR Lisman
16. Hippocampus 2023 computational model CA2 pyramidal neurons dendritic properties large EPSPs
17. PNAS 2025 Hippocampal CA2 to CA1 metaplastic switch for memory encoding
18. "CA2" neural network model separate module familiarity novelty CA3-CA2 recurrent (extended)
19. Oliva CA2 sharp-wave ripples social memory computational model OR network model
20. Boyle Siegelbaum 2024 Tuned geometries CA2 computational model simulated population geometry
21. Ascoli Kopsick CA2 spiking network model Hippocampome.org social memory real-scale simulation 2025
22. NetPyNE OR Blue Brain OR Hippocampus in silico model CA2 reconstruction Schaffer CA3 to CA2 feedforward inhibition weights
23. Chevaleyre Siegelbaum 2010 CA3 CA2 feedforward inhibition no LTP; CA2 plasticity model prediction simulation network

Pages read in the browser view: Lopez-Rojas bioRxiv; modeldb.science 187107 (404), 168314, citations/187107; PMC4270080, PMC8482869, PMC9974898, PMC10942544, PMC4392894; bioRxiv Hippocampome 2.0; eScholarship Mankin (too large; landing page empty); pnas.org and cell.com (403); PubMed (cookie wall).
