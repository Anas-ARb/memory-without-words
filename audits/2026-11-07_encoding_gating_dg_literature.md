# Encoding-phase gating and DG sparsity in CA3 models: literature (2026-11-07)

Literature only. No code changed, no run started, no design and no recommendation. Facts F1673 to F1695 added to facts/facts.csv (used-in = this file). No email or personal detail sent to any service (generic client name, no Unpaywall). Tags: VERIFIED (read in full text, place given), ABSTRACT-ONLY, FIGURE-READ, DERIVED (arithmetic shown), NOT FOUND, NOT VERIFIED.

**Bar used.** An example counts only if (1) a rule is stated (gate, or DG sparsity/strength change) AND (2) the effect on other memories' cells, their overlap, or interference between memories was tested with the mechanism on against off (or at two levels). "Present but not tested" and "tested on something else" go to near misses.

## Plain counts

| | meets the bar | of which spiking | with counted other-memory cells or core overlap, on vs off | near misses |
|---|---|---|---|---|
| Topic A, encoding-phase gating | 3 (Hasselmo 1991/92 piriform; Barkai 1994 piriform, abstract only; Hasselmo 2002, qualitative, not verified) | 1 (Barkai 1994, biophysical cells, abstract only) | 0 | 8 |
| Topic B, DG sparsity or DG strength | 3 (Kamijo 2026; Chua and Tan 2017; Myers and Scharfman 2011) | 2 fully (Kamijo, Chua and Tan); Myers is a threshold-unit network | 0 with CA3 core overlap counted between memories; Myers measures output overlap (Hamming) of CA3 patterns, DG threshold swept (rate-type units) | 7 |

Plain statement. No published spiking CA3 model was found that (a) switches off the encoding-phase silencing of recurrent CA3 and (b) counts how many cells of other stored memories get wired in. For topic A the on/off evidence is in non-spiking or non-hippocampal (piriform) models, with the effect given as a performance score, not as cells of other memories. For topic B the tests found change DG activity or DG cell reuse and read the effect from recall, SNR or output overlap, not from CA3 core overlap between memories. Searches cannot prove absence (see search log; full texts of Hasselmo 1992, 1995, Barkai 1994, Kunec 2005, Hasselmo 2002 were not obtained).

## Topic A: comparison table

Our model first. "Shared cells" = whether stored memories share cells in that model.

| Model | Spiking, size | Mechanism and parameters | Shared cells | What was tested | Measured effect | Tag |
|---|---|---|---|---|---|---|
| **Ours (a0/our_ca3_settings.py, results/our_ca3_settings.json)** | yes; CA3 8,000 E (slice 2964 to 10964) + 1,000 I; DG 1,600 + 80 DGi; EC 1,284 | CA3 to CA3 in-degree mean 455.7, weight 2.98 (units as in code); BTSP plateau 300 ms, window 0.145, wmax 3.0; DG to CA3 in-degree 20.0, w 25.0; EC to CA3 in-degree 192.6, w 4.5; no gating of recurrent CA3 during encoding | yes (cells of other memories active in a plateau window are wired in) | n/a | partial cue recruits other memories' cells (problem statement) | DERIVED from code output |
| Hasselmo, Anderson, Bower 1991 (NIPS) (F1673, F1674) | no; rate units, N = 10, M = 10 | intrinsic weights scaled (1-c), learning rate scaled (1-c), c 0 to 0.9 | yes, dense vectors, all units active | c = 0 vs c > 0, performance rho = separation of outputs vs inputs over all M memories | performance rises with c ("larger values of acetylcholine enhance performance"); y axis of Fig 4 labelled 1.1 to 1.7; plotted values NOT READ; rises then falls with time (overlearning) | VERIFIED text; magnitude NOT FOUND |
| Hasselmo, Anderson, Bower 1992 J Neurophysiol (F1675) | no (same piriform model, full paper) | suppression of intrinsic fibres during learning; excitability change | patterns not stated in abstract | suppression on vs off; with and without excitability change | "greatly enhanced"; "prevents previously stored patterns from interfering with the storage of new patterns"; excitability alone speeds learning but increases interference decay | ABSTRACT-ONLY |
| Barkai, Bergman, Horwitz, Hasselmo 1994 (F1676) | yes, biophysical: 240 pyramidal + 58 + 58 interneurons | ACh: suppress intrinsic synaptic transmission and adaptation during learning | yes, "multiple overlapping patterns" | suppression on vs off, adaptation on vs off at recall | without suppression: old patterns' recall interferes with learning, runaway growth of excitatory synapses, no accurate recall; with it: recall "without interference from other learned patterns"; no numbers in abstract | ABSTRACT-ONLY |
| Hasselmo, Bodelon, Wyble 2002 (F1677) | no (analytic/network, size NOT FOUND) | encoding: EC strong, CA3 transmission weak, CA3 LTP strong; retrieval: reverse, depotentiation; cycle 100 to 300 ms | associations share the cue cell (reversal task) | theta (phase split) vs no theta | Fig 6 legend as relayed: with no theta new and old associations similar in strength; no counted values | NOT VERIFIED (fetch-tool summary of lab HTML) |
| Hasselmo and Wyble 1997 (F1679) | no | scopolamine = ACh effects removed in model | word populations | blockade on vs off | encoding of new items impaired, old retrieval spared; review adds more proactive interference; no numbers | ABSTRACT-ONLY |
| Hasselmo, Schnell, Barkai 1995 (F1680) | no (rate, CA3) | cholinergic suppression of recurrent synapses | not stated | suppression level varied | sets how far activity follows new input vs stored representations; no numbers | ABSTRACT-ONLY |
| Kunec, Hasselmo, Kopell 2005 (F1681) | biophysical CA3 (size NOT FOUND) | theta halves: DG input to a subset of CA3 cells plus EC to others (encode), cue (retrieve) | not stated | no on/off of the split in abstract | none in abstract | ABSTRACT-ONLY |
| Kim and Kim 2025 (F1353, F1355, F1683, F1684) | yes, CA3 2,400 E / 120 I | PP, Rc, Sc silenced in 120 ms encoding phase, still update by STDP from DG-driven timing | non-overlapping engrams in most tasks; overlap 0 to 0.3 in one (F1360) | gate NOT tested off; selective E-to-I plasticity was tested on vs off | stated "prevents interference from previously learned memories"; Fig 11: competition from earlier memory still blocks full convergence on the new one | VERIFIED (stated, not tested) |
| Bush 2010 (F1682) | yes, 100 E | global ACh Phi: recurrent weights x 1/Phi, plasticity x Phi; theta inhibition ceased at recall | no (disjoint, orthogonal patterns) | not removed in any run | none | VERIFIED (present, not tested) |
| Hummos, Franklin, Nair 2014 (F1686) | yes, 527 Izhikevich cells | ACh 0/1/2: recurrent suppressed 85%, EC 50%, MF enhanced 49% | one stored pattern | ACh level at retrieval | CA3 correlation to the stored pattern lower at high ACh; no other memory exists | VERIFIED (text); values in figure not read |

### Does gating reduce the wiring of other memories' cells, and by how much?

NOT FOUND as a count. What exists:
- Rate or piriform models show on against off with a score (Hasselmo 1991, F1673/F1674) or a qualitative statement (Barkai 1994, F1676; Hasselmo 1992, F1675). The only numeric hint is the axis range 1.1 to 1.7 of a performance ratio (values not read), so the size of the reduction in cross-memory wiring is not recoverable.
- The mechanism and the failure it addresses are stated in the same terms as our problem (F1678): retrieval at plastic recurrent synapses during encoding makes "each prior retrieved memory become associated with the newly encoded memory". This is a review statement, not a new test.
- The spiking CA3 models that include a gate (Kim and Kim, Bush, Hummos) either never remove it or have no second memory.

## Topic A: per mechanism, evidence and strength

| Mechanism | Models using it | Tested on vs off? | Strength |
|---|---|---|---|
| Cholinergic suppression of recurrent synapses during learning | Hasselmo 1991/1992, Barkai 1994, Hasselmo 1995, Hasselmo and Wyble 1997, Bush 2010 (as 1/Phi), Hummos 2014 | on vs off: Hasselmo 1991/92, Barkai 1994 (piriform); level varied: Hasselmo 1995, Hummos (one memory); present only: Bush | moderate for the principle, weak for transfer: piriform, N 10 to 240, effect as a score or qualitative |
| Theta-phase separation of encoding and retrieval | Hasselmo 2002, Kunec 2005, Kim and Kim 2025 | not verified (2002), abstract only (2005), not tested (Kim and Kim) | weak |
| Gate stated, other mechanism tested | Kim and Kim (selective E-to-I plasticity; F1354 to F1360) | the gate itself no | the tested part is a different mechanism |

Near misses for A (reason): Kim and Kim 2025 (gate not tested off); Bush 2010 (not tested, disjoint memories); Hummos 2014 (one memory); Kunec 2005 (abstract only, no on/off stated); Hasselmo 1995 (abstract only, no cross-memory count); Hasselmo and Wyble 1997 (abstract only); Cutsuridis, Cobb, Graham 2010 (CA1 microcircuit, interneuron ablations, not a recurrent gate; abstract read only); Pirazzini and Ursino 2025 (neural mass, not spiking; abstract read only); Menschik and Finkel 1998 (66-compartment CA3, ACh deprivation changes attractor dynamics; abstract read, truncated); Meeter, Murre, Talamini 2004 (ACh mode shift driven by dentate novelty; connectionist; no overlap test in abstract).

## Topic B: comparison table

| Model | Spiking, size | DG manipulation and parameters | Shared cells | What was tested | Measured effect | Tag |
|---|---|---|---|---|---|---|
| **Ours** | yes; DG 1,600 + 80 DGi; CA3 8,000 E | DG to CA3 in-degree 20.0, weight 25.0; no DG sparsity sweep | yes | n/a | n/a | DERIVED from code output |
| Kamijo, Nakajima, Aihara 2026 bioRxiv (F1687, F1688) | yes: spiking E/I CA3 and Brian2 spiking DG (and a point-LIF DG), mossy-fibre burst-gated | young-cell fraction 0 to 0.4 changes DG active fraction; mossy-fibre in-degree 80 | patterns share cells by DG code; input overlap varied (collapse "insensitive to input overlap", Ext Data Fig 5); core overlap not reported | young fraction 0 vs 0.4, two young-cell types | excitability-only: DG fraction 0.22 to 0.26, CA3 active fraction 0.11 to 0.23, recall 0.975 to 0.51; inhibition-recruiting: DG fraction 0.22 to 0.08, recall 0.97 to 1.0; binary k-WTA CA3 stays 1.0; collapse read as "attractor crosstalk / pattern interference" | VERIFIED (preprint, not peer reviewed) |
| Chua and Tan 2017 arXiv (F1689, F1690) | yes: EC 1,024, DG 3,200, CA3 3,200 E + 800 I, NEST | 80 DG cells per memory (80/3200 = 2.5%, DERIVED); fresh block with old weights zeroed vs reuse | yes: 100-cell random CA3 engrams "may overlap with previously encoded memories" | DG fresh vs reused, 200 memories; 16 noise-source switches including disjoint CA3 blocks | last 40 of 200 memories SNR 0.76 (fresh) vs 0.51 (reused; chance 0.5); reused: more CA3 cells fire per stimulus, inhibitory plasticity erases engrams; recurrent plasticity co-activates overlapping engrams at 96 or 160 EC cells | VERIFIED; disjoint-block SNR values (Table 1) not extracted |
| Myers and Scharfman 2011 (F1691) | threshold units (spike or not), 1,000 GC, 300 CA3 | GC threshold swept (0.75 default); input density 5, 10, 20%; patterns N 10, 20, 50; CA3 to DG backprojection on vs off | yes, patterns have set input overlap | DG threshold, density, N; backprojection on vs off | threshold near 0 or >= 1: separation lost in DG and CA3; standard model: no CA3 separation at 10% density, fails for N > 10; with backprojection separation at 5% and 10% and at N = 20; about 30% of CA3 active | VERIFIED text; figures not read |
| Cendron, Figuerola, Barbosa 2026 (F1692) | yes, from Hippocampome.org | neurogenesis level and iGC excitability | not stated | neurogenesis varied | CA3 pushed sparser, same direction as DG; no numbers | ABSTRACT-ONLY |

Near misses for B: Kim and Kim 2025 (F1685; >85% of input pairs fully separated in the DG, but DG not manipulated); Aguiar 2006 thesis (mossy fibres removed: recall unchanged, per audits/2026-11-05_hippocampal_snn_sources.md, not re-read here; tests retrieval, not separation of stored memories); Hummos 2014 (DG correlation unchanged by ACh, one memory); Treves and Rolls 1992 (F1693) and O'Reilly and McClelland 1994 (F1694) (analytic, not spiking); Finnegan and Becker 2015 (F1695; DG only, more overlapping codes from hyperexcitable young cells); Cerasti and Treves 2010 (rate model; MF connectivity swept for spatial information; interference not analysed, text says previous-memory interference is "not analysed here"); Faghihi and Moustafa 2015, Chavlis 2017 (DG only, no CA3; abstracts read).

### Effect of DG sparsity on CA3 core overlap and false recall

NOT FOUND as CA3 core overlap between memories in a spiking model. Closest numbers: Kamijo (recall 0.975 to 0.51 when DG active fraction rises 0.22 to 0.26 and CA3 fraction 0.11 to 0.23; recall 0.97 to 1.0 when DG fraction falls to 0.08) and Chua and Tan (SNR 0.76 vs 0.51). Both read the effect from recall, not from core overlap. Myers and Scharfman give output Hamming overlap but in a threshold network.

## Topic B: per mechanism, evidence and strength

| Mechanism | Models | Tested on vs off or swept? | Strength |
|---|---|---|---|
| Lower DG activity fraction keeps CA3 sparse and stable | Kamijo 2026, Cendron 2026 (abstract), Myers and Scharfman 2011 | swept or two levels: yes | moderate for direction; one preprint plus one abstract-only; sizes 10^4 to 10^5 (Kamijo) |
| Non-reused (disjoint) DG cells per memory | Chua and Tan 2017 | fresh vs reuse: yes | moderate; effect large (0.76 vs 0.51) but confounded with weight deletion (old memories erased) |
| Mossy fibre strong, not modifiable, forces new CA3 pattern | Treves and Rolls 1992, O'Reilly and McClelland 1994 | analytic only | principle, not a spiking test |
| DG removed | Aguiar 2006 (recall only) | yes, recall unchanged | does not bear on storage overlap |

## Searches run

Engine names: epmc = Europe PMC REST search; epmc(abs) = Europe PMC fetch of the abstract for a known paper (query given); openalex = OpenAlex; web = WebSearch tool; fetch = WebFetch tool or direct download. Result counts are hitCount (total) unless stated. OpenAlex returned HTTP 429 (no key, no email allowed) on four attempts each, so no OpenAlex result was obtained.

| # | Engine | Exact query | Results | Useful |
|---|---|---|---|---|
| 1 | epmc | TITLE:"theta" AND TITLE:"encoding" AND TITLE:"retrieval" AND (hippocamp* OR CA3) AND (model OR simulation) | 12 | yes (Hasselmo 2002, Kunec 2005, Pirazzini 2025, Cutsuridis) |
| 2 | epmc | TITLE:"Hasselmo" OR AUTH:"Hasselmo ME" AND (TITLE:"cholinergic" OR TITLE:"acetylcholine") AND (model OR network) AND (TITLE:"memory" OR TITLE:"hippocamp*") | 4 | yes (Hasselmo 1992) |
| 3 | epmc | TITLE:"acetylcholine" AND TITLE:"associative memory" AND (model OR "network") | 2 | partly |
| 4 | epmc | TITLE:"theta rhythm" AND TITLE:"reversal of prior learning" | 1 | yes (Hasselmo 2002) |
| 5 | epmc | TITLE:"acetylcholine" AND TITLE:"associative memory" | 2 | no new |
| 6 | epmc | (TITLE:"hippocamp*" OR TITLE:"CA3") AND TITLE:"cholinergic" AND (TITLE:"model" OR TITLE:"network" OR TITLE:"simulation") AND (TITLE:"encoding" OR TITLE:"retrieval" OR TITLE:"recurrent") | 0 | no |
| 7 | openalex | Hasselmo Wyble Wallenstein encoding and retrieval of episodic memories cholinergic GABAergic modulation hippocampus model | HTTP 429 | no |
| 8 | openalex | Hasselmo Wyble free recall and recognition network model hippocampus scopolamine | HTTP 429 | no |
| 9 | openalex | Hasselmo acetylcholine and learning in a cortical associative memory Neural Computation 1993 | HTTP 429 | no |
| 10 | epmc | AUTH:"Hasselmo ME" AND (TITLE:"encoding" OR TITLE:"episodic" OR TITLE:"free recall") AND (TITLE:"model" OR TITLE:"simulat*") | 4 | yes (SPEAR 2025 review, Hasselmo and Wyble 1997) |
| 11 | epmc | (TITLE:"dentate gyrus" OR TITLE:"mossy fiber*" OR TITLE:"mossy fibre*") AND (TITLE:"CA3") AND (TITLE:"model" OR TITLE:"computational" OR TITLE:"network") AND (TITLE:"pattern separation" OR TITLE:"pattern completion" OR TITLE:"interference" OR TITLE:"storage") | 2 | yes (Cendron 2026) |
| 12 | epmc | (TITLE:"dentate gyrus" OR TITLE:"granule cell*") AND TITLE:"sparsity" AND (TITLE:"model" OR TITLE:"computational" OR TITLE:"CA3") | 1 | yes (Cendron 2026) |
| 13 | epmc | (ABSTRACT:"spiking" AND ABSTRACT:"CA3" AND ABSTRACT:"dentate gyrus" AND (ABSTRACT:"pattern separation") AND (ABSTRACT:"model" OR ABSTRACT:"simulation")) | 8 | yes (Kamijo 2026, Cendron, Kim and Kim, Wang 2025, Nolan 2011) |
| 14 | epmc(abs) | DOI:10.1016/s0166-4328(97)00048-x | 0 | no |
| 15 | epmc(abs) | AUTH:"Hasselmo ME" AND AUTH:"Wallenstein" AND TITLE:"episodic" | 1 | partly (1996 abstract, no mechanism numbers) |
| 16 | epmc(abs) | TITLE:"Encoding and retrieval in a model of the hippocampal CA1 microcircuit" | 1 | near miss (CA1) |
| 17 | epmc(abs) | DOI:10.1016/j.brainresbull.2025.111465 | 1 | near miss (neural mass) |
| 18 | epmc(abs) | DOI:10.1002/hipo.450020209 | 1 | yes (Treves and Rolls) |
| 19 | epmc(abs) | TITLE:"Free recall and recognition in a network model of the hippocampus" | 1 | yes |
| 20 | epmc(abs) | TITLE:"Dynamics of learning and recall at excitatory recurrent synapses and cholinergic modulation in rat hippocampal region CA3" | 1 | yes (abstract only) |
| 21 | epmc(abs) | TITLE:"Hippocampal conjunctive encoding, storage, and recall: avoiding a trade-off" | 1 | near miss (analytic) |
| 22 | epmc(abs) | AUTH:"Norman KA" AND TITLE:"Modeling hippocampal and neocortical contributions to recognition memory" | 1 | no (recognition, rate) |
| 23 | epmc(abs) | TITLE:"Modulation of associative memory function in a biophysical simulation of rat piriform cortex" | 1 | yes (Barkai 1994) |
| 24 | epmc(abs) | TITLE:"Mode shifting between storage and recall based on novelty detection in oscillating hippocampal circuits" | 1 | near miss |
| 25 | epmc(abs) | TITLE:"Neuromodulatory control of hippocampal function" AND AUTH:"Menschik" | 1 | near miss |
| 26 | epmc(abs) | TITLE:"Effects of cholinergic" AND (TITLE:"model" OR TITLE:"simulation") AND (TITLE:"interference" OR TITLE:"CA3") | 0 | no |
| 27 | epmc | (ABSTRACT:"dentate gyrus" OR ABSTRACT:"mossy fib*") AND ABSTRACT:"CA3" AND (ABSTRACT:"lesion*" OR ABSTRACT:"ablat*" OR ABSTRACT:"removing" OR ABSTRACT:"without") AND (ABSTRACT:"computational model" OR ABSTRACT:"network model" OR ABSTRACT:"simulat*") AND ABSTRACT:"interference" | 0 | no |
| 28 | epmc | (TITLE:"dentate gyrus" OR TITLE:"mossy fib*") AND (TITLE:"CA3") AND (TITLE:"spiking" OR TITLE:"integrate-and-fire" OR TITLE:"biophysical") | 2 | no new |
| 29 | epmc | ABSTRACT:"mossy fib*" AND ABSTRACT:"overlap" AND (ABSTRACT:"CA3 model" OR ABSTRACT:"model of CA3" OR ABSTRACT:"CA3 network model") AND ABSTRACT:"memories" | 0 | no |
| 30 | epmc(abs) | TITLE:"Neurogenesis paradoxically decreases both pattern separation and memory interference" | 1 | near miss |
| 31 | epmc(abs) | TITLE:"A computational model of pattern separation efficiency in the dentate gyrus with implications in schizophrenia" | 1 | near miss |
| 32 | epmc(abs) | TITLE:"Pattern separation in the dentate gyrus: a role for the CA3 backprojection" | 1 | yes (Myers and Scharfman; full text via NCBI efetch PMC2976779) |
| 33 | epmc(abs) | TITLE:"Dendrites of dentate gyrus granule cells contribute to pattern separation by controlling sparsity" | 2 | near miss |
| 34 | epmc(abs) | DOI:10.1152/jn.00731.2004 ; DOI:10.1162/089976602317318965 ; DOI:10.1152/jn.1992.67.5.1230 (one fetch each) | 1 each | yes (abstracts) |
| 35 | epmc(abs) | DOI:10.21203/rs.3.rs-10576222/v1 ; DOI:10.1162/neco_a_01762 ; DOI:10.1002/hipo.20777 (one fetch each) | 1 each | Cendron abstract yes; Wang 2025 and Nolan 2011 no (no off test in abstract) |
| 36 | web | Hasselmo Bodelon Wyble 2002 theta separate phases encoding retrieval reversal of prior learning pdf | 10 | yes (lab HTML copy) |
| 37 | web | Kunec Hasselmo Kopell 2005 Encoding and retrieval in the CA3 region theta-phase separation pdf | 10 | no full text |
| 38 | web | Hasselmo Anderson Bower 1992 "Cholinergic modulation of cortical associative memory function" J Neurophysiol 67 1230 full text units patterns performance | 10 | yes (led to NIPS 1990 version) |
| 39 | web | Hasselmo 1993 "Acetylcholine and learning in a cortical associative memory" Neural Computation 5 32 pdf | 10 | no full text |
| 40 | fetch | people.bu.edu/hasselmo/HasselmoBodelonWyble.html | 1 page | partly (summary by fetch tool) |
| 41 | fetch | papers.nips.cc 1990 b2eb7349 PDF (pdftotext) | 1 | yes, read in full |
| 42 | fetch | bu.edu/hasselmo/ACh.html | 1 | no numbers |
| 43 | fetch | PMC pmid 15728768 (browser check page), journals.physiology.org jn.00731.2004 (403), jneurosci.org Hasselmo 1995 PDF (3 URLs, not a PDF) | 0 text | no |
| 44 | fetch | NCBI efetch PMC12700495, PMC9121438, PMC2861628, PMC4031055, PMC2976779, PMC6577857 | 6 | PMC12700495, PMC9121438, PMC2976779 read; PMC6577857 scan, abstract only; PMC2861628 skimmed |
| 45 | fetch | arXiv 1704.07526 PDF | 1 | yes (Chua and Tan) |
| 46 | fetch | researchsquare.com/article/rs-10576222/v1 | 1 | no (title only) |
| 47 | local | Kim and Kim full text in facts/papers/text; Bush full text (scratchpad ft/PMC2895637); Kamijo 2026 text (scratchpad ft/2026.07.09.737637.txt) | 3 | yes |

## What could not be obtained

- Full text of Hasselmo 1992 (J Neurophysiol), Hasselmo 1993 (Neural Comput), Hasselmo, Schnell, Barkai 1995, Barkai 1994, Hasselmo and Wyble 1997, Hasselmo, Wyble, Wallenstein 1996, Kunec 2005, Hasselmo 2002 as a primary PDF. Their on vs off magnitudes, network sizes and overlap are therefore NOT FOUND.
- Fig 4 values of Hasselmo 1991 (axis 1.1 to 1.7 only), Fig 4B values of Hummos 2014, Table 1 of Chua and Tan, Figs 3 to 8 of Myers and Scharfman.
- Cendron 2026 full text.
- OpenAlex (rate limited without key; no email may be sent).
- Not searched: Rolls and colleagues' later DG-lesion simulations, Schapiro 2017, Rennó-Costa 2010, Hunsaker and Kesner experimental DG-lesion work (experiments, not models).
