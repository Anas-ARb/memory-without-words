# Set 2 (LEC / lateral perforant path to CA3): is pair STDP supported? Literature check

Literature step, 2026-11-02. Report only: no code, parameter or result file was changed; no simulation was run.
Privacy: no email or personal data was sent to any service (PubMed and PMC E-utilities, Europe PMC, bioRxiv API and
one bioRxiv HTML page, Semantic Scholar and OpenAlex open-access lookups only; no Unpaywall). No .env or secret file
was read. One publisher page (journals.physiology.org, Do 2002) answered with a bot check ("Just a moment..."); I did
not work around it and used other sources instead.

Context: set 2 is the LEC-like (lateral perforant path, LPP) input to CA3 pyramidal cells. In the model it carries
additive pair STDP (and, per the brief, BTSP plateaus). D37 removed pair STDP from set 1 (medial EC / PP to CA3)
after audits/2026-11-01_ec_ca3_stdp_literature.md found no pair STDP at PP to CA3. Owner's basis to verify: "pair
STDP at LEC/perforant path to CA3 has no support, as for set 1 in D37; LPP LTP is NMDA-independent and
opioid-dependent, Do 2002".

Note for the caller: audits/2026-11-02_d37_draft.md (line 84) says "BTSP is set 1 only", while this brief says set
2 carries BTSP plateaus. I did not read code to settle which is true; please check before the set-2 entry is written.

## Tags

- VERIFIED: read in full text that I retrieved (PMC JATS via E-utilities efetch, or bioRxiv HTML), quote exact.
- VERIFIED-ABSTRACT: read in the PubMed abstract (E-utilities efetch, raw text), quote exact.
- VERIFIED-RECORD: bibliographic record only (title, journal, year, IDs).
- NOT FOUND: searched, not found; the search is stated.
- DERIVED: my arithmetic on printed numbers, shown.
- Quotes are under 15 words; Unicode symbols (mu, plus-minus) are written out.

## Already in the project (cited, not redone)

- audits/2026-11-01_ec_ca3_stdp_literature.md, section 1: no pair STDP experiment at PP to CA3, in vitro or in vivo
  (Europe PMC and PubMed searches described there, section 1.4). PP-CA3 plasticity shown only with HFS, associative,
  heterosynaptic and 5 Hz LFS protocols (McMahon and Barrionuevo 2002; Do 2002; Martinez 2002; Tsukamoto 2003;
  Fung 2011; Eom 2025). Single-spike pairs at physiological Ca do nothing at CA3 to CA1 (Inglebert 2020); in CA3 a
  single bAP pairing gave no LTP, three spikes at 200 Hz did (Brandalise 2016). Place input in vivo is shaped mainly
  by BTSP (Bittner 2017; Milstein 2021). That file already lists Do 2002, Martinez 2002, McMahon 2002 and
  Berzhanskaya 1998 at abstract level, and Martinez-Gallego 2024 as the nearest entorhinal STDP (EC to DG).
- audits/2026-11-01_set2_literature.md: set-2 sizes and rates (Perez-Rosello 2011 PP uEPSP 0.3 mV, etc.); lists
  Do 2002 as "qualitative only".
- audits/2026-11-02_ca3_inhibitory_plasticity_literature.md: inhibitory plasticity, not repeated here.

New in this file: full text of Martinez, Do and Derrick 2011 (LPP-CA3 and MPP-CA3 LTP magnitudes, n, protocol);
Breindl 1994; Kosub 2005; the LPP-DG opioid literature (Bramham, Xie and Lewis, Hanse and Gustafsson); LPP-DG
timing STDP (Lin 2006 abstract; Martinez-Gallego 2024 full text, numbers); LEC-CA3 in vivo and circuit papers (Lu
2013; Robert 2025 full text; O'Neil 2026 preprint full text; Li 2023 preprint full text / Li 2024 Cell abstract).

## Q1. Do et al. 2002 and the Derrick / Martinez LPP and MPP to CA3 LTP papers

Correction to the brief: Do 2002 is in J Neurophysiol, not J Neurosci.

**Do VH, Martinez CO, Martinez JL Jr, Derrick BE (2002). J Neurophysiol 87:669-678. DOI 10.1152/jn.00938.2000,
PMID 11826036. VERIFIED-ABSTRACT.** Full text: publisher bot check; OpenAlex and Semantic Scholar list it as closed
(no OA copy). Adult pentobarbital-anaesthetised rats, in vivo.
- MPP-CA3 NMDA dependent, abstract: "medial perforant path-CA3 synapses display LTP that is blocked by both local
  and systemic" administration of (+/-)-CPP.
- LPP-CA3 NMDA independent, abstract: "LTP induced at the lateral perforant path-CA3 synapses is not blocked".
- LPP-CA3 opioid dependent, abstract: "is blocked by the opioid receptor antagonist naloxone"; also "blocked by the
  selective mu opioid receptor antagonist" CTOP, "but not the selective delta opioid receptor antagonist" naltrindole.
- MPP-CA3 not opioid dependent: "CTOP was without effect on the induction of medial perforant path-CA3 LTP."
- Induction protocol, LTP magnitudes and n: NOT FOUND (full text unreachable). Martinez 2011 (below) gives the lab's
  protocol and per-group magnitudes for the same preparation.
- Owner's basis: VERIFIED-ABSTRACT for LPP-CA3 in vivo (NMDA independent, naloxone and mu-opioid dependent).

**Martinez CO, Do VH, Derrick BE (2011). Endogenous opioid peptides contribute to associative LTP in the hippocampal
CA3 region. Neurobiol Learn Mem 96:207-217. DOI 10.1016/j.nlm.2011.04.014, PMID 21571085, PMC3148423. VERIFIED
(full text, PMC author manuscript).** Same lab and preparation as Do 2002.
- Preparation (Methods 2.1): adult male Sprague-Dawley rats, 350 to 450 g, pentobarbital, recording in CA3b, fEPSP
  initial slope.
- Induction (Methods 2.2): "five theta burst trains", each "five 50 ms, 400 Hz bursts delivered at 200-ms intervals";
  strong = intensity giving 50% of maximal fEPSP, weak = 25%. DERIVED: 400 Hz x 0.05 s = 20 pulses per burst; x 5
  bursts = 100 per train; x 5 trains = 500 pulses.
- Measured "between 26 and 30 minutes after homosynaptic stimulation" (Methods 2.3).
- Exclusion rule: "Animals displaying LTP > 20% of baseline 10-15 min following weak trains were eliminated".
- Homosynaptic LPP-CA3 LTP (strong TBS, before any drug; Results 3.2 and 3.4): 124 +/- 3% (n = 6), 146 +/- 17%
  (n = 5), 137 +/- 10% (n = 5), 144.9 +/- 12% (n = 4). Quote: "input-specific potentiation of lateral perforant
  path-CA3 responses". DERIVED n-weighted mean: (124 x 6 + 146 x 5 + 137 x 5 + 144.9 x 4) / 20 = 2738.6 / 20 =
  136.9% of baseline, i.e. about +37% after 500 pulses at 400 Hz.
- Homosynaptic MPP-CA3 LTP (strong TBS; Results 3.3 and 3.4): 138 +/- 13% (n = 5), 133.8 +/- 6% (n = 6), 138 +/- 5%
  (n = 6), 128.6 +/- 4% (n = 5). DERIVED mean: (690 + 802.8 + 828 + 643) / 22 = 2963.8 / 22 = 134.7%.
- Cooperativity (intensity threshold): weak (25%) LPP TBS alone gave 87 +/- 9%, 114 +/- 9%, 107 +/- 15%, 111.3 +/- 5%,
  all "p > 0.05"; weak MPP TBS alone gave 104 +/- 9%, 102 +/- 15%, 103 +/- 9%, 100.2 +/- 3%. So 500 pulses at 400 Hz
  at low intensity do not potentiate either path on their own.
- Associativity (Results 3.3): weak LPP + strong MPP gave 127 +/- 6% (vehicle); with naloxone 151 +/- 14%; with CTOP
  159 +/- 27%; with CPP 101.0 +/- 3% (n = 5, blocked). Quote: "strong activation of non-opioidergic afferents can
  substitute for the opioid receptor activation" (abstract).
- Associativity the other way (Results 3.2): weak MPP + strong LPP gave 139 +/- 12% (vehicle); naloxone 101 +/- 10%
  and CTOP 110 +/- 16% (blocked); CPP 102 +/- 3% (n = 4, blocked). Printed inconsistency: the CPP sentence in 3.4
  says "associative LTP of the opioidergic lateral perforant path-CA3 responses was blocked" for the weak-MPP /
  strong-LPP arm, while the next sentence and the Discussion say associative MPP LTP was blocked. I read it as a
  typo for MPP; flagged, not resolved.
- Mechanism proposed (Discussion, not measured): opioid action is disinhibition; LPP LTP "may involve postsynaptic
  calcium influx via voltage-dependent calcium channels". Speculative in the source.
- In vivo vs in vitro (Methods 2.1): selective MPP vs LPP stimulation "is more difficult in vitro" in CA3 SLM. This
  matters for reading McMahon and Barrionuevo 2002 (slices, PP not split into MPP and LPP; PP LTP blocked by APV;
  VERIFIED-ABSTRACT in the earlier audit).
- Timing: all inductions are simultaneous trains; no pre/post spike timing was varied. NOT a timing study.

**Breindl A, Derrick BE, Rodriguez SB, Martinez JL Jr (1994). Brain Res Bull 33:17-24. DOI
10.1016/0361-9230(94)90045-0, PMID 8275323. VERIFIED-ABSTRACT** (full text closed per OpenAlex).
- "naloxone (10 nmol), applied to the hippocampal CA3 region 10 min prior to tetanization" blocked LPP-CA3 LTP
  "induced by high-frequency stimulation"; MPP-CA3 LTP "was not attenuated". (+)-naloxone "was without effect".
- Induction only: naloxone 1 h after LTP "did not reverse established lateral perforant path-CA3 LTP".
- Time course: "LTP of lateral perforant path responses was slow to develop", MPP LTP "developed immediately".
- Magnitudes, n, train parameters: NOT FOUND (abstract only).

**Martinez CO, Do VH, Martinez JL Jr, Derrick BE (2002). Brain Res 940:86-94. PMID 12020879. VERIFIED-ABSTRACT.**
Associative LTP between MPP, LPP and C/A inputs to CA3 in vivo, from trains: weak trains "displayed associative LTP
when these same trains were delivered in conjunction with high-intensity trains". Magnitudes NOT FOUND here; the
2011 full text above repeats the design with numbers.

**Kosub KA, Do VH, Derrick BE (2005). Neurosci Lett 374:29-34. DOI 10.1016/j.neulet.2004.10.028, PMID 15631891.
VERIFIED-ABSTRACT.** LPP HFS in vivo; "Systemic administration of CPP (10 mg/kg) was ineffective in blocking" LPP-CA3
LTP, but the "heterosynaptic LTD of medial perforant path-CA3 responses was blocked completely by CPP". So LPP
activity drives an NMDA-dependent heterosynaptic depression of MPP-CA3 while its own LTP is NMDA independent.

**Derrick BE, Martinez JL Jr (1996). Nature 381:429-434. DOI 10.1038/381429a0, PMID 8632800. VERIFIED-ABSTRACT.**
Mossy fibre to CA3, not LPP. Mossy fibre LTD (associative, heterosynaptic, homosynaptic) appears "when only two of
the three conditions necessary for mossy fibre LTP induction are provided". The three conditions are not named in
the abstract (NOT FOUND). Relevant only as the lab's model of opioid-gated, NMDA-independent CA3 plasticity: rule
written in conditions (frequency, intensity, coactivity), not in spike-pair timing.

**Derrick BE, Martinez JL Jr (1994). PNAS 91:10290-10294. PMID 7937943, PMC45005. VERIFIED-ABSTRACT.** Mossy fibre:
the mu-opioid-dependent LTP shows cooperativity ("Moderate-, but not low-, intensity trains induced mossy fiber
LTP"), and associativity with commissural trains; the authors call it "a frequency-dependent variation of Hebbian
associative LTP induction". **Derrick and Martinez 1994 J Neurosci 14:4359 (PMID 7913121, VERIFIED-ABSTRACT):** a
threshold of "bursts of 25-30 pulses being the minimum for LTP induction" at 100 Hz (mossy fibre). These set the lab's
view that opioid-dependent LTP needs sustained high-frequency input to release the peptide.

**Berzhanskaya, Urban and Barrionuevo 1998 (PMID 9535972)** and **McMahon and Barrionuevo 2002 (PMID 12091576)**:
covered in the earlier audit (VERIFIED-ABSTRACT there): over 30% of PP EPSC NMDA mediated; PP-CA3 LTP in slices is
APV sensitive, associative with mossy fibres, no timing test. Neither separates LPP from MPP.

**LPP to dentate gyrus, opioid dependence (nearest LPP target).** All VERIFIED-ABSTRACT:
- Bramham, Errington and Bliss 1988, Brain Res 449:352 (PMID 3395853), in vivo: naloxone "blocked the induction, but
  not the maintenance of LTP in the lateral perforant path"; MPP unaffected; 400 Hz train.
- Bramham, Milgram and Srebro 1991, Brain Res 567:42 (PMID 1667745), in vivo: "400 Hz, 8 bursts of 8 pulses"; LPP
  LTP blocked by naloxone and by the delta antagonist ICI 174,864.
- Bramham and Sarvey 1996, J Neurosci 16:8123 (PMID 8987837), slices: "Naloxone blocked LTP in standard buffer",
  but normal LTP in picrotoxin; "NMDA receptor blockade completely inhibited LTP" in both. So at LPP-DG in slices,
  LTP is opioid gated through inhibition and NMDA dependent.
- Xie and Lewis 1991 JPET 256:289 (PMID 1671096) and 1995 Brain Res 688:56 (PMID 8542322): naloxone reduces LPP-DG
  LTP; the block is lost under bicuculline ("naloxone no longer blocked LTP").
- Hanse and Gustafsson 1992, Eur J Neurosci 4:1191 (PMID 12106423), guinea-pig slices with GABA-A block: LPP and
  MPP LTP "showed associative properties, and was blocked by NMDA receptor antagonists"; naloxone "had no effect".
- Gonzalez, Morales, Villarreal and Derrick 2014, J Neurophysiol 111:1259 (PMID 24335215), in vivo: 1 Hz LFS (900
  pulses) gave slow-onset LTP; CPP "selectively blocked MPP-DG but not LPP-DG slow onset LTP".
- Reading: "LPP LTP is NMDA-independent" is printed for LPP-CA3 in vivo (Do 2002; Kosub 2005) and for LPP-DG
  slow-onset LTP in vivo (Gonzalez 2014). It is not general: LPP-DG LTP in slices is NMDA dependent (Bramham and
  Sarvey 1996; Hanse and Gustafsson 1992), and the opioid requirement depends on intact GABA-A inhibition.

## Q2. Spike-timing (pair) STDP at LEC / LPP synapses

**LPP or LEC to CA3 pyramidal cells: NOT FOUND.** Searches (PubMed E-utilities, 2026-11-02): "lateral perforant path
AND spike timing dependent plasticity" (3 hits: Jedlicka 2015 model, Abraham 2007, Lin 2006; none on CA3);
"(spike timing OR STDP) AND opioid AND (hippocamp* OR dentate)" (2 hits, neither a plasticity study);
"temporoammonic CA3 spike timing" (0 hits); "lateral entorhinal AND CA3 AND plateau potential" (0 hits); plus the
set-1 searches in the earlier audit, section 1.4 (Europe PMC "perforant path" AND CA3 AND spike timing, 2 hits, not
plasticity; broader query 188 hits, top 25 checked). No study varies pre/post spike order at LPP-CA3.

**LPP to dentate granule cells (nearest LPP target), slices only:**
- Lin YW et al. 2006, Eur J Neurosci 23:2362. DOI 10.1111/j.1460-9568.2006.04730.x, PMID 16706844.
  VERIFIED-ABSTRACT. Field recording with antidromic somatic spikes, rat slices. Pre-before-post: "LTP of LPP synapses
  was induced by paired stimulation with fEPSP preceding afSS"; reversed order "resulted in long-term depression";
  both "blocked by" AP5 (NMDA dependent). At already potentiated or depressed synapses the pairings gave
  de-depression / de-potentiation that were NMDA independent and group I mGluR dependent. Window shape, intervals,
  pairing number, magnitudes, Ca, age, temperature: NOT FOUND (abstract only; full text not retrieved).
- Martinez-Gallego, Coatl-Cuaya and Rodriguez-Moreno 2024, eLife 13:RP98031. PMC11563576. VERIFIED (full text).
  Mice P13 to 21, ACSF "2 CaCl2" (2 mM), 0.2 Hz. Only post-before-pre tested: "a single postsynaptic spike followed
  18ms later by presynaptic stimulation 100 times". Result: "robust t-LTD at both LPP-GC (63 +/- 5 %, n=14" and MPP-GC
  (59 +/- 5%, n = 14); unpaired pathways 103 +/- 4% and 105 +/- 7%. LPP-GC t-LTD is NMDA independent (D-AP5
  66 +/- 4%, n = 8 vs controls 60 +/- 6%), mGluR5, calcineurin, eCB/CB1R and astrocyte dependent, and presynaptic
  (failures "from 43 +/- 7% at baseline to 76 +/- 6%"). Pre-before-post (t-LTP) at LPP-GC: not tested in this paper
  (NOT FOUND). The authors: "the exact role of STDP in the perforant cortex or in the hippocampus is not known".
  DERIVED per pairing (crude linear): (100 - 63)% / 100 pairings = 0.37% depression per pairing, juvenile, 2 mM Ca.
- Abraham, Logan, Wolff and Benuskova 2007, J Neurophysiol 98:1048 (PMID 17537906), in vivo, VERIFIED-ABSTRACT:
  "heterosynaptic" LTD of LPP-DG after MPP HFS needs LPP presynaptic activity ("actually a form of homosynaptic
  LTD"). Not a pairing experiment.

**Timing dependence of opioid-dependent LTP: NOT FOUND** for LPP (CA3 or DG). The only timing-like data on an
opioid-dependent CA3 synapse are condition-based, not spike-pair based: mossy fibre LTP needs bursts of 25 to 30
pulses at 100 Hz (Derrick and Martinez 1994 J Neurosci), and single mossy fibre pulses become effective only with
commissural trains in the presence of a mu agonist (Derrick and Martinez 1994 PNAS). Breindl 1994 adds that LPP-CA3
LTP develops slowly, unlike MPP-CA3.

## Q3. What rule the LEC / LPP input to CA3 shows in vivo during learning

No study measured the change of LEC-CA3 synaptic weights during behaviour (NOT FOUND). What exists:
- Lu L et al. 2013, Nat Neurosci 16:1085 (PMID 23852116), VERIFIED-ABSTRACT: "rate variations in rat CA3 place cells
  depended on inputs from the lateral entorhinal cortex"; rate remapping "was impaired by lesions" of LEC. Lesion
  study, no plasticity rule.
- Robert V et al. 2025, Science 390:eadn0623 (PMID 41166439, PMC13288730), VERIFIED (full text, author manuscript):
  "LECGLU drives excitation in CA3 but also substantial feedforward inhibition that prevents somatic and dendritic
  spikes" (abstract); LEC glutamatergic and GABAergic inputs "control the formation and maintenance of CA3 place cells
  across contexts and over time". The learning rule in their model sits on CA3 recurrents only: "The recurrent
  weights are plastic following a standard Hebbian learning rule" (Methods). They name LEC-shaped CA3 plasticity as
  future work. So LEC acts here through excitation, feedforward inhibition and disinhibition, not through a measured
  LEC-CA3 weight rule.
- O'Neil K et al. 2026, bioRxiv 2026.02.20.707083 (PMID 41756861, PMC12934928), preprint, VERIFIED (full text): MEC
  and LEC inputs "converge on virtually every CA3 pyramidal neuron"; LEC short-term dynamics: "facilitating LEC-evoked
  responses undergo synaptic depression" at higher frequency (LEC facilitates at 10 Hz, depresses at 20 and 40 Hz;
  MEC keeps facilitating). Short-term plasticity only. Consistent with LPP-DG low-pass filtering (Quintanilla 2022,
  J Physiol 600:3865, PMID 35852108, VERIFIED-ABSTRACT: "Gamma (50 Hz) activation resulted in" facilitation then
  "progressively greater depression").
- Li Y, Briguglio JJ, Romani S, Magee JC 2024, Cell 187:6804 (PMID 39454575), VERIFIED-ABSTRACT; preprint
  bioRxiv 10.1101/2023.05.30.542781, VERIFIED (full text, bioRxiv HTML): CA3 place fields come from "a symmetric form
  of behavioral timescale synaptic plasticity (BTSP) at recurrent synapses" and EC input "was required to update
  place cell activity". The preprint (Discussion): "The role of EC-CA3 synaptic weight adjustments in this process
  remains an open question." The EC subdivision inhibited is not named as LEC in the text I read (NOT FOUND).
- Deshmukh and Knierim 2011, Front Behav Neurosci 5:69 (PMID 22065409, PMC3203372), VERIFIED-ABSTRACT: "LEC cells
  fired selectively at locations relative to the objects". Deshmukh and Knierim 2013, Hippocampus 23:253 (PMID
  23447419, PMC3869706), VERIFIED-ABSTRACT: after objects were removed or moved, "a small number of neurons in CA1
  and CA3 increased firing" where objects had been. Of 26 CA1 cells with new fields, 8 were landmark-vector shifts
  (CA1, not CA3). These are coding results; no synaptic rule and no plateau data.
- Hunsaker, Mooy, Swift and Kesner 2007, Behav Neurosci 121:742 (PMID 17663599), VERIFIED-ABSTRACT: in dorsal CA3,
  "Either APV or naloxone infusions" disrupted both spatial and novel-object detection. Behavioural pharmacology,
  consistent with an opioid-gated LPP role in object novelty; it does not isolate LPP-CA3 synapses.
- Plateau / BTSP evidence specific to LEC inputs onto CA3: NOT FOUND. The nearest is Li 2023/2024 (BTSP at CA3
  recurrents, EC as the updating input, EC-CA3 weight changes open). In CA1, LEC/EC input drives plateaus
  (Bittner 2015, PMID 26167906, title only here: VERIFIED-RECORD), which is a different target.

## Q4. Anything that argues FOR keeping a Hebbian pair STDP rule on this input

- Lin 2006 (VERIFIED-ABSTRACT): sign-correct, NMDA-dependent pair STDP at LPP to dentate granule cells in slices
  (pre-before-post LTP, reverse LTD). This is the strongest point for a pair rule on an LPP synapse. Limits: dentate,
  not CA3; field and antidromic stimulation; window, magnitudes and Ca not available to me.
- Martinez-Gallego 2024 (VERIFIED): LPP-GC post-before-pre t-LTD, 63 +/- 5%, n = 14, at 2 mM Ca in juveniles. It
  supports an LTD branch at LPP-DG; it is NMDA independent, presynaptic and astrocyte dependent, so it is not the
  postsynaptic NMDA mechanism a classic pair rule assumes. No t-LTP branch was tested.
- Jedlicka, Benuskova and Abraham 2015, PLoS Comput Biol 11:e1004588 (PMID 26544038, PMC4636250),
  VERIFIED-ABSTRACT: a model, "voltage-based spike-timing-dependent plasticity (STDP) rule combined with" fast BCM
  metaplasticity reproduces in vivo DG LTP and concurrent LPP LTD. Modelling support for a voltage-based, not pair,
  rule at PP-DG.
- Associativity is real at LPP-CA3 in vivo (Martinez 2002, 2011): weak LPP trains potentiate when paired with strong
  MPP or C/A trains. That is Hebbian in the coincidence sense, but at the scale of simultaneous 400 Hz trains (500
  pulses), not millisecond pre/post order.
- Nothing found shows pair STDP at LPP-CA3, an LTP window at LPP-CA3, or a timing dependence of opioid-dependent LTP.

## Synthesis

(a) Is pair STDP supported at LPP / LEC to CA3? No. No pair (or any spike-timing) protocol has been tested at
LPP-CA3 or LEC-CA3, in vitro or in vivo (NOT FOUND; searches above and in the 2026-11-01 audit). The owner's basis
holds: this input is in the same position as set 1 in D37. The only LPP pair-STDP data are at LPP to dentate granule
cells in slices: pre-before-post LTP and reverse LTD, NMDA dependent (Lin 2006, abstract), and an NMDA-independent,
presynaptic, astrocyte-dependent post-before-pre t-LTD of 63 +/- 5% (n = 14, juvenile, 2 mM Ca; Martinez-Gallego
2024, full text). Neither gives a CA3 window.

(b) What the printed LTP at this input depends on, and how big it is (all in vivo, anaesthetised rats, fEPSP slope):
- NMDA: LPP-CA3 LTP is not blocked by CPP, local or systemic (Do 2002, abstract; Kosub 2005, abstract, 10 mg/kg);
  MPP-CA3 LTP is (Do 2002). The CPP-insensitivity is specific to LPP-CA3 in vivo (and LPP-DG slow-onset LTP in vivo,
  Gonzalez 2014); LPP-DG LTP in slices is NMDA dependent (Bramham and Sarvey 1996; Hanse and Gustafsson 1992).
- Opioid: LPP-CA3 LTP induction is blocked by naloxone (10 nmol, Breindl 1994) and by the mu antagonist CTOP, not by
  the delta antagonist naltrindole (Do 2002); induction only, not maintenance (Breindl 1994). At LPP-DG the opioid
  gate works through GABA-A inhibition (block lost under picrotoxin or bicuculline).
- Frequency and pulse number: every printed induction is high-frequency trains (Do 2002 "tetanization"; Martinez
  2011: 5 theta-burst trains of five 50 ms 400 Hz bursts, DERIVED 500 pulses). Opioid release at the analogous mossy
  fibre synapse needs sustained high-frequency drive (25 to 30 pulses at 100 Hz minimum, Derrick and Martinez 1994).
- Cooperativity: the same 500-pulse protocol at 25% intensity gave no LPP-CA3 LTP (87 to 114%, all p > 0.05).
- Associativity: weak LPP plus strong MPP gives 127 +/- 6% (vehicle), opioid independent (naloxone 151 +/- 14%, CTOP
  159 +/- 27%) but NMDA dependent (CPP 101.0 +/- 3%, n = 5) (Martinez 2011).
- Time course: slow to develop at LPP-CA3, immediate at MPP-CA3 (Breindl 1994).
- Magnitude: homosynaptic LPP-CA3 LTP 124 +/- 3% (n = 6), 146 +/- 17% (n = 5), 137 +/- 10% (n = 5), 144.9 +/- 12%
  (n = 4) at 26 to 30 min; DERIVED n-weighted mean 136.9% (n = 20). MPP-CA3: DERIVED mean 134.7% (n = 22).
- Heterosynaptic: LPP HFS gives an NMDA-dependent LTD of MPP-CA3 responses (Kosub 2005).
- Short-term: LEC-CA3 facilitates at 10 Hz and depresses at 20 to 40 Hz (O'Neil 2026 preprint); LEC glutamatergic
  input recruits strong feedforward inhibition that "prevents somatic and dendritic spikes" (Robert 2025).

(c) What that implies a set-2 rule should not be, and the gaps.
- It should not be presented as a measured property of this synapse if it is a millisecond pair rule (symmetric or
  asymmetric Hebbian STDP): no such window exists in the LPP-CA3 literature. The printed LTP is a high-frequency,
  high-intensity, opioid-gated (mu), NMDA-independent, slowly developing change. A pair rule that fires on single
  pre/post coincidences at low rates assumes the opposite on several counts: per-pair change rather than a
  pulse-number / intensity threshold, and NMDA-like coincidence rather than opioid release.
- It should not be a symmetric pair rule either: the only symmetric timing rule found in CA3 is BTSP at recurrent
  CA3-CA3 synapses on a seconds scale (Li 2024), and its authors leave EC-CA3 weight changes as "an open question".
- What is left that is Hebbian in a broad sense: associativity with a strongly driven convergent input (MPP or C/A),
  at the scale of coincident high-frequency trains, NMDA dependent in that case (Martinez 2011).
- Gaps (NOT FOUND): (1) any pair or timing protocol at LPP-CA3 or LEC-CA3; (2) Do 2002 protocol, magnitudes and n
  (full text behind a bot check; Martinez 2011 is the stand-in from the same lab); (3) LPP-CA3 LTP in awake animals
  or during learning; (4) LPP-CA3 LTD rules (only heterosynaptic MPP LTD after LPP HFS is printed); (5) plateau or
  BTSP evidence at LEC-CA3 synapses; (6) human or primate data; (7) the Lin 2006 window and magnitudes (abstract
  only); (8) whether the in vivo NMDA independence holds under the in vitro conditions that make LPP-DG LTP NMDA
  dependent. A further source caveat: Do 2002 and Martinez 2011 come from one lab, one anaesthetic (pentobarbital),
  and field recordings in which MPP and LPP terminals lie close together in SLM.

## Provenance

- PubMed esearch / efetch (abstract text) 2026-11-02: PMIDs 11826036, 12020879, 8275323, 8632800, 7937943, 7913121,
  1359112, 1660336, 21571085, 15631891, 26544038, 17537906, 16706844, 8987837, 8542322, 7751946, 1667745, 1671096,
  3395853, 12106423, 24335215, 39454575, 41166439, 37986793, 41756861, 23852116, 22065409, 23447419, 17663599,
  35852108, plus esummary for about 60 candidate titles.
- PMC efetch full text (JATS): PMC3148423 (Martinez 2011), PMC11563576 (Martinez-Gallego 2024), PMC13288730 (Robert
  2025), PMC12934928 (O'Neil 2026). PMC10659280 (Robert 2023 preprint) returned metadata only (no body).
- bioRxiv API details and HTML full text: 10.1101/2023.05.30.542781 (Li et al. preprint, v1). Europe PMC fullTextXML
  for PPR667957 returned HTTP 500.
- Do 2002: journals.physiology.org returned HTTP 403 with a bot check (not bypassed); Semantic Scholar
  openAccessPdf "CLOSED"; OpenAlex is_oa false. Breindl 1994: OpenAlex is_oa false.
