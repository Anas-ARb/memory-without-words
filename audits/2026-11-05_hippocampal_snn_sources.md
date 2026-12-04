# Hippocampal SNN working examples: four sources read (2026-11-05)

Literature only. No simulation, no code edit, no DEVIATIONS/HANDOFF touch, no commit. Question: who made partial-cue
completion work in a spiking hippocampal model, with what settings. Tags: VERIFIED (section/table/figure named),
ABSTRACT-ONLY, DERIVED (our arithmetic), NOT FOUND.

## Searches run

PubMed esearch and Europe PMC search were not used (failing earlier today). No email or credential sent anywhere.

| # | database / route | exact query or call | result |
|---|---|---|---|
| 1 | NCBI E-utilities esummary | db=pubmed id=37916507 | Shrivastava and Chauhan, Comput Methods Biomech Biomed Engin 2024;27(15):2231-2245, DOI 10.1080/10255842.2023.2275544 |
| 2 | NCBI efetch | db=pubmed id=37916507 rettype=abstract | abstract text only |
| 3 | NCBI elink | pubmed to pmc, id=37916507 | no PMC record |
| 4 | Crossref REST | works/10.1080/10255842.2023.2275544 | no licence; link to tandfonline PDF only |
| 5 | OpenAlex REST | works/doi:10.1080/10255842.2023.2275544 | is_oa false, status closed |
| 6 | publisher page | tandfonline.com/doi/full/10.1080/10255842.2023.2275544 | HTTP 403 |
| 7 | PMC page fetch | pmc.ncbi.nlm.nih.gov/articles/PMC4125099/ | a 2-page conference abstract (BMC Neurosci 15 Suppl 1:P166), not a full paper |
| 8 | UWSpace | uwspace.uwaterloo.ca/handle/10012/8970 (found by web search "A Spiking Neural Model of Episodic Memory Encoding and Replay in Hippocampus") | full thesis by the same author, PDF read |
| 9 | web search | "era.ed.ac.uk thesis general hippocampal model episodic memory and spatial memory computational model PhD University of Edinburgh" | Aguiar thesis |
| 10 | Edinburgh Research Archive | era.ed.ac.uk/items/0d455321-2a3c-4d5c-aed9-86cd925e4dd0/full ; PDF bitstream d4b910b6-199d-4eaf-833d-d9ea58a6617c | full thesis PDF read (7,243 lines of text) |
| 11 | NCBI efetch | db=pmc id=PMC8423376 retmode=xml | survey full text (Michmizos/Ascoli group, Cogn Syst Res, DOI 10.1016/j.cogsys.2021.07.008) |
| 12 | NCBI efetch | db=pmc id=PMC9121438 | Hummos 2014 author manuscript |
| 13 | arXiv | arxiv.org/pdf/1704.07526 | Chua and Tan full text |

ERA era.ed.ac.uk/discover and /search URLs returned 404 or an empty shell; the item was found through web search and then read in the archive.

## Comparison table

Cue size = fraction of the memory's cells cued. "n/a" = test not run in that source.

| field | 1 Shrivastava and Chauhan 2024 | 2 Trujillo and Eliasmith 2014 (abstract + Trujillo thesis) | 3 Aguiar 2006 (Edinburgh PhD) | NEW A Chua and Tan 2017 | NEW B Hummos, Franklin, Nair 2014 |
|---|---|---|---|---|---|
| scale E / I | NOT FOUND (paywalled) | NEF populations, no E/I split; 103,400 LIF neurons in thesis Table 4.1 (VERIFIED); abstract says 77,740 | CA3 200 E and 20 I (Fig 6.10 caption, VERIFIED); EC 250, DG 1000 (Table 8.1) | CA3 3,200 E + 800 I; EC 1,024; DG 3,200 (Methods, Table 3, VERIFIED) | CA3 63 pyramidal + 8 BC + 8 OLM; DG 384 GC + 32 BC + 32 HIPP (Methods, VERIFIED); sum 527 matches the survey |
| cells per memory | NOT FOUND | a 64-D vector across populations, no cell assembly | 5% of CA3 = 10 cells (A = 5.0%, Table 8.1; 10 DERIVED) | 100 CA3 E per memory (Methods, VERIFIED) = 3.1% of 3,200 (DERIVED); 80 DG cells | input pattern 10 EC cells (Model tuning, VERIFIED); CA3 cells per memory NOT FOUND |
| partial cue completes? cue size | ABSTRACT-ONLY: "pattern completion efficiency" checked; cue size NOT FOUND | n/a: replay cued by the full context vector; partial cue NOT FOUND | YES: perfect recall with 80% of units (20% removed); 60% cue gives 70 to 90% of the representation; under 40% cue no units; model needs at least about half the units (Sec 8.4 and Sec 7, VERIFIED) | YES, weakly: EC cue 0.75 / 0.5 / 0.25 gives SNR 0.72 / 0.66 / 0.55 for the newest 40 memories; full cue 0.76 (Results "Robustness", VERIFIED). 0.5 = random | YES: probe with 8 of 10 cells (80% cue) gives CA3 output correlation 0.98 with the stored pattern while input correlation is 0.8 (Model tuning, Fig 4A, VERIFIED) |
| pass criterion | NOT FOUND | decoded dot product vs vocabulary | all CA3 cells of the representation fire and no spurious cell; one CA1 classifier cell per memory fires (Sec 8.4, 8.6) | SNR = (signal spikes - noise spikes + |Nenc|) / (2 |Nenc|), best spike count; 0.5 chance, 1 perfect | dot product of unit-length spike-count vectors, 0 to 1 |
| test duration | NOT FOUND | replay 3 s after 2.5 s encoding; remote replay after 20 s (thesis 5.1.2); no days | one volley; recall under 100 ms, whole chain under 50 ms; capacity run of about 100 memories; no consolidation | 500 ms per memory (250 ms stimulus), up to 200 memories; same SNR after a 20,000 ms gap; no consolidation | 5 encoding trials of 500 ms, then a retrieval trial; seconds; no consolidation |
| rhythm | NOT FOUND | theta-like clock oscillator, imposed through inhibition (thesis 5.4) | EC volleys every 80 to 100 ms (10 to 12 Hz theta) IMPOSED; recall takes 2 to 3 recurrent cycles (Sec 6.6) | none; Poisson drive only | none; ACh level switches encode (2) vs retrieve (0) |
| homeostasis | NOT FOUND | none (Oja encoder learning) | none as such: feedback inhibition holds CA3 at A = 5%; soft-bound LTP, H = 5% (Table 8.5) | "unified" rule has heterosynaptic and transmitter-induced terms; inhibitory STDP (Vogels); STP | none; short-term depression at CA3 recurrents plus OLM inhibition stop runaway |
| connections | NOT FOUND | NEF decoders | CA3 recurrent 80 inputs per cell, 4 active (Table 8.4); about 40% of 200 (DERIVED); mossy 16 per cell; at least 6 to 7 active recurrent inputs fire a cell; LTP max 5.5 nS recurrent, 7.5 nS perforant, LTD 0.5 nS (Table 8.5) | CA3 E to E, E to I, I to E, I to I all p = 0.1875; EC to CA3 out-degree 480; EC to DG in-degree 2, DG to CA3 in-degree 3, 0.4 nS; synapse 0.1 nS exc, 0.44 nS inh (Table 3) | CA3 recurrent p = 0.3; principal to BC p = 0.15; DG to CA3 BC peak p = 0.2; each granule cell reaches at most 2 pyramids (Methods) |
| learning rule, repeats | STDP encode plus forgetting (abstract) | Oja encoders + Hebbian context link | pair-STDP style potentiation, 40 ms window, soft bounds; repeated EC exposures (3 exposures to start CA3 recruitment) | pair, triplet, "unified" STDP; learning rates 0, 0.001, 0.01, 0.1; best FF 0.1, REC 0.01; one 250 ms presentation | LTP threshold rule; 5 trials |
| ablations | pattern separation vs SMRITI (abstract) | sequence length 3 to 8 | mossy fibres removed: recall unchanged; partial vs corrupted cue; capacity ~97 | remove neurogenesis (SNR 0.5); remove 4 noise sources (SNR 0.99); FF only vs FF+REC | BC vs OLM vs STD |

## Note per source

### 1. Shrivastava R, Chauhan PS 2023/2024 (PMID 37916507)
DOI 10.1080/10255842.2023.2275544. Closed access (Crossref, OpenAlex, publisher 403, no PMC). Only the abstract is
readable: DG pattern separation, CA3 STDP association with encoding-based forgetting, CA1 decoder, compared with the
SMRITI model. Everything quantitative is NOT FOUND. Cannot be used as a settings source; do not cite numbers from it.

### 2. Trujillo and Eliasmith 2014 (PMC4125099) and Trujillo thesis 2014
PMC4125099 is a 2-page CNS*2014 abstract (BMC Neurosci 15 Suppl 1:P166, DOI 10.1186/1471-2202-15-S1-P166): 77,740 LIF
neurons, CA3/CA1/EC parts, 64-D HRR vectors, 5 random vectors over 2.5 s, Hebbian rule, cued by the first vector after 1 s.
The matching full text is Trujillo's thesis (UWSpace handle 10012/8970, 2014). It is a Neural Engineering Framework
vector model: it stores sequences in an integrator and replays them. It has no cell-assembly attractor and no partial-cue
test. Weak match to our problem; useful only as a "replay from context cue" example.

### 3. Aguiar PC 2006, Edinburgh thesis
"A general hippocampal computational model combining episodic and spatial memory in a spiking model", supervisor David
Willshaw, School of Informatics, handle 1842/1151 (http://hdl.handle.net/1842/1151; item page era.ed.ac.uk/items/0d455321-2a3c-4d5c-aed9-86cd925e4dd0). ERA dates it June 2006; the
core.ac.uk copy says 2005. Strongest working example found: it states the mechanism that makes completion work.
CA3 recurrent peak conductance is capped so that at least 6 active recurrent inputs (7 with soft bounds) are needed to
fire a cell, and a memory cell receives about 6 active recurrent inputs when the whole pattern is on; hence "a partial
cue must contain at least half of the neuron units" (end of Sec 7). Feedback interneurons hold CA3 at the preset activity
(5%), and EC volleys come at 10 Hz. Tested with 20% error cue perfect, 40% error cue 70 to 90%, 60% error nothing.
Capacity about 97 to 100 representations of 10 cells in 200 (corroborated by a binomial estimate). Caveat: tiny network (200
cells), 5% activity, recurrent in-degree 80 of 200, i.e. 40% connectivity, not our 8,000 cells. The principle (recurrent in-degree
from the memory x weight just above threshold, interneurons fixing activity) transfers; the numbers do not.

### NEW A. Chua Y, Tan C 2017, arXiv 1704.07526 (AAAI SSS-17 version also exists)
Open full text. 3,200 E + 800 I CA3 with plastic EC to CA3 and CA3 to CA3 synapses, NEST. Completion is weak:
quarter cue SNR 0.55 (chance 0.5), half 0.66, three quarters 0.72; only recent memories; recurrent plasticity helps at
32-cell EC cues in a noise-free network ("pattern completion") but amplifies noise at larger cues. Their 100-cell memories
in 3,200 E (3.1%) with p = 0.1875 recurrent connectivity is the closest match to our 8,000 E / 3 to 5% setting, and it also
fails to complete from small cues. Useful as a second counter-example, not as a recipe.

### NEW B. Hummos A, Franklin CC, Nair SS 2014, Hippocampus 24:1430 (PMC9121438, DOI 10.1002/hipo.22324)
Open author manuscript. 527 Izhikevich neurons. Completion shown by probe overlap 9 down to 0 of 10; at 8 of 10 the CA3
correlation is 0.98 versus input 0.8. The curve beyond 80% overlap is in Fig 4A (not extracted). Completion depends on
low ACh (weak mossy fibre drive, strong recurrent). The main finding is stability: short-term depression and OLM
inhibition, not basket cells, keep recurrent excitation from running away. Scale far below ours; the stabiliser result is relevant.

## Survey map: PMC8423376

Cited: Michmizos group survey, "Spiking neural networks and hippocampal function: a web-accessible survey of simulations,
modeling methods, and underlying theories", Cogn Syst Res 70:80 (2021), DOI 10.1016/j.cogsys.2021.07.008, NIHMS1733560.
The text describes only a few models by name; most of its ~100 models sit in the online Cognome table (hippocampome.org/cognome),
which I did not open. Models in the text that do pattern completion, partial cue or attractor recall (mentioned in
the "Pattern Separation and Completion" and memory sections):

| model | ref | what the survey says | covered already? | status |
|---|---|---|---|---|
| Chua and Tan 2017 | arXiv 1704.07526 | 8,000+ neuron EC-DG-CA3 with 3 plasticity classes; retrieval | NEW | read above |
| Hummos et al. 2014 | Hippocampus 24:1430, PMC9121438 | 527 neurons, completion and separation, ACh | NEW | read above |
| Hunt et al. 2018 | Nat Neurosci 21:985, DOI 10.1038/s41593-018-0172-7 | athorny CA3 cells, sharp-wave sync, transient attractor states | NEW | not read |
| Renno-Costa, Lisman, Verschure 2014 | PLoS Comput Biol 10:e1003641, PMC4031055 | attractor signature in CA3 (incomplete input) | NEW | not read |
| Cerasti and Treves 2010 | PLoS Comput Biol 6:e1000759, PMC2861628 | CA3 representations established by DG (auto-associative CA3) | NEW (rate-type, likely) | not read |
| Pilly, Howard, Bhattacharyya 2018 | Front Hum Neurosci 12:442, PMC6237880 | contextual modulation of associations; CA3 auto-association | NEW | not read |
| Rolls and Mills 2019 | Cell Rep 28:1649, DOI 10.1016/j.celrep.2019.07.042 | integrate-and-fire attractor network, time cells, replay | NEW | not read |
| Cutsuridis, Cobb, Graham 2010 | Hippocampus 20:423, DOI 10.1002/hipo.20661 | CA1 microcircuit, theta encode/retrieve sub-cycles, recall from partial input | NEW | not read |
| Hasselmo, Bodelon, Wyble 2002 | Neural Comput 14:793 | theta separates encode and retrieve | NEW (rate/graded) | not read |
| Samsonovich and Ascoli 2005 | Learn Mem 12:193 | retrieval by pathfinding, not spiking attractor | NEW (low relevance) | not read |
| Jahnke 2015; Kopsick 2024; Zenke 2015; Amit and Brunel 1997; Mongillo 2008; Litwin-Kumar and Doiron 2014; Ecker 2022; de Almeida 2007 | | cited or implied | COVERED elsewhere | skip |

The survey text itself gives no cue sizes or settings for any of these. Top two new picks that had open full text: Chua and
Tan, Hummos et al. Next in line by relevance: Renno-Costa 2014 and Cutsuridis 2010 (both PMC or open-access candidates).

## Take-away for our CA3 (8,000 E + 1,000 I, 3 to 5% assemblies)

Two sources are the same size class as us in cells per memory (Chua and Tan: 100 of 3,200; Aguiar: 10 of 200) and they agree on the
operating point: completion only works if a cued subset already gives each uncued member at least the firing threshold in
recurrent drive, and failure shows near a cue of 40 to 50% (Aguiar) or immediately (Chua and Tan). Nothing found completes from below
about 40% of the memory in a spiking E/I network. No source tests days of delay or consolidation.
