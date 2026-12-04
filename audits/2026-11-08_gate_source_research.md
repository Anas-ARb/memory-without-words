# Where could a memory-specific plateau gate in CA3 come from? Research report

Date: 2026-11-08. Method: about 34 web searches plus about 25 page fetches. Many PubMed/PMC pages were blocked (captcha), so most evidence below comes from abstracts or summaries, not full text. Confidence labels:
- VERIFIED = I read an abstract or summary of the paper itself.
- TITLE-ONLY = I saw the paper only in a search result list.
- MEMORY = from my own background knowledge, not checked here.

## 1. Summary (10 lines)

1. Onasch et al. 2026 (Neuron, VERIFIED) is a model paper. It does not identify a brain source. Its "context" is an abstract population of inhibitory cells, one per context, each hitting ONE dendrite on EVERY excitatory neuron. Plasticity is allowed only on the dendrite whose inhibition is switched off. Its authors suggest, without testing it, that the real source could be top-down drive to VIP cells that disinhibit SOM cells.
2. Important consequence: in Onasch the gate is "which branch", not "which presynaptic cell". Your oracle is "same memory as presynaptic cell". The two match only if each memory's presynaptic cells land on a memory-specific branch.
3. If the branch for each synapse is random and there are B branches, a wrong-memory raise leaks with probability about 1/B. Blocking 90% needs B of about 10 or more. Blocking 97% needs B of about 33 or more. So random branches alone (your "random dendritic branches" attempt) cannot reach the strict gate. The branch assignment must be learned or allocated, not random.
4. The best-supported biological pieces are separate: dendrite-targeting SOM/NGF inhibition controls dendritic events (CA1 slices, VERIFIED), and inhibition controls how fast place fields form (CA1 in vivo, TITLE-ONLY).
5. CA3 plateau evidence is thin and mixed. Raus Balind et al. 2026 (Sci Adv, VERIFIED) found that CA3 plateaus rarely (about 5%) create new place fields. They suggest an extra gate, possibly cholinergic. Li et al. 2024 (Cell, VERIFIED) found CA3 BTSP is symmetric, acts on recurrent CA3-CA3 synapses, and needs entorhinal input, not DG input.
6. The best match to "which cell belongs to the memory" is a cell-intrinsic tag. Candidates: mossy-fibre-induced excitability priming of CA3 cells (a preprint, VERIFIED summary), and CREB/excitability-based engram allocation (CA1/amygdala, VERIFIED). Both are label-free at synapse level but cell-level, and they leak between memories close in time by design.
7. Global neuromodulators (ACh, LC/dopamine novelty) supply WHEN to allow plasticity, not WHICH memory. They are useful as an epoch gate, not as an identity gate.
8. Nucleus reuniens/mPFC affect memory specificity and context precision (VERIFIED) but project mainly to CA1 stratum lacunosum-moleculare. A direct reuniens-to-CA3 memory-label route was not found with these queries.
9. No source found in the literature supplies an explicit per-memory ID to CA3 dendrites. Whatever you build is a hypothesis. I would rate the final model as "plausible reconstruction", not "known circuit".
10. Recommended: (A) Onasch-style SOM/VIP branch gate with ALLOCATED branch ownership, driven by an EC-like context input; (B) engram priming tag (mossy-fibre/DG-set, decaying, reversible) used as a pairwise pre-AND-post gate. Run both and the combination.

## 2. Ranked candidates

Evidence strength scale: A = direct experiments in CA3 or CA1 on the exact mechanism; B = experiments in a neighbouring system plus a plausible mapping; C = theory, preprint, or mapping only.

| Rank | Candidate | Evidence | What it supplies | Model change needed | Test in your model |
|---|---|---|---|---|---|
| 1 | SOM/OLM/NGF dendritic inhibition with VIP-type disinhibition, branch-specific (Onasch 2026 idea) | B for dendritic inhibition gating dendritic events (Lovett-Barron 2012; Schulz 2018, CA1 slices). C for branch-specific context and for VIP-to-SOM as the context source. Not shown in CA3. | A per-branch "plasticity allowed" window. Content = which branch is open, so it only encodes the memory if branch ownership is memory-specific. | Add K dendritic compartments per pyramidal cell, a dendrite-targeting inhibitory pool (part of the 1000), a VIP-like disinhibitory pool, and a per-synapse branch index. Plateau raise requires the synapse's branch to be disinhibited. | Gate-block fraction vs K (1/K prediction). Then with allocated ownership (design A). |
| 2 | Cell-intrinsic engram tag: mossy-fibre-induced excitability priming of CA3 cells | C-B. Preprint (Input-specific bi-directional regulation of CA3 pyramidal cell excitability, bioRxiv 2023, VERIFIED summary): MF bursts raise distal-dendrite excitability for under about 3 h via Kv1.2 down-regulation; non-MF input reverses it; ensemble CA3 cells in a context showed the signature in vivo. Authors not visible in the fetched text. | A per-cell "primed" state set by the DG ensemble of the current memory, reset by other input. Identity = the sparse DG code for memory k. | Add scalar p_i per pyramidal cell (or per distal compartment). Set by MF input, decays slowly, reset by non-MF drive. Use p_pre * p_post as the gate. | Block fraction vs p threshold, decay time, and temporal gap between memories. |
| 3 | Entorhinal input (layer II/III to CA3 distal dendrites, perforant path) as the instructive/context signal | B. Li et al. 2024 Cell (VERIFIED): CA3 place-field BTSP is at recurrent synapses and needs EC input, not DG input. Grienberger and Magee 2022 Nature (VERIFIED): EC axon silencing prevents CA1 reorganization; EC acts as an instructive signal. | A cue/context pattern arriving in stratum lacunosum-moleculare. Content = EC population code for the current context. | Add an EC population (sparse, memory-specific patterns) projecting to distal compartments. This is the natural source for the signal that drives design A's VIP pool. | Lesion EC drive in the model: does the gate collapse? Randomise EC patterns: does precision fall? |
| 4 | Cholinergic (medial septum) and global neuromodulation | B for timing. Hasselmo, Schnell, Barkai 1995 J Neurosci (VERIFIED): ACh suppresses recurrent CA3 transmission in stratum radiatum, switching encoding vs recall. Raus Balind 2026 (VERIFIED) suggests ACh as an extra CA3 plateau gate. | WHEN: an encoding-mode window. No memory content. | Add a global ACh variable that scales recurrent synaptic strength and plateau probability. | Check that it removes recall-time cross-talk, but expect no gain on memory identity. |
| 5 | Engram allocation by CREB/excitability | A in CA1 and amygdala, not CA3. Cai et al. 2016 Nature (VERIFIED): shared neurons link memories close in time. Rashid et al. 2016 Science (VERIFIED): excitability competition decides allocation. Ryan et al. 2015 Science (VERIFIED): engram-specific connectivity strengthens. | Which cells are eligible members of memory k. | Per-cell excitability bias at encoding time, decaying in hours. | Gate by allocation window. Prediction: leakage between memories encoded close in time. |
| 6 | LC/dopamine novelty signal | A for CA1 memory persistence (Takeuchi et al. 2016 Nature, VERIFIED). | Novelty/"this matters" scalar. | Scalar multiplier on plateau probability. | Same as rank 4. |
| 7 | Nucleus reuniens and mPFC | B. Xu and Südhof 2013 Science (VERIFIED): mPFC-reuniens-hippocampus circuit sets memory specificity vs generalisation. bioRxiv 2018 (VERIFIED summary): reuniens needed for precise contextual fear memories. Target is mostly CA1 stratum lacunosum-moleculare. | Rule/context "which situation". Not a per-memory ID. | Optional extra input to distal compartments. | Treat as a source for the context vector in design A. |
| 8 | Mossy-fibre detonator as a plateau-triggering teacher | C. Li et al. 2024 (VERIFIED) found CA3 place-field BTSP does not act at DG synapses and does not need DG input. Mossy fibre stimulation had a transient inhibitory-looking effect on CA3 spatial firing in the title I found (Transient effect of mossy fiber stimulation on spatial firing of CA3 neurons, Hippocampus 2019, TITLE-ONLY). | Sparse, strongly driving input at the soma-proximal radiatum/lucidum. | Already in many models. | Weak case as the gate; keep as an input and as the priming source in rank 2. |
| 9 | CA2 | C-B. Oliva et al. 2020 Nature (VERIFIED): CA2 SWR reactivation promotes social memory. Hitti and Siegelbaum 2014 (TITLE-ONLY; I did not read it). | Possibly a ripple-time reactivation pacemaker. No evidence of a plateau gate. | New CA2 module. | Low priority. |
| 10 | Astrocyte ensembles | C-B. Kwon, Williamson et al. 2024 Nature (summary only; author list not fully read): learning-associated hippocampal astrocyte ensembles sit near engram neurons and regulate recall. | Slow, local, memory-specific tag at the tissue level. | Slow variable per spatial neighbourhood. | Overlaps with the "slow tag" you already tried, so low expected gain. |
| 11 | Synaptic tagging and capture | Background only (Frey and Morris, MEMORY). | Synapse-level slow tag. | Already tried. | None. |
| 12 | CA1/subiculum back-projections | Not found with these queries (see section 4). | - | - | - |

## 3. Top 2 recommended designs

### Design A: Branch gate with allocated ownership (Onasch + EC context + VIP/SOM)

Idea: each memory k opens one dendritic "slot" on every cell. The slot is chosen by an allocation rule, not by the oracle schedule. A plateau raises only synapses that sit on the open slot. A synapse owns a slot because its presynaptic cell was active when that slot was first opened.

Declare these rules and parameters:
- Compartments: K = 16 distal branches per CA3 pyramidal cell (K >= 12 so that 12 memories can each own a branch). Plateau local to a branch.
- Inhibitory pools: 400 SOM-type dendritic inhibitory cells, each targeting one branch index across all pyramidal cells (as in Onasch). 100 VIP-type cells that inhibit the SOM cells. Total about 500 of your 1000 interneurons.
- Context input: an EC-like population of 500 cells, with a sparse random code per memory (about 5% active). A fixed EC-to-VIP map with random weights selects which VIP/SOM group is relieved of inhibition.
- Baseline: all branches inhibited (Onasch used 400 Hz for "off", 0 Hz for "on" at the context cells; use equivalent GABA conductance in your LIF units).
- Ownership rule: when a branch is open and a presynaptic cell fires within the BTSP window, the synapse is assigned to that branch if currently unowned. Open branches are chosen as the least-used branch at the time of the first exposure (an allocation rule).
- Gate: plateau raise on synapse s is allowed only if branch(s) is disinhibited at plateau time.
- Prediction: block fraction rises from 1 - 1/K for random assignment (K=16 gives about 94%) to near 100% for allocated assignment, minus collisions when memories exceed K.
- Controls: K = 6, 12, 16, 32. Random branch assignment vs allocated. EC pattern shuffled.

This tests directly whether the gate needs a label or whether a branch address is enough.

### Design B: Primed-ensemble pairwise gate (mossy-fibre/DG-set tag, decays and resets)

Idea: the sparse DG code of memory k primes a subset of CA3 cells. A plateau at cell i may raise input from cell j only if both are primed. This is label-free at synapse level.

Declare:
- Variable p_i in [0,1] per pyramidal cell. Rise: p_i += 0.5 per mossy-fibre burst (3 or more spikes in 20 ms). Decay: tau_p = a few multiples of the encoding gap (the paper's window is under about 3 h; scale to your simulated time so that tau_p is about 2 memory-presentation intervals).
- Reset: strong non-MF drive (somatic bursts, perforant path high-frequency) sets p_i -= 0.5, as in the preprint.
- Gate: raise allowed if p_i > 0.4 and p_j > 0.4.
- Sparsity: DG ensemble about 2-5% of granule cells; MF-to-CA3 fan-out chosen so each memory primes about 5% of CA3 cells.
- Prediction: block fraction is high if memories are separated in time by more than tau_p and the ensembles do not overlap. It will leak for memories close in time or for shared cells. That leak is also seen in vivo (Cai 2016; Rashid 2016), so it is a biologically honest limit, not a bug.
- Controls: vary tau_p, vary overlap, vary gap. Combine with Design A (AND of the two gates).

If A alone fails on collisions and B alone fails on timing, the AND of A and B is the candidate for the final model.

### Caveats to carry into the paper or notes
- There is no direct in vivo evidence that CA3 plateaus are input-specific by memory. Input specificity in CA1 is at synapse level, set by input weight and timing (Milstein et al. 2021 eLife, VERIFIED), with no memory label.
- Dendritic NMDA spikes in CA3 are branch-local (Brandalise et al. 2016 Nature Communications, VERIFIED), which supports branch-level gating as a plausible unit.
- Your problem may come from eligibility overlap in time (many cells active near a plateau), not from missing memory identity. I cannot check that. If so, a tighter eligibility window or ACh-linked epoch gate (rank 4) might close part of the gap.

## 4. Queries tried (all via web search, 36 in total)

1. Onasch 2026 branch-specific inhibition context signal plateau potentials potentiation
2. behavioral time scale synaptic plasticity CA3 pyramidal neurons plateau potentials
3. entorhinal cortex layer III input CA1 distal dendrite plateau potential place field formation Bittner Magee
4. nucleus reuniens CA1 stratum lacunosum-moleculare dendritic inhibition disinhibition memory
5. engram allocation CREB excitability neurons recruited memory Josselyn Silva
6. inhibitory gating of dendritic plateau potentials hippocampus somatostatin interneurons CA1 dendritic spikes
7. CA3 pyramidal cell dendritic plateau potentials input-specific mossy fiber perforant path in vivo
8. heterosynaptic plasticity input specificity dendritic branch clustered synapses hippocampus
9. dentate gyrus mossy fiber teaching signal CA3 memory encoding pattern separation engram cells
10. CA2 modulates CA3 recurrent network social memory sharp wave Hitti Siegelbaum
11. medial septum cholinergic modulation CA3 recurrent synapses encoding retrieval Hasselmo
12. Onasch Gjorgjieva branch-specific plasticity inhibition dendrites model
13. Grienberger Magee entorhinal cortex layer 3 input CA1 place field plasticity 2022 Science
14. Milstein Magee bidirectional synaptic plasticity rapidly modifies hippocampal representations
15. locus coeruleus dopamine CA3 novelty memory Kempadoo Takeuchi Duszkiewicz
16. VIP interneurons CCK disinhibition CA1 CA3 hippocampus learning dendritic inhibition gating
17. CA3 recurrent collaterals engram cell-specific connectivity synaptic strengthening Ryan Roy Tonegawa 2015
18. Fernandez-Ruiz CA3 BTSP place fields formation CA3 neurons plateau dendritic complex spike
19. Rashid Josselyn 2016 competition between engrams
20. Cai Silva 2016 shared neuronal ensemble links memories across time
21. astrocyte ensembles engram memory-specific astrocytes learning Williamson Lyons
22. synaptic tagging and capture Frey Morris input specificity dendritic branch plasticity-related proteins
23. perforant path entorhinal layer II CA3 distal dendrite stratum lacunosum-moleculare cue retrieval context Rolls Treves
24. Rolotti Losonczy local feedback inhibition tightly controls rapid formation of hippocampal place fields
25. Lovett-Barron Losonczy regulation of neuronal input transformations by tunable dendritic inhibition OLM
26. CA3 interneurons oriens lacunosum-moleculare neurogliaform cells stratum lacunosum-moleculare CA3 feedforward inhibition perforant path
27. acetylcholine muscarinic CA3 recurrent collateral suppression perforant path enhancement encoding retrieval Hasselmo Schnell Barkai 1995
28. nucleus reuniens projection hippocampus CA3 prefrontal contextual memory specificity Ito Eichenbaum
29. mossy fiber detonator synapse teaching signal CA3 place field formation granule cell silencing Hainmueller Bartos
30. "Assembly-based computations through contextual dendritic gating of plasticity"
31. Kim Spruston CA3 pyramidal dendritic spikes recurrent synapse LTP; CA3 mossy fiber input-timing dependent dendritic spike
32. CA1 subiculum back-projection to CA3 entorhinal feedback hippocampal CA3 pyramidal cells GABAergic projection
33. Hitti Siegelbaum 2014 CA2 region essential for social memory Nature

Also two direct page fetches that returned nothing usable: the JNeurosci 2026 paper (fetch failed) and PubMed/PMC pages (captcha).

Not found with these queries:
- A paper showing a memory-specific top-down signal delivered to CA3 dendrites. Not found with queries 1, 7, 8, 12, 16, 26, 28.
- Direct reuniens-to-CA3 projection evidence. Not found with queries 4 and 28.
- CA1/subiculum back-projections to CA3 as a gating source. Query 32 returned only generic hits that I did not open, so this is untested rather than negative.
- Whether CA3 plateaus are input-specific by memory. Not found with queries 2, 7, 18; related CA3 plateau papers (Raus Balind 2026; Blazsek 2024 FENS poster) say CA3 BTSP is rarer or different from CA1.

## 5. Sources

- Onasch S, Miehl C, Miekus MM, Gjorgjieva J. Assembly-based computations through contextual dendritic gating of plasticity. Neuron, 2026 (preprint bioRxiv 2025). https://www.biorxiv.org/content/10.1101/2025.07.22.666089.full.pdf ; news item https://synergy-munich.de/news-events/how-dendrites-help-neural-circuits-learn-without-forgetting/9b5f092bb3926df2
- Li Y, Briguglio J, Romani S, Magee J. Mechanisms of memory-supporting neuronal dynamics in hippocampal area CA3. Cell, 2024. https://janelia.org/publication/mechanisms-of-memory-storage-and-retrieval-in-hippocampal-area-ca3
- Raus Balind S, Lukő B, Plangár I, Blazsek M, Ujfalussy BB, Makara JK. Distinct types of dendritic Ca2+ spikes in CA3 pyramidal neurons associated with neuronal activity changes during navigation. Science Advances 12, eaec6015, 2026. https://publikacio.ppke.hu/id/eprint/3690/1/sciadv.aec6015.pdf
- Blazsek M, Szamosfalvi K, Raus Balind S, et al. Characteristics of place field formation in the hippocampal CA1 and CA3 regions. FENS Forum 2024 poster. https://world-wide.org/fens-24/characteristics-place-field-formation-xr2zrwoy
- Grienberger C, Magee JC. Entorhinal cortex directs learning-related changes in CA1 representations. Nature 611, 2022. https://www.sciencedaily.com/releases/2022/11/221103163018.htm
- Milstein AD, Li Y, Bittner KC, Grienberger C, Soltesz I, Magee JC, Romani S. Bidirectional synaptic plasticity rapidly modifies hippocampal representations. eLife 10:e73046, 2021. https://elifesciences.org/articles/73046
- Input-specific bi-directional regulation of CA3 pyramidal cell excitability: its implications in sequence learning. bioRxiv 2023 (authors not visible in fetched text). https://www.biorxiv.org/content/10.1101/2023.03.29.534692.full.pdf
- Brandalise F, Carta S, Helmchen F, Lisman J, Gerber U, et al. Dendritic NMDA spikes are necessary for timing-dependent associative LTP in CA3 pyramidal cells. Nature Communications 7:13480, 2016. https://link.springer.com/article/10.1038/ncomms13480
- Schulz JM, Knoflach F, Hernandez MC, Bischofberger J. Dendrite-targeting interneurons control synaptic NMDA-receptor activation via nonlinear alpha5-GABAA receptors. Nature Communications 9:3576, 2018. https://www.nature.com/articles/s41467-018-06004-8
- Lovett-Barron M, Turi GF, Kaifosh P, et al., Losonczy A. Regulation of neuronal input transformations by tunable dendritic inhibition. Nature Neuroscience 15:423, 2012. https://janelia.org/publication/regulation-neuronal-input-transformations-tunable-dendritic-inhibition
- Rolotti SV, et al. Local feedback inhibition tightly controls rapid formation of hippocampal place fields. Neuron, 2022 (TITLE-ONLY; abstract not read). https://pmc.ncbi.nlm.nih.gov/articles/PMC8897257
- Hasselmo ME, Schnell E, Barkai E. Dynamics of learning and recall at excitatory recurrent synapses and cholinergic modulation in rat hippocampal region CA3. J Neurosci 15:5249, 1995. https://bioweb.supagro.inrae.fr/ESTHER/paper/Hasselmo_1995_J.Neurosci_15_5249
- Takeuchi T, Duszkiewicz AJ, Sonneborn A, et al., Greene RW, Morris RGM. Locus coeruleus and dopaminergic consolidation of everyday memory. Nature 537:357, 2016. https://link.springer.com/10.1038/nature19325
- Xu W, Südhof TC. A neural circuit for memory specificity and generalization. Science 339, 2013. https://ui.adsabs.harvard.edu/abs/2013Sci...339.1290X
- Nucleus reuniens is required for encoding and retrieving precise, hippocampal-dependent contextual fear memories in rats. bioRxiv 2018 (authors not visible). https://www.biorxiv.org/content/10.1101/340190v2
- Cai DJ, Aharoni D, Shuman T, et al. A shared neural ensemble links distinct contextual memories encoded close in time. Nature 534:115, 2016. https://link.springer.com/article/10.1038/nature17955
- Rashid AJ, et al. Competition between engrams influences fear memory formation and recall. Science, 2016. https://www.pubmed.gov/27463673/
- Ryan TJ, Roy DS, Pignatelli M, Arons A, Tonegawa S. Engram cells retain memory under retrograde amnesia. Science 348:1007, 2015. https://dspace.mit.edu/handle/1721.1/108057
- Oliva A, Fernández-Ruiz A, Leroy F, Siegelbaum SA. Hippocampal CA2 sharp-wave ripples reactivate and promote social memory. Nature 587:264, 2020. https://www.nature.com/articles/s41586-020-2758-y
- Kwon W, Williamson MR, et al., Deneen B. Learning-associated astrocyte ensembles regulate memory recall. Nature, 2024 (news summary only). https://neurosciencenews.com/astrocytes-memory-storage-27982/
- Hitti FL, Siegelbaum SA. The hippocampal CA2 region is essential for social memory. Nature, 2014 (TITLE-ONLY). https://neurosciencenews.com/ca2-brain-region-social-memory-786/
- Synaptic tagging and capture (Frey and Morris): background, not checked here. https://en.wikipedia.org/wiki/Synaptic_tagging
- Transient effect of mossy fiber stimulation on spatial firing of CA3 neurons. Hippocampus, 2019 (TITLE-ONLY). https://www.biorxiv.org/content/10.1101/324699.full.pdf
