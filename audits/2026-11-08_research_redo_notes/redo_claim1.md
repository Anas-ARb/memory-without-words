# Re-test of claim 1 (2026-11-08)

Claim: no published local synaptic rule selects which of several CO-ACTIVE inputs a dendritic plateau / BTSP event potentiates, so same-memory inputs are kept and other co-active memories' inputs are not, with a reported precision or false-input rate.

Tools: OpenAlex (no mailto), Europe PMC REST, NCBI efetch (PMC full text XML), Semantic Scholar graph (rate limited, 2 of 3 citation calls worked). Generic client name only. No email sent anywhere.
Read level key: FT = full text fetched and keyword-scanned (not read cover to cover); AB = abstract/metadata only; META = bibliographic record only, content from memory (NOT VERIFIED).

## Queries tried (OpenAlex relevance search unless stated), 53 total
1 input selection among co-active synapses dendritic plateau potentiation
2 BTSP synaptic weight update which inputs potentiated place field model
3 clustered plasticity dendritic branch co-active inputs different memories separated
4 synaptic tagging and capture competition heterosynaptic which synapses retain memory model
5 CA3 recurrent synapses behavioral timescale plasticity pattern completion spiking model
6 dendritic branch assigns memory engram allocation model clustered synapses
7 plateau potential plasticity input specificity pre-synaptic eligibility trace cue memory interference
8 Kastellakis Poirazi synaptic clustering memory allocation dendritic
9 Fonkeu competition for plasticity proteins synaptic tagging model
10 Kleindienst activity-dependent clustering of functional synaptic inputs
11 Govindarajan clustered plasticity hypothesis
12 Frank 2018 clustered synaptic plasticity hippocampal dendrite
13 Losonczy branch-specific plasticity dendritic spikes hippocampal CA1
14 Cichon Gan branch-specific dendritic Ca2+ spikes cortical memory
15 Bittner behavioral time scale synaptic plasticity place field
16 Wu Maass BTSP recurrent hippocampal CA3 model
17 Mishra Guzman CA3 recurrent plasticity pattern completion
18 Rashid competition engram allocation CREB
19 Tome neuronal memory allocation dendrites 2024
20 Yiu 2014 neurons recruited to memory trace relative excitability
21 eligibility trace three-factor learning rule Gerstner
22 Sehgal co-allocation overlapping dendritic branches retrosplenial
23 Legenstein Maass branch-specific plasticity self-organization
24 Moldwin Segev gradient clusteron
25 Bhalla input sequence discrimination reaction-diffusion dendrites
26 Kastellakis Silva Poirazi linking memories across time
27 Kastellakis synaptic clustering PRP model memory allocation 2016
28 Milstein bidirectional synaptic plasticity rapidly modifies hippocampal representations
29 Cone Shouval learning precise spatiotemporal sequences biophysical rules
30 Magee Grienberger synaptic plasticity forms and functions
31 BTSP overlapping memories interference recurrent network plateau multiple patterns
32 distinguishing correlated from uncorrelated inputs dendritic plateau local synaptic rule coincidence
33 synaptic tagging only co-active inputs sharing memory PRP neighbor spines cooperation competition
34 heterosynaptic plasticity normalizes weights dendritic branch input competition local
35 pattern completion CA3 interference overlapping memories cross-talk recurrent weights learned simultaneously
36 Competition between engrams influences fear memory formation and recall
37 Dynamic and selective engrams emerge with memory consolidation
38 Guzman Schlogl Jonas CA3 recurrent network pattern completion
39 Mishra Kumar Rolls CA3 associative memory STDP spiking
40 Rolls CA3 autoassociation overlapping patterns interference capacity spiking
41 Hopfield cross-talk co-active stored patterns presented simultaneously superposition
42 spine-specific plasticity eligibility trace NMDA calcium input specificity BTSP plateau selects inputs
43 Fan Gonzalez Losonczy all-optical BTSP input-specific potentiation
44 branch strength potentiation Makara Losonczy Magee
45 inhibition gates plateau potentials input selectivity memory-specific dendritic inhibition
46 presynaptic identity tag memory label recurrent synapse plasticity gating binding
47 memory-specific neuromodulatory/inhibitory gating to separate two simultaneously encoded memories
48 Onasch assembly dendritic gating plasticity disinhibition overlapping assemblies
49 Linking memories across time via neuronal and dendritic overlaps (title, Europe PMC)
50 Maass rapid feature binding branch strength potentiation STDP
51 Li Wu Maass BTSP reversible potentiation depotentiation overlapping patterns
52 Semantic Scholar citations of Wu and Maass 2025 (39 papers, title-filtered) and of Milstein 2021 (145, title-filtered); Bittner 2017 call hit rate limit (NOT done)
53 Europe PMC title lookups for 14 key papers (Cichon, Losonczy, Makara, Fonkeu, Kleindienst, Magee 2020, Li 2024, Cone 2021, Guzman 2016, Mishra 2016, Yiu 2014, Kastellakis 2019, Sajikumar/Frey, Frey and Morris). Several did not resolve by title (Cichon 2015, Losonczy 2008, Makara 2009, Fonkeu 2019, Magee and Grienberger 2020, Mishra 2016, Yiu 2014, Frey and Morris 1997).
Not done: OpenAlex cited_by for Bittner 2017, Cichon 2015, Govindarajan 2011 (only partial, via Semantic Scholar for Wu/Maass and Milstein); Rolls CA3 book chapters; bioRxiv listing search.

## Findings table

| Paper | Year, venue, ID | Read | What it shows for the claim |
|---|---|---|---|
| Wu, Maass: simple BTSP model, content addressable memory | 2025 Nat Commun, 10.1038/s41467-024-55563-6, PMID 39747916 | FT scan | Plateau (random, per cell) writes the active input pattern with binary weights. Items presented ONE at a time; overlapping memory items stored and recalled with theory + sims. Selection of inputs is by timing window only. No two simultaneous co-active memories, no false-input rate for mixed cues. |
| Li, Cox, Cone, Shouval(?): recurrent net with BTSP | 2023 PLoS Comput Biol, 10.1371/journal.pcbi.1011139, PMID 37624848 | FT scan | Interference between plasticity events of different environments is the capacity limit; reduced by sparse coding. No input-selection rule. Author list NOT VERIFIED beyond first author Pan Ye Li. |
| Cone, Clopath? gBTSP, credit assignment | 2025 bioRxiv, 10.1101/2025.06.12.659336 | AB | Generalized BTSP, competitive learning in feedforward, attractor memory in recurrent. No co-active memory selection reported in abstract. Authors NOT VERIFIED (first author Ian Cone). |
| Yu et al: BTSP binding of distributed representations | 2025 bioRxiv, 10.1101/2025.05.15.654220 | AB | Binding of tokens, flexible retrieval. Not input selection. |
| Guanchun Li: plateau-gated one-shot plasticity, continual recognition memory | 2026 bioRxiv, 10.64898/2026.09.04.749460 | AB | Instructive pathway biases which components of correlated patterns are rewritten; interference with old memories analysed. Closest BTSP-theory paper on selectivity, but about which cells/plateaus, not which co-active inputs of one cell. Needs full text. |
| Kurth: spike-history gating of plateaus | 2026 bioRxiv, 10.64898/2026.09.15.751647 | AB | Gate decides WHEN a cell gets a plateau, not WHICH inputs. |
| Onasch et al: assembly computations through contextual dendritic gating of plasticity | 2026 Neuron, 10.1016/j.neuron.2026.07.028, PMID 42628522 | AB only (paywalled) | STRONGEST LEAD. Model where dendritic branches plus inhibitory populations gate plasticity per dendrite; context-dependent disinhibition lets the same neurons join several overlapping assemblies "without overwriting". This is a mechanism that separates memories at the plasticity step, using a context signal on branches (a non-local gate, not a pure local rule). No precision number seen in abstract. MUST read full text/preprint. |
| Baronig, Ferrand, Sabathiel, Legenstein: context association in apical dendrites | 2024 Front Neurosci, 10.3389/fnins.2023.1276706, PMID 38357522 | FT scan | Rule derived from a loss with 3 goals: associate context with basal activity, CLUSTER co-active apical synapses on a branch, SEGREGATE apical activity from different contexts. Patterns with up to 40% pairwise overlap; branches "tuned" to a pattern. Closest published local-rule for separating contexts onto branches. Not CA3, not BTSP, not a simultaneous two-memory test; numbers in paper not extracted (NOT VERIFIED for any accuracy figure). Author list from memory. |
| Kastellakis, Silva, Poirazi: linking memories across time | 2016 Cell Rep, 10.1016/j.celrep.2016.10.015, PMID 27806290 | FT scan | Model with branch-local PRP synthesis/capture (STC) and clustered synapses. Result is LINKING: memories close in time share clusters on common branches. It is the opposite goal (merge), but gives the mechanism that makes branch co-allocation depend on timing: a second memory outside the PRP window is not captured. No precision number. |
| Sehgal et al: compartmentalized dendritic plasticity in RSC | 2025 Nat Neurosci, 10.1038/s41593-025-01876-8, PMID 39962274 | FT scan | Experiment: two memories close in time use the SAME branches (linked); independent memories (days apart) use different ones. Evidence that branch identity tracks time-of-encoding, so two memories in the same visit would be expected to share branches. Supports the problem, not a solution. |
| Kastellakis, Tasciotti, Pandi, Poirazi: The dendritic engram | 2023 Front Behav Neurosci, 10.3389/fnbeh.2023.1212139, PMID 37576932 | META | Review of the above; not read. |
| Kastellakis, Poirazi: Synaptic clustering and memory formation | 2019 Front Mol Neurosci, 10.3389/fnmol.2019.00300, PMID 31866824 | META (full text fetch failed) | Review; no rule for same-memory selection recalled. NOT VERIFIED. |
| Magó et al: fine-scale input pattern, CA1 thin dendrites | 2020 J Neurosci, 10.1523/jneurosci.2071-19.2020, PMID 32047054 | AB | Dendritic-spike-evoking inputs strengthen nearby NON-synchronous synapses by local heterosynaptic crosstalk (NMDAR, MEK/ERK). Direct evidence that a local event also potentiates non-co-active neighbours. Bears against a purely activity-matched rule; it widens, not narrows, the set. |
| Weber et al: spine cooperativity | 2016 Nat Commun, 10.1038/ncomms11380, PMID 27098773 | AB-level | Location-dependent cooperativity rules; spatial, not memory identity. |
| Govindarajan et al: branch as unit for PS-dependent LTP | 2011 Neuron, 10.1016/j.neuron.2010.12.008, PMID 21220104 | AB | Facilitation falls with time, distance, and being on a different branch; spines on the same branch COMPETE for L-LTP if stimulated too closely in time. The only abstract-level evidence of competition among near-simultaneous inputs; no memory-identity selection, no precision number. |
| Tasciotti et al: clustered inputs, place fields | 2026 Cell Rep, 10.1016/j.celrep.2026.117793, PMID 42560818 | AB | Clustered inputs give better, stable place fields with about 13% fewer active synapses. Structural clustering, not a selection rule. |
| Kirchner, Gjorgjieva: emergence of local and global synaptic organization | 2021 Nat Commun, 10.1038/s41467-021-23557-3, PMID 34183661 | AB-level | Model with local heterosynaptic plasticity that produces clustering of co-active inputs; reasoning from memory, NOT VERIFIED beyond title. |
| Legenstein, Maass: branch-specific plasticity | 2011 J Neurosci, 10.1523/jneurosci.5684-10.2011 | META | Branch-strength potentiation: branches that got a spike get all their co-active inputs strengthened; early model of branch-level selection of feature-sets. NOT VERIFIED beyond title. |
| Bono, Clopath: somatic and dendritic spike mediated plasticity | 2017 Nat Commun, 10.1038/s41467-017-00740-z, PMID 28951585 | META | Rule for dendritic-spike driven plasticity; no memory-identity selection recalled. NOT VERIFIED. |
| Kopsick et al: CA3 spiking model | 2024 J Comput Neurosci, 10.1007/s10827-024-00881-3, PMID 39285088 | FT scan | STDP, assemblies stored, pattern interference when assemblies small, robustness to partial overlap of assemblies via shared cells. Assemblies trained one at a time. No co-active mixture rule. |
| Guzman et al: synaptic mechanisms of CA3 pattern completion | 2016 Science, 10.1126/science.aaf1836, PMID 27609885 | AB | Connectivity facts (sparse, single contact, disynaptic motifs); no plasticity rule. |
| Rashid et al: competition between engrams | 2016 Science, 10.1126/science.aaf0594 | META | Neuron-level allocation competition (CREB / excitability) and overlap; not synapse-level. NOT VERIFIED. |
| Tomé et al: dynamic and selective engrams | 2024 Nat Neurosci, 10.1038/s41593-023-01551-w | META | Not read; cell-level engram dynamics. |
| Jeong et al: plasticity-dependent competition rule | 2021 Nat Commun, 10.1038/s41467-021-24269-4, PMID 34168140 | FT scan | Competition in amygdala: LTP at one set of afferents recruits cells; heterosynaptic depression in inactive neighbours cited as possible mechanism. Cell-level selection. |
| Gerstner et al 2018 (10.3389/fncir.2018.00053); Fremaux, Gerstner 2016 (10.3389/fncir.2015.00085) | Front Neural Circuits | META | Three-factor rules: eligibility traces on all recently active synapses, gated by a global third factor. Gives no per-memory selection unless the third factor is memory-specific. NOT VERIFIED beyond title. |
| Milstein et al: bidirectional synaptic plasticity | 2021 eLife, 10.7554/elife.73046 | META | Rule depends on the current weight (potentiate weak, depress strong), measured in CA1 inputs. A weight-dependent filter, not memory-identity. NOT VERIFIED beyond what I recall. |
| Fan et al 2023 Cell 10.1016/j.cell.2022.12.035; Bittner 2017 Science 10.1126/science.aan3846; Cone and Shouval 2021 eLife 10.7554/elife.63751 | | META | Fan: all-optical evidence that plateau potentiates inputs active in the seconds-long window, i.e. NOT selected by identity (recall, NOT VERIFIED). Bittner: window is asymmetric, seconds. |
| Not resolved by title lookup | Cichon and Gan 2015 Nature; Losonczy 2008 Nature; Makara 2009 Nat Neurosci; Fonkeu 2019 Neuron; Kleindienst 2011 Neuron; Frey and Morris 1997; Yiu 2014 Neuron; Mishra 2016 | not fetched | Not read. From memory: Cichon and Gan reported that learning different tasks drives separate branch Ca spikes, so tasks land on different branches. NOT VERIFIED here. |

## Verdict
Found, partially: no paper in these 53 queries gives a LOCAL postsynaptic rule that, inside one plateau, keeps same-memory inputs and rejects co-active inputs of another memory, nor a reported false-input rate for it. Not found with these 53 queries (the claim in its exact form stays unconfirmed as published, but is not proven absent).

What was found that bears on it:
1. Mechanisms that separate memories by BRANCH, using something other than the input's own activity: Onasch 2026 (branch-level context disinhibition gating plasticity; AB only), Baronig 2024 (rule that clusters co-active synapses and segregates different contexts, tested with up to 40% pattern overlap).
2. Mechanisms that merge: Kastellakis 2016, Sehgal 2025 (same branch for memories close in time). These predict our problem: same visit, same branch, both memories captured.
3. Evidence that the local event over-selects: Magó 2020 (nearby non-synchronous synapses also potentiated).
4. BTSP network models (Wu and Maass 2025, Li 2023) test overlapping memories only presented one at a time; their cue is a single item, so the co-active mixture case is untested there.
5. Weak competition evidence: Govindarajan 2011 (spines on a branch compete if stimulated close in time).

## What this changes in our design
- Do not assume a local rule exists. A plateau with a pure timing window (Wu and Maass, Li) will write every co-active recurrent input; expect false inputs from the second memory in the same visit.
- Candidate separators, each non-local or with an extra variable, to test: (a) a memory-specific gate per branch (Onasch style: inhibition or disinhibition set by which memory's context is active), (b) branch assignment by encoding order or time (Kastellakis/Sehgal predict the opposite, merging), (c) weight- or capture-dependent competition among co-active spines on a branch (Govindarajan, Fonkeu-type STC models), (d) a cue-conditional mask: potentiate only inputs whose firing is also correlated with the cell's own prior drive (needs a second signal).
- Next reading, in order: Onasch 2026 full text or preprint; Baronig 2024 methods and numbers; Guanchun Li 2026 preprint; Kastellakis 2023 review; Cichon and Gan 2015; Fonkeu 2019. Then citation graph (OpenAlex cited_by) of Baronig 2024 and Kastellakis 2016.
