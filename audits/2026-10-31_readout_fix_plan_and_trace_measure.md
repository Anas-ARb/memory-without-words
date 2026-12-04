# Readout fix from biology (return route) and a declared measure of the weak A0b trace

Neuro-auditor, 2026-10-31. Plan only. Read only, except this file. No run, no code edit, no git change. Neither
world-1 sealed recall file was opened (results/a0b/sealed/ and the attempt-1 sealed file). No email or personal data
was sent to any service. Literature calls were PubMed eSearch/eFetch, PMC eFetch and Europe PMC fullTextXML, queries
only (no Unpaywall, which needs an email). No published model code was read or copied; the only formula used beyond
the circuit's own kernel is the textbook Siegert rate of a leaky integrate-and-fire cell (Siegert 1951), used in
scratch arithmetic only.

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7._

Inputs: audits/2026-10-31_a0b_silent_readout_diagnosis.md, audits/2026-10-31_positive_control_declaration.md (section 5),
DEVIATIONS.md (D2, D4, D4b, D10, D11), TESTS_DECLARED.md, cpm/circuit.py, cpm/tests.py, cpm/run.py (probe code),
cpm/encoder.py (rates). From D:/PP/cell-place-memory/results/a0b_cloud/results/a0b/ (run files only): the a0.status
and a0.freeze fields of every run file (all complete, all frozen at L 5, no fallback), ev_ensembles of
w12_s101_main and w12_s101_plastoff (identical), and the intact place and event probe layer rates and CA1/CA3 spike
totals of those two files. No truth label was joined to any probe for this plan; the trace measure of Task 2 was not
computed.

Arithmetic scripts (session scratchpad, not results): route_calc.py, relay_gain.py, grid.py, final_calc.py,
thr_calc.py, loop_probe.py, r3.py; literature pulls in lit/.

## Verdict in short

- **The present return path has no anatomical counterpart.** CA3 does not project to the entorhinal cortex
  (Ishizuka 1990: "no projections to the entorhinal cortex"). Recall leaves CA3 through CA1, then CA1 and the
  subiculum reach deep entorhinal layer Vb, which projects to layer Va (out to cortex) and to layers II and III
  (back to the superficial layers that carry the event code). The D2/D4 shortcut (ensemble to event cells at
  3.33 mV) stands for three synapses and two relays it does not model.
- **The real problem is downscaling, not ensemble size.** As a fraction of CA3, 12 of 800 cells (1.5%) is a
  plausible item assembly. In a rat, an assembly that is 1.5% of CA3 would give every CA1 pyramidal cell about 163 to
  359 unitary connections (about 7 to 16 mV of mean drive at 13 Hz, before inhibition). The model gives each CA1 cell
  1.2 connections on average (0.7 mV), and 28% of CA1 cells get none. That is 10 to 23 times less than the
  biology-equivalent drive.
- **Biology says the ensemble alone should not fire CA1, but the ensemble plus the cue should.** About 0.3 to 1.0% of
  all CA3 cells must fire within one EPSP width (about 20 ms) to fire a CA1 cell by linear summation; that is 2.6 to
  8.3 model cells. The diagnosis volley (10 cells at 13 Hz) gives 2.6 spikes per 20 ms, the bottom of that range.
  In vivo, a detectable CA3 influence on CA1 needed more than 10% of CA3 within 100 ms (Csicsvari 2000). CA1 place
  firing arises from CA3 input in conjunction with entorhinal input (Bittner 2015).
- **Proposed route (draft, not declared): an in-register loop, all fixed.** The 12 ensemble cells of group G
  project to 12 CA1 output cells of G (p 1.0, **9.3 mV**). Those project to 12 deep-EC layer V cells of G
  (p 1.0, **7.94 mV**), which also get the place input. The layer V cells project to G's 20 event cells
  (p 1.0, **7.94 mV**). A shared feedback-driven EC interneuron pool is the brake. The direct path is removed.
  - 9.3 mV is derived from rat synapse counts and unitary EPSPs, and it is the end of the range at which the
    ensemble alone stays silent in CA1.
  - 7.94 mV is the weight at which a fully synchronous volley of a 12-cell register just reaches threshold.
- **Arithmetic for the route without the brake:**
  - The realistic volley (130 ensemble spikes/s on a place cue) gives CA1 output cells 18 Hz (all 12 active) and
    layer V 20 Hz. The event group then fires about 30 spikes per 300 ms, P(>= 2) = 1.00.
  - Unplanted pairs (7 spikes/s), A0b true pairs (8 spikes/s) and an event cue without place input all give 0.
  - Turn-on is at about 100 to 110 ensemble spikes/s: P(>= 2) is 0.66 at 90/s and 0.83 at 110/s.
- **D10 section 5 targets:**
  - A2 (unplanted pairs stay quiet) and A3 (L0 removes the hit) are met with a wide margin. Turn-on is about 15
    times the unplanted rate.
  - A1 (the planted cue fires its group) is met only if the plant drives the ensemble to about 9 Hz per cell or
    more. D10's own estimate (3 to 15 Hz) straddles this, so A1 is uncertain, not predicted to pass.
  - B (the test 2 readout) is not changed by this route and still fails. It needs CA3 pattern completion, which is
    a separate problem.
  - C (half-cue completion) is unaffected.
- **Top risk: the route closes an excitatory loop with no inhibition at its cortical end.** The loop runs from the
  event cells to the ensemble (set 2), then CA1, layer V, and back to the event cells. A mean-field iteration says
  this loop is bistable: off below the turn-on, runaway above it. Runaway would fail G2's "at most 1% of CA3 above
  100 Hz" item, because the 12 ensemble cells are 1.5% of CA3. A brake is therefore part of the proposal, and the
  loop's stability cannot be settled by arithmetic; it becomes the gating build check. The new layers also face
  test 7's floors (0.05 Hz excitatory, 1 Hz interneurons).
- **The biology says the readout should not detect A0b's association.**
  - The trace adds about 0.3 active cells of 12, about 0.04% of CA3. That is two orders of magnitude below any
    figure for driving CA1.
  - More decisive: in A0b, main true pairs (0.75 active cells) are below control never-true pairs (1.28). No readout
    that increases with ensemble activity can make the main runs pass test 1 while the control fails it. That is a
    learning-side problem (sparsening), not a readout problem.
- **Task 2:** the exact text of D12 (section 10.3) declares a paired measure of that trace: per-run
  difference-in-differences against the paired plasticity-off run, an exact two-sided sign-flip over the 25 run
  pairs, and a hierarchical bootstrap interval. The minimum detectable effect is about 0.19 to 0.22 cells. The
  result is exploratory and post hoc, it may never be called recall, and it passes no A0 test.

## 1. Sources (paper-lookup, 2026-10-31) and what each supports

Verification level: "full text" = read in the article body; "abstract" = the number or claim is in the PubMed
abstract; "not verified" = no source located or read.

| Source | Used for | Level |
|---|---|---|
| Sayer, Friedlander, Redman 1990, J Neurosci 10:826, PMID 2319304 | CA3 to CA1 unitary EPSP: 71 pairs, peak 30 to 665 uV, mean 131 uV, rise 3.9 ms, half-width 19.5 ms (guinea pig slice) | abstract |
| Sayer, Redman, Andersen 1989, J Neurosci 9:840, PMID 2926484; Friedlander, Sayer, Redman 1990, J Neurosci 10:814, PMID 2156961 | unitary EPSPs 85 to 275 uV and 89 to 563 uV; high trial-to-trial variability (release failures) | abstract |
| Debanne, Guerineau, Gahwiler, Thompson 1995, J Neurophysiol 73:1282, PMID 7608771 | slice cultures: CA3 to CA1 connected in 76% of pairs, about 1 mV; culture rewiring, so not used for numbers | abstract |
| Megias, Emri, Freund, Gulyas 2001, Neuroscience 102:527, PMID 11226691 | CA1 pyramidal cell: about 30,000 excitatory and 1,700 inhibitory inputs | abstract |
| Bezaire, Soltesz 2013, Hippocampus 23:751, PMID 23674373, PMC3775914 | CA3 204,700 pyramidal cells (per side, 30-day Wistar); 13,059 to 28,697 Schaffer synapses per CA1 pyramidal cell; 28,860 excitatory synapses in radiatum and oriens | full text |
| Bezaire, Raikov, Burk, Vyas, Soltesz 2016, eLife 5:e18566, PMID 28009257 | 311,500 CA1 pyramidal cells (full-scale model built on the 2013 numbers) | full text |
| Sorra, Harris 1993, J Neurosci 13:3736, PMID 8366344 | about 20% of radiatum axons appose 2 to 4 dendrites of one target cell; 24% of boutons make multiple synapses. My "1.2 synapses per connection" is an inference from this | abstract |
| Guzman, Schlogl, Frotscher, Jonas 2016, Science 353:1117, PMID 27609885 | CA3 unitary connections have 1 or 2 contacts (supports the 1.2 inference) | abstract |
| Li, Somogyi, Ylinen, Buzsaki 1994, J Comp Neurol 339:181, PMID 8300905 | one CA3 cell contacts 30,000 to 60,000 neurons; patchy collaterals, so some target groups get denser innervation | abstract |
| Ishizuka, Weber, Amaral 1990, J Comp Neurol 295:580, PMID 2358523 | CA3 projects widely to CA1, only a few fibres reach the subiculum, none reach the entorhinal cortex | abstract |
| Losonczy, Magee 2006, Neuron 50:291, PMID 16630839 | about 20 inputs within about 6 ms on one oblique branch trigger a dendritic spike | abstract |
| Gasparini, Migliore, Magee 2004, J Neurosci 24:11046, PMID 15590921 | about 50 inputs over 100 um within 3 ms initiate a trunk dendritic spike | abstract |
| Pouille, Scanziani 2001, Science 293:1159, PMID 11498596 | somatic feed-forward inhibition narrows the CA1 integration window below 2 ms | abstract |
| Otmakhov, Shirke, Malinow 1993, Neuron 10:1101, PMID 8318231 | slice estimate that synchronous release of a few vesicles can fire a CA1 cell (a lower bound under slice conditions; conflicts with the linear count below, kept as a caveat) | abstract |
| Csicsvari, Hirase, Mamiya, Buzsaki 2000, Neuron 28:585, PMID 11144366 | in vivo: synchronous discharge of more than 10% of CA3 within 100 ms needed for a detectable influence on CA1 pyramidal cells (sharp-wave state) | abstract |
| Bittner et al. 2015, Nat Neurosci 18:1133, PMID 26167906 | CA1 plateaus and place fields from properly timed entorhinal plus CA3 input (conjunction) | abstract |
| Brun et al. 2002, Science 296:2243, PMID 12077421 | isolated CA1 keeps place fields; recall needs CA3 to CA1 | abstract |
| Nakashiba et al. 2008, Science 319:1260, PMID 18218862 | CA3 output needed for one-trial learning, pattern-completion recall, CA1 spatial tuning | abstract |
| Naber, Lopes da Silva, Witter 2001, Hippocampus 11:99, PMID 11345131 | EC to CA1/subiculum and CA1 to subiculum to EC are divergent but form many parallel specific re-entry loops; few CA1 cells return to the deep layers of their own EC origin | abstract |
| Tamamaki, Nojyo 1995, J Comp Neurol 353:379, PMID 7538515 | EC, CA1 and subiculum connected reciprocally and topographically; CA1 (not subiculum) is the main return to EC deep layers | abstract |
| Witter et al. 2000, Hippocampus 10:398, PMID 10985279 | parallel parahippocampal-subicular pathways | abstract |
| Kloosterman, van Haeften, Witter, Lopes da Silva 2003, Eur J Neurosci 18:3037, PMID 14656299 | subiculum stimulation excites deep EC, then superficial layers; frequency-dependent facilitation, not depression | abstract |
| Surmeli et al. 2015, Neuron 88:1040, PMID 26606996 | hippocampal and layer 2 input target layer 5b; layer 5a projects to telencephalon | abstract (full text fetched, PMC4675718) |
| Ohara et al. 2018, Cell Rep 24:107, PMID 29972772 | layer Vb projects to Va, III and II in LEC and MEC | abstract |
| Ohara et al. 2021, eLife 10, PMID 33769282, PMC8051944 | Vb to Va stronger in dorsal LEC than MEC; optogenetic population EPSPs only, no unitary values | full text |
| Rozov et al. 2020, J Neurosci 40:8413, PMID 32978288 | hippocampal output directly excites LVa, LVb and fast-spiking interneurons; Va-Vb coupling sparse | abstract (full text not retrievable) |
| Chrobak, Buzsaki 1996, J Neurosci 16:3056, PMID 8622135 | entorhinal ripples follow CA1 ripples by 5 to 30 ms: the output pathway relays population bursts | abstract |
| Egorov et al. 2002, Nature 420:173, PMID 12432392 | EC layer V cells show graded persistent firing | abstract |
| Tanaka et al. 2014, Neuron 84:347, PMID 25308331 | silencing tagged CA1 cells blocks reinstatement in entorhinal, retrosplenial, perirhinal cortex | abstract |
| Teyler, Rudy 2007, Hippocampus 17:1158, PMID 17696170 | indexing theory: hippocampal index reactivates the neocortical pattern | abstract |
| Deshmukh, Knierim 2011, Front Behav Neurosci 5:69, PMID 22065409; Tsao et al. 2018, Nature 561:57, PMID 30158699 | LEC carries object/item and experience-related (non-place) information: where the event code lives | abstract |
| van Albada, Helias, Diesmann 2015, PLoS Comput Biol 11:e1004490, PMID 26325661 | downscaled networks can keep mean activity by weight scaling only over a limited range | abstract |
| Hasselmo, Schnell 1994, J Neurosci 14:3898, PMID 8207494; Hasselmo, Bodelon, Wyble 2002, Neural Comput 14:793, PMID 11936962 | cholinergic suppression of Schaffer transmission (89.1% vs 40.1% in s. l-m at 100 uM carbachol, slice); separate encoding and retrieval phases (considered, not proposed; section 7) | abstract |
| Yonelinas 2001, Philos Trans R Soc B 356:1363, PMID 11571028 | recollection behaves as a threshold process; weak traces give familiarity, not recall | abstract |

Not verified (no unitary or count data located): CA1 to EC layer V unitary EPSP size and convergence; layer V to
layers II/III unitary EPSP size; EC layer V neuron counts; spontaneous rates of deep EC cells in vivo; superficial
EC inhibition parameters; in vivo level of cholinergic suppression.

## 2. The return route in real brains

### 2.1 CA3 to CA1 (Schaffer collaterals)
- Convergence: a CA1 pyramidal cell has about 30,000 excitatory synapses (Megias 2001), of which 13,059 to 28,697
  are Schaffer synapses (Bezaire and Soltesz 2013). Most connections have one contact, about 20 to 24% more
  (Sorra and Harris 1993), so about 10,900 to 23,900 CA3 cells contact each CA1 cell. Against 409,400 CA3 pyramidal
  cells on both sides (2 x 204,700), the pair connection probability is about 0.027 to 0.058 (inference). The
  model's 0.10 is at or above that.
- Divergence: one CA3 cell reaches 30,000 to 60,000 neurons, with patches of denser innervation (Li 1994).
- Unitary EPSP: mean 131 uV at the soma (30 to 665), half-width 19.5 ms (Sayer 1990, slice). Its time integral is
  about 3.4 mV ms (inferred from peak and half-width, about +/-15%).
- CA1 place firing: place fields survive without CA3 (Brun 2002), but CA3 output is needed for recall and
  pattern completion (Brun 2002; Nakashiba 2008), and new fields form from CA3 plus EC input in conjunction
  (Bittner 2015). Feed-forward inhibition makes the soma a coincidence detector with a window under 2 ms
  (Pouille and Scanziani 2001).

### 2.2 CA1 and subiculum to deep EC
- CA1 is the main return to EC deep layers; the subiculum adds a smaller projection; both are reciprocal and
  topographic with their EC input (Tamamaki and Nojyo 1995; Naber 2001), organised as many parallel re-entry loops
  (Naber 2001). CA3 itself does not reach EC (Ishizuka 1990).
- The hippocampal output lands mainly on layer Vb (Surmeli 2015) and also on Va and on fast-spiking interneurons
  (Rozov 2020). Deep EC follows CA1 population bursts within 5 to 30 ms (Chrobak and Buzsaki 1996).

### 2.3 Deep EC to the cortical event representation
- Layer Vb projects to Va, which projects out to the telencephalon, and back to layers III and II (Ohara 2018),
  more strongly in LEC than in MEC (Ohara 2021). Deep-to-superficial transmission facilitates (Kloosterman 2003).
- LEC carries item and experience information rather than place (Deshmukh and Knierim 2011; Tsao 2018), so the
  model's event cells stand best for LEC superficial cells. CA1 output is what reinstates cortical patterns at
  retrieval (Tanaka 2014; indexing theory, Teyler and Rudy 2007).

### 2.4 What the model must stand in for
- The route is three synapses and two relays: CA3 to CA1, CA1 to EC Vb, EC Vb to superficial EC (event cells).
- The specificity (which CA1 and layer V cells belong to event G) is in register in anatomy (re-entry loops) and,
  for any particular item, formed by plasticity at encoding (indexing theory). Section 7 of TESTS_DECLARED allows
  plasticity only in sets 1 to 3, and a plastic return would create a second, monosynaptic memory locus
  (EC to CA1 to EC, Nakashiba 2008) that L0 would not remove. So the route must be fixed, with the in-register
  map given by construction, exactly as D2 already does for the ensemble to group link.

## 3. How many CA3 cells must fire together, and is a 12-cell ensemble realistic (D4)

Biological count (linear summation at the soma, inference from section 2.1):
- the gap to threshold is 10 to 15 mV (15 mV in the model);
- at 131 uV per connection, that needs 76 to 115 connections active within one EPSP width (about 20 ms);
- at a connection probability of 0.027 to 0.058, that is 1,300 to 4,300 synchronous CA3 cells, which is 0.32% to
  1.04% of CA3 (409,400 cells);
- in model cells (800 CA3): 2.6 to 8.3 cells within about 20 ms.

Lower bounds and caveats:
- dendritic spikes need about 20 inputs in 6 ms on one branch (Losonczy and Magee 2006) or 50 over 100 um in 3 ms
  (Gasparini 2004), so a clustered input can do more with less; a random assembly rarely lands that many on one
  branch;
- a slice study estimated that a few synchronous vesicles can fire a CA1 cell held near threshold (Otmakhov 1993);
- in vivo, against feed-forward inhibition, more than 10% of CA3 within 100 ms was needed for a detectable influence
  (Csicsvari 2000).

The diagnosis volley (10 of 12 cells at about 13 Hz):
- 10 x 13 Hz x 0.020 s = 2.6 ensemble spikes per 20 ms = 0.33% of CA3: the bottom of the linear range;
- in 100 ms, about 12 x (1 - e^-1.3) = 8.7 cells fire at least once = 1.1% of CA3, against the in vivo 10%.

Biology-equivalent drive of a 1.5% assembly on one CA1 cell:
- connections from the assembly: 0.015 x (13,059 to 28,697) / 1.2 = 163 to 359;
- mean drive at 13 Hz: 163 to 359 x 13 Hz x 3.4 mV ms = 7.2 to 15.9 mV (linear, before inhibition);
- the model now: 12 x 0.10 = 1.2 connections x 13 Hz x 9 mV x 5 ms = 0.70 mV, so 10 to 23 times less. The cause is
  that each model CA3 cell stands for 256 (one side) to 512 (both sides) real cells, but each model synapse stands
  for one connection (van Albada 2015 on the limits of downscaling).

**Answer to D4.**
- In fraction, 1.5% of CA3 is a plausible item assembly and should stay. The 12 cells were chosen for test 7, and
  enlarging the ensemble would re-open that problem.
- In count, with random p 0.10 wiring, 12 cells are far too few to reach any target: Binomial(12, 0.10) inputs per
  target, mean 1.2, P(0) = 0.28.
- The biologically faithful remedy is convergence in register, not more cells: each target that belongs to the
  route receives the whole assembly, weighted by how many real synapses each model synapse stands for.
- Biologically, such an assembly firing alone and asynchronously should not fire CA1. It should fire CA1 in
  conjunction with the cue's entorhinal drive, and population bursts carry it onward.

## 4. Proposed return route (draft for a future deviation; not declared)

### 4.1 Groups, connections, weights, plasticity

| Element | Cells | Inputs (p, weight in mV jump) | Outputs | Plastic? | Basis |
|---|---|---|---|---|---|
| CA1 output cells CA1r(G) | 12 per group, 108 | ordinary CA1 inputs: CA3 (0.10, 9), EC (0.08, 4.5), CA1i (0.30, 1.2, inhibitory); plus ens(G) in register (1.0, **9.3**) | EC5(G) (1.0, 7.94); CA1i (0.20, 1.5) | no | CA1 parameters unchanged; in-register loop (Naber 2001, Tamamaki 1995); weight from 4.2 |
| Deep EC layer Vb cells EC5(G) | 12 per group, 108; pyramidal LIF, rest -65 | CA1r(G) (1.0, **7.94**); place input EC (0.08, 4.5), standing for layer 2 to 5b input (Surmeli 2015); ECi (0.30, 3.0, inhibitory) | event cells of G (1.0, **7.94**); ECi (0.20, 16) | no | Surmeli 2015, Ohara 2018, Kloosterman 2003; weight from 4.3 |
| EC interneurons ECi (shared brake) | 36 (1 per 8 excitatory, as CA3i to CA3), rest -65 | EC (0.20, 2.5, as EC to DG basket); EC5 and event cells (0.20, 16, the D4b feedback rule) | EC5 and event cells (0.30, 3.0, as CA3i to CA3) | no | Rozov 2020 (FS cells receive the output); D4b principle; values reused, none new |
| Event cells (unchanged) | 9 x 20 | external drive as now; EC5(G) (1.0, 7.94); ECi (0.30, 3.0) | set 2 to ens(G), unchanged | set 2 as now | |
| Removed | | ens(G) to event cells (1.0, 3.33; 2,160 synapses, D2/D4) | | | CA3 has no EC projection (Ishizuka 1990) |

- Size: 4,494 to 4,746 cells (section 7 limit 6,000 holds).
- About 50,000 synapses added (CA1r inputs about 22,700; EC5 inputs about 12,400; ECi about 14,400; outputs) and
  2,160 removed, against about 840,000 now: about +5 to 6% cost, so test 9 is not at risk.
- CA1r cells are CA1 cells. They are not part of the test 2 CA1 vector or the CA1 templates, so section 4's
  readout definitions stay as frozen. Test 7 and G1 apply to CA1r, EC5 and ECi as layers, with their own limits.
- No new plastic set. Section 7's plasticity list is unchanged.

### 4.2 The CA3 to CA1r weight (derived, not fitted)

w31 = (fraction of CA3 in the assembly) x (Schaffer synapses per CA1 cell) / (synapses per connection) /
(model synapses per target) x (model jump with the same EPSP integral).

- Model jump with the same integral as a 131 uV, 19.5 ms half-width EPSP: 3.4 mV ms / tau_e 5 ms = 0.68 mV (a peak
  match would give 0.83 mV).
- w31 = 0.015 x S / 1.2 / 12 x 0.68:
  - S = 13,059 gives 13.6 real connections per model synapse and **9.3 mV**;
  - S = 20,878 (mid) gives 14.8 mV;
  - S = 28,697 gives 20.3 mV.
- Why the low end: it is the count from the reported boutons (the high end is inferred to fill the available
  synapses), and it is the only part of the range that meets the biological conjunction rule: an ensemble volley
  without the cue's EC drive must leave CA1 silent (Csicsvari 2000; Bittner 2015; Brun 2002).
- Arithmetic on an event cue (no place input) at 130 ensemble spikes/s: CA1r fires 1.1 Hz at 9.3 mV, but 14.8 Hz
  at 14.8 mV and 30.6 Hz at 20.3 mV.
- The selection rule is biological and was set before any run. D10 played no part in it.

### 4.3 The relay weights (rule-based; no verified unitary data exist)

- No unitary CA1 to EC5 or EC5 to superficial values were found (Ohara 2021 and Surmeli 2015 report only optogenetic
  population responses).
- Rule: a relay cell fires when its whole in-register pool fires together, and not on asynchronous activity at the
  same rate. This matches the burst relay seen in vivo (Chrobak and Buzsaki 1996) and feed-forward coincidence
  detection (Pouille and Scanziani 2001).
- w = 15 mV / (12 x 0.1575) = **7.94 mV**. The relay's rate gain stays at or below 1.0 for inputs up to 40 Hz (the
  event drive rate).
- Because EC5 also gets the place input (as CA1 does), the same 7.94 mV relays the CA1r rate at about unity gain at
  the recall operating point: 18 Hz in gives 20 Hz out.
- Rejected alternative: 11 mV relays without place input to EC5 (unity gain at 18 Hz) amplify by 1.66 at 40 Hz and
  make the loop of 7 unstable sooner.

### 4.4 The brake
- All of ECi's values are reused from declared rules: the D4b feedback rule (rest -65, input 16 mV from the
  excitatory cells it serves), the EC to DG-basket feed-forward values, and the CA3i to CA3 output values.
- Size of the brake on one event cell: 10.8 ECi inputs x 3 mV x 8 ms x rate = 7.8 mV at 30 Hz and 15.6 mV at G2's
  60 Hz ceiling. That is the same order as the route's drive at the volley (9.6 mV mean), so it may hold the loop at a
  moderate level. Whether it does is a question of dynamics (section 7).

## 5. Arithmetic: does a realistic volley reach threshold through the route?

Method:
- Mean drive is r x w x tau_e; the shot variance is r x w^2 x 0.5 mV^2 ms.
- Rates come from the Siegert formula with the kernel noise of 0.5 mV, using CA1 inputs split by the binomial number
  of active EC inputs. These are estimates.
- Calibration against the run files: the same arithmetic predicts an ordinary CA1 cell active on 18.3% of place
  cues; measured, 17.6% (w12 s101 main). In the control: predicted 12.2%, measured 14.8%.
- Background tails are underestimated: event-cell baseline firing is measured at 0.011 Hz and predicted at about 0.
- Event-cell hit: at least 2 group spikes in the 300 ms read, the current one-spike threshold (D10 section 1).

Ensemble input in total spikes/s; route as in 4.1 without the brake (r3.py):

| Scenario | Ensemble | CA1r (Hz) | EC5 (Hz) | Event group spikes / 300 ms | P(>= 2) |
|---|---|---|---|---|---|
| Unplanted pair (control level, 2.1 spikes/300 ms) | 7/s | 1.45 | 0.28 | 0.0 | 0.00 |
| A0b true pair (main level) | 8/s | 1.52 | 0.29 | 0.0 | 0.00 |
| Plant, low estimate (12 x 3 Hz) | 36/s | 3.64 | 0.77 | 0.0 | 0.00 |
| 60/s | 60/s | 6.48 | 2.25 | 0.3 | 0.04 |
| 90/s | 90/s | 11.1 | 7.5 | 2.2 | 0.66 |
| 110/s | 110/s | 14.5 | 13.4 | 3.2 | 0.83 |
| **Diagnosis volley, 10 x 13 Hz** | **130/s** | **18.1 (12 of 12 active)** | **20.1** | **30** | **1.00** |
| Plant, high estimate (12 x 15 Hz) | 180/s | 27.1 | 36.8 | 210 | 1.00 |
| Event cue alone (no place input), 130/s | 130/s | 1.12 | 0.00 | 0.0 | 0.00 |

- **Yes, by arithmetic: the realistic volley reaches threshold through the route.** At the CA1 stage it adds
  6.0 mV to the cue's 7.2 mV and fires all 12 CA1r cells at 18 Hz; the layer V stage relays at about unity gain; the
  event group fires many more spikes than the readout needs.
- A synchronous volley of all 12 ensemble cells would give a CA1r peak of 12 x 9.3 x 0.1575 = 17.6 mV on its own;
  the old path gave 6.3 mV.
- The route is a steep detector: off below about 90/s, on above about 110/s.
- For comparison, the old direct path at the same volley gives P(>= 2) 0.34, and only through the event cells' own
  background jumps.

## 6. D10 targets of section 5 with the route: expected outcome and margin

| Target (positive control declaration, section 5) | Must reach | Expected with the route | Margin / note |
|---|---|---|---|
| A1 planted cue fires its group | >= 2 spikes in >= 80% of cues, not from background | passes if the plant drives ens(G) to >= about 110 spikes/s (about 9 Hz per cell); D10's estimate is 36 to 180/s | uncertain; the turn-on sits inside the estimate. The loop (section 7) raises A1 but threatens G2 |
| A2 unplanted pairs quiet | <= 10% per reading; baseline threshold keeps its 1% meaning | about the baseline 1% | the route is off at 7/s, about 15 x below turn-on; on baseline cues it adds about 0.13 mV to event cells, so the 99th percentile stays at one spike |
| A3 L0 removes it | L0 hit <= 0.10 and drop >= 0.70, McNemar p < 0.05 | L0 returns the ensemble to about 7/s, so the hit is near baseline | holds whenever A1 holds |
| B1 to B3 test 2 readout | planted event cue decodes its place | unchanged: still no answer (CA1 gets 0 spikes on event cues) | the route does not touch test 2's 400 CA1 cells; test 2 needs CA3 completion through set 3 (1 mV, p 0.10), which has the same downscaling gap. Separate problem |
| C half-cue gain | planted minus unplanted >= 0.10, gone in L0 | unchanged (predicted pass in D10) | arm C plants no event, so the route stays off |
| Unchanged limits | G1, G2, test 7 | at risk (section 7): loop runaway, floors for new layers | build checks decide before any D10 run |

## 7. Risks

1. **Closed excitatory loop (top risk).**
   - The loop runs from the event cells, through set 2 to ens(G), then CA1r, EC5, and back to the event cells.
   - In probes, set 2 is at w0, so the route's event spikes feed the ensemble: every 10 Hz of event firing adds
     15 x 10 Hz x 4.5 mV x 5 ms = 3.4 mV to each ensemble cell.
   - A mean-field iteration without the brake (loop_probe.py): starting at 90/s, the loop stays off; at 130/s and
     180/s it runs away to saturation within 2 or 3 passes.
   - Saturated ensemble cells above 100 Hz are 12 of 800 = 1.5% of CA3, which fails G2's 1% item and so fails the
     arm (D10 item 5).
   - During lived events with place input on, the same loop adds drive on top of the 40 Hz event input and changes
     set-2 learning. At learned set-2 weights (A0b had 16 to 24% at or above 0.75 cap), the arithmetic says the loop
     could keep firing after the event ends.
   - The ECi brake is the biological answer (local inhibition, Rozov 2020). Its sufficiency is not provable here.
2. **Test 7 floors for new layers.**
   - EC5 fires about 0.13 Hz on ordinary place cues and about 0 with no cue; its daily mean could fall under
     0.05 Hz.
   - ECi gets about 6.8 mV of feed-forward drive on place cues against a 15 mV gap, so it may stay under the 1 Hz
     interneuron floor.
   - A tonic rest (the CA1i rule, -52 mV) would fix the floor, but it brings back the shortcut D4b removed for CA3i
     and puts about 1.3 mV of constant inhibition on event cells. That would lower their background and raise the
     route's turn-on.
   - This needs a decision before the deviation is declared. No exemption is proposed.
3. **CA1 and CA3 background.**
   - CA1r cells drive CA1i, adding about 27% to its pyramidal drive, so CA1 activity on place cues may fall a
     little. The CA1 templates change, but test 2's definitions do not.
   - CA3 background rises only through the loop (risk 1). The route adds nothing at baseline.
4. **Sleep.** Place input is off, so CA1r gets no conjunction. With 3 mV sleep noise, CA1r is estimated at
   0.005 Hz, so sleep is low risk unless sleep replay drives ensembles above about 240 spikes/s (the threshold with
   no place input).
5. **Hand-made index link.**
   - The in-register map is fixed by construction, as D2 already was. It carries event identity, not the
     place-event association: the association must still come from sets 1 and 3, and L0 must remove the detection
     (A3).
   - A plastic return is excluded on purpose (section 2.4).
6. **Unverified relay biology.** Stages 2 and 3 rest on a rule (4.3), not on measured unitary EPSPs.
7. **Arithmetic limits.** The rates are white-noise, steady-state, mean-field estimates. They predicted CA1 within
   0.7 to 2.6 points, but they underestimate tails and cannot settle stability.
8. **Circuit size.** Inside section 7 (4,746 cells of 6,000) and test 9.
9. **Considered, not proposed: cholinergic suppression of CA3 to CA1r during encoding windows** (Hasselmo and
   Schnell 1994; Hasselmo, Bodelon, Wyble 2002).
   - It would silence the loop while learning is on.
   - It would make EC5 nearly silent during lived days (test 7 floor).
   - It needs an in vivo level that is not known.
   - It stays on the list in case the brake fails.

## 8. Honest note: the biology says A0b's association should not be detected

- **Size of the trace.** It adds about 0.3 active ensemble cells of 12 and about 0.4 spikes per 300 ms at true pairs
  (about 8 against 5 to 7 ensemble spikes/s). That is about 0.04% of CA3, against 0.3 to 1% for linear summation and
  more than 10% in vivo. The route is off at that level, as a real CA1 would be: recall behaves as a threshold
  process, and weak traces support familiarity at most (Yonelinas 2001).
- **Direction against the control.** Main true pairs (0.75 active cells) sit below control never-true pairs (1.28).
  Any readout that increases with ensemble activity would give the plasticity-off control more false recall than the
  main runs have hits. So A0b's learning, as it stands, cannot pass test 1 through any such readout.
- **What this means.** A readout tuned to "see" A0b's trace would be detecting noise. The fix for detection belongs
  on the learning side (the sparsening seen in the diagnosis), after the readout is shown alive by D10.

## 9. Text of the future deviation (route; draft, not declared; number assigned when declared)

> ## Dxx (draft 2026-10-31; not declared; before any code or run of it): return route from CA3 through CA1 and deep entorhinal cortex to the event cells
>
> Why: the A0b diagnosis found both readouts silent by design. The D2/D4 return path (each ensemble cell to every
> cell of its group, fixed, 3.33 mV) has no anatomical counterpart: CA3 does not project to the entorhinal cortex
> (Ishizuka 1990). Owner, 2026-10-31, verbatim: "the neuro-auditor designs the readout fix from biology, not by
> raising weights until D10 passes. Recall leaves CA3 through CA1 and the deep entorhinal layers back to cortex
> (where the event representation lives); propose a return route along that pathway that a realistic ensemble
> volley can drive, with sources and the D10 targets of section 5." Design and arithmetic:
> audits/2026-10-31_readout_fix_plan_and_trace_measure.md.
>
> 1. Removed: the ens(G) to event-cell synapses of D2/D4 (2,160).
> 2. Added populations (section 7's cell limit holds: 4,746 of 6,000):
>    - CA1r: 12 per group, CA1 pyramidal parameters;
>    - EC5: 12 per group, pyramidal LIF, rest -65 mV, standing for deep entorhinal layer Vb;
>    - ECi: 36 interneurons, tau_int, ref_int, rest -65 mV.
>    Section 7's list of populations is amended to add "deep entorhinal output cells and their interneurons".
> 3. Connections, all fixed (no new plastic set; section 7's plasticity list unchanged):
>    - CA1r gets the ordinary CA1 inputs (CA3 p 0.10, 9 mV; EC p 0.08, 4.5 mV; CA1i p 0.30, 1.2 mV) and drives CA1i
>      (p 0.20, 1.5 mV);
>    - ens(G) to CA1r(G): p 1.0, w31 = 9.3 mV;
>    - CA1r(G) to EC5(G): p 1.0, 7.94 mV;
>    - EC to EC5: p 0.08, 4.5 mV;
>    - EC5(G) to event cells of G: p 1.0, 7.94 mV;
>    - ECi gets EC input (p 0.20, 2.5 mV) and input from EC5 and event cells (p 0.20, 16 mV);
>    - ECi inhibits EC5 and event cells (p 0.30, 3.0 mV).
>    All draws come from the circuit RNG after the existing wiring, in W.GROUPS order.
> 4. Derivations, fixed before any run:
>    - w31 = 0.015 x 13,059 / 1.2 / 12 x 0.68 mV: assembly fraction, Schaffer synapses per CA1 cell (Bezaire and
>      Soltesz 2013, the reported-bouton count), synapses per connection (Sorra and Harris 1993; Guzman 2016),
>      in-register model synapses, and the model jump with the integral of a 131 uV, 19.5 ms half-width unitary EPSP
>      (Sayer 1990);
>    - the low end of the 9.3 to 20.3 mV range is chosen because an ensemble volley without the cue's EC drive must
>      leave CA1 silent (Csicsvari 2000; Bittner 2015; Brun 2002);
>    - relay weight 7.94 mV = 15 / (12 x 0.1575): a fully synchronous in-register volley reaches threshold
>      (Chrobak and Buzsaki 1996; Pouille and Scanziani 2001; no unitary data exist for these synapses, so this is a
>      declared modelling choice);
>    - ECi values are reused from D4b and from the EC to DG-basket and CA3i to CA3 connections.
>    Other declared modelling choices: the in-register map, the register size 12, the place input to EC5 (Surmeli
>    2015), the ECi count.
> 5. Readouts: section 4 of TESTS_DECLARED is unchanged; CA1r is not part of the test 2 CA1 vector or the CA1
>    templates. Test 7, G1 and G2 apply to CA1r and EC5 (excitatory limits) and to ECi (interneuron limits), with no
>    exemption.
> 6. Build checks before D10, no recall read: world 1, circuit seed 101, lived days 1 and 2, main condition.
>    - (a) Test 7 day rates for every layer, new layers included.
>    - (b) After-discharge: 1 s after each event drive ends, the group's event cells and its ensemble return to at
>      most twice their pre-event 1 s rate.
>    - (c) No 300 ms window in which more than 1% of CA3 is above 100 Hz.
>    - (d) The CA1 active fraction on the daily guard cues, against D4b's.
>    A failure of (a) to (c) stops the deviation before D10, and the result is reported. The only change declared in
>    advance is the cholinergic encoding gate (Hasselmo and Schnell 1994), which needs its own entry and test 7
>    check. Because any choice made on seed-101 data overlaps D10's seeds, the D10 acceptance run then also uses
>    seeds 106 to 110 (D10 item 8).
> 7. Predicted D10 outcome, written before any run (arithmetic in the plan, sections 5 and 6):
>    - A2 and A3 pass with a wide margin;
>    - A1 passes only if the plant drives ens(G) to about 110 ensemble spikes/s or more; D10 estimated 36 to 180/s,
>      so A1 is uncertain;
>    - B fails as before;
>    - C passes as before;
>    - G2 is at risk from the loop.
>    A failure is reported as the D10 result for this version, and nothing is tuned in response.
> 8. D11: this is a new circuit version and needs its own D10 pass before any recall is scored.

## 10. Task 2: a declared measure of the weak A0b trace

### 10.1 Design (summary)
- Unit and items: 215 scored items per run (24 intact place cues at the freeze x 9 groups, minus (home, sleep)).
  Item value = ensemble cells of the group active in the 300 ms read.
- Pairing:
  - by item between a main run and its seed's plasticity-off run (same world, circuit seed, ensembles, cue times);
  - true against never-true within the pair.
  The statistic is the per-pair difference-in-differences.
- Weighting: equal item weights within a class, equal seeds within a world, equal worlds (D6g item 17).
- Test: exact two-sided sign-flip over the 25 pairs.
- Interval: hierarchical bootstrap (worlds, seeds, items).
- Status: exploratory and post hoc, because the diagnosis already saw the pooled means.

### 10.2 Minimum detectable effect (before computing; counts from the diagnosis, no new data read)
- Counts: 25 pairs; per pair about 515 / 25 = 20.6 true items aged 0 to 2 days and 4,595 / 25 = 183.8 never-true
  items.
- Standardised: two-sided alpha 0.05, power 0.80, n = 25, gives d_z of about 0.59 (paired t; the normal
  approximation gives 0.56).
- Raw units:
  - assume an item variance of the paired difference of about 1.9 (Poisson-like: main 0.44 to 0.75 plus control
    1.25 to 1.28; the main/control covariance is ignored, which is conservative);
  - the within-pair SE of the statistic is then sqrt(1.9 / 20.6 + 1.9 / 183.8) = 0.32 cells;
  - MDE about 0.59 x 0.32 = 0.19 cells with no spread between pairs, and about 0.59 x 0.37 = 0.22 cells with a
    spread of 0.2 cells.
- World level: 5 worlds allow at best two-sided p = 2 / 32 = 0.0625, so the world level is reported as a count of
  worlds with a positive value, never as a test.
- The pooled difference seen in the diagnosis, (0.75 - 0.44) - (1.25 - 1.28) = 0.34 cells, is above this MDE. A
  pass therefore mainly shows that it survives correct pairing and clustering, which is why the result stays
  exploratory.

### 10.3 Deviation text (next free number after D11; D8 and D9 were never used), to be committed before computing

> ## D12 (2026-10-31, before the measure is computed; exploratory, post hoc; no A0 test is passed, failed or rescored): a paired measure of the weak CA3 place-to-ensemble trace in the existing A0b runs
>
> Why: the A0b diagnosis (audits/2026-10-31_a0b_silent_readout_diagnosis.md, section 2) reported pooled values
> without a test.
> - Main runs: 0.75 of 12 ensemble cells active at true pairs aged 0 to 2 days, against 0.44 at never-true pairs.
> - Plasticity-off control: 1.25 against 1.28.
> Pairs within a run share a circuit, so pooled items are not independent. This entry declares one paired test of
> that difference, to be computed once on the existing A0b files, after this entry is committed. The measure was
> chosen after the pooled means were seen, so it is exploratory and post hoc. It is not a recall score, it passes
> or fails no A0, D10 or D11 item, and it changes no committed verdict. Design:
> audits/2026-10-31_readout_fix_plan_and_trace_measure.md, section 10.
>
> 1. Data.
>    - Exactly the 50 files w{12,14,18,19,22}_s{101,102,103,104,105}_{main,plastoff}.json in
>      results/a0b_cloud/results/a0b/; the sha256 of each is logged before it is read.
>    - Not used: world 1 (the tuning world, D6g item 19), anything in sealed/, the shuffle and evoff1 runs, and
>      every lesion state.
>    - A pair is used only if both files have a0.status "complete", both froze at the same L without fallback, their
>      ev_ensembles are identical and their freeze-time place probes have identical lived times. Otherwise the pair
>      is excluded and printed. An identity mismatch between paired files is a harness fault and stops the script.
> 2. Items.
>    - In each file: the intact place probes at the freeze (tag "place", state "intact", place 0 to 23) x the 9
>      event groups, minus (home, sleep) (D6d): 215 items.
>    - Truth and age come from the world rebuilt by cpm/world.py (world hash checked, D6h item 9), using
>      cpm/tests.py truth() and _age_days() at the probe's lived time t (D6g items 2 and 10).
>    - Classes:
>      - T02: true, age 0 to 2 days, with the bin edges of tests.t1;
>      - Told: true, age above 2 days;
>      - N: no occurrence at or before t.
> 3. Item value.
>    - a = the number of the 12 CA3 cells in ev_ensembles[g] with at least one spike in the probe's 300 ms CA3 read
>      (the probe's ca3 vector). A cell in two ensembles counts in both.
>    - Secondary values: s = the summed spikes of those cells; any = (a >= 1).
> 4. Per-pair statistic.
>    - For each item, d = a(main) - a(control).
>    - Delta(world, seed) = mean of d over T02 - mean of d over N, with equal item weights within each class.
> 5. Estimate: T = the mean over the 5 worlds of the mean over each world's seeds of Delta.
> 6. Test.
>    - H0: within each (world, seed) the main and control labels are exchangeable, so Delta is symmetric about 0.
>      Two-sided.
>    - Exact sign-flip: all 2^n sign vectors over the n used pairs (n = 25 expected), T recomputed with the same
>      weights; p = (number of vectors with |T*| >= |T|) / 2^n.
>    - Alpha 0.05. This is the only test of this measure.
> 7. Interval.
>    - Hierarchical bootstrap, 10,000 resamples, numpy default_rng(20261031): worlds with replacement, then seeds
>      within each world with replacement, then, within each pair, the T02 items and the N items with replacement.
>    - Each item keeps its main and control values together.
>    - The 95% interval of T is the percentile interval.
> 8. Reported.
>    - T in ensemble cells and as T/12, with its interval and p.
>    - The main-only and control-only (T02 - N) differences with bootstrap intervals.
>    - d_z = mean / SD of Delta over the pairs.
>    - The number of pairs and of worlds with a positive value; T leaving out each world in turn; the item counts per
>      pair.
>    - Descriptive only (intervals, no p): the same statistic for s and for any; Told against N; the event-cell
>      group rate (the frozen readout) with the same statistic.
>    - Minimum detectable effect stated beforehand: d_z of about 0.59, about 0.19 to 0.22 cells (plan, section
>      10.2).
> 9. Wording.
>    - If p < 0.05, the interval excludes 0 and T > 0: "Exploratory, post hoc: in A0b, a place cue at the freeze
>      activated more cells of the CA3 ensembles of events that happened at that place in the last 0 to 2 lived days
>      than of ensembles of events never there, relative to the plasticity-off control (T = x of 12 cells, 95%
>      interval [l, u], exact sign-flip p = y, n pairs, 5 worlds). The fixed readouts did not carry this difference
>      to the event cells or to CA1. It is a weak stored bias in CA3, not recall, and it passes no A0 test."
>    - If p >= 0.05 or the interval includes 0: "Exploratory, post hoc: the pooled difference reported in the
>      diagnosis did not hold under per-run pairing with the plasticity-off control (T, interval, p). By this
>      measure A0b shows no reliable stored place-to-ensemble bias in CA3."
>    - If p < 0.05 and T < 0: the same form, stating the opposite direction, reported as found.
>    - Never used for this measure: "recall", "recalled", "remembers", "retrieval", "memory of the event", "partial
>      or weak recall", "learned what happened where", or "significant" without "exploratory, post hoc".
>    - The measure is never pooled with world 1, never counted toward A0-1a to A0-1f, A0-2a, D10 or D11, and never
>      cited as evidence that a readout is alive.
> 10. Order and cost.
>    - This entry is committed first.
>    - The script a0/trace_measure.py (new file, no frozen code edited) is committed with its sha256 before it opens
>      any run file.
>    - One run on the PC, one process, Below Normal, after checking that AION2 is not running; the exact enumeration
>      of 2^25 = 33,554,432 sign vectors is done in chunks.
>    - Output to results/a0b_trace/ (json and md, sha256 logged).
>    - Every table carries "Stage A0. Mechanism only, synthetic data. Not a Stage A result." and "exploratory, post
>      hoc".
>    - The neuro-auditor reviews the output before any statement is written.
>    - Money cost 0.

## 11. Confirmed against inferred

- **Confirmed** (run files, code, verified sources):
  - every A0b run is complete and frozen at L 5 without fallback;
  - ensembles are identical between main and control (w12 s101);
  - event-cue CA1 is at 0 spikes and CA1i at 0.04 Hz;
  - on place cues: CA1 at 70 of 400 cells active, CA1i at 6.3 Hz, CA3i at 16.6 Hz (main);
  - circuit constants and probe code;
  - the source facts marked "abstract" or "full text" in section 1.
- **Inferred:**
  - synapses per connection (1.2);
  - the connection probability (0.027 to 0.058);
  - the EPSP integral (3.4 mV ms);
  - every rate in sections 5 to 7 (Siegert estimates, calibrated on CA1 within 0.7 to 2.6 points);
  - the loop behaviour;
  - the MDE in raw units, which assumes a Poisson-like item variance.
- **Not verified:** the deep EC unitary values and counts listed in section 1.

## 12. What is right already

- The diagnosis and D10 isolated the readout limit without touching sealed data or tuning anything. D10's section 5
  gave clear targets that a biological design can be checked against before any run.
- The circuit's CA3 to CA1 connection probability (0.10) is already in the biological range; what was missing is
  the in-register convergence that a 1:256 to 1:512 downscale needs, not a new kind of synapse.
- Keeping plasticity to sets 1 to 3 protects the claim that L0 removes the memory; the fixed route keeps that true.
