# Research 4 Dec 2026: spike-frequency adaptation (Step 2B) and selective inhibition (option a). Read by a Claude Sonnet agent; every quote came through a page reader (fragments of up to 125 characters); not re-checked against raw pages

## Adaptation (for Step 2B, rest replay without runaway)
- Ecker et al. 2022 eLife 11:e71850 (OPENED via eLife XML): pyramidal AdEx a -0.27 nS, b 206.84 pA, tau_w 84.93 ms (Table 2), "fit to experimental data from our somatic whole-cell recordings". "In our model, adaptation is necessary for sequence replay as it destabilizes a stationary bump of activity." SWRs "are terminated when the replayed sequence reaches either the end or the beginning of the learned trajectory"; "The mechanisms responsible for the termination of SWRs are currently unknown"; the model "lacks some additional mechanisms that contribute to the termination of individual SWRs" (short-term depression or a second interneuron population named).
- Mallory, Widloski, Foster 2025 Science: abstract only (fatigue generates replay and 3 s self-avoidance). Equations and parameters NOT READ.
- Milstein et al. 2023 (CA3 spiking model, PMC9885000): adaptation gives sequences momentum; parameters (Table 1) NOT READ.
- Measured CA3 mAHP / sAHP amplitudes and time constants, ISI adaptation ratio: NOT FOUND in readable sources (Hemond 2008 abstract: 37% regular firing with spike frequency adaptation, 46% delayed onset, 17% bursting; no numbers).
- No source converts AdEx b into a current-based LIF strength. The agent's arithmetic: b / g_leak = 206.84 pA / 4.31 nS = 48 mV per spike in Ecker's cell (rest-to-threshold gap there: theta -24.4 minus rest -75.2 = 50.8 mV).

## Selective inhibition (for option a)
- Kim and Kim 2025 PLoS Comput Biol (PMC12244581, OPENED): CA3 spiking model; "inhibitory neurons never suppress the excitatory neurons within their own engram", built through heterosynaptic plasticity at E-to-I synapses; "selective inhibition substantially enhances recall stability and accuracy compared to global inhibition alone". STDP A+/- 0.2 nS, tau+/- 62.5 ms. The heterosynaptic rule's equation: NOT READ.
- Vogels 2011 iSTDP (Brian2 example code OPENED; paper NOT READ): pre spike w += (Apost - alpha) eta, post spike w += Apre eta; tau_stdp 20 ms, target rate 3 Hz.
- Barron 2017 (abstract): inhibitory engrams via homeostatic potentiation of inhibition onto highly excited cells.
- Experiments: Stefanelli 2016 (DG, SST lateral inhibition controls engram size; abstract summary only); Dovek 2025 (DG: "little evidence" for lateral inhibition by labelled ensembles); van Adrichem 2025 (mPFC, APP/PS1 mice: MORE inhibition onto engram cells). No paper found showing CA3/CA1 engram cells receive less inhibition.

## What this means (agent's reading)
- 2B: adaptation is supported as a replay ingredient, but no source shows it alone bounds runaway events; the first test must be able to say "no". Strength cannot be taken from CA3 measurements (not readable); it is translated from Ecker's fitted model and marked MODEL-ASSUMPTION, tested at a few strengths.
- Option a: one model supports it directly; experimental support is thin and mixed. Needs the Kim and Kim rule (full text) before any design.
