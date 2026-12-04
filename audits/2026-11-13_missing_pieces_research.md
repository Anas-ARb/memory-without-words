# Item 50: missing pieces that keep a completed CA3 memory from firing at the wrong place (research only, nothing built)

Written 2026-11-13 by agent (Sonnet, Item 50). Web reading only. No downloads, no accounts, no email sent. facts/facts.csv not edited (new rows are at the end for the main agent to merge).

Tags: VERIFIED = full text read. ABSTRACT-ONLY = abstract or search summary only. [MODEL-ASSUMPTION] = my inference, not from a source. "Partial full text" = the fetch tool returned only the first part of the article (stated each time).

## 0. Where we start (from our own files, not new research)

- se = the 47b/47c gate token `hard:p5:g6:se` (a0/dgt.py). It waives the C2 argmax rule for raises inside the same engram. Result (47c, 9 seeds): recruited 0.532 to 0.662 (up on 9 of 9), strict 0.923, but G2 in range on only 12 of 18 memory-seeds (line: 15 of 18).
- Item 48: more global CA3i to CA3 weight (6.25) brought the CA3 rate back to reference (-0.4%) and G2 still stayed high (mean 1.103, 8 of 12 in range). So the spread is not a mean-rate effect.
- Item 14d (AGENT_LOG 2026-11-08): danger-core G2 rises with the core's gain (3.4: 0.59 to 0.71; 5.0: 0.84 to 0.90; 6.6: 1.06 to 1.20). The extra firing is spread over many places, not one shared place. Shared cells carry most of it, equally in passing and failing cases. Reading there: the core is too excitable overall.
- Items 45b, 45c, 45d (learned E to I, then lateral I to E with a floor): CLOSED. 45c shut CA3 down (recruited 0.53 to 0.09). 45d stopped by a tripwire. So "per-assembly learned inhibition built from window co-activity rules" has already failed here.
- Items 42a and 43a: DG is closed as a lever.
- Facts already in the library that this report builds on: F0121, F0202 (Guzman), F0311, F0115 (Wu and Maass), F0319, F1046 (Luboeinski and Tetzlaff), F0125 (about 10 own-ensemble inputs), F0033 to F0036, F0154, F0155 (Mizuseki rates), F0577 (CA3 18% vs CA1 35% sparsity), F0334 (carbachol suppression), F0375, F0372, F0854, F0371, F1171 (heterosynaptic), F0526, F0333, F0524 (feedback inhibition models), F0786, F0798, F0775 (CA3 NMDA and block studies), F1366, F1783 to F1786 (CA3 coherent under mismatch), F1125, F1126, F1135, F0604, F0605 (CA1 plateau and inhibition).

---

## Question (a): which regions and mechanisms stop a completed CA3 memory firing at the wrong place

### a1. DG pattern separation (upstream, sets how different two memories' cores are)
- Rolls 2013 (VERIFIED, full text PDF read, Front Syst Neurosci 7:74, doi:10.3389/fnsys.2013.00074): five factors separate patterns. They are the sparse mossy fibre contacts (about 46 per CA3 cell) that dominate CA3 firing, expansion recoding (1,000,000 granule cells vs 300,000 CA3 cells in rat), sparse granule firing, CA3 sparseness, and neurogenesis. Effect: the CA3 set for each event is close to random, so overlap between memories stays low (p. 8 to 9, section "Pattern separation").
- Neunuebel and Knierim 2014 (F1783 to F1786): CA3 stays coherent under cue mismatch while DG decorrelates above 90 degrees. DG separates, CA3 does not.
- For us: DG is closed (Items 42a, 43a). It cannot be the missing piece. [MODEL-ASSUMPTION]

### a2. CA3 recurrent weight structure (what is stored)
- Rolls 2013 (VERIFIED, p. 4): efficient storage in an associative net needs heterosynaptic LTD as well as LTP (cites Rolls and Treves 1990, Treves and Rolls 1991). Capacity p_max = C_RC [a ln(1/a)] k, with k about 0.2 to 0.3, C_RC = 12,000 recurrent synapses per cell, a = 0.02 giving about 36,000 patterns. Retrieval is possible from a fraction of the stored set.
- Field 2020 (F0375, VERIFIED): a strongly active cell depresses its largest unpaired inputs by -21.7 +- 4.1% after 15 to 20 min. This is the measured form of heterosynaptic depression. Royer and Pare 2003 (F0371, ABSTRACT-ONLY, amygdala): total weight barely changes when one input is potentiated. Our earlier audit (2026-11-03_sum_normalisation_literature.md) found NO support for strict per-cell sum conservation at hippocampal synapses. So the supported version is "depress the biggest unpaired inputs of a strongly driven cell", not "keep the sum exactly".
- Ecker 2022 (partial full text, first 100,000 characters; eLife 11:e71850, PMID 35040779): learned PC-PC matrix has few strong (> 1 nS) synapses near the diagonal on a weak background. Binarising the weights but keeping their structure kept replay and ripples. Column-shuffling them removed replay (Fig. 6A to F). The structure, not the exact value, carries the memory.

### a3. Inhibition: global vs per-assembly
- Global feedback inhibition bounds activity. Hasselmo, Schnell and Barkai 1995 (ABSTRACT-ONLY, J Neurosci 15:5249, PMC6577857): recurrent excitation is strong enough for runaway activity and runaway synaptic change. Feedback inhibition keeps both bounded during recall and learning. Ecker 2022 (partial full text): global feedback inhibition makes forward and backward replay compete and one sequence dies out (Section 2-2).
- Treves and Rolls style analysis (search summary only): threshold and inhibition mainly set mean activity and have a minor effect on the coding properties. That matches our Item 48 finding in reverse: a mean-rate fix does not fix a coding (memory-specific) problem.
- Per-assembly or local inhibition: Kim and Kim 2025 (per audits/2026-11-11_ca3_selective_inhibition_research.md, VERIFIED in Methods and Results by that audit, not re-read today): E to I plasticity on top of E to E gives winner selection about 90% vs about 60% (equal cues), about 70% vs about 30% (overlap 0.1). Caveats there: the metric is which engram wins, not how much of an engram is recruited, and winners fire at 80 to 120 Hz. Vogels et al 2011 (ABSTRACT-ONLY, Science 334:1569, doi:10.1126/science.1211095): inhibitory plasticity keeps each cell's excitation and inhibition balanced, and stored patterns can sit hidden in the background and be reactivated by an external cue. This is "inhibition follows each cell's own excitation", which is different from our window rules in 45c and 45d.
- Our 45c and 45d window rules failed (CA3 collapse). They are not a test of the Vogels idea. [MODEL-ASSUMPTION]

### a4. CA1 mismatch and novelty (comparison of prediction with input)
- Duncan, Ketz, Inati, Davachi 2012 (ABSTRACT-ONLY, search summary, Hippocampus, doi:10.1002/hipo.20933 as returned by the search): in human high-resolution fMRI, CA1 tracked the number of changes in a probe more than any other subfield. CA1 looks like a match/mismatch detector.
- Berteau and Bullock 2020 (search summary only, J Neurophysiol): simulation where M-currents and memory-based CA3 input let single CA1 cells detect mismatch with EC3 input.
- Rodent: Karlsson and Frank 2008 (F0378, F1096): CA1, not CA3, doubles its spikes in novelty. Larkin 2014 (F0425): no novelty effect on CA3 rate. Bittner 2015 (F1135) and Priestley 2022 (F0604): EC3-driven plateaus form fields in novel contexts. Grienberger 2017 (F1126) and Milstein 2015 (F1125): CA1 inhibition limits out-of-field excitation and dendritic spikes.
- Important for our guard: CA1 sits downstream of CA3. A CA1 comparator changes what is read out. It does NOT change how much the CA3 core fires at a wrong place, which is what G2 measures. [MODEL-ASSUMPTION, follows from the circuit order]. It matters for the owner's wider picture (novelty signal), not for G2.

### a5. CA3 NMDA and mossy fibre detonator or teacher roles
- Vyleta, Borges-Merjane, Jonas 2016 (VERIFIED, full text read, eLife 5:e17977, PMC5079747): one unitary MF EPSP is 9.6 +- 2.4 mV and fires the CA3 cell with probability 0.12 +- 0.08. After 100 stimuli at 100 Hz (PTP) the first-spike probability is 0.71 +- 0.18 at peak and 0.51 +- 0.16 over 22 to 122 s (decay tau 67 s). A CA3 cell gets about 50 granule cell inputs, and each granule cell reaches about 15 CA3 cells. Feedforward inhibition is predicted at 3.7 ms, later than the 3.1 ms spike onset, so it does not stop detonation but may limit bursts. The paper does not use the word "teacher" and does not test storage or recall.
- Rolls 2013 (VERIFIED, p. 8 to 9): MF input is needed for learning, not for recall (prediction; supported by Lassalle et al 2000, cited there). The perforant path alone is too weak to drive firing, and the recurrent collaterals dominate the dynamics. PP input gives generalisation from a partial cue, then the recurrent net completes (recall signal grows with the square root of the number of PP synapses, Treves and Rolls 1992 Eq 17).
- NMDA: Nakazawa 2002 (F0775: MF LTP spared 265 vs 259% of baseline), Nakashiba 2008 (F0798), Fellini 2009 (F0786, ABSTRACT-ONLY): CA3 NMDA receptors are needed for completion from partial cues and for one-trial learning, not for standard learning. This is evidence that completion depends on a coincidence (NMDA) step. [MODEL-ASSUMPTION: that this step also keeps the core silent at wrong places; no paper tested it.]

### a6. Neuromodulation (encoding vs retrieval switch)
- ACh: Hasselmo, Schnell, Barkai 1995 (ABSTRACT-ONLY): ACh suppresses the recurrent (association fibre) synapses in stratum radiatum and sets how much CA3 activity follows new input vs stored patterns. Hasselmo and Schnell 1994 (F0334, ABSTRACT-ONLY): carbachol 100 uM suppresses to 89.1% (s. radiatum, i.e. 11% less) vs 40.1% (s. lacunosum-moleculare). Rolls 2013 (VERIFIED, p. 9): ACh turns down RC efficacy so that MF input dominates during learning, and may also raise RC LTP.
- A 2004 fear-conditioning test of this idea found physostigmine disrupted retrieval but not encoding (search summary only, source not opened). Not used as a fact.
- DA and NE: I did not find a source with numbers for CA3 in these queries (not found with the 14 queries listed). Not used.

---

## Question (b): the numbers

| Quantity | Value | Source | Tag |
|---|---|---|---|
| CA3 recurrent synapses per cell (rat) | 12,000; dilution 12,000 / 300,000 = 0.04 | Rolls 2013, p. 4 and Fig 2 | VERIFIED |
| MF synapses per CA3 cell | about 46 (F0272); granule cells per CA3 cell about 50 | Rolls 2013; Vyleta 2016 | VERIFIED |
| PP synapses per CA3 cell | 3,600 (F0149) | Rolls 2013 | VERIFIED |
| Capacity law | p_max = C_RC [a ln(1/a)] k, k 0.2 to 0.3; 12,000, a 0.02 gives about 36,000 | Rolls 2013 p. 4 | VERIFIED |
| CA3 population sparseness | CA3 18% vs CA1 35% (Arc, F0577); Rolls quotes a 0.33 for CA3 place cells in a familiar open setting | Vazdarjanova and Guzowski 2004; Rolls 2013 | VERIFIED (F0577); a = 0.02 in the capacity example is a MODEL-ASSUMPTION value used by Rolls |
| Guzman 2016 model | 330,000 cells, p = 3% (robust), 1.5% impaired, 1% abolished; f 0.001 (330 active); f 0.002 partly rescues | F0121, F0202 | VERIFIED (owner read) |
| Own-ensemble inputs needed for completion | about 10 (0.03 x 330) | F0125 | NOT VERIFIED (owner inference) |
| Cue fraction that still completes | Wu and Maass: recall up to one third of the 1s masked, theory up to two thirds; items with up to 30% common 1s still recalled | Wu and Maass 2025, Fig 2E, 3C to D, 4, S6 | VERIFIED (partial full text, first 200,000 of 268,903 characters) |
| Luboeinski and Tetzlaff assembly | cue = 50% of assembly for 0.1 s; about 100 cells too small, over 500 self-sustained | F1045, F1046 | VERIFIED |
| Mean CA3 rate while running | 0.50 +- 0.78 Hz (CA1 0.88 +- 1.23) | Mizuseki 2012 Fig 1A | VERIFIED (partial full text, first 100,000 characters) |
| CA3 vs CA1 spatial information | open field 1.77 vs 1.31 bits per spike (P < 0.00001); linear track 1.57 vs 0.83 bits per spike (P < 0.0001); bits per second about equal | Mizuseki 2012 Fig 5F, 7F | VERIFIED (partial full text) |
| Cells counted as place cells | open field CA3 59.6% vs CA1 74.7% (peak rate only); with coherence 37.9 vs 37.3%; linear track CA3 31.0 vs CA1 64.2% | Mizuseki 2012 Fig 5A, 7A | VERIFIED (partial full text) |
| In-field rates | CA3 5.12 Hz (open), 7.1 Hz (track) | F0034, F0035 | VERIFIED |
| Out-of-field CA3 firing rate | NOT FOUND (see queries). CA1 out-of-field is defined as under 0.1 Hz in one eLife study (search snippet only) | search summary | ABSTRACT-ONLY, CA1 only |
| Heterosynaptic depression | largest unpaired inputs -21.7 +- 4.1% after 15 to 20 min; other inputs +1.4 +- 8.0% | F0375 | VERIFIED |
| Inhibition per active cell, CA3 | NOT FOUND as a per-cell number. Ecker 2022: 8,000 PC and 150 PVBC; PVBC about 65 Hz in SWR; PC under 1 Hz at rest, about 3.5 Hz in SWR; PC-PC connection probability 10% | Ecker 2022 | VERIFIED (partial full text) |
| MF PTP detonation | first-spike probability 0.14 to 0.71 (peak), 0.51 in 22 to 122 s, tau 67 s | Vyleta 2016 Fig 3 | VERIFIED |
| Feedback inhibition delay | 3.3 ms in a DG to CA3 model; E%-max window about 5 to 15% | F0524; F0333 | VERIFIED; ABSTRACT-ONLY |

Reading for us:
- No source gives a measured per-cell cap on incoming recurrent weight in CA3. The nearest measured quantity is Field 2020's -21.7% on the largest unpaired inputs. [MODEL-ASSUMPTION: a cap set from that is a model choice.]
- Capacity theory depends on C_RC and sparseness, not on a per-cell cap. Our 1 weight per raise is binary, like Wu and Maass.

---

## Question (c): what is missing from our model, ranked

Ranking rule: how directly the piece lets recall rise while the wrong-place guard holds. All rankings are [MODEL-ASSUMPTION] built on Item 14d (core too excitable overall, spread over places, memory-specific) and Item 48 (mean-rate fix fails).

| Rank | Missing piece | Evidence it works | Why this rank |
|---|---|---|---|
| 1 | Per-cell budget on incoming CA3 recurrent weight: when a raise lands on cell p, depress p's largest unpaired incoming weights (heterosynaptic compensation, Field-style), so a memory's gain cannot grow by stacking raises on top of old wiring | Rolls 2013: heterosynaptic LTD needed for efficient storage (VERIFIED); Field 2020 -21.7% on largest unpaired inputs (VERIFIED); 14d: G2 follows core gain | Targets the memory-specific part: a core's total excitability is the sum of its members' incoming weights, and that is what a budget bounds. Python-only, between plastic windows, like se. Caveat: our own 2026-11-03 audit found no support for strict sum conservation. Use the Field form, not an exact sum |
| 2 | Coincidence (NMDA-like) threshold on recurrent input: a cell counts recurrent drive only when several own-ensemble inputs arrive together (about 10, F0125) | CA3 NMDA needed for completion from partial cues (F0775, F0786, F0798); Guzman 2016 completion needs about 10 inputs | Would silence single stray inputs at wrong places and keep completion. But no paper shows it limits wrong-place firing, and it is a kernel change (needs bit identity and owner approval) |
| 3 | ACh-like mode switch: recurrent gain low while no cue (encoding mode), high on cue (retrieval mode) | Hasselmo 1995 (ABSTRACT-ONLY); F0334; Rolls 2013 | In G2 probes the core fires with no cue (f = 0 rows), so a cue-gated recurrent gain is exactly the right lever. Weaker evidence in numbers, and it needs a cue-presence signal, which is a new input |
| 4 | Per-cell inhibition that tracks the cell's own excitation (Vogels detailed balance) | Vogels 2011 (ABSTRACT-ONLY) | Right idea, but 45c and 45d (window rules) already shut CA3 down. A rate-based per-cell rule is a separate, new test. High risk of the same collapse |
| 5 | CA1 mismatch comparator (EC3 vs CA3) | Duncan 2012; Berteau and Bullock 2020 (both ABSTRACT-ONLY or summary) | Does not change CA3 core firing, so G2 cannot move. Useful for the novelty story, not for this guard |
| 6 | DG separation | Rolls 2013; Neunuebel and Knierim 2014 | Closed (Items 42a, 43a). Not missing |
| 7 | MF detonator timing (encoding only) | Vyleta 2016 | Our time-window gating already plays this role. Not shown to be missing |

---

## Question (d): generalisation across places (a forge in several towns)

- Hippocampus keeps the specific episode. Samborska et al 2022 (ABSTRACT-ONLY, Nat Neurosci 25:1314, PMC9534768): in mice on problems that share structure but differ in layout, mPFC kept similar activity across problems, while dCA1 stayed problem-specific. Rolls 2013 (VERIFIED): CA3 codes are random and unstructured so that many separate episodes can be stored; the DG and MF stage makes sure two town-forge episodes get different cores.
- Cortex keeps the shared lesson. Complementary learning systems (secondary sources only in my search; I did not open McClelland, McNaughton and O'Reilly 1995 itself): the hippocampus learns rapidly, neocortex learns slowly and generalises. Tse 2007 and Tse 2011 (search summaries only): a schema in cortex speeds new learning of schema-consistent items. Káli and Dayan 2004 (ABSTRACT-ONLY, Nat Neurosci 7:286): replay keeps stored episodes in register with changing cortical representations, and has a constructive role in recalling structured semantic information.
- Rolls 2013 (VERIFIED, p. 10): CA1 and the backprojections to cortex rebuild the full pattern in the cortical areas that supplied the input. CA3 to CA1 pattern association also generalises: if CA3 completion is imperfect, CA1 settles on the closest representation.
- Minimum cortical piece [MODEL-ASSUMPTION]: one slow layer (a "forge" unit set) that is driven by the object features of each episode recalled through CA1, and whose weights move slowly (many episodes, small steps) toward the features all forge episodes share. No place input goes into it, so it cannot make a place-specific error. The hippocampus then stores only the town-specific part. Not needed for the first build.
- Link to G2 [MODEL-ASSUMPTION]: today G2 counts any core firing at a place other than the memory's own. If the same forge was seen in town B, the core firing in town B is correct generalisation (via cortex) in the brain, but a leak in our metric. The guard should say which places count as wrong (never visited with the memory's object). Check that before the next wave.

---

## Working examples (>= 3), with settings

| # | Paper | Mechanism | Key settings (with values) | What it achieved | Tag |
|---|---|---|---|---|---|
| 1 | Guzman et al 2016 Science 353:1117, doi:10.1126/science.aaf1836, PMID 27609885 (F0121, F0202) | CA3 recurrent net with real size and sparse connectivity | N 330,000; f 0.001 (330 active); p 3% robust (capacity about 45,000), 1.5% impaired, 1% abolished; f 0.002 partly rescues; chain motifs about 3,600; 1/3 size fails | Pattern completion at real size without runaway; completion lost when connectivity falls | VERIFIED (owner read); F0321 ABSTRACT-ONLY |
| 2 | Wu and Maass 2025 Nat Commun 16:342, doi:10.1038/s41467-024-55563-6, PMID 39747916, PMC11695864 | Binary weights, one-shot BTSP-like rule (weight 0 to 1 or 1 to 0 with probability 0.5 in a 10 s plateau window); readout cells fire when weighted input sum exceeds a threshold | m 25,000 inputs; n 39,000 memory cells; f_w 0.6 (about 15,000 inputs per cell); f_p 0.005; f_q 0.005 (0.0005 per s x 10 s); NO inhibition or k-WTA in the visible text; threshold set by grid search for best partial-cue recall (Methods not seen) | Recall from cues with 33% of 1s masked, theory to 66%; 30% common 1s between items still separable; first and last 100 of 10,000 items equal error (Fig 5E) | VERIFIED (partial full text; Methods threshold not read) |
| 3 | Ecker et al 2022 eLife 11:e71850, PMID 35040779, PMC8865846 | CA3 model: structured learned PC-PC weights plus global PVBC feedback inhibition | 8,000 PC, 150 PVBC; PC-PC p 10%; strong (> 1 nS) synapses near the diagonal; PC-PC scaling that supports replay about 0.9 to 1.5 x; PC rate under 1 Hz at rest, about 3.5 Hz in SWR; PVBC about 65 Hz | Replay without runaway: one sequence wins, the other dies out; structure kept when weights are binarised, lost when shuffled | VERIFIED (partial full text; Methods and parameter tables not seen) |
| 4 | Kim and Kim 2025 (per audits/2026-11-11_ca3_selective_inhibition_research.md; PMC12244581) | E to E and E to I both learn by symmetric potentiation-only STDP; I to E fixed | 2,400 E, 120 I; p 0.25 for E to E, E to I, I to E; A 0.2 nS, tau 62.5 ms, q in [0, 3] nS; engrams about 10 cells (0.4%) | Winner selection about 90% vs about 60% (equal cues), about 70% vs about 30% (overlap 0.1) vs global inhibition with E to I plasticity off | VERIFIED by that audit (not re-read today); caveats there |
| 5 | Neunuebel and Knierim 2014 Neuron 81:416, PMID 24462102 (F1783 to F1786) | Experiment: DG separates, CA3 completes | 399 CA3 and 341 DG units; ensembles with coherent rotation: CA3 11 of 40 (28%) vs DG 1 of 29 (3%) | CA3 stays coherent at all mismatch angles while DG decorrelates | VERIFIED (text only) |

What the examples share: (1) none of them has strong global inhibition as the only guard; (2) they all bound each cell's input by either sparse, low-count connectivity (Guzman p 3%, Ecker 10%), a threshold tuned to the load (Wu and Maass), or per-cell/per-engram inhibition (Kim and Kim); (3) completion is quoted for partial cues (one third masked, half the assembly) and the quality metric is a distance or winner share, not a wrong-place rate. NO example reports a wrong-place (out-of-field) firing rate for the completed memory. Not found with the queries below.

---

## Recommended first piece to build (one)

**Per-cell heterosynaptic budget on incoming CA3 recurrent weight, added to the se arm.**

- **What it is:** in the Python step between plastic windows (where se already lives), when a raise lands on cell p (weight to 1), depress p's largest unpaired incoming CA3 weights (those whose presynaptic cell was not co-active in this window). Size it from Field 2020 (largest unpaired inputs fall by about 21.7%) and scale it so a cell's total incoming recurrent weight cannot exceed its pre-se mean plus a set margin. Flag off bit-identical, no kernel change. [MODEL-ASSUMPTION for the margin and the exact scaling; first check whether the kernel's existing sum normalisation (HANDOFF, set 3) already acts on the CA3 recurrent set, and if so change what it conserves instead of adding a second rule.]
- **Evidence:** Rolls 2013 (VERIFIED): heterosynaptic LTD is needed for efficient storage in CA3-type nets. Field 2020 (VERIFIED, F0375): measured -21.7 +- 4.1% on the largest unpaired inputs. Our own 14d: G2 tracks core gain and is memory-specific, which a per-cell input budget addresses and a global rate match (Item 48) does not. Honest counter-evidence: no hippocampal source supports strict sum conservation (2026-11-03 audit), and Ecker 2022 and Wu and Maass 2025 get completion without any such rule (Wu and Maass by a tuned threshold). Rank 2 (coincidence threshold) is the fallback.
- **Pass lines (declare before any run):**
  - recall: recruited up over the reference by > 2 SE and on >= 7 of 9 seeds (se reached +0.130 +- 0.015, 9 of 9). Keep at least +0.08 so most of se's gain survives. [MODEL-ASSUMPTION for the +0.08]
  - G2 <= 1.25 on >= 15 of 18 memory-seeds (se: 12 of 18).
  - strict >= 0.90; CA3 day-5 rate within +-5% of reference; CA3i ratio in [0.5, 2]; G1 in range on 18 of 18; g1 control (w1001 s127) recruited <= 0.10.
  - Tripwires as in 45d: first job day-3 CA3 ratio and recruited checked early.
  - Expect a trade-off: if G2 passes only by losing most of the recruited gain, report it as the same trade-off Item 48 hit, not a pass.
- **Rough cost note [MODEL-ASSUMPTION, estimate]:** about 100 lines of Python plus a self-test on the PC (0 EUR); one clean-export 1% gate; one 47c-sized wave (7 to 9 jobs, one cpx62 at about 0.25 EUR/h, about 1 h) so roughly 0.3 to 0.5 EUR. Under the 2 EUR cap.
- **Not recommended first:** learned or per-assembly inhibition (already closed in 45b to 45d), DG (closed), CA1 comparator (cannot change CA3 G2).

---

## New facts (facts.csv format; id NEW; for the main agent to merge)

```
id,quantity,value,units,region,species,prep,source,doi_pmid,location,tag,checked_by,date,used_in,note
NEW,CA3 recurrent synapses per cell and dilution,"12,000; 12,000 / 300,000 = 0.04",synapses; fraction,CA3,rat,review,Rolls 2013 Front Syst Neurosci 7:74,doi:10.3389/fnsys.2013.00074,p. 4 and Fig 2,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"full text PDF read; PMID not checked"
NEW,CA3 attractor capacity law,"p_max = C_RC [a ln(1/a)] k; k about 0.2 to 0.3; C_RC 12,000 and a 0.02 give about 36,000",patterns,CA3,model,model,Rolls 2013 Front Syst Neurosci 7:74 (citing Treves and Rolls 1991),doi:10.3389/fnsys.2013.00074,p. 4 Eq 3,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"a in the example is Rolls's choice"
NEW,Heterosynaptic LTD needed for efficient storage in associative nets,qualitative (LTD as well as LTP required),,CA3,model,model,Rolls 2013 Front Syst Neurosci 7:74,doi:10.3389/fnsys.2013.00074,p. 4,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"cites Rolls and Treves 1990; Treves and Rolls 1991"
NEW,ACh turns down CA3 RC efficacy so MF input dominates during learning,qualitative,,CA3,rat,review,Rolls 2013 Front Syst Neurosci 7:74 (citing Hasselmo 1995),doi:10.3389/fnsys.2013.00074,p. 9,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"also proposes ACh may raise RC LTP"
NEW,Mossy fibres needed for new learning but not for recall (prediction),qualitative,,CA3,rat,review,Rolls 2013 Front Syst Neurosci 7:74 (citing Lassalle 2000),doi:10.3389/fnsys.2013.00074,p. 9,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"theory prediction with cited support"
NEW,PP input alone too weak to drive CA3; RC dominate; PP gives generalisation from partial cue then RC complete,qualitative; recall signal proportional to sqrt(number of PP synapses),,CA3,rat,review,Rolls 2013 Front Syst Neurosci 7:74 (citing Treves and Rolls 1992 Eq 17),doi:10.3389/fnsys.2013.00074,p. 10,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,
NEW,CA3 spatial information per spike vs CA1 (open field),1.77 vs 1.31 (P < 0.00001),bits per spike,CA3,rat,in vivo,Mizuseki 2012 Hippocampus,doi:10.1002/hipo.22002 ; PMID 22367959,Fig 5F,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"partial full text (first 100,000 chars); bits per second about equal (1.24 vs 1.33)"
NEW,CA3 spatial information per spike vs CA1 (linear track),1.57 vs 0.83 (P < 0.0001),bits per spike,CA3,rat,in vivo,Mizuseki 2012 Hippocampus,doi:10.1002/hipo.22002 ; PMID 22367959,Fig 7F,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"bits per second 2.76 vs 2.69 (P > 0.2)"
NEW,Fraction of cells counted as place cells by peak rate only,"open field CA3 59.6%, CA1 74.7%; linear track CA3 31.0%, CA1 64.2%",percent,CA3; CA1,rat,in vivo,Mizuseki 2012 Hippocampus,doi:10.1002/hipo.22002 ; PMID 22367959,Fig 5A and 7A,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"with coherence > 0.7: open field 37.9 vs 37.3; linear track 16.8 vs 48.0"
NEW,Unitary MF EPSP and single-EPSP spike probability,9.6 +- 2.4 mV; 0.12 +- 0.08,mV; probability,CA3,rat,slice,Vyleta Borges-Merjane Jonas 2016 eLife 5:e17977,PMC5079747,Fig 1,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"full text read"
NEW,MF first-spike probability after PTP (100 stimuli at 100 Hz),0.14 +- 0.09 control; 0.71 +- 0.18 peak; 0.51 +- 0.16 (22 to 122 s); detonation decay tau 67 s,probability; s,CA3,rat,slice,Vyleta Borges-Merjane Jonas 2016 eLife 5:e17977,PMC5079747,Fig 3,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"EPSP1 slope +442% at peak; PTP decay tau 89 s"
NEW,MF convergence and divergence,about 50 granule cells per CA3 cell; about 15 CA3 cells per granule cell,count,CA3,rat,review,Vyleta Borges-Merjane Jonas 2016 eLife 5:e17977,PMC5079747,Discussion,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"cited by the paper; not measured there"
NEW,Feedforward inhibition timing vs detonation,predicted inhibition at 3.7 ms; spike onset in PTP 3.1 ms,ms,CA3,rat,slice,Vyleta Borges-Merjane Jonas 2016 eLife 5:e17977,PMC5079747,Results and Discussion,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"inhibition is too late to block detonation; may limit bursts; gabazine controls n.s. (P = 0.26 to 0.31)"
NEW,Wu and Maass cue masking tolerance,"recall with up to 1/3 of 1s masked (simulation); up to 2/3 predicted by theory; items with up to 30% common 1s still recalled",fraction,model,n/a,model,Wu and Maass 2025 Nat Commun 16:342,doi:10.1038/s41467-024-55563-6 ; PMID 39747916,Fig 2E; 3C to D; 4; S6,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"partial full text (first 200,000 of 268,903 chars); threshold method not read"
NEW,Wu and Maass connectivity and rule probability,f_w 0.6 (about 15000 inputs per memory cell); f_p 0.005; BTSP update probability 0.5 per synapse in plateau window,,model,n/a,model,Wu and Maass 2025 Nat Commun 16:342,doi:10.1038/s41467-024-55563-6 ; PMID 39747916,Results; Methods,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"no inhibition or k-WTA in the visible text; threshold by grid search (Methods not seen)"
NEW,Ecker CA3 model size and connectivity,8000 PC; 150 PVBC; PC-PC p 10%,count; fraction,CA3,model,model,Ecker et al 2022 eLife 11:e71850,doi:10.7554/elife.71850 ; PMID 35040779,Results opening; Sec 2-1,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"partial full text (first 100,000 chars); parameter tables not seen"
NEW,Ecker CA3 firing rates,PC under 1 Hz at rest; about 3.5 Hz in SWR; PVBC about 65 Hz in SWR,Hz,CA3,model,model,Ecker et al 2022 eLife 11:e71850,doi:10.7554/elife.71850 ; PMID 35040779,Sec 2-2; Fig 2A,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"partial full text"
NEW,Ecker structured weights and shuffle test,few strong (> 1 nS) PC-PC synapses near the diagonal; binarised keeps replay; column shuffle removes replay and sharp waves,qualitative,CA3,model,model,Ecker et al 2022 eLife 11:e71850,doi:10.7554/elife.71850 ; PMID 35040779,Sec 2-1; 2-3-2; Fig 6,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"partial full text"
NEW,Global feedback inhibition makes competing sequences compete,one replay direction persists; PC-PC scaling that supports replay about 0.9 to 1.5 x,qualitative; fold,CA3,model,model,Ecker et al 2022 eLife 11:e71850,doi:10.7554/elife.71850 ; PMID 35040779,Sec 2-2; Fig 3,VERIFIED,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"partial full text"
NEW,Hasselmo Schnell Barkai ACh suppression of CA3 recurrent synapses,qualitative; feedback inhibition keeps activity and plasticity bounded,,CA3,rat,model + slice,Hasselmo Schnell Barkai 1995 J Neurosci 15:5249,PMC6577857,abstract,ABSTRACT-ONLY,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"suppression percentage and parameters not read; F0334 holds the 1994 carbachol number"
NEW,Vogels inhibitory plasticity memory networks,qualitative; stored patterns hidden in background activity and reactivated by external cue; asynchronous irregular state,,model,n/a,model,Vogels Sprekeler Zenke Clopath Gerstner 2011 Science 334:1569,doi:10.1126/science.1211095,abstract,ABSTRACT-ONLY,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"parameters not read"
NEW,Duncan CA1 match/mismatch detector (human fMRI),CA1 response tracks number of changes in probe; strongest of hippocampal subfields,qualitative,CA1,human,in vivo fMRI,Duncan Ketz Inati Davachi 2012 Hippocampus,doi:10.1002/hipo.20933 (as returned by search),abstract (search summary),ABSTRACT-ONLY,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"DOI and volume to be checked"
NEW,mPFC generalises across problems; dCA1 stays problem-specific,qualitative,,mPFC; CA1,mouse,in vivo,Samborska Butler Walton Behrens Akam 2022 Nat Neurosci 25:1314,doi:10.1038/s41593-022-01149-8 ; PMC9534768,abstract (search summary),ABSTRACT-ONLY,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,
NEW,Replay keeps hippocampal episodes in register with changing cortical representations,qualitative,,hippocampus; cortex,model,model,Kali and Dayan 2004 Nat Neurosci 7:286,PMID 14983183,abstract (search summary),ABSTRACT-ONLY,agent (Sonnet; Item 50) 2026-11-13,2026-11-13,Item 50,"two-layer neocortical model plus hippocampal store"
```

---

## Queries and fetches (all web reading; none sent any personal identifier)

Searches (standard mode), 13 in total:
1. Hasselmo cholinergic modulation suppresses CA3 recurrent excitatory transmission encoding versus retrieval spurious attractor Hasselmo Schnell Barkai 1995
2. CA3 place cells out-of-field firing rate versus CA1 spatial information in vivo Leutgeb Lee Knierim mean firing rate outside field
3. CA1 mismatch novelty detection comparator EC3 versus CA3 input Duncan Ketz Inati Davachi 2012 hippocampal mismatch
4. attractor network pattern completion spurious activation out-of-pattern cells synaptic normalisation incoming weight sum covariance rule sparse coding Treves Rolls CA3 inhibition threshold
5. Kali Dayan 2000 "involvement of recurrent connections in area CA3 in establishing the properties of place fields" model
6. Vogels Sprekeler Zenke Clopath Gerstner 2011 inhibitory plasticity balances excitation inhibition memory networks selective amplification of stored pattern recall without spurious
7. Vyleta Borges-Merjane Jonas 2016 eLife plasticity-dependent full detonation mossy fiber CA3 pyramidal neuron
8. Duncan Ketz Inati Davachi 2012 area CA1 match mismatch detector high-resolution fMRI hippocampus Hippocampus
9. Kali Dayan 2004 off-line replay maintains declarative memories hippocampal-neocortical model; McClelland McNaughton O'Reilly 1995 complementary learning systems generalisation across episodes
10. CA3 pyramidal cells in-field versus out-of-field firing rate ratio place field sparse background activity silent outside field tetrode Hz
11. hippocampus schema generalisation across environments retrieved from neocortex medial prefrontal cortex vs hippocampal episodic specific, Tse 2007 schemas; McClelland 1995 complementary learning systems
12. Samborska Butler Walton Behrens Akam 2022 Nature Neuroscience complementary task structure representations hippocampus prefrontal cortex generalizing abstract
13. Europe PMC search for the Ecker 2022 CA3 paper (PMC id lookup) and for the Wu and Maass DOI (PMC id lookup).

Page and full-text fetches: Rolls 2013 (Frontiers PDF, read in full by local text conversion of the fetched file); Mizuseki 2012 (PMC3718552, first 100,000 characters); Hasselmo 1995 (PMC6577857, abstract only); Vyleta 2016 (PMC5079747, full text); Wu and Maass 2025 (Europe PMC XML, characters 0 to 200,000 of 268,903); Ecker 2022 (Europe PMC XML, first 100,000 characters). Failed or not used: Nature Wu and Maass page (redirect to a login cookie page, not followed), eLife Ecker page (site error), J Neurosci Kali and Dayan 2000 (HTTP 403), Debian copy of the Vogels Brian script (404).

Not found with these queries (stated, not concluded as unpublished): (i) a measured CA3 out-of-field firing rate or an in-field to out-of-field ratio (queries 2 and 10, plus the Mizuseki page, which gives in-field, peak, mean and information rates only); (ii) a per-cell cap or normalisation of incoming recurrent weight in CA3 (query 4 and the earlier 2026-11-03 audit); (iii) a published CA3 model that reports a wrong-place firing rate for a completed memory (all queries); (iv) DA and NE numbers for CA3 encoding vs retrieval (no query aimed at them beyond query 1; treat as not searched enough); (v) Kali and Dayan 2000 parameters (403). Items (i), (iii) and (iv) deserve a second round with other wordings (for example "background firing", "silent fraction", "false retrieval", "intrusion", "interference") before anyone says they are unpublished.
