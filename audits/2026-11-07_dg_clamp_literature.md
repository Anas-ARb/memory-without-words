# Dentate gyrus as a write-time clamp: literature (topic A), 2026-11-07

Literature only. No code changed, no run, no design, no recommendation. Facts appended to facts/facts.csv (used-in = this file; ids listed at the end). No email or contact detail sent to any service (generic client name "literature-client/1.0", no Unpaywall). Tags: VERIFIED (read in full text, place given), FIGURE-READ (read by eye from a rendered figure, about +-0.05), ABSTRACT-ONLY, DERIVED (arithmetic shown), NOT FOUND.

Bar used (from the task). An example counts only if (1) the DG role is stated AND (2) CA3 overlap between memories or false recall was measured with DG against without (or weak against strong DG / mossy fibres).

## Plain count

| | number |
|---|---|
| Examples meeting the bar fully | 3: Aguiar 2006 (spiking; DG stage on vs off, CA3 overlap, FIGURE-READ), Myers and Scharfman 2011 (threshold units, not spiking; DG threshold and mossy-fibre gain swept, CA3 output overlap), Chua and Tan 2017 (spiking; DG cells fresh vs reused, off-engram CA3 firing in SNR) |
| Partial (DG level swept, effect read from recall, not from overlap between memories) | 1: Kamijo, Nakajima, Aihara 2026 preprint (spiking; numbers taken from facts F1687/F1688, text re-checked here) |
| Do not meet the bar (reason) | Treves and Rolls 1992 (analytic, no with/without run); Rolls 2013 and Rolls 2010 (reviews/theory; 2010 abstract only); O'Reilly and McClelland 1994 (abstract only, not opened further); Cerasti and Treves 2010 (interference "not analysed here"); Chavlis 2017 (DG only, no CA3); Casanueva-Morato 2022 arXiv (DG is a recoding block, no DG on/off); Shrivastava and Chauhan 2024 (PubMed 37916507, abstract only) |
| Spiking CA3 with DG upstream that counts cells of OTHER memories wired in, DG on vs off | 0 (NOT FOUND; a search cannot prove absence) |
| Models with an explicit write/recall switch tested on vs off | 0. Myers and Scharfman build one in (storage: mossy fibres on, recurrent off; recall: reverse) but never run storage with recurrent collaterals on |

## Answer to the question (what each source measured)

With DG upstream, how much does CA3 overlap fall, and what happens to false recall?

1. Aguiar 2006 (the only direct with/without DG CA3-overlap measurement found). Overlap = fraction of shared CA3 units between two patterns, plotted against EC input overlap (thesis Fig 8.2, printed p. 126). FIGURE-READ, by eye, error about +-0.05: input overlap 0.2: CA3 overlap about 0.02 with DG, about 0.10 without; 0.4: about 0.10 vs about 0.18; 0.6: about 0.16 vs about 0.36; 0.8: about 0.33 vs about 0.61; 0.9: about 0.56 vs about 0.74; 1.0: both fall on the identity line (1.0). DERIVED ratios from those reads: 0.16/0.36 = 0.44 at 0.6; 0.33/0.61 = 0.54 at 0.8. So overlap roughly halves in the middle of the range. At input overlap near 0 to 0.1 both curves are at about 0.02 to 0.05, so DG adds little there. Memories in this figure are pairs of similar EC patterns (input overlap set by hand), not independent memories sharing a few percent of cells by chance. The text does not say how the "without DG" case is wired (NOT FOUND). No false recall was measured in this figure.
2. Myers and Scharfman 2011. CA3 output Hamming distance (HD, higher = less overlap) across 10 patterns. Standard DG-CA3: separation at input density d = 5%, none at 10%, lost at 20% (CA3 HD below input HD, p < 0.001); capacity: CA3 HD equals input HD at N = 10, much lower at N = 20 (t(9) = 27.05) and N = 50 (t(9) = 224.73); retrieval of the correct pattern fails at N = 20 even with no deletion and completely at N = 50. DG threshold near 0 (all GC fire) or >= 1 (all silent): separation lost in DG and CA3 (Appendix 2, Fig 8; values not read). Mossy-fibre gain: CA3 separation is high only if gain >= 5 (default 10) and interneuron mossy gain <= 1 (Fig 11A-3, 11B-3; values not read). The DG hands over its separation to CA3 only when the mossy fibres are strong. False recall as asked: not measured as cells of other memories; "false alarm" is a cell active at test but not in its own trained pattern.
3. Chua and Tan 2017. Spiking, 200 memories, last 40 retrieved: SNR 0.76 when each memory gets a fresh block of 80 DG cells (neurogenesis setting) against 0.51 when 80 random DG cells are drawn each time and keep old weights (0.54, 0.54, 0.53, 0.52, 0.51 across batches). SNR counts engram firing against off-engram CA3 firing, so it is a false-firing measure, but not split by which other memory the cell belongs to. Confounds: the fresh-block setting also lowers DG threshold during encoding. CA3 engrams are 100 random cells each (3.1% of 3,200, DERIVED 100/3200) that "may overlap with previously encoded memories". Switching noise sources off at 40 memories, 32 EC cells: no noise 0.99, EC noise only 0.90, CA3 (overlap) noise only 0.95, all sources 0.84 (text, Fig 8). So in that model the cost of CA3 engram overlap alone was 0.99 minus 0.95 = 0.04 of SNR (DERIVED).
4. Kamijo 2026 (partial). DG active fraction 0.22 to 0.26 and CA3 active fraction 0.11 to 0.23 when young cells raise DG excitability: recall 0.975 to 0.51 at recurrent in-degree 90. When young cells also recruit basket cells: DG fraction 0.22 to 0.08, recall 0.97 to 1.0. Binary k-WTA CA3 stays 1.0. Reads from recall, not from overlap between memories; "insensitive to input overlap" (abstract).

Short answer: no source gives a number for "CA3 core overlap between independent memories, with the DG clamp against without it" in a spiking model. The closest quantity (Aguiar, FIGURE-READ) is about half the CA3 overlap at mid input overlap, and none for the false-recall effect.

## Comparison table (our model first)

"Shared cells" = whether memories can share CA3 cells. MF = mossy fibre, GC = granule cell.

| Model | Spiking, CA3 cells | DG cells and DG:CA3 | DG sparsity (active) | MF connections per CA3 cell and strength | Recall mode and settle | CA3 overlap with / without DG | False recall effect | Tag |
|---|---|---|---|---|---|---|---|---|
| **Ours** (results/our_ca3_settings.json, results/ca3_drive.json, cpm/circuit.py) | yes; CA3 8,000 E + 1,000 I; memories 219 to 358 cells | DG 1,600 GC + 80 basket; 1,600/8,000 = 0.20 (DERIVED); real rat about 3 | measured 0.0325 (DG active mean, one config, ca3_drive.json); tuned for 2 to 10% | p_dg_ca3 0.0125 gives in-degree 19.98 (sd 4.38); weight 25 mV per spike against 15 mV gap rest to threshold (-65 to -50, DERIVED): one spike fires a CA3 cell | no write/recall switch; DG synapses enabled in all runs unless lesion_dg set; place cue arrives via EC (in-degree 192.6, 4.5 mV); recurrent in-degree 455.7, 2.98 | not measured here; 48% of CA3 cells have at least one active DG input; P(fire) 0.157 with vs 0.084 without a DG input | about 80% of strong inputs onto false cells were raised in other memories (problem statement) | DERIVED/code |
| Aguiar 2006 Edinburgh PhD thesis (hdl 1842/1151) | spiking units (F1556); CA3 200 E + 20 I | DG 1,000; EC 250; 1,000/200 = 5.0 (DERIVED); rat DG 1,000,000 vs CA3 160,000 (Table 8.1) | 1.0% (rat 0.5%); CA3 5.0%, EC 10% | 16 MF per CA3 cell, 1.0% active gives 0.16 active MF (Table 8.4); 70% of CA3 units get no active MF, 5% get 2 or more; a single active MF is NOT meant to fire a cell (p. 124) | MF removed at recall: no impairment (Sec 8.4, p. 139); recall 2 to 3 recurrent cycles (F1560) | Fig 8.2 FIGURE-READ: halves in mid range, same near 0 and at 1.0 (see above) | not measured in Fig 8.2 | VERIFIED (text, Table), FIGURE-READ |
| Myers and Scharfman 2011 (PMC2976779) | no; binary threshold units, CA3 300 | GC 1,000 (10 lamellae); 1,000/300 = 3.33 (DERIVED) | about 10% of GC active (Results, "about 10% of 1000 granule cells"); CA3 about 30% | each GC to one CA3 cell, 3 to 4 MF per CA3 cell; gain 10 against CA3 threshold 0.5; MF to interneuron gain 0.1; GC threshold 0.75 | storage: MF on, RC off; recall: MF off, RC on; 5 timepoints (settles in 2 to 3) | standard: HD as above; backprojection (CA3 to DG inhibition, selective): separation also at d = 10% and N = 20 | "false alarm" = active at test, not in own trained pattern; no cross-memory count | VERIFIED text; figures not read |
| Chua and Tan 2017 (arXiv 1704.07526) | yes (NEST); CA3 3,200 E + 800 I | DG 3,200; EC 1,024; 3,200/3,200 = 1.0 (DERIVED) | 80 of 3,200 selected per memory = 2.5% (DERIVED) | DG to CA3 in-degree 3 at 0.4 nS (F1563, earlier audit, not re-opened) | cue 0.75/0.5/0.25 of EC cells; retrieval after 500 ms encode | not measured; CA3 engrams 100 random cells, may overlap | SNR 0.76 fresh DG vs 0.51 reused (last 40 of 200) | VERIFIED text |
| Kamijo 2026 bioRxiv (737637) | yes (Brian2 E/I CA3); two DG types | N up to 10^5 (abstract: size-invariant 10^4 to 10^5) | active fraction 0.22 to 0.26 or 0.22 to 0.08 (above) | burst-gated MF detonators, fixed in-degree (value not re-read here, F1687 says 80) | settle and recall of cue | not measured | recall 0.975 to 0.51 or 0.97 to 1.0 | VERIFIED (preprint, not peer reviewed) |
| Treves and Rolls 1992 (full text read) | no; analytic | rat DG 1.0 x 10^6, CA3 0.33 x 10^6 (Table 1): 3.03 (DERIVED) | example: fraction a_DG varied over a broad range | up to 46 GC per CA3 cell (text, p. 190); example C_MF = 50, ratio of variances 5; MF "strong, not associatively modifiable" | MF force CA3 pattern "relatively independent of any inputs from recurrent collaterals" during learning; PP carries the retrieval cue | none | none | VERIFIED text |
| Rolls 2013 Front Syst Neurosci 7:74 (PMC3812781) | no; review | rat GC 10^6, CA3 3 x 10^5: 3.33 (DERIVED) | very sparse (no number; cites Jung and McNaughton 1993) | about 46 MF per CA3 cell (dilution 0.000046); optimal 35 to 50 (Treves and Rolls 1992, Cerasti and Treves 2010); PP about 3,600; RC about 12,000 | MF for learning not recall; ACh may help MF dominate RC during learning | none | "interference between the different memories is kept as low as possible"; sparse CA3 a = 0.02 with C_RC = 12,000 gives p_max about 36,000 | VERIFIED text |
| Rolls 2010 Behav Brain Res (doi 10.1016/j.bbr.2010.03.027) | no | not in abstract | not in abstract | "very small number of mossy fibre connections" randomizing effect "important during learning but not recall" | PP cue for recall | none | none | ABSTRACT-ONLY |
| Cerasti and Treves 2010 (PMC2861628) | no; rate model | GC pool not stated in the table I read | P(DG unit active) 0.033; CA3 sparsity 0.1 | 50 DG inputs per CA3 unit, MF strength 1, noise 1 (Table 1); optimum is a few active DG inputs per CA3 cell | new CA3 representation driven solely by MF; PP and RC give "noise" | none | retrieval of a previous "wrong" representation "is not however analysed here" | VERIFIED text |
| Chavlis 2017 (PMC5217096) | yes; DG only | output 2,000 GC; input 10% = 40 active | 2 to 5% of GC (12-dendrite case) | no CA3 | none | none | none | VERIFIED text |
| Casanueva-Morato 2022 arXiv 2206.04924 | yes, SpiNNaker, tiny (11 input neurons) | DG is a spike decoder (recoding block) | not stated | cue passes DG to CA3cue, content arrives at CA3cont unchanged | learn 12 ms, recall 11 ms | none (no DG on/off); non-orthogonal memories (shared neurons 7 and 8) stored | none | VERIFIED text |
| Shrivastava and Chauhan 2024 (PMID 37916507) | yes (abstract) | not in abstract | not in abstract | not in abstract | not in abstract | abstract only: DG output made "almost different" for similar inputs to reduce interference | not in abstract | ABSTRACT-ONLY |
| O'Reilly and McClelland 1994 (PMID 7704110) | no; analytic | not read | not read | not read | not read | abstract only (F1694) | not read | ABSTRACT-ONLY |

## What each source says about the clamp itself

- Treves and Rolls 1992 (VERIFIED, abstract and Fig 3 text): strong, non-modifiable mossy-fibre synapses force a CA3 pattern "relatively independent of any inputs being received from the recurrent collaterals" during learning; the modifiable perforant path carries the retrieval cue. They state the derivation for the mossy fibres is not a simple formal argument (the Gaussian approximation fails with so few synapses) and give an illustration only: C_MF = 50, ratio of variances 5, a broad range of DG activity gave information in the required range.
- Rolls 2013 (VERIFIED): "during storage, strong signals, in the order of mV for each synaptic connection, are provided by the mossy fiber inputs to dominate the RC activations"; ACh turns down the RC efficacy so the mossy fibres dominate during learning.
- Myers and Scharfman 2011 (VERIFIED): the clamp is built in as a mode (RC off in storage). Not tested with RC on during storage.
- Aguiar 2006 (VERIFIED): a single active mossy fibre is not supposed to fire a CA3 cell; selection comes from short-term facilitation of consistently active MF (Sec 8.3). Different from a one-spike detonator.
- In our code a single DG spike (25 mV) exceeds the 15 mV gap, so the model is on the detonator side. This is a statement about our settings only (DERIVED), not a judgement.

## Searches run

Engine names: epmc = Europe PMC REST search (hitCount); epmc(core) = Europe PMC core record by EXT_ID; epmc(fulltext) = Europe PMC fullTextXML or NCBI efetch for a known PMCID; arxiv = arXiv API or PDF; crossref = Crossref works query; openalex; s2 = Semantic Scholar; web = WebSearch tool; fetch = direct download. OpenAlex (no key) returned "Rate limit exceeded" and Semantic Scholar HTTP 429; both attempted once more after earlier audits had the same problem (recorded as failed). PubMed was not needed (Europe PMC indexes MED records).

| # | Engine | Exact query | Results | Useful |
|---|---|---|---|---|
| 1 | epmc | TITLE:"quantitative theory of the functions of the hippocampal CA3 network" | 1 (PMC3691555, Rolls 2013 Front Cell Neurosci 7:98) | no, wrong journal (not the 7:74 paper) |
| 2 | epmc | TITLE:"computational theory of episodic memory formation in the hippocampus" AND AUTH:"Rolls" | 1 (PMID 20307583, Rolls 2010) | abstract only |
| 3 | epmc | AUTH:"Rolls ET" AND PUB_YEAR:2013 AND (TITLE:"hippocampus" OR TITLE:"CA3" OR TITLE:"dentate") | 2 | yes: PMC3812781 "The mechanisms for pattern completion and pattern separation in the hippocampus" is Front Syst Neurosci 7:74 |
| 4 | epmc | TITLE:"Rolls" AND TITLE:"mixed" AND PUB_YEAR:2013 AND TITLE:"hippocampus" | 0 | no |
| 5 | epmc | TITLE:"Chavlis" OR (AUTH:"Poirazi P" AND TITLE:"dentate gyrus" AND PUB_YEAR:2017) | 2 | yes: PMC5217096 |
| 6 | epmc | AUTH:"Casanueva-Morato D" OR AUTH:"Casanueva-Morato" | 1 (PMID 38941736) | abstract: CA3 only, no DG |
| 7 | epmc | TITLE:"spiking neural network" AND TITLE:"hippocampus" AND TITLE:"episodic" AND PUB_YEAR:2023 | 0 | no |
| 8 | epmc | EXT_ID:37916507 | 1 (Shrivastava and Chauhan, doi 10.1080/10255842.2023.2275544) | abstract only |
| 9 | epmc | (TITLE:"dentate gyrus" OR ABSTRACT:"dentate gyrus") AND (TITLE:"SpiNNaker" OR ABSTRACT:"SpiNNaker") AND ABSTRACT:"CA3" | 0 | no |
| 10 | epmc | (ABSTRACT:"dentate gyrus") AND ABSTRACT:"CA3" AND (ABSTRACT:"spiking neural network" OR ABSTRACT:"spiking network") AND (ABSTRACT:"interference" OR ABSTRACT:"overlap" OR ABSTRACT:"orthogonal") AND ABSTRACT:"memor*" | 0 | no |
| 11 | epmc | TITLE:"sparse-learning" AND TITLE:"hippocampus" | 0 | no (paper is on arXiv) |
| 12 | epmc(core) | EXT_ID:20307583 ; EXT_ID:38941736 ; EXT_ID:37916507 (one each) | 3 abstracts | Rolls 2010 abstract |
| 13 | epmc(fulltext) | NCBI efetch db=pmc id=2976779 (Myers and Scharfman incl. appendices in the back matter) | full text | yes, read: Methods, Results, Appendix 1 and 2 |
| 14 | epmc(fulltext) | PMC2861628 (Cerasti and Treves) | full text | yes, text and Table 1; table symbols lost in XML, values read from the table cells |
| 15 | epmc(fulltext) | PMC3812781 (Rolls 2013) ; PMC5217096 (Chavlis) ; PMC3691555 (opened, not used) | full text | yes |
| 16 | web | Treves Rolls 1992 "Computational constraints suggest the need for two distinct input systems to the hippocampal CA3 network" pdf oxcns | 10 | yes: oxcns.org/papers/163_Treves+Rolls92.pdf |
| 17 | fetch | oxcns.org/papers/163_Treves+Rolls92.pdf (pdftotext) | full text | yes (three guessed oxcns URLs before it returned 404) |
| 18 | crossref | query.bibliographic = Treves Rolls 1992 Computational constraints suggest the need for two distinct input systems to the hippocampal CA3 network | 2 | DOI 10.1002/hipo.450020209 confirmed |
| 19 | crossref | query.bibliographic = Casanueva-Morato spike-based hippocampus CA3 SpiNNaker | 6 | yes: IJCNN 2022, ISCAS 2023 demo, TETC 2023 titles (not opened except the arXiv version) |
| 20 | arxiv | all:"sparse-learning spike-based hippocampus memory model" | 1 (2206.04924) | yes, full PDF read |
| 21 | fetch | arxiv.org/pdf/1704.07526 (Chua and Tan) | full text | yes: 0.76 and 0.51, 80 of 3,200, noise switch values |
| 22 | fetch | era.ed.ac.uk item 0d455321-..., bitstream d4b910b6-.../download (Aguiar thesis); pdf page 144 rendered | full text | yes: Fig 8.2, Table 8.1, Table 8.4, Sec 8.4 |
| 23 | local | scratchpad text of Kamijo 2026 (2026.07.09.737637), downloaded earlier in this session by another agent | text | yes: 0.975 to 0.51 re-checked |
| 24 | openalex | search=Casanueva-Morato hippocampus spiking ; search=spiking neural network CA3 dentate gyrus mossy fibre pattern separation interference memories lesion | HTTP "Rate limit exceeded" (no key) | no |
| 25 | s2 | query=Casanueva-Morato spiking hippocampus dentate gyrus CA3 SpiNNaker | HTTP 429 | no |

Counts: epmc 11 searches, epmc(core)/fulltext 4, crossref 2, arxiv 1, web 1, fetch 3, local 1, failed 2 (OpenAlex, Semantic Scholar).

## Unreachable or not read

- Aguiar 2006: the without-DG wiring and the values of Fig 8.2 are only from the figure; Fig 8.3 (topographic EC-DG) not read.
- Myers and Scharfman: Figs 3, 4, 8, 11 values not read (text statistics only).
- Rolls 2010 and O'Reilly and McClelland 1994: abstract only (paywalled; no open copy found).
- Shrivastava and Chauhan 2024: paywalled, abstract only; sizes, DG sparsity and the SMRITI comparison numbers not available.
- Casanueva-Morato: the 2022 to 2024 journal versions (IJCNN, TETC, Neural Networks 2024 doi 10.1016/j.neunet.2024.106474) not opened except arXiv 2206.04924 and the 2024 abstract.
- Edinburgh thesis: only Aguiar 2006 was opened; no second Edinburgh DG-CA3 thesis was found.
- Chua and Tan DG-to-CA3 in-degree 3 at 0.4 nS comes from facts F1563 (earlier audit); not re-opened in this task. Kamijo MF in-degree 80 likewise from F1687.
- OpenAlex and Semantic Scholar rate limits (no key); no result from either.

## Facts added

F1744 to F1760 in facts/facts.csv (17 rows, used-in = this file). Order: Myers and Scharfman (F1744 to F1747), Aguiar (F1748 to F1750), Treves and Rolls (F1751, F1752), Rolls 2013 (F1753), Rolls 2010 (F1754), Cerasti and Treves (F1755), Chua and Tan (F1756), Chavlis (F1757), Casanueva-Morato (F1758), our DG layer (F1759), NOT FOUND row (F1760).
