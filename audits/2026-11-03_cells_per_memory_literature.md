# Cells per memory: literature check (2026-11-03)

Question: the model gives each memory a 120-cell CA3 ensemble (of 8,000, 1.5%), and the stochastic plateau rule (p about 0.021 per ensemble cell per own-event window) potentiates only about 2 to 3 cells per memory and place over 4 days. How many potentiated cells does a memory need, and what does real CA3 show?

Method: paper-lookup skill. Records from Europe PMC (search, core abstracts, fullTextXML), NCBI eFetch (PMC JATS), Crossref (DOI and licence), PMC article HTML, and the Springer open-access HTML for one CC BY paper. Unpaywall not used. Access date 2026-11-03.

Tags: VERIFIED = full text retrieved, location given. ABSTRACT-ONLY = only the database abstract was read. NOT VERIFIED = recalled or reported but not found in a retrieved text.

## Q1. Assembly size needed for recall in Luboeinski and Tetzlaff models

| Source | Number | Tag and location |
|---|---|---|
| Luboeinski and Tetzlaff 2021, Commun Biol 4:275, DOI 10.1038/s42003-021-01778-y, PMID 33658641, PMC7977149 | Network: 1,600 excitatory + 400 inhibitory LIF neurons, connection probability 0.1, only E to E plastic | VERIFIED, Methods ("1600 excitatory and 400 inhibitory") and Results ("2000 neurons with 20% being inhibitory and a 0.1 average probability") |
| same | Recall cue = 50% of the learned assembly for 0.1 s; functional memory defined as pattern completion coefficient Q at least 0.03 | VERIFIED, Results (recall paragraph) and Results (memory functionality definition) |
| same | About 100 neurons: "too small to exhibit functional pattern completion"; above 500: activity becomes self-sustained (no longer a normal memory) | VERIFIED, Results, paragraph on assembly size, citing Fig. 5a, b |
| same | Fig. 5a values read from the figure image: n_CA 50 and 100 below threshold (Q about 0.01) at both 10 s and 8 h; 150 just at threshold (Q about 0.03 to 0.035); 200 clearly above (Q about 0.055 at 10 s, 0.07 at 8 h); 250 to 500 above, peak at 8 h near 350 (Q about 0.27) | VERIFIED, Fig. 5a (image read directly; values are visual estimates) |
| same | Default assembly in the inhibition sweep is n_CA = 150; only a sub-region of inhibition settings (red box) gives Q at least 0.03 | VERIFIED, Fig. 4 caption ("nCA = 150") |
| same | As fractions of excitatory cells: 100/1600 = 6.3% fails, 150/1600 = 9.4% marginal, 200/1600 = 12.5% works | derived from VERIFIED numbers |
| Luboeinski and Tetzlaff 2022, Cognitive Computation 15:1211-1230, DOI 10.1007/s12559-022-10021-7 (CC BY 4.0, per Crossref); preprint DOI 10.1101/2021.04.15.439982 | Network 2,500 excitatory + 625 inhibitory; each of three assemblies has 600 neurons (24% of excitatory cells) | VERIFIED, Methods "Population Structure" and Discussion (Springer HTML) |
| Owner recollection "100 fail, 150 marginal, 200 or more work" | Matches Fig. 5a of the 2021 paper | VERIFIED against Fig. 5a |

Note: the 2021 threshold is for one inhibition setting (w_ie/h0 = 4, w_ii/h0 = 4) and its weights; it is not a universal constant.

## Q2. Real CA3: share of cells active per environment or episode

| Source | Number | Tag and location |
|---|---|---|
| Alme et al. 2014, PNAS 111:18428, DOI 10.1073/pnas.1421056111, PMID 25489089, PMC4284589 | 342 CA3 cells, 210 active in at least one of 11 rooms; at 0.10 Hz threshold 39% silent in all rooms, 30% active in one room, 13% in two | VERIFIED, Results, Fig. 3B (PMC HTML) |
| same | Probability a cell is active in a given room: lambda = 0.14 (0.10 Hz threshold); 85% of cells fit a binomial with lambda = 0.07, the rest are a high-activity tail | VERIFIED, Results, Fig. 4A |
| same | Nearly all cells active in a room had confined firing fields | VERIFIED, Results, Fig. 3A |
| Vazdarjanova and Guzowski 2004, J Neurosci 24:6489, DOI 10.1523/JNEUROSCI.0350-04.2004, PMID 15269259, PMC6729865 | Arc/H1a catFISH: about 18% of CA3 neurons active in one exploration session of a context, vs about 35% in CA1; caged controls about 5% | VERIFIED, Abstract and Results, Fig. 3c (PMC HTML) |
| Thompson and Best 1989, J Neurosci 9:2382, DOI 10.1523/JNEUROSCI.09-07-02382.1989, PMID 2746333 | Nearly two thirds of pyramidal units silent when awake; over 92% of active units were place cells in at least one environment (not CA3-specific in abstract) | ABSTRACT-ONLY |
| Leutgeb et al. 2004, Science 305:1295, DOI 10.1126/science.1100265, PMID 15272123 | Distinct CA3 subsets active in each room; no percentage in abstract | ABSTRACT-ONLY (full text not open) |
| Mankin et al. 2012, PNAS, DOI 10.1073/pnas.1214107109, PMID 23132944 | CA3 patterns highly reproducible across hours to days; no percentage in abstract | ABSTRACT-ONLY |
| Lee et al. 2004, Nature, DOI 10.1038/nature02739, PMID 15229614; Lee, Rao, Knierim 2004, Neuron, DOI 10.1016/j.neuron.2004.05.010, PMID 15182719 | CA3 more coherent under cue rotation; CA3 fields shift backward on first cue-changed day. No active-fraction numbers in abstracts | ABSTRACT-ONLY |
| Dong et al. 2021, Nat Commun 12:2977 (not eLife), DOI 10.1038/s41467-021-23260-3, PMID 34016996, PMC8137926 | Multi-field place cells: 1 to 2% in CA3 vs 10 to 15% in CA1. Place-cell percentage per environment is only in Fig. 2a bar plot, not in text | VERIFIED (multi-field), Discussion; percentage NOT VERIFIED |
| Owner-requested "cells recruited by one event" in CA3 | No retrieved source gives a per-event (non-spatial) CA3 recruitment count | NOT VERIFIED (nothing found) |

## Q3. Plateau or field-formation rates in CA3

| Source | Number | Tag and location |
|---|---|---|
| Li, Briguglio, Romani, Magee 2024, Cell 187:6804, DOI 10.1016/j.cell.2024.09.041, PMID 39454575 | CA3 place fields made by a symmetric BTSP at CA3 to CA3 recurrent synapses, not DG synapses; EC input needed to update; model gives attractors with high capacity. No rate numbers in abstract | ABSTRACT-ONLY |
| Dong et al. 2021, Nat Commun, PMC8137926 | Novel environment: only 9% of CA3 fields form on lap 1 vs 30% in CA1; CA3 onset laps spread more uniformly (gradual formation). n = 532 CA3 fields in N day 1 | VERIFIED, Results, Fig. 2d, e and legend |
| same | CA3 fields more stable across days (mean spatial correlation 0.70 vs 0.49 in CA1); higher stable fraction in CA3 in all mice | VERIFIED, Results, Fig. 4c to e |
| Madar, Jiang, Dong, Sheffield 2025, Nat Neurosci, DOI 10.1038/s41593-025-01894-6, PMID 40113934 | BTSP events rare, more frequent in new experiences, probability decays after field onset; BTSP in CA3 less frequent than in CA1 | ABSTRACT-ONLY |
| Madar et al. 2025 review, J Neurosci, DOI 10.1523/JNEUROSCI.1332-25.2025, PMID 41224656, PMC12614050 | "Spontaneous BTSP induction also appears less frequent in CA3 than CA1"; CA3 kernel symmetric in familiar, asymmetric in novel contexts; sparse stochastic symmetric BTSP forms stable attractors | VERIFIED, section "Localization: Where Does BTSP..." (PMC HTML) |
| Sheffield et al. 2017, Neuron 96:490, DOI 10.1016/j.neuron.2017.09.029, PMID 29024668, PMC5642299 | CA1 only, not CA3: 116/279 fields appeared on lap 1 of novel VR, 35/279 on lap 2, 128/279 later | VERIFIED, Results (CA1); not usable as a CA3 rate |

No retrieved source gives a per-lap plateau probability for CA3 as a number. Our p = 0.021 cannot be checked against data from these sources.

## Implications (hypotheses, not findings)

- H1. Two to three potentiated cells per memory and place is far below every reference point found. Real CA3 recruits roughly 7 to 18% of cells per environment (Alme lambda 0.07 to 0.14; Arc about 18%), which for 8,000 cells is about 560 to 1,440 active cells per context. The only verified recurrent-network threshold (Luboeinski 2021) needed about 150 to 200 cells (9 to 13% of excitatory cells) for pattern completion. Prediction: recall from a partial cue will fail in our model unless potentiated cells per memory rise by one to two orders of magnitude, or each potentiated synapse is far stronger.
- H2. The quantity that likely transfers between models is not a cell count but the recurrent drive a non-cued member gets: assembly size x connection probability x potentiated weight, compared with threshold. In Luboeinski 2021 the threshold sat near 150 x 0.1 = 15 assembly inputs per cell (about 7 to 8 from the 50% cue). Test: compute this product for our 120-cell ensembles at the real CA3 connectivity of our model, with only 2 to 3 potentiated cells.
- H3. A low per-event rate can be right (Madar 2025: BTSP rare, less frequent in CA3, decaying after onset; Dong 2021: CA3 fields form gradually, 9% on lap 1), but the data show CA3 fields do form within a session and stay stable across days. Prediction: if field formation is the outcome, the rate times the number of own-event windows should bring a large fraction of the ensemble (not 2 to 3 of 120) to a stable field within the first sessions; either p or the number of eligible windows is too low, or the 120-cell ensemble is too small.
