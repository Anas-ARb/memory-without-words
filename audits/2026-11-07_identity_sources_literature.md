# Where could memory identity come from without labels? Literature study (2026-11-07)

Literature only. No code, no run, no facts.csv edit (candidate new rows listed at the end). No .env or secret read. No email or personal detail sent to any service (generic client, no Unpaywall).

Read first: local_selection_literature, local_rule_design, dg_clamp_literature, encoding_gating_dg_literature, dg_switch_alloc_check, gating_dg_check, and the existing 2026-11-04 dendritic, 2026-11-04 consolidation, 2026-11-05 salience and 2026-11-03 engram-salience audits (not repeated; cited by fact id).

Tags. VERIFIED = I read it in the abstract (via Europe PMC record) or it is an existing VERIFIED fact row. UNVERIFIED = from memory or a secondary source; do not build on it. NOTE: the page reader returns paraphrases of abstracts, and the new abstracts below carried almost no numbers, so every NEW number here is UNVERIFIED unless a fact id is given.

## Bottom line (read first)

1. No family, as published, is shown to separate two memories that are encoded at the SAME time and place. All the separation evidence found is between events that differ in their input (DG, Leutgeb 2007), in time by hours to days (CREB/excitability, Cai 2016, Rashid 2016), or in task (branches, Cichon and Gan 2015). Our failure case (same visit, overlapping plateaus) is the one case none of them measures.
2. Family 2 (slow cell-level tag) is the wrong sign for our case: the best-measured result is that events close in time are stored in OVERLAPPING cells (Cai 2016, Rashid 2016, both VERIFIED at abstract level). It links, it does not separate. It can only help if a fast, post-recruitment excitability drop is added (not found in the literature, see 2.4).
3. Family 1 (DG) separates exactly as much as the input to DG differs. In our model DG is driven by EC place input (cpm/circuit.py, Populations line). If two same-visit memories share the same EC place drive to DG, DG cannot tell them apart. Whether the per-memory event input also reaches DG is the single fact that decides this family, and it is readable in code, not in the literature.
4. Family 3 splits in two. (3a) Branch compartmentalisation has the best direct evidence of keeping co-learned items apart (Cichon and Gan 2015: tasks go to different branches, and the same branch causes interference), but it separates by WHICH BRANCH a plateau lands on, which needs a branch state variable that does not exist in our point-neuron CA3. (3b) An external index (Teyler and DiScenna 1986) moves identity out of CA3 into a second layer; it is a storage-layout change, not a local rule.
5. Cheapest informative step: two read-only checks on existing logs and code (section "Tests") before any run: (T1) are same-visit memories' DG/EC drive sets different or identical; (T2) do own-memory cells show a finer-scale synchrony (a few ms) than other-memory cells in a small logger run. Both can kill a family at about 0 EUR.

## Context numbers from our own logs and facts (for the tests)

- Oracle precision 0.93 (recruited 0.524) vs no gate 0.333. Local timing/history rules keep same-memory raises 71% and same-visit other-memory raises 71% (local_rule_design step 1a). 82% of strong inputs onto false cells were made in OTHER visits, 15% for true cells (HANDOFF, FO). False cells are other memories' core cells (636 of 636, FC).
- Visit structure in keep.json: each event = {place, groups (memory ids), day}; cores are fixed sets of 219 or 358 cells (A and B halves) per memory in results/s12/*_keep.npz. So identity exists in the world, just not in any CA3 variable.
- Our DG is not a detonator: 20 mossy inputs per CA3 cell, weight 25 gives 4.06 mV peak PSP, about 4 coincident granule spikes needed from rest; 3.25% of granule cells active; P(CA3 fires) 0.157 with one active DG input vs 0.084 without (dg_switch_alloc_check, DERIVED).

---

## Family 1: DG event separation (sparse, distinct CA3 subsets per event)

**Mechanism.** Entorhinal input is expanded onto about 10 times more granule cells and sparsened by inhibition, so two inputs that differ a little give nearly disjoint granule-cell sets (pattern separation). Each active granule cell reaches about 11 to 15 CA3 pyramids through large mossy terminals (F1269), and a short burst from one granule cell can fire its CA3 targets (detonator). Cells that received the same mossy burst therefore share a cause and a time.

**Key numbers.**
| Quantity | Value | Source | Tag |
|---|---|---|---|
| Mossy synapses per CA3 cell | 46 | Treves and Rolls 1992 (F0272) | VERIFIED (fact row) |
| Granule cells active in vivo | 27 of 190 (about 14%), authors say overestimate | Diamantaki 2016 (F1277) | VERIFIED |
| Single granule spike drives CA3? | Generally fails; trains succeed (in vivo) | Henze, Wittner, Buzsaki 2002 (F1272) | ABSTRACT-ONLY |
| Unitary MF EPSP fires CA3? | No under control; yes after post-tetanic potentiation for "tens of seconds" | Vyleta, Borges-Merjane, Jonas 2016 eLife 5:e17977 | VERIFIED (abstract); no numbers in abstract |
| Separation by DG vs CA3 | Small shape changes alter DG firing patterns; larger changes recruit new CA3 cells but not new DG cells | Leutgeb, Leutgeb, Moser, Moser 2007 Science 315:961 | VERIFIED (abstract) |
| Fully separated patterns | more than 85% of 1,000 patterns (GCL 800 or 400) | Kim and Kim 2025 (F1685) | VERIFIED |
| Mossy-driven inhibition selects survivors; selectivity falls with engram overlap | qualitative, Fig 2D | Kim and Kim 2025 (F1354) | VERIFIED |
| DG on vs off, CA3 overlap | 0.16 vs 0.36 at input similarity 0.6; 0.33 vs 0.61 at 0.8 | Aguiar 2006 thesis (dg_switch_alloc_check A1) | FIGURE-READ |
| Recall falls as DG activity rises | 0.975 to 0.51 (DG 0.22 to 0.26) | Kamijo 2026 (F1687) | VERIFIED (preprint) |

**Separates events that overlap IN TIME?** UNKNOWN, and structurally doubtful. Every measurement above separates events with DIFFERENT input (different shape, different pattern). I found no measurement of two simultaneous memories with the same place input separated by DG. DG separation is a function of input difference; it carries event identity only if the event identity is in the input to DG. One related time-based idea: continuous neurogenesis gives a drifting young-cell population that could time-stamp memories (Aimone, Wiles, Gage 2006 Nat Neurosci 9:723, VERIFIED abstract, proposal only, no numbers). That is a slow tag (family 2 in effect) and again links memories close in time.

**Working computational example.** Kim and Kim 2025 (spiking CA3, 800 granule cells to CA3, p 0.0125 to E, 0.025 to I, encoding only; F1349, F1354) is the closest: mossy-driven interneurons suppress most pyramids and the survivors form the engram, reading identity from the mossy pattern. Chua and Tan 2017 and Aguiar 2006 are in dg_clamp_literature. None tests two memories in one visit.

**What our model would need.** (a) DG granule cells must receive the per-memory event input, not only the place input (check first, test T1). (b) A local read-out of "driven by the same mossy source": there is none at a CA3 to CA3 synapse unless the shared drive makes the pair fire within a few ms of each other (see T2). (c) Cost if (a) holds: moderate, about the size of the existing DG build; if it does not hold, a new EC to DG event pathway plus rerun of all DG-dependent gates.

**Falsifiable test.**
- T1 (code and logs, 0 EUR, minutes): for each visit with two or more memories, compute the Jaccard overlap of the granule-cell sets active in the 300 ms probe for same-visit memories, vs the Jaccard for two cues of the SAME memory. Needs either the EC/DG rate construction in cpm/circuit.py and a0/runner.py `_cues`, or a short logger run (one visit, DG spikes kept).
- Kill: same-visit different-memory Jaccard above half the same-memory Jaccard (DG sets not separated) means DG carries no memory identity in this model. Support: different-memory Jaccard below 0.2 while same-memory above 0.6.

---

## Family 2: slow cell-level tag (CREB / excitability allocation, synaptic tagging and capture)

**Mechanism.** Cells that are more excitable, or have more CREB, at the time of learning win the competition to join the trace (Han 2007; Zhou 2009; Yiu 2014). The raised excitability decays over hours, so a second event inside that window recruits the same cells, which links the two memories (Cai 2016, Rashid 2016). Synaptic tagging and capture is the synapse-level counterpart: a tag set by early LTP lasts under 3 h and captures plasticity proteins made for another strong event (Frey and Morris 1997, F0231/F0612).

**Key numbers.**
| Quantity | Value | Source | Tag |
|---|---|---|---|
| CREB-high LA neurons are recruited into a fear trace; silencing them during training impairs memory, silencing equal numbers of random cells does not | qualitative | Han 2007 Science 316:457; Zhou 2009 Nat Neurosci 12:1438 | VERIFIED (abstract) |
| Excitability alone biases recruitment (immediately before training) | qualitative | Yiu 2014 Neuron 83:722 | VERIFIED (abstract) |
| CREB overexpression in a random subset of DG cells biases engram recruitment; silencing 5 min after training disrupts memory, 24 h after does not | 5 min vs 24 h | Park 2016 Neuropsychopharmacology (PMID 27187069) | VERIFIED (abstract) |
| Two contexts within a day share more CA1 cells than contexts a week apart; aged mice (lower CA1 excitability) do not link | same day vs 7 d | Cai 2016 Nature 534:115 | VERIFIED (abstract); the "within about 5 h" window is UNVERIFIED here |
| Two fear events close in time are stored in overlapping populations, far apart in non-overlapping | window about 6 h | Rashid 2016 Science 353:383 | VERIFIED (abstract, direction); the 6 h value is UNVERIFIED |
| Tag lifetime | under 3 h | Frey and Morris 1997 (F0231) | ABSTRACT-ONLY |
| Weak-before-strong capture window | 5 min or 1 h works; 2 h and 4 h weaker or none | Frey and Morris 1998 (F1405) | ABSTRACT-ONLY |
| Tag and PRP half-life | minutes to a few hours; LFS 5 min after early LTP resets the tag | Sajikumar and Frey 2004 (F1406) | review statement |
| Capture is branch-local | same branch barely detectable at 70 um; sister branch none at 50 um or more | Govindarajan 2011 (F1409) | VERIFIED |
| Model: local (branch) PRPs make clusters of 3 to 5 synapses in a few branches; somatic PRPs, 2 to 3 widely distributed; tuned to about 30% coding neurons | | Kastellakis, Silva, Poirazi 2016 Cell Rep 17:1491 (F1447) | VERIFIED, generic network, not CA3 |

**Separates events that overlap IN TIME?** NO, by the direction of the data. The best-measured effect of a slow excitability tag is to put events close in time into the SAME cells (Cai 2016, Rashid 2016, Cho 2022 shows an excitability-independent route for a repeated event). Our same-visit memories are the extreme case: tag-based allocation would give them the same winner cells, which is what produces our false cells (other memories' cores). Han 2007's competition does pick a subset per event, but it picks the same high-CREB subset each time inside the window.

**2.4 What could still use it.** A tag as a slow selector across VISITS (82% of false-cell strong inputs were made in other visits, FO) is plausible: a cell's raised excitability for hours after a plateau could mark that its plateau belongs to a recent event, and tag decay (under 3 h, F0231) would let old-visit synapses lapse. This addresses the other-visit part only, not the same-visit part. A post-recruitment refractory drop in excitability (so a cell already in memory 1 sits out memory 2 in the same visit) is the form that would separate same-time events; I found no measurement of it in hippocampal engram work (search: Europe PMC titles on allocation and linking; NOT FOUND, a search cannot prove absence). Nearest: spike-frequency adaptation and the AHP, which last about seconds, not minutes (UNVERIFIED, from memory).

**Working computational example.** Kastellakis 2016 (above) implements both somatic CREB-like excitability and branch-local PRPs, spiking-style network with dendrites; settings in F1447. Cai-lab linking was modelled as shared excitability in the same paper's lineage (UNVERIFIED which). No CA3 completion model with it.

**What our model would need.** A slow per-cell excitability variable e_i (tau about 1 to 6 h) raised by a plateau, read by the plateau/threshold of that cell. Cost: small (one array, one equation), and the existing capture/tag state (capture p 0.30, tau 42 d) already gives a synapse tag. Overall small, but it solves other-visit not same-visit.

**Falsifiable tests.**
- T3 (existing logs, 0 EUR): per cell, compute a recent-plateau trace (exponential, tau 3 h) at the time of each raise; check whether it ranks own-memory raises above same-visit other-memory raises. Prediction from the literature: AUC about 0.5 within a visit (both memories raise the same cells' traces), above 0.5 only across visits. Kill: within-visit AUC under 0.6. local_est.py already holds plateau history; this is the "plateau-history rules" row in local_rule_design, which kept other raises at the same rate, so T3 is already half-answered (expected result: killed for same-visit).
- T4 (needs a small run): add the refractory excitability drop and test on a same-visit pair; kill if own-memory raise retention falls as much as other-memory retention.

---

## Family 3: a different storage layout

### 3a. Dendritic-branch compartmentalisation

**Mechanism.** A plateau/dendritic spike plus clustered, co-active synapses on one branch strengthens those spines and that branch's coupling to the soma, branch by branch. Items active together in time but arriving on different branches stay in separate synaptic clusters; items on the same branch interfere.

**Key numbers.**
| Quantity | Value | Source | Tag |
|---|---|---|---|
| Different motor tasks trigger Ca spikes on different apical tuft branches; with SOM interneurons inactivated tasks often hit the same branches and spines strengthened in task 1 are weakened if active seconds before task-2 spikes | qualitative | Cichon and Gan 2015 Nature 520:180 | VERIFIED (abstract) |
| Branch strength potentiation (dendritic spike to soma coupling, NMDAR and Kv4.2 dependent) | qualitative | Losonczy, Makara, Magee 2008 Nature 452:436 (F1451) | VERIFIED (abstract) |
| Dendritic spike thresholds | about 20 inputs within about 6 ms on one oblique branch | Losonczy and Magee 2006 (F0591, F1039) | VERIFIED (fact) |
| Clusters at about 20 um; co-active assemblets 2 to 12 synapses under 10 um apart | | Kastellakis and Poirazi review (F1448) | VERIFIED (fact) |
| Single-spine tagging is branch-local (70 um, 50 um) | | Govindarajan 2011 (F1409) | VERIFIED |
| Capacity with thresholded subunits | much larger | Poirazi and Mel 2001 (F1454) | VERIFIED |
| Branch spike prevalence at first in-field firing | 0.80 +- 0.07 (n 17) | Sheffield, Adoff, Dombeck 2017 (F0110) | VERIFIED |
| Our mapping: own-core inputs per branch if random over 8 branches | 2.1 to 3.6 | F1457 (MINE) | DERIVED |

**Separates events that overlap IN TIME?** UNKNOWN for same-time. Cichon and Gan show separation of tasks learned in different sessions, and show that the separation depends on inhibition (SOM) steering plateaus to different branches. They do not test two simultaneous events. A same-time test would need the two memories' inputs to land on different branches by chance or by structure; with 8 branches and random contacts, two memories collide on any branch with probability that is high at our cluster sizes (F1457: 2.1 to 3.6 own-core contacts per branch, so each branch holds several memories). So branches reduce, but do not remove, mixing (reasoned, MINE).

**Working computational examples.** Legenstein and Maass 2011 (branch strength; strongest initially active branch wins; F1445), Kaifosh and Losonczy 2016 (two-compartment recall rule, CA3, F1446), Kastellakis 2016 (F1447), Bono and Clopath 2017 Nat Commun 8:706 (dendritic-spike plasticity in network models, adding dendrites prolongs memory retention; VERIFIED abstract, no numbers). Your own plan is in 2026-11-05_dendritic_design_proposal.md; this study adds that identity must come from branch assignment, which that plan treats as capacity.

**What our model would need.** Each CA3 cell gets B branches (state: per-synapse branch id, per-branch plateau/strength), plateau becomes branch-local (a plateau on branch b potentiates only synapses on b that were active), and a branch competition rule (SOM-like: one memory's plateau suppresses others on the same cell). Cost: large (new compartment variable in the kernel, speed rules require bit identity and owner approval), the heaviest option.

**Falsifiable test.**
- T5 (existing logs): from `s3_pre`, `s3_post` and `visit_counts`, assign each synapse a random branch (8 branches, seeded) and count, per false cell, how many distinct own-core and other-core pre cells land on its busiest branch. If branch assignment alone cannot split memories (other-memory inputs share the cluster branch with own inputs more than 50% of the time at random), the family needs a structural rule beyond chance. Kill: expected separated share under random branches below about 25% (reasoned with F1457 numbers, MINE).
- T6 (small run): single-cell plateau/branch toy with two same-time input sets; kill if with SOM-like competition both sets still end on one branch in more than 30% of trials.

### 3b. Separate index (hippocampus indexes cortex; CA3 stores index, not content)

**Mechanism.** Teyler and DiScenna 1986 (VERIFIED abstract): the hippocampus holds an index of the neocortical areas activated by an experience; each event gets its own distinct index, LTP is the mechanism, reactivating the index reactivates the cortical pattern. Identity then lives in the index layer (an event code: CA1/EC output cells or DG-tagged engram cells), and CA3 recurrent storage holds only pointers.

**Key numbers.** None usable for our case. Engram-cell evidence is that artificially reactivating DG or CA1 tagged cells can recall a memory (Liu 2012 Nature, Ramirez 2013 Science, UNVERIFIED here), and that engram cells connect preferentially to each other (Ryan 2015, UNVERIFIED). No source gives overlap numbers for two memories in one visit.

**Separates events overlapping IN TIME?** UNKNOWN. By design the index is per-event, but the theory is qualitative.

**Working example.** Hippocampal indexing is built into complementary-learning-system models (rate-based; settings not checked, UNVERIFIED). I found no spiking CA3 model that stores two co-occurring memories by an explicit index and counts false cells.

**What our model would need.** A second population (index cells) whose plateau is forced per event, with CA3-to-index and index-to-CA3 plastic synapses; recall read through the index. This is a new circuit, and it moves the problem (what gives each event its index cell?) to the allocation rule of the index layer, which is again family 1 or 2.

**Test.** T7: with logs only, check whether event co-occurrence graph (memories sharing a visit) is a clique per visit. If yes, an index per visit is trivially identity but only per visit, not per memory. Kill: if the model's own definition of "memory" within a visit has no feature that an index layer could receive (no per-memory input), the family reduces to family 1's T1.

Sequence or chain storage (not a main family): ordering the two same-visit memories in time (one after the other) would give a time key, but local_rule_design shows both overlap within the 300 ms plateau; a chain needs the memories to be sequenced across theta cycles, which is outside the current model (UNVERIFIED if worth testing).

---

## Ranked table

| Rank | Family | Separates same-time events? | Cost to build | Test before any run |
|---|---|---|---|---|
| 1 | 1. DG event separation, conditional on per-memory input to DG, plus a few-ms synchrony readout | UNKNOWN. Leutgeb 2007 separates events with different input only; no same-input, same-time test found | Low to moderate if the event input already reaches DG; moderate otherwise | T1 (DG/EC set Jaccard, same-visit vs same-memory, code and a one-visit logger run) and T2 (spike synchrony within 5 ms, own vs other memory) |
| 2 | 3a. Branch compartmentalisation (with SOM-like competition) | UNKNOWN for same time. Different tasks go to different branches (Cichon and Gan 2015), same branch gives interference | Large (kernel change, needs owner approval) | T5 on existing logs (random-branch split), then T6 toy |
| 3 | 2. Slow tag (CREB, excitability, STC) | NO by direction: events close in time share cells (Cai 2016, Rashid 2016). Works only across visits | Small | T3 on existing logs (expected kill within a visit; useful across visits) |
| 4 | 3b. External index layer | UNKNOWN, qualitative theory only (Teyler and DiScenna 1986) | Large (new population) and shifts the allocation problem | T7 (does any per-memory feature exist for an index to receive) |

Recommended order: T1, then T3 and T5 together (both log-only), then T2 if T1 shows DG sets differ. A family that fails its test does not need a run. If T1 and T3 both die, the remaining source of identity is the event input itself (set-2 event input plus burst threshold, already flagged in HANDOFF as bounded and needing a model change).

## Candidate fact rows to add (not added; owner or the next step adds them)

Vyleta 2016 eLife 5:e17977 (detonation after post-tetanic potentiation, tens of seconds, VERIFIED abstract); Leutgeb 2007 Science 315:961 (DG recombines, CA3 recruits new cells, VERIFIED abstract); Cichon and Gan 2015 Nature 520:180 (branch-specific spikes by task, same-branch interference, VERIFIED abstract); Cai 2016 Nature 534:115 and Rashid 2016 Science 353:383 (close-in-time events overlap; 5 h and 6 h values UNVERIFIED); Park 2016 Neuropsychopharmacology (CREB DG, 5 min vs 24 h, VERIFIED abstract); Teyler and DiScenna 1986 Behav Neurosci 100:147 (VERIFIED abstract); Aimone 2006 Nat Neurosci 9:723; Rubin 2015 eLife 4:e12247 (CA1 ensembles time-stamp events on a scale of days: events close in time share a timestamp even across contexts, VERIFIED abstract); Bono and Clopath 2017 Nat Commun 8:706.

## What I could not read

Full texts of Cai 2016, Rashid 2016, Yiu 2014, Han 2007, Cichon and Gan 2015 (paywalled, abstract digests only); Semantic Scholar and OpenAlex returned HTTP 429, so only Europe PMC was used. No number about co-occurring same-time memories was found in any source, and a search cannot prove it does not exist.
