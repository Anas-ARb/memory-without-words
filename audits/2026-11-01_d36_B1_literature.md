# D36 B1 literature pass: p* from printed numbers (2026-11-01)

Scope: text only. No code, results, DEVIATIONS.md or other audits were edited. No email or personal data sent to any
service; no .env or secret read. Inside verbatim quotes, the paper's en dashes are written as "-" or "to" (house rule);
nothing else in a quote is changed.

Tags: **PRINTED** (verbatim in the paper, location and quote given), **DERIVED** (my arithmetic from PRINTED numbers,
shown), **ESTIMATE** (reviewer estimate, not printed). **CARRIED** = PRINTED value verified in an earlier audit
(2026-11-01_d36_final.md Sources table), not re-read in B1.

Full texts read in B1:

| Paper | DOI | PMID | Source read |
|---|---|---|---|
| Priestley, Bowler, Rolotti, Fusi, Losonczy 2022, Neuron 110:1978 | 10.1016/j.neuron.2022.03.026 | 35447088 | PMC9233041 author manuscript, full text (main text + STAR Methods). Supplement PDF NOT readable (PMC proof-of-work wall; Cell supplement 403) |
| Bittner et al. 2015, Nat Neurosci 18:1133 | 10.1038/nn.4062 | 26167906 | PMC4888374 full text |
| Grienberger and Magee 2022, Nature 611:554 | 10.1038/s41586-022-05378-6 | 36323779 | PMC9668747 full text incl. Methods, ED legends |
| Milstein et al. 2021, eLife 10:e73046 | 10.7554/eLife.73046 | 34882093 | PMC8776257 full text |
| Sheffield, Adoff, Dombeck 2017, Neuron 96:490 | 10.1016/j.neuron.2017.09.029 | 29024668 | PMC5642299 full text |
| Dong, Madar, Sheffield 2021, Nat Commun 12:2977 | 10.1038/s41467-021-23260-3 | 34016996 | PMC8137926 full text |
| Li, Briguglio, Romani, Magee 2024, Cell ("Mechanisms of memory-supporting neuronal dynamics in hippocampal area CA3") | 10.1016/j.cell.2024.09.041 | 39454575 | bioRxiv v1 10.1101/2023.05.30.542781 main text only (Cell version and supplement not read) |
| Wu and Maass 2025, Nat Commun 16:342 ("A simple model for Behavioral Time Scale Synaptic Plasticity (BTSP) provides content addressable memory with binary synapses and one-shot learning") | 10.1038/s41467-024-55563-6 | 39747916 (correction 39880810) | PMC11695864 full text |
| Guzman, Schlogl, Frotscher, Jonas 2016, Science 353:1117 | 10.1126/science.aaf1836 | **27609885** (the brief's 27561811 is a curcumin/liver paper) | ISTA repository accepted manuscript + supplement PDF |

---

## 1. Priestley et al. 2022: printed numbers and the owner's list

### 1.1 Printed numbers

| # | Quantity | Value | Tag | Location and quote |
|---|---|---|---|---|
| P1 | Session structure | 130 trials; first block 40, then 30 per block; 3 m track; 2 s ITI | PRINTED | Fig 1C legend: "Each session consisted of 130 trials, alternating in blocks between a familiar (grey) or novel (orange) context (40 trials for the first block, then 30 trials per block)." |
| P2 | Neurons per session | 391 +/- 39, 35 sessions, 12 experiments, 6 mice | PRINTED | Results, first section: "an average of 391±39 CA1 neurons per session (35 sessions from 12 experiments ...)" |
| P3 | Accumulation time constants | tau 3.9 familiar, 6.4 novel (trials) | PRINTED | Results, "Novel CA1 representations develop rapidly": "( τ = 3.9 in Familiar and τ = 6.4 in Novel for exponential decay fit to Fig 1E )". The fitted histogram is Fig 1F (formation-trial histogram, Day 1 first blocks); the text's "Fig 1E" is a figure-label slip |
| P4 | Familiar vs novel early accumulation | familiar two-fold greater initially | PRINTED | Same paragraph: "Gross place field accumulation in the familiar context was two-fold greater in the initial trials and decayed faster compared to the novel context" |
| P5 | Mean formation trial, first novel exposure | about 6 trials; geometric | PRINTED | STAR Methods, "Simulations of place field accumulation": "Fields accumulated over 30 trials according to a geometric process with mean 6, which is approximately the observed average first trial for place fields during the first exposure to the novel context during Day 1" |
| P6 | Simulation place-field probability | 0.2 per neuron | PRINTED (simulation parameter, not a measurement) | Same section: "each neuron had a 0.2 probability of acquiring a place field" |
| P7 | BTSP-like share of fields | below 40% on most days and blocks; nearly 60% on first novel exposure | PRINTED | Results, "Place fields show experience-dependent expression ...": "On most days and trial blocks, the fraction of BTSP-like fields was below 40% of all fields, but on the first exposure to the novel context, this increased to nearly 60% on average ( Figure 5E )" |
| P8 | Place-coding fraction | **no number in main text** | NOT VERIFIED | Results: "We noticed an overall smaller place coding fraction in the novel context, particularly on the first exposures to the environment ( Figure S1B )". The value sits in Fig S1B, which B1 could not open |
| P9 | Overlap of place cells between contexts | < 4% of all place cells | PRINTED | Results: "(< 4% of all place cells)" |
| P10 | Field-detection rule | active within field on at least 15 trials of the block; formation trial = first active trial of the first 5-trial window with 3 or more active trials | PRINTED | STAR Methods, "Place field detection": "the neuron is active within the bounds of the place field on at least 15 trials"; "Formation trial": "the first window of 5 trials where the neuron was active within the place field boundaries on at least 3 of those trials" |
| P11 | Formation trial is not proof of plasticity | | PRINTED | Results: "this is not meant to imply that all fields form through ongoing plasticity (i.e. many likely appear simply due to prior learning)" |

### 1.2 Owner's printed list: verdict

| Owner item | B1 verdict |
|---|---|
| "<40% BTSP-like fields (about 60% first novel exposure)" | **PRINTED, confirmed** (P7) |
| "field accumulation tau 3.9 laps familiar and 6.4 novel" | **PRINTED, confirmed** (P3). Unit is trials (one trial = one 3 m lap) |
| "place-coding fraction 0.13 to 0.27" | **NOT VERIFIED in B1.** Not in the main text or Methods; the only pointer is Fig S1B (P8), which B1 could not open. It may be a reading of the S1B axis. Printed substitutes for the same role: Priestley's simulation 0.2 (P6), Sheffield 2017 0.24 +/- 0.04 (S5), Grienberger and Magee 20 to 25% (G3) |
| 0.015 per first novel lap; about 0.08 per 30-lap block | **ESTIMATE** (reviewer's, from the data; not printed). Owner's correction is right |

### 1.3 Caveats that bear on any hazard read from Priestley

- C1. The 15-active-trial rule (P10) means that, in a 30-trial block, a field first active after about trial 16 cannot
  pass detection. The formation-trial histogram is therefore truncated on the right. Mean 6 and tau 6.4 are biased toward
  a faster hazard than an untruncated process would show (direction DERIVED from P1 and P10; size not printed).
- C2. "Formation trial" is first stable firing, not a measured plateau (P11). Only the BTSP-like share (P7) separates
  plausible plateau-formed fields from "Other" fields, which include fields recalled from prior learning.
- C3. BTSP-like share is per block, not per lap. Using it per lap assumes the share does not depend on formation lap.
  The paper does not test this.

---

## 2. Derivation of p* from printed numbers

Definitions. h = per-lap probability of first field formation for a cell that has not yet formed one. p* = per-lap
probability of a BTSP-like (plateau-formed) field. The own-event window is taken as one lap (about 5 s, D36's
ASSUMPTION; a Priestley lap is 3 m plus a 2 s ITI).

### 2.1 Denominator (b): cells that eventually code (the model's ensemble)

A geometric formation-trial distribution has P(first at lap n) = h (1 - h)^(n-1), so the histogram decays as
exp(-n/tau) with 1 - h = exp(-1/tau). The hazard h is **constant** for this denominator.

| Quantity | Arithmetic | Value | Tag |
|---|---|---|---|
| h, novel first exposure, from mean 6 (P5) | 1/6 | 0.167 | DERIVED |
| h, novel, from tau 6.4 (P3) | 1 - exp(-1/6.4) = 1 - exp(-0.15625) = 1 - 0.8553 | 0.145 | DERIVED |
| h, familiar, from tau 3.9 (P3) | 1 - exp(-1/3.9) = 1 - exp(-0.2564) = 1 - 0.7738 | 0.226 | DERIVED |
| p*, first novel exposure (h x 0.6, P7) | 0.145 x 0.6 ; 0.167 x 0.6 | **0.087 ; 0.100** | DERIVED |
| p*, later blocks, novel tau (h x <0.4) | 0.145 x 0.4 | < 0.058 | DERIVED (upper bound) |
| p*, familiar context (h x <0.4) | 0.226 x 0.4 | < 0.090 (but most familiar fields are recalled, C2) | DERIVED (upper bound) |
| Coders formed by lap 30 (novel) | 1 - 0.8553^30 = 1 - exp(-4.69) | 0.991 | DERIVED |
| BTSP-formed share of coders per block | 0.6 x 0.991 | 0.59 | DERIVED |

**Competing-exit point (important for the model).** In the data each coder forms once, at total hazard h = 0.145, and
60% of formations are BTSP-like. So a not-yet-formed coder has a BTSP formation probability of 0.6h = 0.087 per lap,
**and** a non-BTSP exit of 0.4h = 0.058 per lap. If the model has no non-BTSP route and simply applies 0.087 per lap
for 30 laps, it gets 1 - 0.913^30 = 1 - exp(30 x ln 0.913) = 1 - exp(-2.73) = 0.935 of the ensemble BTSP-formed
(DERIVED). That overshoots the printed 0.6. Three self-consistent ways to match it (all DERIVED):

- (i) hazard 0.087 per lap plus a competing non-BTSP exit at 0.058 per lap (keeps tau 6.4 and the 0.6 share);
- (ii) 60% of ensemble cells BTSP-eligible at h = 0.145 per lap, the other 40% never plateau (keeps tau 6.4 and the 0.6 share);
- (iii) one constant h' for all cells so that 1 - (1 - h')^30 = 0.6, giving h' = 1 - 0.4^(1/30) = 1 - exp(-0.9163/30)
  = 0.030 per lap. This matches the block share but **breaks tau** (untruncated mean about 1/0.030 = 33 laps vs the
  printed 6).

### 2.2 Denominator (a): all imaged cells

Per-lap first-formation probability at lap n = f h (1 - h)^(n-1). Here f is the fraction of cells that code. This
**decays** with n, because the pool of future coders drains, not because the single-cell hazard changes. Printed f
values: 0.2 (P6, simulation), 0.24 +/- 0.04 of active cells (Sheffield, S5), 0.20 to 0.25 of all CA1 (Grienberger
and Magee, G3).

| Quantity | Arithmetic | Value | Tag |
|---|---|---|---|
| Lap 1 all-cell formation | f h = 0.20 x 0.145 to 0.25 x 0.167 | 0.029 to 0.042 | DERIVED |
| Lap 1 all-cell BTSP-like formation | x 0.6 | **0.017 to 0.025** | DERIVED |
| Per 30-lap block, BTSP-like, first novel exposure | 0.6 f x 0.991 = 0.6 x 0.20 x 0.991 to 0.6 x 0.25 x 0.991 | **0.119 to 0.149** | DERIVED |
| Per 30-lap block, BTSP-like, later blocks | < 0.4 f x 0.991 | < 0.079 to < 0.099 | DERIVED |

### 2.3 Do the reviewer's estimates fit a decaying hazard?

- Sum over a 30-lap block, n = 0 to 29: sum of exp(-n/6.4) = (1 - exp(-30/6.4)) / (1 - exp(-1/6.4)) = (1 - 0.0092) /
  0.1447 = 6.85. So 0.015 x 6.85 = **0.103**. With n = 1 to 30: 6.85 x 0.8553 = 5.86, so 0.015 x 5.86 = **0.088**
  (DERIVED).
- So the reviewer's 0.015 per first novel lap (ESTIMATE) and "about 0.08 to 0.10 per block" (ESTIMATE) are mutually
  consistent under the decaying all-cell form of 2.2. They correspond to denominator (a), with an implied BTSP-formed
  block fraction of about 0.09 to 0.10. That implies f = 0.10 / 0.6 = 0.17 (DERIVED). This sits inside the owner's
  0.13 to 0.27 (NOT VERIFIED) and a little below the printed 0.20 to 0.25 from other papers. With printed f = 0.20 to
  0.25 the lap-1 value is 0.017 to 0.025 rather than 0.015.
- A **constant** all-cell 0.08 per block (the arm-B audit's alternative) is not what the data show. In the data the
  all-cell rate drains within a block (2.2), and the per-coder rate is the constant one (2.1).

---

## 3. Cross-checks: other printed per-lap or per-trial rates

| # | Paper | Quantity | Value | Tag | Location and quote |
|---|---|---|---|---|---|
| S1 | Sheffield 2017 | Onset lap in novel env, CA1 | 116/279 on lap 1, 35/279 on lap 2, 128/279 later | PRINTED | Results, Fig 1F1: "116/279 place fields appeared on the first lap in N, 35/279 had a place field onset lap of 2; and 128/279 had a place field onset lap greater than lap 2" |
| S2 | Sheffield 2017 | Cumulative | 224/279 (80%) within 8 laps; 261/279 (94%) within 16 | PRINTED | Same paragraph: "224/279 (80%) within 8 laps and 261/279 (94%) within 16 laps" |
| S3 | Sheffield 2017 | Hazard among eventual coders, lap 2 | 35/(279 - 116) = 35/163 | 0.215 | DERIVED |
| S4 | Sheffield 2017 | Hazard laps 3 to 8; laps 9 to 16 | Laps 3 to 8: survival 55/128 = 0.430, h = 1 - 0.430^(1/6) = 0.131. Laps 9 to 16: survival 18/55 = 0.327, h = 1 - 0.327^(1/8) = 0.130 | 0.13 (constant) | DERIVED. Matches Priestley's 0.145 |
| S5 | Sheffield 2017 | Fraction of active cells forming fields in N | 0.24 +/- 0.04 (WT); 0.11 +/- 0.05 (NR1 knockdown) | PRINTED | Results, NMDA section: "fraction of place fields that formed from the active cell population in N: 0.24 ± 0.04 SEM in WT controls versus 0.11 ± 0.05 SEM in NR1 knock down" |
| S6 | Sheffield 2017 | Branch-spike prevalence at first in-field firing | mean BSP 0.80 +/- 0.07, n = 17 fields | PRINTED | Results: "n = 17 place fields with branch spikes, mean BSP = 0.80 ± 0.07 SEM" |
| D1 | Dong 2021 | Instant (lap 1) fields | CA1 30%; **CA3 9%**, onset "more uniform" | PRINTED | Results: "a high proportion of instant PFs (30%"; "only 9% of CA3 PFs were instant and the distribution of PF onset lap number was more uniform, indicating CA3 PFs form more gradually than CA1 PFs" |
| D2 | Dong 2021 | Session length in N | at least 35 laps (N1), at least 29 laps (N2) | PRINTED | Methods: "Mice then ran at least 35 laps in N1"; "ran for at least 29 laps" |
| G1 | Grienberger and Magee 2022 | Onset of abrupt fields | mean laps before onset 22.6 +/- 0.7; laps with activity before onset 1.2 +/- 0.07 | PRINTED | Results: "(mean laps before onset: 22.6 ± 0.7; mean laps with activity before onset at field location: 1.2 ± 0.07" |
| G2 | Grienberger and Magee 2022 | Session | 45 to 60 min; Fig 2d sections of 14 to 35 laps (x4) | PRINTED | Methods: "Individual recording sessions lasted between 45 and 60 min"; Fig 2d legend: "session divided into four sections of 14-35 laps" |
| G3 | Grienberger and Magee 2022 | New-field fraction per session | **20 to 25% of total CA1** | PRINTED | Methods (Markov model): "a threshold was set on the basis of the observed fraction of the total CA1 population to generate new place fields during a session (20-25%)" |
| G4 | Grienberger and Magee 2022 | Model plateau proxy | threshold crossings in a 50-lap, 10 s/lap model | PRINTED | Methods: "The fraction of 'CA1 neurons' that crossed the threshold (our proxy for plateau initiation probability)"; ED Fig 7 legend: "50 laps with a single lap duration of 10 s" |
| G5 | Grienberger and Magee 2022 | All-cell new-field rate per lap | Real session: 0.20/140 to 0.25/56 = 0.0014 to 0.0045 per lap (lap count bounded from G2). Model: 0.20/50 to 0.25/50 = 0.004 to 0.005 per lap | 0.0014 to 0.005 | DERIVED |
| G6 | Grienberger and Magee 2022 | Reward-zone plateau increase | about twofold, from dwell time (model) | PRINTED | Results: "the fraction of neurons initiating plateaus at the reward site increases approximately twofold, simply because the animals spend approximately twice the time at this location" |
| M1 | Milstein 2021 | Model basal plateau probability | p_basal = 0.0075 per 1 s of running (maximum, reduced by feedback inhibition) | PRINTED (model parameter) | Methods, network model: "each model CA1 neuron k had a probability p k t = p b a s a l = 0.0075 of emitting a single dendritic plateau potential in 1 s of running" |
| M2 | Milstein 2021 | Goal-region maximum | 0.035, for 500 ms at the goal | PRINTED (model parameter) | Methods: "a descending sigmoid function with a maximum value of 0.035, corresponding to an elevated peak plateau probability" |
| M3 | Milstein 2021 | Plateau 300 ms, refractory 500 ms | | PRINTED | Methods: "it persisted for a fixed duration of 300 ms and was followed by a 500 ms refractory period" |
| M4 | Milstein 2021 | Basal per 5 s window, all cells | 1 - (1 - 0.0075)^5 = 0.037 | DERIVED (upper value; inhibition lowers it as fields fill) |
| L1 | Li et al. 2024 (bioRxiv v1) | CA3 natural long plateaus | 14/185 principal cells; 46/185 with place fields | PRINTED | Results: "we observed in a small fraction of principal cells (14/185) the initiation of long-duration Ca-plateau potentials"; "Approximately one quarter of the principal neurons (46/185) showed spatially localized action potential (AP) firing" |
| L2 | Li et al. 2024 | Per-recording fraction | 14/185 = 0.076 per recording; per-lap rate **not derivable** (recording length per cell not in main text) | DERIVED |
| B17 | Bittner 2017 | Plateau laps per natural field formation | 1.4 +/- 0.22 (n = 7) | CARRIED (d36_final.md Sources) |

Reading of the cross-checks:
- Constant per-coder hazard about 0.13 to 0.15 per lap is printed-supported twice: Priestley tau (0.145) and Sheffield
  laps 3 to 16 (0.13). Both are CA1, novel VR.
- CA3 is slower to form than CA1. Only 9% of CA3 fields are instant (D1), against 30% (Dong) or 42% (116/279,
  Sheffield) in CA1. D36 models CA3 ensemble cells, so a CA1-derived hazard is an upper side for CA3. The first-window
  probability for eventual CA3 coders is 0.09 (D1, PRINTED as 9%). This is not separated into plateau and
  non-plateau.
- All-cell per-lap rates without conditioning on coders: 0.0014 to 0.005 (G5) and 0.037 per 5 s (M4, model maximum).
  These match the all-cell scale of 2.2 after its first laps, not the per-coder 0.087.

---

## 4. Bittner 2015: basis of the "about 2x" input modulation

| # | Quantity | Value | Tag | Location and quote |
|---|---|---|---|---|
| B1 | EC3 inhibition (Arch), plateau probability | 3.8 +/- 0.8 vs 1.7 +/- 0.5 plateaus per 100 AP, N = 8 | PRINTED | Results, "Experimental reduction of EC3 input": "significantly reduced plateau probability and normalized duration by ~50% (nolight vs light: prob. 3.8 ± 0.8 vs 1.7 ± 0.5 plateau/100AP; duration; 63.4 ± 6.8 vs 27.8 ± 6.0 ms/100AP; N=8 neurons" |
| B2 | Size of the input cut | about 30% EPSP area (slice) | PRINTED | Same section: "A similar manipulation reduced synaptically evoked EPSP area ~30% in hippocampal brain slices" |
| B3 | Firing also fell | ramp and peak rate "slightly, but significantly" reduced | PRINTED | Same section: "The ramp amplitude and peak firing rates were also slightly, but significantly, reduced by this modest decrease in EC3 input" |
| B4 | Theta-phase manipulation | 4.1 +/- 1.2 vs 1.3 +/- 0.4 per 100 AP | PRINTED | Results (Fig 2i): "(prob. 4.1 ± 1.2 plateau/100AP ...)" vs "(prob. 1.3 ± 0.4 plateau/100AP" |
| B5 | In vitro pathway test | tuft Ca area: 600 pA alone 50 +/- 11; +EC 151 +/- 16; +CA3 60 +/- 10 dF/F ms | PRINTED | Results, "The role of EC3 and CA3 pathways": "(600 pA alone, 50 ± 11 ΔF/F ms; +EC, 151 ± 16 ΔF/F ms"; "(600 pA alone, 50 ± 11 ΔF/F ms; +CA3, 60 ± 10 ΔF/F ms" |
| B6 | In-field plateau laps (gain plateaus, familiar track) | 78 laps with, 141 without, 17 neurons: 78/219 = 0.36 | PRINTED counts (Fig 4 legend: "78 laps with plateau, N=5754 APs, 141 laps without plateau, from 17 neurons"); ratio DERIVED |

Mapping to "about 2x" (all DERIVED):
- Central ratio: 3.8 / 1.7 = **2.24**. The paper prints "~50%" (that is, 1 / 0.5 = 2).
- Crude SEM bounds: (3.8 - 0.8)/(1.7 + 0.5) = 1.36 to (3.8 + 0.8)/(1.7 - 0.5) = 3.83.
- The unit is per 100 AP. Because firing also fell under light (B3), the per-lap or per-pass factor is **at least**
  2.24. Its exact value is not printed.
- The manipulation removed only part of the input (about 30% EPSP area, B2). So "2x" is the effect of a partial cut in
  own EC3 drive. Full presence vs absence of own input is larger. B5 gives 151/50 = 3.0x for EC added in vitro, and
  CA3 alone gives 60/50 = 1.2x, not significant.
- Input timing matters as much as amount: 4.1 / 1.3 = 3.2x for the theta-phase shift (B4).
- For D36: a stochastic plateau rate multiplied by about 2 (central 2.2, range about 1.4 to 3.8) when the cell's own
  input is present vs reduced is PRINTED-supported. Per-lap scaling and a hard AND gate are not.

---

## 5. Wu and Maass 2025

| # | Quantity | Value | Tag | Location and quote |
|---|---|---|---|---|
| W1 | Per-item plateau probability | f_q = 0.005 | PRINTED | Results, Fig 2 legend: "values of f q that are substantially larger than the experimentally found value 0.005 lead to strongly increasing sizes of memory traces" |
| W2 | Its source | 0.0005 per s x 10 s window | PRINTED | Results: "According to Fig. 4 g of ref. 6 , the rate of generation of plateau potentials in a CA1 neuron is around 0.0005 per second. But since the plasticity window that it opens has a duration of 10s, presynaptic input that arrives at a random time point has a probability of 0.005 of falling into a plasticity window." Ref 6 = Grienberger and Magee 2022 |
| W3 | Gate on postsynaptic drive | **none** | PRINTED | Intro: "BTSP does not depend on the firing of the postsynaptic neuron"; Results: "CA1 neurons receive during learning of a new input pattern x independently with probability f q a plateau potential"; "an independent and time-invariant stochastic process" |
| W4 | Rule detail | weight change applied with probability 0.5 inside the -6 to 4 s window; "core BTSP" drops the 0.5 and halves the plateau probability instead | PRINTED | Results: "its synaptic weights are increased with probability 0.5"; "deleting the dependence of weight updates on a stochastic events that occur with probability 0.5, and simultaneously reducing the probability of a plateau potential by this factor 0.5" |

Findings:
- 0.005 per item with no drive gate: **confirmed** (W1, W3). The owner's OWNER-VERIFIED tag holds.
- Provenance of 0.0005 per s: Grienberger and Magee Fig 4g is a **model** output. Their Methods call it "our proxy for
  plateau initiation probability", and its threshold was **set** so that 20 to 25% of cells cross over a 50-lap,
  10 s/lap simulation (G3, G4). DERIVED check: 0.20 to 0.25 / 510 s = 3.9e-4 to 4.9e-4 per s. This reproduces Wu and
  Maass's 0.0005 per s. So W2's 0.0005 per s is G&M's measured 20 to 25% per session squeezed into a 510 s model
  session. Real sessions last 45 to 60 min (G2), so real-time it is about 0.20/3600 to 0.25/2700 = 5.6e-5 to 9.3e-5
  per s (DERIVED). Per lap, though, the G&M model gives 0.004 to 0.005 (G5), close to Wu and Maass's per-item 0.005.
- Denominator: all memory neurons (all-cell scale, as in 2.2), not ensemble cells. So 0.005 is not comparable to a
  per-ensemble-cell p*. Scaled to a 5 s window: 0.0005 x 5 = 0.0025 (DERIVED).

---

## 6. Guzman et al. 2016: "about 10 own-ensemble inputs per member"

| # | Quantity | Value | Tag | Location and quote |
|---|---|---|---|---|
| Z1 | Connection probability (slice, measured) | 0.92%; 146 of 15,930 pairs | PRINTED | Main text: "connectivity in the CA3 cell network was surprisingly sparse, with a mean connection probability of 0.92%"; "found 146 synaptic connections in 15,930 pairs tested" |
| Z2 | Inputs to reach threshold | 7.3 +/- 1.9 (slice, 50 Hz); 3.3 estimated in vivo | PRINTED | "we estimated that 7.3 ± 1.9 coactive convergent inputs were required to initiate action potentials"; "In the presence of ongoing synaptic activity in vivo, we estimated that 3.3 inputs would be required" |
| Z3 | Model network | N = 330,000; p = 3%; f = 0.001, i.e. 330 active per pattern | PRINTED (model parameters) | "The total number of neurons was 330,000"; "a connection probability (p) of 3% and an activity level (f) of 0.001 (i.e. 330 active neurons per pattern)" |
| Z4 | Lower p in the model | p = 1.5% impaired, p = 1% abolished (random); motifs rescue | PRINTED | "pattern completion was impaired (p = 1.5% ...) or completely abolished (p = 1% ...)" |
| Z5 | Contacts per connection | one putative contact in 58% of connections | PRINTED | "One putative contact per connection was observed in 58% of functionally connected" pairs |

Verdict: **NOT VERIFIED.** No printed figure says "about 10 own-ensemble inputs per member". The number can be
DERIVED only from the **model** parameters: 0.03 x 330 = 9.9. That is probably the origin of the inference. With the
**measured** 0.92%: 0.0092 x 330 = 3.0 per member (DERIVED), about the in vivo threshold estimate of 3.3 (Z2). The
paper's own network fails at random p = 1% (Z4). So "about 10" holds only for the 3% model and is 3.3x the measured
connectivity. Keep NOT VERIFIED.

---

## 7. Recommended p*

All inputs are PRINTED. The recommendation itself is DERIVED.

| Model denominator | p* per own-event window (about one lap) | Range | Basis |
|---|---|---|---|
| **(b) event-responsive ensemble cells that will code (D36's case), first exposure** | **0.09** | **0.06 to 0.10** | 0.145 x 0.6 = 0.087 (tau 6.4 and the 0.6 share); 1/6 x 0.6 = 0.100; low end 0.145 x 0.4 = 0.058 (later exposures, BTSP share < 0.4). Supported by Sheffield 0.13 per-coder hazard and Dong CA3 9% first-lap formation |
| (b), later exposures | < 0.06 | | 0.145 x < 0.4 |
| (b), if every field formation counts as plateau-driven (sensitivity only) | 0.15 | 0.13 to 0.17 | tau 6.4, Sheffield 0.13, mean 6 |
| (a) all cells, first novel lap | 0.02 | 0.017 to 0.025 | f 0.20 to 0.25 x h x 0.6; decays as exp(-(n-1)/6.4) |
| (a) all cells, per 30-lap block | 0.13 (first novel); < 0.08 to 0.10 later | 0.12 to 0.15 | 0.6 f x 0.991 |

Conditions the model must meet to use p* = 0.09 under (b) (from 2.1):
1. The hazard is per **not-yet-formed** cell. A cell plateaus to form once (about 1.4 plateau laps per natural
   formation, B17 CARRIED), then leaves the pool.
2. The model must include the competing non-BTSP exit (0.4h = 0.058 per lap), or restrict BTSP eligibility to 60% of
   the ensemble at h = 0.145. Otherwise 0.087 applied for 30 laps gives 0.935 BTSP-formed vs the printed 0.6.
3. Input dependence: multiply the rate by about 2 (2.24 central, about 1.4 to 3.8) with vs without the cell's own input
   (Bittner 2015 B1). This is not a hard gate. Wu and Maass use no gate at all (W3).
4. All supporting rates are CA1. CA3 forms more gradually (D1). So 0.09 is on the high side for a CA3 ensemble, and the
   0.06 low end is the safer stress value.

Relation to D36's 0.10: 0.10 is reproducible as DERIVED (not PRINTED), only for denominator (b), and only for the first
novel exposure. Its range should be 0.06 to 0.10, not 0.04 to 0.17. The reviewer's 0.015 and 0.08 (ESTIMATE) are the
denominator-(a) form of the same data and do not contradict it.

Open items: Priestley Fig S1B place-coding fraction (0.13 to 0.27) still unread. Li et al. recording lengths
(supplement) would give a CA3 per-lap natural plateau rate. The Grienberger and Magee real lap count per session is
not in the text.
