# DG stage checklist: sourced biological numbers (2026-11-11)

Web reading only. No file downloaded, no email or personal identifier sent anywhere, no .env read. Tools: WebSearch (standard), WebFetch (public pages: NCBI efetch PMC XML, Europe PMC REST search without email parameters, bioRxiv). Important limit: WebFetch passes each page through a small summariser model, so every "text read" below is the summariser's extraction of the page, not my own reading of raw text. Where it said a number was only in a figure, I did not read the figure. Numbers marked VERIFIED are ones the extraction quoted from the Results text or legends; ABSTRACT-ONLY means abstract or search snippet only.

Facts appended to facts/facts.csv as F1783 to F1819 (37 rows). Existing facts already covering parts of these topics: F1277 to F1282, F1662, F1663 (GoodSmith 2017 and Diamantaki 2016 active fractions, overlap), F1285 (Leutgeb 2007 abstract), F1365 (Knierim and Neunuebel 2016), F1670, F1671 (Schmill 2023, Denny 2014 CA3), F0800, F0802, F0813 (McHugh 2007, Kheirbek 2013), F1765 (LPP and MPP unitary EPSPs onto GCs), F0062 and F0182 (EC layer II origin). Existing audit items on active fraction, Senzai 2+ fields (6.6%) and Alme 2010 are in 2026-11-08_item15_dg_literature.md and are not repeated.

## Queries run

WebSearch (standard), 17 queries, 0 hard failures, several returned no numbers:
1. Hainmueller Bartos 2018 Nature dentate gyrus granule cells place cells two-photon imaging stability across days (used: found PMC7115829, Cholvin 2022)
2. Neunuebel Knierim 2014 CA3 retrieves coherent representations from degraded input DG population correlation cue mismatch (used: PMC3904133)
3. dentate gyrus granule cells two-photon calcium imaging same environment across days overlap of active cells percentage chance level stable ensemble (used: Cholvin, Deng 2013 pointer; no percentage overlap found)
4. Tuncdemir 2022 dentate gyrus granule cells parallel processing sensory cue spatial information place cells fraction two-photon (qualitative only)
5. Liu 2012 Nature optogenetic stimulation of a hippocampal engram ... DG cells percent reactivated c-fos ChR2 overlap chance (PMC3331914)
6. Denny 2014 Neuron Hippocampal memory traces ... DG reactivation context A percent c-fos EYFP (PMC4169172)
7. Ryan Roy Pignatelli Arons Tonegawa 2015 Science engram cells retain memory under retrograde amnesia DG reactivation percent (abstract only, no percentages)
8. Senzai Buzsaki 2017 Neuron ... granule cells and mossy cells place cells percent fields (PMC5293146)
9. granule cells global remapping rate remapping two different environments fraction of cells active in both environments dentate gyrus calcium imaging mice (found Kim 2022 bioRxiv, Danielson 2016)
10. Nakashiba 2012 Cell young dentate granule cells ... TeNT retrieval (PMC3319279 later)
11. dentate gyrus lesion colchicine spatial memory acquisition versus retention already learned water maze effect size Lee Kesner 2004 DG retrieval (qualitative only)
12. Madronal 2016 Nature Communications ... ; Bernier 2017 dentate gyrus recall context (PMC4802048, PMC5490069)
13. lateral perforant path medial perforant path proportion of synapses on granule cell dendrites outer third middle third Amaral number of entorhinal inputs per granule cell (no synapse proportion found)
14. dentate granule cells conjunctive coding object and place lateral entorhinal medial entorhinal input in vivo recording ... (Kim Jung Royer 2020, Zhang 2020)
15. Leutgeb 2007 Science pattern separation dentate gyrus CA3 morphing box population vector correlation ... (abstract only; no numbers)
16. McNaughton 1989 dentate gyrus colchicine lesion rats spatial memory ... Sutherland (abstract only)
17. retrograde rabies tracing dentate granule cells inputs lateral versus medial entorhinal cortex ratio ... (Sun 2017, Vivar 2012 pointer)

WebFetch, 27 calls:
- NCBI efetch db=pmc rettype=xml for: 3904133 (Neunuebel, two calls incl. offset 100000), 7115829 (Hainmueller), 9585038 (Cholvin), 3602953 (turned out to be an eLife Insight, no numbers), 3602954 (Deng 2013), 3331914 (Liu 2012), 4169172 (Denny), 5583719 (Ryan, abstract only), 5293146 (Senzai), 4962695 (Danielson), 5490069 (Bernier, abstract only), 4802048 (Madronal), 3319279 (Nakashiba), 7486408 (Kim Jung Royer 2020), 7523402 (Zhang 2020), 6021988 (Woods, abstract only), 5396130 (Sun 2017), 3580993 (a Vivar-related review, no numbers).
- bioRxiv full text 10.1101/2022.09.06.506812 (Kim 2022).
- Europe PMC REST search (no email): Lee and Kesner title (ok), Nakashiba title (ok), Jeltsch colchicine (0 hits), McNaughton 1989 (0 hits), PMID 28546308 (ok), PMID 31641051 (ok).
- Failed or empty (6): Europe PMC fullTextXML for PMC3904133 and PMC7115829 (HTTP 500 each), pmc.ncbi.nlm.nih.gov article page for PMC7115829 (reCAPTCHA page), dspace.mit.edu Nakashiba PDF (404), Europe PMC McNaughton (0 hits), Europe PMC Jeltsch (0 hits).

## Topic 1. DG pattern separation in vivo

| Quantity | Value | Species, prep | Source | DOI / PMID | Location | Tag | Fact |
|---|---|---|---|---|---|---|---|
| CA3 vs DG population coherence under cue mismatch (mean vector, collapsed over 4 angles) | CA3 greater than DG, p < 0.001; not significant at 180 deg (p = 0.166); vector lengths only in figure | rat, tetrodes | Neunuebel and Knierim 2014 | 10.1016/j.neuron.2013.11.017 / 24462102 | Fig 5B | VERIFIED | F1784 |
| Single-unit cue control (Rayleigh) | CA3 p < 0.001 at all angles; DG only 45 and 90 deg (p < 0.04) | same | same | same | Fig 6 | VERIFIED | F1785 |
| Ensembles with significant clustering | CA3 11/40 (28%), DG 1/29 (3%), chi-square(1) = 6.77, p < 0.01 | same | same | same | Fig 7D | VERIFIED | F1786 |
| Units recorded | 399 CA3 and 341 DG; 146 CA3 (37%) and 96 DG (28%) included | same | same | same | Results | VERIFIED | F1783 |
| DG decorrelation at 45 deg and above | already in project | rat | Knierim and Neunuebel 2016 | existing | | VERIFIED | F1365 |
| Cue-mismatch population correlations, GC, mossy cell, pCA3 | all low (numbers not read) | rat, tetrodes | GoodSmith 2019 | 10.1523/jneurosci.0940-19.2019 / 31641051 | abstract | ABSTRACT-ONLY | F1819 |
| DG vs EC input correlation (e.g. "DG decorrelates more than its EC input") | not found as a number | | | | | NOT FOUND | none |
| Leutgeb 2007 morphing: GC and CA3 correlations | qualitative only (small shape change decorrelates GC coincidence; larger change recruits new CA3 cells, not new DG cells); no number | rat | Leutgeb 2007 | 10.1126/science.1135801 | abstract | ABSTRACT-ONLY | F1285 |

Not found with these queries: a measured DG vs EC population-vector correlation pair for a small environment change (queries 2, 15, plus the 2026-11-08 audit queries). The nearest quantitative contrasts are the CA3 vs DG ones above (28% vs 3% clustered ensembles, and CA3 significant at all angles vs DG only at 45 and 90 deg).

## Topic 2. Granule cell place fields and stability

| Quantity | Value | Species, prep | Source | DOI / PMID | Location | Tag | Fact |
|---|---|---|---|---|---|---|---|
| Active GCs on a belt, day 1 | 7.3 +- 2.7% of GCs (MCs 70.6 +- 10.7%) | mouse, silicon probe, 2323 putative GCs | Kim, Jung and Royer 2020 | 10.1038/s41467-020-18351-6 | Results | VERIFIED | F1797 |
| GCs with one place field | 1.6 +- 0.5% day 1 (n = 14) to 20.2 +- 3.3% days 13 to 20 (n = 41); multi-field 5.8 +- 2.2% to 11.8 +- 1.6%; 64% of spatially modulated GCs single-field on familiar belt | same | same | same | Results, Discussion | VERIFIED | F1797 |
| Fields appear and disappear across days | emergence 43.1 +- 6.6% (days 1 to 7) vs 19.9 +- 5.1% (days 10 to 20); extinction 34.6 +- 5.6% vs 21.5 +- 3.5% (p = 0.06) | same | same | same | Results | VERIFIED | F1798 |
| Active neurons with a clear place field (all subfields pooled) | about 35% | mouse, two-photon | Hainmueller and Bartos 2018 | 10.1038/s41586-018-0191-2 | Fig 1f | VERIFIED | F1792 |
| Place cells per experiment, familiar vs novel | 30.50 vs 16.42 (12 experiments, P = 0.066) | same | same | same | Ext Data Fig 3f | VERIFIED | F1793 |
| Across-day stability, GCs | stable "throughout all days" in familiar context; PV stability high (GC), intermediate (CA1), low (CA2/3); CA2/3 map correlation across more than 2 days below chance; numeric correlations only in figures | same | same | same | Fig 3 and 4, Ext Data Fig 3c | VERIFIED (qualitative) | F1794 |
| GCs with place field in one session of two | 16% (34/212) of classified GCs; 1.20 +- 0.08 fields per session; 15% (8/54) of field-bearing sessions had multiple fields | mouse, two environments | Kim et al. 2022 bioRxiv (Cell Rep 2023) | 10.1101/2022.09.06.506812 | Results | VERIFIED (preprint) | F1790 |
| Same-environment repeat, spatial correlation | GC 0.56 +- 0.09 repeat vs 0.20 +- 0.06 different environment (MC 0.56 +- 0.03 vs 0.04 +- 0.02) | same | same | same | Results | VERIFIED (preprint) | F1788 |
| Same-environment repeat, rate overlap | GC 0.51 +- 0.07 repeat vs 0.21 +- 0.03 different (MC 0.65 +- 0.03 vs 0.55 +- 0.02) | same | same | same | Results | VERIFIED (preprint) | F1789 |
| Active GC fraction, in vivo whole-cell | 9.7% (3/31) of active GCs were place cells | mouse, head-fixed | Zhang, Schloegl and Jonas 2020 | PMID 32763145 | Results 2.2 | VERIFIED | F1817 |
| Reactivation of tagged DG cells, same context | not different from chance (reactivation index; t11 = 1.550, p > 0.14; t9 = 0.4784, p > 0.64); different or modified context below chance (t10 = 5.314 and 8.321) | mouse, TetTag | Deng, Mayford and Gage 2013 | 10.7554/eLife.00312 | Fig 3, 6 | VERIFIED | F1803 |
| DG engram reactivation, A vs B | greater in A than B (p < 0.0001) at 5 days; none at 30 days; percentages not in text | mouse, ArcCreERT2 | Denny et al. 2014 | PMC4169172 | Fig 3 | VERIFIED (p only) | F1805, F1806 |
| ChR2 and c-fos DG overlap, two different contexts | at chance, n = 5; percentages in figure only | mouse | Liu et al. 2012 | 10.1038/nature11028 | Fig 4f-g | VERIFIED (qualitative) | F1804 |
| Mature vs young GC sample and event rate | 7,950 mature and 446 young GCs; 0.10 vs 0.15 transients per min | mouse, two-photon | Danielson et al. 2016 | 10.1016/j.neuron.2016.02.019 | Fig S2C | VERIFIED | F1800 |
| Cue cells and place cells distinct GC groups | qualitative | mouse, two-photon | Tuncdemir et al. 2022 | Cell Rep 38:110257 | abstract | ABSTRACT-ONLY | F1807 |
| Existing: active fraction per environment, GCL 9%, single field in identified GCs, rate overlap between rooms 0.15 +- 0.02 | in project | rat | GoodSmith 2017; Diamantaki 2016 | existing | | VERIFIED | F1277 to F1282, F1662 |

Same-memory repeat overlap (the gap flagged before): the first direct numbers found are Kim 2022 (rate overlap 0.51, spatial correlation 0.56 for GCs when the same environment is repeated, against 0.21 and 0.20 for a different environment) and Deng 2013 (DG reactivation index at chance for the same context, below chance for different ones). No source gave a day-to-day percent overlap of the active GC ensemble in calcium imaging, nor a Jaccard value. Not found with these queries (1, 3, 5, 6, 7 plus the six extra fetches of full texts): the percentages for Liu 2012, Denny 2014 and Ryan 2015 reactivation (in figures only, or text unavailable). Note that Hainmueller 2018 and Cholvin 2022 give only significance and qualitative stability in text.

## Topic 3. Global vs rate remapping across distinct environments

| Quantity | Value | Species, prep | Source | DOI / PMID | Location | Tag | Fact |
|---|---|---|---|---|---|---|---|
| GC session pairs with a field in both environments | 22% (29/133) of pairs with a field in at least one; no chance baseline | mouse | Kim et al. 2022 | 10.1101/2022.09.06.506812 | Fig 4C | VERIFIED (preprint) | F1787 |
| Remap index from PV correlation | different shape GC 0.57 (bootstrap 0.49, CI 0.25 to 0.68); same shape GC 0.21 (0.19, CI 0 to 0.41) | same | same | same | Fig 3G-H | VERIFIED (preprint) | F1791 |
| Remapping between mazes in the same room (index >= 0.2) | GC 36.7% (11/30), MC 61.3% (68/111), CA3 55.6% (80/144); GC less than MC (P = 0.028) | mouse, silicon probe | Senzai and Buzsaki 2017 | 10.1016/j.neuron.2016.12.011 | Fig 6 | VERIFIED | F1799 |
| Context specificity, DG vs CA1, CA2/3 | DG PV not different between contexts (P = 0.051); CA1, CA2/3 P = 0.004 | mouse, two-photon | Hainmueller and Bartos 2018 | 10.1038/s41586-018-0191-2 | Fig 2e | VERIFIED | F1794 |
| Left vs right DG, different contexts | left map correlation close to zero (global remapping); right substantially higher; day 5 rate difference 0.73 +- 0.012 vs 0.68 +- 0.017 | mouse, two-photon | Cholvin and Bartos 2022 | 10.1038/s41467-022-34039-5 | Fig 3 | VERIFIED | F1795 |
| Cells active in more than one of 4 rooms; GCL | one cell; 9% active per environment | rat | GoodSmith 2017 | existing | | VERIFIED | F1662, F1279 |

Important: the sources disagree on how much DG remaps (Hainmueller 2018 low context specificity in GC place maps; Kim 2022 and the left DG of Cholvin near zero correlation between environments). A model line should be a range, not one value.

## Topic 4. Encoding vs retrieval

| Quantity | Value | Species, prep | Source | DOI / PMID | Location | Tag | Fact |
|---|---|---|---|---|---|---|---|
| DG lesion vs perforant path lesion, Hebb-Williams | DG lesion mainly impaired encoding (error drop within a day); PP lesion mainly retrieval (between days); no effect size | rat | Lee and Kesner 2004 | 10.1002/hipo.10167 / 15058484 | abstract | ABSTRACT-ONLY | F1808 |
| Colchicine DG lesion | more than 75% of GCs destroyed, severe spatial learning deficits in 3 tests, pyramidal cells mostly spared | rat | McNaughton et al. 1989 | not read | abstract | ABSTRACT-ONLY | F1809 |
| Optogenetic DG inhibition in context fear | during training: acquisition impaired; during recall: no impairment in the training context unless discrimination from a similar neutral context was needed; generalisation up; extinction impaired | mouse | Bernier et al. 2017 | 10.1523/JNEUROSCI.3029-16.2017 / 28546308 | abstract | ABSTRACT-ONLY | F1812 |
| DG inhibition, trace conditioning | recall on the treatment day unaffected; next-day recall impaired; CA1 learning plasticity asymptote 130%, depotentiated, back to control only after day 12; n = 9 to 10 | mouse | Madronal et al. 2016 | PMC4802048 | Fig 2, 3, 5 | VERIFIED | F1813, F1814 |
| Old-GC output blocked (TeTX): similar-context discrimination | mutants discriminate across all trial blocks, controls only in the last two; context x genotype F(1,52) = 7.296, p < 0.009 (A vs C); onset block sham 2, IR 3, TeTX 3, IR+TeTX 5 | mouse | Nakashiba et al. 2012 | 10.1016/j.cell.2012.01.046 | Fig 5 | VERIFIED | F1810 |
| Same mutants: pattern completion | 10 s re-exposure freezing deficit p < 0.01; one-cue probe p < 0.05, two-cue p > 0.05, full-cue normal | mouse | same | same | Fig 7 | VERIFIED | F1811 |
| Existing: DG-NR1 KO spares conditioning, impairs similar-context discrimination; Kheirbek 2013 | in project | mouse | McHugh 2007; Kheirbek 2013 | existing | | | F0800, F0802, F0813 |

Reading the numbers: effect sizes with means and n were not retrievable for Lee and Kesner, McNaughton, Bernier (full text not in PMC XML) and Nakashiba (means only in figures). Not found with queries 10, 11, 12, 16 plus fetches of Lee and Kesner, Jeltsch (0 hits), McNaughton (0 hits): freezing percentages with SEM for DG silencing at acquisition vs recall.

## Topic 5. LEC vs MEC input to granule cells

| Quantity | Value | Species, prep | Source | DOI / PMID | Location | Tag | Fact |
|---|---|---|---|---|---|---|---|
| Rabies-labelled presynaptic input to GCs | lateral EC 52.84 +- 1.56% of input (index 8.49 +- 0.46); medial EC 11.50 +- 0.88% (index 1.86 +- 0.20); 5 cases, 32 to 228 starter cells. Starter type to be confirmed (paper is about mossy cells; summary said granule cells) | mouse | Sun et al. 2017 eNeuro | PMC5396130 | Table 2B | VERIFIED, caveat | F1815 |
| Functional input to young vs mature GCs | LEC majority for new GCs at 21 d; mature GCs balanced (snippet) | mouse, slice | Woods et al. 2018 | 10.1523/JNEUROSCI.1737-17.2018 | abstract | ABSTRACT-ONLY | F1816 |
| Unitary EPSP, LPP vs MPP | 0.43 and 0.47 mV (already in project) | rodent slice | Nozaki 2016 | existing | | VERIFIED | F1765 |
| Conjunctive synaptic input to GCs | active non-place: 6 single, 6 periodic, 6 conjunctive of 28; silent 4, 3, 5 of 28; place GCs 2 conjunctive of 3 | mouse in vivo whole-cell | Zhang et al. 2020 | PMID 32763145 | Fig 4J | VERIFIED | F1818 |
| Object-related GC fields | GC fields within 5 cm of a landmark 50.0 +- 5.4% (days 1 to 7), 43.4 +- 4.3% (days 10 to 20); MC 70.2 and 49.6% | mouse | Kim, Jung and Royer 2020 | 10.1038/s41467-020-18351-6 | Fig 6e-f | VERIFIED | F1798 |
| Proportion of lateral vs medial perforant path synapses per GC | not found | | | | | NOT FOUND | none |
| LEC vs MEC conjunction in the same GC | not found as a direct measurement; Zhang 2020 lists LEC object cells as a likely source | | | | | NOT FOUND | F1818 note |

Not found with queries 13, 14, 17 plus the earlier audit queries: synapse counts or fractions from lateral vs medial perforant path per GC, and a direct test of LEC and MEC conjunction in granule cells.

## Lines this supports (suggested checklist lines)

1. DG decorrelates more than CA3 under a controlled input mismatch: CA3 population coherence significantly above DG (p < 0.001, Neunuebel 2014, F1784) and clustered ensembles CA3 28% vs DG 3% (F1786). A model line: ratio of clustered ensemble fraction CA3 over DG of at least several-fold. No "DG vs EC" correlation number exists in what I found, so do not add that line without a new source.
2. Repeat of the same environment keeps GC activity: rate overlap about 0.5 (0.51 +- 0.07) and spatial correlation about 0.56 +- 0.09 for the same environment, against about 0.2 for a different environment (Kim 2022 preprint, F1788, F1789). Pass line suggestion: same-memory repeat at least about 2.5 times the different-memory value. Include a caution that this is a preprint and one lab.
3. Active fraction and fields: about 7% of GCs active on a belt in mouse (F1797), 9% in rat (F1279), 9.7% of active GCs are place cells in whole-cell (F1817) while about 64% of spatially modulated GCs have one field (F1797); fields per GC session 1.20 +- 0.08 (F1790).
4. Cross-environment: about 22% of GC session pairs share a field (F1787, no chance baseline), so GC remapping is largely by population change (also F1662: one GCL cell active in more than one of 4 rooms). Rate remapping may be partial (GC remap index 0.57 for different shapes, 0.21 for same shape, F1791).
5. Reactivation vs chance: DG reactivation for the same context is not above chance by the reactivation index (Deng 2013, F1803), and different contexts are below chance. A line should say "different contexts overlap less than chance", not "same context overlaps more than chance".
6. Encoding vs retrieval: DG silencing impairs acquisition strongly but not recall of a learned memory in the training context unless similar contexts must be discriminated (Bernier 2017, F1812; Nakashiba 2012 TeTX F1810, F1811; Lee and Kesner F1808). A line could be: with DG lesioned at recall time, full-cue recall stays near normal, partial-cue recall falls (Nakashiba p < 0.05 for one cue, p > 0.05 for two cues).
7. EC input: lateral EC supplies about 4.6 times the labelled input of medial EC (52.84% vs 11.50%, F1815, derived ratio, caveat on starter type), while unitary EPSPs onto GCs are similar (0.43 vs 0.47 mV, F1765). A model could keep equal synaptic weights but many more LEC-type input cells.

Gaps listed above are "not found with these queries", not proof of absence. The summariser step is a limitation: re-open the cited PMC page for any number before it goes into a pass line.

## Working DG models (40a part 2)

Date 2026-11-11. Web reading only. WebFetch passes each page through a small summariser, so every "read" below is the summariser's extraction of NCBI efetch XML, not raw text; long articles were read only for the character ranges stated. Two PDF fetches (Guzman via the ISTA repository, Kim and Lim arXiv) were auto-saved by the fetch tool to its own tool-results folder; I did not request or open them (they were unreadable compressed bytes). No email or identifier sent; no .env read. New facts: F1820 to F1836 (17 rows) in facts/facts.csv.

Corrections to the brief: Guzman et al. 2021 is in Nature Computational Science (not Nature Communications) and has no in vitro tests in the abstract; Braganza et al. 2020 is "Quantitative properties of a feedback circuit predict frequency-dependent pattern separation" (Braganza, Mueller-Komorowska, Kelly, Beck, eLife), not a sparse-connectivity paper; the sparse-connectivity paper is Cayco-Gajic, Clopath, Silver 2017 and models the cerebellar granule layer, not the DG.

### Queries run

WebSearch (standard), 10 queries, 0 failures:
1. Chavlis Petrantonakis Poirazi 2017 Dendrites of dentate gyrus granule cells ... sparsity (used: PMC5217096, ModelDB 206372)
2. Guzman 2021 ... pattern separation entorhinal cortex-dentate gyrus-CA3 network (used: abstract, journal correction)
3. Madar Ewell Jones 2019 Pattern separation of spiketrains ... (used: PMC6437159)
4. Braganza Beck Vandael Pernia-Andrade Jonas 2020 sparse connectivity ... eLife (used: found true title and authors)
5. Yim Hanuschkin Wolfart 2015 Intrinsic rescaling of granule cells ... (used: abstract only, ModelDB 185355)
6. Cayco-Gajic Clopath Silver 2017 Sparse synaptic connectivity ... (used: PMC5653655)
7. Severa Parekh James Aimone 2017 combinatorial model for dentate gyrus sparse coding (used: abstract only)
8. Myers Scharfman 2009 hilar cells pattern separation computational approach (used: found PMC2976779 and Kim and Lim PMC9666645)
9. Guzman Nature Computational Science 2021 ... PMC full text ... (failed to find full text)
10. Braganza Mueller-Komorowska Kelly Beck 2020 ... PMC (used: PMC7032930)
11. Aimone Wiles Gage 2009 computational influence of adult neurogenesis ... (used: abstract level only)

WebFetch: NCBI efetch db=pmc XML for PMC5217096 (two ranges), PMC6437159 (three calls, first 100000 characters only), PMC7032930 (two ranges, 0 to 200000), PMC2976779, PMC5653655, PMC9666645 (front matter and abstract only), PMC3812781 (first 100000 characters); modeldb.science/185355 and /51781 (descriptions only); Europe PMC REST for the Guzman DOI (not in PMC, not open access). Failed or unreadable: eLife article page (error page), ISTA Guzman PDF, arXiv 2109.12731 PDF (compressed bytes). Not fetched: Treves and Rolls 1992 (already F1751 to F1753), Aimone 2009 (PMC2670434 not opened), Severa full text.

### Comparison table

N/S = not stated in the text I read. Tags: VERIFIED = numbers read in full text via the summariser (ranges noted); ABSTRACT-ONLY = abstract, search summary or ModelDB page only.

| Model | Cells (GC / mossy / interneurons / EC) | GC active fraction | EC input and connection | Inhibition | Plasticity | Metric | Input overlap vs output overlap | Output below input for similar inputs? | DOI / PMID | Tag |
|---|---|---|---|---|---|---|---|---|---|---|
| Chavlis 2017 (F1820 to F1823) | 2000 / 80 / 100 BC, 40 HIPP (MOPP none) / 400 EC afferents | design target about 5% (2 to 5%); 12/6/3 dendrites give about 5/10/20%; MC loss 9% | Poisson 40 Hz, 10% of afferents active (40 of 400); each GC gets a random 20% of EC | BC perisomatic and HIPP dendritic feedback, plus winner-take-all within each cluster of 20 GCs | none (fixed weights) | f1 (Hamming distance normalised by sparsity), f2 (rate distance); no Pearson | distance input f1 0.1, 0.2, 0.3, 0.4 gives output f1 0.43, 0.52, 0.59, 0.64 (12 dendrites); f2 0.16 to 0.66 | yes (output distance greater in all 4 rows, 200 pairs) | 10.1002/hipo.22675 / 27784124 | VERIFIED (text up to 200000 chars) |
| Madar, Ewell, Jones 2019 (in vitro target, F1824 to F1826) | real GCs, 102 sets from 28 GCs (adolescent), 35 sets from 14 GCs (adult) | GC output 6.3 +- 0.3 Hz; N/S as fraction | stimulation in outer molecular layer (lateral perforant path), Poisson trains about 11.9 +- 0.7 Hz, 2 s, 5 trains per set | slice, natural (gabazine only in CA3 test) | none (spike train transfer) | Pearson R_input vs R_output, 10 ms bins | R_output below R_input in all 102 sets; decorrelation about 70% of R_input for every input set (Fig 2e); example R_input 1, 0.76, 0.65, 0.48, 0.21; R_input 0.11 not significant (p = 0.1, Fig 6b); absolute R_output N/S in text | yes (largest effective decorrelation for most similar inputs, p < 0.0001); FS, mossy cells and CA3 decorrelate equal or less | 10.1038/s41598-019-41503-8 / 30918288 | VERIFIED (first 100000 chars) |
| Braganza 2020 (F1827, F1828) | 2000 / 60 / 24 BC, 24 HIPP-type (HC) / 400 PP afferents | slice saturates at about 4% GCs (2.2 +- 0.7% at IPSC saturation); model value in figures only | 24 of 400 PP active; each PP onto 100 random GCs; 10 Hz or 30 Hz modulated, 600 ms | feedforward (BC gets PP) plus feedback, BC local, HC global; MC to GC removed | none stated | Pearson R of population rate vectors, area between R_out curve and identity (dR_out) | feedback contribution dR_out 0.04 +- 0.01 (10 Hz) to 0.09 +- 0.01 (30 Hz) for 0.9 < R_in < 1, d = 4.1; full-model curves in figures | yes (model reduced correlation for similar patterns, stronger at gamma) | 10.7554/eLife.53148 / 32077850 | VERIFIED (chars 0 to 200000) |
| Myers and Scharfman expanded model (F1829; 2009 base, abstract only) | 1000 (10 lamellae of 100) / 30 / 12 HIPP + 1 per lamella / 200 EC | threshold spiking; fraction N/S; input density default 10% | binary 200-element patterns, density 5, 10, 20%; connection probability N/S (Appendix) | interneurons and hilar cells; no k-winners | none in DG (Hebbian in CA3 only) | normalised Hamming distance (percent of E) | separation at input density 5% (significant), none at 10%, fails at 20% (input HD above output HD); numbers in figures | yes at 5%, no at 10 and 20% | 10.1002/hipo.20516 (2009) ; PMC2976779 | VERIFIED (partial: Appendix not read) |
| Cayco-Gajic 2017 (F1830; cerebellar analogy) | about 480 GC / none / Golgi tested only in supplement / about 180 mossy fibre rosettes | GC sparser than input via threshold 3; fractions swept | random, in-degree 4 default (2 to 5 best, 16 dense), 80 um ball | tonic GABA, threshold; no feedback | learning only in downstream perceptron | classifier learning speed; Pearson; population correlation | normalised population correlation below 1 for sparse; Pearson decorrelation not visible; learning up to 8-fold (simple), 4-fold (detailed) faster; numbers per pair N/S | yes by population correlation, not by Pearson | 10.1038/s41467-017-01109-y / 29061964 | VERIFIED (first 100000 chars); not DG |
| Guzman 2021 (F1831) | about 500,000 GC / N/S / PV+ INs / about 50,000 EC (intro) | N/S | N/S | external gamma-modulated plus lateral PV+ inhibition | Hebbian PP synapses push to completion | N/S | N/S | stated qualitatively as efficient separator | 10.1038/s43588-021-00157-1 | ABSTRACT-ONLY |
| Yim 2015 (F1833) | N/S | N/S | N/S | conductance model (Santhakumar base) | structural (sprouting) only | spatiotemporal separation task, N/S | qualitative | leaky GCs restore separation in most hyperexcitable networks | 10.1002/hipo.22373 / 25269417 | ABSTRACT-ONLY |
| Santhakumar 2005 (F1832) | 527 cells total, per type N/S | N/S | PP focal stimulation | basket and hilar | none | no pattern separation test | none | not applicable | ModelDB 51781 | ABSTRACT-ONLY |
| Severa 2017 (F1834) | theory, N/S | arbitrarily sparse | grid cell input | binary threshold | N/S | N/S | none | decorrelated (claim) | 10.1162/neco_a_00905 | ABSTRACT-ONLY |
| Rolls 2013 (F1835) | 1e6 GC vs 300,000 CA3 | "very sparse", no number | competitive learning on EC combinations; count N/S | strong interneuron mutual inhibition | competitive learning (qualitative here) | N/S | none | qualitative | PMC3812781 | VERIFIED (partial) |
| Kim and Lim 2022 (F1836, bonus) | N/S | lowest at default parameters | N/S | MC to BC to GC disynaptic | N/S | N/S | none | qualitative | PMC9666645 | ABSTRACT-ONLY |

Count: 3 models with numeric input vs output results and cell counts (Chavlis 2017, Braganza 2020, Myers and Scharfman 2011 expanded), plus one biological target (Madar 2019) and one cross-system analogy (Cayco-Gajic 2017). Aimone 2009 neurogenesis model was found only as a citation and abstract fragment (no numbers; not in the table, no fact). Treves and Rolls 1992 numbers are already in F1751 to F1753. Not found with these queries: Guzman 2021 overlap numbers (full text not retrievable), absolute R_output per R_input for Madar (figure only), model GC active fractions for Braganza and Myers (figures or appendix).

### What these models agree on

- Sparse GC activity is the first lever: Chavlis targets 5% active (2 to 5%) and loses separation as activity rises to 10 to 20% when dendrites are pruned; Myers and Scharfman lose separation as EC input density goes 5, 10, 20%; slice GC activity saturates at about 4% (Braganza). In all three, separation depends on keeping a few percent of GCs active.
- Inhibition carries the sparsifying step: winner-take-all within clusters (Chavlis), feedback BC and HC inhibition (Braganza, Myers), gamma-modulated and PV+ lateral inhibition (Guzman, abstract). Feedback inhibition adds more at gamma (dR_out 0.04 to 0.09, Braganza).
- Separation is largest for the most similar inputs: Madar in slice (effective decorrelation grows with R_input, normalised decorrelation about 70% of R_input at every level, source wording ambiguous), Braganza (0.9 < R_in < 1 highlighted). Chavlis shows output distance above input distance at all four input distances.
- Hilar cells shape it but are not the base mechanism: mossy cell loss raises activity to 9% (Chavlis), mossy cell and HIPP changes shift separation (Myers 2009 abstract); Braganza removes MC to GC and still separates.
- No tested separator uses synaptic plasticity in the DG stage (Chavlis, Braganza, Myers DG fixed); plasticity appears in CA3 (Myers) or as a completion-pushing factor (Guzman, Hebbian PP). Dendritic structure (Chavlis) and expansion with sparse in-degree (Cayco-Gajic, cerebellum) are secondary levers on sparsity.
- The biological bar from Madar: Pearson R_output clearly below R_input for every input set, on 10 ms bins, for Poisson trains at about 12 Hz. Compare our model on the same metric, not Hamming distance, if the comparison is to the slice data.
