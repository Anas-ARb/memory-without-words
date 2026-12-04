# New papers: fact extraction (2026-11-04)

Agent read of four local text extracts in facts/papers/text/ (no web, no downloads, no GitHub code). Where the
Kim and Kim tables came out scrambled in the .txt, the PDF in D:/Papers/Brain/papers/ was re-extracted with pypdf and
pdftotext -layout; table values below are from the pypdf extraction, which kept rows intact.

Tags: VERIFIED = read in the text (location given). DERIVED = my arithmetic, inputs shown. NOT FOUND = not in the text.

Existing facts.csv rows checked first (grep on DOIs, author names): none for Kim and Kim 2025, Knierim and Neunuebel
2016 or Vardalakis 2023. Related existing rows cited, not duplicated: F0382 (Lee Rao Knierim 2004 Neuron), F0383
(Lee et al. 2004 Nature, CA3 more coherent than CA1, ABSTRACT-ONLY), F1283 and F1284 (Lee Wang Deshmukh Knierim 2015,
transverse CA3), F0797 (O'Reilly 2014 secondary description of Brun), F0789 to F0796 (Brun 2002), F0351 and F0570
(Mishra 2016 symmetric STDP, the rule Kim and Kim adopt).

---

## 1. Citations and INDEX.md rows

**Kim and Kim 2025** (title page, p. 1): Kim G, Kim P (2025) Selective inhibition in CA3: A mechanism for stable
pattern completion through heterosynaptic plasticity. PLoS Comput Biol 21(7): e1013267.
https://doi.org/10.1371/journal.pcbi.1013267. Received November 1, 2024; accepted June 24, 2025; published July 7,
2025. Editor Daniel Bush. PMID: not printed in the paper. Licence (p. 1): "This is an open access article distributed
under the terms of the Creative Commons Attribution License, which permits unrestricted use, distribution, and
reproduction in any medium, provided the original author and source are credited" = CC BY. Code on GitHub
(kgt1220/Hippocampus_SNN) and data on Zenodo (doi 10.5281/zenodo.14016721) are named in the data statement; the code
licence was not checked (not asked, and GitHub not opened).

**Knierim and Neunuebel 2016** (p. 38 header): Knierim JJ, Neunuebel JP. Tracking the flow of hippocampal
computation: Pattern separation, pattern completion, and attractor dynamics. Neurobiology of Learning and Memory 129
(2016) 38-49. http://dx.doi.org/10.1016/j.nlm.2015.10.008. Received 7 June 2015, revised 4 October 2015, accepted 21
October 2015, online 26 October 2015. PMID not printed in the review; PMID 26514299 is printed for it in Kim and Kim
2025 ref 14 (secondary). Licence: "(c) 2015 Elsevier Inc. All rights reserved." (not open licence).

**O'Reilly et al. 2014** (citation box, last page): O'Reilly KC, Alarcon JM and Ferbinteanu J (2014) Relative
contributions of CA3 and medial entorhinal cortex to memory in rats. Front. Behav. Neurosci. 8:292. doi:
10.3389/fnbeh.2014.00292. Received 28 May 2014; accepted 10 August 2014; published online 28 August 2014. PMID not
printed (existing row F0797 gives PMC4148030). Licence: "open-access article distributed under the terms of the
Creative Commons Attribution License (CC BY)".

**Vardalakis et al. 2023** (figures file, p. 1): Vardalakis N et al. A dynamical computational model of theta
generation in hippocampal circuits to study theta-gamma oscillations during neurostimulation. eLife 2023;12:RP87356.
DOI https://doi.org/10.7554/eLife.87356. The extract is "Figures and figure supplements" only: full author list,
PMID and licence are NOT FOUND in it.

Rows for facts/papers/INDEX.md (owner papers table):

| Kim_Kim_2025_PLoSCB_selective_inhibition_CA3.pdf | Kim G, Kim P 2025. Selective inhibition in CA3: A mechanism for stable pattern completion through heterosynaptic plasticity. PLoS Comput Biol 21(7):e1013267 | 10.1371/journal.pcbi.1013267 (PMID not printed) | CC BY (Creative Commons Attribution License, p. 1) | yes (Kim_Kim_2025_PLoSCB_selective_inhibition_CA3.txt); read 2026-11-04 |
| Knierim_Neunuebel_2016_review.pdf | Knierim JJ, Neunuebel JP 2016. Tracking the flow of hippocampal computation: pattern separation, pattern completion, and attractor dynamics. Neurobiol Learn Mem 129:38-49 | 10.1016/j.nlm.2015.10.008 (PMID 26514299 as printed in Kim and Kim ref 14) | (c) 2015 Elsevier Inc. All rights reserved | yes (Knierim_Neunuebel_2016_review.txt); read 2026-11-04 |
| OReilly_2014_CA3_MEC_lesions.pdf | O'Reilly KC, Alarcon JM, Ferbinteanu J 2014. Relative contributions of CA3 and medial entorhinal cortex to memory in rats. Front Behav Neurosci 8:292 | 10.3389/fnbeh.2014.00292 (PMC4148030 per F0797) | CC BY | yes (OReilly_2014_CA3_MEC_lesions.txt); read 2026-11-04 |
| Vardalakis_2023_eLife_theta_model_figures.pdf | Vardalakis N et al. 2023. A dynamical computational model of theta generation in hippocampal circuits to study theta-gamma oscillations during neurostimulation. eLife 12:RP87356 (figures and supplements file only) | 10.7554/eLife.87356 | not printed in the figures file | yes (Vardalakis_2023_eLife_theta_model_figures.txt, legends only); read 2026-11-04 |

---

## 2. Kim and Kim 2025, full detail

### 2.1 Network sizes (Table 1, p. 24; VERIFIED)

| Layer | N |
|---|---|
| Superficial EC | 16 |
| Deep EC | 16 |
| Hilus exc / inh | 100 / 16 |
| GCL exc / inh | 800 / 400 |
| CA3 exc / inh | 2400 / 120 |
| CA1 (exc only) | 200 |

- CA3 E:I = 2400/120 = 20:1; I share = 120/2520 = 4.8% (DERIVED).
- Input space: 16 EC neurons, "2^16 unique spatial input patterns" (Materials and methods, p. 23) = 65,536 (DERIVED).
- Engram size: "every CA3 engram contains about ten excitatory neurons, irrespective of how many EC neurons were
  active" (Results, Fig 5D text, p. 9; VERIFIED). Share = 10/2400 = 0.42% of CA3 E cells (DERIVED).
- DG code: "16 excitatory GCL neurons encoding the 10 inputs (out of 800)" (Fig 4A legend; VERIFIED), i.e. about 1.6
  GCs per input, 0.2% of GCL (DERIVED, 1.6/800).
- Selectivity of cells: after 500 inputs, "85 % of excitatory neurons encode only one or two items", inhibitory
  neurons span a wider range (Fig 2B text, p. 5; VERIFIED).

### 2.2 Neuron model (Eq 1 and 2, Table 3, p. 25; VERIFIED)

Izhikevich model: C dv/dt = k(v - vr)(v - vt) - u - Isyn; du/dt = a{b(v - vr) - u}; reset v = c, u = u + d.

| Type | C | k | Vrest | Vth | Vpeak | a | b (printed "d") | c | d |
|---|---|---|---|---|---|---|---|---|---|
| Exc | 80 | 3 | -60 | -50 | 50 | 0.01 | 5 | -60 | 10 |
| Inh | 20 | 1 | -55 | -40 | 25 | 0.15 | 8 | -55 | 200 |

Notes: Table 3's header prints "a d c d"; the second "d" sits where b belongs (text lists a, b, c, d, k). Units for
C, k and the voltage columns are NOT printed (Izhikevich convention would be pF, nS/mV, mV; not stated). Eq 2 as
printed says reset "if v >= 30 mV", while Table 3 gives Vpeak 50 (exc) and 25 (inh): inconsistent as printed. Exc is
described as regular spiking, inh as fast spiking.

### 2.3 Synapse model (Eq 3 and 4, Table 1, p. 25 and 26; VERIFIED)

- Conductance based, four receptors: Isyn = gAMPA(v - 0) + gNMDA B(v)(v - 0) + gGABAA(v + 70) + gGABAB(v + 90),
  with NMDA Mg block B(v) = [(v + 80)/60]^2 / (1 + [(v + 80)/60]^2). Reversals 0, -70, -90 mV.
- Each conductance decays exponentially with its own tau and jumps by q_ij x w_ij at each presynaptic spike (Dirac
  delta).
- Time constants, CA3 exc and CA3 inh (Table 1): tau_AMPA 5, tau_NMDA 30, tau_GABAA 8, tau_GABAB 30. Units not printed
  in Table 1 (ms implied). CA1: AMPA 5, NMDA 30. DG and EC: AMPA 5 only (GABAA 15 in hilus exc and GCL exc).
- NMDA YES: NMDA:AMPA ratio 5:5; GABAA:GABAB 9:1 for all CA3 neurons (p. 25).
- Peak conductance q: nonplastic connections q = 3 nS; plastic connections start at q = 0 nS, except CA3 E-to-I which
  starts at q = 0.5 nS "to establish global inhibition as the default state" (p. 26). Plastic range [0, qmax], qmax = 3
  nS. Weights w are fixed; only q learns. "Learned weight" = q x w (p. 9).
- Current caps WBe / WBi (Table 1): CA3 exc "4, 0.75, 20" / 10; CA3 inh 5 / 10; CA1 4 / -; GCL inh 7 / 7; others 5 /
  10 or 5 / -. For CA3 exc the excitatory cap is split by origin "superficial EC, DG, or CA3" (p. 26); which of the
  three numbers goes with which origin is NOT FOUND (text order would give EC 4, DG 0.75, CA3 20; this mapping is an
  inference, not printed). Units NOT printed.

### 2.4 Connections (Table 2, p. 24; VERIFIED; phase E = encoding, R = retrieval, A = all; O = learns)

| Connection | p_conn | w | delay td (ms) | phase | learns |
|---|---|---|---|---|---|
| sEC to CA3 exc (direct PP) | 0.25 | 1 | - | R | yes |
| GCL exc to CA3 exc (mossy) | 0.0125 | 2 | 3 | E | no |
| GCL exc to CA3 inh (mossy) | 0.025 | 2 | - | E | no |
| CA3 exc to CA3 exc (Rc) | 0.25 | 1 | 5 | R | yes |
| CA3 exc to CA3 inh | 0.25 | 1 | - | R | yes |
| CA3 inh to CA3 exc | 0.25 | 2 | - | A | no |
| CA3 inh to CA3 inh | 0.167 | 0.5 | - | A | no |
| CA3 exc to CA1 (Sc) | 0.5 | 0.15 | - | R | yes |
| CA1 to deep EC | 0.125 | 2 | 15 | R | no |
| Noise to CA3 exc | - | 0.5 | - | R | no |

DERIVED effective peak conductances (q x w) and in-degrees (p x presynaptic N):
- E to E: 0 nS at start, up to 1 x 3 = 3 nS after learning; in-degree 0.25 x 2400 = 600. Inside a 10-cell engram:
  0.25 x 9 = 2.25 expected recurrent partners per member.
- E to I: 1 x 0.5 = 0.5 nS at start, up to 3 nS; in-degree 0.25 x 2400 = 600 E inputs per interneuron.
- I to E: 2 x 3 = 6 nS (nonplastic, q 3 nS); in-degree 0.25 x 120 = 30 interneurons per pyramidal cell.
- I to I: 0.5 x 3 = 1.5 nS; in-degree 0.167 x 120 = 20.
- Mossy to E: 2 x 3 = 6 nS; in-degree 0.0125 x 800 = 10 GCs. Mossy to I: 6 nS; 0.025 x 800 = 20 GCs.
- Direct PP to E: 0 to 3 nS learned; in-degree 0.25 x 16 = 4 EC cells.
- Noise: 0.5 x 3 = 1.5 nS if noise uses the nonplastic q of 3 nS (assumption; not stated for noise).

Note: the "mV" form of the weights is NOT FOUND; weights are in nS conductance increments (current-based mV values are
not given).

### 2.5 Plasticity rule (Eq 5, p. 26; VERIFIED)

Symmetric STDP on the peak conductance:
q = q + F(dt), dt = t_post - t_pre; F = A+ exp(-dt/tau+) applied at t_post if t_pre < t_post; F = A- exp(dt/tau-)
applied at t_pre if t_post < t_pre. A+ = A- = 0.2 nS; tau+ = tau- = 62.5 ms; q clipped to [0, 3 nS]. Potentiation
only ("Because our STDP rule implements potentiation only, the network cannot self-normalize"). Plastic sites: direct
PP, CA3 E-to-E, CA3 E-to-I, Sc (Table 2). The rule is based on CA3 pair data (refs 55 Mishra 2016 and 57 Ecker 2022).

DERIVED: a coincident pair adds 0.2 nS, so 3 / 0.2 = 15 coincident pairings saturate a synapse from 0. A pair at 20 ms
adds 0.2 x exp(-20/62.5) = 0.2 x 0.726 = 0.145 nS. One 120 ms encoding phase at 50 Hz EC drive gives 0.12 x 50 = 6
EC spikes per active EC cell.

Why it is called heterosynaptic (p. 3, 4, 26): during encoding the PP, Rc and Sc are silenced (no transmission;
CA3 inhibitory connections stay on), but their synapses still update from the spike timing of pre and post cells,
which are both driven by DG (and EC). In the authors' words, "the presynaptic stimulus no longer directly influences
postsynaptic firing" (p. 26). So the E-to-I update is the same STDP kernel, applied while
the E-to-I pathway is not transmitting.

### 2.6 How inhibition becomes engram-selective (p. 5, 6, 19; VERIFIED, with one inference marked)

1. During encoding, mossy fibres drive both CA3 E and CA3 I cells; the I cells "suppress most of the excitatory
   neurons" (feedforward inhibition).
2. The E cells that survive form the engram and, by STDP, potentiate E-to-I synapses onto the concurrently active I
   cells (and E-to-E among themselves, PP from active EC, Sc to active CA1).
3. "The proposed learning mechanism ensures that inhibitory neurons never suppress the excitatory neurons within their
   own engram" because "only excitatory neurons, not suppressed by inhibitory neurons, survive to form neural
   assemblies" (p. 5 and 19). Inference (not printed as such): I-to-E weights are fixed and random (p 0.25), so the
   survivors are the E cells that the co-active I cells do not reach strongly; the new E-to-I links therefore point at
   interneurons that project to other cells, not back onto the engram.
4. At retrieval, strengthened E-to-I synapses make those interneurons "fire earlier", silencing other assemblies;
   because every E-to-I synapse starts at 0.5 nS, ordinary global inhibition still appears once recurrent excitation
   is strong (p. 7). Selective inhibition weakens as engram overlap rises (Fig 2D, 25 bins of 4%).
5. The control ("global inhibition only") disables the E-to-I plasticity, so all E-to-I synapses stay at 0.5 nS (p.
   13).

### 2.7 Encoding versus retrieval gating (p. 3, 4, Table 2; VERIFIED)

- Two alternating phases, 120 ms each, "tied to the theta cycle"; binary on/off gating; not synchronised to a
  generated oscillation for most tasks.
- Encoding (E): sEC to DG and deep EC; DG drives CA3 (mossy). Silenced: direct PP to CA3, Rc (except inhibitory
  connections), Sc, CA1 to deep EC.
- Retrieval (R): sEC sends the cue directly to CA3 via PP; Rc E-to-E and E-to-I, Sc, CA1 to deep EC on; mossy off;
  noise on. CA3 I-to-E and I-to-I are on in all phases (A).
- The switch is the phase label alone (a model abstraction the authors say "exaggerates the phase bias seen in vivo").
- DERIVED: one theta cycle = 2 x 120 = 240 ms (consistent with "30 theta cycles (7.2 s)": 7.2 / 30 = 0.24 s), i.e.
  1 / 0.24 = 4.2 Hz.

### 2.8 Cue and drive (p. 4, 13, 23; VERIFIED)

- Each active sEC neuron fires a sustained 50 Hz spike train (p. 23-24, called a modelling simplification).
- Background noise: Poisson 3.5 Hz to CA3 exc (p. 4), weight 0.5, retrieval phase (Table 2).
- Cue-bias task (Fig 8A to D): cue C0 shares exactly k active sEC neurons with each of two engrams M1 and M2; bias
  level b (0 <= b <= k) replaces b shared neurons with b neurons unique to M1; cue size fixed at k. 15 memory pairs,
  equal size, non-overlapping CA3 engrams; 5 bias levels; 50 retrieval trials per pair and level, with and without
  selective inhibition. The value of k is NOT FOUND in the text. The cue is delivered through the direct PP during a
  120 ms retrieval phase (duration inferred from the phase length; a per-trial duration for Fig 8 is not separately
  printed).
- Fig 6 example: a cue overlapping 50% with engrams E and G, presented repeatedly (10 trials shown).
- Fig 7: partial cues of varying percentage of a learned input; 5 random cues x 20 repeats per percentage; individual
  success values NOT FOUND in the text (figure only).
- Fig 11 and 12: inputs presented for 7.2 s (30 phases).

### 2.9 Recall measure and results (VERIFIED unless marked)

- Success: one assembly dominates and deep EC gives output; failure: "no assembly achieved dominance, leading to
  interference and no deep EC output" (p. 9). In successful trials the winner fired 80 to 120 Hz over a 30 ms window,
  competitors below 10 Hz (p. 11). For pattern overlap analysis, a CA3 neuron counts as active only above 25 Hz during
  retrieval (p. 27).
- Fig 8D: "Performance is measured as the mean retrieval success rate over 15 bias samples x 50 repeats each." Whether
  "success" here means retrieving M1 or retrieving either memory is not stated; at b = 0 there is no correct target, so
  it most likely means any single engram wins (inference).
- Fig 6: cue 50% similar to E and G reactivated E or G in 80% of trials (p. 9).
- Equal-cue result (Fig 8D, p. 13): global inhibition alone "accuracy falls to about 60%" (replicating Deco and Rolls
  2006); with selective inhibition "accuracy instead remains near 90% across all bias levels". DERIVED: +30 percentage
  points, 90/60 = 1.5 times.
- Overlap (Fig 8H, 60 pairs, overlap 0 to 0.3, 50 trials per condition): selective near 70% up to overlap 0.1 vs about
  30% without; both drop beyond 0.1; at 0.3 selective about 35%, global "substantially lower" (number NOT FOUND).
- Number of competitors (Fig 9D, 75 sets, 2 to 6 engrams): selective 80% (2) to 60% (6); global about 60% up to 3,
  then 30% at 6.
- Engram size difference (Fig 10D, E; 75 pairs): selective 80%, global about 60%; larger engram's share of successful
  recalls about 0.3 (global) vs about 0.2 (selective).
- Direct PP silenced: retrieval success "drastically reduced" at all cue percentages (Fig 7C; numbers NOT FOUND).
- Graded cue (Fig 12, 100 cues): probability of retrieving A rises linearly with cue similarity to A; no abrupt
  winner-take-all switch.
- DG separation: more than 85% of input pairs fully separated (Fig 4C, p. 9); mean output discrimination rises
  sharply toward 1.0 once input discrimination exceeds 0.1 (Fig 4B).

### 2.10 Printed inconsistencies to keep in mind

- Eq 6 overlap is printed O_ij = n_ij / (n_i + n_j), yet the text says O_ij = 1 for identical ensembles; as printed the
  maximum is 0.5. A factor of 2 is probably missing (2 n_ij / (n_i + n_j) would give 1). Not resolvable from the text.
- Eq 2 reset at 30 mV vs Table 3 Vpeak 50 / 25.
- Table 3 header "a d c d" (b column misprinted).
- Authors state the high retrieval rates (80 to 120 Hz) are a model outcome; in vivo CA3 pyramidal rates are 0.3 to 5
  Hz with brief 200 Hz bursts (p. 12, citing Schoenfeld 2021).

---

## 3. Knierim and Neunuebel 2016 (review)

What it reviews (VERIFIED, section and page):
- Double rotation (local-global cue mismatch) task, section 3, p. 40-41: circular track in 4 textured quadrants
  (local cues), 6 salient global cues on a black curtain; rats ran clockwise; over 4 days standard sessions alternated
  with mismatch sessions; local cues rotated CCW and global cues CW by equal amounts; net mismatch 45, 90, 135 or 180
  degrees (Fig 3 shows 3 standard plus 2 mismatch sessions).
- Head direction cells (thalamus) follow global cues; simultaneously recorded HD cells (2 to 7) all rotated by the same
  amount (p. 41, Fig 4, from Yoganarasimha et al. 2006).
- MEC follows global cues and degrades gracefully with angle (Fig 6A; Neunuebel et al. 2013). LEC: weak correlations
  in all comparisons, but peak correlations controlled by local cues (Fig 6B).
- DG (Neunuebel and Knierim 2014): 45 degree mismatch still well correlated (less than standard-standard); above 90
  degrees "highly decorrelated"; DG changed more than MEC; a minority of DG cells did not remap and followed local
  cues (p. 42-43, Fig 6C). Pattern separation.
- CA3 (Lee et al. 2004 Nature; Neunuebel and Knierim 2014): "relatively coherent representation" for all mismatch
  angles, slowly degrading with angle, controlled by local cues; a small number of CA3 cells follow global cues
  (p. 43-46, Fig 6D). Because CA3's local-cue information comes only from weakly correlated LEC and DG inputs, a large
  Dinput gives a smaller Doutput: evidence for pattern completion (p. 44).
- CA1 (Lee et al. 2004): split representation; some fields rotated with local cues and "a similar number" with global
  cues, some fields split, others remapped (p. 44). Explained by proximal CA1 taking distal CA3 (local) plus MEC
  (global) input.
- Transverse axis: proximal CA3 behaves like DG (separation), distal and intermediate CA3 show completion (Lee, Wang,
  Deshmukh, Knierim 2015 Neuron 87:1093; numbers already in F1283 and F1284). CA2 acts like distal CA3.
- Other labs: Leutgeb et al. 2004: CA3 maps of different rooms orthogonal while CA1 kept some similarity; Vazdarjanova
  and Guzowski 2004: small cue changes changed CA3 less than CA1, a new room changed CA3 more than CA1 (p. 44).
- Model framing: CA3 has a sigmoid Dinput-Doutput curve (Fig 2B), DG a fast-saturating one (Fig 2A), CA1 linear
  (Fig 2C); ring attractor illustration (Fig 8).

NUMBERS NOT FOUND in the review: CA3 vs CA1 population coherence values, correlation coefficients, cell counts, and any
numeric results of Lee et al. 2004 or Neunuebel and Knierim 2014. Fig 6 polar plots carry only radial axis ticks (0.2,
0.4, 0.6) in the extract. Those numbers have to come from the primary papers (Lee et al. 2004 Nature 430:456; Neunuebel
and Knierim 2014 Neuron 81:416-427, PMID 24462102 as printed in Kim and Kim ref 86). F0383 stays ABSTRACT-ONLY.

---

## 4. O'Reilly, Alarcon, Ferbinteanu 2014 (lesion test suite)

### 4.1 Design (Methods, p. 3-5; VERIFIED)

- Subjects: male Long-Evans rats, 300 to 350 g, 4 to 6 months, food restricted to 85-90% body weight.
- Task: plus maze (arms 61 cm x 6.3 cm, 91 cm high). Two concurrent tasks: spatial navigation (food at a fixed goal
  arm for up to 20 trials pre-surgery, 15 post, or until 9 of 10 correct; then switch; up to 4 blocks or 60 trials) and
  cue response (follow a visible cue moved pseudorandomly between goal arms). Start arms North or South, goal West or
  East, pseudorandom sequence of 60 trials. Error = entry with all four paws into the unrewarded arm.
- Pre-surgery criterion: 80% correct on 2 consecutive days in both tasks; then random assignment.
- Groups (Set 2): trained control TC (sham), CA3 lesion, MEC lesion. Set 1 (Ctr for physiology): cage controls n = 2,
  spatial-only n = 2, cue-only n = 2.
- Lesions: NMDA 6 mg/ml, 0.2 ul/min, 0.25 ul per site; CA3 7 sites per side (AP -2.8 to -5.6 mm, L 2.6 to 4.6 mm, V
  -3.7 to -6.7 mm), MEC 3 sites (AP -7.8 to -8.8, L 4.5, V -6.8 to -4.8) (Table 1, p. 5). Diazepam 10 mg/kg against
  seizures.
- Retest after about 1 week recovery: 2 days for n = 4 MEC rats (they reached pre-surgery criterion), 5 days for n = 5
  CA3, n = 2 MEC, n = 4 TC (p. 4, 8). Fig 5 legend: 2 days n = 4 TC, 5 CA3, 6 MEC; 5 days n = 4 TC, 5 CA3, 2 MEC.
- MEC: 8 lesioned, 2 excluded on histology, n = 6 kept (p. 7).
- Analysis: mixed models (SAS 9.2), Satterthwaite df; means in Fig 5 are least squares means; post-hoc power at 5%.

### 4.2 Behavioural results (Results, p. 8-10; VERIFIED)

Spatial task:
- Last day before vs first day after surgery: TC t(17.8) = -1.38, p = 0.184 (no change); CA3 t(24) = -3.58, p = 0.001;
  MEC t(19.9) = -2.63, p = 0.016 (both worse).
- Recovery: TC time effect F(4, 12.2) = 5.04, p = 0.013 (improved); MEC day 1 vs 2 t(19.9) = 2.44, p = 0.024, time
  F(4, 8.42) = 7.38, p = 0.007 (recovered); CA3 day 1 vs 2 t(24) = 0.47, p = 0.6399, time F(4, 15.8) = 1.09, p = 0.396
  (no recovery).
- Day 5: CA3 worse than TC t(46.9) = 4.37, p < 0.0001 and than MEC t(47.5) = 2.83, p < 0.007; MEC vs TC t(36.6) = 0.72,
  p = 0.47 (recovered to normal).
- Power: 99.4% (CA3 vs TC), 83.3% (MEC vs TC), 80.9% (MEC vs CA3 day 5); effect sizes 3.6, 2.45, 1.72 (Cohen d).
- Long blocks (did not reach 9/10 in 15 runs): CA3 more than TC on day 1 t(16.3) = 2.98, p = 0.008 and day 5 t(16.3) =
  2.44, p = 0.026; MEC intermediate, not different from TC or CA3.
- Chance 50% error; pre-surgery criterion 20% error (Fig 5 legend).
- Group mean error percentages per day: NOT FOUND in the text (Fig 5 plot only).

Cue-response task (treated as exploratory by the authors):
- No group fell below its own pre-lesion level: TC t(18.1) = 0.38, p = 0.708; CA3 t(23.1) = -1.30, p = 0.207; MEC t(19)
  = -1.17, p = 0.257.
- CA3 worse than TC on day 1 t(37.1) = 2.23, p = 0.031 and day 5 t(38.9) = 2.33, p = 0.025; MEC worse than TC only on
  day 3 t(37.1) = 2.63, p = 0.012; MEC better than CA3 on day 5 t(45.9) = 3.29, p = 0.002. Effect sizes 1.32 (CA3 vs TC),
  0.58 (MEC vs TC), 1.99 (between lesions, day 5).

### 4.3 Physiology (slices, p. 7, 11-12; VERIFIED)

- CA3 lesion abolished CA3-CA1 fEPSPs: proximal TC 15 vs CA3 7 slices, F(1, 21) = 35.62, p < 0.001; distal TC 15 vs
  CA3 8, F(1, 22) = 33.19, p < 0.001.
- CA3 lesion left EC-CA1 largely intact: proximal effect only at 40 V, F(1, 15) = 15.04, p < 0.05; distal F(1, 17) =
  3.07, p = 0.07.
- MEC lesion cut proximal EC-CA1: TC 9 vs MEC 10 slices, F(1, 18) = 35.51, p < 0.001; distal F(1, 18) = 7.23, p = 0.07
  (as printed).
- MEC lesion amplified proximal CA3-CA1: F(1, 22) = 16.40, p < 0.01, "two-fold increase" (Fig 6 legend); about 70% of
  MEC slices at fEPSP slopes -8 to -14 mV/ms vs TC mostly -2 to -6 mV/ms; CA1 pSpike amplitude F(1, 23) = 23.81, p <
  0.001; pSpike number F(1, 22) = 18.23, p < 0.01.
- Training alone (TC vs Ctr): proximal CA3-CA1 difference 0.02 at 40 V, p = 0.02; about 20% of TC slices higher; no
  EC-CA1 change.

### 4.4 Spared vs impaired (summary for the lesion suite)

| Lesion | Damage | Spared | Spatial navigation | Cue response | Circuit |
|---|---|---|---|---|---|
| CA3 (NMDA) | dorsal and parts of ventral CA3, bilateral; part of the DG infrapyramidal blade | CA1, subiculum; CA2 largely | impaired, permanent (no recovery over 5 days) | below TC on days 1 and 5, not below own baseline | CA3-CA1 abolished; EC-CA1 normal |
| MEC (NMDA) | mostly layers II/III, sometimes deep layers, sometimes parasubiculum | LEC, pre- and parasubiculum | impaired on day 1, recovered by day 5 (4 of 6 rats at criterion after 2 days) | below TC on day 3 only | proximal EC-CA1 reduced; distal EC-CA1 spared; CA3-CA1 doubled |

Authors' caveats: partial DG damage in CA3 rats (argued not to explain the result); MEC lesions also hit some layer II
DG input. Existing row F0797 records their inconsistent secondary description of Brun 2002.

---

## 5. Vardalakis et al. 2023 (figures and legends only)

Model structure (Fig 1 legend, VERIFIED): EC, DG, CA3, CA1, each one excitatory population (granule cells in DG,
pyramidal cells elsewhere) and one inhibitory population (basket cells), spatially segregated in a cylindrical slice
(legend prints "15-m m-thick"; spacing broken in the extract; panel B labels show "1 mm" and "15 mm"). Medial septum
theta drive = 250 Kuramoto oscillators feeding EC, with feedback from CA1. Connections drawn 1:n or n:n (Fig 1C).
Stimulation is an intracellular current into both E and I of the target area (CA1 in the figures). Pyramidal cells
carry ICAN and IM; interneurons are fast spiking (Fig 2 supp 2, Fig 4).

Numbers in legends (VERIFIED):
- Kuramoto: centre frequency f0 = 6 Hz; synchronisation ratio k/N = 25; N = 250 chosen (no gain past 250); order
  parameter rmax 0.97 at N 50 to 500 (Fig 1 supp 1). Fig 5 supp 5 uses k/N 5 and 35.
- E-I gamma test (Fig 2): NE = 1000, NI = 100, ramp 0 to 1 nA over 5 s; oscillations emerge, gamma about 50 Hz around
  2 s, settling at about 60 Hz by 4 s; decoupled populations show no gamma. I-F thresholds about 0.35 nA (E) and 0.1
  nA (I) (Fig 2 supp 2).
- FS entrainment by pulsed stimulation 10 to 200 Hz: interneurons peak at 80 to 100 Hz; E cells at 20 and 40 Hz (Fig 2
  supp 3).
- Theta-nested gamma (Fig 3): theta peak 4 Hz in CA1 E and I PSD (Fig 3A panel prints f = 4.5 Hz for the septal
  rhythm); gamma 40 to 80 Hz (about 60 Hz) at the theta peak; CA1 mean rates I 50.0 Hz, E 12.4 Hz (panel A). Analysis
  bands: theta 3 to 9 Hz, gamma 40 to 80 Hz; 100 ms Hann windows with 99% overlap.
- Single pulse without septal input (Fig 4): 10 nA pulse in CA1 gives a burst of about 20 ms, then a second burst about
  200 ms later; the rebound needs ICAN.
- Fig 6 and 7 parameters: theta oscillation amplitude 0.13 nA (Fig 5B point) or 0.05 nA (Fig 5A point); stimulation
  amplitude 7.0 nA; pulse train 6 Hz for 2 s.
- Neural mass check (Fig 3 supp 4): Wilson-Cowan, WEE = 4.8, WEI = WIE = 4, WII = 0 (from Onslow et al. 2014).
- Per-region cell counts, synaptic conductances and connection probabilities of the full network: NOT FOUND (not in
  the figures file; in the main text Methods, which is not here).

---

## 6. New rows for facts.csv (F1338 to F1375; 38 rows, 26 from Kim and Kim)

```csv
F1338,Kim and Kim 2025 CA3 network size,2400 exc / 120 inh (E:I 20:1; inh 4.8% DERIVED),neurons,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Table 1, p. 24",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,ratio and share are DERIVED (2400/120; 120/2520)
F1339,Kim and Kim 2025 other layer sizes,"sEC 16, deep EC 16, hilus 100 exc / 16 inh, GCL 800 exc / 400 inh, CA1 200 exc",neurons,hippocampus,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Table 1, p. 24",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"16 EC cells give 2^16 = 65,536 input patterns (p. 23)"
F1340,Kim and Kim 2025 CA3 engram size,about 10 (0.42% of 2400 DERIVED),exc neurons per engram,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Results, Fig 5D text, p. 9",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"independent of EC input size (no correlation, Fig 5D); 85% of E cells store 1 or 2 of 500 items (Fig 2B)"
F1341,Kim and Kim 2025 Izhikevich exc parameters,"C 80, k 3, vr -60, vt -50, vpeak 50, a 0.01, b 5, c -60, d 10",mixed (units not printed),CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Table 3, p. 25; Eq 1-2",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"header misprints b as d; Eq 2 says reset at v >= 30 mV vs Vpeak 50: inconsistent as printed; regular spiking"
F1342,Kim and Kim 2025 Izhikevich inh parameters,"C 20, k 1, vr -55, vt -40, vpeak 25, a 0.15, b 8, c -55, d 200",mixed (units not printed),CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Table 3, p. 25",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,fast spiking interneuron; same header misprint
F1343,Kim and Kim 2025 CA3 synapse kinetics,"conductance based; tau AMPA 5, NMDA 30, GABAA 8, GABAB 30; NMDA:AMPA 5:5; GABAA:GABAB 9:1; Erev 0, -70, -90 mV",ms (implied) / ratio / mV,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Table 1; Eq 3-4, p. 25",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"NMDA block factor [(v+80)/60]^2 / (1 + [(v+80)/60]^2); Table 1 does not print units for tau"
F1344,Kim and Kim 2025 peak conductance q,"nonplastic q 3 nS; plastic q starts 0 nS except CA3 E-to-I 0.5 nS; qmax 3 nS; increment = q x w per spike",nS,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Synapse models and STDP sections, p. 26",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,w fixed to preserve connectivity; only q learns; E-to-I 0.5 nS start gives default global inhibition
F1345,Kim and Kim 2025 CA3 E-to-E (Rc),"p 0.25, w 1, delay 5 ms, retrieval phase only, plastic; effective 0 to 3 nS (DERIVED 1 x q)",prob / weight / nS,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Table 2, p. 24",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,no mV value printed; conductance increments only
F1346,Kim and Kim 2025 CA3 recurrent in-degree,"600 E inputs per E cell; 2.25 expected partners inside a 10-cell engram",synapses,CA3,model,derived,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,arithmetic on Table 1-2,DERIVED,agent 2026-11-04,2026-11-04,2026-11-04_new_papers_facts.md,0.25 x 2400 = 600; 0.25 x 9 = 2.25; assumes independent random connections
F1347,Kim and Kim 2025 CA3 E-to-I,"p 0.25, w 1, retrieval phase only, plastic; q 0.5 nS start, max 3 nS; 600 E inputs per I cell (DERIVED)",prob / weight / nS,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Table 2, p. 24; p. 26",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,in-degree 0.25 x 2400 = 600 is DERIVED; this is the synapse whose plasticity makes inhibition selective
F1348,Kim and Kim 2025 CA3 I-to-E and I-to-I,"I-to-E p 0.25, w 2, nonplastic, all phases (6 nS DERIVED, 30 inputs DERIVED); I-to-I p 0.167, w 0.5 (1.5 nS, 20 inputs DERIVED)",prob / weight / nS,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Table 2, p. 24",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"DERIVED: 2 x 3 nS; 0.25 x 120; 0.5 x 3 nS; 0.167 x 120"
F1349,Kim and Kim 2025 mossy fibre input,"GCL to CA3 E p 0.0125, w 2, delay 3 ms; GCL to CA3 I p 0.025, w 2; encoding only; nonplastic",prob / weight,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Table 2, p. 24",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"DERIVED: 6 nS per spike; 0.0125 x 800 = 10 GCs per E cell, 0.025 x 800 = 20 per I cell"
F1350,Kim and Kim 2025 direct PP and Sc,"sEC to CA3 E p 0.25, w 1, retrieval, plastic (4 EC inputs DERIVED); CA3 to CA1 p 0.5, w 0.15, retrieval, plastic",prob / weight,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Table 2, p. 24",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,silencing PP drastically reduced recall at all cue sizes (Fig 7C; values not in text)
F1351,Kim and Kim 2025 STDP rule,"symmetric, potentiation only: dq = A exp(-|dt|/tau); A+ = A- = 0.2 nS; tau+ = tau- = 62.5 ms; q in [0, 3 nS]",nS / ms,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Eq 5, p. 26",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"applied at PP, CA3 E-to-E, CA3 E-to-I, Sc; based on Mishra 2016 (F0351, F0570)"
F1352,Kim and Kim 2025 STDP step arithmetic,"15 coincident pairings saturate 0 to 3 nS; a 20 ms pair adds 0.145 nS",nS,CA3,model,derived,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,arithmetic on Eq 5,DERIVED,agent 2026-11-04,2026-11-04,2026-11-04_new_papers_facts.md,3 / 0.2 = 15; 0.2 x exp(-20/62.5) = 0.2 x 0.726 = 0.145
F1353,Kim and Kim 2025 heterosynaptic learning,"PP, Rc (exc) and Sc silenced during encoding but still update by STDP from DG-driven spike timing",qualitative,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Results p. 3-5; Methods p. 26",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"'the presynaptic stimulus no longer directly influences postsynaptic firing'; CA3 inhibitory connections stay on"
F1354,Kim and Kim 2025 selectivity mechanism,"mossy-driven I cells suppress most E cells; survivors potentiate E-to-I onto co-active I cells; those I cells never suppress their own engram",qualitative,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Results p. 5-7, Fig 2; Discussion p. 19",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"control: E-to-I plasticity off, all E-to-I stay 0.5 nS (global only); selectivity falls with engram overlap (Fig 2D)"
F1355,Kim and Kim 2025 phase gating,"two alternating phases of 120 ms; encoding: EC to DG, DG to CA3; retrieval: EC to CA3 via PP, Rc, Sc on; CA3 inhibition always on",ms,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Results p. 3-4, Fig 1A; Table 2",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"binary on/off; DERIVED cycle 240 ms = 4.2 Hz (30 cycles = 7.2 s, p. 16)"
F1356,Kim and Kim 2025 drive and noise,"active sEC cells fire sustained 50 Hz; Poisson noise 3.5 Hz to CA3 E (w 0.5, retrieval)",Hz,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"p. 4; p. 23-24; Table 2",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,DERIVED: 6 EC spikes per 120 ms phase (0.12 x 50)
F1357,Kim and Kim 2025 CA3 synaptic current caps,"CA3 exc WBe '4, 0.75, 20' (by origin EC, DG, CA3), WBi 10; CA3 inh 5 / 10",units not printed,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Table 1, p. 24; p. 26",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,which number goes with which origin is not printed; text order EC/DG/CA3 is an inference
F1358,Kim and Kim 2025 cue-bias task design,"15 pairs of equal-size non-overlapping engrams; cue shares k EC cells with each; 5 bias levels; 50 trials per pair and level",trials,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Results p. 13, Fig 8A-D",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"value of k NOT FOUND; bias b replaces b shared cells with M1-only cells, cue size fixed"
F1359,Kim and Kim 2025 recall vs cue bias,"selective inhibition near 90% across all bias levels; global only about 60% (+30 points, 1.5x DERIVED)",% success,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Results p. 13, Fig 8D",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"success = one engram dominates with deep EC output (p. 9); target-specific vs any-winner not stated"
F1360,Kim and Kim 2025 recall vs engram overlap,"selective near 70% up to overlap 0.1 vs about 30% global; at 0.3 selective about 35%, global lower",% success,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Results p. 13, Fig 8H",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"60 pairs, overlap 0 to 0.3, 50 trials per condition; global value at 0.3 NOT FOUND"
F1361,Kim and Kim 2025 recall vs number of competitors,"selective 80% (2 engrams) to 60% (6); global about 60% up to 3, then 30% at 6",% success,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Results p. 16, Fig 9D",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,75 sets of non-overlapping equal-size engrams
F1362,Kim and Kim 2025 recall vs engram size difference,"selective 80% vs global about 60%; larger-engram share of recalls about 0.2 vs 0.3",% success / fraction,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Results p. 16, Fig 10D-E",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,75 pairs of non-overlapping engrams of different size
F1363,Kim and Kim 2025 winner and loser rates,"50%-overlap cue recalled E or G in 80% of trials; winner 80 to 120 Hz over 30 ms; competitors below 10 Hz; active threshold 25 Hz",Hz / %,CA3,model,model,Kim G and Kim P 2025 PLoS Comput Biol 21(7):e1013267,doi:10.1371/journal.pcbi.1013267,"Results p. 9-12, Fig 6; Methods p. 27",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"authors note in vivo CA3 rates 0.3 to 5 Hz with brief 200 Hz bursts; Eq 6 overlap printed n_ij/(n_i+n_j) yet called 1 for identical: factor 2 likely missing"
F1364,Knierim Neunuebel 2016 double rotation design,"4 textured track quadrants (local), 6 curtain cues (global); local CCW and global CW by equal amounts; mismatch 45, 90, 135, 180 deg; 4 days",deg,hippocampus,rat,review,Knierim JJ and Neunuebel JP 2016 Neurobiol Learn Mem 129:38-49,doi:10.1016/j.nlm.2015.10.008 ; PMID 26514299 (printed in Kim and Kim ref 14),"Section 3, p. 40-41, Fig 3",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,rats ran clockwise for food; standard and mismatch sessions alternated
F1365,Knierim Neunuebel 2016 DG response to mismatch,"45 deg still well correlated; above 90 deg highly decorrelated; DG changed more than MEC; minority of non-remapping DG cells follow local cues",qualitative,DG,rat,review,Knierim JJ and Neunuebel JP 2016 Neurobiol Learn Mem 129:38-49,doi:10.1016/j.nlm.2015.10.008 ; PMID 26514299 (printed in Kim and Kim ref 14),"Section 3.3, p. 42-43, Fig 6C",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,from Neunuebel and Knierim 2014 Neuron 81:416; no correlation values printed in the review
F1366,Knierim Neunuebel 2016 CA3 response to mismatch,"coherent at all mismatch angles, slowly degrading, controlled by local cues; few CA3 cells follow global cues",qualitative,CA3,rat,review,Knierim JJ and Neunuebel JP 2016 Neurobiol Learn Mem 129:38-49,doi:10.1016/j.nlm.2015.10.008 ; PMID 26514299 (printed in Kim and Kim ref 14),"Section 3.4, p. 43-46, Fig 6D",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"Lee 2004 and Neunuebel and Knierim 2014; CA3 vs CA1 coherence numbers NOT FOUND in review (see F0383); proximal CA3 separates like DG (F1283)"
F1367,Knierim Neunuebel 2016 CA1 split and other inputs,"CA1 split: some fields follow local, a similar number global; MEC and HD cells follow global; LEC weak and local",qualitative,CA1,rat,review,Knierim JJ and Neunuebel JP 2016 Neurobiol Learn Mem 129:38-49,doi:10.1016/j.nlm.2015.10.008 ; PMID 26514299 (printed in Kim and Kim ref 14),"Sections 3.1, 3.2, 3.5, p. 41-44, Fig 4-7",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"2 to 7 simultaneously recorded HD cells rotated together; proximal CA1 gets distal CA3 (local) plus MEC (global)"
F1368,O'Reilly 2014 lesion design,"NMDA 6 mg/ml, 0.25 ul per site; CA3 7 sites, MEC 3 sites per side; plus maze spatial and cue tasks; 80% criterion 2 days; retest about 1 week later",mixed,CA3; MEC,rat,in vivo,O'Reilly KC Alarcon JM Ferbinteanu J 2014 Front Behav Neurosci 8:292,doi:10.3389/fnbeh.2014.00292 ; PMC4148030,"Methods p. 3-5, Table 1",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"n: TC 4, CA3 5, MEC 6 (2 days); TC 4, CA3 5, MEC 2 (5 days); male Long-Evans 4 to 6 months"
F1369,O'Reilly 2014 spatial drop after lesion,"CA3 t(24) = -3.58, p = 0.001; MEC t(19.9) = -2.63, p = 0.016; TC t(17.8) = -1.38, p = 0.184",t / p,CA3; MEC,rat,in vivo,O'Reilly KC Alarcon JM Ferbinteanu J 2014 Front Behav Neurosci 8:292,doi:10.3389/fnbeh.2014.00292 ; PMC4148030,"Results p. 9",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"last pre vs first post day, % error, mixed models; group mean errors only in Fig 5 (NOT FOUND in text)"
F1370,O'Reilly 2014 spatial recovery and day 5,"MEC recovers (time F(4,8.42) = 7.38, p = 0.007; day 5 vs TC p = 0.47); CA3 does not (F(4,15.8) = 1.09, p = 0.396; day 5 vs TC t(46.9) = 4.37, p < 0.0001)",F / t / p,CA3; MEC,rat,in vivo,O'Reilly KC Alarcon JM Ferbinteanu J 2014 Front Behav Neurosci 8:292,doi:10.3389/fnbeh.2014.00292 ; PMC4148030,"Results p. 9-10, Fig 5",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"CA3 vs MEC day 5 t(47.5) = 2.83, p < 0.007; power 99.4, 83.3, 80.9%; effect sizes 3.6, 2.45, 1.72; 4 of 6 MEC rats back at criterion after 2 days"
F1371,O'Reilly 2014 cue-response task,"no group below own baseline; CA3 below TC day 1 (p = 0.031) and day 5 (p = 0.025); MEC below TC day 3 only (p = 0.012); effect sizes 1.32, 0.58, 1.99",t / p / d,CA3; MEC,rat,in vivo,O'Reilly KC Alarcon JM Ferbinteanu J 2014 Front Behav Neurosci 8:292,doi:10.3389/fnbeh.2014.00292 ; PMC4148030,"Results p. 10",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,authors call cue results exploratory; concurrent training regimen
F1372,O'Reilly 2014 slice physiology after lesions,"CA3 lesion abolishes CA3-CA1 fEPSP (F(1,21) = 35.62, p < 0.001), EC-CA1 spared; MEC lesion cuts proximal EC-CA1 (F(1,18) = 35.51) and doubles proximal CA3-CA1 (F(1,22) = 16.40, p < 0.01)",F / p,CA1,rat,slice,O'Reilly KC Alarcon JM Ferbinteanu J 2014 Front Behav Neurosci 8:292,doi:10.3389/fnbeh.2014.00292 ; PMC4148030,"Results p. 7, 11; Fig 2, 3, 6",VERIFIED,agent 2026-11-04 (local full text),2026-11-04,2026-11-04_new_papers_facts.md,"about 70% of MEC slices at -8 to -14 mV/ms vs TC -2 to -6; training alone raised proximal CA3-CA1 in about 20% of slices"
F1373,Vardalakis 2023 septal theta drive,"250 Kuramoto oscillators, f0 6 Hz, k/N 25 (r max 0.97); feeds EC, feedback from CA1",count / Hz,medial septum,model,model,Vardalakis N et al. 2023 eLife 12:RP87356,doi:10.7554/eLife.87356,"Fig 1 and Fig 1 supp 1 legends",VERIFIED,agent 2026-11-04 (local figures file),2026-11-04,2026-11-04_new_papers_facts.md,"each area one E and one I population (EC, DG, CA3, CA1); figures file only"
F1374,Vardalakis 2023 theta and gamma in CA1,"theta 4 Hz (septal f 4.5 Hz in Fig 3A); gamma 40 to 80 Hz (about 60 Hz) at theta peak; CA1 rates E 12.4 Hz, I 50.0 Hz",Hz,CA1,model,model,Vardalakis N et al. 2023 eLife 12:RP87356,doi:10.7554/eLife.87356,"Fig 3 legend and panel A",VERIFIED,agent 2026-11-04 (local figures file),2026-11-04,2026-11-04_new_papers_facts.md,"analysis bands theta 3 to 9 Hz, gamma 40 to 80 Hz"
F1375,Vardalakis 2023 E-I gamma and stimulation,"NE 1000 / NI 100, ramp 0 to 1 nA over 5 s gives gamma about 50 then 60 Hz; 10 nA pulse: 20 ms burst then rebound about 200 ms later (needs ICAN); theta amp 0.05 or 0.13 nA; stim 7.0 nA; train 6 Hz for 2 s",count / Hz / nA,CA1,model,model,Vardalakis N et al. 2023 eLife 12:RP87356,doi:10.7554/eLife.87356,"Fig 2, Fig 4, Fig 6-7 legends",VERIFIED,agent 2026-11-04 (local figures file),2026-11-04,2026-11-04_new_papers_facts.md,"FS cells entrain best at 80 to 100 Hz (Fig 2 supp 3); Wilson-Cowan check WEE 4.8, WEI = WIE 4, WII 0"
```

Count: Kim and Kim F1338 to F1363 = 26 rows; Knierim and Neunuebel F1364 to F1367 = 4; O'Reilly F1368 to F1372 = 5;
Vardalakis F1373 to F1375 = 3. Total 38.

---

## 7. Open items

- Kim and Kim: value of k (cue size) in the bias task, per-percentage Fig 7C success values, and the Eq 6 factor of 2
  are not resolvable from the text; the code (not opened, per instruction) or the authors would settle them.
- Knierim and Neunuebel: no numbers for CA3 vs CA1 coherence; read Lee et al. 2004 Nature and Neunuebel and Knierim
  2014 Neuron for them (F0383 stays ABSTRACT-ONLY).
- O'Reilly: group mean error per day only in Fig 5; reading values off the plot would be an estimate, not VERIFIED.
- Vardalakis: per-region sizes and synaptic parameters need the main-text Methods, not in this extract.
