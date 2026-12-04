# Real-time speed: measurements and ranked levers (2026-11-06; nothing changed in the model)

**Result:** recall is about 2.7 x slower than real time on one core, and the cost is not where we assumed. **The per-cell normal noise draw is about 78% of the time.** Spike delivery is 2 to 3%. Removing the draw took recall to **0.60 x, faster than real time**, in a timing-only test where the spikes change. So the target looks reachable for recall, and a recall-only mode by itself is not the lever.

Searches are listed in `audits/2026-11-05_simulator_memory_literature.md`. All timing is one job on the PC, which was about 30% busy with other apps, so treat figures as +- about 15%.

## 1. Times real time

| Mode | Study kernel | Lean kernel |
|---|---|---|
| (a) Learning window | 3.38 | 3.17 |
| (b) Recall-only read (plasticity off, no recording) | 2.66 | 2.87; 2.70 and 2.67 in repeats |
| (c) Idle | 3.54 | 1.6 to 2.6 (one reading of 11.8 is unexplained; a 16 s repeat stayed under 1.9) |

**Against the 5.1 x study figure:** that is a server job at 8 at a time, so it is not a like-for-like number. On the same PC a whole lean job runs at 7.1 x (3,908 s for 550 simulated s), so recall-only is about 2.6 x faster than a whole job. But recall is only 1.1 to 1.2 x faster than a learning window.

**The gap matters:** the kernel accounts for about 3 x, and the whole job for 7.1 x, so about half of a lived day is spent in Python between kernel calls (not profiled yet).

**Recall latency, one core, CA3 model only:** a 300 ms read takes about 0.8 s of wall time; the full 500 ms cue plus 300 ms read takes about 2.1 s. **OUT** of your target today. At 0.60 x: 0.18 s and 0.48 s, **IN**.

## 2. Profile of one recall read

Python outside the kernel: about 0 s. All the time is in the kernel.

| Section (labels not unique in this run) | Share |
|---|---|
| Per-cell loop | 38.6% |
| Per-cell loop | 30.1% |
| Per-cell loop | 27.8% |
| Spike delivery (`for k in ptr`) | 2.1% |
| Per-cell loop | 1.2% |
| All remaining sections, 5 listed | under 0.1% each |

**This table is only indicative:** the clock reads doubled the run time (6 x against 2.9 x), probably by blocking compiler optimisation, and I did not separate the loops by name. The numbers below come from differencing, not from this table.

| Test | x real time | Spikes |
|---|---|---|
| Lean kernel | 2.70 | |
| V1: no trace loops with plasticity off | 2.53 | **identical** |
| V2: + skip the 9,000 inactive input cells | 2.68 | identical |
| V3: + spiker list | 2.60 | identical |
| **D1: no normal draw** | **0.60** | changed (timing only) |

My prediction that loop structure was the cost was **wrong**: V1 to V3 save about 5%.

Micro-benchmarks: a normal draw 17.3 ns, a uniform draw 4.8 ns, a float update 0.12 ns. There are 13,628 cells x 4,000 steps per simulated second, so the draws alone are 13,628 x 4,000 x 17.3 ns = 0.94 s per simulated second. The measured saving is 2.07 s, so about 1.1 s more is the rest of that line and, I think, the voltage loop vectorising once the call is gone (not proven).

**Ruled out:** denormal floats. I suspected them; idle stayed at 1.6 to 1.8 x over 16 s, with at most 0.6% of cells denormal and no gain from flushing them. Two diagnostics that removed all input gave 2.8 x and 21 x; I can't explain those and they support nothing.

## 3. Who runs this in real time (`audits/2026-11-05_simulator_memory_literature.md`, F1570 to F1592)

**I found no published single-core run of a plastic network our size with a stated factor.** The closest:

| Work | Size | Plastic | Hardware | Result | Tag |
|---|---|---|---|---|---|
| PyGeNN | 1,000 neurons | yes | GPU, 0.1 ms | 62 to 72 x faster than real time; spikes recorded only in the first and last 50 s | VERIFIED |
| Auryn | 25,000 cells, about 2 x 10^7 plastic synapses | yes | parallel CPU | reported feasible; single-core factor only in a figure | partial |
| NeuronGPU | 10^6 neurons | not the point of the test | GPU, 1 ms | only relative to CARLsim | partial |
| SpiNNaker | large | **static only** for real time | neuromorphic | real time without plasticity | VERIFIED |

Loihi and Brian2 plastic factors: NOT FOUND. Step size: Brette 2007 found a 0.1 ms clock-driven step with STDP shifts the rate about 10% against event-driven. **No 0.25, 0.5 or 1 ms comparison exists,** so that needs our own paired test.

## 4. Levers, ranked

Our step is 0.25 ms. Predicted speedups are mine unless marked measured.

| Rank | Lever | Predicted (recall) | Cost | What blocks it |
|---|---|---|---|---|
| 1 | **Cheaper noise:** pre-generated or table noise, then a vectorised voltage update | **2.67 -> about 0.6 to 0.8** (upper bound measured) | hours, PC | Changes the random stream, so **not bit-identical**: it needs a stated statistical tolerance |
| 2 | Same stream, batched: draw all normals first, then a vectorised update | -> about 1.5 | hours, PC | Refractory cells skip their draw, so the draw count must be computed first. Bit-identical in principle |
| 3 | Python between kernel calls | not recall; maybe 2 x on a lived day | profile first, 0 EUR | Reports and rule bookkeeping; unmeasured |
| 4 | Multi-core by region | up to about 4 to 8 x on 16 vCPU (ESTIMATE) | days | One random stream in cell order and same-step spike delivery between regions: **not bit-identical** |
| 5 | Larger step, 0.5 ms | about 2 x | 1 paired test, about 0.3 EUR | No delays in the kernel; Q6b and the raster use 1 ms; no published accuracy at this step; **not identical** |
| 6 | GPU | large for cells; unknown overall | days | Python rules between windows; 2.5 GB VRAM cap; an earlier GPU test here ran 2.1 x slower than real time with launch overhead |
| 7 | Recall-only mode | 2.67 -> 2.5 (measured) | small | None, but small alone; useful once the noise is cheap |
| 8 | Event-driven synapses | under 10% | days | Delivery is 2 to 3% of a read; plasticity 5 to 8% of a window |

## 5. Full brain

**The earlier 37 x estimate is withdrawn.** It scaled by synapses, but time scales with updated cells. The new estimate (235,559 updated cells, 16 x today; ESTIMATE, most regions unsized):

| Setup | x real time, whole brain |
|---|---|
| One core, today | 43 x slower **OUT** |
| One core, cheap noise | 9.6 x slower **OUT** |
| 16 cores, cheap noise, ideal | **0.6 x IN** (ideal parallel; not achievable in full) |

**A recall may not need the whole brain.** Running only the hippocampal cells, a read is already near your under-1-s target with rank 1. The whole-brain 1 x needs rank 1 plus multi-core or GPU.

## 6. Your decision

Rank 1 is the clear first step, but it **gives up bit-identity** to the old runs. Do you accept a statistical tolerance for noise (same mean, variance and autocorrelation per cell, and rates, recall and gates within a stated band on the 4 TC seeds)? If you want identity kept, rank 2 gives about 1.5 x. Either way I would profile the Python side next (rank 3), which is free.
