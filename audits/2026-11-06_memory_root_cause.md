# Job memory: root cause, fix and first resource ledger (2026-11-06)

**Cause:** `self.masks[(place, group)]` in `a0/d20.py:128` keeps six boolean masks over all 10.7 M synapses for every place-and-memory pair, forever (61.4 MB per pair, 1.66 GB by day 5). They are read only by a D20 freeze report that these jobs never run.

**Fix:** a lean switch (`--lean`, `a0/lean.py`). **Peak 4.37 GB -> 1.68 GB, running peak 1.43 GB, 12% faster, simulation output identical on one seed.** No file in VERSION_FILES changed (version be299a60).

## 1. Where the growth went

Control arm, neura-1, seed 115, TC base i (RSS at day end, peak so far):

| Day | RSS start | RSS end | Peak | `r.masks` (tracemalloc) | Pairs (world file, predicted MB) |
|---|---|---|---|---|---|
| 1 | 1,662 | 1,994 | 2,944 | 307 | 6 (369) |
| 2 | 2,027 | 2,151 | 3,109 | 430 | 8 (492) |
| 3 | 2,163 | 2,730 | 3,658 | 983 | 17 (1,044) |
| 4 | 2,758 | 2,999 | 3,926 | 1,229 | 21 (1,290) |
| 5 | 3,027 | 3,442 | 4,373 | 1,659 | 28 (1,720) |

The prediction counted every pair with an event; the measured masks are about 1 pair lower each day, because a pair stores only after a recorded window.

**Parts of the growth, 1.75 GB to 4.37 GB (2.62 GB; sizes DERIVED from the tracemalloc lines and array shapes):**

| Part | GB | Kind |
|---|---|---|
| `r.masks` | 1.66 | accumulates forever |
| Previous window's research record, still held while the next is built (3 accumulators, 3 weight copies, 492 MB) | 0.49 | spike |
| Q6b's 4 kHz raster for an 8.9 s window (0.27) and its int16 copy (0.14) | 0.41 | spike |
| Sleep bins, run logs (61 MB + about 15 MB) | 0.08 | accumulates |
| **Total** | **2.64** | |

Everything else tracemalloc lists is flat from day 1.

## 2. Hypotheses

| Hypothesis | Measurement | Verdict |
|---|---|---|
| (a) Records accumulate across days | `d20.py:99` is the top line every day and is the only large grower (+123, +553, +246, +430 MB); sleep bins +12 MB a day | **CONFIRMED** |
| (b) Freed but not returned (allocator) | `gc.collect` finds 0 unreachable objects on all 5 days; malloc free lists hold about 0.1 GB; `malloc_trim` after every window lowers the peak by 23 MB; glibc settings by 165 MB | **RULED OUT** |
| (c) Temporary copies not released | They are released, one generation late: the old record lives until the new one is assigned | **PARTLY** (0.49 GB of peak, no growth) |
| (d) Numba state | NRT allocations equal frees on every day (152,632 of each by day 5) | **RULED OUT** |
| (e) Output object | All 5 days of the run's own output take 94 MB in memory | **RULED OUT** |

## 3. The fix, in three steps

| Step | Peak | Peak after build | What it adds |
|---|---|---|---|
| Control | 4,373 | 4,046 | |
| Drop masks and held records | 2,678 | 1,919 | |
| lean2: no accumulators, no weight copies, 1 ms raster | 1,736 | 1,553 | generated kernel without the 20 `# D20 rec` lines |
| **lean3: `*_orig` one constant per set, `w_prev` only in freeze runs** | **1,680** | **1,429** | |

The first three are from different machines and arms; lean2 and lean3 are PC. PC and server peaks agreed within 1% in earlier jobs. **Not yet measured on Linux.**

**The 1,680 MB peak is the build, not the run.** It is set before day 1 and never changes. Running memory peaks at about 1.43 GB.

**Identity (lean2 and lean3 against the masks-only arm, same PC, same seed):** every spike rate, weight statistic, PC1 row, probe, sleep record, plateau log, TC mark and per-cell count is bit-identical. Only wall time, a filename field and one report differ. All four server arms also matched the stored TC result exactly.

**What lean loses (research output only):** the D20 and D21 per-visit accounting and `pkg.ramps` (46 entries, then 0). Nothing in the simulation reads them. Keep the study path for runs that need those reports.

The 1 ms raster is exact because the CA3 refractory period is 2 ms; `a0/lean.py` refuses to run if it falls under 1 ms.

## 4. What fits in 32 GB

A cpx62 reports 30 GB. With 15% headroom that leaves 25.5 GB.

| Start | Per job | 16 jobs | Headroom | Jobs at 15% headroom |
|---|---|---|---|---|
| All at once (every job at its build peak) | 1.68 GB | 26.9 GB | 10% (**OUT**) | 15 |
| **Staggered about 60 s** (running peak; 1 to 2 jobs building) | 1.43 GB | 22.9 to 23.4 GB | **22 to 24%** (**IN**) | 17 |

**So a 16-job wave fits one cpx62 with staggered starts.** That is arithmetic on PC figures; one real 16-job wave on neura-1 is the proof (about 1 h, about 0.25 to 0.3 EUR). I would also watch per-job speed there: 16 jobs on 16 vCPU may run slower per job than 8 did.

**Speed:** lean2 ran 12.5% faster than the masks-only arm, side by side on the PC (4,808 s against 5,492 s).

## 5. Lean live mode (not built)

Beyond lean3, a character needs no probes, HN1 counts or TC harness arrays. Per the ledger: starting weights, caps and steps stored once per set, and pre, post, w and flags per plastic synapse (18 bytes against 78 today), so 268 MB of arrays against 1,041 MB for the built regions. Float32 weights (14 bytes) save little more and are not bit-identical. Auryn saw no strong difference in steady-state weights at float32 (literature); no float16 STDP study was found.

## 6. Literature (`audits/2026-11-05_simulator_memory_literature.md`, F1570 to F1592)

| Simulator | Static | Plastic | Tag |
|---|---|---|---|
| Ours today | 78 B | 78 B | measured |
| NEST 3g | 48 | 48 + 136 per target list | VERIFIED |
| NEST 4g | 16 | 24 | VERIFIED |
| Auryn | 8 | about 20 | DERIVED |
| GeNN sparse | about 8 | plastic weights stored | DERIVED |
| GeNN procedural | about 0 | **not possible with plasticity** | VERIFIED |
| Brian2 | 16 (float64) | + 8 per variable | DERIVED |
| SpiNNaker | 4 | 4 (16-bit weight) | VERIFIED |

Our lean target of 18 B per plastic synapse sits with NEST 4g and Auryn. Checkpoints: Brian2 stores to disk; NEST has none documented; Auryn serialises but bit-identical resume was not found. Searches and limits are listed in that audit; PubMed search and Europe PMC were down.

## 7. Resource ledger, first issue

`a0/resource_ledger.py`, `results/resource_ledger.txt` (sent with this report). In the preflight: a change above 5% prints LEDGER CHANGED.

- **Built circuit:** 10,735,163 synapses, 23,912 cells, 78 bytes per synapse (70 live, 8 research), arrays 1,041 MB.
- **Correction:** I first classed `*_orig` as research, giving 46 + 32. `pkg.py` reads them, so they are live until compacted. "Live arrays only" is therefore 6.9 GB for a full brain, not the 5.1 GB I reported earlier.

| Full brain (ESTIMATE; only part of it is measured) | Per character | Live in 32 GB | Live in 64 GB |
|---|---|---|---|
| Current | 7.5 GB | 3 | 8 |
| Lean, identical | 2.0 GB | 13 | 28 |
| Lean, float32 | 1.8 GB | 14 | 30 |

Sleeping: about 223 MB on disk, no RAM.

## 8. Your decisions

1. Make lean the default for waves that do not need the D20, D21 and ramps reports? It would then enter VERSION_FILES, so the version changes.
2. Run one real 16-job staggered wave as the Linux proof (about 0.3 EUR)?
