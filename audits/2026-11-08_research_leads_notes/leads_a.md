# leads_a: dendritic / branch-level gating of plasticity (Onasch 2026, Baronig 2024)

## Queries tried (none used the user's email)
- OpenAlex works/doi for both DOIs (metadata, OA locations, cited_by via filter=cites:W4412639225; 114 referenced works)
- cell.com fulltext and pdf for the Neuron version: HTTP 403 (Cloudflare). Neuron full text NOT read.
- bioRxiv API details for 10.1101/2025.07.22.666089 (preprint v1, 2025-07-24): JATS XML + PDF fetched and read in full (equations from PDF text)
- Europe PMC REST search by DOI (preprint PPR1055090); title searches for Cichon&Gan, Wilmes&Clopath, Bono&Clopath, Sezener
- Europe PMC fullTextXML PMC10864492 (Baronig): read in full
- Semantic Scholar citations: Neuron DOI "not found"; preprint DOI returned 5 citers; Baronig citers (titles only)
- bioRxiv PDF of Berger&Agnes 2026 (citing paper): grep-read only
- OpenAlex title searches hit the shared daily budget limit, so Europe PMC was used instead.
Not found with these queries: any follow-up applying the Onasch gate to hippocampus / CA3 specifically.

## 1. Onasch, Miehl, Miekus, Gjorgjieva. "Assembly-based computations through contextual dendritic gating of plasticity" (Neuron 2026)
Read level: bioRxiv v1 full text (2025-07-24). The final Neuron text was not reachable and may differ.

Mechanism: each excitatory neuron = LIF soma + D=6 dendritic compartments with AMPA + nonlinear NMDA (NMDA spikes = plateaus). Plasticity is the voltage rule (Clopath 2010; Bono & Clopath 2017) on the DENDRITE voltage, per synapse: LTD if the low-pass dendritic voltage u_- > theta_- = -65 mV at a presynaptic spike; LTP when u_+ > theta_- AND the momentary V_dend > theta_+ = -30 mV (i.e. an NMDA spike). A_LTD = 4 mV^-1 s^-1, A_LTP = 1.4e-3 mV^-2 s^-1, tau_- 15 ms, tau_+ 45 ms. Recurrent w in [0,5]. (Methods, "Homosynaptic plasticity"; the equation glyphs are garbled in the text extraction, constants are verbatim.)

Gate, verbatim (Methods, "Context inhibition"): "Context is implemented as a population of inhibitory neurons, with each inhibitory population connecting to one dendrite of each neuron in the network ... While active, a context neuron generates spikes according to a Poisson distribution with the mean rate rcontext = 400 Hz. The disinhibition of dendrites by the context signal is implemented by setting the firing rates of the respective context neurons to 0 Hz."
Results, Fig 2E,F: "When the context is 'off', the inhibitory input is active, and the inputs targeting this dendrite experience no plasticity. When a given context is 'on', the corresponding inhibitory input is inactive, the dendrite is disinhibited and can be shifted into different plasticity regimes (LTP, LTD or no plasticity) depending on the number of highly active excitatory inputs it receives."

Signal source: EXTERNAL. Contexts C1..C6 "can be switched 'on' one at a time". Interpreted (Discussion) as VIP->SST disinhibition from top-down input: "VIP interneuron input to SSTs provides a substrate for the context signal necessary for learning"; also "could also be interpreted as such an error signal". The network does not compute it.

Locality: branch. One inhibitory population per dendrite; LTP/LTD sign per synapse set by that dendrite's voltage; soma "only minimally" affects plasticity.

Numbers: 400 neurons per area; 20 assemblies x 20 inputs in one context -> "~3/4 of neurons ... became part of an assembly" (Fig 3D). Recall after all 20: early-imprinted assemblies 4-6 Hz and ~10-18 active neurons vs late ~8 Hz and ~20 (Fig 3F). Wrong context (C2) does not reactivate the assembly (Fig 3F,G gray). Overlap: Fig 4A-C, inputs chosen so a C3 assembly shares "a large number of the same neurons" with the C1 assembly, and "previously learned synaptic weights are protected when learning new assemblies by changing context" (Fig 4A bottom). Fig 5: visually overlapping "0"/"O" and "1"/"l" separated in the concept area. Fig 7B/C: assembly-neuron overlap 6.5 / 7.1 (simultaneous association) vs 18.2 / 18.6 (sequential). No overlap-vs-precision curve with a percentage was found in the preprint.

What our model lacks: dendritic branches with NMDA-spike compartments, a per-branch inhibitory population, a source for the context signal.

Could it replace the oracle gate? Partly. A plateau under branch disinhibition only potentiates the open branch, so memory m's plateau only writes inputs landing on m's branch. But the memory-level label is replaced by a context line index C_m (still label-like: which branch is open now) plus a memory-to-branch assignment (set by hand / random projection). Not self-organising. Assemblies there come from feedforward drive.

## 2. Baronig & Legenstein 2024, Front Neurosci 17:1276706 (PMC10864492)
Read level: full text (Europe PMC XML).

Rule (CAL): branch potential u_k = sum_i x_i w_ki (Eq 1); NMDA spike prob p_k = sigma_d(u_k) (Eq 2), s_k ~ Bernoulli(p_k); u_a = sum_k s_k (Eq 4); Ca spike S_Ca = 1 iff u_b >= theta_b AND u_a >= n_Ca (Eq 5). Loss L = u_BP*A + lambda*u_BP*C + kappa*(1-u_BP)*D (Eq 8) with A = max(n_Ca - sum s_k, 0) (Eq 9), C = sum Var(s_k) (Eq 10, clustering), D = sum sigma_d(u_k) (Eq 11, dissociation). Update (Eq 13): dw_kj = eta(w)[ u_BP x_j f(u_k)(1-S_Ca) + lambda u_BP x_j g(u_k)(2 s_k - 1) - kappa (1-u_BP) x_j g(u_k) - lambda_reg u_BP h_j(u_k,w_k) ].
Verbatim: "active synapses at branches with a local NMDA spike are potentiated while others are depressed ... This favors synaptic clusters as stronger clusters are reinforced." (Results 2.2). Discussion: "neurons recruit untuned apical dendritic branches in new contexts in order to associate a new context in a manner that does not interfere with previously learned associations."

Signal source: the "context" is the apical input pattern x_apical itself (binary vector, treated as given top-down input). The plasticity gate is u_BP = Theta(u_b - theta_b), backpropagating basal/somatic activity: a CELL-level binary. No interneurons. No memory label; branch choice emerges from competition (clustering term) and from (1 - S_Ca) stopping potentiation once a Ca spike exists.

Locality: synapse (x_j, w) x branch (u_k, s_k) x cell (u_BP, S_Ca).

Overlap numbers: Results 2.3, experiment 2 (Fig 3C): 400-dim, 40 active, 21 patterns/branches: "up to 40% of active neurons in a pattern were also active in another pattern"; "at most one branch tuned to a pattern and that each branch tuned to at most one pattern". Fig 4 patterns: max overlap 30% (Methods). Patterns rejected if cosine similarity > o_max (Methods 4.7). Experiment 4 (Fig 3E, n_Ca=2): tuned patterns mean apical excitation e_a = 0.92 vs 0.07 for u_BP=0 patterns. Continual learning (Fig 7A, CDFA): test error "6.81% +- 10.54%" (Krotov) / "2.11% +- 6.55%" (Krotov+). Capacity ~ number of branches for n_Ca=1 (Fig 6C, errors rise beyond ~200 classes). The overlap is between top-down apical input patterns, not between recurrent assemblies; no attractor recall tested.

What our model lacks: branches with stochastic NMDA spikes, a somatic-backprop gate, per-branch weight normalisation, spare untuned branches.

Could it replace the oracle? More plausible than Onasch: no external memory index. Inputs co-active in a plateau window cluster on one branch; other branches depress (2s-1 term); a branch that already has a Ca spike stops growing. Residual label-like needs: (i) distinct sparse input patterns per memory (overlap <= ~30-40% by construction), (ii) a cell-level gate (our scheduled plateau plays u_BP), (iii) enough free branches (about one pattern per branch at n_Ca=1).

## Citing papers of Onasch 2026
- Berger & Agnes, bioRxiv 2026-03-31, doi 10.64898/2026.03.27.714865, "Dendritic excitatory-inhibitory balance and branch-specific gating enable selective recall of associative memories". Branch-selective inhibition (NOS neurogliaform, GABA_A-5) gates which memory SET is accessible at RECALL (Fig 3: no gating -> recall fails, gating -> selective recall; Fig 4: overlap o = 0.5 and 0.98; Fig 5: a readout WTA circuit selects the set, "interneuron activity that encodes set identity"). Skimmed only. About recall, not plasticity.
- Miller, Miehl, Doiron, Phys Rev, doi 10.1103/b6tm-8q3d, "Homeostatic plasticity enables stable yet tunable neuronal assemblies" (abstract only).
- bioRxiv 10.64898/2026.04.17.718957 "Local gated-Hebbian learning of deep cerebellar networks with quadratic classification capacity" (title only).
- 10.53053/uysh2937 "How brains prevent 'catastrophic forgetting'" (news piece).
- S2 on the preprint also lists bioRxiv 10.1101/2025.07.11.664448 "Bounds on the computational complexity of neurons due to dendritic morphology".
- Baronig 2024 citers (titles only): serotonergic psychedelics apical hypercontextualisation; intrinsic stabilization of synaptic plasticity; dendritic nonlinearities mitigate communication costs.

## Same-mechanism papers (abstract level only)
- Cichon & Gan 2015 Nature, 10.1038/nature14251 (PMC4476301): "different motor learning tasks induce dendritic Ca2+ spikes on different apical tuft branches ... When somatostatin-expressing interneurons are inactivated, different motor tasks frequently induce Ca2+ spikes on the same branches. On those branches, spines potentiated during one task are depotentiated when they are active seconds before Ca2+ spikes induced by another task." Direct experimental basis (SOM disinhibition = branch-specific anti-interference gate).
- Wilmes & Clopath 2019 Nat Commun, 10.1038/s41467-019-12972-2 (PMC6838080): stimulus-tuned SOM interneurons store rewarded-stimulus info to instruct excitatory changes (point-neuron L2/3 model, not dendritic compartments).
- Bono & Clopath 2017 Nat Commun, 10.1038/s41467-017-00740-z (PMC5615054): the voltage-based dendritic rule Onasch uses.
- Sezener et al 2021 bioRxiv 10.1101/2021.03.10.434756, Dendritic Gated Network: interneurons target dendrites to gate responses + local learning, less forgetting.
- Cited in Onasch Discussion but not retrieved: Barron 2016/2017 (inhibition keeps memories quiescent until context disinhibition), Canto-Bustos 2022, Pi 2013.

## Bottom line for the CA3 oracle gate
Both papers need dendritic branches. Onasch's gate is an externally supplied context line (label-like, hand-set): it makes the oracle explicit but does not remove it. Baronig's rule needs no memory index but a per-branch clustering competition and a cell-level gate; it is the closer candidate to replace "plateau only potentiates inputs from cells that plateaued for the same memory".
