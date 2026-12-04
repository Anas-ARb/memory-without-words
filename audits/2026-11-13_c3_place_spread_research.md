# C3 place spread: literature check (2026-11-13)

Scope: why strengthening a stored CA3 assembly's recurrents might raise firing at other places, and what keeps specificity while recall rises. Web reading only. Many sources were reachable only as abstracts or search snippets; each row says which. Where a number was not found, it says so. Nothing here claims "not published", only "not found with these N queries" (list at the end).

Our problem: recall rose 0.53 to 0.66 on 9 of 9 seeds, precision 0.92, but G2 (core rate at other places / no-learning baseline, limit 1.25) went to 1.33-1.59 on 6 of 18 memory-seeds, mostly "danger".

## 1. Comparison table

Honest grading: rows 1, 2 and 3 are real models where a stored pattern is strengthened and an explicit mechanism limits spread or localises it. None reports our exact pair (recall up AND an off-place ratio held under a bound). Rows 4 to 8 are indirect or abstract-only.

| # | Mechanism | Parameters found | Recall effect | Specificity effect | Source (DOI) | Text read |
|---|---|---|---|---|---|---|
| 1 | Symmetric BTSP in CA3: potentiate pairs whose plateaus are close in time, DEPOTENTIATE pairs whose plateaus are far apart; plus uniform inhibitory feedback | Kernel in fig S10D (values in Methods, not reached). Capacity about quadratic in network size (N^2); SNR decays exponentially with pattern count; capacity rises with temporal correlation, unlike a same-time Hebbian rule | Activity bump stays stable at last visited place after external input is removed; high capacity | Far-apart plateaus are actively weakened, so the weight profile stays spatially local. No out-of-field number given | Li, Briguglio, Romani, Magee 2024 Cell, doi 10.1016/j.cell.2024.09.041; preprint doi 10.1101/2023.05.30.542781 | Preprint main text read (17 pages). Methods and supplement numbers NOT reached. No "binary" rule found in this paper |
| 2 | Weight-dependent BTSP: weak inputs potentiate, strong inputs depress (saturable to Wmax), plus feedback inhibition that lowers plateau probability as population activity rises | dW = (Wmax - W) k+ P+ - W k- P-; sigmoid thresholds alpha+-, slopes beta+-; feedback-inhibition target normalised population activity 0.5; max plateau probability 0.0075 (goal region: target 1.0, max 0.035); CA1 model of 500 cells, about 250 got fields, about 200 stayed silent | Fields acquired within a few laps | Once population activity reaches target, "no further plasticity can be induced": a hard stop on strengthening. Strong synapses depress, so no runaway | Milstein et al. 2021 eLife, doi 10.7554/eLife.73046 (CA1 model, not CA3) | Full text read. Absolute k+, k-, Wmax not extracted |
| 3 | CA3 recurrent weights with a spatial band plus a context component; subtractive and divisive inhibition | Feedback J = 40-110 (orthogonal memories) or 100-380 (overlapping); inhibition = subtractive term in weights + divisive normalisation in activation; MEC weight E = 0.8; 18 units per position; 2 memories; active units per bump 210 +- 10 (overlap a=12) vs 293 +- 13 (a=0) | Larger J gave sharper spatial tuning (pattern completion) | Cost: larger J lowered spatial stability. Context pattern is expressed only among units already active at the current position because the spatial band confines it. Out-of-field firing not quantified | Solstad, Yousif, Sejnowski 2014 PLoS Comput Biol 10:e1003648, doi 10.1371/journal.pcbi.1003648 | Full text read (via fetch summary) |
| 4 | Heterosynaptic LTD plus LTP, global inhibition fixing bump size, sparse coding, mossy-fibre random selection | Rat CA3 about 12,000 recurrent synapses per neuron; capacity p_max ~ C_RC / (a ln(1/a)), a = sparseness; sparse (5-10% active) networks gain about an order of magnitude capacity | Capacity gain with sparse activity | "Heterosynaptic LTD (as well as LTP) is required" for efficient storage; also lets new memories overwrite old. No place-spread number | Rolls 2013 Front Cell Neurosci 7:98, doi 10.3389/fncel.2013.00098; Treves and Rolls 1994 Hippocampus 4:374, doi 10.1002/hipo.450040319; Tsodyks and Feigelman 1988 Europhys Lett 6:101 | Rolls 2013 read. Treves and Rolls 1994, Tsodyks 1988: ABSTRACT-ONLY or secondary mention |
| 5 | Fast heterosynaptic plasticity plus Hebbian, transmitter-induced and homeostatic terms | 4096 E + 1024 I LIF neurons; one assembly of 400 E neurons; blocking any one plasticity component broke stable memory (beta, delta values NOT reached) | Brief cue of a subset triggers selective delay activity days later, with ongoing plasticity | Heterosynaptic term is the fast compensator of Hebbian potentiation. Off-assembly rates not found | Zenke, Agnes, Gerstner 2015 Nat Commun 6:6922, doi 10.1038/ncomms7922 | ABSTRACT-ONLY plus secondary snippet (PMC and Nature pages blocked) |
| 6 | Inhibitory STDP (symmetric Hebbian on I to E) plus homeostasis | Not reached | Trained assemblies reactivate spontaneously | Frequently firing neurons recruit more inhibition, regulating E rates (abstract-level claim) | Litwin-Kumar and Doiron 2014 Nat Commun 5:5319, doi 10.1038/ncomms6319 | ABSTRACT-ONLY |
| 7 | Sparse, single-contact CA3 connectivity with disynaptic motifs | Connectivity about 1%; up to 8 simultaneous recordings; unitary connections of 1-2 contacts | Full-size model with 1% connectivity completes patterns | No spread number found | Guzman, Schlogl, Frotscher, Jonas 2016 Science 353:1117, doi 10.1126/science.aaf1836 | ABSTRACT-ONLY |
| 8 | Hebbian recurrent strengthening expands fields (cost side, see section 2) | Not reached | n/a | Field size grows rapidly then asymptotes with experience; fields shift backward | Mehta, Barnes, McNaughton 1997 PNAS 94:8918, doi 10.1073/pnas.94.16.8918 | ABSTRACT-ONLY (snippet) |

Not found: a CA3 model that reports "recall up from X to Y with an off-place or off-context rate ratio held at Z". So no example gives a ready G2-style number to copy.

## 2. Question 2: does strengthening within-assembly CA3 recurrents raise out-of-field firing?

Found:
- Model, indirect: Solstad 2014 (row 3). Larger feedback J gave better tuning but lower spatial stability; overlapping memories needed J 100-380 against 40-110 for orthogonal ones; active units per bump 210 vs 293. It shows stronger recurrence needs a spatial band to stay local; it gives no out-of-field rate.
- Mechanism statements: Li 2024 uses uniform inhibitory feedback; Milstein 2021 stops plasticity once population activity hits a target of 0.5. These are control mechanisms, not measured spill rates.
- In vivo: Mehta 1997 (abstract-only) reports in-field expansion with experience, which is the Hebbian-strengthening signature, not an out-of-field rate. CA3 fields are reported smaller and more compact than CA1 (comparison tables in search snippets, Leutgeb 2004 among them), consistent with CA3 recurrence being local. Silencing CA3 terminals lowers CA1 field responses for many cells.
- The number asked for (out-of-field spike change per unit of recurrent strengthening): not found with these 15 searches and 12 fetches.

My inference (not from a source): once core weight x core size / inhibition crosses a self-sustaining gain, any off-place drive is amplified. This matches our reading and predicts the spread is set by core gain, not by cross-place pairing.

## 3. Question 3: ranked options

Start values marked [lit] come from a source above; [guess] are my choices to test, not literature numbers.

1. Cap core gain with a population-activity stop or size-scaled inhibition (Milstein 2021 form; Li 2024 uniform feedback; Solstad 2014 divisive term). Three working models; best match to "a stronger core spreads when driven off-place".
   - Start: stop further waived raises when the core's normalised activity at the current place reaches 0.5 of its cap [lit: Milstein target 0.5]; inhibition proportional to total core activity [lit form, value guess].
2. Add depotentiation for far pairs (Li 2024): symmetric BTSP weakens pairs whose plateaus are far apart. Our model never pairs across places, so nothing weakens; the waiver strengthens one side only. Only rule found that matches CA3 in vivo data.
   - Start: when a raise is waived at place P, depress q->p by a fraction of the raise if q last plateaued at a different place [guess: 0.25 to 0.5 of the raise]. Kernel width and depression size are in fig S10D and Methods (not reached); get them before coding.
3. Weight-dependent saturation (Milstein 2021) or per-cell row cap (Rolls and Zenke heterosynaptic idea): strong weights stop growing.
   - Start: waive C2 only when w_qp < 0.5 Wmax [guess], or scale the raise by (Wmax - w) [lit form]. Row cap: incoming core weight sum at most 1.1 x its no-waiver value [guess].

Our candidate (same engram AND minimum co-tag margin) has no direct support found. A margin changes who is paired, not the resulting core gain, and the failing cases come from core gain. Expect it to cut only part of the spread. If one run only, options 1 or 3 match the mechanism; option 2 matches the data best but needs the kernel values first.

Caveat: all three limit gain, so recall may drift back toward 0.53. No source gives the recall retained; measure it.

## 4. Queries run (15 searches, 12 fetches)

Searches:
1. Li Briguglio Romani Magee 2024 Cell CA3 behavioral time scale plasticity binary rule recurrent
2. CA3 recurrent attractor model place cells out-of-field firing field size synaptic scaling homeostatic normalization pattern completion remapping
3. Renno-Costa Tort 2017 place and grid cells in a loop CA3 recurrent plasticity model inhibition
4. BTSP model recurrent CA3 attractor sequence behavioral timescale synaptic plasticity recurrent network capacity inhibition normalization
5. Li Magee 2024 Cell CA3 symmetric BTSP PMC full text recurrent network model inhibition out-of-field attractor capacity
6. Solstad Yousif Sejnowski 2014 place cell rate remapping CA3 recurrent collaterals field size context
7. Guzman Schlogl Jonas 2016 Science synaptic mechanisms of pattern completion CA3 sparse connectivity feedback inhibition
8. Mehta Barnes McNaughton 1997 experience-dependent asymmetric expansion place fields CA3 out-of-field
9. Zenke Gerstner 2015 diverse synaptic plasticity heterosynaptic stabilize cell assemblies recall without runaway
10. Litwin-Kumar Doiron 2014 formation and maintenance of neuronal assemblies inhibition assembly spread
11. Zenke 2015 heterosynaptic plasticity without transmitter-induced plasticity assembly runaway weights bounded
12. CA3 place cells out-of-field firing increases with recurrent strengthening place field expansion in vivo CA3 versus CA1
13. Milstein Bittner Magee 2021 eLife bidirectional synaptic plasticity model weight bounds
14. Tsodyks Feigelman 1988 enhanced storage capacity sparse coding threshold inhibition scales with activity
15. Treves Rolls 1994 computational analysis hippocampus memory CA3 inhibition sparse coding mossy fibre

Fetches: bioRxiv Li 2023 PDF (binary, then text-extracted locally) and full HTML; UAB thesis (too large, failed); PMC4046921 and PMC4411307 (blocked by browser check); Nature ncomms7922 and ncomms6319 (redirect, not read); Europe PMC XML (404); EPFL PDF (405); scispace copy (empty); PLoS Solstad page (read); eLife 73046 page (failed) then NSF repository PDF (text-extracted); Rolls 2013 Frontiers PDF (text-extracted).

Not reached: Li 2024 Methods and supplement (kernel values, inhibition strength), Zenke and Litwin-Kumar parameters, Milstein k+, k-, Wmax. Next step if wanted: the open full text or the authors' code repository for the Milstein model.

Security: no .env or secrets read, no personal identifier sent, no project file edited except this one. PDFs saved by the fetch tool were read locally for text only.
