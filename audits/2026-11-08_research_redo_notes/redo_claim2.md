# Re-test: is there a presynaptic version of history gating?

Claim: no evidence that a presynaptic cell's (bouton's, axon's) own recent plasticity history (e.g. a strong plasticity event or plateau for another memory) makes its synapses less potentiable by a new postsynaptic plateau.
Method: OpenAlex search (no mailto), Europe PMC abstract retrieval by DOI, OpenAlex cited_by (cites:) lists. Generic client name, no email. All read levels below are ABSTRACT ONLY (full text not opened). Numbers not in an abstract are not given. Nothing from memory is stated as a number.

## Queries tried (OpenAlex relevance search unless noted; 34 formulations + 2 citation lists)
1 presynaptic metaplasticity release probability
2 presynaptic history-dependent plasticity prior activity reduces subsequent LTP
3 axonal resource sharing synaptic vesicle competition between boutons
4 presynaptically silent synapses activity-dependent
5 presynaptic homeostatic competition axon boutons synaptic strength normalization
6 metaplasticity mossy fiber presynaptic LTP prior activity
7 Aplysia sensory neuron heterosynaptic plasticity history prior training occlusion
8 presynaptic weight normalization model synaptic resources axon
9 Fiete STDP heterosynaptic competition presynaptic
10 cerebellar parallel fibre presynaptic LTP occlusion prior activity cAMP
11 axonal competition vesicle pool sharing between boutons plasticity
12 presynaptic silencing after activity release probability depression long-lasting
13 Crawford Mennerick presynaptically silent synapses
14 presynaptic cannabinoid heterosynaptic depression neighbouring synapses axon
15 history of presynaptic activity determines subsequent presynaptic LTP mossy fiber
16 Aplysia sensorimotor presynaptic facilitation prior history limits further facilitation
17 presynaptic LTP saturation occlusion prior induction bouton
18 synaptic weight normalization presynaptic total outgoing weight constant
19 limited presynaptic resources homeostatic plasticity model total output conserved
20 axon-wide homeostatic scaling presynaptic neuron firing history
21 Castillo presynaptic LTP review
22 presynaptic metaplasticity (short form)
23 vesicle superpool spans multiple terminals
24 synapses of same axon compete sibling boutons heterosynaptic presynaptic
25 heterosynaptic depression neighbouring presynaptic terminals nitric oxide retrograde
26 endocannabinoid heterosynaptic spread presynaptic terminals LTD
27 mossy fiber LTP occlusion prior potentiation PKA RIM1alpha
28 Fiete/Senn/Hahnloser STDP heterosynaptic competition long sequences
29 synaptic scaling neuron-wide axon-level homeostasis same presynaptic neuron
30 Aplysia homosynaptic depression recovery facilitation history serotonin
31 presynaptic plasticity history metaplasticity bouton vesicle priming Munc13
32 calcium channel presynaptic plateau burst depression subsequent potentiation axon
33 mossy fiber bouton prior activity LTP induction history repeated LTP
34 BTSP CA3 inputs depression of recently active inputs CA1 plateau
35 presynaptic normalization homeostatic model outgoing weights axonal competition spiking
36 Triesch intrinsic and synaptic plasticity presynaptic normalization
37 competition between boutons of same axon for limited active zone proteins
38 heterosynaptic: other synapses of presynaptic neuron depress when one potentiates (divisive normalization)
39 input-specific metaplasticity prior activation of same input reduces LTP
40 Schaffer collateral priming NMDA metaplasticity input specific
41 synaptic tagging and capture presynaptic tag bouton
42 retrograde nitric oxide tag presynaptic terminal LTP maintenance
43 presynaptic homeostatic plasticity review
44 neuron-wide presynaptic strength regulation axon identity release probability
45 OpenAlex cites: Soares 2017 (30 citers listed) ; cites: Pelkey 2008 (70 citers, 15 listed)
Not done (budget): Semantic Scholar graph, bioRxiv full text search, Fiete 2010 itself (search 9 and 28 did not return it by title; not verified), Rizzoli/Darcy axonal sharing beyond Staras, BTSP papers on CA3 pre cell history.

## Findings table (all ABSTRACT ONLY)

| # | Paper | Journal, DOI, PMID | Shows | Sign for the claim | Time scale |
|---|---|---|---|---|---|
| 1 | Soares, Lee, Beique 2017, Metaplasticity at CA1 synapses by homeostatic control of presynaptic release dynamics | Cell Rep, 10.1016/j.celrep.2017.10.025, 29091767 | Prolonged network inactivity strengthens synapses homeostatically, and they then fail to express LTP; cause is presynaptic (reduced release fidelity in trains), not postsynaptic (silent fractions, uncaging LTP intact). | REDUCES later potentiation, presynaptic locus. But the trigger is activity deprivation at network level, not own plasticity event for another memory. Closest mechanistic form: prior strengthening of a presynaptic site reduces later LTP. | prolonged (days-scale deprivation; exact duration not in abstract) |
| 2 | Goussakov, Fink, Elger, Beck 2000, Metaplasticity of mossy fiber transmission involves altered release probability | J Neurosci, 10.1523/jneurosci.20-09-03434.2000, 10777806 | Weeks after kainate status epilepticus, mossy fibre (not associational-commissural) loses paired-pulse facilitation, augmentation, LTP; LTP block persists when AC/PKA are pharmacologically driven; releasable pool larger, higher Pr. | REDUCES later LTP at the presynaptic locus, pathway-specific (MF only). Pathological in vivo activity, not a single plasticity event. Consistent with Pr ceiling/occlusion. | weeks |
| 3 | Pelkey, Topolnik, Yuan, Lacaille, McBain 2008, State-dependent cAMP sensitivity ... metaplasticity in feedforward inhibitory circuit | Neuron, 10.1016/j.neuron.2008.11.018, 19109906 | At MF to stratum lucidum interneuron synapses, HFS with mGluR7 active gives presynaptic LTD; after mGluR7 internalization the same HFS gives presynaptic LTP. Prior history switches the sign. | SIGN SWITCH (history changes whether presynaptic potentiation is possible). Genuine presynaptic, bouton-type-specific metaplasticity. Direction: after a prior event, potentiation becomes MORE available. | minutes (internalization); exact not in abstract |
| 4 | Antonov, Kandel, Hawkins 2010, Presynaptic and postsynaptic mechanisms ... metaplasticity in Aplysia | J Neurosci, 10.1523/jneurosci.4947-09.2010, 20410130 | Dishabituation after habituation (metaplasticity paradigm) uses presynaptic PKC instead of PKA/CaMKII, no protein synthesis, no spike broadening, unlike sensitization. | History changes the presynaptic MECHANISM of facilitation; abstract does not report reduced or increased amount. Invertebrate presynaptic history effect exists. | short and intermediate term |
| 5 | Crawford, Chang, Hyrc, Mennerick 2011, Calcium-independent inhibitory G-protein signaling induces persistent presynaptic muting | J Neurosci, 10.1523/jneurosci.4960-10.2011, 21248122 | After prolonged increased activity or depolarization, glutamatergic terminals are selectively silenced ("mute"); pertussis-toxin sensitive, Gi/o; A1 and GABA-B agonists reproduce it. | Activity history silences presynaptic terminals (output drops). Whether silent terminals resist later potentiation: see row 6. Cell-wide homeostatic, not memory-specific. | prolonged depolarization (duration not in abstract) |
| 6 | Chang, Jiang, Moulder, Mennerick 2010, Rapid activation of dormant presynaptic terminals by phorbol esters | J Neurosci, 10.1523/jneurosci.1159-10.2010, 20668189 | Basally dormant terminals can be awakened by PDBu, but synapses rendered inactive by prolonged depolarization were NOT awakened by PDBu (abstract sentence). | DIRECT SUPPORT for a presynaptic block: activity-silenced terminals resist a potentiating (recruiting) signal. Not a memory-specific plateau. | prolonged depolarization |
| 7 | Engert, Bonhoeffer 1997, Synapse specificity of LTP breaks down at short distances | Nature, 10.1038/40870, 9230437 | Within <70 micrometre, neighbouring synapses are potentiated "regardless of their own history of activation". | AGAINST history gating among nearby inputs (history ignored). Postsynaptic cell/zone-level, not presynaptic history per se. | minutes |
| 8 | Staras ... Goda 2010, A vesicle superpool spans multiple presynaptic terminals | Neuron, 10.1016/j.neuron.2010.03.020, 20399727 | Recycling vesicles exchange between terminals (about 4 percent of pool per min, abstract); BDNF/TrkB-local control of capture. | Mechanistic basis for an axon-level shared resource across boutons. No plasticity-history test. | minutes |
| 9 | Letellier, Levet, Thoumine, Goda 2019, Differential role of pre- and postsynaptic neurons ... synaptic strengths across dendrites | PLoS Biol, 10.1371/journal.pbio.2006223, 31166943 | Stimulating one presynaptic neuron causes input-specific, branchwise clustering of presynaptic strengths, with heterosynaptic changes at distant synapses. | Presynaptic-neuron identity organizes strength; a presynaptic neuron's activity history is a variable. Sign for later potentiation not tested. | not in abstract |
| 10 | Doussau, Humeau, Benfenati, Poulain 2010, Fast reactivation of release sites switched off during low-frequency depression | J Neurosci, 10.1523/jneurosci.3644-09.2010, 21148007 | Aplysia cholinergic synapse: low-frequency firing silences a release-site subpopulation; slow spontaneous reactivation; tetanus switches silent sites back on at once (PKA, synapsin). | Presynaptic activity history reduces output (silencing) but a strong tetanus REVERSES it ("resetting independent of recent history"). Opposes the idea of history blocking later strengthening. | seconds to minutes |
| 11 | Davidson, Kaushik, Hige 2023, Dopamine-dependent plasticity heterogeneous across boutons of Drosophila mushroom body | eNeuro, 10.1523/eneuro.0275-23.2023, 37848287 | Presynaptic LTD of Kenyon cell boutons is compartment-specific; only boutons strongly driven by the paired odor show calcium depression. | Bouton-level, activity-gated presynaptic plasticity exists; no test of a prior event blocking a later one. | trial-scale |
| 12 | Weichard ... Kiel 2023, Fully-primed slowly-recovering vesicles mediate presynaptic LTP at neocortical neurons | PNAS, 10.1073/pnas.2305460120, 37856547 | L5 LTP raises fully-primed, slowly recovering vesicles; stronger synapses recover more slowly from depression. | Mechanism for a ceiling: strong (already potentiated) synapses have changed dynamics. No second-induction test. | post-LTP |
| 13 | Castillo 2012, Presynaptic LTP and LTD of excitatory and inhibitory synapses | CSH Perspect Biol, 10.1101/cshperspect.a005728, 22147943 | Review: common induction rules of presynaptic LTP/LTD; many need retrograde signalling. | Review; abstract mentions no history gating. Full text not read. | n/a |
| 14 | Yang, Calakos 2011, Munc13-1 required for presynaptic LTP; Pan ... McNamara 2011, vesicular zinc and mf-LTP | J Neurosci 10.1523/jneurosci.2276-11.2011 (21849565); Neuron 10.1016/j.neuron.2011.07.019 (21943607) | MF LTP uses RIM1a/Munc13 priming; vesicular zinc required for presynaptic MF LTP. | Resource/priming machinery is the likely ceiling variable. No history test in the abstracts. | n/a |
| 15 | Bouchard, Ganguli, Brainard 2015, Role of the site of synaptic competition ... | Front Comput Neurosci, 10.3389/fncom.2015.00092, 26257637 | Models with PRE-synaptic competition (weights out of one cell conserved) learn forward transition probabilities; postsynaptic competition learns backward. | Computational precedent: presynaptic budget/normalisation. A budget makes strengthening one output cost its siblings (a form of presynaptic heterosynaptic competition), not a time-decaying history gate. | model |
| 16 | Chistiakova ... Volgushev 2015, Homeostatic role of heterosynaptic plasticity | Front Comput Neurosci, 10.3389/fncom.2015.00089, 26217218 | Review of heterosynaptic plasticity as homeostatic constraint in STDP models (competition, stability). | Mostly postsynaptic-cell-centred. | model |
| 17 | Lee, Yasuda, Ehlers 2010, Metaplasticity at single glutamatergic synapses | Neuron, 10.1016/j.neuron.2010.05.015, 20620872 | Single-synapse metaplasticity set by spontaneous release, via postsynaptic NMDAR subunit switch. | This is the standard (postsynaptic) form, input-specific. Control case, not support. | prolonged |
| 18 | Glebov ... Burrone 2017; Delvendahl and Muller 2019 | Cell Rep 10.1016/j.celrep.2017.02.064 (28297674); Curr Opin Neurobiol 10.1016/j.conb.2018.10.003 (30384022) | Presynaptic homeostatic mechanisms (active zone clustering) track activity; review of PHP. | Background: presynaptic state is regulated by activity history. | hours to days |

Retrograde messengers (queries 25, 26, 42): found NO and endocannabinoid papers on presynaptic LTP/LTD induction and spread (eg Engert and Bonhoeffer 1997 above; "Cortical NO required for presynaptic LTP" 2024, DOI 10.1098/rstb.2023.0475, title only). None found testing that a retrograde tag from a prior event blocks later presynaptic potentiation. Title-only hits, not opened.

## Verdict
Claim as worded: NOT supported as an absolute. Found, with these ~45 queries, partial and indirect forms of presynaptic history gating:
- Activity-dependent presynaptic silencing/muting that resists a potentiating drug (Crawford 2011; Chang 2010), cell-wide and slow.
- Presynaptic release-dynamics metaplasticity that lowers later LTP after prior homeostatic strengthening (Soares 2017) or in vivo activity (Goussakov 2000).
- Presynaptic sign switching metaplasticity (Pelkey 2008) and Aplysia mechanism switching (Antonov 2010).
- Computational presynaptic budgets (Bouchard 2015).
NOT found with these queries: any paper in which a presynaptic cell's recent plateau/plasticity event for ONE memory specifically reduces potentiation of its OTHER outputs by a later postsynaptic plateau, on a seconds to minutes scale, input-specific. Also Doussau 2010 and Engert 1997 point the opposite way (strong stimulation resets or ignores history). So "not found with these 45 queries" for the exact CA3 anti-tag form; "found" for the general principle at slower time scales and for resource-ceiling variants.
Caveat: read level is abstract only; slower time scales and non-memory triggers differ from our rule.

## What would change in our design
1. Do not cite the anti-tag as established biology; cite it as a hypothesis motivated by (a) presynaptic release-dynamics ceilings (Soares, Goussakov, Weichard), (b) presynaptic silencing (Crawford, Chang), (c) presynaptic competition models (Bouchard). Label it a model assumption.
2. Make it a mild, slow, decaying scalar (not a hard block): time scale hours-days from the evidence, not seconds. A seconds-scale hard block has no support.
3. Better-supported alternative to test in the model: a presynaptic resource budget (cell-level conservation of total output) rather than a recent-plateau flag. This is established in modelling (Bouchard 2015) and has the vesicle superpool as a physical basis (Staras 2010).
4. Tie the gate to presynaptic release state (Pr or primed pool, as an occlusion/ceiling) so it falls out of already-strong synapses, rather than to the cell's plateau event. Keeps with Pelkey: allow sign switching.
5. Next step if the owner wants a firmer verdict: read full texts of rows 1, 2, 5, 6 and run Semantic Scholar plus bioRxiv searches for "mossy fibre LTP re-induction", "presynaptic LTP occlusion", and CA3 BTSP presynaptic-history papers.
