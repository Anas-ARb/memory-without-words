# Redistribution literature step (2026-11-03)

Question: the model's CA3 firing piles onto fewer cells over 4 days (p95/p5 85 to 92 vs hc-3 median 16.8, max 58.1; top 1% of cells carry 22 to 27% of spikes; ensemble/other rate ratio 1.1 to 2.0). Only BTSP on EC to CA3 (set 1) is on. What keeps real rate distributions stable, and what limits BTSP piling?

Method: paper-lookup skill. Records from Europe PMC REST search (resultType=core) for DOI, PMID and abstract. Full text from NCBI PMC eFetch (JATS) or the PMC BioC API, parsed with the skill's jats_to_text.py. Europe PMC fullTextXML returned HTTP 500 for every paper tried on 2026-11-03. No email was sent to any service. Access date 2026-11-03.

Tags: VERIFIED = number read in retrieved full text. ABSTRACT-ONLY = only the abstract was retrieved. NOT VERIFIED = not found in any retrieved text.

## A. What keeps CA3 (and CA1) rate distributions stable across days

| Source | What was measured | Number | Tag |
|---|---|---|---|
| Karlsson and Frank 2008, J Neurosci. DOI 10.1523/jneurosci.4261-08.2008, PMID 19109508, PMC2632980 | CA3 vs CA1 population rate and active fraction over 5 to 6 days of novel to familiar tracks (tetrodes, n = 984 CA3, 708 CA1 cells) | CA3 population rate flat, about 0.3 Hz on all exposure days (regression n.s.). CA3 active fraction (mean > 0.1 Hz) constant: 29%, 31%, 30% over three novelty blocks. CA3 peak-rate distribution "changed only slightly". CA1 doubles spikes in novelty, then declines; cells with initial peak above about 12 Hz enhanced, lower ones suppressed. Authors: CA3 fields "largely stable" after 20 to 30 min | VERIFIED (BioC full text). Caveat: cells not tracked across days, so this is distribution stability, not per-cell stability |
| Mizuseki and Buzsaki 2013, Cell Rep. DOI 10.1016/j.celrep.2013.07.039, PMID 23994479, PMC3804159 | Lognormal rate distributions and per-cell log-rate correlations across states, mazes, novelty (962 CA3, 3541 CA1 cells) | Mean rates span about 3 orders of magnitude (0.001 to 10 Hz). CA1 RUN: 13.3% of cells give 50% of spikes; 70.4% below 1 Hz. CA3 log-rate r: SWS vs REM 0.82, RUN vs IMM 0.89, REM vs RUN 0.60, maze A vs B 0.57 to 0.59, SWS before vs RUN 0.59, after 0.61 (familiar), 0.59 and 0.65 (novel). CA1 familiar vs novel r = 0.68. 8.4% of CA3 cells (4.6% CA1) keep 10 Hz or more in field | VERIFIED (PMC full text). Within one day only; authors note cells across days were clustered separately |
| Mankin et al. 2012, PNAS. DOI 10.1073/pnas.1214107109, PMID 23132944, PMC3511087 | CA3 vs CA1 ensemble similarity over hours to days | CA3 patterns "highly reproducible, irrespective of the time interval"; CA1 decorrelates with time. No numbers in abstract | ABSTRACT-ONLY (PMC body withheld by publisher) |
| Mankin et al. 2015, Neuron. DOI 10.1016/j.neuron.2014.12.001, PMID 25569350 | CA2 vs CA1/CA3 change over time | CA2 changes over hours to days more than between contexts | ABSTRACT-ONLY |
| Leutgeb et al. 2004, Science. DOI 10.1126/science.1100265, PMID 15272123 | CA3 vs CA1 ensemble codes across rooms | CA3 uses distinct cell subsets per room; ensemble develops slower in CA3 than CA1 | ABSTRACT-ONLY |
| Leutgeb et al. 2005, Science. DOI 10.1126/science.1114037, PMID 16040709 | Rate remapping | Rates of active cells vary "often over more than an order of magnitude" with constant firing location | ABSTRACT-ONLY |
| Alme et al. 2014, PNAS. DOI 10.1073/pnas.1421056111, PMID 25489089, PMC4284589 | CA3 maps in 11 rooms | Repeated tests in same room "highly correlated"; about 30 active cells per animal; minimal overlap across rooms | ABSTRACT-ONLY (PMC body withheld) |
| Dong et al. 2021, Nat Commun. DOI 10.1038/s41467-021-23260-3, PMID 34016996, PMC8137926 | 2-photon CA3 vs CA1 place fields, day 1 vs day 2 | Spatial correlation day 1 to day 2: CA3 0.70 +/- 0.04, CA1 0.49 +/- 0.02. Only 9% of CA3 fields instant; CA3 fields form gradually | VERIFIED (spatial maps, not rates) |
| Hainmueller and Bartos 2018, Nature. DOI 10.1038/s41586-018-0191-2, PMID 29875406 | Multi-day imaging, all subfields | CA1 to CA3 representations "continuously changing"; DG stable over days | ABSTRACT-ONLY |
| Ziv et al. 2013, Nat Neurosci. DOI 10.1038/nn.3329, PMID 23396101 | CA1 over weeks (CA3 missing) | About 15 to 25% overlap of active cells between any two days | ABSTRACT-ONLY (CA1) |
| Grosmark and Buzsaki 2016, Science. DOI 10.1126/science.aad1935, PMID 27013730 | Fast vs slow firing CA1 cells (CA3 missing) | Fast-firing subset rigid across sleep, experience, sleep; slow-firing subset is the plastic one that gains place specificity | ABSTRACT-ONLY (CA1) |
| Hengen et al. 2016, Cell. DOI 10.1016/j.cell.2016.01.046, PMID 26997481, PMC4809041 | Firing-rate homeostasis in visual cortex (not hippocampus) | Rates return to a cell-autonomous set point "over the next several days", to within about 15% of baseline from 6 days earlier; rebound during wake, suppressed in sleep | VERIFIED (V1, not hippocampus) |
| Turrigiano et al. 1998, Nature. DOI 10.1038/36103, PMID 9495341 | Synaptic scaling in culture | Rates return near control over 48 h; scaling multiplicative ("in proportion to its initial strength") | ABSTRACT-ONLY (culture, cortex) |
| Desai et al. 1999, Nat Neurosci. DOI 10.1038/9165, PMID 10448215 | Intrinsic excitability homeostasis | 2 days of activity block raised current-to-rate gain | ABSTRACT-ONLY (culture, cortex) |
| Ibata et al. 2008, Neuron. DOI 10.1016/j.neuron.2008.02.031, PMID 18367083 | Scaling driven by the cell's own firing | Triggered by block of postsynaptic firing via somatic Ca and CaMKIV; cell-autonomous. Time constant not in abstract | ABSTRACT-ONLY |
| Buzsaki and Mizuseki 2014, Nat Rev Neurosci. DOI 10.1038/nrn3687, PMID 24569488 | Review of skewed distributions | Qualitative only | ABSTRACT-ONLY |

Key comparison: real CA1 needs 13.3% of cells for 50% of spikes (VERIFIED). The model needs 1% of cells for 22 to 27%. No retrieved paper gives a CA3 top-1% share, so a direct match is NOT VERIFIED.

### Implications for the model (hypotheses)

- H-A1. Real CA3 keeps its rate distribution flat across 5 to 6 days (about 0.3 Hz, about 30% active) while learning is still on. So the target is "learning without drift of the distribution". The model's drift is not a normal feature of familiarization.
- H-A2. Per-cell log rates in CA3 correlate at r about 0.6 to 0.9 across states and environments within a day. A cell's rate rank looks like a fixed property (intrinsic or wiring), not something BTSP rewrites. A test: correlate each model cell's day-1 and day-4 log rates; real-like within-day values are 0.57 to 0.89.
- H-A3. A cell-autonomous homeostat (scaling or intrinsic gain) acts over about 2 to 6 days in cortex. That is the same time scale as the model's 4-day drift. A slow multiplicative set-point term per cell may be the missing sink. Hippocampal time constants were NOT VERIFIED.
- H-A4. Real plasticity seems to land on the slow-firing majority (Grosmark 2016, CA1, abstract-only), not on the already fast cells. In the model, BTSP may be landing on the already strong cells instead.

## B. What limits BTSP from piling potentiation onto the same cells

| Source | What was measured | Number | Tag |
|---|---|---|---|
| Li et al. 2024, Cell 187:6804. DOI 10.1016/j.cell.2024.09.041, PMID 39454575 | CA3 Vm recordings and optogenetics in mice | CA3 place fields come from a symmetric BTSP at recurrent CA3 to CA3 synapses, not at DG synapses. EC input (not DG) is needed to update activity with movement. Model: BTSP plus external updating input gives attractor dynamics | ABSTRACT-ONLY. Rule shape, weight dependence, cap, plateau rate: to verify from owner PDF (STAR Methods) |
| Bittner et al. 2017, Science. DOI 10.1126/science.aan3846, PMID 28883072, PMC7289271 | CA1 BTSP in vivo and slice | Single-trial field formation; 5 pairings in slice give large potentiation with asymmetric seconds-long window | ABSTRACT-ONLY (PMC copy has only supplement stub) |
| Milstein et al. 2021, eLife. DOI 10.7554/elife.73046, PMID 34882093, PMC8776257 | Bidirectional BTSP in CA1 | Rule: dW/dt = (Wmax - W) k+ q+(ET x IS) - W k- q-(ET x IS); potentiation goes to zero near Wmax, depression to zero near 0; equilibrium Weq = Wmax K+ dQ+ / (K+ dQ+ + k- dQ-). Weak inputs potentiate, strong inputs depress. Depression window about +/-2 to +/-6 s from the plateau. Direction does not depend on postsynaptic Vm or spiking. Authors call BTSP "inherently stable". Depression may be slower than potentiation | VERIFIED (PMC full text) |
| Milstein et al. 2021, network model (same paper) | Plateau gating in a 500-cell rate model | Plateau probability is a falling sigmoid of a global feedback-inhibition term; goes to 0 when normalized population activity reaches target 0.5 (1.0 in goal region). Peak plateau probability 0.0075 per 10 ms step baseline, 0.035 at goal. Plateau lasts 300 ms then 500 ms refractory with probability 0 | VERIFIED as model assumptions, not in vivo measurements |
| Magee and Grienberger 2020, Annu Rev Neurosci. DOI 10.1146/annurev-neuro-090919-022842, PMID 32075520 | Review of plasticity forms | BTSP described as a directed form that drops the Hebbian requirement. No numbers | ABSTRACT-ONLY |
| Grienberger and Magee 2022, Nature. DOI 10.1038/s41586-022-05378-6, PMID 36323779, PMC9668747 | EC3 instructive signal for CA1 BTSP | EC3 input sets plateau probability. Proposed form: EC3 target stays stable while plateau probability falls as the CA1 representation and its inhibitory feedback grow. Excess excitation (mismatch) raises plateau probability | VERIFIED (qualitative; no plateau rate number found) |
| Priestley et al. 2022, Neuron. DOI 10.1016/j.neuron.2022.03.026, PMID 35447088, PMC9233041 | BTSP signatures in CA1 over 3 days of novel vs familiar | BTSP-like fields below 40% of fields on most days and blocks, nearly 60% on first novel exposure, decaying over the 3 days. New-field accumulation decays exponentially over trials: tau 3.9 trials familiar, 6.4 novel | VERIFIED (CA1) |
| Sheffield et al. 2017, Neuron. DOI 10.1016/j.neuron.2017.09.029, PMID 29024668, PMC5642299 | Dendritic Ca events at field formation | Widespread dendritic events at field onset decrease with experience in the novel environment, likely helped by reduced dendritic inhibition early | ABSTRACT-ONLY for the inhibition claim; decrease within session VERIFIED |
| Rolotti et al. 2022, Neuron. DOI 10.1016/j.neuron.2021.12.003, PMID 34990571, PMC8897257 | Optogenetic field induction vs co-activation density in CA1 | Induction fails at high co-activation due to recurrent inhibition; cells with co-activated near neighbors less likely to form fields (competition via lateral inhibition). 42.6% success with 2p stimulation vs 77.8% widefield. Induced fields kept 24 h: 67% vs 77% natural | VERIFIED (CA1) |
| Milstein et al. 2015, Neuron. DOI 10.1016/j.neuron.2015.08.025, PMID 26402609 | Inhibitory gating of CA1 dendritic complex spikes | Feedforward and feedback inhibition (NPY interneurons) suppress dendritic complex spiking during EC3 and CA3 input comparison | ABSTRACT-ONLY |
| Grienberger et al. 2017, Nat Neurosci. DOI 10.1038/nn.4486, PMID 28114296 | Inhibition in CA1 place cells | Uniform inhibition limits dendritic amplification and out-of-field excitation | ABSTRACT-ONLY |
| Bittner et al. 2015, Nat Neurosci. DOI 10.1038/nn.4062, PMID 26167906 | Plateau initiation | Plateaus need properly timed EC plus CA3 input together | ABSTRACT-ONLY |

Direct answers:
- Weight dependent? Yes in CA1: soft bound (Wmax - W) for potentiation and W for depression (VERIFIED, Milstein 2021). CA3 (Li 2024): to verify from owner PDF.
- Depotentiation? Yes in CA1: strong inputs depress, mostly at about 2 to 6 s from the plateau (VERIFIED).
- Cap? Wmax soft cap plus a stable equilibrium Weq per timing (VERIFIED, model).
- Plateau probability and familiarity? BTSP-like events fall from about 60% to below 40% of new fields over 3 days in CA1 (VERIFIED). Absolute plateau rate in vivo: NOT VERIFIED.
- Refractoriness or competition? 500 ms refractory is a model assumption (VERIFIED as assumption; in vivo NOT VERIFIED). Competition by local inhibition is shown in vivo in CA1 (Rolotti 2022, VERIFIED). Milstein's inhibition gate is global (total activity), not per cell.

### Implications for the model (hypotheses)

- H-B1. If the model's set-1 BTSP potentiates with a hard clip or without a W-dependent depression term, already strong inputs onto active cells keep growing. Milstein's (Wmax - W) and W k- terms make strong synapses depress at each new plateau, which should stop piling. Check the set-1 rule against this equation first.
- H-B2. Li 2024 puts CA3 BTSP on recurrent CA3 to CA3 synapses and gives EC an updating role. The model puts BTSP on EC to CA3 only. The site of plasticity may itself be a mismatch; to verify from owner PDF before any change.
- H-B3. Plateau probability in the model may not fall with familiarity or with the cell's own drive. Real CA1 shows a drop over 3 days and a gate by feedback inhibition. A falling plateau gate (global target activity, as in Milstein 2021 and Grienberger 2022) would limit the total, but not which cells win.
- H-B4. Which cells win may be limited by local lateral inhibition (Rolotti 2022): a cell with active neighbors fails to form a field. If the model's plateau gate ignores local inhibition, the same strong cells may keep winning plateaus.
- H-B5. Combined with H-A3: the weight-dependent rule bounds each synapse, but only a slow per-cell homeostat bounds each cell's total drive. Both may be needed to keep p95/p5 near the hc-3 range (16.8 median).

## Sources that could not be verified

- Galloni et al. (plateau probability or BTSP paper): not searched to a record; NOT VERIFIED.
- Li et al. 2024 STAR Methods (rule shape, weight dependence, caps, plateau rates): to verify from owner PDF.
- Bittner 2017 full text (window time constants, plateau numbers): PMC copy has no body; NOT VERIFIED beyond the abstract.
- Mankin 2012 and Alme 2014 numeric across-day correlations: publisher withheld the PMC body; NOT VERIFIED beyond the abstract.
- Per-cell CA3 firing-rate correlation across days (same tracked cells): no retrieved source gives it; NOT VERIFIED.
- Hippocampal (CA3) homeostatic scaling or intrinsic plasticity time constants in vivo: NOT VERIFIED (only cortex and culture found).
- In vivo plateau refractory period: NOT VERIFIED.
- CA3 top-1% spike share in real data: NOT VERIFIED.

## Addendum (main session, 2026-11-03): checked against the code

- **Hypothesis "the set-1 rule lacks the (Wmax - W) and W-dependent depression terms": REJECTED.** `cpm/circuit_d18.py` `btsp_dw` is Milstein 2021 eq. 1: dt x ((Wmax x w0 - w) x kp x q+(x) - w x km x q-(x)), with btsp_wmax 3.0, kp 2.27, km 0.33, plateau 300 ms (`a0/d36.py` load_cand). Weights are also clipped to [0, wcap]. So the model already has a soft cap and weight-dependent depression.
- **Still open from the literature:** (1) plateau probability in the model does not fall with familiarity (Priestley 2022: about 60% on first exposure, under 40% later, over 3 days [corrected 2026-11-03: that figure is the share of new fields classed BTSP-like (Fig. 5E), not a plateau or new-field probability; Priestley measures new fields accumulating exponentially over trials, tau 3.9 (familiar) to 6.4 (novel) trials]; model: a per-cell stochastic schedule with r_on, not checked for a familiarity term); (2) no local-inhibition competition gating plateaus (Rolotti 2022); (3) no slow per-cell rate homeostat acting (theta is 0 in the base); (4) Li 2024 puts CA3 BTSP on CA3-to-CA3 synapses, the model on EC-to-CA3 (Q6b, owner PDF).
- These feed the diagnostic's "B flat" branch (`audits/2026-11-03_redistribution_diagnostic_proposal.md`).
