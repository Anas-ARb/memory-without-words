# Cheap Gaussian source for a LIVE mode: literature and documentation (2026-11-06)

Scope: literature and source reading only. No simulation run, no code edited. Facts are in facts/facts.csv rows F1593 to F1617 (this file is their used-in). Tags: VERIFIED (full text or source code read, location given), ABSTRACT-ONLY, DERIVED (computed or reasoned by me), NOT FOUND.

Context: about 14,000 cells x 4,000 steps = 5.6e7 normals per simulated second; numba `np.random.normal()` 17.3 ns and about 78% of run time (owner's measurement, not re-measured here).

## Searches run

- Facts first: grep of facts.csv, papers/INDEX.md, README.md for ziggurat, gaussian, xoshiro, philox, box-muller, random123, wallace, noise table: no hits on RNGs (only unrelated Gaussian fields F0635, F1293).
- Source code read (raw GitHub, main/master, 2026-11-06): numba (`np/random/legacy.py`, `cpython/randomimpl.py`, `np/random/distributions.py`, docs `numpysupported.rst`, `pysupported.rst`), GeNN (`backends/cuda/backend.cc`, `code_generator/standardLibrary.cc`, `backendBase.h`), NEST (`random_manager.cpp`, `random_generators.h`, `models/noise_generator.cpp`), sPyNNaker (`synapse_expander/rng.c`), spinn_common (`normal.h`), Brian2 (`docs_sphinx/advanced/random.rst`), wyhash README.
- Papers with full text read: Doornik 2005 (doornik.com preprint), Thomas et al. 2007 ACM CSUR (author copy at doc.ic.ac.uk), Blackman and Vigna 2021 (arXiv 1805.01407), Salmon et al. 2011 Random123 (author PDF), Brent 1997 Wallace report (arXiv 1004.3114). Abstract only: Marsaglia and Tsang 2000 (JSS page). NumPy performance docs page and numba-examples `simd.ipynb` read.
- OpenAlex title searches (about 20) for ziggurat, Doornik, Random123, Thomas, Wallace, xoshiro, PCG, GeNN, Brian2GeNN/CUDA, SpiNNaker, Loihi, noise-table reuse, LIF tail truncation, Euler-Maruyama LIF. Semantic Scholar returned HTTP 429 once and was not retried. Crossref used once for the Thomas abstract. WebSearch x6 (Loihi noise, NEST GPU noise, numba vectorisation, two noise-table queries, Langevin tables).
- Not reachable or not read: Europe PMC and PubMed (down per task), Nature page for Knight and Nowotny 2021 (login redirect), Frontiers Brian2CUDA full text beyond the first 100k characters (no RNG statement in the part read), O'Neill PCG report (not read), Davies 2018 Loihi.

## Direct answer to "who does what" (independent working examples)

At least 4 independent simulators/codes were checked in source, plus 2 fast-numeric libraries. None of them ships a reused-table noise source for per-step neuron noise.

| System | Normal source | Evidence |
|---|---|---|
| Brian2 runtime/cython | numpy MT19937, bulk buffer refilled (fresh numbers) | docs random.rst, VERIFIED |
| Brian2 standalone | randomkit MT (same as numpy legacy) | VERIFIED |
| NEST | mt19937_64 + `std::normal_distribution`, per thread; Philox/Threefry selectable; `noise_generator` draws once per `dt` steps | source, VERIFIED |
| GeNN GPU | per-neuron Philox4x32-10 state, `curand_normal` | source, VERIFIED |
| GeNN CPU | one global host RNG, `standardNormalDistribution` | source, VERIFIED |
| sPyNNaker (SpiNNaker) | KISS64 uniform then 16-bit inverse-CDF table plus tail polynomial, s16.15 (used in synapse expander, not found for per-step noise) | source, VERIFIED for what it covers |
| Loihi | per-core LFSR source (secondary web hit only) | NOT FOUND in primary |
| CARLsim, NEST GPU | not read | NOT FOUND |
| NumPy Generator | ziggurat on PCG64 (default) | docs timing table, VERIFIED |

## Comparison table

| Method | ns or cycles per value | Statistical tests | Known artefacts | Source / tag |
|---|---|---|---|---|
| numba `np.random.normal` (polar + cache on MT19937, 2.55 MT words/normal, log+sqrt+div per pair, rejection loop) | 17.3 ns (owner); numpy legacy RandomState 56.8 ns bulk | MT19937 passes most of BigCrush except LinearComp (Blackman-Vigna Table 1 lists LC failure for MT19937-64) | branchy, stateful, not vectorisable | numba source VERIFIED; numpy docs VERIFIED |
| Original ziggurat (Marsaglia-Tsang 2000) | 15 M/s on 400 MHz (about 27 cycles) | fails Crush collision test, with SHR3 and with MWC8222 (Doornik Table I) | low 7 bits choose the box and are also part of the value, so x and y are dependent | abstract ABSTRACT-ONLY; Doornik VERIFIED |
| Doornik ZIGNOR/VIZIGNOR | 1e9 values: 17.2 to 49.2 s vs polar 79.6 to 85.7 s (2005 CPUs); polar/VIZIGNOR 2.55x (P4) to 4.6x (Athlon) | 0 failures in Crush and BigCrush after Phi transform | needs two random words or disjoint bits | Doornik Table I, III VERIFIED |
| numba/numpy `Generator.standard_normal` (256-layer ziggurat, index 8 bits + sign + 52 bits from one 64-bit word) | numpy bulk: 8.3 (SFC64), 10.8 (PCG64), 12.0 (Philox), 13.9 ns (MT19937) | disjoint bit fields, so Doornik defect absent by construction (DERIVED from reading the code); no test of numba's port found | numba says Generator support is not thread-safe | numba source VERIFIED; numpy docs VERIFIED |
| xoshiro256++ / xoroshiro128++ (uniform source) | 0.86 / 0.95 ns per 64 bits; 0.34 cycles/byte; AVX2 four-lane 0.30 ns; MT19937-64 8.22 ns; SplitMix 1.14 ns | no systematic BigCrush failure; Hamming-weight test clean to 1e15 bytes (++), xoroshiro128+ fails at 5e12 bytes | + variants: lowest bits linear; use top 53 bits for doubles (1.15 ns per double) | Blackman-Vigna Table 1, Sect. 5 VERIFIED |
| PCG64 | 3.1 ns per double bulk in numpy; cycles from the PCG paper | not read in the PCG paper | not read | numpy docs VERIFIED; PCG paper NOT FOUND (not read) |
| wyrand | no published ns read | author: passes BigCrush and PractRand 512 GB; fails PractRand at 32 TB (Vigna) | about 62-bit collision resistance | README VERIFIED (author claim) |
| Philox / Threefry (Random123), counter-based | 1 to 4 cpB for Crush-resistant; Philox4x32-7 about 2.1 cpB, Threefry4x64-20 about 2.4 cpB on CPU (table row alignment needs PDF check); Philox4x32-7 202 GB/s on GTX580 | pass SmallCrush, Crush, BigCrush at the recommended rounds; inter-stream tests done | 4-round Philox fails avalanche (do not cut rounds); about 4 cpB means about 4 cycles per 32-bit value, slower than xoshiro per value | Salmon et al. VERIFIED (text); rows partial |
| Pre-generated table with offset | one load per value, below 1 ns (DERIVED, not measured) | no published test | published artefact study NOT FOUND; Brian2 refills its buffer rather than reusing | NOT FOUND |
| Wallace (pool + orthogonal transforms) | relative speed 6.41 vs polar at quality 1, 2.48 at quality 4 (Thomas Table II); Brent 10 to 23.6 ns on 1997 vector machine | chi-square clean to 2^36 samples; high-sigma only to 6+ at quality 1 | inter-block correlation: large samples bias nearby later samples; 4th moment off at f=1 | Thomas Tables II, IV, Sect. 4.1.4 VERIFIED; Brent VERIFIED |
| Sum of uniforms (Central Limit n=12) | 0.39 of polar (slower, 12 uniforms) | fails chi-square at 2^20 samples; high-sigma fails at 0.99 sigma; 19 Crush failures | hard cap at 6 sigma, polynomial-segment shape | Thomas Tables II, IV, V VERIFIED |
| Inverse CDF with table (PPND7/Hastings; SpiNNaker 16-bit) | 1.16 and 0.62 of polar | tail fails at 4.11 to 5.25 sigma (standard conversion); 12.6 with full fraction | tail reach set by input bits: 16 bits stops at 4.32 sigma, 32 bits at 6.34 sigma | Thomas Table IV VERIFIED; limit DERIVED |
| Box-Muller | 0.81 of polar | high-sigma fails at 5.57 | needs log, sqrt, sin, cos | Thomas VERIFIED |

## Known artefacts and how each is tested

1. Original ziggurat index/value overlap: TestU01 Crush collision test on Phi(x) (n=1e7 balls, 2^30 urns, 30-dimensional); Doornik Table I. Our own version: transform to uniform with Phi, run collision/birthday-spacings on consecutive pairs.
2. Low-bit linearity of xoshiro `+` (and weak low bits generally): BigCrush LinearComp and MatrixRank on reversed or low-bits-first streams; Hamming-weight dependency test. Remedy: take the upper bits for the 53-bit mantissa and use bits not shared with the index.
3. Wallace inter-block correlation: trigger-block test (Thomas 4.1.4): after a block containing |x|>t, test the next block with a 16-bin chi-square.
4. Tail truncation or poor tail (CLT, ICDF with few bits, 12-bit tables): high-sigma test (counts beyond 4, 5, 6 sigma), chi-square with equal-probability bins; needs about 1e9 samples to resolve 5 sigma (2.9e-7 one-sided).
5. Table reuse (no published study): DERIVED mechanisms. (a) Periodicity: a cell revisits the same values every M/stride draws; test autocorrelation at that lag. (b) Cross-cell correlation: two cells share values when their index sequences overlap; test pairwise correlation at lag 0 and small lags across many cell pairs. (c) Each table value is reused many times: 5.6e7 draws per sim second over a 1e6 table is 56 reuses. Downstream test: firing rate, ISI CV and pairwise spike-count correlation against the exact stream over seeds, with power sized from the exact stream's seed spread.
6. Counter-based RNG round count: avalanche test; never below the Crush-resistant round count.

## Tail behaviour for LIF threshold crossing

- Published study of truncation effects on LIF threshold crossing: NOT FOUND (3 OpenAlex queries).
- DERIVED tail mass (F1616): two-sided |z|>4: 6.3e-5, >5: 5.7e-7, >6: 2.0e-9. With 5.6e7 draws per simulated second: >4 sigma 3,547 draws, >5 sigma 32, >6 sigma 0.11.
- DERIVED reasoning: the noise enters the voltage through an OU-type update; the per-step kick is scaled by about sqrt(dt/tau) (0.25 ms over 20 to 30 ms is about 0.1 of the stationary SD). A single draw beyond 4 sigma moves V by about 0.4 stationary SD, so a cut at 4 to 5 sigma per step should barely change threshold crossings, since crossings are driven by sums of many steps (closer to Gaussian by the CLT). This must be checked by test, not assumed; the exact tau and noise scale are in the circuit files and were not read here.
- Input-resolution limits (F1617): 16-bit inverse-CDF input reaches 4.32 sigma, 24-bit 5.42, 32-bit 6.34; sum of 12 uniforms caps at 6 sigma.

## SIMD-friendly loops (numba)

- Numba team notebook (`numba-examples/notebooks/simd.ipynb`, VERIFIED): only pure math vectorises; branches stop the autovectoriser; default Python error model turns `x/y` into a zero-division branch (use `error_model='numpy'`); float reductions need `fastmath`; function calls in the loop block vectorisation unless LLVM inlines them and the body is basic math (SVML covers exp etc.); float32 loops need float32 constants.
- No source found that states an RNG call itself blocks vectorisation in numba (NOT FOUND). DERIVED: `np.random.normal` is a stateful call with a data-dependent rejection loop and a cache flag, so it is opaque to LLVM. A C++ standards paper (P2880R0) says the same for RNG calls inside loops (found by search result, not read in full).
- Bounds wraparound: numba negative-index wraparound adds a branch for signed indices; I found no source in this round, so this stays DERIVED. Contiguous 1-D arrays and unsigned or provably non-negative loop indices avoid it.
- Numba docs: legacy `np.random` has per-thread state (thread-safe), `Generator` support is not thread-safe, so do not call a shared `Generator` inside `prange`.
- Working form: split the work. Loop A (scalar, branchy) fills `noise[0:N]`; Loop B (pure arithmetic, contiguous float arrays, `fastmath`, error model numpy, no calls) does the voltage update and can vectorise.

## What this means for us (MINE)

Top 2 candidates for numba, both only as a LIVE option; the exact stream stays default for study runs.

1. Plain-integer ziggurat (numpy layout: 8 index bits, 1 sign bit, 52 magnitude bits from one 64-bit word, 256 layers, rare wedge and tail fallback) driven by xoshiro256++ (state in a small uint64 array, upper bits used), filling a per-step noise array, then a vectorised update loop. Support: three independent working examples of ziggurat as the default fast normal (numpy Generator, Doornik's fixed version, Marsaglia-Tsang) and the numba port exists to copy the logic from (reimplement from the algorithm, credit Marsaglia-Tsang, Doornik, Blackman-Vigna per the reimplement rule). Expected speed: ziggurat roughly 2.5 to 4.6 times faster than polar (Doornik Table III) and xoshiro about 10 times faster than MT per 64-bit word (Table 1), so a rough target near 4 to 7 ns per normal from 17.3 ns (DERIVED, not measured). Keeps exact Gaussian tails (ziggurat tail fallback gives unbounded range).
2. Pre-generated exact-normal pool (for example 2^20 values made once by candidate 1 or the exact path) read with a fresh random start per step and a per-cell stride coprime to the pool size, so a draw is one gather and the update loop vectorises. Fastest in principle (below 1 ns, DERIVED), but it is the only candidate with no published quality evidence (NOT FOUND), so it must pass our own reuse tests before use. If candidate 2 fails them, fall back to candidate 1 only; I would not use Wallace (known correlation), sum of uniforms (fails at 1 sigma in the high-sigma test), or few-bit inverse CDF (tail stops at 4 to 5 sigma).
   - Counter-based Philox/Threefry is a third option only if order- and thread-independence is needed (stateless, safe in `prange`), but at about 2 to 4 cpB it is slower per value than xoshiro.

Checks that catch each candidate's known defect:

| Candidate | Defect | Check that catches it |
|---|---|---|
| 1 | index and value bits dependent (original ziggurat) | Crush-style collision/birthday test on Phi(x) over 1e8 or more samples; assert index bits and magnitude bits are disjoint in code |
| 1 | linear low bits of xoshiro | use top bits only; BigCrush-style LinearComp on the uniform source; Hamming-weight test |
| 1 | wrong wedge/tail branch | histogram against the exact CDF; counts beyond 4, 5, 6 sigma over 1e9 draws vs Table in F1616 |
| 1 and 2 | serial correlation between steps or cells | lag-1..k autocorrelation per cell; pairwise cross-cell correlation at lag 0 |
| 2 | periodicity and shared values (table reuse) | autocorrelation at lag = pool length / stride; duplicate-index count across cells in one step; pairwise correlation over all cells |
| 2 | tail thinned (too few extreme values in pool) | pool is finite: count beyond 4 sigma in the pool (expected 6.3e-5 x 1e6 = 63 per pool, DERIVED) and compare with exact stream over a run |
| both | downstream spiking statistics drift | firing rate, ISI CV, spike-count correlation vs exact stream over enough seeds, sized from the exact stream's seed-to-seed spread before running |

Open items: time the candidates in isolation on this machine (not done: no runs allowed here); check the Salmon Table 2 cpB row alignment in the PDF; confirm tau and per-step noise scale in cpm/circuit files for the tail argument; read PCG paper and Loihi/CARLsim/NEST GPU sources if those comparisons matter.
