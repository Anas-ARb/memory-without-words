# Kim and Kim 2025, selective inhibition in CA3: research read (2026-11-11)

Method: WebSearch plus WebFetch of HTML only (PMC and PLoS). Nothing downloaded. The fetch tool returns a model-summarised view of the page, not raw text. About 100k of 196k characters of the PMC page were read as Methods/Results and the rest was references and editorial correspondence. Equations came back restated in plain notation and some table columns were garbled. Marks: VERIFIED = read in full-text HTML (section or figure given), ABSTRACT-ONLY = not in the full text I got, NOT FOUND = not in the text I could read.

Citation found on the first query (1 query was enough, no fallback list needed):
Kim G, Kim P (2025). "Selective inhibition in CA3: A mechanism for stable pattern completion through heterosynaptic plasticity." PLoS Comput Biol 21(7): e1013267. DOI 10.1371/journal.pcbi.1013267. PMC12244581. CC BY 4.0.
Query used: "Kim Kim 2025 PLoS Computational Biology CA3 selective inhibition memory recall heterosynaptic plasticity interneurons e1013267".

Important correction to the brief: the paper is NOT a learned-inhibition-in-attractor-memory model in the usual sense. It is a full hippocampal loop (EC, DG, CA3, CA1, deep EC) with theta-phase gating, 16 binary EC inputs, and "engrams" of about 10 excitatory CA3 cells each. Pattern counts are in hundreds, so it is a different regime from a classical Hopfield-style coding-level study.

## 1. Network (VERIFIED, Methods Tables 1 to 3 as summarised)
- Counts: superficial EC 16, deep EC 16; hilus exc 100 / inh 16; GCL exc 800 / inh 400; CA3 exc 2400 / inh 120; CA1 200 (excitatory only). Input: 16 binary EC neurons, each driven at sustained 50 Hz when on.
- Selected connection table (p_conn, W, delay):
  - sEC to CA3 exc: 0.25, 1, plastic, retrieval phase only
  - GCL exc to CA3 exc: 0.0125, 2, 3 ms, encoding phase
  - GCL exc to CA3 inh: 0.025, 2, encoding phase
  - CA3 E to E: 0.25, 1, 5 ms, plastic, retrieval phase
  - CA3 E to I: 0.25, 1, plastic, retrieval phase
  - CA3 I to E: 0.25, 2, fixed, all phases
  - CA3 I to I: 0.167, 0.5, fixed, all phases
  - CA3 E to CA1: 0.5, 0.15, plastic
  - Poisson noise to CA3 exc: 3.5 Hz, W 0.5, retrieval phase (Results, Architecture)
- Neuron: Izhikevich-type with capacitance, C v' = k(v - vr)(v - vt) - u - I_syn; u' = a{b(v - vr) - u}; reset v to c, u to u + d at v >= vpeak. Table 3 (exc / inh): C 80 / 20; k 3 / 1; Vrest -60 / -55; Vth -50 / -40; Vpeak 50 / 25; a 0.01 / 0.15; c -60 / -55; d 10 / 200. Column b was garbled: not reliable.
- Synapse: I_syn = g_AMPA v + g_NMDA B(v) v + g_GABAA (v + 70) + g_GABAB (v + 90). CA3 NMDA:AMPA 5:5, GABAA:GABAB 9:1. tau_AMPA 5 ms, tau_NMDA 30 ms, tau_GABAA 8 ms, tau_GABAB 30 ms. A spike adds w_ij q_ij to a conductance. Total exc and inh input capped (W_Be, W_Bi).
- Initial peak conductance q: 3 nS for fixed connections; 0 nS for plastic ones except CA3 E to I at 0.5 nS (this sets the default global inhibition).
- Time step: NOT FOUND (not in the text I could read, in either the PMC or PLoS page). Check the repository. Software: Python, NumPy.
- Theta structure (Fig 1): two 120 ms phases per cycle. Encoding phase: PP, CA3 recurrent collaterals (except inhibitory), Schaffer collaterals and CA1 to deep EC silenced. Retrieval phase follows.

## 2. What is plastic (VERIFIED, Methods Eq 5 and Table 2)
- One symmetric STDP rule acting on the peak conductance q (not on w): dq = A+ exp(-|dt| / tau+) if pre before post, dq = A- exp(-|dt| / tau-) if post before pre, dt = t_post - t_pre. A+- = 0.2 nS, tau+- = 62.5 ms. Bounds q in [0, 3 nS]. This is potentiation-only (symmetric, no depression).
- Plastic: direct PP to CA3, Schaffer collateral, CA3 E to E, CA3 E to I. So E to E IS plastic, with the same rule.
- E to I is called heterosynaptic: during encoding, DG drives CA3 exc and inh cells, the inhibitory cells silence most excitatory cells, and the surviving excitatory cells form an assembly with co-active interneurons (Results, Fig 2 text). The presynaptic E cell does not itself drive the post cell.
- I to E and I to I: fixed. There is no learned inhibitory-to-excitatory rule. Selectivity comes entirely from which interneurons get strong inputs from which engram cells.
- No separate learning rates per pathway. No explicit normalisation: the authors state that potentiation-only STDP means the network cannot self-normalise; recurrent activity is silent during encoding which bounds growth.

## 3. Training protocol (partly VERIFIED)
- One 120 ms encoding phase per input in the pattern-separation task (VERIFIED, Results). Number of presentations per pattern elsewhere: NOT STATED in the text I read.
- Patterns: 16-bit binary EC vectors (text says "216" meaning 2^16 possible, likely). Capacity runs used 500 engrams, 600+ inputs, and 1,000 patterns for DG tests (Figs 3 to 5).
- Engram size: about 10 excitatory CA3 cells per engram (Fig 5D). Coding level of CA3: 10 / 2400 = about 0.4% (derived, not stated).
- About 85% of CA3 exc neurons encode one or two items (Fig 2). Overlap measure O_ij = n_ij / (n_i + n_j), discrimination = 1 - O_ij.

## 4. Recall test and the headline numbers (VERIFIED, Results Figs 6, 8 to 10)
- Active = firing above 25 Hz in the 120 ms retrieval phase. Success = a single engram dominates and produces the deep EC output. Winners about 80 to 120 Hz over 30 ms, losers below about 10 Hz (Fig 6).
- Cue at 50% overlap with each of two competing engrams, success 80% of trials (Fig 6).
- Equal cue strength, two competitors (Fig 8A to D; 15 pairs x 5 bias levels x 50 trials): global about 60%, selective about 90%. CLAIM CONFIRMED.
- Overlapping engrams (Fig 8E to H; 60 pairs, overlap 0 to 0.3): at 0.1 overlap selective about 70% vs global about 30%. At 0.3 selective falls to about 35%. CLAIM CONFIRMED (values read off figure text, "about").
- Number of competitors (Fig 9; 75 sets, 2 to 6 engrams): selective about 80% falling to about 60%; global about 60% up to three competitors then about 30% at six.
- Engram size (Fig 10; 75 pairs): selective about 80% vs global about 60%.
- Direct PP silencing sharply reduces recall (Fig 7).
- "Cue fraction" in the usual sense (fraction of pattern bits) is not the manipulated variable. They vary cue overlap with each engram and bias between the two competing cues. Graded cues give linear recall with no abrupt switch (Figs 11, 12).

## 5. Controls (VERIFIED, Methods and Discussion)
- Only control: "global" = E to I plasticity switched off, E to I q stays at its 0.5 nS start value ("classical global inhibition still emerges"). Not a strength-matched uniform inhibition control. The text does not state any matching of total inhibitory strength between arms. So the 90 vs 60 gap is selective-vs-default-global, not selective-vs-optimised-uniform. Flag for our use.
- Other controls: PP silenced vs intact (Fig 7); weight matrices for E to E, E to I, I to E to test engram specificity (Fig 5A); graded cue completeness.
- Authors say the global-only results replicate Deco et al. style models.

## 6. Limits the authors state (VERIFIED, Discussion)
- Retrieval rate 80 to 120 Hz vs in vivo 0.3 to 5 Hz.
- Binary theta gating is an abstraction; direct evidence for phase-locked gating is sparse.
- Constant 50 Hz EC drive; simplified feedforward DG, spatial patterns only; CA1 excitatory only.
- Potentiation-only STDP with no homeostatic normalisation; no self-normalising.
- Predictions untested in vivo. Reviewers asked for comparison with Zheng et al. 2022 (error-driven hippocampus).
- Capacity: CA3 does not saturate up to about 600+ inputs and about 200 added engrams (Fig 5C), but this is with about 10 cells per engram.

## 7. Code
- https://github.com/kgt1220/Hippocampus_SNN (README plus a `module` folder, Jupyter notebooks). Licence: none shown, no LICENSE file. Treat as all-rights-reserved: reimplement from the equations, do not copy. Data: Zenodo https://doi.org/10.5281/zenodo.14016721. Article text CC BY 4.0.

## Fit to our model (short, for the reader)
- The mechanism is small: heterosynaptic potentiation-only STDP on E to I with a fixed I to E, and engrams are tiny (about 10 cells). Transfer to a larger-engram CA3 needs a check of how many interneurons each engram recruits (120 I per 2400 E, with p 0.25).
- Retrieval rates are far above physiological, so the effect may depend on high rates. Not tested by the authors.

## Other models with learned or selective inhibition (comparison)
Only abstract or summary level was read for these (search result summaries, not full text). All numbers below are ABSTRACT-ONLY or from my prior knowledge and are marked so; verify before use.

| Model | What is plastic | Rule | Result | Source | Status |
|---|---|---|---|---|---|
| Vogels, Sprekeler, Zenke, Clopath, Gerstner 2011, Science 334:1569 | I to E synapses in rate or spiking E/I network, including memory assemblies | Pair-based iSTDP, symmetric: dw = eta (x_pre y_post - alpha-offset) type, pre and post traces, target rate set by offset (about 5 Hz in the paper, from memory) | Detailed balance of E and I; sparse firing; memory assemblies become indiscernible from background yet reactivate on cue; asynchronous irregular state | https://modeldb.science/143751 (Brian code: https://sources.debian.org/data/main/b/brian/2.9.0-2/examples/frompapers/Vogels_et_al_2011.py ) | ABSTRACT-ONLY for the qualitative claims; rule constants not verified here |
| Barron, Vogels, Behrens, Ramaswami 2017, PNAS 114:6666 (Perspective) | Inhibitory engrams: homeostatic potentiation of I onto cells with raised excitation | Conceptual, uses iSTDP-style homeostasis; no new simulation numbers | Matched "negative image" inhibition; recall by focused disinhibition; habituation and latent memory | https://pmc.ncbi.nlm.nih.gov/articles/PMC5495250 | ABSTRACT-ONLY; a perspective, no recall percentages |
| Mongillo, Rumpel, Loewenstein 2018, Nat Neurosci 21:1463 | Excitatory synapses volatile; inhibitory connectivity carries the memory | Excitatory churn allowed if E/I balance kept; inhibition set to the activity pattern | Inhibitory network stores patterns better than the excitatory one; activity robust to excitatory churn; 2019 correction to two equations (Nat Neurosci 22:2117) | https://doi.org/10.1038/s41593-018-0226-x ; https://www.nature.com/articles/s41593-019-0546-5 | ABSTRACT-ONLY |
| Kim and Kim 2025 (this report) | E to E and E to I (heterosynaptic), I to E fixed | Symmetric potentiation STDP on q, A 0.2 nS, tau 62.5 ms, q max 3 nS | 90 vs 60 (equal cues), 70 vs 30 (0.1 overlap) | https://pmc.ncbi.nlm.nih.gov/articles/PMC12244581/ | VERIFIED |

Not done: a search for further CA3-specific models beyond these (e.g. the Deco-type global inhibition model cited by Kim and Kim, and the Zheng 2022 error-driven hippocampus). Queries run in total: 4 (1 for Kim and Kim plus 3 for the comparison models). "Not found with these 4 queries" applies to any other CA3 selective-inhibition model; no systematic search was made.

## 10-line summary
1. Paper found and read (PMC HTML, about half the page, Methods and Results): Kim and Kim, PLoS CB 21(7) e1013267, PMC12244581.
2. Network: CA3 2400 E and 120 I, 16 binary EC inputs at 50 Hz, Izhikevich neurons, 120 ms encoding and retrieval theta phases; dt NOT FOUND.
3. Plasticity: one potentiation-only symmetric STDP on peak conductance q, A 0.2 nS, tau 62.5 ms, q in [0, 3 nS]; applied to E to E and E to I (heterosynaptic); I to E fixed; no normalisation.
4. Engrams are about 10 E cells (about 0.4% coding level, derived); 500 to 1000 patterns; presentations per pattern not stated.
5. Equal cues: selective about 90% vs global about 60% (Fig 8A to D). CONFIRMED.
6. Overlap 0.1: selective about 70% vs global about 30%; at overlap 0.3 selective about 35% (Fig 8E to H). CONFIRMED.
7. Control "global" = E to I plasticity off with E to I at 0.5 nS; not a strength-matched uniform inhibition control.
8. Stated limits: retrieval 80 to 120 Hz vs 0.3 to 5 Hz in vivo, no self-normalisation, binary theta gating, simplified DG and CA1.
9. Code: github.com/kgt1220/Hippocampus_SNN, no licence shown, so reimplement from equations; data on Zenodo 10.5281/zenodo.14016721.
10. Comparison models (Vogels 2011, Barron 2017, Mongillo 2018) checked at summary level only; their numbers are ABSTRACT-ONLY.
