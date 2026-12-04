# Replay, plateaus and sleep: short literature step (2026-11-03)

Question: can offline replay (SWRs, rest, sleep) give a CA3 memory extra plateau or BTSP chances, and how many?

Method: paper-lookup skill. Records from Europe PMC REST search (resultType=core). Full text from Europe PMC fullTextXML or NCBI PMC eFetch (db=pmc, retmode=xml). Accessed 2026-11-03. No email sent to any service. No Unpaywall.

Tags: VERIFIED = read in retrieved full text (section given). ABSTRACT-ONLY = only the abstract was retrievable. NOT VERIFIED = no source checked.

## Q1. Plateaus, complex spikes, BTSP during SWRs, rest, sleep

| Source | Finding | Tag |
|---|---|---|
| Sadowski, Jones, Mellor 2016 Cell Rep, DOI 10.1016/j.celrep.2016.01.061, PMID 26904941 | Rest-box spike trains (first 5 min after running) replayed into acute rat slices induce CA3 to CA1 LTP only with SWR-like synaptic input and dendritic depolarization; timing of CA3/CA1 spikes relative to SWR onset decides LTP. It is a slice test, not in vivo. | VERIFIED (Summary, Highlights, Results "Induction of LTP by Reactivation Events", Fig 1, Fig 5) |
| Same paper | "we did not see plateau potentials in our recordings, and during SWRs, plateau potentials are largely absent (Bittner et al., 2015)". LTP during SWRs "is not reliant on the generation of plateau potentials". | VERIFIED (Discussion) |
| Bittner et al. 2015 Nat Neurosci, DOI 10.1038/nn.4062, PMID 26167906 | After a plateau induced a place field during running, ripple depolarization rose from 2.0 to 4.3 mV and APs per ripple from 0.01 to 0.10 (N=16); in-field ripples 0.154 vs out-of-field 0.047 AP. Plateaus were induced in running, not seen in ripples. | VERIFIED (Results "Impact on sharp wave/ripple related activity", Fig 8; Discussion) |
| Bittner et al. 2017 Science (BTSP), DOI 10.1126/science.aan3846, PMID 28883072 | Full text has no mention of ripples, rest or sleep. Plateaus studied in running only. | VERIFIED (absence, full-text search) |
| Rolotti et al. 2022 Neuron, DOI 10.1016/j.neuron.2021.12.017, PMID 35041805 | CA1 basal dendrite Ca activity rises in immobility, concentrated in SWRs; branch spike prevalence higher in SWR than REST and RUN; independent dendritic events during SWRs "relatively rare". These are basal dendrite events coupled to the soma, not apical plateaus. | VERIFIED (Results "Somatic-dendritic coupling...", Fig 2F to H) |
| Hulse et al. 2016 Neuron, DOI 10.1016/j.neuron.2016.01.014, PMID 26889811 | Whole-cell CA1 in awake mice: consistent subthreshold depolarization keeps "most neurons silent" in most ripples. No plateau reported in searched text. | VERIFIED (Discussion, Highlights) |
| English et al. 2014 J Neurosci, DOI 10.1523/jneurosci.2600-14.2014, PMID 25471587 | Large CA1 depolarizations in SWRs but spiking held down by shunting inhibition; post-ripple hyperpolarization. | ABSTRACT-ONLY |
| Kamondi, Acsady, Buzsaki 1998 J Neurosci, DOI 10.1523/jneurosci.18-10-03919.1998, PMID 9570819 | CA1 apical dendrite recordings in vivo (anesthetized): large dendritic fast spikes and putative Ca spikes during sharp waves. Closest old evidence for dendritic Ca events in SWs. | ABSTRACT-ONLY |
| Norimoto et al. 2018 Science, DOI 10.1126/science.aao0702, PMID 29439023 | SWRs in slow-wave states trigger NMDA-dependent, pathway-specific synaptic depression; silencing SWRs blocks it and impairs new learning. | ABSTRACT-ONLY |
| Wilmerding, Gourianova, Grienberger 2026 review, DOI 10.1016/j.crneur.2026.100167, PMID 42761557 | Plateaus during REM sleep theta are raised only as an open idea ("may also be initiated"), needing voltage imaging to test. | VERIFIED (section "Generalizing BTSP") |

Answer: plateaus are reported as largely absent during CA1 SWRs. No study found shows BTSP plateaus in SWRs, rest or sleep, in CA1 or CA3. SWRs instead give depolarization-gated, spike-timing LTP (slice) and, in sleep, net depression.

## Q2. SWR rates and share that replay a given experience

| Source | Number | Tag |
|---|---|---|
| Buzsaki 2015 Hippocampus review, DOI 10.1002/hipo.22488, PMID 26135716 | Early SPW rates 2 to 5 per min; later estimates "non-REM sleep: 2 to 4/s; waking immobility: 1 to 2/s", most events small; rate depends on detection threshold. Note: this is high next to the rows below. | VERIFIED (section "Emergent Properties of SPW Bursts") |
| Same review | 1.5% of CA1 pyramidal cells take part in half of SPW-Rs; half of cells fire in under 10% of SPW-Rs. | VERIFIED (same section) |
| Davidson, Kloosterman, Wilson 2009 Neuron, DOI 10.1016/j.neuron.2009.07.027, PMID 19709631 | Awake stops on a long track: 0.32 to 0.40 candidate events/s; 16% of candidate events held significant replay (p<0.01), 29% at p<0.05; 33% of long events. | VERIFIED (Results "Extended replay detected by neural decoding") |
| Karlsson and Frank 2009 Nat Neurosci, DOI 10.1038/nn.2344, PMID 19525943 | Of candidate SWRs (at least 5 place cells active): 47% replay E1 during first E1 exposure; 44.1% replay E1 in awake rest box; 41.2% replay E1 while in E2 (remote). Share of all SWRs is lower, since candidates need 5 cells. | VERIFIED (Results, three sections on E1 replay) |
| Aleman-Zapata et al. 2026 Sleep, DOI 10.1093/sleep/zsag168, PMID 42319042 | Rat sleep ripple subtypes: 17.8, 5.4, 6.8 per min, sum about 30 per min (0.5/s). | VERIFIED (Results "Identifying ripple subtypes", Fig 1F) |
| Yang and Eschenko 2026 eLife, DOI 10.7554/elife.109159, PMID 42695985 | Average ripple rate 18.2 per min (0.30/s) in rats; state split not read. | VERIFIED (Results, Fig 1C) |
| Eschenko et al. 2008 Learn Mem, DOI 10.1101/lm.726008, PMID 18385477 | Learning raises SWR count in the first hour of post-learning SWS; size and duration raised up to 2 h; no change after habituation. | ABSTRACT-ONLY |
| Wilson and McNaughton 1994 Science, DOI 10.1126/science.8036517, PMID 8036517 | Co-firing from behavior reappears in later SWS and "declined gradually during each post-behavior sleep session". | ABSTRACT-ONLY |
| Lee and Wilson 2002 Neuron, DOI 10.1016/s0896-6273(02)01096-6, PMID 12495631 | SWS sequences after (not before) running, about 100 ms bursts, about 20-fold time compression. No share given in abstract. | ABSTRACT-ONLY |
| Kudrimoti et al. 1999 J Neurosci, PMID 10234037 | Reinstatement strongest in SWRs, in SWS and quiet wake; two experiences reactivate interleaved; none in REM. | ABSTRACT-ONLY |
| Girardeau et al. 2009 Nat Neurosci, PMID 19749750 | Removing post-training SWRs impairs spatial memory. | ABSTRACT-ONLY |

Share of sleep SWRs that replay one given experience: not found in a retrieved full text. NOT VERIFIED.

## Q3. Rat time asleep per 24 h

Source: Simasko and Mukherjee 2009 Behav Brain Res, DOI 10.1016/j.bbr.2008.09.003, PMID 18835301, 26 male Sprague-Dawley rats, 12:12 light:dark. VERIFIED (Table 1, Subjects).

| Item (Table 1) | Dark 12 h | Light 12 h |
|---|---|---|
| % of time in vigilance cycling (sleep bouts) | 44.5 | 84.8 |
| SWS, % of cycling | 55.7 | 60.4 |
| REMS, % of cycling | 6.8 | 16.9 |
| Brief wake, % of cycling | 37.5 | 22.7 |

My arithmetic from Table 1 (derived, not stated in paper):
- SWS: dark 0.445 x 0.557 = 24.8%; light 0.848 x 0.604 = 51.2%; 24 h mean (24.8 + 51.2) / 2 = 38.0% = 9.1 h.
- REMS: dark 0.445 x 0.068 = 3.0%; light 0.848 x 0.169 = 14.3%; mean 8.7% = 2.1 h.
- Total sleep about 46.7% of 24 h = 11.2 h.
- Brief wake inside sleep bouts: dark 16.7%, light 19.2%, mean about 18% = 4.3 h. This is not the same as quiet awake rest.
Awake immobile rest share per 24 h: NOT VERIFIED (no source checked).

## Q4. CA3 origin and CA3 interneurons in SWRs

| Source | Finding | Tag |
|---|---|---|
| Csicsvari et al. 2000 Neuron, DOI 10.1016/s0896-6273(00)00135-5, PMID 11144366 | SPW bursts start in CA3a-b, spread to CA3c, then CA1; synchronous firing of over 10% of CA3 in 100 ms needed to move CA1. | ABSTRACT-ONLY |
| Tukker et al. 2013 J Neurosci, DOI 10.1523/jneurosci.5052-12.2013, PMID 23595740 | CA2/3 PV basket cells (anesthetized rats) increase firing during CA1 sharp waves; lock to local CA3 ripples. | ABSTRACT-ONLY |
| Hajos et al. 2013 J Neurosci, DOI 10.1523/jneurosci.5729-12.2013, PMID 23843535 | In CA3 slices, "the vast majority of interneurons fired during SWRs", few pyramidal cells; PV basket cells among the most active; ivy cells silent; main input to pyramidal cells in SWRs is inhibitory. | ABSTRACT-ONLY |
| Klausberger et al. 2003 Nature, PMID 12594513 | Basket, axo-axonic, O-LM cells differ in theta and ripples (CA1, anesthetized). | ABSTRACT-ONLY |
| Buzsaki 2015 review (above) | CA1 PV basket and bistratified cells fire time-locked to SPW-Rs; axo-axonic and O-LM cells suppressed. | VERIFIED (section "Discharge Patterns of Inhibitory Neurons During SPW-Rs") |
| Judak et al. 2022 Nat Commun, DOI 10.1038/s41467-022-34520-1, PMID 36344570 | CA1 PV interneuron basal dendrites make local dendritic Ca spikes in SWRs in awake mice; SWR doublets (within about 150 ms) give 2.5 to 3-fold larger spikes. | ABSTRACT-ONLY |

Answer: real CA3 interneurons, mainly PV basket cells, fire strongly in SWRs. A model with nearly silent CA3 interneurons in sleep does not match this.

## Scale check for the model (arithmetic)

- Real rat: 9.1 h SWS = 32,760 s. At 0.3 to 0.5 SWR/s: 32,760 x 0.3 = 9,828 to 32,760 x 0.5 = 16,380 SWRs per day.
- Model: 21 s sleep per day. 21 x 0.3 = 6 to 21 x 0.5 = 11 SWRs per day. Compression 32,760 / 21 = 1,560-fold.
- Awake rest (Davidson): 0.36 events/s x 16% = about 0.06 significant replays/s, about 3.5 per min of stopping.

## Hypotheses: "plateau opportunities during replay" (not findings)

- H1. Replay is not a plateau source. Treat SWRs as windows of extra dendritic depolarization that allow timing-based LTP (Sadowski 2016) in cells already tagged by an awake plateau, not as new BTSP events. Tagged cells could join replay about 10 times more often (Bittner 2015: 0.01 to 0.10 AP per ripple).
- H2. Each replay that includes a tagged CA3 cell gives one small potentiation chance; counts could follow 0.3 to 0.5 SWR/s in sleep and about 0.06 significant replays/s in awake rest, times the share of SWRs carrying that memory (about 16 to 44% of candidate events in awake data; sleep share unknown). Sleep SWRs should also carry a net depression term (Norimoto 2018, abstract-only).
- H3. CA3 basket cells should be active, not silent, in sleep SWRs; the model's 21 s sleep gives about 6 to 11 SWRs, which may be too few to test any replay rule. Plateaus in REM theta remain an untested idea only (Wilmerding 2026).
