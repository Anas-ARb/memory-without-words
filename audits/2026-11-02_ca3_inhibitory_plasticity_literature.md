# CA3 inhibitory plasticity (set 4, CA3i to CA3): literature check before removing the Vogels rule

Date: 2026-11-02. Scope: (1) plasticity of interneuron synapses onto CA3 pyramidal cells, and of pyramidal or mossy fibre synapses onto CA3 interneurons; (2) hippocampal inhibitory timing rules beyond Udakis 2020; (3) in vivo, multi-day changes of inhibition onto CA3 or CA1 pyramidal cells; (4) printed evidence that would argue for keeping a per-cell homeostatic iSTDP rule on CA3 feedback inhibition.

Tags: VERIFIED (I read the full text), VERIFIED-ABSTRACT, VERIFIED-RECORD (identifiers only), NOT FOUND. Quotes are verbatim and under 15 words. DERIVED marks my own reading, not a printed claim. No model changes are recommended.

Already verified elsewhere today and only cited here (not redone): `audits/2026-11-02_set4_vogels_literature.md` (Vogels rule as restated by Chenkov 2017; Festa et al. preprint; Udakis 2020; Woodin 2003 abstract; Joseph and Turrigiano 2017; Karlsson and Frank 2008; Ruediger 2011 and Donato 2013 abstracts; Nitz and McNaughton 2004) and `audits/2026-11-02_package_redesign_literature.md` (Peng 2010, Xue 2014, Hartman 2006, Kilman 2002, Hengen 2013, Ma 2019).

## Sources and access (all 2026-11-02)

- NCBI efetch db=pmc (JATS full text): Galvan et al. 2015 (PMC4362727), Galvan et al. 2011 review (PMC3073593, body present, not used beyond the record), Lamsa et al. 2007 (PMC3369266), Dupret et al. 2013 (PMC3627224), Bloodgood et al. 2013 (PMC4169177), Hartzell et al. 2018 (PMC6105310), Pan et al. 2022 (PMC8805193), Guo et al. 2018 (PMC5893385), Hainmueller et al. 2024 (PMC10808551), Chiu et al. 2018 (PMC5777295), Petrini et al. 2014 (PMC4059940), Ormond and Woodin 2009 (PMC2746290), Nasrallah et al. 2015 (PMC4596021).
- PMC article web pages (efetch returned no body, publisher limit; the pages loaded with no bot check on a later, slower try): Gubellini et al. 2005 (PMC6724877), Caillard et al. 1999 LTD (PMC6782510), Galvan et al. 2008 (PMC2660276), Galvan et al. 2010 (PMC2854556), Lei and McBain 2004 (PMC6730444), Pan et al. 2019 (PMC6397398), Alle et al. 2001 (PMC64746), Zucca and Valenzuela 2010 (PMC2878312). Two first attempts returned a bot check page; I stopped, waited, and the next plain request served the article. Nothing was bypassed.
- PubMed abstracts: Haas et al. 2006, Gubellini et al. 2001, Pelkey et al. 2005, Woodin et al. 2003, Ruediger et al. 2011, Donato et al. 2013, Jablonska et al. 2026, Davenport et al. 2021, He et al. 2023, Zucca and Valenzuela 2010, Nasrallah et al. 2015.
- Blocked, not bypassed: journals.physiology.org full text of Haas et al. 2006 (HTTP 403). Not tried: Lamsa et al. 2005 and Kullmann and Lamsa 2007 review (record only).
- Searches: Europe PMC REST search (TITLE_ABS queries on CA3 with iLTP, iLTD, GABAergic plasticity, IPSC plus long-term potentiation or depression, interneuron plus mossy fibre plus LTP or LTD; author queries Gaiarsa, Galvan, Barrionuevo, Lamsa, Kullmann, Woodin, Haas, Evstratova). No email or personal data was sent to any service. No .env or secrets file was read.

---

## 1. Plasticity at synapses onto CA3 pyramidal cells and onto CA3 interneurons

### 1a. Interneuron to CA3 pyramidal synapses (the set-4 synapse type)

Adult, paired-timing (spike-timing) data at interneuron to CA3 pyramidal synapses: NOT FOUND. No study in my searches pairs a CA3 interneuron's spikes with a CA3 pyramidal cell's spikes at set delays and reports the change in the IPSC. What exists is neonatal, or disynaptic in an epilepsy model.

- Caillard, Ben-Ari, Gaiarsa 1999, J Neurosci 19:7568 (PMC6782510). VERIFIED. Rat CA3 pyramidal cells, P2 to P4, when GABA is still depolarizing (they call the responses "GABA A EPSPs"). Protocol: tetanic stimulation 100 Hz, 1 s, 3 trains at 30 s, of a stratum radiatum pathway in CNQX.
  - Sign: depression (LTD). At resting potential, test-pathway slope "49 ± 9% of the control pathway 20 min after TS (n = 7; p < 0.01)" (Results). At a holding potential of minus 28 ± 2 mV: 54 ± 8% (n = 10, p < 0.01). Held at minus 80 mV: 99 ± 11% (n = 7, p = 0.90), no LTD. With D-AP5 during TS: 93 ± 7% (n = 7).
  - Quote: "LTD GABA-A induction requires a membrane depolarization." Expression presynaptic (CV squared up to 274 ± 16%).
  - Also printed (Introduction): the same tetanus in NMDA receptor antagonists gives LTP of GABA-A responses instead (citing McLean et al. 1996, not read).
- Gubellini, Ben-Ari, Gaiarsa 2005, J Neurosci 25:6236 (PMC6724877). VERIFIED. Rat CA3 pyramidal cells, P4 to P8. Protocol: 20 postsynaptic depolarizing pulses at 0.1 Hz, no presynaptic stimulation (Abstract: "induced in CA3 pyramidal neurons by delivering repetitive depolarizing pulses (DPs)").
  - Sign: potentiation of spontaneous GABA-A currents. Frequency "165 ± 30% of pre-DPs; n = 13", amplitude "138 ± 20% of pre-DPs; n = 13" (Results, both p < 0.05), lasting 30 min or more. Needs endogenous TrkB ligands (TrkB-IgG: 96 ± 9% and 108 ± 7%, n = 14). Expression presynaptic (Discussion).
- Gubellini, Ben-Ari, Gaiarsa 2001, Eur J Neurosci 14:1937 (PMID 11860488). VERIFIED-ABSTRACT. The same depolarizing-pulse protocol works only in a narrow age window: "Starting from P12, DPs were unable to induce any form of synaptic plasticity." It also failed at 0.05 Hz and 1 Hz.
- Zucca and Valenzuela 2010, J Neurosci 30:6776 (PMC2878312). VERIFIED-ABSTRACT (web page held, abstract used). Neonatal rat CA3 pyramidal cells: "dendritic BDNF release causes long-term potentiation of the frequency" of spontaneous GABA-A currents; blocked by low ethanol via L-type Ca channels.
- Pan, Puranam, McNamara 2022, eNeuro 9:ENEURO.0375-21.2021 (PMC8805193). VERIFIED. Adult mice, CA3 pyramidal cells, mossy fibre stimulation; the IPSC is disynaptic (feedforward), so the plastic synapse is not identified.
  - HFS (four trains of 100 Hz for 1 s at 10 s intervals) delivered with the CA3 pyramidal cell held at 0 mV produced LTP of the disynaptic IPSC: in control slices "184 ± 24%, n = 9" (Results, post hoc p = 0.0001); after status epilepticus 164 ± 9%, n = 17. Fig. 2D, in vitro: "31% increase, paired t test, p = 0.005". E/I ratio unchanged: 0.06 ± 0.03 before, 0.06 ± 0.02 after (Fig. 2E, p = 0.5).
  - Locus not known. Discussion: "elucidating mechanisms will require identification of the responsible population of interneurons".
- CA3 to CA2 (not CA3 pyramidal): Nasrallah, Piskorowski, Chevaleyre 2015, eNeuro (PMC4596021). VERIFIED-ABSTRACT. CA3 activity patterns produce iLTD of feedforward inhibition onto CA2 pyramidal cells. Sign: depression.

### 1b. Mossy fibre and recurrent synapses onto CA3 interneurons (the CA3 to CA3i side)

- Mossy fibre to stratum lucidum interneurons (feedforward):
  - Lei and McBain 2004, J Neurosci 24:2112 (PMC6730444). VERIFIED (web page). "Two distinct forms of long-term depression (LTD) exist at mossy fiber synapses" (Abstract): NMDA-receptor-dependent and postsynaptic at Ca-impermeable AMPA receptor synapses, NMDA-receptor-independent and presynaptic at Ca-permeable ones. HFS LTD values printed in Results: 49.5 ± 4.7% (n = 8) and 58.7 ± 2.9% (n = 6) of control.
  - Pelkey, Lavezzari, Racca, Roche, McBain 2005, Neuron 46:89 (PMID 15820696). VERIFIED-ABSTRACT. HFS gives LTD in naive slices; after mGluR7 internalization the same HFS gives potentiation. "bidirectional control of feedforward inhibition".
  - Pan, Zhao, McNamara 2019, J Neurophysiol 121:532 (PMC6397398). VERIFIED (web page). HFS LTD at Ca-permeable AMPA synapses onto SLINs, 65 ± 7% in wild type (n = 6); needs TrkB, BDNF and CB1.
- Mossy fibre to lacunosum-moleculare interneurons (feedforward):
  - Galvan, Calixto, Barrionuevo 2008, J Neurosci 28:14042 (PMC2660276). VERIFIED (web page). Rats; HFS of three trains of 100 pulses at 100 Hz every 10 s, paired with postsynaptic depolarizing current. LTP 160.6 ± 19% at 30 min in 25 of 32 cells; no LTP when the cell was clamped at minus 100 mV (102 ± 6% at 15 min, N = 10). With an mGluR1 alpha antagonist the same HFS gives LTD (73 ± 12%, N = 11). Discussion: the conjunctive requirement "fulfills the condition for Hebbian forms of synaptic plasticity".
  - Galvan et al. 2010, J Neurosci 30:2844 (PMC2854556). VERIFIED (web page, abstract used). The LTP needs postsynaptic PKA and PKC.
- Recurrent collateral (CA3 pyramidal) synapses onto CA3 interneurons (the feedback drive in set 4):
  - Galvan, Perez-Rosello, Gomez-Lira, Lara, Gutierrez, Barrionuevo 2015, Neuroscience 290:332 (PMC4362727). VERIFIED. Rats 35 ± 5 days old, SR/L-M interneurons. Abstract: "Hebbian long-term potentiation (LTP) at RC synapses on SR/L-M interneurons". HFS LTP 195 ± 8% at 30 min; LTP stable for 100 min or more (RC LTP 204 ± 14%). Blocked by postsynaptic voltage clamp, BAPTA, D-AP5 and CaMKII inhibitors.
  - Galvan et al. 2008 (above) also prints an unpublished observation: HFS of the commissural/associational input to L-M interneurons in D-AP5 "induced LTD (57.2 ± 6.8% of baseline; N = 3)". Small n, unpublished data.
- Dentate, not CA3: Alle, Jonas, Geiger 2001, PNAS 98:14708 (PMC64746). VERIFIED (web page). Mossy fibre to dentate gyrus basket cell PTP and LTP. Not a CA3 synapse.

## 2. Hippocampal and nearby inhibitory timing or coincidence rules beyond Udakis 2020

| Study | Region, prep | Protocol | Sign at coincidence or pre-before-post | Tag |
|---|---|---|---|---|
| Udakis 2020 (cited) | CA1, PV and SST onto pyramidal | pre with post burst, 100 times at 5 Hz | PV: iLTD at 0 and minus 60 ms; SST: iLTP at 0 ms | VERIFIED (earlier audit) |
| Woodin, Ganguly, Poo 2003 (cited) | hippocampal cultures and slices | post spikes within 20 ms of GABA input | weakening, via KCC2 down (E_GABA shift) | VERIFIED-ABSTRACT |
| Ormond and Woodin 2009 | adult rat CA1, feedforward inhibition | 300 pairings at 5 Hz, stimulus with 1 nA, 10 ms current | E_GABA depolarizes, conductance unchanged: weaker inhibition | VERIFIED |
| Haas, Nowotny, Abarbanel 2006 | entorhinal cortex, excitation blocked | pre stimulation paired with evoked post spike | Delta t > 0 (post after pre): potentiation; Delta t < 0: depression | VERIFIED-ABSTRACT |
| Lamsa et al. 2007 | CA1 oriens/alveus interneurons (E onto I, feedback) | HFB or single stimuli paired with hyperpolarization | anti-Hebbian LTP of excitation onto interneurons | VERIFIED |
| Chiu et al. 2018 | mouse mPFC L2/3, SOM onto pyramidal | NMDA receptor activation | iLTP of SOM IPSCs; none at PV or VIP | VERIFIED |
| Jablonska et al. 2026 | mouse CA1, SST onto pyramidal | CA3 to CA1 HFS with prolonged postsynaptic depolarization | iLTP, adult only | VERIFIED-ABSTRACT |
| Petrini et al. 2014 | cultured hippocampal neurons | chemical NMDA iLTP | iLTP (gephyrin, GABA-A receptor trapping) | VERIFIED-ABSTRACT |
| Davenport et al. 2021 | CA1 | excitatory LTP induction | alpha5 GABA-A receptors move into inhibitory synapses | VERIFIED-ABSTRACT |

Details:
- Ormond and Woodin 2009, PLoS One 4:e7224 (PMC2746290). VERIFIED. Methods: plasticity induced by pairing stimulation "with simultaneous current injection (1 nA for 10 ms) at 5 Hz (300 pairings". Figure headings: "EGABA depolarization underlies a large component of mixed LTP"; "Depolarization of EGABA can be induced by as few as 50 pairings." The GABAergic change needs NMDA receptors (APV blocks it).
- Haas et al. 2006, J Neurophysiol 96:3305 (PMID 16928795). VERIFIED-ABSTRACT. "for Deltat > 0 inhibitory responses potentiated, peaking at a delay of 10 ms". For Delta t < 0, depression with a maximum near 10 ms. Calcium via voltage-gated channels. This is the one printed Hebbian-sign inhibitory timing rule I found near the hippocampus, but it is asymmetric (it depresses for post-before-pre), it is in entorhinal cortex, and the main text was blocked.
- Lamsa, Heeroma, Somogyi, Rusakov, Kullmann 2007, Science 315:1262 (PMC3369266). VERIFIED. Abstract: "It is induced by presynaptic activity but prevented by postsynaptic depolarization." In-phase associative pairing failed (n = 7). Pairing with hyperpolarization gave LTP in 8 of 11 cells. This is the E to I (pyramidal to feedback interneuron) synapse in CA1, not I to E.
- Chiu et al. 2018, Neuron 97:368 (PMC5777295). VERIFIED. SOM-IPSCs "171 ± 18%, n = 8 cells, p=0.02" after NMDA; PV 105 ± 5% (n = 7), VIP 91 ± 8% (n = 8). Prefrontal cortex, not hippocampus. Introduction: "Many previous studies have demonstrated a coupling of postsynaptic spiking with modification of perisomatic inhibition".
- Jablonska et al. 2026, Neuropharmacology 302:111214 (PMID 42833614). VERIFIED-ABSTRACT. "iLTP was only present in the adult group" (more than 45 days). Excitatory LTP was needed for iLTP. Bath cycloheximide "converted co-occurring iLTP into iLTD".
- A Vogels-form rule (symmetric window, any near-coincident pre/post pair potentiates, each presynaptic spike alone depresses, set by a target rate) measured at any hippocampal inhibitory synapse: NOT FOUND.

## 3. In vivo multi-day evidence about inhibition onto CA3 or CA1 pyramidal cells

- CA3 feedforward (mossy fibre to interneuron), structural:
  - Ruediger et al. 2011 (cited, VERIFIED-ABSTRACT): learning raises mossy fibre filopodial synapses onto fast-spiking interneurons, "long-lasting and reversible".
  - Guo et al. 2018, Nat Med 24:438 (PMC5893385). VERIFIED. Contextual fear conditioning: engram-bearing granule cells had "significantly greater number of MFT filopodia than non-tagged DGCs one day post training" (Results). Aged (17 month) mice "were refractory to learning-induced increases in number of MFT filopodia". Abstract: abLIM3 knockdown "enhance[s] feed-forward inhibition onto CA3". The paper also prints that evidence linking such connectivity to measured inhibition onto CA3 "is conspicuously absent" before their study. CA3 pyramidal firing rates over days were not measured.
- CA3 PV network state: Donato et al. 2013 (cited, VERIFIED-ABSTRACT). Low-PV configuration during maze training, high-PV "after learning completion". Synapse-level strength onto CA3 pyramidal cells and pyramidal rates not given in the abstract.
- CA3 and CA1 interneuron activity with novelty (session scale, not days):
  - Hainmueller, Cazala, Huang, Bartos 2024, Nat Commun 15:714 (PMC10808551). VERIFIED. Two-photon imaging of PV and SOM cells in DG and CA1 to CA3. Abstract: "Parvalbumin-interneurons increased activity with running-speed and reduced it in novel environments." Discussion: this "suggests diminished perisomatic and dendritic inhibition in CA2/3 and CA1". Mice were familiarised over several days of 10 to 60 min sessions before testing, but no day-by-day inhibition trajectory is printed.
  - Nitz and McNaughton 2004 (cited): CA1 interneurons fire less in novel environments.
- CA1 feedback circuit during learning:
  - Dupret, O'Neill, Csicsvari 2013, Neuron 77:1163 (PMC3627224). VERIFIED. Cheeseboard learning within a session. "About 25% of interneurons exhibited significant increases in their rate, while an additional 43%" showed decreases. Pyramidal to interneuron spike transmission probability "can either increase ... or decrease" after learning. These are E to I changes in CA1, bidirectional, assembly-specific. No CA3 data.
- CA1 perisomatic inhibition over days of enrichment, per cell:
  - Bloodgood, Sharma, Browne, Trepman, Greenberg 2013, Nature 503:121 (PMC4169177). VERIFIED. Methods: mice were housed in an enriched environment for 4 to 10 days (the printed range uses a dash, so it is not quoted here). Enrichment "leads to an increase in the number of somatic and a decrease" in dendritic inhibitory synapses. NPAS4 (activity-induced in the pyramidal cell) drives this; no difference between neighbouring NPAS4 knockout and wild-type cells in standard housing.
  - Hartzell et al. 2018, eLife 7:e35927 (PMC6105310). VERIFIED. Juvenile mice (P21 to 28), four days of enrichment. CCK basket-cell eIPSCs "~30% smaller in Npas4 KO neurons than in neighboring WT neurons" (552.47 ± 104.75 pA vs 389.80 ± 121.90 pA, p = 0.032, Wilcoxon). Abstract: NPAS4 "increases the number of synapses made onto PNs by individual CCKBCs".
  - These are CA1, not CA3, and the trigger is experience-driven transcription in the postsynaptic cell, not a measured spike-timing rule. Pyramidal rates were not tracked.
- CA3 rates over days: Karlsson and Frank 2008 (cited): CA3 mean about 0.3 Hz, flat across days; interneurons not analysed.
- Pan et al. 2022 (above) recorded in vivo for 7 days after status epilepticus, but the in vivo measure is the mossy fibre field potential, not inhibition; IPSC LTP was ex vivo.
- A study that tracks inhibitory synaptic strength onto CA3 pyramidal cells across days of familiarisation together with CA3 pyramidal rates: NOT FOUND.

## 4. Printed evidence that could argue FOR a per-cell homeostatic inhibitory rule on CA3 feedback inhibition

- Neonatal CA3 (Gubellini 2005; Zucca 2010): postsynaptic depolarization of a CA3 pyramidal cell alone potentiates its GABA-A input (165 ± 30% frequency, 138 ± 20% amplitude). Direction matches "more postsynaptic activity, more inhibition". Limits: P0 to P8 only (none from P12), GABA is depolarizing then, and expression is presynaptic via BDNF.
- CA1 in vivo (Bloodgood 2013; Hartzell 2018): experience-driven NPAS4 in a pyramidal cell raises somatic (CCK basket) inhibition onto that cell over 4 to 10 days, shown by comparing neighbouring cells. This is per-cell and activity-dependent, in CA1, juvenile, via transcription.
- Cultures and cortex (cited): Peng 2010 (single-cell firing raises mIPSC amplitude within hours); Xue 2014 (V1 PV inhibition matched per cell, both ways, over about a week).
- CA3 disynaptic (Pan 2022): mossy fibre HFS potentiates both EPSC and feedforward IPSC so that E/I stays at 0.06. Co-regulation of E and I, but feedforward and with unknown locus.
- Feedback E to I side (Galvan 2015): recurrent CA3 to interneuron synapses show Hebbian, NMDA-dependent LTP (195 ± 8%). This strengthens the drive of feedback inhibition by active pyramidal cells; it is plasticity of the E to I synapse, not the I to E synapse that set 4 makes plastic.
- Against, or not matching the Vogels form: Joseph and Turrigiano 2017 (no cell-autonomous inhibitory scaling, culture); Hartman 2006 (downward change follows network, not cell); Udakis 2020 (PV coincidence gives iLTD, CA1); Woodin 2003 and Ormond and Woodin 2009 (coincidence weakens inhibition via E_GABA); Caillard 1999 (neonatal CA3 tetanus with depolarization gives iLTD); Hainmueller 2024 (CA2/3 PV and SOM activity drops in novelty).
- Printed evidence that inhibition onto individual CA3 pyramidal cells tracks each cell's own rate toward a set point: NOT FOUND.

---

## Synthesis

(a) Is a Vogels-form rule (Hebbian, pre/post coincidence potentiates inhibition, with a rate target) supported at interneuron to CA3 pyramidal synapses?
No direct support was found. No paired-timing (iSTDP) study exists in my searches for CA3 interneuron to CA3 pyramidal synapses in adult tissue (NOT FOUND). The only CA3 pyramidal GABA plasticity data in slices are neonatal (P0 to P8): postsynaptic depolarization alone gives LTP of GABA input (Gubellini 2005), and tetanus plus depolarization gives LTD through NMDA receptors (Caillard 1999). The one adult CA3 result is LTP of a disynaptic feedforward IPSC whose locus is unknown (Pan 2022). None of these tests a symmetric coincidence window or a rate target.

(b) What sign and form do the hippocampal data show?
- I to E onto hippocampal pyramidal cells: mixed, and mostly not Vogels-like. CA1 PV (perisomatic, basket) synapses give iLTD at coincidence and at pre-before-post (Udakis 2020). Coincident pre/post activity weakens inhibition through a chloride (E_GABA) shift in CA1 (Woodin 2003; Ormond and Woodin 2009, adult). Dendritic SST synapses give iLTP at coincidence (Udakis 2020, CA1), after NMDA activation (Chiu 2018, mPFC), or with HFS plus depolarization in adults only (Jablonska 2026, CA1). The only printed Hebbian-sign timing window at inhibitory synapses near the hippocampus is asymmetric (potentiation for post after pre, depression for the reverse, peak about 10 ms) and is in entorhinal cortex (Haas 2006, abstract only).
- E to I in CA3: mossy fibre to interneuron plasticity depends on cell type and state: LTD at stratum lucidum interneurons (Lei and McBain 2004; Pan 2019), switched to potentiation by mGluR7 internalization (Pelkey 2005); Hebbian LTP or LTD at lacunosum-moleculare interneurons (Galvan 2008). Recurrent CA3 to interneuron synapses show Hebbian, NMDA-dependent LTP (Galvan 2015). In CA1 the feedback E to I synapse is anti-Hebbian (Lamsa 2007).
- So the sign at perisomatic (basket) synapses is mostly depression with coincidence, and the potentiating cases are dendritic (SST) or developmental.

(c) Is there in vivo support for inhibition onto CA3 growing over days of familiarisation?
Partly, and only for feedforward structure. Mossy fibre filopodial contacts onto CA3 interneurons increase after learning, measured one day after training and described as long-lasting (Ruediger 2011; Guo 2018), and the PV network shifts to a high-PV state after learning is complete (Donato 2013). None measures feedback (CA3i to CA3) synaptic strength or CA3 pyramidal rates across days. CA3 rates are flat across days at the population level (Karlsson and Frank 2008), and CA2/3 interneuron activity falls in novel environments (Hainmueller 2024), which runs opposite to a rule that grows inhibition during the low-rate early days. Per-cell, multi-day growth of perisomatic inhibition is printed only in CA1 and driven by NPAS4 transcription (Bloodgood 2013; Hartzell 2018), not by a spike-timing rule.

(d) Gaps
1. No adult CA3 interneuron to CA3 pyramidal timing-rule study found; basket (PV, CCK) synapses onto CA3 pyramidal cells are unmeasured for iSTDP.
2. The neonatal CA3 GABA plasticity (Caillard 1999; Gubellini 2001, 2005) happens while GABA is depolarizing and stops by P12, so it does not carry over to adults.
3. Pan 2022 does not identify which synapse carries the IPSC LTP.
4. Haas 2006 main text was blocked (HTTP 403); Lamsa 2005, Kullmann and Lamsa 2007 and Pelkey and McBain reviews were not read.
5. No in vivo study pairs CA3i to CA3 synaptic strength with CA3 pyramidal rates over days; the CA1 NPAS4 studies are juvenile and did not track rates.
6. Printed evidence that inhibition onto each CA3 pyramidal cell follows that cell's own rate toward a set point: NOT FOUND.
