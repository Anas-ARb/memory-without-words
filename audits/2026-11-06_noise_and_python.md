# Noise, Python profile and the first 16-job wave: results and pre-stated bands (2026-11-06)

Nothing below changes the default model path except the lean default you decided (version be299a60 -> bec2ba85, recorded in DEVIATIONS). Cheap noise is a harness kernel only.

**Result:** a ziggurat generator takes recall on the built circuit from 2.71 x to **0.96 x, faster than real time on one core**, with matching spike rates across 12 seeds. Rank 2 (same stream, batched) was bit-identical but gave no speedup.

## 1. Rank 2: not adopted

| Kernel | Recall, x real time | State hash and spikes |
|---|---|---|
| Lean | 1.85 | reference |
| Batched draws, same stream | 1.94 | **identical** |

The prediction of about 1.5 x **MISSED**. I assumed the vectorised update would be the gain; the draw itself is the cost, and it stays. The same stream can't get much cheaper. (This run came when the PC was quieter, hence 1.85 x rather than 2.7 x.)

## 2. Cheap normal generators

Searches and sources: `audits/2026-11-06_cheap_normal_literature.md` (F1593 to F1617). numba's `np.random.normal` is the polar method on MT19937: about 2.5 words per value, plus log, sqrt and divide.

| Source | ns per value (measured) | Quality here |
|---|---|---|
| numba normal | 19.3 | reference |
| **Ziggurat on xoshiro256++** (Marsaglia and Tsang, with Doornik's fix: layer and value from disjoint bits) | **2.33** | **PASS** on 4 x 10^8 draws |
| Pool, 2^20 values, random start, stride | 1.94 | **FAIL**: variance 29 SE off, binned distribution z 1,702 |

Ziggurat statistics (z scores unless named): mean -0.06, variance -0.17, skew -1.04, kurtosis 0.03; tails beyond 4 and 5 sigma 0.998 and 1.02 of expected; none beyond 6 sigma against 0.8 expected; binned Phi test 1.52; lag 1, 2 and 13,628 correlations 0.13, 0.46, -1.09.

The pool gains almost nothing over the ziggurat, so it's dropped. No published evidence on reused noise tables was found.

## 3. Rank 1 in the kernel (harness only)

| Mode | Exact stream | Ziggurat | |
|---|---|---|---|
| Recall | 2.71 x | **0.96 x** | **IN** (under 1 x) |
| Idle | 2.57 x | **0.88 x** | **IN** |

**Rates across 12 seeds, recall, same start state (spikes per layer in 3 s):**

| Layer | Exact | Ziggurat | Ratio | z |
|---|---|---|---|---|
| Total | 94,088 | 94,536 | 1.005 | 0.21 |
| CA3 | 12,605 | 12,686 | 1.006 | 0.40 |
| CA3i | 61,464 | 61,478 | 1.000 | 0.01 |
| CA1 | 1,183 | 1,214 | 1.026 | 0.54 |
| CA1r | 4,831 | 4,944 | 1.023 | 0.46 |
| EC5 | 637 | 686 | 1.076 | 0.92 |
| ECi | 1,736 | 1,889 | 1.088 | 1.07 |
| **ev** | 8.8 | 6.2 | 0.71 | **-3.06** |

Seed-to-seed SD of the total is 4,300 to 6,000, so an earlier single-sample gap of 10% was chance. The `ev` layer has few spikes and the test covered 12 layers, so it may be chance too. It stays a named watch item in the bands.

**Recall latency, built circuit, one core:** a 300 ms read takes 0.29 s; cue plus read takes 0.77 s. **IN** your under-1-s target, but with no margin against machine load.

## 4. Python between kernel calls

cProfile, lean job, 2 lived days, 1,406 s.

| Part | s | Share |
|---|---|---|
| Kernel | 1,147 | 81.6% |
| Sum normalisation (`_plastic_sums`, `ufunc.at`, `_scale`) | 117 | 8.3% |
| `d36._run` own time | 36 | 2.6% |
| Q6b update | 23 | 1.6% |
| `SetConst` lookups (my compaction) | 20 | 1.4% |
| Copies | 11 | 0.8% |

**Correction:** I told you about half of a lived day looked like Python. That was wrong; it's 18%. The real reason a job runs slower than my mode table is that the kernel itself runs at **5.4 x** across a lived day (1,147 s for 211.7 simulated s), against 3 x in my "learning window" test, which had no plateaus. Plastic windows with plateaus cost much more.

**So cheap noise speeds recall about 3 x, but a lived day much less.** If it saves 1.5 to 2 s per simulated second, a job falls from about 6.6 x to about 4.6 to 5.1 x. The next speed target is the plastic path in the kernel (BTSP loops), and the normalisation at 8%.

## 5. Bands, stated before any run

**Noise as the kernel uses it (per-cell draws captured from a live read):**

| Check | Band |
|---|---|
| Per-cell mean, variance | across cells, z scores with SD within 0.9 to 1.1; no cell beyond 4.5 |
| Per-cell autocorrelation, lags 1 to 10 | same |
| Cross-cell correlation, 2,000 random pairs | mean |r| within 10% of the value expected from sample size |
| Periodicity | peak of the averaged periodogram under 5 x its median; none at table or block periods (xoshiro256++ period 2^256 - 1) |

**Network, on seeds 115 to 118, TC base i s3, both g66 and g1, 5 days.** Each band compares live with the stored exact run. The control arm is the exact generator with a different noise seed, which shows how far chance alone moves each measure.

| Measure | Band (live against exact) |
|---|---|
| Daily CA3, CA3i, CA1r means | within 5% on each seed and day; within 3% averaged over seeds |
| ev layer daily mean | within 25% (named watch item) |
| Upper-cue rise, mean over memories | within 0.10 |
| Full-cue recall (RR) | within 1 of 8 |
| False recall | within 3 points |
| G1, G2, G3 | same verdict on each memory or seed, except where the control arm also flips it; off-place values within 15% |
| Own-core W | within 0.02 |

**Rule set now:** if the control arm itself breaks a band, that band was too tight, and I report it and do not widen it after seeing the live arm. Live passes only if it stays inside every band that the control arm stays inside. One failure means live is not accepted as it stands.

## 6. Proposed next run (the first real 16-job wave)

This one wave can answer items 2 and 3b together: 4 seeds x g66 and g1 x (live, control) = **16 jobs**, on one cpx62, with the wave kit (`a0/wave_lib.sh`, tested): 60 s stagger, memory guard, per-job RSS and speed.

- Expected time: 16 x 60 s stagger, plus about 45 min a job, plus 0.2 h boot: about 1.2 h. If 16 jobs slow each other, longer.
- Expected cost: 1.2 h x 0.2452 EUR/h, about 0.3 EUR; cap 2 EUR.
- It needs the live kernel as a switch (`--noise zig`, off by default) and a reseed switch for the control arm (`--noise-seed`). Both are new paths, and study waves keep the exact stream. I have not built them.
- It also reports whether 16 jobs on 16 vCPU slow each job.

## 7. Your decisions

1. Build the two switches and run this wave, with these bands?
2. CA3 target and the earlier ranks 1 to 4 still stand and are not blocked by this.
