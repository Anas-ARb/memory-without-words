# Item 18d: selective DG-made tags, log-only. Declared before looking (2026-11-09 01:15)

Approved by the review assistant at 01:10.
- **Data:** the 18b run (J2: g66d50 with no gate plus E3, seed 115, `results/i18/j2`). It holds per-visit granule counts, the mossy wiring and the raised inputs.
- **Scoring:** as 18b and 14c (block, kept), at tau_t = 30 min, 6 h, 1 day and unlimited. A tag counts only in a visit of the post's plateau memory (same event group, same place).
- **Cost:** PC, 0 EUR. Nothing is run except the scorer. **[MODEL-ASSUMPTION: LEC-like event input]**

## Tags

1. **Count threshold:** q is tagged in visit v if >= k distinct active granule cells (>= 1 spike in v) project to q. k = 2, 4, 6, 8, 12. k = 2 is 18b.
2. **Competition (proxy for detonation by feedforward-inhibition winner-take-all):** q is tagged if it is in the top p% of CA3 cells by mossy drive in visit v. p = 2, 5, 10.
   - Mossy drive is the count of active granule inputs. Summed weight is the same thing here, because all mossy weights are equal (w 25).
   - Ties are broken by a fixed uniform jitter, rng [115, 18], so exactly p% are tagged.
3. **Memory specificity of the best tag:** the Jaccard of tagged CA3 sets between visits of the same memory (same place and event group) and between event visits with different events.

## Lines

- **DG7:** block >= 0.90 and kept >= 0.9 at some tau_t. Best = the highest block among tags with kept >= 0.9.
- If DG7 passes, it is reported as PASS (log-only), and the learning run with the DG tag in place of the oracle tag is proposed.
- If all fail: the D2 case with numbers, the revert-point steps, then D2 under the owner's 22:43 approval, plus the burst-like log-only bound from a DG raster.

## Predictions

| Prediction | P |
|---|---|
| Tagged fraction at k = 4 is below 30% | 0.70 |
| Some count-threshold k reaches block >= 0.90 with kept >= 0.9 | 0.15 |
| Some competition p reaches block >= 0.90 with kept >= 0.9 | 0.25 |
| Kept falls below 0.9 before block reaches 0.9, for both families | 0.70 |
| Best tag: same-memory Jaccard >= 0.5 and different-event Jaccard <= 0.2 | 0.45 |

## Result (2026-11-09 01:25, PC, 0 EUR, `a0/dg_tag2.py`, output results/i18/j2/dg_tag2.json)

### Summary

- **DG7 FAILS for every tag. Making the tag selective trades kept for block one to one:**
  - k = 8 blocks 0.94 but keeps 0.05;
  - the top 5% by mossy drive blocks 0.91 but keeps 0.06;
  - the only tag with kept >= 0.9 is k = 2 (block 0.08).
- **Why, measured (an extra check, beside the declared ones): the DG code does not point at the memory's CA3 core.**
  - For 14 memory-places, the same-size set of CA3 cells most driven by that memory's DG visits recovers **0.006** of its core, against chance **0.010**.
  - Core cells receive the same DG drive as any CA3 cell: 7.21 against 7.15 active granule inputs summed over the memory's visits.
  - The DG code is memory-specific (17b), but the mossy wiring is random with respect to the cores, and the cores are chosen elsewhere: by the event ensembles and the harness's D36a plateau schedule.
- **Consequence for D2: AGAINST, on this evidence.**
  - Bursts and facilitation would make a DG tag narrower, like the top-p% tag here, but no better aimed.
  - A narrow tag that is unrelated to the core blocks right and wrong raises alike, as the top 2% does (block 0.96, kept 0.02).
  - Step (5) of the 18d approval (start D2 if all fail) assumed a narrower tag would fix DG7. This check refutes that, so **D2 was not started**, no revert tag or branch was made, and the burst raster bound was not run. NEEDS-OWNER.
- **What would fix it (Python-only, for approval): the DG chooses the core.** This is design D3's "instructive variant".
  - The D36a plateau schedule picks plateau cells from the CA3 cells most driven by the current visit's DG code (top p% by active granule inputs within the event ensemble, or instead of the ensemble).
  - The core of each memory is then by construction the set its DG code reaches, and the DG tag lines up with it.
  - MODEL-ASSUMPTION: mossy detonation selects the plateau cells. The biological direction exists (mossy input as a teacher for CA3 is proposed; see the Item 15 literature gaps), but it is not shown at this level.

### Table (no-gate E3 run, seed 115; tagged fraction = share of CA3 cells tagged per event visit; block and kept at tau_t 30 min, which equals 6 h)

| Tag | Tagged | Block (>= 0.90) | Kept (>= 0.9) | Jaccard same memory / different event |
|---|---|---|---|---|
| count k = 2 (18b) | 83.6% | 0.076 | 0.907 | |
| count k = 4 | 42.2% | 0.403 | 0.580 | 0.593 / 0.289 |
| count k = 6 | 12.6% | 0.768 | 0.210 | |
| count k = 8 | 2.4% | 0.942 | 0.051 | 0.240 / 0.018 |
| count k = 12 | 0.03% | 0.999 | 0.001 | 0.133 / 0.000 |
| top 2% | 2.0% | 0.961 | 0.022 | 0.253 / 0.020 |
| top 5% | 5.0% | 0.908 | 0.061 | 0.305 / 0.043 |
| top 10% | 10.0% | 0.830 | 0.126 | 0.357 / 0.077 |

- With tau_t unlimited, kept rises by 0.02 to 0.05 and block falls by about as much. The ordering is the same.
- Jaccard pairs: 13 same-memory pairs and 587 different-event pairs.

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| Tagged fraction at k = 4 below 30% | 0.70 | FALSE (42.2%) | 0.49 |
| A count threshold reaches DG7 | 0.15 | FALSE | 0.0225 |
| A competition tag reaches DG7 | 0.25 | FALSE | 0.0625 |
| Kept falls below 0.9 before block reaches 0.9, both families | 0.70 | TRUE | 0.09 |
| Best tag: same-memory >= 0.5 and different-event <= 0.2 | 0.45 | FALSE (k = 4: 0.59 / 0.29; top 10%: 0.36 / 0.08) | 0.2025 |

Brier = 0.8675 / 5 = **0.174**.
