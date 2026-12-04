# Simulator memory and real-time literature (written 2026-11-05, extended 2026-11-06; literature and public code only, no runs, 0 EUR)

Tags: VERIFIED (read in full text, doc page or source code), ABSTRACT-ONLY, DERIVED (my arithmetic from a verified item), NOT FOUND.
Nothing here is filled from memory. Where a number is only in a figure, it is NOT FOUND (text gave none).
Fact rows: F1570 onward (see facts/facts.csv, used-in this file).

## Searches run

PubMed esearch and Europe PMC search were failing, so they were not used. Access date 2026-11-05 and 2026-11-06. No email was sent to any service.

Full texts read (fetched through doi.org, then HTML stripped, or the publisher or bioRxiv PDF):
- Kunkel 2014 Front Neuroinform doi:10.3389/fninf.2014.00078 (full text)
- Jordan 2018 Front Neuroinform doi:10.3389/fninf.2018.00002 (full text)
- Zenke and Gerstner 2014 Front Neuroinform doi:10.3389/fninf.2014.00076 (full text) plus Auryn source on GitHub (fzenke/auryn: src/auryn/auryn_definitions.h, ComplexMatrix.h, DuplexConnection.h, STDPConnection.h)
- Knight and Nowotny 2021 Nat Comput Sci doi:10.1038/s43588-020-00022-7: journal page gave abstract only; the bioRxiv preprint PDF (doi:10.1101/2020.04.27.063693, via OpenAlex oa_url) was read in full. Published version may differ from the preprint.
- GeNN source on GitHub (genn-team/genn): include/genn/genn/synapseMatrixType.h, synapseGroup.h, docs/building_networks.rst, docs/simulating_networks.rst
- Golosio 2021 Front Comput Neurosci doi:10.3389/fncom.2021.627620 (NeuronGPU, full text)
- Knight 2021 PyGeNN doi:10.3389/fninf.2021.659005 (full text)
- Stimberg 2019 Brian2GeNN doi:10.1038/s41598-019-54957-7 and Alevi 2022 Brian2CUDA doi:10.3389/fninf.2022.883700 (full texts)
- Brian2 source (brian-team/brian2: core/core_preferences.py, synapses/synapses.py, synapses/cythonspikequeue.pyx) and Brian2 docs user/running.html
- Rhodes 2018 sPyNNaker doi:10.3389/fnins.2018.00816 (full text)
- Pfeil 2012 doi:10.3389/fnins.2012.00090 (page read; abstract line used)
- Gupta 2015 arXiv:1502.02551 (full text)
- Brette 2007 review doi:10.1007/s10827-007-0038-6 via PMC2638500 (full text)
- Hanuschkin 2010 doi:10.3389/fninf.2010.00113 (intro only), Henker 2012 doi:10.1007/s10827-011-0353-9 (abstract only), Urbizagastegui 2024 doi:10.3389/fnins.2024.1450640 (full text, no byte numbers extracted)
- ANNarchy: Dinkelbach/Bernhardt 2022 doi:10.3389/fninf.2022.877945 and docs annarchy.github.io/manual/Connector.html
- Abstracts only (OpenAlex abstract_inverted_index): Davies 2018 Loihi (publisher elided abstract), Chou 2018 CARLsim 4 (doi:10.1109/ijcnn.2018.8489326), van Albada 2018 (doi:10.3389/fnins.2018.00291), Rhodes 2019 (doi:10.1098/rsta.2019.0160), Morrison 2007 (doi:10.1162/neco.2007.19.6.1437)
- Loihi 2 arXiv:2111.03746 (read; no weight-bit, plasticity or real-time numbers found)
- NEST docs (running_simulations, random_numbers pages) and GitHub issue search "checkpoint", "save network", "snapshot" in nest/nest-simulator

Exact query strings (OpenAlex works search unless noted; several were rate limited, 429, and retried later):
1. "Larger GPU-accelerated brain simulations with procedural connectivity" (429; fetched by DOI instead)
2. "Spiking network simulation code for petascale computers" (429; DOI instead)
3. "Extremely scalable spiking neuronal network simulation code" (429; DOI instead)
4. "Limits to high-speed simulations of spiking neural networks using general-purpose computers" (hit)
5. "Simulation of Large-Scale Spiking Neural Networks on GPUs NEST GPU Golosio" (hit)
6. "Brian2GeNN" (hit); "Brian2CUDA" (429)
7. "SpiNNaker synaptic matrix 16-bit weights" (429); then "SpiNNaker synaptic row 32-bit synaptic word weight delay target" (429)
8. "Is a 4-bit synaptic weight resolution enough constraints on enabling spike-timing dependent plasticity in neuromorphic hardware" (429; DOI used)
9. "stochastic rounding STDP low precision weights spiking" (429); "reduced precision weights STDP spiking network learning outcome 8-bit 16-bit stochastic rounding" (429)
10. "Loihi neuromorphic manycore processor with on-chip learning synaptic memory bits" (429); retry "Loihi A Neuromorphic Manycore Processor with On-Chip Learning" (hit)
11. "CARLsim 4 memory synapse GPU" (hit); "ANNarchy parallel simulator rate-coded and spiking neural networks sparse matrix" (hit)
12. "Deep learning with limited numerical precision stochastic rounding" (429; arXiv id used)
13. "Stochastic rounding and reduced-precision fixed-point arithmetic for solving neural ordinary differential equations" (429, not retried: NOT SEARCHED successfully)
14. "Accuracy evaluation of numerical methods used in state-of-the-art simulators for spiking neural networks" (hit)
15. "A general and efficient method for incorporating precise spike times in globally time-driven simulations" (hit)
16. "event-driven STDP synapse update on presynaptic spike postsynaptic history trace lazy" (hit: Urbizagastegui 2024)
17. Semantic Scholar graph API by DOI for Brette 2007 and Davies 2018 (others 429)
18. GitHub issue search (nest/nest-simulator) for "checkpoint", "save network", "snapshot": no relevant issue

Not done (say so plainly): Semantic Scholar and Crossref were barely used because of rate limits; no systematic search for float16 or bfloat16 STDP weights returned results (NOT FOUND, search 9 failed on 429); Loihi weight bits not retrieved; NEST GPU bytes per connection not retrieved; Brian2/Brian2CUDA/ANNarchy bytes per synapse not documented in the papers read.

## Memory table (bytes per synapse)

| Simulator | Technique | Bytes per static synapse | Bytes per plastic synapse | What is stored | Limits with plasticity | Source and tag |
|---|---|---|---|---|---|---|
| NEST 3g kernel (2.2) | C++ synapse object per synapse in per-thread arrays | 48 B (+136 B intermediate infrastructure when a target list holds one synapse) | 48 B (stdp_pl_synapse_hom same as static) | object with vtable, target, weight, delay, type, trace | memory per object does not rise with STDP, but 184 B effective at extreme sparseness | Kunkel 2014 Sec. 2 text, VERIFIED |
| NEST 4g kernel | slimmed object: 2 B target index, 4 B type+delay, 8 B double weight, 2 B pad | 16 B | 24 B (adds 8 B double trace; 22 B data, 2 B padding) | index, weight, delay, trace | trace per synapse; 8 B vtable per target list; neuron objects about 1000 B, 24 B sparse-table overhead per local neuron | Kunkel 2014 Sec. 2, VERIFIED |
| NEST 5g kernel | two-tier target data in 8 B bitmask words (rank, thread, location) | NOT FOUND in text read (target data 8 B per source-target entry, VERIFIED) | NOT FOUND; text says STDP synapse object grew because each now stores the last-spike time of its source | as above | 10^6 neurons, almost 10^10 plastic synapses ran on 8192 processes (JUQUEEN) | Jordan 2018 Sec. 2.5, 3, VERIFIED |
| Auryn | CSR-like ComplexMatrix, forward only for static | 8 B (4 B unsigned int column index + 4 B float weight; delays axonal, none per synapse) DERIVED from code | about 20 B on 64-bit: forward 8 B + backward matrix of pointers to weights (8 B pointer + 4 B index) DERIVED from code | column index, float32 weight, pointer in backward matrix; traces are per neuron | backward matrix needed for postsynaptic-spike updates; no byte figure in the paper | auryn_definitions.h (AurynWeight = float, NeuronID = unsigned int), ComplexMatrix.h, DuplexConnection.h (BackwardMatrix = SimpleMatrix<AurynWeight*>); bytes DERIVED |
| GeNN SPARSE | CSR, uint32 index (narrow uint16 or uint8 optional), state variable per synapse | about 8 B (4 B index + 4 B float) DERIVED; paper says spike propagation touches about 8 B | same weight storage; a transpose index for postsynaptic learning NOT VERIFIED | index + variables (weight, plus any per-synapse trace) | setNarrowSparseIndEnabled exists (VERIFIED, header) | Knight 2021 preprint Sec. 1; synapseMatrixType.h; synapseGroup.h |
| GeNN BITMASK | 1 bit per possible synapse | 1 bit per pre-post pair (breaks even at about 3% density) | not allowed: no state variables | bit array | no weights, no plasticity | synapseMatrixType.h comment, VERIFIED |
| GeNN PROCEDURAL | connectivity and weights regenerated on the fly each time a spike is propagated; RNG stateless per row | about 0 B | NOT POSSIBLE: all state variables must be constant or generated | nothing per synapse | plastic weights must be stored; PROCEDURAL_KERNELG and TOEPLITZ hold weights in a shared kernel (convolution style), whether kernel weights may be plastic: NOT FOUND | synapseMatrixType.h; Knight 2021 preprint Discussion, VERIFIED |
| GeNN procedural + stored weights (proposal) | connectivity regenerated, weights stored | n/a | weight only (4 B), "potentially halving" memory; but STDP needs postsynaptic spikes so a lookup table is needed, "would further erode memory savings"; authors suggest simulating plastic and non-plastic synapses separately | float weight | not implemented in the paper | Knight 2021 preprint Discussion, VERIFIED (statement of proposal only) |
| Brian2 (numpy, cython, C++ standalone) | arrays per synaptic variable; _synaptic_pre and _synaptic_post int32; spike queue of int32 | 16 B at default: 4+4 index + 8 B float64 weight (12 B at float32). DERIVED | 16 B + 8 B per extra per-synapse variable (e.g. two traces: 32 B; float32 gives 20 B). DERIVED | pre index, post index, weight, delay if heterogeneous (float), any synaptic trace variable | core.default_float_dtype default float64, may be float32 (VERIFIED, core_preferences.py); not documented in bytes | brian2 source, VERIFIED for dtypes; bytes DERIVED |
| Brian2CUDA | CSR-like (YALE) synapse-id array sorted by presyn; for STDP a second matrix sorted by postsyn | NOT FOUND | NOT FOUND; a second index matrix is added for STDP (VERIFIED) | synapse ids, per-variable arrays | bytes not in paper | Alevi 2022 Methods, VERIFIED |
| Brian2GeNN | uses GeNN storage; single or double precision both benchmarked | NOT FOUND | NOT FOUND | as GeNN | small float differences vs double (VERIFIED text) | Stimberg 2019 |
| SpiNNaker (sPyNNaker) | synaptic row per source neuron in SDRAM, packed words | 4 B (32-bit word: 16-bit weight, 8-bit target index, 1-bit type, 4-bit delay, 3 spare) | 4 B (16-bit weight in plastic region + 16-bit fixed half-word with index, type, delay) plus a presynaptic event-history header per row | packed word; postsyn traces per neuron | weights 16-bit fixed point; target index only 8 bits so a core holds at most 256 post neurons per row block | Rhodes 2018 Sec. on synaptic rows (Fig. 8), VERIFIED |
| Loihi | NOT FOUND in the open text read | NOT FOUND | NOT FOUND | | | Loihi 2 arXiv text had no such figure |
| NEST GPU / NeuronGPU | connections built in RAM then copied to GPU | NOT FOUND | NOT FOUND | | connections created in CPU RAM first (VERIFIED) | Golosio 2021 |
| CARLsim | | NOT FOUND | NOT FOUND | | | abstract only |
| ANNarchy | formats LIL, CSR, COO, ELL etc.; docs say shared-weight projections and "save a lot of memory" | NOT FOUND | NOT FOUND | | double precision default is not switched to single automatically (VERIFIED text, Dinkelbach 2022) | Dinkelbach 2022; ANNarchy docs |
| Forward-only STDP idea | postsynaptic traces fetched when a presyn neuron is active; no reverse memory access | n/a | avoids the transposed copy | | Urbizagastegui 2024 (full text, no byte numbers extracted), VERIFIED for the idea only | |

Notes on the memory table:
- Static to plastic, the largest published jump is NEST 4g: 16 B to 24 B (+8 B trace per synapse). Auryn adds a backward pointer matrix (about +12 B, DERIVED). SpiNNaker stays at 4 B by keeping only the weight per synapse and one history header per row.
- No simulator found stores weights below 16 bit except SpiNNaker (16 bit) and hardware (FACETS 4 bit). None of the software simulators read stores weights as 16-bit or float16 by default.

### Precision studies
- Pfeil 2012 (FACETS hardware, 4-bit weights): "4-bit resolution ... sufficient within the scope of our network benchmark" for STDP (abstract line, VERIFIED). Benchmark-specific; the paper also shows equilibrium weights with 4 bits partly collapse onto discrete values (Fig. text, VERIFIED).
- Gupta 2015 (deep nets, not spiking): 16-bit fixed point works with stochastic rounding and fails with round-to-nearest (abstract, VERIFIED). No STDP study was found with stochastic rounding (NOT FOUND, search 9 failed).
- Auryn paper: repeating runs with double precision "did not have a strong impact on the steady state weight distribution" (VERIFIED), i.e. float32 weights are fine in that plastic test. Zenke and Gerstner state Auryn uses single precision for speed.
- van Albada 2018 (abstract): SpiNNaker with fixed point and NEST "reach a similar accuracy" for the microcircuit (ABSTRACT-ONLY).
- float16 or bfloat16 STDP weights: NOT FOUND.

### Shared wiring across instances and checkpoint/restore
- GeNN batching: "Parameters and sparse connectivity are shared across all batches"; state variables are shared or duplicated per VarAccess (docs/building_networks.rst, VERIFIED). This is the closest published support for one wiring, many networks (batch size example 512 in docs).
- NEST: no documented checkpoint or restore found in the docs pages read or in a GitHub issue search (NOT FOUND, not the same as absent).
- Brian2: network.store() and restore(); "the state of a network can also be stored on disk with the optional filename"; restore does not re-create the network (docs running.html, VERIFIED).
- Auryn: ComplexMatrix has boost serialization of row pointers, column indices and state vectors (save and load code in ComplexMatrix.h, VERIFIED in code); whether the simulator-level checkpoint is bit-identical: NOT FOUND.
- GeNN: state variables pulled and pushed between device and host by user code (docs simulating_networks.rst); no built-in checkpoint verified (NOT FOUND).

## Real-time table (question added 2026-11-06)

Our model for reference: 24,000 cells, 10.7 M synapses, 6.5 M plastic (61%), 0.25 ms step, numba, one CPU core, 5.1 x slower than real time (given by owner, not re-measured here).

| System | Neurons | Synapses and plastic share | Rule | Step | Hardware and cores | Real-time factor | Recordings | Source and tag |
|---|---|---|---|---|---|---|---|---|
| Auryn, 25k plastic network (Zenke 2013 model) | 25,000 (20k E, 5k I) | about 3.4e7; about 2e7 plastic (59%) | triplet STDP | NOT FOUND for this model (0.1 ms Euler is stated for the Vogels-Abbott runs) | dual Xeon E5-2670 nodes, single machine up to 16 cores, 4-machine Ethernet | paper: "real-time simulations of different plastic network models are possible in parallel"; run time floor about 1/10 of real time; single-core number only in Fig. 6D: NOT FOUND in text | NOT FOUND | Zenke and Gerstner 2014 abstract and Sec. 2.3.2, VERIFIED |
| Auryn and NEST, Brunel 10k plastic | 10,000 | 1e7 static; weight-dependent STDP version with 6.4e7 plastic synapses as written | STDP | delays 0.8 ms; step NOT FOUND | NEST 2.2.2 and Auryn, cluster | plastic run time up about 3x more in NEST than Auryn; absolute factor in Fig. 9 only: NOT FOUND | NOT FOUND | same paper, VERIFIED |
| Auryn, Vogels-Abbott benchmark (static) | 4,000 | NOT FOUND in the text read | none | 0.1 ms | single core | NEST and Auryn faster than real time; Brian (version of 2014) about 3x slower than real time | NOT FOUND | same paper, VERIFIED (text); synapse count NOT FOUND |
| PyGeNN Pavlovian conditioning | 1,000 Izhikevich (800 E, 200 I) | synapse count NOT FOUND in text read; all excitatory plastic | three-factor STDP with eligibility trace (Izhikevich 2007) | 0.1 ms (stated as requirement of the model; Izhikevich Euler 2 x 0.5 ms and 1 ms substeps) | Titan RTX, GTX 1650, Jetson Xavier NX; one GPU | 62x to 72x faster than real time on Titan RTX and GTX 1650; abstract: "almost two orders of magnitude" | spikes recorded in the first and last 50 s only (with recording system), VERIFIED | Knight 2021 PyGeNN Sec. 2.6, 3, VERIFIED; limit: model too small to fill the GPU, per-step host sync dominates at 0.1 ms |
| NeuronGPU (NEST GPU), balanced STDP network | up to 1,000,000 Izhikevich | 1e8 connections (100 per neuron); excitatory synapses plastic (share not stated; E fraction 80% would be DERIVED 80%) | pair STDP, lambda 0.001 (weights hardly change) | 1 ms, two Euler substeps | Tesla K80 for the STDP comparison; RTX 2080 Ti for microcircuit | STDP: "about 59% faster than CARLsim 4" at 10^6 neurons; absolute seconds per second only in Fig. 12B: NOT FOUND in text. Microcircuit (static, 77k neurons, 3e8 synapses): "very close to real time" on RTX 2080 Ti | NOT FOUND | Golosio 2021 Sec. 2, 3, VERIFIED |
| PyGeNN microcircuit (static) | 77k | about 3e8, static | none | 0.1 ms | desktop GPU | faster than real time with recording system (value in figure) | spikes recorded | Knight 2021 PyGeNN, VERIFIED text |
| CARLsim 4 | up to 8.6 M | 0.48 billion | NOT FOUND | NOT FOUND | 4 GPUs | up to 60x speedup over single-thread CPU; "real-time constraints" mentioned | NOT FOUND | Chou 2018 abstract, ABSTRACT-ONLY |
| NEST 5g on JUQUEEN | more than 1e6 | almost 1e10, plastic E-E | STDP | resolution NOT FOUND for this benchmark (0.1 ms mentioned as typical) | 8192 MPI processes, hybrid threads | 16 s wall for 1 s biological time (16x slower than real time) | NOT FOUND | Jordan 2018 Sec. 3, VERIFIED |
| SpiNNaker, cortical microcircuit | about 77k to 80k | 0.3 billion, static | none | 1 ms (hardware timer 200,000 cycles at 200 MHz) | multi-board SpiNNaker | real time (10 s of biology in 10 s wall) with heterogeneous parallelization; HPC 3x slowdown and GPU 2x slowdown reported for the same model | NOT FOUND | Rhodes 2019 abstract, ABSTRACT-ONLY; van Albada 2018 abstract; Rhodes 2018 for 1 ms, VERIFIED |
| SpiNNaker, plastic at our size | n/a | n/a | pair-based STDP supported, history in the row | 1 ms | | NOT FOUND (no plastic real-time run at 10^4 to 10^5 neurons found in text read) | | Rhodes 2018, VERIFIED that STDP exists; number NOT FOUND |
| Loihi | | | | | | NOT FOUND | | |
| Brian2 numba or C++ standalone, plastic | | | | | | NOT FOUND (Brian2GeNN and Brian2CUDA have STDP benchmarks but speeds are only in figures) | | Stimberg 2019; Alevi 2022 |

Plain statement: at 2.4e4 neurons with 6.5e6 plastic synapses, a real-time or faster plastic run on commodity CPUs is claimed only by Auryn (MPI, several cores, 20 M plastic synapses at 25k neurons, "possible in parallel simulations"), with the single-core factor not given in the text. On GPUs (GeNN, NeuronGPU) plastic networks are reported fast but the sizes read are either 1,000 neurons (62x to 72x) or 10^6 neurons at 1 ms step (relative to CARLsim only). I found no published single-core plastic run at our size with a real-time factor in the text. Our 5.1 x slower on one core is therefore not contradicted by anything verified here; the single-core Auryn number is the one to extract from Fig. 6D of Zenke and Gerstner 2014.

### Per-spike (lazy, event-driven) plastic updates
- NEST: STDP weight update is done on arrival of a presynaptic spike, using the stored last-spike time of the synapse source and the postsynaptic neuron's spike history (Jordan 2018: each STDP synapse stores the last spike time of its source; neurons keep history). VERIFIED statement; mechanism text from Kunkel and Jordan.
- Auryn: weight update done "immediately" at each postsynaptic firing for all presynaptic partners (needs the backward matrix), and traces decay by multiplication per step or computed on spike (Zenke 2014 Sec. 2.4, VERIFIED). Delays are axonal only as a consequence.
- SpiNNaker: presynaptic event history stored in the plastic region of the row; updates processed when the row is fetched (Rhodes 2018, VERIFIED).
- Urbizagastegui 2024: updates only on forward access with postsynaptic traces fetched on a presynaptic spike, removing the reverse access.
- Brette 2007: event-driven STDP is exact for neuron models with a closed-form spike time; clock-driven simulation needs a step smaller than the minimum delay for exactness (VERIFIED).
- None of the sources gives a measured saving of per-spike over per-step plasticity at our size (NOT FOUND).

### What limits the step size
- Delay: clock-driven exactness needs step <= minimum delay (Brette 2007); NEST and Auryn communicate every min-delay (Jordan 2018; Auryn Fig. on delay values). Small steps make synchronization costly (PyGeNN at 0.1 ms: per-step host sync "disproportionately expensive").
- Accuracy: spike times snap to the grid; error depends on neuron model and input (Hanuschkin 2010 intro, VERIFIED; Henker 2012 abstract: "importance of spike-time accuracy for the simulation of STDP", ABSTRACT-ONLY).
- Stability: Euler with tau_m small; Auryn uses Euler 0.1 ms; Auryn shows Euler at 0.4 ms against NEST RKF4(5) at 0.1 ms with a rate-correlation figure (value in figure only: NOT FOUND in text).
- Hardware: SpiNNaker fixed 1 ms real time; shorter steps need slowed-down runs (van Albada 2018 abstract, ABSTRACT-ONLY).

### Published accuracy at 0.1, 0.25, 0.5, 1 ms (LIF and STDP)
- Brette 2007 (citing Rudolph and Destexhe 2007): one LIF neuron (tau_m 4.424 ms), 1,000 plastic synapses, A+ 0.005, A-/A+ 1.05, tau+ and tau- 20 ms, g_max 0.4, Poisson 5 Hz. Over 1,000 s the clock-driven 0.1 ms run had an average rate about 10% higher than event-driven, and approached the event-driven value only when the resolution was finer by two orders of magnitude. Synaptic weight distributions differed. VERIFIED (text and Fig. 5).
- Same review: static single LIF, 250 Hz input, resolutions 0.1, 0.01, 0.001 ms vs event-driven: differences appear early; for a small 15 x 15 all-to-all network the exact timing of synchronous events changes with resolution. VERIFIED.
- Auryn: 0.4 ms Euler vs NEST 0.1 ms reference, Vogels-Abbott (static), rates correlated (r in figure only).
- A head-to-head table of 0.1 / 0.25 / 0.5 / 1 ms with LIF plus STDP: NOT FOUND. No source tested 0.25 ms specifically.

## What this means for us (MINE)

1. Memory: our 8,000-cell CA3 job at 4.2 to 4.7 GB is far above any simulator figure above if the synapse count is similar to ours; the published per-synapse costs are 4 B (SpiNNaker), 8 B (Auryn static, GeNN sparse), 16 to 24 B (NEST 4g), 16 B plus extra variables (Brian2, DERIVED). Our job's bytes per synapse should be computed from the actual array dtypes before any redesign (not done here; needs the code, which I did not touch).
2. The two plastic-memory levers with published support: (a) store only weight (float32, or 16-bit as SpiNNaker does) per plastic synapse with the index once, and keep traces per neuron, not per synapse (Auryn, SpiNNaker, GeNN); (b) avoid a transposed copy by updating from the forward direction (Urbizagastegui 2024) or accept Auryn's 12 B backward cost.
3. Procedural connectivity cannot hold plastic weights (GeNN header and preprint). It could regenerate wiring while storing weights, "potentially halving" memory; the authors say the postsynaptic lookup erodes this. Not a low-effort win for plastic CA3 to CA3.
4. Many brains: GeNN shares sparse connectivity across batched copies (docs). Same idea (one index array, per-instance weights) is the published route; per-instance cost then falls to the weight (4 B float32 or 2 B 16-bit, the latter is DERIVED and no STDP precision study supports it, NOT FOUND).
5. Weight precision: evidence for float32 is solid (Auryn double vs single, VERIFIED); for 16-bit fixed with stochastic rounding there is a DNN study (Gupta 2015) and a 4-bit hardware STDP study (Pfeil 2012, benchmark-specific) but no STDP-with-rounding study (NOT FOUND). Any 16-bit change needs its own pilot against our learning outcome.
6. Real time: the only plastic real-time claims are Auryn on MPI cores, PyGeNN on a GPU for 1,000 neurons, and NeuronGPU relative to CARLsim. Nothing found at 2.4e4 neurons on one CPU core. A 0.25 ms step sits between the 0.1 ms step used by Auryn, GeNN and NEST and the 1 ms of SpiNNaker and NeuronGPU; the only published accuracy test (Brette 2007) shows that even 0.1 ms clock-driven STDP shifts the rate by about 10% and changes weight distributions in that setup, so 0.25 ms should be checked with a paired step-size test (0.1 vs 0.25 ms) on our own rule before relying on it.
7. Checkpoint: Brian2 store/restore to disk is documented; for numba the simplest equivalent is saving weight and state arrays plus the RNG state; bit-identical resume is not claimed by any source read (NOT FOUND).
