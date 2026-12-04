# Item 15: dentate gyrus (DG) literature numbers for a memory-specific CA3 signal (2026-11-08)

Literature only. No code changed, no run. Read-only on the repo except this file. No email or personal detail sent to any service (generic client name "literature-client/1.0"; Europe PMC REST, NCBI efetch, WebSearch, WebFetch only; no Unpaywall).

Confidence labels: VERIFIED = number read in the paper text or abstract by me today (place given). SUMMARY = from a secondary summary or search snippet. TITLE-ONLY = only the title/citation seen. "Existing fact" = id already in facts/facts.csv (from audits 2026-11-07_dg_clamp_literature, 2026-11-07_encoding_gating_dg_literature, 2026-11-08_mossy_check). New numbers below are NOT yet in facts.csv (this task was read-only on the repo apart from this file).

## Summary (the numbers that matter for the design)

- Granule cells (GCs) that fire in vivo fire mostly in bursts: 65 +- 22% of events were bursts (35% single spikes), 3.3 +- 0.9 spikes per burst, awake rat whole-cell (Pernia-Andrade and Jonas 2014; only 3 of 8 awake GCs fired at all). Typical burst: 3 to 7 spikes at 100 to 200 Hz, 2 to 15 s apart, overall rate under 1 Hz (Neubrandt 2018 intro, citing earlier work).
- Mature GC burst mechanism: Cav3.2 T-type channels at the axon initial segment (Dumenieu 2018, abstract). Young cells (about 1 to 3 weeks old) add T-type low-threshold Ca spikes (Schmidt-Hieber 2004, SUMMARY).
- Active fraction per environment is small: about 9 to 15% in tetrode/juxtacellular counts (existing F1761, F1763, F1764, called overestimates), and Arc/catFISH work gives a few percent with about 90 to 95% of GCs "retired" (Alme 2010, abstract). Mature GC peak rate in field 6.44 Hz (F1280); sleep mean 0.10 Hz (F1762).
- Young adult-born GCs are the high-rate minority: median 2.3 Hz (IQR 1.6 to 6.7) vs 1.0 Hz (IQR 0.4 to 1.9) for other DG principal cells, mouse (McHugh 2022; n = 33 vs 887).
- Mossy fibre unitary EPSP 9.6 +- 2.4 mV; one EPSP fires CA3 with p 0.12 +- 0.08; third EPSP of a 50 Hz train p 0.82 +- 0.09 (existing F1766). New: EPSC2/EPSC1 = 2.57 +- 0.42 and EPSC3/EPSC1 = 3.12 +- 0.62 at 50 Hz (Vyleta 2016, Results, Fig 2C to E, VERIFIED). In vivo, 45 of 48 pairs needed 2 or more granule spikes (F1768).
- Anatomy: GCs per CA3 cell about 46 to 50 (F0272, F1267/F1767); CA3 cells per GC 11 to 15 plus 7 to 12 hilar mossy cells (F1269); about 25 active zones per large mossy bouton (Rollenhagen 2007, abstract). Mossy fibre input to interneurons is far more numerous than to pyramidal cells (F1270: filopodia plus small boutons about 10 times more; Neubrandt 2018 abstract: "significantly more CA3 interneurons than pyramidal cells").
- Rat counts (Arellano and Rakic 2026, abstract): GC layer 1,000,000; CA3 210,000; CA1 350,000; EC layer II 108,000 (both sexes). So about 4.8 GCs per CA3 cell (derived), about 9.3 GCs per EC layer II cell (derived). Our model 1,600 GC : 8,000 CA3 = 0.2 is far below this ratio (existing F1759).
- CA3 tagging by the mossy fibre: high-frequency MF input produces long-lasting potentiation of excitability and of the direct perforant path (PP) input via Kv1.2 downregulation in distal apical dendrites (Hyun 2013, 2015; Eom 2019). A burst of 20 APs at 10 Hz is the conditioning used in the 2013 paper. No paper found that shows a mossy-fibre-gated "teacher" effect at CA3 recurrent synapses (see Gaps). In vivo, silencing DG did not change BTSP-induced CA3 Vm change (4.17 vs 4.57 mV, F1286, F1289).
- EC to DG input: LEC and MEC unitary EPSPs onto GCs are similar (0.43 and 0.47 mV, F1765). Spatial vs non-spatial split: MEC spatial, LEC weakly spatial (Hargreaves 2005, abstract). Convergence per GC (EC cells per GC, PP synapses per GC): NOT FOUND (Gaps).

## Topic 1: burst-capable granule cells

| Quantity | Value | Species / prep | Source | DOI / PMID | Location | Confidence | Existing fact |
|---|---|---|---|---|---|---|---|
| Share of events that are bursts, firing awake GCs | 65 +- 22% bursts, 35% single spikes | rat, in vivo whole-cell, awake | Pernia-Andrade and Jonas 2014 Neuron | 10.1016/j.neuron.2013.09.046 / 24333053 | Results "Sparse Action Potential Generation in Hippocampal GCs In Vivo", Fig 2F | VERIFIED (full text via PMC) | none |
| Spikes per burst | 3.3 +- 0.9 | same | same | same | Results; Table 1 (n = 3) | VERIFIED | none |
| Fraction of recorded awake GCs that fired | 3 of 8 (38%); anaesthetised 0 of 5 over more than 15 min | same | same | same | Results | VERIFIED | none |
| Maximal evoked rate, current injection | 38 +- 1 Hz (anaesth.), 35 +- 3 Hz (awake) | same | same | same | Results | VERIFIED | none |
| Burst ISI threshold in that paper | not stated in text (in Fig 2F only) | same | same | same | Results | VERIFIED (absence) | none |
| Burst shape, general | 3 to 7 APs within tens of ms (100 to 200 Hz), 2 to 15 s silent gaps; overall rate under 1 Hz | rodent, in vivo (cited) | Neubrandt et al. 2018 J Neurosci (intro, citing Buzsaki 1983, Jung and McNaughton 1993, Henze 2002) | 10.1523/JNEUROSCI.1595-17.2018 / 29335356 | Introduction | VERIFIED as statement in intro (secondary for the in vivo claim) | none |
| Burst index definition used for extracellular classification | spikes in 3 to 5 ms autocorrelogram bins divided by spikes in 200 to 300 ms bin | mouse, in vivo tetrodes | Senzai and Buzsaki 2017 Neuron | 10.1016/j.neuron.2016.12.011 / 28132824 | Results, Fig 1A (after Royer 2012) | VERIFIED | none |
| Burst mechanism, mature GC | Cav3.2 T-type at axon initial segment; knockout gives tonic spikes, impaired bursting and DG to CA3 transfer | rat, mouse, slice and in vivo | Dumenieu et al. 2018 Cereb Cortex | 10.1093/cercor/bhy084 / 29790938 | Abstract | VERIFIED (abstract) | none |
| T-type low-threshold Ca spikes in young GCs, about 1 to 3 weeks after mitosis | present; lower the current needed for Na spike | rodent, slice | Schmidt-Hieber 2004 Nature; Ambrogini 2004 (via Sack 2025 eNeuro summary) | not opened | search summary | SUMMARY | none |
| Adult-born GC rate vs other DG principal cells | median 2.3 Hz (IQR 1.6 to 6.7) vs 1.0 Hz (0.4 to 1.9); n = 33 vs 887; theta modulation stronger | mouse, in vivo tetrodes, exploring | McHugh et al. 2022 Nat Neurosci | 10.1038/s41593-022-01176-5 / 36216999 | Results, Fig 1e | VERIFIED (full text) | none |
| Young abGC vs mature GC | higher rate, less spatial tuning | mouse, 2-photon, awake | Danielson et al. 2016 Neuron | 10.1016/j.neuron.2016.02.019 / 26971949 | Abstract | VERIFIED (abstract); numbers not read (page blocked) | none |
| Mature GC peak rate in field; sleep mean | 6.44 +- 1.25 Hz; 0.10 +- 0.02 Hz | rat, in vivo | GoodSmith et al. 2017 Neuron | PMC5300955 | Results | VERIFIED | F1280, F1762 |
| GCs with 2 or more place fields | 6.6% of recorded GCs (mossy cells 57.8%, CA3 36.1%) | mouse, in vivo | Senzai and Buzsaki 2017 | 10.1016/j.neuron.2016.12.011 | Results, Fig 5C,D | VERIFIED | none |
| Active fraction, GC layer | 27/190 (14%); 9% (silent in 4 envs); 15% (tetrodes) | rat, in vivo | Diamantaki 2016; GoodSmith 2017; Neunuebel and Knierim 2012 | see facts | see facts | VERIFIED | F1764, F1761, F1763 |
| Fraction of GCs "retired" | most, possibly 90 to 95%, rarely recruited across many environments | rat, catFISH/immediate early gene | Alme et al. 2010 Hippocampus | 10.1002/hipo.20810 / 20872737 | Abstract | VERIFIED (abstract); the 90 to 95% is the authors' guess | none |
| Arc-positive upper-blade GCs after exploration | about 4-fold above cage control; lower blade almost none; new group for a second environment | rat, in situ hybridisation | Chawla et al. 2005 Hippocampus | 10.1002/hipo.20091 / 15920719 | Abstract | VERIFIED (abstract); absolute % not read | none |

## Topic 2: mossy fibre detonator synapse

| Quantity | Value | Species / prep | Source | DOI / PMID | Location | Confidence | Existing fact |
|---|---|---|---|---|---|---|---|
| Unitary MF EPSP in CA3 pyramid | 9.6 +- 2.4 mV | rat slice, bouton stimulation | Vyleta, Borges-Merjane, Jonas 2016 eLife | 10.7554/eLife.17977 / 27780032 | Results Figs 1 to 2 | VERIFIED | F1766 |
| P(CA3 spike) per unitary EPSP, 1st EPSP; 3rd EPSP in 50 Hz train | 0.12 +- 0.08; 0.82 +- 0.09 | same | same | same | Results | VERIFIED | F1766 |
| Facilitation of EPSC at 50 Hz | EPSC2/EPSC1 2.57 +- 0.42; EPSC3/EPSC1 3.12 +- 0.62 | same | same | same | Results, Fig 2C to E | VERIFIED (new) | none |
| Post-tetanic potentiation turns subdetonator to full detonator | unitary EPSPs reliably fire CA3 for tens of seconds after PTP | same | same | same | Abstract | VERIFIED | partly F1766 |
| Facilitation at 20 Hz trains, CA3 pyramid synapses | "invariably" short-term facilitation; marked frequency facilitation from above 0.1 Hz; fold not in abstract | rat/mouse slice | Toth, Suares, Lawrence, Philips-Tansey, McBain 2000 J Neurosci | 10.1523/jneurosci.20-22-08279.2000 / 11069934 | Abstract | VERIFIED (qualitative only) | none |
| Frequency dependence flips to depression at high spike rates | EPSC facilitation changes to depression with increasing GC firing frequency | slice culture | Mori et al. 2004 (search snippet) | not opened | snippet | SUMMARY | none |
| Single GC spike in vivo fires CA3 | rarely; 45 of 48 identified pairs needed 2 or more presynaptic spikes | rat, in vivo | Henze, Wittner, Buzsaki 2002 Nat Neurosci | 10.1038/nn887 / 12118256 | Results | VERIFIED | F1272, F1768 |
| GC to mossy cell spike transmission rises from 1st to 2nd spike of a GC burst; super-synchronous discharge (under 1 ms) of 2 or more targets possible | qualitative; delay 1.5 to 3 ms | mouse, in vivo | Senzai and Buzsaki 2017 | 10.1016/j.neuron.2016.12.011 | Results, Fig 3 | VERIFIED (qualitative) | none |
| Active zones per large mossy bouton | mean 25 (range 7 to 45); 20,400 vesicles per bouton | rat, EM 3D | Rollenhagen et al. 2007 J Neurosci | 10.1523/jneurosci.1946-07.2007 / 17898215 | Abstract | VERIFIED | none |
| Release probability of the MF bouton | not extracted (the abstract set gives vesicle numbers only) | | | | | NOT FOUND | none |
| Model check: our mossy weight 25 gives 4.06 mV peak PSP, 0.42x biology, no facilitation | | model | audits/2026-11-08_mossy_check.md | | | DERIVED | F1766 note |

## Topic 3: pattern separation numbers

| Quantity | Value | Species / prep | Source | DOI / PMID | Location | Confidence | Existing fact |
|---|---|---|---|---|---|---|---|
| Granule cells (rat, per hemisphere) | about 1,000,000 (males); 1,050,000 with outliers removed; 1,030,000 both sexes | rat, meta-analysis of stereology | Arellano and Rakic 2026 Hippocampus (bioRxiv 2025.04.16.649153) | 10.1002/hipo.70070 / 41549060 | Abstract; Table 2 | VERIFIED (abstract) | F0006 (CA3 count) |
| CA3 and CA1 (rat) | CA3 alone about 210,000; CA3/CA2 about 242,000 (adult males); CA1 about 350,000 | same | same | same | Abstract; Tables 4, 6 | VERIFIED | F0006 |
| EC layer II (rat) | 108,000 both sexes (about 116,000 males); MEC about 60,000, LEC about 40,000 (approximate) | same | same | same | Abstract; Table 8; EC areas section | VERIFIED (abstract); MEC/LEC split approximate per the paper | none |
| Ratios (derived here) | GC : CA3 about 4.8 to 5.0 (210,000 CA3 alone); GC : CA3/CA2 about 4.1; GC : EC layer II about 9.3 | rat | our arithmetic on the rows above | | | DERIVED | F1759 (ours is 0.2) |
| Older ratio | rat DG 1.0e6, CA3 0.33e6 (includes CA2) = 3.03 | rat | Treves and Rolls 1992 Table 1 | 10.1002/hipo.450020209 | Table 1 | VERIFIED | F1751 |
| Mouse GC count | about 2.32e5 total GC (about 1.98e5 in the GC layer), 2-month wild-type | mouse, stereology | a PMC table (PMC6762316 Table 1) seen only as a search snippet; paper not identified | not opened | snippet | SUMMARY | none |
| GCs active per environment | see Topic 1 (9 to 15% by tetrodes/juxtacellular; Arc/catFISH few %) | | | | | | F1761 to F1764 |
| DG remapping: small shape change decorrelates GC patterns; larger change recruits new CA3 cells but not new DG cells | qualitative | rat, in vivo | Leutgeb, Leutgeb, Moser, Moser 2007 Science | 10.1126/science.1135801 / 17303747 | Abstract | VERIFIED (abstract); no % | F1285 |
| CA3 across 11 rooms | orthogonal maps, "minimal overlap" of active cells, a few cells active in many rooms with uncorrelated fields; about 30 active cells per animal | rat, in vivo | Alme et al. 2014 PNAS | 10.1073/pnas.1421056111 / 25489089 | Abstract | VERIFIED (abstract); overlap % not read | none |
| GCs, mossy cells and pCA3 all decorrelate under cue mismatch | low population correlations in all three | rat, in vivo | GoodSmith et al. 2019 J Neurosci | 10.1523/jneurosci.0940-19.2019 / 31641051 | Abstract | VERIFIED (qualitative) | none |
| CA3 completes while its DG input decorrelates | qualitative, with rate-map correlation threshold 0.6 for cue control | rat, in vivo | Neunuebel and Knierim 2014 Neuron | 10.1016/j.neuron.2013.11.017 / 24462102 | Abstract; Methods | VERIFIED (abstract) | F1365 |
| Overlap of DG active population, similar vs different context as a % or Jaccard | not found as a number | | | | | NOT FOUND (see Gaps) | none |
| Modelled overlap with/without DG (spiking) | about 0.10 to 0.36 without vs 0.02 to 0.16 with (figure read) | model | Aguiar 2006 thesis Fig 8.2 | hdl:1842/1151 | Fig 8.2 | FIGURE-READ | F1748 |

## Topic 4: EC to DG input

| Quantity | Value | Species / prep | Source | DOI / PMID | Location | Confidence | Existing fact |
|---|---|---|---|---|---|---|---|
| Unitary EPSP onto GC, LPP and MPP | 0.43 +- 0.19 mV; 0.47 +- 0.18 mV | rodent slice | Nozaki, Kubo, Furukawa 2016 J Neurophysiol | 10.1152/jn.00064.2016 | Results | VERIFIED | F1765 |
| MEC spatial, LEC weakly spatial | many MEC cells have sharp place fields, LEC weak spatial specificity | rat, in vivo | Hargreaves, Rao, Lee, Knierim 2005 Science | 10.1126/science.1110449 / 15961670 | Abstract | VERIFIED (abstract) | none |
| EC layer II is the source of DG and CA3 input | qualitative | rat | Witter 2017 | 10.3389/fnsys.2017.00046 | full text | VERIFIED | F0062, F0182 |
| Mouse/rat EC to DG projection organisation (laminar origin, topography) | described, no per-GC counts in the abstract | rat | Witter 2007 Prog Brain Res | 10.1016/s0079-6123(07)63003-9 / 17765711 | Abstract | TITLE + abstract only | none |
| EC layer II cells per GC (convergence); PP synapses per GC | not found | | | | | NOT FOUND | F0025/F0148 give PP synapses per CA3 cell (3,600 to 3,750) only |
| Derived upper bound on divergence | about 9 GCs per EC layer II cell if each GC got one EC cell; actual per-GC convergence unknown | rat | arithmetic on Arellano and Rakic counts | | | DERIVED | none |
| PP-driven GCs: mature GCs spike while immature GCs do not (low innervation) | qualitative | mouse slice | Dieni et al. 2016 Nat Commun | 10.1038/ncomms11313 / 27095423 | Abstract | VERIFIED (abstract) | none |
| GC input in vivo: EPSCs coherent with theta (mainly EC), IPSCs with gamma | qualitative | rat in vivo | Pernia-Andrade and Jonas 2014 | 10.1016/j.neuron.2013.09.046 | Abstract | VERIFIED | none |

## Topic 5: DG to CA3 contacts

| Quantity | Value | Species / prep | Source | DOI / PMID | Location | Confidence | Existing fact |
|---|---|---|---|---|---|---|---|
| CA3 pyramids contacted per GC | 11 to 15 (plus 7 to 12 hilar mossy cells); about 15 (Vyleta discussion) | rat, in vivo filled cells | Acsady et al. 1998 J Neurosci | 10.1523/JNEUROSCI.18-09-03386.1998 | Abstract | ABSTRACT-ONLY (project) | F1269, F1767; supersedes F0618, F0672 (11 to 18, not verified) |
| GCs per CA3 pyramid | 46; about 50 | rat | Treves and Rolls 1992 Fig 2; Rolls 2013; Vyleta 2016 | 10.1002/hipo.450020209 | Fig 2 | VERIFIED | F0272, F1753, F1767 |
| Mossy synapses on interneurons vs pyramids | filopodia plus small boutons about 10 times the large boutons on pyramids; GABAergic cells are the major targets | rat | Acsady et al. 1998 | as above | Abstract | ABSTRACT-ONLY | F1270 |
| Same direction, newer | "MFs innervate significantly more CA3 interneurons than pyramidal cells" | rat slice | Neubrandt et al. 2018 | 10.1523/JNEUROSCI.1595-17.2018 | Abstract | VERIFIED | none |
| Feedforward inhibition wiring | single GC elicits disynaptic IPSCs with similar probability whether or not that GC excites the pyramid (random, not specific) | rat slice | Neubrandt, Olah, Brunner, Szabadics 2017 Hippocampus | 10.1002/hipo.22763 / 28696588 | Abstract | VERIFIED | none |
| A GC burst of 5 or more spikes potentiates MF input to interneurons for seconds | qualitative, seconds-long | rat slice | Neubrandt et al. 2018 | as above | Abstract | VERIFIED | none |
| Disynaptic IPSC LTP after MF HFS; HFS LTD at MF to stratum lucidum interneuron | 184 +- 24%; 49.5 +- 4.7% and 58.7 +- 2.9% | mouse/rat slice | Pan 2022; Lei and McBain 2004 | PMC8805193; PMC6730444 | Results | VERIFIED | F0743, F0747 |
| MF to L-M interneuron LTP | 160.6 +- 19% | rat slice | Galvan 2008 | PMC2660276 | Results | VERIFIED | F0750 |
| Mossy synapses per GC axon (boutons) | active zones 25 per bouton; boutons per axon not extracted | rat | Rollenhagen 2007 | as above | Abstract | VERIFIED for AZ only | none |

## Topic 6: how a DG memory code could tag CA3 cells

| Quantity / claim | Value | Species / prep | Source | DOI / PMID | Location | Confidence | Existing fact |
|---|---|---|---|---|---|---|---|
| MF-evoked firing induces Kv1.2 downregulation in CA3 pyramids, giving heterosynaptic LTP of distal PP EPSPs | effect specific to PP inputs at distal apical dendrites; needs dendritic Na channels | rat slice | Hyun et al. 2015 J Physiol | 10.1113/jp270372 / 26047212 | Abstract | VERIFIED (abstract); % potentiation not read | F1175 is the 2019 follow-up |
| Conditioning that downregulates Kv1.2 | 20 APs at 10 Hz give persistent lower input conductance and earlier AP onset in CA3, not CA1; absent in Kv1.2 knockout | rat slice | Hyun et al. 2013 J Physiol | 10.1113/jphysiol.2013.259002 / 23981714 | Abstract | VERIFIED | none |
| High-frequency MF input induces LTP of excitability (LTP-IE) over a wide Ca range via Zn2+ inhibition of tyrosine phosphatase | qualitative | rodent slice | Eom et al. 2019 J Neurosci | 10.1523/jneurosci.2130-18.2019 / 30833508 | Abstract | VERIFIED (abstract) | F1175 |
| MF burst gives long-lasting non-Hebbian facilitation at temporoammonic-CA3 synapses (NMDA-dependent) | qualitative | rat slice | Tsukamoto et al. 2003 J Physiol | 10.1113/jphysiol.2002.033803 / 12562995 | Abstract | VERIFIED (abstract) | F0347 |
| Weak PP HFS only potentiates when MF is co-activated | qualitative | rat slice | McMahon and Barrionuevo 2002 | 10.1152/jn.2002.88.1.528 | Abstract | ABSTRACT-ONLY | F0343 |
| NMDAR-dependent Panx1 current at MF to CA3 synapse adds to detonation; burst-timing-dependent plasticity | qualitative | mouse slice | Rangel-Sandoval et al. 2024 iScience | 10.1016/j.isci.2024.109681 / 38680664 | Abstract | VERIFIED (abstract) | none |
| Review: CA3 recurrent plasticity "can be facilitated by heterosynaptic interactions"; mice with impaired CA3-CA3 or DG-CA3 plasticity fail one-trial tasks | qualitative | review | Rebola, Carta, Mulle 2017 Nat Rev Neurosci | 10.1038/nrn.2017.10 / 28251990 | search snippet + abstract start | SUMMARY | none |
| In vivo, DG inhibition does not change CA3 BTSP Vm change (4.17 vs 4.57 mV); DG silencing does not alter existing CA3 field ramps | | mouse, in vivo | Li et al. 2024 Cell | 10.1016/j.cell.2024.09.041 | per facts | VERIFIED (owner PDF) | F1286, F1289 |
| CA3 BTSP symmetric at recurrent synapses, not DG | | mouse, in vivo | Li 2024 | same | | VERIFIED | F1061 |
| Mossy-fibre-gated "teacher" or "instructive" effect on CA3 recurrent plasticity | not found | | | | | NOT FOUND | F1719, F1720 (related gaps) |
| Clamp view: MF strong and not modifiable, forces CA3 pattern during learning | analytic | | Treves and Rolls 1992 | | | VERIFIED | F1752 |

## Gaps (not found; the list is "not found with these queries", not proof of absence)

1. Overlap of the active GC population between similar and different contexts as a number (percent, Jaccard, correlation): queries 6, 12, 18, 19, 20 (found Leutgeb 2007, Alme 2010/2014, Neunuebel 2014, GoodSmith 2019 abstracts, all qualitative). Full-text Figure reads were not done (Leutgeb 2007, Chawla 2005, Alme 2010 have no open full text in my tools).
2. EC layer II cells per GC and PP synapses per GC: queries 5, 7, 22, 23. Only per-CA3 numbers (3,600 to 3,750) and population ratios exist in the project.
3. MF bouton release probability and number of boutons per GC axon: queries 4, 17. Only active zones per bouton found.
4. Facilitation fold at 20 Hz and 40 Hz trains: queries 4, 9, 10. Only 50 Hz fold (Vyleta) and qualitative 20 Hz (Toth). Salin 1996 and Toth 2000 full text not opened.
5. Percent potentiation in the Kv1.2 heterosynaptic papers (Hyun 2015, Eom 2019): abstracts only (queries 3, 24, 25).
6. A mossy-fibre-gated teacher/instructive signal at CA3 recurrent synapses: queries 26, 27, 28 (plus existing F1719, F1720).
7. Schmidt-Hieber 2004 T-type numbers: direct title query 17 returned 0 hits in Europe PMC; only a secondary summary.
8. Danielson 2016 and Hainmueller 2018 numbers: PMC pages blocked by a browser check (WebFetch returned a reCAPTCHA page); abstracts only.
9. Mouse counts (GC, CA3, EC layer II): query 5 gave only a table snippet; query 21 found no mouse stereology paper in Europe PMC.

## All queries run

WebSearch (standard mode):
1. granule cell burst firing in vivo dentate gyrus juxtacellular bursts mature versus adult-born
2. Pernia-Andrade Jonas 2014 Neuron theta-gamma modulated synaptic currents granule cells in vivo patch clamp sparse activity
3. mossy fiber CA3 Kv1.2 downregulation heterosynaptic modulation direct cortical input CA3 pyramidal cells burst
4. mossy fiber frequency facilitation fold 20 Hz 40 Hz CA3 pyramidal unitary EPSC paired recordings Salin Scanziani Toth
5. dentate gyrus granule cell number mouse rat stereology perforant path convergence entorhinal layer II cells per granule cell
6. Amaral Ishizuka Claiborne 1990 granule cell perforant path synapses per granule cell entorhinal layer II neurons number rat convergence
7. dentate granule cells intrinsic bursting T-type calcium channels mature granule cells rarely burst; immature adult-born cells low-threshold calcium spikes Schmidt-Hieber
8. Rebola Carta Mulle 2017 operation and plasticity of hippocampal CA3 circuits mossy fiber detonator recurrent associative network review
9. number of neurons entorhinal cortex layer II rat stereological estimate Gatome 2010 dentate gyrus 1,200,000 granule cells CA3 CA1 counts

Europe PMC REST (title/author/abstract queries; each gave 0 to 2 relevant hits):
10. TITLE "Theta-gamma-modulated synaptic currents in hippocampal granule cells in vivo"
11. TITLE "Physiological properties and behavioral correlates of hippocampal granule cells and mossy cells"
12. TITLE "Adult-born dentate granule cells promote hippocampal population sparsity"
13. TITLE "Hippocampal granule cells opt for early retirement"
14. TITLE "Distinct contribution of adult-born hippocampal granule cells to context encoding"
15. TITLE "Frequency-dependent facilitation" AND AUTH Mori (0 hits)
16. TITLE "Mossy fiber" AND TITLE "facilitation" AND AUTH Salin (0 hits)
17. AUTH Toth K AND TITLE "Differential mechanisms of transmission at three types of mossy fiber synapse"; TITLE "Structural determinants of transmission at large hippocampal mossy fiber synapses"; AUTH Jonas P 1993 "Quantal components of unitary EPSCs at the mossy fibre synapse"
18. TITLE "Neurons, numbers and the hippocampal network"
19. TITLE mossy fiber teacher/detonator hippocampal (0 relevant); AUTH Claiborne BJ granule cell 1986 (0); TITLE "Number estimate" entorhinal rat (0)
20. TITLE "Mossy fiber" heterosynaptic AND ABSTRACT perforant path CA3 (found Eom 2019)
21. EXT_ID 26047212; TITLE "Activity-dependent downregulation of D-type K+ channel subunit Kv1.2"; TITLE "Sparse, environmentally selective expression of Arc RNA in the upper blade"; Leutgeb 2007 "Pattern separation in the dentate gyrus and CA3 of the hippocampus"; Neunuebel and Knierim DG CA3 pattern separation
22. TITLE "Place cells in the hippocampus: eleven maps for eleven rooms"; stereology mouse hippocampus neuron number (0); Hippocampome DG cell quantitative (0)
23. AUTH Acsady Mossy fiber 1998 (returned only a Correction record); TITLE "Cell and fibre numbers" entorhinal (0); Hargreaves 2005 medial and lateral entorhinal; TITLE perforant path projections entorhinal to dentate (Witter 2007)
24. ABSTRACT mossy fiber CA3 instructive/teacher/teaching signal recurrent (0); ABSTRACT granule T-type burst adult-born (0); AUTH Tsukamoto mossy fibre 2003; TITLE filopodia mossy fiber feedforward inhibition (0)
25. TITLE "Single bursts of individual granule cells functionally rearrange feedforward inhibition"; "Feedforward inhibition is randomly wired from individual granule cells onto CA3 pyramidal cells"; "Low excitatory innervation balances high intrinsic excitability of immature dentate neurons"; Schmidt-Hieber 2004 (0); Marin-Burgin 2012; DG burst CA3 in vivo mossy (0)
26. TITLE Cav3.2 burst firing mature dentate granule cells; TITLE "Operation and plasticity of hippocampal CA3 circuits"; Arellano "Updated neuronal numbers of the rat hippocampal formation"

Full-text reads (NCBI efetch or Europe PMC, regex search): PMC3909463 (Pernia-Andrade; read via WebFetch), PMC5293146 (Senzai), PMC9630129 (McHugh), PMC4962695 and PMC4284589 (page or XML too short, abstract used), PMC3904133 (Neunuebel), PMC5079747 (Vyleta), PMC5815453 (Neubrandt), PMC3812781 (Rolls 2013), bioRxiv 2025.04.16.649153v2 (Arellano and Rakic, first 100,000 characters).

Not reachable: PMC pages gave a reCAPTCHA page to WebFetch for PMC5293146, PMC9630129, PMC4962695 (read instead through NCBI efetch where possible).
