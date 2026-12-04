# Speed-up research, 4 Dec 2026: Claude (pages opened) vs Gemini (search snippets only), and a proposed test plan

Owner 4 Dec: research new ways to make runs faster; any speed-up must be proven to give the same results (or shown not to) before use. Nothing is changed by this note.

Sources: Claude Sonnet agent (every page opened through a page reader, quotes in its report, kept in this session's record); Gemini (agy, search-only mode after a first attempt was blocked: `2026-12-04_gemini_speed/out_*.txt`; every source marked SNIPPET, i.e. not opened). Our own measurements: `audits/2026-11-06_realtime_speed.md`, `audits/2026-11-06_noise_and_python.md`.

## Where the time goes now (our measurements, 6 Nov)
- Inside the compiled kernel, the per-cell Gaussian noise draw is about 78% of the time (13,628 cells x 4,000 steps per simulated second; numba normal 19.3 ns per value).
- About half of a lived day is Python work between kernel calls (not profiled yet).
- Already built and tested on 6 Nov: a ziggurat generator on xoshiro256++ (a0/fast_normal.py): 2.33 ns per value, passed distribution tests on 4 x 10^8 draws; recall ran 2.71x -> 0.96x real time, spike rates matched over 12 seeds. Not adopted because it changes the random stream (not bit-identical).

## Agreement (both sources)
| # | Method | Claude (opened) | Gemini (snippet) | Keeps bit identity? |
|---|---|---|---|---|
| 1 | Faster normal generator (our ziggurat) | rank 1 (NumPy docs: ziggurat 8 to 14 ns vs Box-Muller 57 ns; xoshiro256++ 0.58 ns per 64 bits) | rank 2 | No: new stream, needs an equivalence test |
| 2 | Move the Python day loop into compiled code | rank 2 (no sourced gain; profile first) | rank 1 | Yes, if the arithmetic is unchanged |
| 3 | Counter-based RNG (Philox) to use several threads per job reproducibly | rank 3 (Random123: same (counter, key) gives same value; Philox slower per draw) | rank 3 | Reproducible across thread counts, but a new stream |
| - | Noise only every N steps / OU input | not recommended (changes the model, no published effect found) | not recommended (distorts rates and CV) | No |
| - | GPU for ONE 13,600-neuron network | likely no gain (Brian2CUDA opened: "for smaller networks slightly slower"; PyGeNN opened: launch overhead dominates small models) | same | No |

## New from Gemini, NOT verified (snippets only)
- **Run several seeds together on one GPU** (PyGeNN batch_size, JAX vmap) so the GPU is filled; this answers the "too small" problem. Plausible; must be opened and checked before any plan uses it.
- **Formal equivalence test: TOST** (two one-sided tests with pre-declared bounds; Lakens 2017). Claude did not find it; it is a standard method, but cite it only after opening the paper.
- Keep plastic weights in float64 if float32 is ever tried (rounding drift over days).
- Tools named only by Gemini (SuperNeuroMAT 2026, NEST GPU 2025/26 RTX 4090 numbers): unverified.

## Expected gain (arithmetic on our own profile, not from a source)
- Ziggurat only: kernel 0.22 + 0.78 x (2.33 / 19.3) = 0.31 of the old kernel time. With the kernel about half of a lived day: day time 0.5 x 0.31 + 0.5 = 0.66, about **1.5x faster** runs.
- Ziggurat + Python half cut by half (if profiling finds it): 0.5 x 0.31 + 0.25 = 0.41, about **2.4x faster**.
- More jobs per server does not help: we already run one job per core; jobs are single-threaded.

## Proposed test plan (for the owner and reviewer; nothing runs without approval)
1. **Profile (bit-identical, no model change):** one lived day of the working-design run on the server with a Python profiler, to find what the Python half is. About 30 min, about 0.15 EUR.
2. **Compiled day loop (must stay bit-identical):** move the hot Python parts found in 1 into compiled code. Gate: the existing 1% bit-identity check plus a full 5-day run bit-identical to a saved run.
3. **Ziggurat noise (statistical equivalence, declared first):** old vs new noise on the same 3 to 5 seeds, 5 lived days, working design. Pre-declared equivalence bounds on recall, precision, guard G2, cell rates and core sizes (TOST, bounds set from the seed-to-seed spread of the old method). About one wave, about 0.5 to 0.7 EUR. If it passes, the new noise becomes a new reference: later results would be compared with runs made the same way, and the PDF would say so.
4. **GPU seed batching:** only after 1 to 3, and only if the snippets check out.
