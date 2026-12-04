# CA1 BTSP readout of a small CA3 core: literature step (2026-11-03)

Question: can BTSP at CA3 to CA1 synapses, set by one EC3-driven CA1 plateau, bind 2 to 5 active CA3 core cells (about 2 spikes per 300 ms cue each) strongly enough that the CA1 cell later fires from the core alone?

Method: paper-lookup skill. Europe PMC search (resultType lite/core), Europe PMC fullTextXML, NCBI PMC eFetch, NCBI BioC. Full text parsed with jats_to_text.py. No Unpaywall, no email sent. Access date 2026-11-03.

Tags: VERIFIED = read in retrieved full text (section given). ABSTRACT-ONLY = read in the database abstract. NOT VERIFIED = not found in any retrieved text.

## Sources retrieved

| Paper | IDs | Text obtained |
|---|---|---|
| Bittner et al. 2017 Science | PMID 28883072, PMC7289271, doi 10.1126/science.aan3846 | Abstract only. PMC XML holds only a supplementary stub; Europe PMC fullTextXML not parseable; BioC empty |
| Milstein et al. 2021 eLife | PMID 34882093, PMC8776257, doi 10.7554/eLife.73046 | Full text (Europe PMC JATS) |
| Grienberger and Magee 2022 Nature | PMID 36323779, PMC9668747, doi 10.1038/s41586-022-05378-6 | Full text (Europe PMC JATS) |
| Sayer, Friedlander, Redman 1990 J Neurosci | PMID 2319304, PMC6570142, doi 10.1523/JNEUROSCI.10-03-00826.1990 | Abstract only (publisher blocks XML) |
| Magee and Cook 2000 Nat Neurosci | PMID 10966620, doi 10.1038/78800 | Abstract only |
| Losonczy and Magee 2006 Neuron | PMID 16630839, doi 10.1016/j.neuron.2006.03.016 | Abstract only |

## Q1. Bittner et al. 2017

| Quantity | Value | Tag, location |
|---|---|---|
| Single plateau suffices | Place fields "could be produced in vivo in a single trial" | ABSTRACT-ONLY |
| Time window | Inputs arriving "seconds before and after complex spiking"; asymmetric seconds-long time course | ABSTRACT-ONLY |
| Inputs potentiated | Input not coincident with APs or depolarization; slice: 5 pairings of subthreshold presynaptic activity with Ca2+ plateaus gave "large potentiation" | ABSTRACT-ONLY |
| Ramp size (mV) | Not in abstract | NOT VERIFIED |
| Laps or plateaus needed (in vivo) | Not in abstract beyond "single trial" | NOT VERIFIED |
| Identity as CA3 Schaffer inputs | Not stated in abstract | NOT VERIFIED here (Milstein 2021 models them as CA3 place cell inputs, see Q2) |

## Q2. Milstein et al. 2021

| Quantity | Value | Tag, location |
|---|---|---|
| Plateaus used | Usually 5 consecutive laps; large changes "after as few as one plateau"; a single spontaneous plateau can induce plasticity | VERIFIED, Materials and methods (plasticity induction) |
| Ramp change per induction (place cells) | Peak +6.73 +/- 0.73 mV vs -3.89 +/- 0.32 mV, n = 26 inductions | VERIFIED, Results |
| Time window | Bidirectional changes at inputs active up to ~6 s before or after the plateau; potentiation asymmetric (before/after ratio 2.2); depression at +/-2 to 6 s | VERIFIED, Results |
| Plateau size | Dendritic depolarization ~60 mV, assumed to reach all synapses | VERIFIED, Results (model section) |
| Weight rule | dW/dt = (Wmax - W) k+ q+(ET*IS) - W k- q-(ET*IS); weak inputs potentiate, strong depress | VERIFIED, Results and Materials and methods (equation) |
| Weight range | Baseline weight 1; calibration: weights 1 to 2.5 (Gaussian over input place fields) give a 6 mV, 108 cm wide ramp. So about 2.5-fold maximum at the field peak | VERIFIED, Materials [owner ruling 2026-11-03: MODEL-ASSUMPTION, Milstein's calibration choice (Methods, Eq. 7 text), not a measured maximum; fact F0001] and methods (ramp model) |
| Calibration target | 3 laps, one 300 ms plateau per lap, gives an 8 mV peak ramp | VERIFIED, Materials and methods (network model) |
| Number of inputs | 200 CA3 place cell inputs per CA1 cell, peak rate 40 Hz, field width 90 cm; ramp is a weighted sum of all of them | VERIFIED, Materials and methods |
| Firing readout | CA1 output rate proportional to ramp above a 2 mV threshold | VERIFIED, Materials and methods (network model) |
| Co-active inputs needed to fire | No count given; firing is from many summed inputs, not a few | VERIFIED as absent (searched full text) |

## Q3. Grienberger and Magee 2022

| Quantity | Value | Tag, location |
|---|---|---|
| EC3 drives plateaus | EC3 input regulates plateau probability and duration; ArchT inhibition of EC3 axons prevented reward over-representation (chi-squared P = 8.82e-19) | VERIFIED, "Necessity of EC3" and "Summary and conclusions" |
| Single-lap field formation | Silent cells gained fields abruptly in one lap (laps with activity at field before onset 1.2 +/- 0.07) | VERIFIED, "Role of BTSP" |
| BTSP acts at CA3 feedforward inputs | Plateau as local signal driving BTSP at CA3 feedforward inputs (model figure) | VERIFIED, model schematic legend |
| mV of potentiation, CA3 input count | None reported (no mV values in text) | VERIFIED as absent |

## Q4. Unitary EPSP and coincidence needed

| Quantity | Value | Tag, location |
|---|---|---|
| Unitary CA3 to CA1 EPSP | 30 to 665 uV, mean 131 uV (n = 71 pairs); rise 3.9 ms, half-width 19.5 ms; quantal step 278 uV in one pair | ABSTRACT-ONLY, Sayer 1990 |
| Location dependence | Somatic EPSP amplitude roughly independent of synapse site (synaptic conductance rises with distance) | ABSTRACT-ONLY, Magee and Cook 2000 |
| Dendritic spike on oblique branch | ~20 inputs within ~6 ms on one branch | ABSTRACT-ONLY, Losonczy and Magee 2006 |
| Inputs to reach somatic AP threshold | No count found in retrieved texts | NOT VERIFIED |

## Arithmetic (inputs x counts = total)

- Best case after BTSP: 131 uV x 2.5 = ~0.33 mV per CA3 input (Sayer mean x Milstein max fold). [owner ruling 2026-11-03: MODEL-ASSUMPTION, Milstein's calibration choice (Methods, Eq. 7 text), not a measured maximum; fact F0001]
- 5 core cells, all spikes coincident: 5 x 0.33 = ~1.6 mV. 3 cells: ~1.0 mV.
- 2 spikes per 300 ms are ~150 ms apart; EPSP half-width ~20 ms, so the two spikes barely sum.
- Dendritic spike needs ~20 inputs in ~6 ms on one branch: 20 / 5 = 4x more cells than the core, and synchronous.
- Milstein field: 6 to 8 mV ramp comes from ~200 inputs at up to 40 Hz, not from a few.

## Hypotheses

- H1: One plateau cannot let 2 to 5 CA3 core cells fire a CA1 cell. Expected depolarization ~1 to 1.6 mV, below the 2 mV readout threshold in Milstein's model and far below a ~20 input dendritic spike. Predicted: no CA1 spikes from the core alone.
- H2: What would be needed: about 20 or more synchronous, branch-clustered CA3 inputs (Losonczy and Magee), or many more CA3 cells per memory (Milstein uses 200 inputs with broad, high-rate fields), or a CA1 cell already near threshold from other input during recall (for example EC3 or other CA3 cells), so the core only adds the last mV.
- H3: If each model CA3 core cell stands for a population of real CA3 cells, the model weight must be scaled by that count (for example 1 model cell = 10 real cells gives ~3.3 mV each). This scaling is a model choice, not a published value, and should be stated and tested.

## Gaps

- Bittner 2017 full text not retrieved: ramp mV, laps needed and slice potentiation size are NOT VERIFIED.
- Somatic threshold distance (mV) and inputs to fire a CA1 soma were not found in retrieved texts.
