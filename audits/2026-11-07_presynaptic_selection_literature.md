# Presynaptic selection by a plateau: how published plasticity models keep other memories' cells out (2026-11-07)

Literature only. No code changed, no run started, no design and no recommendation. Facts F1635 to F1656 added to facts/facts.csv (used-in = this file). Tags: VERIFIED (read in full text, place given), ABSTRACT-ONLY, FIGURE-READ, DERIVED (arithmetic shown), NOT FOUND. No email or personal detail was sent to any service (generic client name "lit-search-client/1.0", no mailto, no Unpaywall, no .env or secrets file opened). Local text copies in facts/papers/text/ were read first (Li 2024, Wu and Maass 2025, Kim and Kim 2025, Milstein 2021, Luboeinski dissertation, Clopath 2008); the rest came from Europe PMC fullTextXML, an arXiv PDF and a bioRxiv page.
**Correction (Opus check, `audits/2026-11-07_presynaptic_check.md`, overrides this audit):** of the 6 examples, 0 varied which active presynaptic cells a plateau or burst may strengthen; 4 varied a plasticity term and measured cross-memory effects. "None has other memories' cells in the window" is wrong for Li 2024. Luboeinski and Tetzlaff 2022 is 2500 E, assembly 600. Our FO runs used the binary branch, not ET x PT.

Problem as stated: our set-3 rule strengthens inputs from any cell active within about 2 s of a plateau; on seed 115, 82.0% of the strong inputs from cued cells onto false cells were made during other memories' visits against 14.6% for true cells (audits/2026-11-07_fo_origin.md). Cells of memory A that fire near memory B's plateau get wired onto B's plateau cells.

## 1. How many examples meet the bar

Bar: the paper states a rule that limits which presynaptic cells are strengthened AND shows or tests the effect on other memories' cells, on overlap, or on interference.

**Six papers meet the bar as written. None of the six matches our setting (a spiking recurrent CA3 network where plateau gating is applied while cells of other memories are active near the plateau). Only two are spiking with a manipulated rule and shared cells (Yang 2025, Luboeinski and Tetzlaff 2022); Manz and Memmesheimer 2023 is spiking too but has no ablation.**

| # | Paper | Meets the bar because | Why it is not our setting |
|---|---|---|---|
| 1 | Wu and Maass 2025 | binary BTSP with an LTD window; fq sweep, LTD-part lesion, comparison with random projection; overlapping items tested | feedforward, not spiking, one item at a time |
| 2 | Li, Briguglio, Romani, Magee 2024 | the rule we use; overlap and temporal correlation tested against a same-time Hebbian rule | not spiking; patterns arrive in separate time bins |
| 3 | Li and Roxin 2023 | same rule family on a recurrent CA3 network; interference between environments sharing cells, versus sparseness | rate neurons; environments learned in separate trials |
| 4 | Yang et al. 2025 (arXiv v1) | kernel causality is the manipulated rule; overlap 0.1 to 0.6; fusion versus segregation | spiking, but pairwise STDP, no plateau gate; both assemblies driven at once |
| 5 | Manz and Memmesheimer 2023 | rate-dependent depression limits connectivity; overlaps tested; failure modes reported | Poisson spiking, 120 to 150 cells, no ablation, pairwise STDP |
| 6 | Luboeinski and Tetzlaff 2022 | tag and capture with LTD; overlap 10%; LTD lesion and 8 h consolidation test | the tested lesion is LTD, not the tag threshold; assemblies learned one after another |

Count meeting the bar with an isolating manipulation of the selection rule: Wu and Maass (fq, LTD part), Yang (kappa), Luboeinski and Tetzlaff (LTD off) = 3. Li 2024, Li and Roxin and Manz test overlap or interference but only by comparison or by sweeping a different variable.

**What none of the six tests (my reading, from the designs):** a cell that belongs to memory A, or to no memory, firing inside the plateau window of memory B and being wired onto B's plateau cells. In the six, either memories are presented in separate epochs (1, 2, 3, 6) or the cross-wiring runs only through shared members (4, 5). Our 36.1% "another plateau, not a bridge" class (fo_origin) has no counterpart in them.

## 2. Comparison table

"Shared cells" says whether stored memories had cells in common. "Tested" is lesion (rule removed or changed), comparison (another rule), or present (mechanism there, effect not isolated).

| Model | Spiking | Size | Rule type | Window or time constant | What gates a presynaptic cell | Competition or normalisation | Shared cells | Interference or specificity measure and value | Tested |
|---|---|---|---|---|---|---|---|---|---|
| **Ours (a0/q6b.py, seed 115 data)** | yes | 8,000 E, 1,000 I (audits/2026-11-05_working_examples_design_note.md) | postsynaptic plateau gate, ET x PT, graded q+ sigmoid, W 0 to 1 | ET and PT tau 0.67 s, plateau 300 ms; near window onset - 2 s to end + 2 s; depotentiation 2 to 4 s | presynaptic ET peak at or above 0.25 (about 3 Hz) in the near window; activity only, no memory label | per-cell sum normalisation and forgetting decay | yes: bridge cells 53.4% of strong inputs onto false cells, 45.4% onto true (fo_origin) | 82.0% vs 14.6% of strong inputs made in other visits; precision 0.585 strict, 0.720 adjusted | measured, rule not varied |
| Li 2024 (F1635 to F1639) | no (binary units, SNR and attractor decoding) | N 3000 (Fig 7B), fa = fp = 10 log N / N | binary BTSP: potentiate if pre and post signals within about 2 s, depotentiate if offset 2 to 4 s | time bin about 4 s; continuous model tau 0.67 s | presynaptic activity or plateau in the same bin; activity only | none stated beyond depotentiation; network has global inhibition and normalised inputs | random sparse overlap; correlated patterns tested | capacity vs activity autocorrelation, BTSP above a same-time Hebbian rule (Fig 7B values NOT READ); quadratic scaling with N | comparison |
| Li and Roxin 2023 (F1644) | no (rate) | N 128 to 256, n 125 to 1500 environments, M 60, s 0.1 | weight-dependent 1D map, P and D | ET kernel, seconds | activity within the kernel of the plateau, weight dependent | LTD term D; sparse coding | yes: cells reshuffled across environments | SNR of weight correlation; interference falls with lower s (text; values NOT READ) | sweep of sparseness; P and D in S3 Fig |
| Wu and Maass 2025 (F1640 to F1643) | no (McCulloch-Pitts) | m 25,000, n 39,000, fp 0.005, fq 0.005, fw 0.6 | stochastic binary BTSP | 10 s window: LTP inner (-3 to 2 s), LTD outer (-6 to -3 s, 2 to 4 s) | input active in the item and inside the window; LTD on weights not minimal | binary weights, LTD keeps strong weights limited | yes: up to 30% common 1s; 40% overlap pair for repulsion | recall with a third of cue bits masked; first 100 and last 100 of 10,000 items equal error; repulsion p below 0.01 | lesion (LTD part, fq) and comparison (random projection, post-firing rule) |
| Yang 2025 arXiv v1 (F1645, F1646) | yes | N 1000 (800 E), p0 0.1 | pairwise STDP, kernel L = kappa Lc + (1 - kappa) Lac | STDP kernel (values not read) | spike-time correlation; common input from shared cells raises correlation between the two assemblies | none beyond kernel; E and I network | yes: lambda 0.1 and 0.6 (lambda = NO / N, DERIVED) | fusion vs segregation of WAA and WAB; acausal fuses at 0.6, causal does not; critical lambda NOT READ | lesion (kappa sweep) plus mean-field theory |
| Manz and Memmesheimer 2023 (F1647) | yes (Poisson / Hawkes) | N 120 to 150 (Table 1) | STDP with negative integral, no extra homeostasis | tau_p 0.025 s, tau_d 0.05 s | spike-time correlation; high rate gives more depression | rate-dependent depression caps connectivity | yes: base assemblies of 20 | overlaps merge or the overlap neuron disconnects; lower spontaneous rate (0.08 or 0.01 Hz vs 0.15 Hz) allows an overlap | present, outcomes reported |
| Luboeinski and Tetzlaff 2022 (F1648) | yes | 1600 E, 400 I; assembly 150 | calcium-based plasticity plus tag (threshold) and capture | tag lifetime sets the capture window (hours) | early-phase change crossing the tag threshold, then protein capture | LTD; late-phase LTD | yes: 10% overlap | learning-order bias of spontaneous reactivation, larger with overlap; vanishes with LTD blocked; mostly gone after 8 h consolidation (values figure-only) | lesion (LTD) and protocol change |
| Kim and Kim 2025 (F1338 to F1363) | yes | CA3 2400 E | symmetric STDP, potentiation only, recurrent silenced during encoding | tau 62.5 ms, 120 ms phases | cells co-active in the DG-driven encoding phase; old memories not driven in that phase | selective E-to-I heterosynaptic plasticity; global inhibition | yes: overlap 0 to 0.3 | success with vs without selective inhibition: about 70% vs 30% at overlap 0.1 (F1360) | lesion of E-to-I plasticity, not of the E-to-E gate |
| Zenke 2015 (F1551, F1552, F1652) | yes | 4096 E, 1024 I | triplet STDP + heterosynaptic + transmitter-induced + iSTDP | seconds to hours | pre and post activity | heterosynaptic term | input shapes overlap | heterosynaptic off: rates rise irreversibly; overlap effects qualitative | lesion, but not scored on overlap |
| Tome 2024 (F1653) | yes | 4096 E, 1024 I | Zenke rules | consolidation days | co-activity | heterosynaptic plus inhibitory plasticity | trained vs novel stimuli of different overlap | selectivity; iSTDP critical (Abstract-level) | lesion of inhibitory plasticity |

## 3. Per mechanism: who uses it, evidence, strength

Strength key: A = tested on overlap or other memories with a manipulation; B = tested by comparison or by a sweep of a different variable; C = present, effect on other memories not tested; D = no model found.

### 3.1 Eligibility traces
- **Used by:** Li 2024, Milstein 2021, Li and Roxin 2023, Wu and Maass 2025 (as a window), our q6b.
- **Evidence:** the trace is presynaptic activity filtered with tau 0.67 s (Li, F1636) or 0.864 s (Milstein, F0178). Selection is by own activity only: "inputs must be active for their synaptic weights to be modified" (F1638). The trace carries no memory label and does not exclude activity that belongs to another memory.
- **Strength:** C for our question. The trace sets timing, not membership.

### 3.2 Timing windows
- **Used by:** Li 2024 (about 2 s potentiation, 2 to 4 s depotentiation, F1635), Wu and Maass (inner -3 to 2 s LTP, outer LTD, F1640), Milstein 2021 (depression 2 to 6 s before the plateau, F1650).
- **Evidence:** the outer window is where activity of a neighbouring pattern is turned into depression; Li states that depotentiation "decorrelates the signal across neighboring time bins" and prevents a pattern "from interfering with or being influenced by the previously stored pattern" (F1639). Wu and Maass show repulsion of overlapping items needs the LTD part (F1642).
- **Strength:** A in Wu and Maass (lesion), B in Li 2024 (BTSP vs same-time Hebbian, no ablation of the term alone seen). In both, other memories' items sit in separate time slots, so the window is never asked to separate simultaneous activity.

### 3.3 Tagging and capture
- **Used by:** Luboeinski and Tetzlaff 2021 and 2022 (spiking, 1600 E), Clopath 2008 and Barrett 2009 (single-cell level), Lehr 2022 (spiking, one assembly).
- **Evidence:** a tag needs the early change to cross a threshold; capture needs proteins from a strong event. In the overlapping-assembly study the lesion that changed the interference was LTD, and 8 h consolidation between learning events weakened the order bias (F1648). Clopath 2008, Barrett 2009 and Lehr 2022: no overlapping memories tested (greps: no "overlap" or "interference" in Lehr; Clopath and Barrett deal with synapse groups of one cell).
- **Strength:** B (Luboeinski), C or D for the others.

### 3.4 Heterosynaptic competition
- **Used by:** Zenke 2015 and Tome 2024 (heterosynaptic term), Kim and Kim 2025 (heterosynaptic E-to-I), Wu and Maass (LTD on already strong weights acts like a within-neuron competition).
- **Evidence:** Zenke: turning it off lets rates rise irreversibly (F1552). Kim and Kim: the heterosynaptic part is at inhibitory synapses, tested at overlaps 0 to 0.3 (F1360). Neither isolates heterosynaptic competition among E inputs against other memories' cells.
- **Experimental:** heterosynaptic depression of the largest unpaired inputs is -21.7 +- 4.1% in cortex slices (F0375); Milstein reads BTSP as input-specific rather than nonselective heterosynaptic (F1650).
- **Strength:** C.

### 3.5 Synaptic normalisation
- **Used by:** Kopsick 2024 (divisive downscaling, F1545), Zenke 2015, Litwin-Kumar 2014 (abstract: "homeostatic mechanisms"), our base (sum normalisation). Manz and Memmesheimer argue fast normalisation hurts overlaps in earlier models and replace it by rate-dependent LTD (F1647, text: "Previous models ... fast homeostatic normalization usually do not show prominent overlaps").
- **Strength:** C for our question, except Manz (A-like for overlap stability, but a pairwise rule, no ablation).

### 3.6 Input-specific gating
- **Used by:** BTSP models (postsynaptic plateau gate, presynaptic activity only), Kim and Kim (phase gating: recurrent and PP silenced during encoding, "prevents interference from previously learned memories", an author statement, F1353), Brandalise 2016 (branch-specific NMDA spikes gate recurrent CA3 LTP, ABSTRACT-ONLY, F1651).
- **Evidence:** Kim and Kim do not test the phase gate. Brandalise does not use memory labels.
- **Strength:** C.

### 3.7 Kernel shape (causality), found in the search
- **Used by:** Yang et al. 2025 (spiking, N 1000). Causal STDP cancels the symmetric correlations that common input from shared cells creates between two assemblies; acausal rules fuse assemblies above a critical overlap (F1645, F1646). The Abstract states: "causal STDP rules ... allow assemblies to remain distinct even with substantial overlap in membership".
- **Strength:** A (kernel sweep with theory), spiking. Plateau gating not included. For comparison, CA3 to CA3 STDP in slice is nearly symmetric (F0353, Mishra 2016), and the Li rule is symmetric by design. Whether the Yang acausal kernel equals either is not checked here.

### 3.8 Sparse coding and low rate as a limit (found in the search)
- **Used by:** Li and Roxin 2023 (interference falls with sparseness s), Wu and Maass (fq 0.005 as the "sweet spot"), Li 2024 (activity proportional to log N / N), Gastaldi 2021 (maximal shared fraction c_max = 22%, rate model, F1649), Manz (a neuron with lower spontaneous rate can hold a second assembly).
- **Strength:** B. These set how many cells are active near a plateau; none selects among them.

### 3.9 Presynaptic homeostasis (named, not tested)
- Auer et al. 2026 name conserving connections per input unit as a variation and do not run it (F1654). Strength D.

### 3.10 Allocation rather than selection (postsynaptic side)
- Guanchun Li, Romani, Magee 2026 (bioRxiv, not peer reviewed): a plateau occurs only when plastic weights plus an instructive pathway jointly say the input is novel; the claim is "partial separation of allocation from storage as a mechanism for limiting interference". Feedforward, not spiking (text has no "spiking" hit), postsynaptic choice of which unit is written. Delamare 2024 (rate): excitability and inhibition decide which cells join an engram and the overlap. Milstein 2021 Fig 7: feedback inhibition lowers plateau probability. These limit which cells get plateaus, not which inputs are strengthened.
- **Strength:** B (different axis).

## 4. Experimental data

| Item | Finding | Fact, tag |
|---|---|---|
| CA3 BTSP window, in vivo | induced plateaus change Vm symmetrically over about 10 s; depolarisation near the plateau (about 2 s) then net hyperpolarisation for several more seconds; 80 inductions in 70 neurons, peak dVm above 2 mV in 60 of 70 | F1637, VERIFIED (Li 2024 Results) |
| Binary rule window used for the network | potentiation within about 2 s, depotentiation 2 to 4 s | F1635, VERIFIED (STAR Methods). First full-text check of the +-2 s value of F0014 |
| Which inputs change | inputs must be active; model of 70% input silencing leaves the silenced inputs' weights unchanged | F1638, VERIFIED (a model reading of the optogenetic data) |
| Time and weight dependence | read as input-specific, not nonselective heterosynaptic or homeostatic (CA1) | F1650, VERIFIED |
| CA1 BTSP kernel | tau_b 1.31 s, tau_f 0.69 s | F0393, earlier row |
| Branch gate at recurrent CA3 inputs | NMDA spikes branch-specific and necessary for associative LTP | F1651, ABSTRACT-ONLY |
| CA3-CA3 STDP | nearly symmetric, half-duration 142 ms, no LTD branch | F0353, earlier row |
| BTSP in CA3 | occurs, less often and differently than in CA1 (Madar 2025) | F0398, ABSTRACT-ONLY (abstract re-read via Europe PMC today) |
| Which presynaptic CA3 cells are strengthened by a plateau | NOT FOUND. Li 2024 reads Vm of the postsynaptic cell; no experiment labels the presynaptic cells | F1656, NOT FOUND |
| Whether cells active in other episodes are wired in | NOT FOUND | F1656 |

## 5. Near misses (mechanism present, effect on other memories or overlap not tested)

- **Kim and Kim 2025:** E-to-E learning happens while recurrent output is silenced and only DG-driven cells are active (phase gating); overlap is tested, but the manipulated mechanism is selective E-to-I plasticity. Overlap result is F1360.
- **Zenke, Agnes, Gerstner 2015:** heterosynaptic ablation tested for rates; overlap noted qualitatively (F1652).
- **Tome 2024:** spiking, overlap with novel stimuli scored, but the mechanism is inhibitory plasticity (F1653).
- **Clopath 2008, Barrett 2009:** tagging at synapse groups of one cell, no memories sharing cells.
- **Lehr, Luboeinski, Tetzlaff 2022:** spiking STC, one assembly (150 core cells of 1600), no overlap in the text searched.
- **Litwin-Kumar and Doiron 2014:** abstract only; overlap not mentioned there (ABSTRACT-ONLY, full text not obtained).
- **Gastaldi 2021:** gives c_max = 22% for merging in a rate model but has no learning rule (F1649).
- **Auer 2026:** presynaptic homeostasis named, not run (F1654).
- **Delamare 2024, Guanchun Li 2026:** postsynaptic allocation, section 3.10.
- **Kopsick 2024, Bush 2010, de Almeida 2007, Aguiar 2006:** covered in earlier audits (2026-11-07_false_recruitment_literature.md, 2026-11-07_tiny_models_check.md). Lesson from the tiny-models check applied here: each row above states what was measured, whether memories shared cells, and where the number is figure-only.

## 6. Not obtained

- Figure values: Li 2024 Fig 7B capacity, Li and Roxin capacity, Wu and Maass bar heights (Figs 2E, 3, 4), Luboeinski likelihoods, Yang critical overlap, Tome selectivity. All NOT READ (images not viewed).
- Yang et al.: only the arXiv v1 preprint was read, not the PRX Life version.
- Luboeinski and Tetzlaff 2022: read from the owner's dissertation copy (chapter 4), not the journal version.
- Litwin-Kumar 2014, Kania 2026 (inhibitory assemblies, bioRxiv): abstract level or not read.
- Full text of Madar 2025 and Brandalise 2016 results sections: abstracts only.
- BCPNN spiking models (Tully 2016, Fiebig 2016, Lansner group): found in OpenAlex, titles only, not read; a competition rule (minicolumn winner-take-all) may be relevant and is NOT assessed.
- A spiking recurrent CA3 model with plateau gating that tests non-member cells: NOT FOUND (F1655).

## 7. Every search run (access date 2026-11-07)

Helper: a small script calling the public endpoints with User-Agent "lit-search-client/1.0" (no key, no email). Europe PMC `search` (pageSize 8, resultType lite, sort CITED desc), OpenAlex `works?search=` (per-page 8). "Useful" = led to a paper read or cited.

### 7.1 Europe PMC topic queries (17)

| # | Exact query | Hits | Useful |
|---|---|---|---|
| 1 | ABSTRACT:("behavioral time scale" AND (model OR network)) AND (CA3 OR recurrent) | 8 | yes (Wu and Maass, Li and Roxin) |
| 2 | ABSTRACT:("BTSP" AND ("memory" OR "content-addressable" OR "associative")) | 29 | yes (Li 2024, Madar 2025, Li and Roxin) |
| 3 | ABSTRACT:("eligibility trace" AND "spiking" AND ("assembly" OR "overlap")) | 0 | no |
| 4 | ABSTRACT:("synaptic tagging" AND "spiking network" AND ("overlap" OR "assemblies")) | 0 | no |
| 5 | ABSTRACT:("tag-trigger-consolidate") | 0 | no |
| 6 | ABSTRACT:("synaptic tagging and capture" AND model AND (interference OR overlapping OR "overlap")) | 1 | no (microglia paper) |
| 7 | ABSTRACT:("overlapping" AND "assemblies" AND "spiking" AND ("plasticity" OR "STDP") AND ("heterosynaptic" OR "synaptic scaling" OR "normalization")) | 2 | yes (Kim and Kim, already on file) |
| 8 | ABSTRACT:("heterosynaptic" AND "spiking" AND "assembl" AND "interference") | 0 | no |
| 9 | ABSTRACT:("two-phase plasticity" OR "synaptic tagging" ) AND ABSTRACT:("overlapping" AND "memory") | 2 | no |
| 10 | ABSTRACT:(CA3 AND "recurrent" AND "associative" AND ("input specific" OR "input-specific") AND plasticity AND model) | 0 | no |
| 11 | ABSTRACT:("Hebbian" AND "plateau" AND "presynaptic" AND "selection" AND CA3) | 0 | no |
| 12 | ABSTRACT:("synaptic normalization" OR "synaptic scaling" OR "heterosynaptic") AND ABSTRACT:("overlapping" AND ("assemblies" OR "memories" OR "engrams")) AND ABSTRACT:("spiking" OR "integrate-and-fire") | 2 | same as 7 |
| 13 | ABSTRACT:("heterosynaptic" AND ("CA3") AND ("recurrent") AND "plasticity") | 1 | no (McMahon 2002, perforant path) |
| 14 | ABSTRACT:("CA3" AND "plateau" AND ("recurrent synapses" OR "CA3-CA3" OR "associational")) | 1 | no (1991 interictal spikes) |
| 15 | ABSTRACT:("overlap" AND "engram" AND "spiking" AND "model") | 1 | partly (Kania 2026 preprint, not read) |
| 16 | ABSTRACT:("memory interference" AND "spiking neural network" AND ("synaptic plasticity")) | 0 | no |
| 17 | ABSTRACT:("capacity" AND "overlapping" AND "attractor" AND "spiking" AND "plasticity" AND "hippocamp") | 0 | no |

### 7.2 OpenAlex topic queries (18)

| # | Exact search string | Count | Useful |
|---|---|---|---|
| 1 | tag-trigger-consolidate synaptic tagging spiking network model | 1973 | yes (Clopath 2008, Barrett 2009, Lehr 2022, Luboeinski 2021) |
| 2 | synaptic tagging and capture model memory overlap interference neural network | 2032 | yes (Luboeinski) |
| 3 | organization and priming of long-term memory representations two-phase plasticity overlapping assemblies | 512 | yes (Luboeinski and Tetzlaff 2022) |
| 4 | overlapping cell assemblies spiking network synaptic plasticity heterosynaptic interference | 172 | yes (Litwin-Kumar 2014, Hiratani 2014 title only) |
| 5 | eligibility trace spiking neural network input specific plasticity memory interference | 302 | no (engineering SNN papers) |
| 6 | BTSP binary synapses content addressable memory overlapping patterns interference | 8 | yes (Wu and Maass, Guanchun Li 2026, Auer 2026) |
| 7 | CA3 recurrent network plasticity partial cue pattern completion overlapping memories spiking | 298 | yes (Mishra 2016, Kim and Kim, de Almeida) |
| 8 | Bayesian Hebbian BCPNN spiking associative memory palimpsest overlapping | 6 | titles only |
| 9 | dendritic spike plasticity recurrent spiking network memory overlap synaptic clustering model | 2307 | titles only (Bono 2017) |
| 10 | memory linking overlapping engrams neuronal excitability model dendrites | 705 | yes (Delamare 2024) |
| 11 | spike triplet interactions assemblies emergence connectivity overlap | 300 | yes (Manz 2023, Yang 2025, Ocker 2018 title only) |
| 12 | shared concept cells overlapping memory engrams theory | 1089 | yes (Gastaldi 2021) |
| 13 | dynamic and selective engrams emerge with memory consolidation | 2056 | yes (Tome 2024) |
| 14 | structural plasticity firing rate homeostasis associative memory spiking overlapping | 2504 | titles only (Deger 2017, Chua 2017) |
| 15 | synaptic scaling and STDP spiking network memory assembly stability overlapping assemblies | 553 | yes (Manz, Yang again) |
| 16 | plateau potential gated plasticity recurrent spiking network CA3 place cells memory | 296 | yes (Brandalise 2016; Kurth 2026 preprint title only) |
| 17 | heterosynaptic competition synaptic resources normalization associative memory interference model | 34 | no (Chen 2013 title only) |
| 18 | BTSP spiking network model hippocampus place field formation recurrent | 65 | titles (Yu 2025 preprint, Pedrosa 2020 not read) |

An earlier run of the first four OpenAlex strings crashed on a print encoding error after query 4 began; query 4 was rerun (counts above are from the successful runs).

### 7.3 Title and identifier lookups and full-text fetches

- Europe PMC title lookups (one hit each unless noted): Plateau-gated one-shot plasticity (1, preprint PPR1317671); Organization and Priming (1, preprint only); Formation and maintenance of neuronal assemblies (1, no PMC); Tag-trigger-consolidation (1); State based model of LTP and STC (1); Neuromodulator-dependent STC (1); Population sparseness determines strength of Hebbian plasticity (2); Intrinsic Neural Excitability Biases Allocation and Overlap (1); Memory consolidation and improvement by STC (2); Purely STDP-based assembly dynamics (2); Causal Spike Timing-Dependent Plasticity Prevents Assembly Fusion (1, preprint PPR966835); When shared concept cells support associations (2); Training and Spontaneous Reinforcement of Neuronal Assemblies (2); Dynamic and selective engrams (2); Dendritic NMDA spikes are necessary for timing-dependent associative LTP (1); Spike-history gating of plateau potentials (1, preprint). All useful as identifiers.
- Europe PMC `fullTextXML`: PMC10484462 (ok), PMC12244581 (ok, local copy also read), PMC9588040 (ok), PMC11112642 (ok), PMC13390959 (ok), PMC2603667 (ok), PMC2596310 (ok), PMC10124856 (ok), PMC8754331 (ok), PMC10917686 (ok), PMC5116082 (ok), PMC4411307 (ok). Not usable: PMC4162150 (a guessed id, 150 bytes, not used), PPR1317671 and PPR312353 (HTTP 500 in the body, as warned by the skill); MED/25395015 (no PMC record).
- Europe PMC `search` by EXT_ID for the Madar 2025 and Litwin-Kumar abstracts: 1 hit each, used.
- OpenAlex `works/doi:` abstract fetches for Yang 2025 (used) and Litwin-Kumar 2014 (used) and a locations check for Yang (OA copy on arXiv/bioRxiv).
- arXiv API: `all:%22assembly+fusion%22+AND+all:STDP` returned an empty feed; `all:STDP+AND+all:assemblies+AND+all:fusion` returned 1 (2501.09296v1); PDF fetched and converted with pdftotext.
- bioRxiv: API `details/biorxiv/10.64898/2026.09.04.749460` (1 record) and the full-text HTML page (read for Guanchun Li 2026).
- Local files read: Li2024_Cell_full.txt, s41467-024-55563-6.txt (Wu and Maass), Kim_Kim_2025 text, elife-73046-v3.txt, Dissertation_Luboeinski.txt; facts.csv grepped first (F0008 to F0014, F0178, F0248, F0353, F0367 to F0375, F0393 to F0398, F1338 to F1363, F1545 to F1552, F1618 to F1634).
- Prior audits read as instructed: tiny_models_check, fo_origin, working_examples_design_note, branch_capture, salience_capture, consolidation, false_recruitment.

## 8. Facts added

F1635 to F1656 (22 rows): Li 2024 window and rule (F1635 to F1639), Wu and Maass (F1640 to F1643), Li and Roxin (F1644), Yang (F1645, F1646), Manz (F1647), Luboeinski and Tetzlaff (F1648), Gastaldi (F1649), Milstein reading (F1650), Brandalise (F1651), Zenke reading (F1652), Tome (F1653), Auer (F1654), NOT FOUND rows (F1655, F1656). F0014 stays as filed; F1635 is the full-text check of its binary-rule window.
