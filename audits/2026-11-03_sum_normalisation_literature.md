# Sum normalisation of EC-to-CA3 BTSP weights: literature check (2026-11-03)

Scope: is strict per-cell weight-sum conservation (multiplicative pull to the initial sum, rate 0.5 per window) supported for hippocampal synapses, especially with BTSP? All sources retrieved through the paper-lookup skill (Europe PMC search and fullTextXML, PMC eFetch), access date 2026-11-03. Full texts parsed with scripts/jats_to_text.py. No email sent to any service. No .env read.

Tags: VERIFIED = read in retrieved full text (section given). ABSTRACT-ONLY = only the database abstract was available. NOT VERIFIED = no text retrieved.

## Q1. Is per-cell total weight conservation supported for hippocampus?

| Source | Finding | Number | Tag |
|---|---|---|---|
| Royer and Pare 2003, Nature, doi:10.1038/nature01530, PMID 12673250 | Intercalated neurons of the AMYGDALA (not hippocampus). Activity-dependent potentiation or depression of particular glutamatergic inputs gives opposite changes at inputs ending at other dendritic sites, so "little change in total synaptic weight occurs, even though the relative strength of inputs is modified". Hetero (not homo) changes blocked by intracellular dialysis of drugs that block Ca2+ release from internal stores. | Abstract says "little change", not zero. Exact percentages, input count, recording duration: not available | ABSTRACT-ONLY (no OA full text) |
| Chistiakova et al. 2014, Neuroscientist, doi:10.1177/1073858414529829, PMID 24727248 | Review: in hippocampus and amygdala, LTP at a set of synapses gives a Mexican-hat profile (weaker LTP nearby, LTD further, no change further still); "the spatial profiles of plastic changes were balanced, so that neither LTP nor LTD induction at activated synapses resulted in net changes of the total synaptic input". Primary refs stripped in the XML; context points to White et al. and Royer and Pare. | No numbers for hippocampus | VERIFIED (section "Synaptic Plasticity: Homosynaptic and Heterosynaptic"), review claim only |
| Chistiakova et al. 2015, Front Comput Neurosci, doi:10.3389/fncom.2015.00089, PMID 26217218 | Normalization (sum or squared sum kept constant, multiplicative or subtractive) is a modelling concept; it "postulates the existence of heterosynaptic plasticity". Hippocampal evidence cited: Lynch et al. (Schaffer LTP with commissural basal LTD) and White et al. Mexican hat. | None | VERIFIED (sections "Modeling perspective", "Introduction", Fig 1 legend) |
| Tong et al. 2021, Cell Rep, doi:10.1016/j.celrep.2021.108693, PMID 33503435 | Schaffer to CA1, clustered spine potentiation: proximal neighbours depress postsynaptically, distal ones potentiate; presynaptic weakening confined to nearby synapses. Sign depends on distance, so not a cell-wide uniform rescale. | Distances not in abstract | ABSTRACT-ONLY |
| Any EC to CA3 or EC to CA1 study of sum conservation | None found. Only EC to CA3 heterosynaptic item found: Eom et al. 2019, J Neurosci, doi:10.1523/jneurosci.2130-18.2019, PMID 30833508: mossy fiber input gives heterosynaptic POTENTIATION of perforant path input (via LTP of intrinsic excitability, Kv1.2). Opposite of a conserving depression. | None | ABSTRACT-ONLY |

## Q2. Does Milstein et al. 2021 say BTSP is self-stabilising?

Milstein et al. 2021, eLife, doi:10.7554/elife.73046, PMID 34882093, PMC8776257. Full text VERIFIED.

| Quote | Section | Tag |
|---|---|---|
| "BTSP appears to be inherently stable, converting synaptic potentiation into depression when input strengths exceed a particular range, whereas most models of Hebbian learning require additional homeostatic mechanisms to counteract synaptic potentiation in highly active neurons" | Results, "Weight-dependent model of bidirectional BTSP" | VERIFIED |
| Inputs are driven "toward a stable target weight, after which additional plateaus do not induce any further changes in strength"; Weq defined where potentiation and depression are exactly balanced | Same subsection | VERIFIED |
| "the scaling of both potentiation and depression by synaptic weight produces a balanced form of plasticity that rapidly stabilizes during repeated inductions" | Results, "Functional capabilities of BTSP" | VERIFIED |
| Network stability comes from feedback inhibition lowering plateau probability "until a target level of population activity is reached, after which no further plasticity can be induced" | Results (network model) and Methods (plateau probability vs RINH) | VERIFIED |
| "BTSP ... is driven by an input-specific process rather than nonselective heterosynaptic ... or homeostatic plasticity" | Discussion | VERIFIED |

No weight-sum normalisation appears in the paper's rule or network model (searched full text for normaliz, heterosynaptic, homeostat, total, sum of; "normalized" only refers to population activity for inhibition).

## Q3. Heterosynaptic depression in hippocampus: size, time, range, balance

| Source | Finding | Number | Tag |
|---|---|---|---|
| Lynch, Dunwiddie, Gribkoff 1977, Nature, doi:10.1038/266737a0, PMID 195211 | As described in Chistiakova 2014 and 2015: Schaffer collateral LTP in CA1 (tetanus) with LTD at unstimulated commissural inputs to basal dendrites | No abstract in record; size and time NOT VERIFIED | NOT VERIFIED (primary); review description VERIFIED |
| Oh, Parajuli, Zito 2015, Cell Rep, doi:10.1016/j.celrep.2014.12.016, PMID 25558061, PMC4294981 | CA1 organotypic slices, glutamate uncaging on about 6 spines: unstimulated neighbour shrinks; SEP-GluA2 falls (functional weakening); inverse correlation of homo growth vs hetero shrinkage; needs more than 3 potentiated spines; calcineurin, IP3R, group I mGluR dependent, not CaMKII | 21 +/- 4% shrinkage; 28 +/- 4% when cluster grew more than 115%; only within about 3.4 um; none after 1 or 3 spines. Imaged every 5 to 6 min; total span is tens of minutes (exact span not extracted) | VERIFIED (Results, Experimental Procedures) |
| Chistiakova et al. 2014 | Heterosynaptic changes are bidirectional and weight dependent ("depresses strong and potentiates weak synapses"); in neocortex unpaired inputs: 30% potentiate, 24% depress, group mean not different from zero. Balance is a population average, not per-cell exact sum. | 30% / 24% (n = 50); 32% / 36% (n = 136) after intracellular tetanization (neocortex) | VERIFIED (section "Induction of Input-Specific and Heterosynaptic...") |
| Chistiakova and Volgushev 2009, Exp Brain Res, doi:10.1007/s00221-009-1859-5, PMID 19499213, PMC2781103 | Same-sign hetero change within a few dozen um, opposite sign further away; Royer and Pare cited as "may help to preserve total synaptic weight" | Few dozens of um | VERIFIED (section "What induces homosynaptic and heterosynaptic plasticity") |
| Chistiakova et al. 2015 | Homeostatic scaling is hours to days (about 2% per hour up in TTX, about 0.6% per hour down), too slow for fast normalisation; models that need normalisation use seconds to minutes | 2%/h, 0.6%/h | VERIFIED ("Biological candidate: homeostatic synaptic scaling") |
| Chater and Goda 2021, Curr Opin Neurobiol, doi:10.1016/j.conb.2020.10.007, PMID 33160201 | Heterosynaptic changes "can mirror homosynaptic plasticity or occur in opposition"; mechanisms not well understood | None | ABSTRACT-ONLY |
| Bittner et al. 2017, Science, doi:10.1126/science.aan3846, PMID 28883072, PMC7289271 | BTSP in vivo, single-trial place fields; in slices five pairings give large potentiation with seconds-long asymmetric window. Control or unpaired pathway data not checked. | None extracted | ABSTRACT-ONLY (PMC copy has no body) |
| Magee and Grienberger 2020, Annu Rev Neurosci, doi:10.1146/annurev-neuro-090919-022842, PMID 32075520 | Review of plasticity forms incl. BTSP; abstract says nothing on normalisation | None | ABSTRACT-ONLY |
| Total weight NOT conserved after BTSP-like induction in CA1 | No primary record found that tests this directly. Milstein 2021 (VERIFIED) models BTSP as input-specific and weight-dependent with no sum constraint and fits it to CA1 data; Eom 2019 shows net increase at CA3 PP inputs. Madar et al. 2025 BTSP review (doi:10.1523/jneurosci.1332-25.2025) found but full text not served. | None | Gap |

## Implications (hypotheses, not findings)

- H1: The strict per-cell sum pull has no hippocampal basis. Royer and Pare is amygdala, says "little change", not exact, and its full text was not checked. Hippocampal hetero depression is local (about 3.4 um, Oh 2015), thresholded (more than 3 spines), partial (about 21 to 28%), and sign changes with distance. A cell-wide multiplicative rescale toward a fixed sum is a stronger rule than any of this.
- H2: BTSP in the Milstein form is already bounded by Wmax and the W-dependent depression term, and network stability came from plateau gating by inhibition. Adding the sum pull likely double-counts stabilisation and gives the slow erosion of stored cues seen in the diagnostic. Test: run the same days with the pull off (or limited to the dendritic neighbourhood of potentiated synapses) and compare cue retention and firing rate drift.
- H3: If a slow homeostatic term is kept, the literature supports hours to days rates of a few percent per hour (synaptic scaling), triggered by sustained rate change, not a 0.5 per window pull to fixed targets.

## Unverified items

- Royer and Pare 2003: measured synapses, sizes, how close to exact the sum was, time scale (full text not retrieved).
- Lynch et al. 1977: size and time course of heterosynaptic LTD (no abstract in record).
- Bittner 2017: whether the unpaired pathway changed in slice BTSP experiments.
- Oh 2015: total imaging duration after induction.
- Primary source of the "balanced, no net change of total input" statement in Chistiakova 2014 (citations stripped in XML).
- Any direct test of sum conservation at EC to CA3 or EC to CA1 synapses: none found.
