# Redo claim 3: false cells / precision under partial cue in CA3 and autoassociative models

Date 2026-11-08. Research only. No email sent to any service. Tools: WebFetch to Europe PMC REST, OpenAlex (no key, no mailto), Semantic Scholar graph API, PMC pages. Several reading steps were done by a small summarising model on the fetched page, so every number below is "as extracted", not hand-checked against the PDF.

## Queries tried (15 fetches/searches, 12 distinct formulations)
1. OpenAlex: "CA3 attractor network model overlapping memories false positive spurious cells recruited partial cue" (noisy, 0 useful hits)
2. Europe PMC: CA3 AND "pattern completion" AND (precision OR "false positive" OR spurious) AND (model OR simulation): 320 hits, top 25 screened by title
3. Europe PMC: (memory retrieval OR pattern completion) AND spiking AND (overlapping assemblies/memories/patterns) AND (false OR spurious OR precision): 35 hits
4. Europe PMC: Fiebig & Lansner and Chrysanthidis titles (Fiebig and Lansner 2017 "Memory consolidation / novelty-facilitated plasticity" titles not found as exact title; 2014 Fiebig & Lansner found)
5. OpenAlex: Knoblauch Palm memory capacities structural plasticity (found related Knoblauch papers, not the 2010 one)
6. OpenAlex: Knoblauch Palm iterative retrieval block coding (not found there; found in Europe PMC as 2020)
7. Europe PMC title search: Guzman 2016, Kastellakis 2016, Knoblauch & Palm 2020, Litwin-Kumar & Doiron 2014 (all four found)
8. Europe PMC: title words spurious/crosstalk/retrieval quality/intrusion AND associative memory/attractor/Hopfield/CA3 (10 hits; Monasson-Rosay, Benedetti 2026 etc.)
9. Europe PMC: combined abstract terms spurious/false positive/intrusion/retrieval errors AND CA3/hippocampal (0 hits, query too strict)
10. Europe PMC: pattern completion/associative memory AND spiking AND "false positives"/"false alarms"/"wrongly active"/"incorrectly active"/"spurious activation"/"extra neurons" (104 hits, mostly irrelevant; kept Stockel 2017)
11. Semantic Scholar citation graph of Guzman 2016 (cited_by, 100 records, screened by title): gave Kopsick 2024, Kamijo 2026, Wu & Maass 2025, Li/Magee 2023, Kim & Kim 2025, Benedetti 2026
12. Full-text reads (PMC): Kim & Kim 2025, Chrysanthidis 2025, Meissner-Bernard 2025 (eLife site), Kastellakis 2016, Kopsick 2024, Wu & Maass 2025.
Blocked (HTTP 403): Science (Guzman), MIT Press (Knoblauch & Palm). Not searched/read at all in this pass: Rolls & Treves, Hasselmo, Bennett 1994, Kali & Dayan, de Almeida, Cutsuridis, Renno-Costa, Nicola & Clopath, Willshaw, Amit & Fusi, Tsodyks & Feigelman, Zenke 2015, Fiebig & Lansner 2017, Tome 2024, Chua & Tan, Knoblauch 2010. These stay open.

## Findings table
| Paper | Ref | Read | Network size | Cue | False-cell / precision / error reported | Location |
|---|---|---|---|---|---|---|
| Kopsick, Kilgore, Adam, Ascoli 2024, J Comput Neurosci 52:303 | doi 10.1007/s10827-024-00881-3, PMID 39285088, PMC11470887 | Full text (first ~100k chars; formula images unreadable) | 84,053 neurons, ~75k PCs (implied) | 50% degradation default (138 of 275 PCs), range 25-97.5% | NO false-cell counts or precision. Reports "pattern reconstruction accuracy" (PCC based) and "pattern specificity" (% , cued vs non-cued assembly firing; formula not legible). 3 assemblies, 50-600 cells, 5% default overlap, sweep 1-50%. Accuracy flat to 20% overlap, >30% at 50% overlap; "specificity fell substantially" | Fig 3d, 4b, 5, 6, 7; Methods "Quantification of auto-association and pattern completion". No specificity numbers extracted |
| Kim & Kim 2025, PLoS Comput Biol | doi 10.1371/journal.pcbi.1013267, PMID 40623085, PMC12244581 | Full text (first ~100k chars) | 2,400 E + 120 I CA3 | Cue shares neurons with engrams; 50% overlap cue main case | NO false-cell counts. Reports retrieval success rate (one assembly dominates). ~80% success at 50% overlap cue; 0.1 overlap ~70% vs ~30% without selective inhibition (read off figures, approximate). Engrams ~10 cells | Fig 6, 8D, 8H, 9D, 10D |
| Wu & Maass 2025, Nat Commun 16:342 | doi 10.1038/s41467-024-55563-6, PMID 39747916, PMC11695864 | Full text (first ~100k chars) | 25,000 input, 39,000 memory (CA1 analog) | 33% of 1s masked; up to 30% shared 1s between items | NO precision/false positives. Uses relative dissimilarity (Hamming distance of masked trace to original / mean distance between items), reconstruction error HD(r(x'),x)/HD(x,x') | Fig 2E, 3C-D, 4, 5D-E |
| Kastellakis, Silva, Poirazi 2016, Cell Rep | doi 10.1016/j.celrep.2016.10.015, PMC5149530 | Full text | 400 E + 100 I | Recall by driving S1 | NO false or precision numbers. Coding cells 29.5% +/- 0.9% (somatic) of 400 at recall; Treves-Rolls sparseness | Fig 2A-D, 4-6 |
| Chrysanthidis et al. 2025, Sci Rep 15 | doi 10.1038/s41598-025-12611-5, PMC12316876 | Full text (first ~100k) | 8,640 E, 1,152 I | stimulation parameters, no cue fraction | Not quantified; hit rate of behavioural task only; patterns non-overlapping | Fig 1-5, Table 2 |
| Meissner-Bernard et al. 2025, eLife | doi 10.7554/elife.96303 | Full text (first ~100k) | 4,000 E, 1,000 I | subsets of an assembly of 100 E cells | No wrong-cell fraction given; "whole assembly recruited" qualitative. Assemblies share 16% in continual-learning test | Fig 3-supp 1A, Fig 6A-C |
| Knoblauch & Palm 2020, Neural Comput 32:205 | doi 10.1162/neco_a_01247, PMID 31703176 | Abstract only (full text 403) | recurrent nets up to ~1e5 neurons | iterative retrieval from partial cue | Capacity/information per synapse (peak ~0.2 bit/synapse at ~1e5 neurons). Output noise is the standard quantity in this theory, but NOT verified in this paper | not checked |
| Kamijo, Nakajima, Aihara 2026, bioRxiv | doi 10.64898/2026.07.09.737637 | Abstract only | spiking CA3 size-invariance tested at N = 1e4 to 1e5 | not stated | Abstract names "failure modes" (under-completion vs runaway); no error values in abstract. Worth reading in full | unread |
| Benedetti, Brunel, Marinari, Pereira-Obilinovic 2026, Phys Rev Lett | doi 10.1103/wjsd-xzlq, PMID 42705269 | Abstract only | Hopfield-type | | Spurious overlaps lower mean input, sparsen activity, raise capacity. Theory of crosstalk, not a count of wrong cells | unread |
| Litwin-Kumar & Doiron 2014, Nat Commun 5:5319 | doi 10.1038/ncomms6319, PMID 25395015 | Abstract only | large cortical spiking net | | Assembly formation, not completion precision | unread |
| Guzman et al. 2016, Science 353:1117 | doi 10.1126/science.aaf1836, PMID 27609885 | not read (403) | | | unknown | |
| Stockel et al. 2017, Front Comput Neurosci | doi 10.3389/fncom.2017.00071, PMC5572441 | Abstract only | spiking binary associative memory benchmark | | benchmark of hardware vs software output; error count plausible but unchecked | unread |

## Verdict
Not found with these 12 query formulations: a CA3 or autoassociative model with 1,000 or more cells that prints a count of wrongly active cells, or precision, under a partial cue with shared cells. Seven models read in full or large part (table) report completion only as success rate, correlation, Hamming/dissimilarity, or a specificity percentage. Therefore the claim in the strict form stands for those papers, but it is NOT closed:
- Closest competitor: Kopsick 2024. Same scale and design (275-cell assemblies, 50% cue, 5% to 50% shared cells), 75k PCs. It reports a "specificity" that compares firing in non-cued assemblies to the cued one, which is a precision-like measure but is per assembly and its formula and numbers were not readable. Our claim must say "no cell-level false-cell count or precision", not "no specificity measure". Next step: read the Methods formula and Fig 7 from the PDF or supplementary.
- Not read: the classical theory (Willshaw, Amit-Fusi, Tsodyks-Feigelman, Knoblauch 2010/2020 full text) prints output noise (wrong ones per pattern) for sparse binary memories, often at n of 1e3 to 1e5. That would be a counter-example for non-spiking autoassociative networks with shared pattern cells. Also unread: Rolls & Treves, Bennett 1994, Kali & Dayan, de Almeida, Cutsuridis, Renno-Costa, Nicola & Clopath, Zenke 2015, Fiebig & Lansner 2017, Tome 2024, Chua & Tan.
- Numbers from memory: none used in the table.

## Design implications
1. Reword the claim: "no spiking CA3 model we found reports cell-level false counts and precision under a 50% cue with shared cells". Keep Kopsick 2024 as the named nearest comparator and compare our precision against their specificity once its formula is read.
2. Report in the same units as competitors too: add a PCC-based reconstruction accuracy and a specificity (cued vs non-cued assembly firing) beside precision, so results can be compared directly with Kopsick 2024 and sweep overlap (1 to 50%) as they did.
3. Add a Hamming-style error (false + missed cells over cue-masked cells) for comparison with Wu & Maass.
4. Before publishing the novelty claim, finish: Knoblauch & Palm 2020 full text (output noise), Knoblauch 2010, Fiebig & Lansner 2017, Tome 2024, Kamijo 2026 full text.
