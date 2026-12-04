# Scale decision: proposal only, no runs (owner 2026-11-03)

Arithmetic: `a0/scale_paths.py` -> `results/scale_paths.json`. Facts cited by id (facts/facts.csv).

## The rule used (owner)

"Works" = after 1, 3 and 5 exposures (plus replay if built), the place cue recalls the memory the next day in at least 80% of memories, false recall under 10%, no drift, no runaway. The sizing test is the owner's necessary condition: **at least 15 own-core recurrent inputs per core cell at the D36a plateau rate** (Luboeinski-derived, F1069, DERIVED). Passing it does not prove recall; only a run can.

## Inputs

| Item | Value | Source / tag |
|---|---|---|
| Core cells per (memory, place) after n own-event exposures, S10c | k(n) = 17.3 (1 - 0.858^n): n1 2.5, n3 6.4, n5 9.3, n10 13.6, limit 17.3 | D36a pool (q x ensemble 120); A36 measured 2.5 after one; MODEL |
| Core fraction of CA3 | n1 0.031%, n3 0.080%, n5 0.116% (ensemble is 1.5% of CA3, so k scales with N) | derived |
| Own-core inputs per core cell now (S10c, p 10%) | n1 0.25, n3 0.64, n5 0.93, n10 1.36, any n at most 1.73 | derived (the draft's "about 1.2 at k 13" agrees) |
| Published CA3 connectivity | 0.92% (Guzman 2016, slice, a lower bound; F0119 VERIFIED); 2.5% (Kopsick 2024 model; F0262 VERIFIED); about 4% (review; F0936 VERIFIED); 3.6 to 5.7% (12,000 collaterals F0271 VERIFIED over 210,000 to 330,000 cells F0006 VERIFIED; DERIVED). **The model's 10% is above the published range.** | |
| Real per-memory CA3 assembly | engram (c-Fos tagged) share of all CA3 after one-trial fear conditioning: 3.11% at 3 h (FLEN) and 3.54% at 24 h (RAM) against 0.84% and 1.13% in home cage (Cupolillo 2025 eLife, F1300, F1301 VERIFIED); about 5% corrected for tag capture (DERIVED); Denny 2014's 4.04% / 1.63% are tagged cells as a share of recall-active cells, NOT of all CA3 (F0555 corrected, F1297); CA3 active per room 7 to 14% (Alme 2014, F0322/F1052 VERIFIED); about 18% per exploration (Arc catFISH, F0577 VERIFIED); model assemblies: best 275 cells, 150 to 600 stable (Kopsick 2024, F0256 VERIFIED), 150 marginal, 200+ reliable (Luboeinski, F1049) | |
| Inputs to fire a CA3 cell | 7.3 coactive (slice), about 3.3 in vivo (Guzman 2016, F0201 VERIFIED) | sensitivity only |
| Time per 4-day R6a job | s/day = 74.7 + 52.2 x (set-3 synapses, millions); fitted on 800 cells (78 s/day, PC) and S10c (409 s/day, neura-1 A36, 1,635 s per job); PC and neura-1 run one job at the same speed (same T1-S job: 497 s PC, 514 s neura-1) | measured, two points; above S10c an extrapolation |
| Memory per brain | 3.3 GB at S10c (measured) + 85 B per extra synapse (71 B measured in the circuit arrays) + Q6b window record (23,200 x N bytes) | measured plus estimate |
| Machines | PC 31.8 GB (7.8 GB free now); neura-1 = Hetzner cpx62, 32 GB (type listing, not re-checked today), 0.2452 EUR/h | |

## Minimum N per exposure count (15 own-core inputs, D36a plateau rate)

N_min = 15 x 8000 / (p x k(n)). At the top of the published range (p 5.7%, derived) and the top VERIFIED value (4%):

| Exposures | p | N_min | In-degree | Core cells | Set-3 synapses | Memory per brain | Time per 4-day job (PC = server) | Brains on PC (now / empty) | Fits neura-1 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.7% | 857,000 | 48,800 | 263 | 41.9 billion | 3,610 GB | 2,430 h | 0 / 0 | no |
| 1 | 4% | 1,221,000 | 48,800 | 375 | 59.7 billion | 5,140 GB | 3,460 h | 0 / 0 | no |
| 3 | 5.7% | 330,000 | 18,800 | 263 | 6.2 billion | 550 GB | 361 h | 0 / 0 | no |
| 3 | 4% | 471,000 | 18,800 | 375 | 8.9 billion | 783 GB | 514 h | 0 / 0 | no |
| **5** | **5.7%** | **227,000** | **13,000** | **263** | **2.9 billion** | **266 GB** | **171 h** | **0 / 0** | **no** |
| 5 | 4% | 324,000 | 13,000 | 375 | 4.2 billion | 378 GB | 244 h | 0 / 0 | no |
| (now) S10c | 10% | 8,000 | 800 | 2.5 to 9.3 | 6.4 million | 3.3 GB | 0.45 h | 2 / 8 | yes, 4 per server |

All OUT of reach. **The smallest working combination under the rule is 5 exposures at N about 227,000 with p 5.7%: a whole rat CA3 (F0006).** It needs about 266 GB per brain and about a week per 4-day job (an extrapolation 460 times past the largest measured size). It runs on neither the PC nor neura-1.

Sensitivity (p 5.7%, n 5): with Guzman's 7.3 inputs, N_min is 111,000 (68 GB, about 41 h). With 3.3 inputs, N_min is 50,000 (17.5 GB, about 8.4 h, 1 per neura-1, about 2.05 EUR per job; 0 on the PC now). Even the loosest threshold does not fit the PC.

## The three paths

1. **Larger CA3.** As above. With the ensemble at 1.5% of CA3, own-core inputs = in-degree x core fraction, so N matters only by allowing a large in-degree at a published p. The required in-degree (13,000 at n5) is the real collateral count (F0271), which is why the answer is about a real CA3.
2. **Per-cell scaling** (each model cell stands for 25 to 40 real cells, F0007). In real-cell terms the n5 core fraction gives 12,000 x 0.116% = 14 own-core inputs (n6: 15), so on paper it works by 6 exposures. In the model, however, it is carried by 0.93 model inputs per core cell (39% of core cells get none) with each weight about 15 times larger (12,000 / 800), about 25 mV per spike. What that breaks:
   - T1 and H1 to H6: per-cell rate filters (`a0/s10c.py`) compared with hc-3 single cells, and one input spike would now fire the cell.
   - The lesion rule (D40): one model cell is 25 to 40 real cells, so no single-cell lesion can be stated.
   - D36a: a model plateau would be 25 to 40 synchronous real plateaus; p* per model cell needs a new derivation.

   Not recommended.
3. **More learning opportunities at N 8,000.** Exposures saturate at the eligible pool: own-core inputs at most 1.73 for any n, about 9 times short. Replay does not add core cells: plateaus are largely absent in sharp-wave ripples (F0004, F1134). It can only raise weights on the 0 to 2 existing own-core inputs. It fails at this size.

## What the numbers point to

The binding term is the **core fraction**, not N. The D36a core is 0.03 to 0.12% of CA3 (cap 0.22%), while the real CA3 engram after one-trial fear conditioning is 3.11 to 3.54% of all CA3 (Cupolillo 2025, F1300, F1301 VERIFIED; about 5% corrected for capture, DERIVED), about 15 to 160 times larger.

**Correction (owner 2026-11-03):** the first version of this section used Denny 2014's 4.04% / 1.63% as a share of all CA3. They are tagged cells as a share of recall-active (c-fos+) cells, and the remote figure is only a trend (p = 0.1) (F1297; F0555 corrected). That misread figure was also relayed to the owner in chat; this table replaces it.

N_min for 15 own-core inputs (N_min = 15 / (p x core fraction)), and own-core inputs per core cell at N 8,000:

| Core fraction (share of all CA3) | N_min p 4% | N_min p 5.7% | N_min p 10% | Own-core at 8,000: p 4% / 5.7% / 10% |
|---|---|---|---|---|
| 2.27% (3.11% minus home cage 0.84%, DERIVED) | 16,500 | 11,600 | 6,600 | 7.3 / 10.4 / 18.2 |
| 3.11% (FLEN, 3 h) | 12,100 | 8,500 | 4,800 | 10.0 / 14.2 / 24.9 |
| 3.54% (RAM, 24 h) | 10,600 | 7,400 | 4,200 | 11.3 / 16.1 / 28.3 |
| about 5% (capture-corrected, DERIVED) | 7,500 | 5,300 | 3,000 | 16.0 / 22.8 / 40.0 |

At p within the published range (4 to 5.7%), S10c (8,000) passes 15 once the core reaches about 3.5% (p 5.7%) or about 5% (p 4%); at 3.11% it falls just short (14.2 at p 5.7%). S10c is at the line, not well past it.

## Recommendation

Do not scale N. Keep S10c (8,000 CA3, 3.3 GB, about 27 min per 4-day job; 2 brains on the PC now, about 8 on an empty PC, 4 per neura-1 at about 0.03 EUR each). Take the core size per memory as the next decision: why the model's core is about 15 to 160 times smaller than a real engram (3 to 5% of CA3, Cupolillo 2025). Is a real engram made only of plateau cells? Tagged engram cells are marked by activity (c-Fos), not by plateaus. That is a literature step first (rule: research before fixing), then a proposal. Also bring set-3 p into the published range (10% now, top of range about 4 to 5.7%) before any claim, because the counts above depend on it.

**For the game characters:** a real-size CA3 (227,000 cells, 266 GB) is out of reach even for one NPC. At S10c a brain costs 3.3 GB, so a PC holds a few and a server four. Many-NPC worlds stay on the population layer (memory note: many-brains target) unless the per-brain cost falls. The core-size route keeps that budget. The N route multiplies it by about 80.

## Cost of this proposal

0 EUR, no runs. The arithmetic script runs in under 1 s.
