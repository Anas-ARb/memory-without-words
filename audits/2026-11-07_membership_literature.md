# Carrying memory membership across visits: published models and the excitability window (2026-11-07)

Literature only. No code changed, no run started, no design and no recommendation. Facts F1696 onward added to facts/facts.csv (used-in = this file). Tags: VERIFIED (read in full text, place given), ABSTRACT-ONLY, FIGURE-READ, DERIVED (arithmetic shown), NOT FOUND. No email or personal detail was sent to any service (generic client name `lit-search-client/1.0`, no mailto, no Unpaywall, no .env or secrets file opened). Read first: facts/facts.csv, audits/2026-11-07_presynaptic_selection_literature.md and its check, tiny_models_check, mg12_result, g2_split_and_burst_design, a0/mg.py, a0/q6b.py. Full texts are in the scratch folder only, not in facts/papers.

## 1. Count meeting the bar

Bar (owner's working-examples rule): the paper states a rule that carries membership across learning episodes, or limits plasticity to a memory's own cells, AND tests the effect on other memories (overlap, interference, linking, false recall) with the rule on against off.

**Three papers meet the bar as read: Kastellakis, Silva and Poirazi 2016, Sehgal et al. 2025 (Fig 7) and Delamare, Tome and Clopath 2024 (J Neurosci). A fourth, O'Donnell and Sejnowski 2014, is borderline.** Two of the three are spiking (Kastellakis, Sehgal), one is a rate model (Delamare).

**None of them is what the question asks for.** In all three the carried tag is excitability (or excitability plus protein capture) of the POSTSYNAPTIC cell, and its effect is to RAISE the sharing of cells between memories that are close in time (overlap and linking), not to exclude other memories' cells. None gates which PRESYNAPTIC cells a plateau or burst may strengthen. In Kastellakis the plastic synapses are stimulus-to-excitatory synapses only; in Sehgal the Methods describe only the memory-input synapses as plastic and no recurrent plasticity; in Delamare the recurrent rule is plain Hebbian with no presynaptic label.

**Count of spiking recurrent models that gate presynaptic cells by membership and test it against other memories: 0 found** (F1719, NOT FOUND; a search cannot prove absence; 91 searches with results, 10 failed calls, section 7).

| # | Paper | Meets the bar because | Where it falls short for our question |
|---|---|---|---|
| 1 | Kastellakis, Silva, Poirazi 2016 (F1696, F1697) | enhanced vs static excitability compared; overlap and interaction window measured for 2 strong memories and for a weak-strong pair | postsynaptic excitability and PRP capture; recurrent synapses not plastic; raises overlap |
| 2 | Sehgal et al. 2025, Fig 7 (F1713) | spiking network; dendritic excitability and cluster bias removed; linking lost (F(2,36) = 61.9, p < 0.0001) | the lesion removes dendritic mechanisms, somatic excitability was kept; plastic synapses described are the memory inputs; raises overlap |
| 3 | Delamare, Tome, Clopath 2024 JN (F1698, F1699) | excitability decay tau 24 h; overlap 6 h vs 24 h; mechanism traced to old-memory cells being re-activated and then wired by Hebbian plasticity | rate model, N 60; the baseline-excitability scenario (Fig 7c) not read; raises overlap |
| 4 (borderline) | O'Donnell and Sejnowski 2014 (F1702) | consolidation limited to postsynaptic cells that made PRPs; effect on a second pattern computed against pre and post overlap | binary feed-forward, not spiking, no explicit rule-off run read |

## 2. Comparison table

"Shared cells" says whether stored memories had cells in common. "Tested" is lesion (rule removed), comparison (another condition), or present (mechanism there, effect not isolated). Values from figures are marked "not read".

| Model | Spiking | Size | Mechanism | Window and size of the excitability or tag change | Shared cells | Tested and measured | What carries membership |
|---|---|---|---|---|---|---|---|
| **Ours** (a0/q6b.py, a0/mg.py; audits mg12_result, g2_split, fo_origin) | yes | 8,000 E, 1,000 I | plateau in the postsynaptic cell raises inputs whose presynaptic ET peak is 0.25 or more in the near window; member gate (diagnostic) adds a stored label | ET and PT tau 0.67 s, plateau 300 ms, near window 2 s, far 2 to 4 s; no excitability change carried across visits | yes: bridge cells 53.4% of strong inputs onto false cells (fo_origin) | ungated: 82.0% of strong inputs onto false cells made in other visits against 14.6% for true cells (seed 115); member gate, cap 12, drive x 0.75, seeds 115 to 118: recruited 0.537, strict precision 0.832, adjusted precision 0.980, G2 passes in 5 of 8 memories; burst threshold on paper: members kept 74% and non-members 24% at T 1.0, 57 to 58% and 8% at T 1.5 (cap 8); AUC 0.828 and 0.835 | a stored label (mg.py), no synaptic mechanism known |
| Kastellakis, Silva, Poirazi 2016 Cell Rep (F1696, F1697) | yes (somatic adaptive integrate-and-fire, dendritic subunits) | 400 E, 100 I | calcium-based tags, PRPs somatic or local, excitability = less spike adaptation, synaptic scaling | excitability window does not extend beyond 12 h; ISIs of at least 1 h; 36 h consolidation | the two memories can share cells (overlap is the output) | enhanced vs static excitability: interaction for ISIs 1 to 5 h vs 1 to 2 h; coding population +20% to 60% at 1 h vs 24 h; neuronal overlap above baseline at 5 to 10 h only with enhanced excitability; weak-strong rescue window -5 to +2 h vs -2 to +2 h (F1506); overlap percentages not read | postsynaptic excitability and PRPs; plastic synapses are stimulus-to-E only |
| Sehgal et al. 2025 Nat Neurosci, Fig 7 (F1713, F1508) | yes | adapted from Kastellakis; size NOT READ | as Kastellakis plus branch excitability X_dend and cluster bias p_LTP = 0.29 + X_dend Ns/2 | a_exc +10% when X_dend > 0; beta_adapt +28% when X_soma > 0.1; 5 h, 2 d, 7 d | yes (overlap is the output) | lesion of dendritic mechanisms: overlap at 5 h reduced, co-recall at 5 h, 2 d, 7 d equal (F(2,36) = 61.9); separate dendrites: neuronal overlap at 5 h falls to the 2 d and 7 d level; 10 trials | branch and soma excitability plus tag bias |
| Delamare, Tome, Clopath 2024 J Neurosci (F1698, F1699) | no (rate) | N 60, 30 inputs | Hebbian dW ~ (1 + US) tanh(r_i (r_j - r_j0)); per-neuron threshold shift eps | eps_0 half-normal SD 0.5; jump to E 3.5 when rate reaches 6 Hz; decay tau 24 h (CA1 set: E 4, tau 12 h) | yes by design (overlap measured) | 6 h vs 24 h delay: overlap high vs low (Fig 2, 6b); fear transfers to the 5 h context and not the 7 d one; shorter tau, higher I0 lower the overlap; values not read | postsynaptic threshold shift; first-memory cells are re-activated and then wired |
| Delamare, Zaki, Cai, Clopath 2024 eLife (F1700) | no (rate) | reviewers say 50; Methods N not read | Hebbian with decay, eps_i(t) | a different pool is excitable at each stimulation | one memory only | drift of the ensemble and a read-out neuron that tracks it | excitability |
| Auth, Nachstedt, Tetzlaff 2020 (F1701) | no (rate) | 900 memory-area, 36 input | Hebbian plus synaptic scaling, feed-forward and recurrent | none carried; ~10% of the network given shifted excitability to match Yiu 2014 | no (heterosynaptic depression keeps assemblies separate); a fifth assembly starts to interfere (supplement, not read) | recruitment of the manipulated group vs Yiu 2014 (figure); no on/off test on other memories | none; separation by competition among synapses |
| O'Donnell and Sejnowski 2014 Neuron (F1702) | no (binary) | 1000 pre, 1000 post (sleep model) | STC with PRPs from the strong event; dendritic correlation | tag-and-protein timing, no excitability change | yes (pre and post overlap are the variables) | weak-pattern consolidation vs pre and post overlap, analytic and simulated; presynaptic overlap lowers PRP sharing and raises overwriting | the postsynaptic cell that made PRPs |
| Luboeinski and Tetzlaff 2022 (F1648) | yes | 2,500 E, 625 I; assembly 600 | calcium-based early phase, tag, protein capture | tag lifetime sets the capture window (hours) | yes, 10% | LTD off removes the order effect; 8 h consolidation removes much of it; values figure-only | synapse tag plus cell protein; the tested lesion was LTD, not the tag |
| Fuchsberger et al. 2022 eLife (F1703, F1704) | yes (integrate-and-fire toy) | 10 outputs x 10 inputs | pre-post eligibility trace, converted by dopamine and a postsynaptic burst | tau_e 10 min; burst trace tau 5 ms, threshold 1.1 | no | burst rule vs standard reinforcement rule: all primed synapses potentiate under the standard rule, only those onto burst neurons under the burst rule | the synapse's own trace, plus which post cell bursts |
| Tully, Hennig, Lansner 2014 (F1714) | yes | not a memory-overlap test | BCPNN weight log(P_ij / (P_i P_j)); bias log P_j as intrinsic term | trace time constants not read here | n/a | no overlapping-memory test found in the text | running averages of each cell's activity (P_i, P_j) |
| Kim, Pare, Nair 2013 (F1712, abstract only) | biophysical LA model, neuron type NOT READ | NOT READ | excitable cells plus competitive synaptic interactions through interneurons | NOT READ | NOT READ | number of plastic cells stays constant when the share of excitable cells changes | excitability plus interneuron competition |
| Abstract-only 2023 to 2026: Satchell (F1715), Wagle and Clopath (F1716), dendritic gating Neuron 2026 (F1717) | NOT READ | NOT READ | excitability and engram neurons in a state-dependent network; excitability-dependent allocation across two regions; dendritic disinhibition gates plasticity "without overwriting stored representations" | NOT READ | NOT READ | claims in the abstracts only | see abstracts |

## 3. Per mechanism: who uses it, evidence, strength

Strength key: A = rule on against off, measured on other memories; B = comparison or sweep of another variable; C = present, effect on other memories not tested; D = none found. "Direction" says whether the effect on sharing of cells between memories is up or down.

### 3.1 Excitability window after learning (CREB-type, lower AHP)
- **Used by:** Kastellakis 2016, Sehgal 2025, Delamare 2024 (two papers), Kim 2013, Wagle and Clopath 2026 (abstract), Satchell 2023 (abstract); Auth 2020 uses an excitability shift only to match Yiu 2014.
- **Evidence:** in Kastellakis the interaction window is 1 to 5 h with enhanced excitability and 1 to 2 h with static (F1697); in Delamare overlap is high at 6 h and low at 24 h, and the mechanism the authors give is that first-memory cells are re-activated while the second context is presented and then wired by Hebbian plasticity (F1699); in Sehgal 2025 the removal of dendritic mechanisms abolishes co-recall linking (F1713).
- **Direction:** up in all (more sharing between memories close in time). **Strength:** A in Kastellakis and Sehgal (spiking), A-by-delay in Delamare (rate). The tag sits on the postsynaptic cell.

### 3.2 Competition by inhibition among cells
- **Used by:** Delamare 2024 (Fig 5: lowering global inhibition restores second-memory formation), Kim 2013 (abstract), Rashid 2016 (experiment, F1706).
- **Evidence:** the winners of the first allocation suppress the others for hours (Rashid), relieved by silencing PV cells; the model reproduces it with global inhibition in a rate network (Delamare).
- **Direction:** down for the non-winners. **Strength:** B (model), A (experiment, with a manipulation).

### 3.3 Tagging and capture
- **Used by:** Kastellakis 2016, Sehgal 2025 (dendritic branch tag bias), O'Donnell and Sejnowski 2014 (neuron-level PRP), Luboeinski and Tetzlaff 2022 (F1648, spiking recurrent, 10% overlap).
- **Evidence:** O'Donnell and Sejnowski split the synapses of a weak pattern by pre and post membership in the strong pattern and show that only synapses onto cells that made PRPs are kept (F1702); Luboeinski's tested lesion was LTD, not the tag threshold. Luboeinski and Tetzlaff 2021 simulate one assembly and list interference as future work (F1718).
- **Direction:** both (capture raises sharing among co-active cells, restricts to cells with PRPs). **Strength:** B; A only for the dendritic part in Sehgal.

### 3.4 Eligibility traces
- **Cell-level versus synapse-level.** Fuchsberger 2022 (F1703) keeps the trace at the synapse (pre x post, tau_e 10 min) and lets a postsynaptic burst convert it; the burst rule potentiates only synapses onto bursting cells while the standard rule potentiates all primed synapses. No model read keeps a trace of the presynaptic CELL that says which memory it belongs to. Tully 2014 keeps a running average of each cell's activity in the weight (F1714).
- **Strength:** B (Fuchsberger, a toy), C (Tully). Neither tests other memories.

### 3.5 Heterosynaptic depression and scaling as separators
- **Used by:** Auth, Nachstedt, Tetzlaff 2020: two stimuli make two separate assemblies; the authors say heterosynaptic depression inherently impedes overlaps and that a fifth assembly starts to interfere (F1701).
- **Direction:** down. **Strength:** C (the interference test is a preliminary one in the supplement, not read).

### 3.6 Assembly-specific gating
- **Used by:** the Neuron 2026 dendritic-gating framework (abstract: context-dependent disinhibition gates plasticity per dendrite so that the same neurons join several assemblies "without overwriting stored representations", F1717). Full text not obtained; neuron type, sizes and the on-off test unknown.
- **Strength:** D for our question until read; claim only.

### 3.7 Gate on the presynaptic cell by a membership label
- **Used by:** none found (F1719).

## 4. Experimental numbers on the excitability window

How much, how long, which cells. Numbers are as printed; "not read" means in a figure only.

| Preparation | How long after the learning episode | How much | Which cells | Fact, tag |
|---|---|---|---|---|
| LA, mouse, in vivo (Rashid 2016) | co-allocation and memory enhancement at 1.5 to 6 h, not at 18 to 24 h; pCREB cells up at 1.5 to 6 h | overlap above floor at 6 h, at floor at 24 h (values not read) | LA principal neurons; HSV-infected ~15% of them for the manipulations | F1705, F1706, VERIFIED (text) |
| CA1, mouse, slice (Cai 2016) | 5 h | GFP+ encoding cells fired more spikes than GFP- (t68 = 2.31, p < 0.05) and than home-cage GFP- (t68 = 2.72); n = 21, 29, 21 cells; spike counts not read | cells that were active in the context (TetTag GFP+) | F1707, VERIFIED; overlap 5 h vs 7 d F1669 |
| CA1, mouse, in vivo (Mocle 2024) | engram cells were more active 3 h before training, not 24 h to 5 d before | not read | future engram cells; pre-configured functional sub-ensembles cycle over days | F1708, VERIFIED |
| LA, rat, slice (Sehgal 2014) | AHP smaller at 1 h and 24 h; spike adaptation reduced at 24 h only | 9 of 28 cells (about 32%) at 24 h fired more spikes than the most excitable control; control n 28 | a subset: the 9 changed cells carried the smaller AHP | F1709, VERIFIED |
| CA3, mouse, slice (Cupolillo 2025) | 3 h: no difference; 24 h: RAM+ cells more excitable than RAM- | 3 h: 2.64 +- 0.65 Hz vs 3.59 +- 0.62 Hz at 200 pA, p = 0.51; input resistance 253 +- 35 vs 210 +- 19 MOhm | c-Fos and activity tagged CA3 cells | F1710, VERIFIED |
| CA1 slice (Fuchsberger 2022) | silent NMDA-dependent trace, converted by a burst with dopamine about 10 min later | numbers not read | the primed synapses of a cell that bursts | F1704, VERIFIED |
| LA (Yiu 2014, Zhou 2009) | excitability at the time of training decides recruitment | no numbers in the abstracts | cells with higher CREB or raised excitability | F1711, ABSTRACT-ONLY |
| CA3, mouse, in vivo plateau (Li 2024) | induced plateau changes Vm over about 10 s: depolarisation within about 2 s, hyperpolarisation for several more seconds | 80 inductions in 70 neurons, dVm above 2 mV in 60 of 70 | the postsynaptic cell only | F1637, VERIFIED (earlier audit) |
| Whether a BTSP plateau or an induced burst raises that cell's later excitability, and for how long | NOT FOUND | NOT FOUND | NOT FOUND | F1720, NOT FOUND |
| Which presynaptic CA3 cells a plateau strengthens | NOT FOUND | NOT FOUND | NOT FOUND | F1656, NOT FOUND |

What these numbers do and do not say: the measured excitability tag is an hours-long property of the cell that fired in the learning episode (LA, CA1); in CA3 it was absent at 3 h and present at 24 h in the one study found. No experiment found links the tag to which presynaptic inputs a later plateau strengthens.

## 5. Near misses

- **Delamare, Zaki, Cai, Clopath 2024 eLife:** carries ensemble membership across 4 days by excitability fluctuation, one memory, so no other memory (F1700).
- **Auth, Nachstedt, Tetzlaff 2020:** separation by heterosynaptic depression and scaling; no shared cells; interference test preliminary (F1701).
- **Fuchsberger et al. 2022:** the closest local label (a per-synapse trace for minutes, converted by a postsynaptic burst), toy size, no second memory (F1703).
- **Tully, Hennig, Lansner 2014 (spiking BCPNN):** presynaptic and postsynaptic running averages inside the weight, no overlap test found (F1714).
- **Luboeinski and Tetzlaff 2021:** one assembly, interference listed as future work (F1718); the 2022 overlapping study (F1648) varied LTD, not the tag.
- **Kim, Pare, Nair 2013, Satchell 2023, Wagle and Clopath 2026, dendritic gating 2026:** abstracts only (F1712, F1715, F1716, F1717).
- **Jeong et al. 2021 (Nat Commun):** experiment, not a model; synaptic plasticity-dependent competition for allocation in the lateral amygdala, input synapses primed optogenetically; not used in a row (full text read, PMC8225794).
- **Earlier audit (presynaptic selection):** Li 2024, Li and Roxin 2023, Wu and Maass 2025, Yang 2025, Manz and Memmesheimer 2023, Kim and Kim 2025 and Chua and Tan 2017 (F1689, F1690) are not repeated here; none carries a membership label across visits.

## 6. Not obtained

- Full text of Yiu 2014, Zhou 2009, Han 2007, Kim 2013, Park 2016, the Wagle and Clopath preprint and the 2026 dendritic-gating paper: abstracts or records only.
- Figure values: overlap percentages in Kastellakis Figs 5 and 6, Delamare Figs 2, 6, 7, Sehgal 2025 Fig 7, Cai spike counts, Rashid overlap, Mocle effect sizes.
- Sehgal 2025 model network size (Supplementary Table 2); Delamare eLife Methods N.
- Chowdhury 2022 (dendritic engram model, named in Delamare): not located in 2 queries.
- Lehr, Luboeinski, Tetzlaff 2022 and the BCPNN sequence models of the Lansner group beyond Tully 2014: not read for membership.
- OpenAlex rate-limited 10 calls (section 7, G); 5 queries have no result.
- Any model where the plastic recurrent synapses of a spiking network depend on a membership tag of the presynaptic cell: NOT FOUND.

## 7. Every search run (access date 2026-11-07)

Helper: a small script calling the public endpoints with User-Agent `lit-search-client/1.0` (no key, no email). Europe PMC `search` (pageSize 8, resultType lite, sort CITED desc; abstract fetches used resultType core), OpenAlex `works?search=` (per-page 8). "Hits" is the response total. "Useful" = led to a paper read or cited.


### A. First batch (14 searches)

| # | Engine | Exact query | Hits | Useful |
|---|---|---|---|---|
| 1 | Europe PMC | `ABSTRACT:("memory allocation" AND "excitability" AND (model OR simulation OR "computational"))` | 8 | yes (Delamare x2, Auth, Hansel and Yuste review) |
| 2 | Europe PMC | `ABSTRACT:("CREB" AND "excitability" AND "memory allocation")` | 6 | yes (Yiu, Lisman, Sehgal 2018 review, Park) |
| 3 | Europe PMC | `ABSTRACT:("overlapping" AND "engram" AND "excitability" AND ("spiking" OR "integrate-and-fire"))` | 0 | no |
| 4 | Europe PMC | `ABSTRACT:("memory linking" AND "model" AND ("excitability" OR "dendritic"))` | 1 | no (Choucry 2024 review, not read) |
| 5 | Europe PMC | `ABSTRACT:("intrinsic plasticity" AND "assembly" AND "spiking" AND "recurrent")` | 0 | no |
| 6 | Europe PMC | `ABSTRACT:("engram" AND "allocation" AND "computational model" AND "recurrent")` | 0 | no |
| 7 | OpenAlex | `memory allocation neuronal excitability spiking network model engram competition` | 179 | yes (Delamare 2024, Mocle 2024) |
| 8 | OpenAlex | `CREB excitability engram allocation computational model` | 172 | yes (Park 2016, Delamare 2024) |
| 9 | OpenAlex | `linking memories across time excitability model overlap` | 23026 | partly (Delamare 2024, Sehgal 2021 title) |
| 10 | OpenAlex | `Yiu neurons recruited to memory trace relative excitability immediately before training` | 309 | partly (Yiu located by title) |
| 11 | OpenAlex | `Rashid competition between engrams influences fear memory formation` | 297 | yes (Jeong 2021 found, Rashid by title) |
| 12 | OpenAlex | `Cai shared neural ensemble links distinct contextual memories encoded close in time` | 1954 | partly (Sehgal 2025 compartmentalized paper) |
| 13 | OpenAlex | `Delamare drift of neural ensembles slow fluctuations of intrinsic excitability` | 31 | yes (Delamare eLife, Wagle and Clopath 2026 preprint) |
| 14 | OpenAlex | `Zhou CREB regulates excitability and allocation of memory to subsets of neurons amygdala` | 353 | yes (Kim 2013, Han 2007 title) |

### B. Second batch (23 searches)

| # | Engine | Exact query | Hits | Useful |
|---|---|---|---|---|
| 15 | OpenAlex | `Assignment of model amygdala neurons to the fear memory trace depends on competitive synaptic interactions` | 196 | yes (Kim, Pare, Nair 2013 located) |
| 16 | OpenAlex | `Synaptic plasticity-dependent competition rule influences memory formation` | 5213 | yes (Jeong 2021, experiment only) |
| 17 | OpenAlex | `Kastellakis linking memories across time via neuronal and dendritic overlaps active dendrites` | 169 | yes (Kastellakis located) |
| 18 | OpenAlex | `Sehgal 2025 linking memories model dendritic branch excitability` | 50 | no (off topic hits) |
| 19 | OpenAlex | `Auth Nachstedt Tetzlaff interplay of synaptic plasticity and scaling formation allocation of assemblies` | 7 | yes (Auth 2020) |
| 20 | Europe PMC | `ABSTRACT:("postsynaptic" AND "excitability" AND "after" AND "plateau" AND "burst" AND "afterhyperpolarization" AND "CA1" AND "BTSP")` | 0 | no |
| 21 | Europe PMC | `ABSTRACT:("intrinsic excitability" AND ("plateau potentials" OR "behavioral time scale") AND hippocampus)` | 0 | no |
| 22 | OpenAlex | `plateau potential induction increases intrinsic excitability CA1 place cell afterhyperpolarization` | 117 | no (slice excitability papers unrelated to BTSP plateaus) |
| 23 | OpenAlex | `engram cells increased intrinsic excitability hours after learning hippocampus CA1 slice` | 520 | partly (reviews) |
| 24 | OpenAlex | `Pignatelli neuronal ensembles sufficient for recall of contextual memory excitability engram` | 264 | partly (Mocle 2024 appears) |
| 25 | Europe PMC | `ABSTRACT:("engram" AND "excitability" AND "AHP" AND "hours")` | 0 | no |
| 26 | OpenAlex | `Rashid Cai 2016 Science competition engrams excitability CREB allocation window` | 66 | partly (Delamare, Mocle) |
| 27 | OpenAlex | `Josselyn Frankland memory allocation mechanisms and function 2018` | 468 | no (reviews) |
| 28 | OpenAlex | `Hsiang Yiu Josselyn Frankland 2014 Neurons excitability memory allocation CREB` | 129 | partly (Park 2016) |
| 29 | OpenAlex | `Park Kang Kim neuronal allocation hippocampal engram CREB` | 49 | no |
| 30 | OpenAlex | `spiking network model assemblies presynaptic membership label gate plasticity overlapping memories` | 40 | no (one hit raised a charmap print error, hit count from the response header) |
| 31 | OpenAlex | `cell-assembly specific plasticity gating spiking recurrent network overlapping assemblies interference model` | 695 | yes (Neuron 2026 dendritic gating paper) |
| 32 | OpenAlex | `synaptic tagging and capture spiking recurrent network overlapping assemblies` | 528 | partly (Luboeinski 2021, Lehr 2022) |
| 33 | OpenAlex | `neuron-wide eligibility trace postsynaptic cell excitability tag recurrent network memory` | 60 | yes (Wagle and Clopath 2026) |
| 34 | OpenAlex | `model memory allocation neurons with higher excitability recruited engram recurrent attractor network overlap` | 51 | no |
| 35 | OpenAlex | `model of engram allocation excitability integrate-and-fire network CA3 recall` | 173 | no (reviews) |
| 36 | OpenAlex | `Lazar Pipa Triesch SORN intrinsic plasticity` | 110 | no (SORN not about membership; not read) |
| 37 | OpenAlex | `intrinsic plasticity recurrent network assembly specific memory spiking CA3 model` | 1249 | no |

### C. Title lookups (15 searches)

| # | Engine | Exact query | Hits | Useful |
|---|---|---|---|---|
| 38 | Europe PMC | `TITLE:"Competition between engrams influences fear memory formation and recall"` | 1 | yes (Rashid, PMC6737336) |
| 39 | Europe PMC | `TITLE:"A shared neural ensemble links distinct contextual memories encoded close in time"` | 1 | yes (Cai, PMC5063500) |
| 40 | Europe PMC | `TITLE:"Linking memories across time via neuronal and dendritic overlaps in model neurons with active dendrites"` | 1 | yes (Kastellakis, PMC5149530) |
| 41 | Europe PMC | `TITLE:"Assignment of model amygdala neurons to the fear memory trace depends on competitive synaptic interactions"` | 1 | abstract only (PMC3761046) |
| 42 | Europe PMC | `TITLE:"Synaptic plasticity-dependent competition rule influences memory formation"` | 1 | yes (Jeong 2021, PMC8225794; experiment, not used in the table) |
| 43 | Europe PMC | `TITLE:"Neurons are recruited to a memory trace based on relative neuronal excitability immediately before training"` | 1 | abstract only (no PMC) |
| 44 | Europe PMC | `TITLE:"Assembly-based computations through contextual dendritic gating of plasticity"` | 2 | abstract only (print error on a non-ASCII author name; result found in the next lookup) |
| 45 | Europe PMC | `TITLE:"Transient excitability and synaptic consolidation support stable memory despite neural drift"` | 1 | abstract only (preprint PPR1325225) |
| 46 | Europe PMC | `TITLE:"Formation and maintenance of neuronal assemblies through synaptic plasticity"` | 1 | abstract only (no open copy) |
| 47 | Europe PMC | `TITLE:"Excitability mediates allocation of pre-configured ensembles to a hippocampal engram"` | 1 | yes (Mocle, PMC11065628) |
| 48 | Europe PMC | `TITLE:"Neuronal allocation to a hippocampal engram"` | 1 | abstract only (Park 2016, PMC5101572 metadata) |
| 49 | Europe PMC | `TITLE:"Learning enhances intrinsic excitability in a subset of lateral amygdala neurons"` | 1 | yes (Sehgal 2014, PMC3929854) |
| 50 | Europe PMC | `TITLE:"Co-allocation to overlapping dendritic branches in the retrosplenial cortex integrates memories across time"` | 0 | no (published as Sehgal 2025 Nat Neurosci, found by OpenAlex) |
| 51 | Europe PMC | `TITLE:"Memory consolidation and improvement by synaptic tagging and capture in recurrent neural networks"` | 2 | yes (Luboeinski 2021, PMC7977149) |
| 52 | Europe PMC | `TITLE:"Synaptic tagging and capture" AND ABSTRACT:"model" AND ABSTRACT:"overlap"` | 0 | no |

### D. Third batch (18 searches)

| # | Engine | Exact query | Hits | Useful |
|---|---|---|---|---|
| 53 | Europe PMC | `"engram" AND "spiking" AND ("excitability" OR "intrinsic plasticity") AND ("overlap" OR "allocation") AND (model OR simulation)` | 163 | no (top 8 by citations unrelated) |
| 54 | Europe PMC | `ABSTRACT:("memory allocation" AND ("network model" OR "computational model" OR "simulations"))` | 14 | yes (Fuchsberger 2022 found) |
| 55 | Europe PMC | `ABSTRACT:("co-allocation" AND (model OR simulations))` | 6 | no (forestry and engineering hits) |
| 56 | Europe PMC | `ABSTRACT:("excitability" AND "memory" AND "linking" AND ("theory" OR "model"))` | 14 | yes (Tully 2014 BCPNN found) |
| 57 | Europe PMC | `ABSTRACT:("intrinsic excitability" AND "cell assembly" AND ("spiking" OR "integrate-and-fire") AND ("learning" OR "plasticity"))` | 0 | no |
| 58 | Europe PMC | `ABSTRACT:("homeostatic" AND "intrinsic plasticity" AND "synaptic plasticity" AND "spiking" AND "assembl")` | 0 | no |
| 59 | Europe PMC | `ABSTRACT:("cell assemblies" AND "overlap" AND "spiking" AND "synaptic scaling" AND "memory")` | 0 | no |
| 60 | Europe PMC | `ABSTRACT:("neuron-specific" OR "cell-specific") AND ABSTRACT:("tag" AND "plasticity-related proteins" AND "model" AND "network")` | 0 | no |
| 61 | Europe PMC | `ABSTRACT:("synaptic tagging and capture" AND "network model" AND "spiking")` | 2 | yes (Lehr 2022, Luboeinski 2021 preprint) |
| 62 | Europe PMC | `ABSTRACT:("behavioral time scale" AND "place cell" AND ("excitability" OR "allocation" OR "recruitment") AND model)` | 0 | no |
| 63 | Europe PMC | `ABSTRACT:("plateau" AND "place field" AND "formation" AND "model" AND "excitability" AND "spiking")` | 0 | no |
| 64 | Europe PMC | `ABSTRACT:("associative memory" AND "spiking" AND "hippocampus" AND "overlap" AND "interference" AND "model" AND "plasticity")` | 0 | no |
| 65 | OpenAlex | `spiking neural network engram allocation excitability CREB model overlapping memories interference` | 58 | no |
| 66 | OpenAlex | `recurrent spiking network memory linking temporal proximity intrinsic excitability model` | 810 | partly (J Neurosci 2024 intrinsic plasticity and linking article, abstract not returned) |
| 67 | OpenAlex | `Chowdhury Sehgal model engram dendritic branch overlap allocation retrosplenial` | 9 | no (Chowdhury 2022 model not located) |
| 68 | OpenAlex | `Wagle Clopath transient excitability synaptic consolidation drift memory` | 1 | no |
| 69 | OpenAlex | `assembly-based computations contextual dendritic gating of plasticity` | 1306 | yes (Neuron 2026 located) |
| 70 | OpenAlex | `Barrett Billings Morris van Rossum state based model synaptic tagging capture` | 49 | partly (Barrett 2009 not read here; see earlier audit) |

### E. Abstract fetches by identifier or title (11 searches)

| # | Engine | Exact query | Hits | Useful |
|---|---|---|---|---|
| 71 | Europe PMC | `EXT_ID:PPR1325225 (abstract fetch)` | 1 | yes (Wagle and Clopath abstract) |
| 72 | Europe PMC | `TITLE:"Assembly-based computations through contextual dendritic gating of plasticity" (abstract fetch)` | 1 | yes (abstract) |
| 73 | Europe PMC | `TITLE:"The Role of Intrinsic Plasticity in Engram Physiology and Temporal Memory Linking" (abstract fetch)` | 1 | no (no abstract in the record) |
| 74 | Europe PMC | `EXT_ID:25102562 AND SRC:MED (Yiu abstract)` | 1 | yes (abstract) |
| 75 | Europe PMC | `EXT_ID:19783993 AND SRC:MED (Zhou abstract)` | 1 | yes (abstract) |
| 76 | Europe PMC | `TITLE:"Neuronal competition and selection during memory formation" AND AUTH:"Han" (abstract fetch)` | 1 | yes (abstract only, Han 2007 not used in a row) |
| 77 | Europe PMC | `EXT_ID:39261012 AND SRC:MED (abstract fetch)` | 1 | no (no abstract) |
| 78 | Europe PMC | `EXT_ID:25395015 AND SRC:MED (Litwin-Kumar and Doiron abstract)` | 1 | yes (abstract only) |
| 79 | Europe PMC | `TITLE:"Synaptic consolidation: from synapses to behavioral modeling" (abstract fetch)` | 1 | no (not about membership; not read in full) |
| 80 | Europe PMC | `TITLE:"Selective memory generalization by spatial patterning of protein synthesis" (abstract fetch)` | 1 | yes (O'Donnell and Sejnowski 2014, full text read) |
| 81 | Europe PMC | `EXT_ID:PPR663748 (Satchell abstract)` | 1 | yes (abstract) |

### F. Fourth batch (10 searches)

| # | Engine | Exact query | Hits | Useful |
|---|---|---|---|---|
| 82 | Europe PMC | `ABSTRACT:("engram" AND "model" AND ("excitability" OR "CREB") AND ("overlap" OR "linking" OR "allocation") AND ("simulat" OR "computational"))` | 1 | yes (Satchell 2023 preprint) |
| 83 | Europe PMC | `ABSTRACT:("eligibility trace" AND "postsynaptic" AND "burst" AND "model" AND ("hippocampus" OR "CA1" OR "CA3"))` | 0 | no |
| 84 | Europe PMC | `ABSTRACT:("memory" AND "interference" AND "overlapping" AND "spiking" AND "tag" AND "recurrent")` | 0 | no |
| 85 | Europe PMC | `ABSTRACT:("excitability" AND "allocation" AND "recurrent network" AND "Hebbian")` | 0 | no |
| 86 | Europe PMC | `ABSTRACT:("sparse" AND "engram" AND "excitable" AND "neurons" AND "spiking network" AND "learning")` | 0 | no |
| 87 | Europe PMC | `TITLE:"intrinsic plasticity" AND TITLE:"memory" AND (TITLE:"model" OR TITLE:"network")` | 0 | no |
| 88 | Europe PMC | `ABSTRACT:("presynaptic" AND "postsynaptic" AND "plasticity-related proteins" AND "model" AND "heterosynaptic")` | 0 | no |
| 89 | Europe PMC | `ABSTRACT:("CA3" AND "memory allocation" OR "engram" AND "CA3" AND "excitability" AND "recurrent")` | 0 | no |
| 90 | Europe PMC | `ABSTRACT:("excitability" AND "hippocampus" AND "memory" AND "after learning" AND "afterhyperpolarization" AND "hours")` | 0 | no |
| 91 | Europe PMC | `TITLE:"Early changes in the properties of CA3 engram cells explored with a novel viral tool in mice"` | 1 | yes (Cupolillo 2025, PMC12705066) |

Searches that returned results: 91 (Europe PMC 57, OpenAlex 34).

### G. Calls that failed (no results, not counted above)

- OpenAlex HTTP 429 (rate limit), 2 queries in batch D: 'synaptic tagging network model interference overlapping memories heterosynaptic tag only cells that fired' and 'pre-synaptic neuron memory identity label recurrent network plasticity gated by assembly membership'.
- OpenAlex HTTP 429, 5 queries, then 3 of them retried after 45 s with the same error: 'spiking CA3 network model engram cells excitability overlap memory linking recurrent plasticity simulation'; 'Lehr Luboeinski Tetzlaff neuromodulator-dependent synaptic tagging and capture spiking'; 'plasticity gated by cell excitability recurrent spiking network assembly formation intrinsic excitability increase after learning'; 'local circuit model lateral amygdala excitability CREB neurons assignment fear memory trace recurrent'; 'model hippocampal CA3 engram allocation excitability dentate gyrus recurrent network learning rule'. No result was obtained for these 5.
- 3 Europe PMC / OpenAlex queries for the 2026 dendritic-gating preprint (TITLE with SRC:PPR, a keyword query, an OpenAlex query) never ran because my first helper script was overwritten by another process in the shared scratch folder; the dendritic-gating paper was instead reached by the title lookups in section C and E.

### H. Full-text fetches (read)

Europe PMC `fullTextXML` (generic client name `lit-search-client/1.0`, no key, no email): PMC11112642 (Delamare JN), PMC11076042 (Delamare eLife), PMC7575689 (Auth), PMC5149530 (Kastellakis), PMC8225794 (Jeong), PMC5063500 (Cai), PMC3929854 (Sehgal 2014), PMC7977149 (Luboeinski 2021), PMC11322048 (Hansel and Yuste review, fetched, not used), PMC9612916 (Fuchsberger), PMC9588040 (Lehr, fetched, not used), PMC3986567 (Tully), PMC11893454 (Sehgal 2025), PMC12705066 (Cupolillo). HTTP 500 from Europe PMC (author manuscripts) and read through NCBI `efetch db=pmc` instead: PMC6737336 (Rashid), PMC11065628 (Mocle), PMC4011079 (O'Donnell and Sejnowski). Returned the abstract record only: PMC3761046 (Kim 2013), PMC5101572 (Park 2016). Fetched and not used: PMC6064663 (Sehgal 2018 review), PMC5915620 (Lisman 2018 review). Fetch failed with HTTP 500 and no fallback: PPR1325225 (Wagle and Clopath).

