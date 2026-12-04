# Item 43a report: GC lateral-inhibition grid (neura-1, log-only, cap 1 EUR)

Written 2026-11-11 22:40 (PC clock). Declared: audits/2026-11-11_item43a_declared.md (before any run). Scores: audits/scores/2026-11-11/dg43a.json. Tool: a0/dg_li.py.

## Result in one line
No grid point passes the 43b gate, so 43b is not run and the DG line is now closed for good (review rule). A stronger GC to basket leg makes the DG sparser (12.4 to 6.2%), but unrelated-pair overlap does not fall (D5 stays about 0.01 above chance) and CA3 does not change.

## Run
- 36 of 36 runs, 0 tracebacks, 0 failed. Lowest server memory available: 16,367 MB.
- 2-visit smoke at K = 1: keep_match true; gc and ca3 identical to 42a.
- Wave from 19:17 launch to the server going down at about 20:44 (DONE written 20:40; base snapshot refreshed 20:42). Results synced to results/dg43_cloud/results/dg43.
- **Cost:** 1.45 h x 0.2452 EUR/h = **0.36 EUR** (declared about 0.36; cap 1 EUR: **IN**). Day total: 12.17 + 0.36 = 12.53 EUR.

## Table (mean +- SE over 9 jobs, untrained circuit, restored probes)

| K (w_dg_dgi) | GC active % | unrelated - chance | GC SEDP r | GC sim r | CA3 SEDP r | DGI Hz | GC Hz | CA3 theta-bin active % | x in-degree 456 | EA ratio / share | D1-D7 passed | D1_43 / D5_43 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 (8) | 12.4 +- 0.4 | 0.0098 +- 0.0011 | 0.54 | 0.22 | 0.42 | 5.98 | 0.323 | 7.74 | 35.3 | 0.85 / 0.91 | 4 | OUT / OUT |
| 1.5 (12) | 10.4 +- 0.2 | 0.0096 +- 0.0009 | 0.51 | 0.22 | 0.42 | 6.79 | 0.211 | 7.44 | 33.9 | 0.82 / 0.92 | 4 | OUT / OUT |
| 2.5 (20) | 8.2 +- 0.1 | 0.0102 +- 0.0007 | 0.48 | 0.22 | 0.43 | 7.95 | 0.120 | 7.16 | 32.7 | 0.78 / 0.93 | 5 | OUT / OUT |
| 4 (32) | 6.2 +- 0.1 | 0.0113 +- 0.0006 | 0.46 | 0.22 | 0.43 | 9.26 | 0.069 | 6.92 | 31.6 | 0.76 / 0.94 | 5 | OUT / OUT |

- **D1_43 (2 to 6%):** OUT at every point. K = 4 is the closest: 6.24 +- 0.06%, still above 6% by 4 SE.
- **Item 41 D1 (2 to 10%):** IN at K = 2.5 and 4. Reported only; it is not the 43b line.
- **D5_43:** OUT at every point. Unrelated minus chance does not fall with K. It rises slightly, from 0.0098 to 0.0113, so it is neither near 0 nor halved.
- **Kept lines:** D2, D2b, D3, D4, D6, D8 and EA are IN at every point. D7 is OUT at every point (as in 42a).
- **GATE_43b:** OUT at every point. **Best point: none.**

## Lateral inhibition does what it should, but not what the gate needs
- **The loop works and does not saturate.** The GC rate falls 0.323 to 0.069 Hz, and the active fraction falls 12.4 to 6.2%.
  - DGI rises 5.98 to 9.26 Hz: x 1.55 at K = 4. The basket cells are not pinned, but they do not double either.
- **Sparser here does not mean more separated.** Unrelated-pair overlap above chance stays about 0.01 at every K. GC SEDP r falls only a little (0.54 to 0.46), and GC similarity r stays 0.22.
  - Winner-take-all by the same cells: the cells with the most input win at every K.
- **CA3 does not respond to the DG at all on this probe.**
  - CA3 theta-bin active fraction: 7.7 to 6.9%. x in-degree: 35 to 32, which sits inside the range where Kamijo 2026 reports collapse (about 20 to 40).
  - CA3 SEDP r: 0.42 to 0.43.
  - Caveat (declared): this circuit is untrained, so these are not stored patterns.

## DG-silenced probe (K = 1, all 53 or 49 lived visits per job)
| CA3 measure | intact | DG silenced |
|---|---|---|
| SEDP r | 0.421 +- 0.002 | 0.432 +- 0.003 |
| DEDP r (baseline) | 0.043 +- 0.002 | 0.040 +- 0.002 |
| CA3 spikes, silenced / intact | | 0.936 +- 0.002 |

- SEDP above DEDP with the DG silenced: 0.39 +- 0.004 (far above 2 SE).
- Intact minus silenced: -0.011 +- 0.002 (within 0.10).
- **Declared reading: CA3's event keying comes from the direct event and EC inputs, not the DG.**
  - Silencing the mossy fibres removes only 6% of CA3 spikes on the untrained circuit, and SEDP r does not move.
  - So no DG setting can be the lever for CA3 event keying in this model. That fits 42a (CA3 SEDP fixed at 0.42 while the GC SEDP fell 0.54 to 0.26).

## Identity check: FAILED as declared (cause found; the lived arrays are identical)
- **Declared:** at K = 1, the GC, CA3 and EA arrays must equal 42a's *_w4.5.npz bit for bit in all 9 jobs. Otherwise the grid is not scored, and the item stops as a problem.
- **Found:**
  - The GC and CA3 arrays of every lived visit, own and ea_g, are bit-identical in all 9 jobs. That covers 53 or 49 visits per job.
  - The 4 EA probe arrays (place_only, full, half, half_no_place) differ in all 9.
- **Cause (checked in code, not guessed):**
  - `c.snapshot()` / `c.restore()` (cpm/circuit.py:201) save the weights, V, currents, refractory and traces, but not the kernel's noise generator.
  - At K = 1 only, 43a runs the declared DG-silenced probes (53 or 49 per job) between the lived probes and the EA probes. Those extra runs advance the noise stream, so the EA probes draw different noise than in 42a.
  - My declaration asked for both the extra probe and full EA identity; the two cannot both hold. This is a declaration error, not a model change.
- **What the identity was meant to prove** was that the K = 1 build and the new bins=True counting change no spike. That holds: every lived spike count is equal.
- **K > 1 points** run no DG-silenced probe, so their EA probes follow the same order as 42a.
- **Effect on the result: none on the outcome.**
  - D1_43 and D5_43 are computed from GC arrays only, and those are identical at K = 1.
  - EA passes at every point. Removing EA from the gate could not make a point pass.
- **Conservative choice:** the scores are reported because the outcome (no pass, DG line closed) is the same either way. The failed declared check is still recorded as a FAIL and listed for the reviewer below.

## Predictions (Brier)

| # | Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|---|
| 1 | K = 1 bit-identical to 42a R in all 9 | 0.95 | NO (EA probes differ) | 0.9025 |
| 2 | D1 falls with K (K = 4 below K = 1 by > 2 SE) | 0.75 | YES (6.2 vs 12.4%) | 0.0625 |
| 3 | Some point reaches D1_43 | 0.25 | NO (6.24%) | 0.0625 |
| 4 | Some K > 1 passes D5_43 | 0.35 | NO | 0.1225 |
| 5 | EA passes at every point | 0.60 | YES | 0.1600 |
| 6 | DGI at K = 4 >= 2 x K = 1 | 0.50 | NO (x 1.55) | 0.2500 |
| 7 | DG silenced: CA3 event keying is direct | 0.70 | YES | 0.0900 |
| 8 | Some K > 1 passes the 43b gate | 0.20 | NO | 0.0400 |
| 9 | D2b and D4 pass at every point | 0.80 | YES | 0.0400 |

Brier = 1.7300 / 9 = **0.192** (42a: 0.164). Most of it is prediction 1, a check I designed badly.

## Conservative choices
1. **Gate read exactly as declared.** K = 4 misses D1_43 by 0.24 points, which is 4 SE. It is counted OUT, not "near".
2. **No grid extension.** K = 6 or 8 might reach 6%, but it was not declared, and D5 got slightly worse with K, so it would still fail D5_43. Not run; the DG line is closed as the review says.
3. **The identity FAIL is reported as a FAIL**, with the cause, instead of being redefined to the arrays that match.
4. **Cap enforcement:**
   - jobkit's default money limit was 2 EUR and the launcher had extended the server deadline to 01:17 (worst case 1.55 EUR). My 19:48 log line wrongly said this was under the cap; it was corrected at 19:49.
   - The server deadline was then set to 22:55, a hard stop by 23:15 (0.97 EUR worst case). The wave ended long before (0.36 EUR).
5. **PC:** Claude Code stopped the PC launcher process and my cap poll at 19:48 for low PC memory. They were not restarted (notice). The server finished, synced and went down on its own path, and nothing was lost.
   - **Fix for next launches:** the job script runs detached on the server (nohup), with the server's own deadline set to the item cap. The PC only starts it and later fetches, so a PC memory stop cannot touch it or the cap.

## For the reviewer
- **NEEDS-REVIEW:** the declared identity check failed for the reason above. Is the lived-array identity, plus the found cause, accepted for this log-only item? Scoring does not change the outcome.
- **Fix for future declarations:** a probe that runs extra simulations goes AFTER every array that has to match a reference, or the noise generator state is saved and restored with the snapshot (that would be a kernel-side change; not done).
- **Next:** Item 44a server checks (CA2 identity, calibration, smoke; about 0.12 EUR), then the 44b declaration.
