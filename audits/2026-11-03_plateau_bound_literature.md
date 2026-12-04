# Plateau probability bound: literature check (2026-11-03)

Scope: how plateau (BTSP) probability per cell is set, and how it falls with familiarity or with a growing place representation.
Retrieval: paper-lookup skill. Europe PMC search (REST /search, DOI and author queries) and full text JATS (Europe PMC /fullTextXML; NCBI efetch db=pmc for Priestley). Access date 2026-11-03. No email sent to any service.

Tags: VERIFIED = read in retrieved full text (location given). ABSTRACT-ONLY. NOT VERIFIED.

## 1. Milstein et al. 2021, eLife 10:e73046
"Bidirectional synaptic plasticity rapidly modifies hippocampal representations". DOI 10.7554/eLife.73046, PMID 34882093, PMCID PMC8776257 (full text OA).

| Quantity | Value or equation | Tag, location |
|---|---|---|
| Network | 500 rate-model CA1 cells, each fed by 200 CA3 place cells on a ~185 cm track; run speed 25 cm/s; time step 10 ms | VERIFIED, Methods "Goal-directed spatial learning model" |
| Baseline plateau probability | p_k(t) = p_basal = 0.0075, described as "probability ... of emitting a single dendritic plateau potential in 1 s of running"; used each 10 ms step for biased coin flips (the text does not resolve whether 0.0075 is per step or per second) | VERIFIED, same section |
| Plateau duration, refractory | plateau lasts 300 ms; then 500 ms refractory with p_k(t) = 0 | VERIFIED, same section |
| Rate | R_CA1 of cell k on lap mu is proportional to ramp depolarization minus a 2 mV threshold | VERIFIED, same section |
| Feedback inhibition | Eq. 19: R_INH(t) = lambda * sum_k R_CA1_{mu,k}(t). One inhibitory element. lambda chosen so R_INH = 1 when every CA1 cell has one place field and the fields tile the track uniformly | VERIFIED, Eq. 19 |
| Inhibition-gated probability | Eq. 20: p_k(t) = s(R_INH(t), alpha_basal, beta_basal) if R_INH(t) < alpha_basal; 0 if R_INH(t) >= alpha_basal | VERIFIED, Eq. 20 |
| Target population activity | alpha_basal = 0.5 (normalized population activity); beta_basal = slope of a descending sigmoid with maximum 0.0075 | VERIFIED, text after Eq. 20; Fig. 7B |
| Sigmoid form | Eq. 10: s_hat(x,alpha,beta) = 1/(1+exp(-beta(x-alpha))). Eq. 11: s = (s_hat(x) - s_hat(0)) / (s_hat(1) - s_hat(0)), so s(0)=0, s(1)=1. Defined for q+/q-; Eq. 20 reuses s with a scale to max 0.0075 and a descending slope. Exact scaling and the numeric beta_basal, beta_goal are not in the text (code on GitHub, not checked) | VERIFIED for Eq. 10 to 11; slope values NOT VERIFIED |
| Goal input (EC) | Eq. 21: same form with alpha_goal = 1.0 and max 0.035, applied for 500 ms when the animal crosses the goal | VERIFIED, Eq. 21 |
| Behaviour of the bound | "As neurons increased their activity over time, feedback inhibition increased proportionally and prevented further plasticity"; ~250 of 500 cells got fields after 10 novel laps; ~200/500 stay silent after goal laps; activity stable in familiar laps 21 to 25 | VERIFIED, Results "Functional capabilities of BTSP"; Fig. 7 caption |
| Familiarity term | No explicit novelty or familiarity term. Familiarity effect arises only through R_INH rising as fields form | VERIFIED (absence), Methods |

## 2. Priestley, Bowler, Rolotti, Fusi, Losonczy 2022, Neuron 110(12):1978
"Signatures of rapid plasticity in hippocampal CA1 representations during novel experiences". DOI 10.1016/j.neuron.2022.03.026, PMID 35447088, PMCID PMC9233041 (author manuscript, read via NCBI efetch).

| Quantity | Value or equation | Tag, location |
|---|---|---|
| Plateau probability per lap | Not measured. 2-photon calcium imaging; plateaus inferred from BTSP-like signatures (formation-trial shift and gain) | VERIFIED (absence), Results; STAR Methods |
| New-field accumulation over trials | "decaying roughly exponentially over trials"; exponential fit tau = 3.9 trials (familiar) and tau = 6.4 trials (novel). Familiar accumulation two-fold greater in initial trials and faster decay. Text cites "Fig 1E" for the fit; Fig 1F is the formation-trial histogram (likely a label slip) | VERIFIED, Results "Novel CA1 representations develop rapidly in virtual reality"; Fig. 1F |
| Mean first trial | Simulations use a geometric process with mean 6 trials, "approximately the observed average first trial for place fields during the first exposure to the novel context during Day 1" | VERIFIED, STAR Methods "Simulations of place field accumulation" |
| Fraction BTSP-like fields | "below 40% of all fields" on most days and blocks; "nearly 60% on average" on first novel exposure; decays over the 3-day sequence (mixed-effects model, block and day) | VERIFIED, Results; Fig. 5E |
| Caution | The 60% / under 40% figure is the fraction of new fields classed BTSP-like (K-means on NMF weights), not a per-cell new-field probability | VERIFIED, Results; Fig. 5A, 5E |
| Session design | 130 trials per session, blocks of 40 then 30 trials, 3 m tracks, 3 consecutive days | VERIFIED, Fig. 1C caption |
| Day-wise function | No fitted function or time constant across days | VERIFIED (absence) |

## 3. Grienberger and Magee 2022, Nature 611:554
"Entorhinal cortex directs learning-related changes in CA1 representations". DOI 10.1038/s41586-022-05378-6, PMID 36323779, PMCID PMC9668747 (OA). Author correction DOI 10.1038/s41586-022-05552-w (not read).

| Quantity | Value or equation | Tag, location |
|---|---|---|
| What sets plateau probability | EC3 input to the apical tuft; "EC3 input regulates both the probability and duration of plateau potentials" (cited prior work) | VERIFIED, "Necessity of EC3" |
| Causal test | ArchT inhibition of EC3 near reward removed the CA1 reward over-representation (chi-squared P = 8.82e-19) | VERIFIED, Fig. 3c |
| Model of EC3 | 2000 two-state Markov chains; P01 raised 0.04 to 0.20 for ten steps at a lap position; near reward P01 0.20 to 0.68 in 100 chains | VERIFIED, "EC3 activity pattern"; Ext. Data Fig. 7, 8 |
| Plateau proxy | Each model CA1 cell sums 100 of 2000 chains (5%), minus feedforward inhibition = 0.05 x sum of all 2000; threshold set so 20 to 25% of CA1 cells form new fields per session; plateau probability = threshold crossings in 30 bins / 10,000 cells | VERIFIED, Methods "Computational model" |
| Dwell time | Probability per location scales with dwell time; ~2x at reward from slower running; data ~3x | VERIFIED, "EC3 activity pattern"; Fig. 4g, h |
| Change with learning | New CA1 place cell formation "decreased markedly during the session" while the EC3 profile "remained steady"; EC3 is a target signal, not an error signal | VERIFIED, "Form of EC3 instructive signal"; Fig. 6a (8 sections of 10 laps) |
| Proposed gate | EC3 target excitation compared in the tuft with OLM feedback inhibition carrying CA1 population activity; "excess excitation (mismatch) will increase the probability" of a plateau; plateau probability falls as the representation and the inhibitory feedback rise | VERIFIED as proposal (not measured), Fig. 6c to e caption |
| Field onset | Silent cells gained fields in one lap (mean laps before onset 22.6 +/- 0.7) | VERIFIED, "Role of BTSP"; Fig. 2b |
| Familiarity numbers | No per-lap plateau probability measured; laps to build 33% and 90% of representation faster on day 0 than day 1 (values in figure only) | VERIFIED, Ext. Data Fig. 1 caption; values NOT VERIFIED |

## 4. CA3 (optional)
- Li, Briguglio, Romani, Magee 2024, Cell, DOI 10.1016/j.cell.2024.09.041, PMID 39454575 (preprint PPR667957, DOI 10.1101/2023.05.30.542781): CA3 place fields come from symmetric BTSP at recurrent CA3 synapses; EC input needed to update fields. No familiarity-dependent plateau probability in the abstract. ABSTRACT-ONLY (full text not retrievable: Europe PMC 500).
- No other CA3 evidence on plateau probability falling with familiarity found in a quick Europe PMC search (5 hits). NOT VERIFIED that none exists.

## Implementation options
- (a) Familiarity term, option 1: multiply the per-cell plateau probability by an exponential decay over laps in a context, tau of about 4 to 6 laps (Priestley 2022 field-accumulation fit, tau 3.9 familiar, 6.4 novel), with a floor for baseline turnover (Priestley 2022: under 40% BTSP-like fields persist on later days). Note this tau fits field accumulation, not plateaus directly.
- (a) Familiarity term, option 2: no explicit novelty term; let familiarity emerge from the inhibition gate as fields form (Milstein 2021 Eq. 19 to 20), while the EC drive stays constant (Grienberger and Magee 2022, Fig. 6a: EC3 steady while new-field formation falls). This is the one-process option.
- (b) Inhibition gate: p_k(t) = p_max * descending sigmoid of R_INH, cut to zero at R_INH >= alpha, with R_INH = lambda * summed population rate normalized to 1 at full tiling, alpha = 0.5, p_max = 0.0075, 300 ms plateau, 500 ms refractory (Milstein 2021 Eq. 10, 11, 19, 20). Goal or cue input raises alpha to 1.0 and p_max to 0.035 (Eq. 21). Alternative mechanistic form: plateau when summed EC input (5% of 2000 inputs) minus feedforward inhibition (0.05 x total) crosses a threshold calibrated to 20 to 25% new fields per session, plus OLM feedback of population activity (Grienberger and Magee 2022 Methods; Fig. 6d proposal). Slope values for Milstein's sigmoid need the GitHub code.
