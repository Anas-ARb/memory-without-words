# CA2 biology for the CA2 design note (research reader output, 2026-11-11)

Scope: sourced numbers for a modeller, web reading only (PMC, PubMed, journal pages). No downloads, no identifiers sent.
Tag rule: VERIFIED = number read in the full text page (PMC or journal) through a page reader that returns quoted values; ABSTRACT-ONLY = abstract or search snippet only. A page reader summarises, so a number that decides a design choice should still be re-read in the paper (cost note: 0 EUR).
Already in facts/facts.csv and NOT re-researched (cite ids): F0062 (EC layer II to DG, CA2, CA3), F0746 (iLTD of CA3-to-CA2 feedforward inhibition, sign only), F0803 to F0808 (Hitti and Siegelbaum 2014: YFP+ cells 97.38 +- 0.31% RGS14+, coverage 82.33 +- 2.37% of RGS14+ dorsal CA2; CA2-TeNT spares open field, water maze, contextual fear; impairs social novelty F(1,44)=11.25 and 1 h social memory F(1,29)=24.23), F0809 (Meira 2018, abstract), F0810 (Boehringer 2017, abstract), F0811 (Alexander 2016, abstract), F0884 (Mankin 2015 CA2 rate rise within block), F1103 (Mankin 2015 abstract), F0568/F0668/F1163 (Tukker 2013: 34,810 +- 2,576 synapses per CA2/3 PV basket cell; PV cells in SWRs), F0006 and F1751 (CA3 incl. CA2 about 0.33 x 10^6 cells rat, Treves and Rolls 1992).

## 1. Anatomy

| quantity | value | units | species | prep | source | DOI/PMID | tag |
|---|---|---|---|---|---|---|---|
| CA2 width (molecular definition, PCP4/RGS14) | about 300 (classical definition about 100) | um | mouse | fixed sections | Kohara et al. 2014 Nat Neurosci | doi:10.1038/nn.3614 ; PMC4004172 | VERIFIED |
| CA2 width, dorsal, along pyramidal layer | 405 +- 35 | um | rat (Wistar male, 130 to 160 g) | 50 um coronal sections | Botcher et al. 2014 Front Neuroanat | doi:10.3389/fnana.2014.00104 | VERIFIED (text excerpt up to 100,000 chars) |
| PCP4 / RGS14 co-expression | 98 +- 1 | % | mouse | fixed sections | Kohara et al. 2014 | PMC4004172 | VERIFIED |
| PCP4+ cells overlapping mossy fibre terminals | 82.2 +- 1.1 | % | mouse | fixed | Kohara et al. 2014 | PMC4004172 | VERIFIED |
| RGS14+ cells without complex spines (thorny excrescences) | 43 of 43 | cells | mouse | diolistic | Kohara et al. 2014 | PMC4004172 | VERIFIED |
| PV interneuron density, stratum pyramidale | CA2 24.1e3 +- 1.6e3 ; CA1 13.3e3 +- 1.5e3 ; CA3 9e3 +- 0.3e3 | cells/mm^3 | rat | fixed | Botcher et al. 2014 | fnana.2014.00104 | VERIFIED |
| Calbindin interneuron density, SP | CA2 9.7e3 +- 1.2e3 ; CA1 1.2e3 ; CA3 1.1e3 | cells/mm^3 | rat | fixed | Botcher et al. 2014 | fnana.2014.00104 | VERIFIED |
| PV share of interneurons | CA2 16 +- 5.2 ; CA1 24.1 +- 8.9 ; CA3 18.6 +- 6.2 | % | rat | fixed | Botcher et al. 2014 | fnana.2014.00104 | VERIFIED |
| Hippocampal totals, mouse (bilateral) | DG about 1.25e6 ; CA1 about 0.87e6 ; CA3 about 0.57e6 | cells | mouse | stereology (Murakami 2018, cited second hand) | review citing Murakami et al. 2018 | not fetched | ABSTRACT-ONLY (second hand) |
| CA2 pyramidal cell count, rat or mouse; CA2 share of CA3 | NOT FOUND | | | | | | not found with these queries (see list) |

Marker note: RGS14, PCP4, alpha-actinin-2 used to define borders (Kohara 2014; Botcher 2014; Dudek review). STEP and Amigo2 as markers: not found with a number in the pages read (Amigo2 is only a Cre driver line in the 2023 review).

## 2. Inputs

| quantity | value | units | species | prep | source | DOI/PMID | tag |
|---|---|---|---|---|---|---|---|
| Distal (LIII/SLM-stimulated) EPSP, inhibition blocked | CA2 9.4 +- 1.2 (n=10) vs CA1 1.9 +- 0.4 (n=8) | mV | mouse C57BL/6, 4 to 6 wk | 400 um slice, 33 C, whole-cell | Chevaleyre and Siegelbaum 2010 Neuron | PMID 20510860 ; PMC2905041 | VERIFIED |
| Schaffer (SC) EPSP, inhibition blocked | CA2 10.8 +- 2.2 (n=7) vs CA1 17.5 +- 2.6 (n=8) | mV | mouse | same | same | PMC2905041 | VERIFIED |
| Dentate-molecular-layer (LII) stimulated EPSP | CA2 7.4 +- 0.9 ; CA3 2.8 +- 0.8 | mV | mouse | same | same | PMC2905041 | VERIFIED |
| Feedforward IPSP to SC stimulation | CA2 -13.8 +- 2.4 ; CA1 -12.6 +- 2.9 | mV | mouse | same | same | PMC2905041 | VERIFIED |
| SC EPSP/IPSP ratio | below 1 in CA2 ; about 2 in CA1 | ratio | mouse | same | same | PMC2905041 | VERIFIED |
| PP EPSP vs CA1 (cortical input) | 5 to 6 fold larger in CA2; EPSP triggering AP 7.7 to 20.3 (mean 15.6 +- 0.6, n=27) | fold ; mV | mouse C57BL/6J, 5 to 8 wk | 400 um slice, 31 to 32 C | Sun et al. 2014 eLife | eLife 3:e04551 ; PMC4270080 | VERIFIED |
| Dendritic Na+ spike current threshold; PP paired-pulse ratio | 1.7 +- 0.2 nA (n=10); PPR 1.39 +- 0.06 (n=17) | nA ; ratio | mouse | slice | Sun et al. 2014 | PMC4270080 | VERIFIED |
| EC layer origin of CA2 input | Sun 2014: largely LII (revised from LIII). Kohara 2014: MECII to CA2 -403 +- 14 pA (CA3 -115, CA1 -20); MECIII to CA2 0 pA (n=10) | pA | mouse | slice, optogenetic | Sun 2014; Kohara 2014 | PMC4270080 ; PMC4004172 | VERIFIED |
| LEC vs MEC to CA2 | direct LEC to CA2 required for social memory; MEC input to CA2 weak and not needed | qualitative | mouse | in vivo + slice | Lopez-Rojas et al. 2022 Neuron 110:1559 | doi:10.1016/j.neuron.2022.01.028 | ABSTRACT-ONLY (snippet) |
| CA3 (Schaffer) to CA2 EPSC | -40 +- 33 (n=10) | pA | mouse | slice | Kohara et al. 2014 (Discussion) | PMC4004172 | VERIFIED |
| DG mossy fibre (longitudinal) to CA2 pyramid: exists | EPSC -122 +- 33 (n=23); EPSP 4.7 +- 0.8 mV (n=24); spikes in 22% (5/23) single pulse, 61% (14/23) with 30 Hz x 15 | pA ; mV ; % | mouse | slice, optogenetic | Kohara et al. 2014 | PMC4004172 | VERIFIED |
| Same-slice MF input CA2 vs CA3 | CA2 -66 +- 19 vs CA3 -939 +- 217 pA (n=9 pairs) | pA | mouse | slice | Kohara et al. 2014 | PMC4004172 | VERIFIED |
| MF bouton diameter; longitudinal MF terminal split | CA2 0.97 +- 0.05 um (n=60) vs CA3 2.11 +- 0.1 (n=43); 90% of longitudinal terminals in CA2, 10% CA3 (n=680) | um ; % | mouse | fixed | Kohara et al. 2014 | PMC4004172 | VERIFIED |
| Hypothalamic SuM input | mainly onto CA2 inhibitory neurons; SuM carries a novelty signal; no numbers retrieved | qualitative | mouse | in vivo/slice | Chen et al. 2020 Nature (PMID 32999460); Lopez-Rojas 2022 | PMID 32999460 | ABSTRACT-ONLY |
| PVN vasopressin / oxytocin input strength | NOT FOUND (numbers) | | | | | | not found with these queries |

## 3. Outputs

| quantity | value | units | species | prep | source | DOI/PMID | tag |
|---|---|---|---|---|---|---|---|
| CA2 to CA1 pair EPSC overall | -120 +- 20 (n=28), onset 1.9 +- 0.04 ms | pA ; ms | mouse | slice, optogenetic | Kohara et al. 2014 | PMC4004172 | VERIFIED |
| CA2 to CA1 deep vs superficial | deep -174 +- 33 vs superficial -63 +- 11 (n=14, P<0.001); about 2.5 fold | pA | mouse | slice | Kohara et al. 2014 | PMC4004172 | VERIFIED |
| CA3 to CA1 deep vs superficial (control) | -50 +- 17 vs -42 +- 24 (n=7, P=0.62) | pA | mouse | slice | Kohara et al. 2014 | PMC4004172 | VERIFIED |
| CA2 to CA1 unitary connection | probability about 5% (5 of about 100 pairs); success rate 0.4 to 0.6; potency about -8 pA (about 2x CA3-CA1, about -4 pA) | % ; pA | mouse 4 to 6 wk | slice | Chevaleyre and Siegelbaum 2010 | PMC2905041 | VERIFIED |
| CA2 to CA3 back-projection | CA2 recruits feedforward inhibition in CA3; chronic CA2 silencing gives CA3 hyperexcitability, ripple-rate discharges (see F0810) | qualitative | mouse | slice + in vivo | Boehringer et al. 2017 Neuron | doi:10.1016/j.neuron.2017.04.014 ; PMID 28472661 | ABSTRACT-ONLY (also F0810) |
| CA2 pyramid to CA2 basket cell EPSP | 1.7 +- 0.9 (wide arbor), 2.4 +- 1.5 (narrow arbor); CA1 1.8 +- 1.1 mV; first-EPSP failures 17.1% (wide) vs 1.5% (narrow) | mV ; % | rat | paired slice recordings | Mercer et al. 2012 Hippocampus 22:43 | PMID 20882544 | ABSTRACT-ONLY (snippet of table) |
| CA2 recurrent (CA2 to CA2 pyramid) connectivity | NOT FOUND (number) | | | | | | not found with these queries |
| CA2 to lateral septum | projection exists, Avpr1b-dependent facilitation; no numbers retrieved | qualitative | mouse | slice | Leroy et al. 2018 Nature (cited in 2023 review) | s41586-018-0772-0 | ABSTRACT-ONLY (second hand) |

## 4. Inhibition

| quantity | value | units | species | prep | source | DOI/PMID | tag |
|---|---|---|---|---|---|---|---|
| CA2 IPSP, SC stimulation | -13.8 +- 2.4 (CA1 -12.6 +- 2.9) | mV | mouse | slice | Chevaleyre and Siegelbaum 2010 | PMC2905041 | VERIFIED |
| Distal LIII IPSP | CA2 -3.7 +- 1.2 ; CA1 -2.3 +- 0.4; LIII EPSP/IPSP 3 to 4 in CA2 | mV ; ratio | mouse | slice | same | PMC2905041 | VERIFIED |
| PV basket to CA2 pyramid IPSP | -1.31 +- 0.63 (narrow arbor), -0.84 +- 0.47 (wide); CA1 -1.23 +- 0.52 | mV | rat | paired slice | Mercer et al. 2012 | PMID 20882544 | ABSTRACT-ONLY (snippet) |
| PV synaptic inputs per CA2/3 PV basket cell | 34,810 +- 2,576 | synapses | rat | in vivo | Tukker 2013 (F0668) | PMID 23595740 | VERIFIED (fact id) |
| PV+ IPSC larger in CA2 than CA1 (optogenetic); persistent DOR depression in CA2 vs transient in CA1 | qualitative in abstract | | mouse | slice | Piskorowski and Chevaleyre 2013 J Neurosci 33:14567 | doi:10.1523/JNEUROSCI.0649-13.2013 ; PMID 24005307 | ABSTRACT-ONLY (full text blocked by captcha) |
| iLTD of IPSCs, DOR agonist DPDPE 0.5 uM, 15 min | SR IPSCs 77.7 +- 4.8% of baseline; SLM IPSCs 87.0 +- 2.5% (n=6) | % of baseline | mouse C57BL/6 male, 6 to 9 wk | 400 um slice, 33 C | Nasrallah, Piskorowski, Chevaleyre 2015 eNeuro | PMC4596021 (see F0746) | VERIFIED |
| CA3-evoked excitation after iLTD | fEPSP/pop-spike facilitation: 162.2 +- 17.7% of baseline (n=5) with intact GABA, 99.8 +- 4.2% with GABA blockers | % | mouse | slice | Nasrallah et al. 2015 | PMC4596021 | VERIFIED |
| CA2 vs CA3 inhibition-excitation ratio for CA3 drive | SC EPSP/IPSP below 1 in CA2 (so inhibition-dominated) | ratio | mouse | slice | Chevaleyre and Siegelbaum 2010 | PMC2905041 | VERIFIED |

## 5. Plasticity

| quantity | value | units | species | prep | source | DOI/PMID | tag |
|---|---|---|---|---|---|---|---|
| SC to CA2 LTP (100 pulses at 100 Hz x2) | 108.9 +- 4.2 (n=9); SC to CA1 153.5 +- 13.0 | % of baseline fEPSP, 40 to 50 min | mouse | slice | Chevaleyre and Siegelbaum 2010 | PMC2905041 | VERIFIED |
| LIII (distal PP) to CA2 LTP | 162.5 +- 9.1 (n=9); whole-cell 158.7 +- 5.2 (n=6); CA1 127.1 +- 5.4 | % | mouse | slice | same | PMC2905041 | VERIFIED |
| LII (DG molecular layer) to CA2 LTP | 194.3 +- 9.8 (n=6); CA3 135.1 +- 9.3 | % | mouse | slice | same | PMC2905041 | VERIFIED |
| Zhao 2007: no potentiation in most CA2 cells; CA2 resting Vm more negative | Vm CA1 -69.36 +- 0.59, CA2 -73.57 +- 0.40 (n=20 each, P<0.001); larger leak in CA2 | mV | rat Sprague-Dawley P11 to P21 (mouse check) | 350 um slice | Zhao et al. 2007 J Neurosci 27:12025 | PMID 17978044 ; PMC6673350 | VERIFIED |
| RGS14 limits plasticity: spine Ca2+ transients attenuated in WT CA2 vs KO CA2 | WT CA2 vs KO CA2 P<0.0001 ; CA1 no genotype effect ; tau WT CA2 0.212 s, KO CA2 0.240 s ; sLTP rescue by raising Ca2+ from 4 to 8 mM (CA1 test) | stats ; s ; mM | mouse P20 to P50 | acute + organotypic slices | Evans et al. 2018 eNeuro | doi:10.1523/ENEURO.0353-17.2018 ; PMC6001268 | VERIFIED (LTP percent in KO: not given in text) |
| RGS14 KO unmasks SC-CA2 LTP | original: Lee et al. 2010 PNAS 107:16994 | not fetched | mouse | slice | Lee et al. 2010 | not retrieved | not found with these queries (search returned only Evans 2018) |
| PNNs suppress CA2 plasticity | ChABC (0.05 U/ml) permits potentiation; input resistance 303.5 to 259.0 MOhm after ChABC | MOhm | mouse | slice | Carstens et al. 2016 J Neurosci 36:6312 | doi:10.1523/JNEUROSCI.0245-16.2016 ; PMC4899529 | ABSTRACT-ONLY (LTP percent not retrieved) |
| What lifts the block | Avpr1b agonist gives NMDA-receptor-dependent potentiation in CA2 but not CA1 or Avpr1b KO; oxytocin drives CA2 burst firing | qualitative | mouse | slice | Pagani et al. 2015 Mol Psychiatry 20; Tsien lab 2018 Neuron (via NYU summary) | mp201447 | ABSTRACT-ONLY |
| DOR-iLTD occluded after one social interaction; maturation at about 5 weeks | 1 interaction ; about 5 wk | count ; weeks | mouse | in vivo + slice | Dominguez et al. 2019; Loisy et al. 2022 (cited in 2023 review) | not fetched | ABSTRACT-ONLY (second hand) |

## 6. In vivo physiology

| quantity | value | units | species | prep | source | DOI/PMID | tag |
|---|---|---|---|---|---|---|---|
| CA2 mean rate vs CA1, CA3 (16 sessions) | CA2 higher than CA1 (z=-2.96, P=0.0062) and CA3 (z=3.43, P=0.0018) in rank test; no Hz in text | z, P | Long-Evans rat | hyperdrive, tetrodes, 2 daily blocks of 4 x 10 min | Mankin et al. 2015 Neuron 85:190 | PMID 25569350 ; PMC4392894 | VERIFIED |
| CA2 place field size | 24.5% larger than CA1 (P=0.034) | % | rat | same | same | PMC4392894 | VERIFIED |
| CA2 spatial information | lower than CA1 and CA3 (P<0.001 each) | stats | rat | same | same | PMC4392894 | VERIFIED |
| CA2 same-shape correlation over time | falls monotonically to 18 h, plateau about 0.35 (above shuffle); 6 h change exceeds change from context difference | r ; h | rat | same | same | PMC4392894 | VERIFIED |
| CA2 cells recorded | 62 (5 rats) two-shape ; 34 (2 rats) single-shape | cells | rat | same | same | PMC4392894 | VERIFIED |
| CA2 vs CA1 median mean rate during exploration | CA2 median 1.354 vs CA1 0.5146 (unit not stated); peak median 9 vs 9 | likely Hz | Sprague-Dawley rat | 8-tetrode bundles | Alexander et al. 2016 Nat Commun | doi:10.1038/ncomms10300 ; PMID 26806606 ; PMC4737730 | VERIFIED (unit uncertain) |
| CA2 place fields larger than CA1 | P=0.0019 (sizes only in supplement) | stat | rat | same | same | PMC4737730 | VERIFIED |
| Social or novel-object exposure remaps CA2, not CA1 | CA2 H(3,168)=13.32 P<0.01 ; second lab F(2,93)=8.5 P<0.001 ; CA1 F(2,250)=0.6 P=0.6 ; no firing rate change | stats | rat (SD, Long-Evans) | tetrodes; CA2 252 cells, CA1 181 | same | PMC4737730 | VERIFIED |
| CA2 cells at SWR onset: phasic / ramping rates | wake phasic 4.4 +- 0.8 Hz, ramping 3.0 +- 0.3 ; sleep 3.0 +- 0.5, 2.0 +- 0.2 | Hz | rat | 256-site silicon probes, dorsal hippocampus | Oliva et al. 2016 Neuron 91:1342 | doi:10.1016/j.neuron.2016.08.008 ; PMC8138857 | VERIFIED |
| CA2 lead before CA1 ripple | phasic 18 +- 0.5 (sleep) / 28 +- 0.9 (wake) ms ; ramping 25 +- 2.5 / 33 +- 2.3 ms | ms | rat | same | same | PMC8138857 | VERIFIED |
| Share of CA2 ripples propagating to CA1 / CA3 | CA1 22% sleep, 43% wake ; CA3 18% sleep, 9% wake | % | rat | same | same | PMC8138857 | VERIFIED |
| CA2 units modulated at SWR | 45% positively (phasic), 54% suppressed (ramping); n units CA2 phasic 188, ramping 228 | % ; cells | rat | same | same | PMC8138857 | VERIFIED |
| Kay 2016: CA2 "N units" firing more in non-SWR immobility than locomotion | 84 of 226 CA2 site units (about 37%); N wave about 200 ms LFP transient; immobility = head speed below 4 cm/s | cells ; ms ; cm/s | 8 male Long-Evans rats | tetrodes, W-maze | Kay et al. 2016 Nature | doi:10.1038/nature17144 ; PMC5037107 | VERIFIED (no Hz given) |
| CA2 social remapping cells (Oliva 2020) | 18% of all cells social-remapping; CA2 131 spatial and 101 social-remapping cells; CA2 473 cells from 13 mice | % ; cells | mouse C57Bl6/J male | silicon probes | Oliva, Fernandez-Ruiz, Leroy, Siegelbaum 2020 Nature 587:264 | doi:10.1038/s41586-020-2758-y ; PMC7666067 | VERIFIED |
| CA2 SWR reactivation of social ensembles; manipulation | EV vs REV CA2 P=0.0028 (n=13), CA1 P=0.03, CA3 P>0.05; closed-loop triggering at 0.3 Hz gave about 2-fold more ripples in first 2 h and prolonged memory (n=6) | stats ; fold | mouse | in vivo | same | PMC7666067 | VERIFIED |
| Lu 2015 gradient: place fields smaller and sharper in proximal CA3 than distal CA3 and CA2; pattern separation near DG, completion toward CA2 | qualitative | | rat | tetrodes | Lu, Igarashi, Witter, Moser, Moser 2015 Neuron 87:1078 | doi:10.1016/j.neuron.2015.07.007 ; PMID 26298277 | ABSTRACT-ONLY (no PMC) |
| Hitti and Siegelbaum 2014 social coding | see F0803 to F0808 | | mouse | | | | fact ids |

## 7. Function

| quantity | value | units | species | prep | source | DOI/PMID | tag |
|---|---|---|---|---|---|---|---|
| Arc+ cells in CA2 after novel box (AB) vs same box (AA) | 11.0 +- 2.0 vs 5.3 +- 0.8 (Table 2; Table 1 controls 12.2 vs 11.5, n.s.) ; CA1 23.6 vs 13.8 | % of neurons | mouse C57BL/6J | catFISH | Wintzer et al. 2014 J Neurosci 34:3056 | doi:10.1523/JNEUROSCI.2563-13.2014 ; PMC6608518 | VERIFIED. Note: CA2 vs protocol not significant in these tables; the paper's headline (CA2 more sensitive to contextual change) rests on ensemble similarity scores shown only in figures |
| CA2 silencing effect on social memory | see F0807, F0808, F0809 | | mouse | | | | fact ids |
| Oliva 2020: SWR disruption impairs, random stimulation preserves social recall; CA2 SWR enhancement prolongs memory at 24 h | n=7 and n=6 mice, P-values in paper | | mouse | | PMC7666067 | VERIFIED |
| Same content, different context separation by CA2 | CA2 ensembles diverge by time (6 h change exceeds context change; Mankin 2015) and by social/novel stimulus (Alexander 2016) | qualitative | rat | | PMC4392894 ; PMC4737730 | VERIFIED |
| Hainmueller and Bartos 2018 context specificity, CA2/3 maps decorrelate over more than 2 days | see F0532, F1794 | | mouse | | | | fact ids |

## What this means for a model (reading, not fact)

- A CA2 block fits the project as an input-gated node: strong EC layer II (and LEC) drive on distal dendrites (about 9 to 10 mV EPSP, 5 to 6x CA1), weak and inhibition-dominated CA3 drive (SC EPSP/IPSP below 1, SC LTP 109%). So CA3 should not complete patterns in CA2; CA2 should be driven by EC and DG.
- DG to CA2 exists but is small (-66 pA vs -939 pA at CA3 in the same slice; EPSP 4.7 mV, 22% single-pulse spiking). A mossy-fibre-like input to CA2 should be weak, with 15-pulse trains recruiting spikes (61%).
- Output weights: CA2 to CA1 is about 2.5x stronger onto deep CA1 (-174 vs -63 pA) and about 2x CA3-CA1 potency; connection probability about 5%, release probability 0.4 to 0.6. A deep-biased CA2-to-CA1 projection is a direct, numbered design choice.
- Plasticity: SC-CA2 weights could be frozen (or gated by a modulator term) while EC-CA2 weights stay plastic (LTP 160 to 190%). The vasopressin/oxytocin/social unlock is qualitative only; a binary gate is the safest model.
- Inhibition: PV density in CA2 stratum pyramidale is about 1.8x CA1 and 2.7x CA3 (24.1e3 vs 13.3e3 vs 9e3 per mm^3, rat), with a large feedforward IPSP; iLTD (to about 78% of baseline) is the release mechanism. A CA2 PV pool and a depression rule on CA3-to-PV drive would capture it.
- Time: CA2 maps drift over hours (same-shape correlation falls to about 0.35 at 18 h) more than CA1 or CA3; a CA2 population that carries a slowly changing time/context tag is supported (and fits the project's interest in same content, different context).
- Ripples: CA2 units lead CA1 ripples by 18 to 33 ms and 22 to 43% of ripples propagate to CA1; CA2 could be a SWR trigger node, but with a caveat that Oliva 2016 reports CA2-to-CA1 propagation fractions differ between wake and sleep.
- CA2 back-projection to CA3 recruits feedforward inhibition (Boehringer 2017); removing CA2 raises CA3 excitability, relevant for the existing CA3 disinhibition margin work.
- Sizing: no CA2 cell count was found. The only handle is CA3 incl. CA2 about 0.33e6 per hemisphere (F0006, F1751) and CA2 width 300 to 405 um; any CA2 fraction would be an estimate that must be labelled as such.
- Conflicts to flag: EC source (Sun 2014: LII; older reading: LIII; Kohara 2014: MECII; Lopez-Rojas 2022: LEC dominant, MEC weak). Pick LII/LEC as the main input and treat MEC as optional.

## Queries used (web search unless noted)

1. CA2 pyramidal cell number rat mouse stereological count hippocampus CA3 CA2 CA1 neurons
2. number of CA2 pyramidal neurons per hemisphere rat Amaral Lavenex Ishizuka CA2 cell number "CA2" percent of CA3 neurons
3. Chevaleyre Siegelbaum 2010 strong CA2 pyramidal neuron synapses onto CA1 weak CA3 input EPSP amplitude
4. Lu Igarashi Witter Moser Moser 2015 Topography of place maps along the CA3-to-CA2 axis (plus PubMed page fetch)
5. Oliva 2016 Role of hippocampal CA2 region in triggering sharp-wave ripples Neuron
6. Kay 2016 A hippocampal network for spatial coding during immobility and sleep CA2
7. Boehringer 2017 Chronic loss of CA2 transmission leads to hippocampal hyperexcitability (plus Europe PMC REST abstract fetch)
8. Kohara 2014 Cell type-specific genetic and optogenetic tools reveal hippocampal CA2 circuits
9. Piskorowski Chevaleyre 2013 Delta-opioid receptors ... area CA2 (two formulations; full text blocked by a captcha page)
10. Oliva 2020 Hippocampal CA2 sharp-wave ripples reactivate and promote social memory
11. Zhao Choi Obrietan Dudek 2007 Synaptic plasticity (and the lack thereof) in hippocampal CA2 neurons
12. Lee Simons Dudek RGS14 restricts plasticity ... (returned Evans 2018 only; Lee 2010 PNAS not located)
13. Alexander 2016 Social and novel contexts modify hippocampal CA2 representations of space
14. Wintzer 2014 novelty CA2 catFISH
15. Dominguez / Chen 2020 supramammillary CA2 social novelty
16. Pagani 2015 vasopressin 1b receptor CA2 plasticity; Srinivas / oxytocin CA2 (2017 papers not located)
17. Mercer 2012 PV basket cells in CA2
18. Carstens 2016 perineuronal nets CA2
19. Lopez-Rojas 2022 LEC to CA2; Tirko 2018 and Cui 2013 (not located)
20. Page fetches: PMC2905041, PMC4270080, PMC4392894, PMC8138857, PMC5037107, PMC4004172, PMC7666067, PMC4737730, PMC6001268, PMC6608518, PMC4596021, PMC6673350, Frontiers fnana.2014.00104 and fncir.2023.1181032 (review).

Not found with these queries: CA2 pyramidal cell count (rat or mouse) and CA2 share of CA3; CA2 to CA2 recurrent connection probability; PVN fibre or synapse counts; SuM-to-CA2 EPSC amplitudes; Lee 2010 PNAS numbers; Piskorowski 2013 numbers; Lu 2015 numbers (no PMC, abstract only); Hz firing rates for CA2 from Mankin 2015 (rank tests only) and Kay 2016.
Access notes: PMC returned a captcha page intermittently (PMC6618379 never loaded); Europe PMC fullTextXML timed out or returned HTTP 500. Nothing was downloaded and no identifiers were sent.
