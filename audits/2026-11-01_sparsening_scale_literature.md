# Sparsening at scale: literature check (2026-11-01)

Text only. No run, no code, no fix proposed. Owner's standing rule: search the literature first for anyone who hit
the same problem, verify against the actual paper, report what they did, under what conditions (species, cell type,
network size, spiking or not), whether it worked, licence, and how it maps to our circuit; if nothing is found, say so.

## The problem as checked

From TUNING_LOG (last entries), DEVIATIONS D13, D13b, D24 and D24a-rev, and the caller's numbers:

- CA3 is current-based LIF. Set 4 (CA3i to CA3) carries per-cell Vogels et al. 2011 iSTDP: w += eta (y_post - alpha_i)
  at each CA3i spike, w += eta x_pre at each CA3 spike, eta 0.0616 mV per synapse, start 3.0 mV, bounds [0, 15],
  alpha_i = 2 r0_i x 0.020 s, r0_i frozen from waking plastic time of lived days 1 and 2, active from day 3, gain 0 in
  sleep (D13 item 2). Excitatory sets: pair STDP, sum conservation, lived-time decay.
- The per-cue CA3 fraction ("cue mean") falls from day 1 to day 2 (sparsening by set 1 and sum conservation; the
  L0_s1 lesion lifts it, TUNING_LOG).
- 800 CA3 (K_in from CA3i about 30): day 2 about 7.2%, day 4 about 8.2%, recovered by day 4 (D13b gate (c) passes).
- 8,000 CA3 (S10c; recurrent in-degree 800 at unitary 0.27 mV; CA3i 1,000; K_in 120): day 2 about 8.1%, day 3 about
  7.1%, day 4 about 7.5%; ensemble/other 1.1 to 2.0 by day 4.
- D24a-rev item 5 already states: eta is per synapse, so the per-cell inhibitory change per day grows with K_in
  (up to 8 x D16's at K_out 240). At K_in 120 against 30 the factor is 4.

Sources: Europe PMC REST (abstracts, full-text XML), NCBI E-utilities (PMC XML), the PMC article page (Karlsson and
Frank), Crossref licence metadata, GitHub API licence fields, the Zenodo API, and the Imperial College repository copy
of the Vogels 2011 accepted manuscript (posted with AAAS permission for personal use). No email address or personal
data was sent anywhere. Labels: VERIFIED-FULL (number read in the full text), VERIFIED-ABS (abstract only), NOT FOUND.

---

## 1. Inhibitory plasticity or rate homeostasis whose speed or effectiveness depends on size, in-degree or convergence

### 1.1 Vogels, Sprekeler, Zenke, Clopath, Gerstner 2011, Science 334:1569, doi 10.1126/science.1211095, PMID 22075724 (VERIFIED-FULL, accepted manuscript with supplement)

- What they did: symmetric iSTDP with a presynaptic offset (the rule we use). Single cell: 800 E and 200 I Poisson
  inputs, eta 1e-5, alpha 0.2 (rho0 5 Hz); for the 180-minute rebalancing fit to the auditory cortex data (Fig 3)
  eta 1e-6, alpha 0.35 (rho0 8.75 Hz) and faster inhibitory inputs. Network (Fig 4): 8,000 E and 2,000 I conductance
  LIF, 2% random connectivity (so about 40 inhibitory inputs per E cell), only I to E plastic; methods text eta 1e-4,
  alpha 0.3 (rho0 7.5 Hz). The parameter table in the same manuscript lists different plasticity values (the
  extracted table reads "5 x 10^-3" and "0.14" beside the learning-rate rows); the text and table disagree and I could
  not resolve it from this copy.
- Time course: with I to E weights set to 0 at t = 0, inhibitory plasticity "has restored AI activity" by t = 60 min;
  after a five-fold assembly boost at 60 min 5 s, background state restored by t = 120 min (annotated protocol).
- Size or convergence: none of the text varies network size or inhibitory in-degree. The supplement states the
  steady state y = rho0 holds "for large numbers of inhibitory synapses and/or high firing rates of the inhibitory
  neurons" (spike-spike correlations neglected), and that the rule performs gradient descent on an energy
  (1/2)<(y - rho0)^2> plus a weight cost. Main text: balance is maintained under excitatory plasticity "as long as
  excitation changes more slowly than inhibition, or when excitatory plasticity events are rare."
- eta was chosen per setup (1e-5 for 200 inputs, 1e-4 for about 40 inputs, 1e-6 to fit an experiment), not scaled
  by a stated law.
- Conditions: model, spiking conductance LIF, cortex-like, not hippocampus.
- Worked: yes, in their setups.
- Licence: Science, not open access; accepted manuscript posted for personal use. Code: ModelDB 143751 not checked.
- Maps to ours: same rule form; their network is 8,000 E, close to S10c, but with K_I about 40 against our 120 and a
  global start from zero inhibition rather than a sparsening drift. Their caveat (excitation must change more slowly
  than inhibition) is the stated condition under which the rule keeps up.

### 1.2 Zenke, Hennequin, Gerstner 2013, PLoS Comput Biol 9:e1003330, doi 10.1371/journal.pcbi.1003330, PMID 24244138 (VERIFIED-FULL)

- What they did: balanced spiking networks (20,000 E, 5,000 I, 5% connectivity, 25,000 neurons) with triplet STDP at
  E to E and a homeostatic rate detector (metaplastic LTD, or synaptic scaling); varied the detector time constant.
- Result: stability requires the ratio of homeostatic to plasticity timescales to stay under a critical value
  "determined by the network properties"; for realistic parameters the detector must act in seconds to minutes. The
  critical time constant depends on the learning rate (Fig 4A) and "strongly depends on the firing rates of the
  background state". The critical timescale is "largely relaxed for pair-based STDP". Slower learning rates gave a
  "late" instability after 22 h in some runs.
- Conditions: model, spiking LIF, cortex-like balanced network; homeostasis on excitatory synapses, not iSTDP.
- Worked: yes for fast detectors; fails above the critical time constant.
- Licence: paper CC BY 3.0 (Crossref).
- Maps to ours: the speed needed of a homeostatic process is set relative to the speed of the Hebbian process and the
  network's gain, not in absolute terms. Our excitatory rule is pair STDP (their relaxed case). Our set 4 is off on
  days 1 and 2 and in sleep, so it is far slower than their detectors by design (Hengen grounds). Network size itself
  is not varied in this paper.

### 1.3 Zenke and Gerstner 2017, Phil Trans R Soc B 372:20160259, doi 10.1098/rstb.2016.0259, PMID 28093557 (VERIFIED-FULL)

- What they say (review): rapid compensatory processes (RCPs) are needed besides slow homeostasis; verbatim: "RCPs
  need to be even more rapid in large recurrent network models, because a large number of plastic synapses tend to
  amplify instabilities unless the learning rate is scaled with the inverse number of synapses."
- Conditions: review of models; no new simulation of size here.
- Licence: CC BY (Europe PMC); Crossref lists only the Royal Society data-mining policy.
- Maps to ours: the one explicit statement found that Hebbian learning rates are usually scaled with 1/(number of
  synapses) to keep large networks comparable. It concerns the Hebbian side (our set 1 recurrent in-degree 80 to 800),
  not the iSTDP eta. It gives no number for hippocampus.

### 1.4 Harnack, Pelko, Chaillet, Chitour, van Rossum 2015, PLoS Comput Biol 11:e1004357, doi 10.1371/journal.pcbi.1004357, PMID 26154297 (VERIFIED-FULL)

- What they did: control-theory analysis of rate homeostasis in linear and nonlinear rate networks (simulations of 10
  neurons with random weights for heterogeneity).
- Result: homeostasis stable for one neuron can destabilise a recurrent network into "non-abating oscillations";
  "The stronger the network recurrence, the slower the homeostasis has to be." The recurrent network time constant is
  tau_1 / (1 - w_m), w_m the largest eigenvalue; heterogeneity in homeostatic time constants lowers the allowed
  recurrence on average; noise does not help.
- Conditions: model, rate-based, not spiking, small networks.
- Worked: analysis; stability recovered by slowing homeostasis.
- Licence: paper CC BY 4.0. Code github.com/vrossum/homeostasis: GitHub API reports no licence (do not copy).
- Maps to ours: stronger recurrence (our S10c recurrent in-degree 800 x 0.27 mV against D16's) lengthens the network's
  effective time constant and makes per-cell rate control more prone to over- or under-shoot. Their failure mode is
  oscillation, not slow recovery; a dip at day 3 then partial rise is not shown to be this. Mapping is qualitative.

### 1.5 Landau, Egger, Dercksen, Oberlaender, Sompolinsky 2016, Neuron 92:1106, doi 10.1016/j.neuron.2016.10.027, PMID 27866797 (VERIFIED-FULL)

- What they did: theory and LIF simulations of an anatomically based rat L4 barrel network (mean in-degrees, E cells:
  K_E 599, K_I 195, K_VPM 119, CV 0.27 to 0.31). Heterogeneous in-degrees break the balanced state (CV_K 0.2: over 75%
  of neurons silent, some over 150 Hz). Balance requires the structural imbalance Delta to be "at most of order 1/K".
  A postsynaptic-rate-only homeostatic inhibitory rule (dW/dt = -W/tau_w + eta z_i(t); tau_w 40 s "to limit
  simulation duration") realigned functional in-degrees and recovered irregular firing with nearly all neurons active;
  spike-frequency adaptation gave a faster alternative.
- Conditions: model, spiking LIF, rat barrel cortex anatomy; not hippocampus.
- Worked: yes, over "the necessary long timescales of homeostatic plasticity".
- Licence: paper CC BY-NC-ND 4.0.
- Maps to ours: the tolerance to per-cell input mismatch shrinks as 1/K, so a ten-fold larger recurrent in-degree asks
  per-cell compensation to be ten-fold finer. In our circuit the mismatch is made by learning (set 1 sparsening and
  ensemble cells), not anatomy, but the same bound applies to any per-cell excess drive. Their rule is postsynaptic
  only; ours is the Vogels form.

### 1.6 Akil, Rosenbaum, Josic 2021, PLoS Comput Biol 17:e1008958, doi 10.1371/journal.pcbi.1008958, PMID 33979336 (VERIFIED-FULL)

- What they did: mean-field theory of STDP in balanced networks (N = 5,000 in simulations), weights scaled O(1/sqrt N).
  Their Vogels-type iSTDP (Eq 22) multiplies the update by J_ei / J_norm with "J_norm ~ O(1/sqrt N)" a normalisation
  constant; 1/eta = 1e5 ms. They state they departed from Vogels by multiplying by the current weight.
- Worked: balance attained and maintained under plasticity.
- Conditions: model, spiking (EIF-type balanced network, cortex-like).
- Licence: paper CC BY 4.0; code github.com/alanakil/PlasticBalancedNetsPackage, MIT.
- Maps to ours: the one paper found that normalises an iSTDP update to network size, and it does so through the
  weight scale (1/sqrt N), not as eta / K_I. Our unitary IPSP is held at 3.0 mV across sizes (D24a-rev), so their
  normalisation has no direct counterpart.

### 1.7 Zenke, Agnes, Gerstner 2015, Nat Commun 6:6922 (PIECES row 7; VERIFIED-FULL for the points below)

- Inhibitory STDP "modulated by a global secreted factor": "the proposed learning rule does not enforce a target firing
  rate for individual neurons, but rather a network-wide constraint". 4,096 E and 1,024 I LIF. Blocking inhibitory
  plasticity from the start gave higher rates but did not stop learning.
- Maps to ours: they chose a network-level target, not per-cell r0 as in D13; no size dependence tested.

### 1.8 Hennequin, Agnes, Vogels 2017, Annu Rev Neurosci 40:557, doi 10.1146/annurev-neuro-072116-031005, PMID 28598717 (VERIFIED-ABS)

- Review of inhibitory plasticity for feedforward and feedback control and of the need for codependent rules. The
  abstract has no statement on size or convergence; full text not open, not read. Nothing usable on scale.

### 1.9 Litwin-Kumar and Doiron 2014, Nat Commun 5:5319 (PIECES row 8)

- Full text still not reached (nature.com redirects to login; no PMC copy; no author copy found). Abstract only. Their
  iSTDP learning rate, per-cell targets and network size could not be re-checked here. NOT VERIFIED.

### 1.10 Sprekeler or Clopath papers on iSTDP convergence versus in-degree

- Searched (Europe PMC: inhibitory plasticity with network size, number of synapses, in-degree, number of inputs; web
  search). Found Sprekeler 2017 Curr Opin Neurobiol (review, abstract only, nothing on size), Weber and Sprekeler 2018
  (section 4.2), Luz and Shamir 2012 (convergence transient "scales linearly with the learning rate", single cell,
  feed-forward). NOT FOUND: any paper that measures how fast Vogels iSTDP converges as a function of the number of
  inhibitory inputs per cell or of recurrent in-degree.

---

## 2. Sparsening after learning in hippocampal or recurrent models, and how the active fraction was bounded

### 2.1 Tome, Zhang, Aida, ..., Sadeh, Roy, Clopath 2024, Nat Neurosci 27:561, doi 10.1038/s41593-023-01551-w, PMID 38243089 (VERIFIED-FULL)

- What they did: spiking hippocampus model (4,096 E and 1,024 I, stimulus population 4,096 Poisson) with triplet STDP,
  heterosynaptic and transmitter-induced terms, and the Zenke 2015 network-activity iSTDP (target gamma 4 Hz). Over
  24 h of consolidation "the ensemble of probing-activated engram cells gradually shrinking", cells dropping out and
  in; selectivity rose. Without inhibitory plasticity selectivity did not emerge ("excitatory synaptic plasticity alone
  could not drive an increase in memory selectivity"). Mouse DG experiments (Cal-Light labelling, calcium imaging,
  CCK+ interneuron inhibition) supported the predictions.
- Bounding: population rate held at a network target by global iSTDP; engram shrinkage was the reported result, not a
  fault.
- Licence: paper CC BY 4.0; code Zenodo 10.5281/zenodo.10251086 CC BY 4.0, GitHub mirror douglastome/dynamic-engrams
  GPL-3.0 (equations only).
- Maps to ours: a published model in which engrams sparsen over a day under iSTDP by design. Their inhibitory target
  is network-wide; ours is per cell, which is meant to undo per-cell drops.

### 2.2 Lazar, Pipa, Triesch 2009, Front Comput Neurosci 3:23, doi 10.3389/neuro.10.023.2009, PMID 19893759 (VERIFIED-FULL)

- What they did: SORN, binary threshold units (N_E 200), STDP plus synaptic normalisation (sum of incoming weights
  fixed) plus intrinsic plasticity T_i(t+1) = T_i(t) + eta_IP (x_i(t) - H_IP), eta_IP 0.001. "In networks with IP, all
  excitatory units develop average firing rates close to the desired target rate"; without IP "some units staying
  completely silent and others being active in almost every time step"; without normalisation correlations rise.
- Conditions: model, not spiking (discrete time binary), not hippocampus, small.
- Licence: Frontiers open access; Crossref has no licence record; not checked further.
- Maps to ours: the closest structural match to our excitatory side (STDP plus sum conservation). They needed a
  per-unit rate rule (threshold) to keep every unit near target; we use a per-cell inhibitory rule for that role.

### 2.3 Savin, Joshi, Triesch 2010, PLoS Comput Biol 6:e1000757, doi 10.1371/journal.pcbi.1000757 (VERIFIED-ABS) and Triesch 2007, Neural Comput 19:885, doi 10.1162/neco.2007.19.4.885 (VERIFIED-ABS)

- Savin: one stochastic spiking neuron, STDP plus synaptic scaling plus intrinsic plasticity regulating excitability.
  Triesch 2007: intrinsic plasticity "may be an alternative explanation for the sliding threshold postulated in the BCM
  theory". Single neurons; no network size; not hippocampus. Licence: Savin CC BY; Triesch not open.
- Maps to ours: intrinsic plasticity as the per-cell bound on activity. D13 retired our earlier per-cell threshold
  rule (theta) because it penalised ensemble cells.

### 2.4 Renno-Costa, Lisman, Verschure 2014, PLoS Comput Biol 10:e1003641, doi 10.1371/journal.pcbi.1003641 (VERIFIED-FULL for sizes)

- Integrate-and-fire DG (800,000) and CA3 (10,000) with EC input (160,000); delayed feedback inhibition (3.3 ms)
  "mediates internal competition that selects which cell fires in a given gamma cycle" (de Almeida 2009 E%-max, PIECES
  row 31). Recurrent CA3 weights updated per session by a convex sum. The active fraction is set by E%-max each cycle,
  not by a slow rule. Licence CC BY.
- Maps to ours: an E%-max bound fixes the active fraction per cycle by construction, so a day-to-day dip cannot form.

### 2.5 Weber and Sprekeler 2018, eLife 7:e34560, doi 10.7554/eLife.34560, PMID 29465399 (VERIFIED-FULL)

- Feedforward rate model, one output, N_E = 4 N_I inputs; Vogels-type inhibitory rule with target 1 Hz plus excitatory
  Hebbian rule gives place, grid or invariant tuning. eta_I 2e-5 for N_I 500, 2,000 and 40 alike (Table 2), simulation
  time adjusted to convergence; "Choosing identical simulation times, but different learning rates, leads to identical
  results"; they "assume the inhibitory plasticity will act fast enough to track changes of excitatory weights".
- Licence: paper CC BY 4.0; code github.com/sim-web/spatial_patterns, GPL-3.0 (equations only).
- Maps to ours: eta_I not scaled with N_I; their speed requirement is the same as Vogels' (inhibition faster than
  excitation).

### 2.6 Savelli and Knierim 2010, J Neurophysiol 103:3167, doi 10.1152/jn.00932.2009, PMID 20357069 (VERIFIED-ABS)

- One integrate-and-fire unit driven by grid-cell spike trains; fast Hebbian plasticity alone selected inputs; place
  fields concentrated where the initial trajectory went; "the introduction of feedback inhibitory cells reduced this
  bias". Not open; full text not read.
- Maps to ours: feedback inhibition as the competition that shapes which cells get fields; no time course over days.

### 2.7 O'Reilly and McClelland 1994, Hippocampus 4:661, doi 10.1002/hipo.450040605, PMID 7704110 (VERIFIED-ABS)

- Analytic estimates of separation and completion with activity levels per region as parameters; LTP without LTD
  reduces separation. The k-winners-take-all mechanism is not in the abstract and the full text was not read, so
  "k-WTA in this paper" is NOT VERIFIED.

### 2.8 Already in PIECES

- Kopsick et al. 2024 (row 24): assemblies under 150 cells do worse with more training.
- de Almeida, Idiart, Lisman 2009 (row 31): E%-max, 5 to 15%.
- NOT FOUND: a spiking hippocampal model with pair STDP and sum conservation that reports a cue-response fraction
  falling over days and restored by per-cell iSTDP, at any size.

---

## 3. In vivo time courses of CA3 or CA1 active fraction over days

### 3.1 Karlsson and Frank 2008, J Neurosci 28:14271, doi 10.1523/JNEUROSCI.4261-08.2008, PMID 19109508 (VERIFIED-FULL, PMC)

- Seven male Long-Evans rats, tetrodes, CA1 (n 708) and CA3 (n 984), linear tracks, 14 days. Blocks: early (days 1 and
  2), middle (days 3 to 6), late (days 7 to 14); active means mean rate above 0.1 Hz.
- CA3: "the proportion of active cells was constant across the three novelty blocks, with 108/373 (29%), 185/591
  (31%), and 234/776 (30%) active (early vs late, Z = 0.42, N.S.)"; CA3 population rate "flat, averaging ~0.3 Hz
  across all exposure days".
- CA1: more than twice the spikes in novel environments; active fraction 151/275 (55%) early, 203/406 (50%) middle,
  239/600 (40%) late (early vs late Z = 4.17, p < 1e-4); "the majority of the rate decline occurred during the first
  5 d".
- Licence: CC BY-NC-SA 4.0 (Crossref).
- Maps to ours: the only CA3 day-scale active-fraction series found. Flat at block resolution (days 1 and 2 pooled,
  3 to 6 pooled). It cannot show or exclude a one-day dip at day 3. The day-1-high pattern is CA1's, not CA3's.

### 3.2 Dong, Madar, Sheffield 2021, Nat Commun 12:2977, doi 10.1038/s41467-021-23260-3, PMID 34016996 (VERIFIED-FULL)

- Mice, two-photon imaging, CA1 and CA3a (Grik4-cre, about 100% CA3 pyramidal labelling), virtual tracks, novel day 1
  and day 2. "only 9% of CA3 PFs were instant" against 30% in CA1; CA3 fields emerge gradually and are more stable day
  to day; on day 2 stable CA3 fields are retrieved faster than new ones emerge. The text gives no CA3 active fraction
  per day (percentages are in figure panels only).
- Licence: CC BY 4.0. Maps to ours: CA3 recruitment is gradual within day 1; no day-3 data.

### 3.3 Hainmueller and Bartos 2018, Nature 558:292, doi 10.1038/s41586-018-0191-2, PMID 29875406 (VERIFIED-FULL, author manuscript)

- Mice, imaging of DG, CA1, CA2/3 over days. In novel contexts mean CA1 and CA2/3 activity rose; CA2/3 maps remapped
  strongly over days ("correlations over more than two days dropped below chance"). Active criterion 0.05 transients
  per s. A per-day CA3 active-fraction series was not found in the text. Licence: not open (author manuscript in PMC).

### 3.4 Ziv et al. 2013, Nat Neurosci 16:264, doi 10.1038/nn.3329, PMID 23396101 (VERIFIED-FULL, author manuscript)

- Mice, CA1, familiar track, days 5 to 35: "each session had the same percentage (31 +/- 1%) of active cells"; place
  cells 12 +/- 1% per direction, not varying. CA1 and familiar, so no novelty time course.

### 3.5 Sheintuch, Geva, Deitch, Rubin, Ziv 2023, Cell Rep 42:112119, doi 10.1016/j.celrep.2023.112119, PMID 36807137 (VERIFIED-FULL)

- Mice, CA1 and CA3 imaging, initially novel tracks over weeks; 334 +/- 190 CA3 cells detected; 42.8 +/- 11.2% of active
  CA3 cells are place cells; spatial information rose over days in CA3 (repeated-measures ANOVA p < 0.001). No per-day
  active fraction in the text. Licence CC BY-NC-ND.

### 3.6 Frank, Stanley, Brown 2004, J Neurosci 24:7681, doi 10.1523/JNEUROSCI.1958-04.2004 (VERIFIED-ABS)

- Rats, CA1: the largest population changes occurred on day 2 of a novel place, if day-1 experience was under 4 min.
  CA1 only.

### 3.7 Interneurons in novelty: Wilson and McNaughton 1993, Science 261:1055, PMID 8351520; Nitz and McNaughton 2004, J Neurophysiol 91:863, PMID 14523073 (VERIFIED-ABS)

- Rats. In novel space "the activity of many inhibitory cells was suppressed" (Wilson); "Many CA1 interneurons
  exhibited large decreases in activity in the novel compared with the familiar environment", DG interneurons
  increased (Nitz). No CA3 interneuron series; abstracts only.

### 3.8 Alme et al. 2014 (PIECES row 11)

- Across 11 rooms, not across days; no time course.

Plain answer for item 3: NOT FOUND, a daily-resolution in vivo CA3 active-fraction series over days 1 to 4 in a new
environment. The one CA3 series at block resolution (Karlsson and Frank 2008) is flat (29, 31, 30%). No source shows a
CA3 dip at day 3; none rules one out at daily resolution.

---

## 4. Should eta scale with the number of inhibitory inputs per cell?

- Arithmetic from the rule (SHOWN from Vogels' rate form, not a paper's claim): with presynaptic rates z_j and the rule
  dW_j/dt proportional to eta z_j (y - rho0), the change of a cell's total inhibitory drive sum_j z_j W_j is
  proportional to eta (y - rho0) sum_j z_j^2, so it grows linearly with K_in at fixed rates and fixed eta. At K_in 120
  against 30: 4 x per unit rate error (D24a-rev item 5 says the same).
- Papers that scale or normalise:
  - Akil et al. 2021: normalises the iSTDP update by J_norm ~ O(1/sqrt N), tied to their 1/sqrt N weight scaling
    (1.6).
  - Zenke and Gerstner 2017: Hebbian learning rates in large networks are usually scaled "with the inverse number of
    synapses" (1.3); generic, not iSTDP.
- Papers that do not scale: Vogels 2011 (eta set per setup: 1e-5 at 200 inputs, 1e-4 at about 40, 1e-6 to fit data);
  Weber and Sprekeler 2018 (eta_I 2e-5 at N_I 40, 500, 2,000; simulation time adjusted); Landau 2016 (time constant set
  "to limit simulation duration").
- NOT FOUND: a paper that tests Vogels iSTDP at two values of inhibitory in-degree and reports the convergence time, or
  that prescribes eta proportional to 1/K_I for per-cell homeostasis. NOT FOUND: any biological measurement of how fast
  inhibition onto a hippocampal pyramidal cell readjusts as a function of its interneuron convergence.
- Reading: by the rule, our S10c set 4 is faster per unit error than at 800 cells, not slower. If S10c recovers more
  slowly, the literature points to the other side of the ratio named in 1.1, 1.2 and 2.5 (how fast the excitatory
  drive changes against inhibition) and to recurrence gain (1.4, 1.5), not to a too-small eta. This is an inference
  from the papers' stated conditions, not a measured cause in our circuit.

---

## 5. Hippocampal set points (bears on item (b))

### 5.1 Slomowitz, Styr, ..., Slutsky 2015, eLife 4:e04378, doi 10.7554/eLife.04378, PMID 25556699 (VERIFIED-FULL)

- Rat hippocampal cultures on MEAs; after baclofen, population rate returned to 57 +/- 8% and 103 +/- 14% of baseline
  after 1 and 2 days; homeostasis held "firing macro-stability, without achieving local homeostasis at the
  single-neuron level"; the authors say this challenges "cell-autonomous theory of network homeostasis".
- Licence CC BY. Maps to ours: hippocampal evidence (in vitro) that the set point is held by the population, not each
  cell; it bears on D13's per-cell r0 choice (D13 grounds are Hengen 2016, rat visual cortex, row 10). Two-day return
  time is the same order as our day 3 to day 4 window.

### 5.2 Karlsson and Frank 2008 (3.1)

- CA1 rates are about twice as high on early novel days and decline over about 5 days; CA3 is flat. A set point taken
  from days 1 and 2 would include novelty-elevated rates in CA1; the paper finds no such elevation in CA3.

---

## Summary table

| Finding | (a) time course at scale | (b) set point from days 1 and 2 | (c) D13b gate day 4 vs day 2 |
|---|---|---|---|
| Vogels 2011 (1.1): holds if excitation changes more slowly than inhibition; eta set per setup | yes (condition on relative speed) | no | no |
| Zenke, Hennequin, Gerstner 2013 (1.2): critical homeostatic speed set by network properties and learning rate | yes (relative speed, not size) | no | no |
| Zenke and Gerstner 2017 (1.3): large networks need learning rate ~ 1/number of synapses | yes (Hebbian side) | no | no |
| Harnack 2015 (1.4): stronger recurrence needs slower homeostasis; else oscillation | yes (recurrence, rate model) | no | no |
| Landau 2016 (1.5): balance tolerance O(1/K); rate-only inhibitory homeostasis recovers it | yes (in-degree) | no | no |
| Akil 2021 (1.6): iSTDP normalised by J_norm ~ 1/sqrt N | yes (item 4) | no | no |
| Zenke 2015, Tome 2024 (1.7, 2.1): network-wide inhibitory target; engrams sparsen over 24 h by design | no | yes (population target, not per cell) | yes (sparsening can be the intended result) |
| SORN, Savin, Triesch (2.2, 2.3): per-unit intrinsic rule keeps every unit near target | no | yes (per-unit target as a design) | no |
| Renno-Costa 2014, de Almeida 2009 (2.4): E%-max fixes active fraction per cycle | no | no | yes (no day-scale drift by construction) |
| Weber and Sprekeler 2018 (2.5): eta_I not scaled with N_I | yes (item 4) | no | no |
| Karlsson and Frank 2008 (3.1): CA3 active 29, 31, 30% over day blocks; CA1 novelty-high early | no | yes (CA1 high early, CA3 not) | yes (CA3 flat at block resolution) |
| Dong 2021, Sheintuch 2023, Hainmueller 2018, Ziv 2013 (3.2 to 3.5) | no | no | partly (gradual CA3 recruitment; no daily CA3 active fraction) |
| Slomowitz 2015 (5.1): hippocampal homeostasis at population, not single-cell, level; 2-day return | partly (2-day time course) | yes | no |

Nothing found:

- (a) No paper measures Vogels iSTDP convergence time against inhibitory in-degree or recurrent in-degree in a spiking
  network; no hippocampal measurement of inhibitory readjustment speed against interneuron convergence. Litwin-Kumar
  and Doiron 2014 full text still not reached.
- (b) No paper derives per-cell set points from a novelty window and tests whether a higher day-1 level biases them;
  per-cell versus population set points in hippocampus rest on one in vitro study (Slomowitz 2015).
- (c) No daily-resolution in vivo CA3 active-fraction series for days 1 to 4 in a new environment; no source says a
  dip at day 3 is or is not biological. No model reports a day-4 against day-2 comparison of the kind D13b gate (c)
  uses.
