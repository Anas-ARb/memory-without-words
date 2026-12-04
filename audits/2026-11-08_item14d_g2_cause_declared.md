# Item 14d: why does the danger core fail G2? Log-only, 0 EUR, PC. Declared before looking (2026-11-08)

Approved by the review assistant after line 9. This reports shares only. Nothing is tuned and nothing is run.

## Cases (danger@1 core, arm g66d50 with the memory-level gate, G2 = the core's median rate at non-memory places in the PC1 probe, divided by the same for IL of the same world and seed)

| Set | Files | Seeds | G2 danger | High (> 1.25) |
|---|---|---|---|---|
| W1001 | D50 arm a (`d5012_cloud/full/d50`) | 115 to 118 | 0.84 to 0.90 | none |
| W1170 | line 9 (`w2_cloud/results/w2`) | 115 to 118 | 0.783 to 1.385 | seed 116 |
| R8 | line 8 option A, danger recalled (`rcu_cloud/results/rcu`), world 1001 | 115 to 118 | 1.18 to 2.07 | seeds 115, 116, 117 |

- R8 is added beside the two worlds because it holds most of the high cases. It is the same network as W1001 after one recall update, so it gives a within-seed before and after.
- **High** is G2 > 1.25, and **low** is the rest. There are 4 high and 8 low danger cases over the three sets. Bite is reported beside as a contrast (it passes everywhere but 1.214 in R8 seed 115).

## Measures (from saved files only)

1. **Which places carry the excess.**
   - For each non-memory place Q: the excess e_Q = core_Q(arm) - core_Q(IL), from the PC1 f = 0 rows, which are exact probe means.
   - Reported: the share of the positive excess carried by the top 3 places, and whether those places are:
     - (a) a memory place of another memory's core that shares cells with the danger core (the overlap count from keep.json "ref");
     - (b) a place where danger also has a core, other than place 1 (none expected: danger is cored only at 1);
     - (c) a place visited in the same visit as a danger@1 event (none expected: different places).
   - Also: the Spearman correlation over Q between e_Q and the number of danger-core cells that are also in a core at Q.
2. **Which cells carry it** (per-cell proxy as `a0/g2_split.py`: each core cell's spike rate in real visits to non-memory places on day 5 against day 1 of the same run, from keep visit_counts; PC1 kept no per-cell counts).
   - Groups: in another memory's core ("shared"), or not.
   - Set-3 input sum: the sum of w_s3 onto the cell divided by its w_start sum. Top third against the rest.
   - Strong set-3 inputs (> 1.5 x w_start) from cells of other cores.
   - Reported: the share of the day-5 excess carried by each group and by the top third of set-3 gain, for high cases against low cases.
3. **Place-input overlap.** The EC place input is rebuilt from the seed. If that cannot be done without running the network, it is listed as not measured and dropped. The proxy is the CA3 place cells active at both P = 1 and Q in the IL run's visit counts (cells firing at >= 1 Hz at both).
4. **Danger gain.** Existing files only:
   - noise-stream runs at danger gain 6.6 (`mm12`, arm g66) and 3.4 (`mmc12`, arm g66d34), each with the memory gate at cap 12;
   - beside D50 at 5.0, which is an exact stream and so only roughly comparable.
   - Reported: the danger G2 against gain, if the IL references for those runs exist. Otherwise it is marked not measurable from files.

## What counts as an answer

- A factor "explains" G2 if it carries >= 0.5 of the excess in high cases and is at least 1.5 x its share in low cases. Otherwise it is reported as present but not explaining.

## Predictions

| Prediction | P |
|---|---|
| The top 3 places carry >= 0.6 of the positive excess in high cases | 0.60 |
| Those places are mostly places where another memory's core shares cells with the danger core | 0.55 |
| Shared cells carry >= 0.5 of the per-cell excess in high cases (and 1.5 x low) | 0.45 |
| Top third of set-3 gain carries >= 0.5 of the excess in high cases | 0.50 |
| Danger G2 rises with danger gain across the existing arms | 0.55 |
| No single factor meets the "explains" rule | 0.40 |

## Result (2026-11-08 19:10, PC, 0 EUR, `a0/g2_cause.py`, output `results/g2_cause.json`)

### Summary

- **No single route explains the danger G2 failures.** The one factor that follows G2 cleanly is the danger core's overall drive. Across the existing arms, danger G2 rises steadily with the danger gain:
  - gain 3.4: 0.59 to 0.71;
  - gain 5.0 (D50): 0.84 to 0.90;
  - gain 6.6: 1.06 to 1.20.
- **In the high cases the excess is spread over more places, not focused on one.** The top 3 places carry 0.56 of it, against 0.74 in low cases. That looks like a core that is more excitable everywhere, not a leak through one shared place or one set of shared cells. Hypothesis, not tested.
- **Shared cells carry most of the excess in every case, high or low.** Cells that are also in another memory's core are 0.32 of the core but carry 0.69 to 0.70 of the excess, about 2.2 x their share. So sharing is where off-place firing lives, but it does not separate high from low.
- Nothing tuned or run.

### High (G2 > 1.25, n = 4: W1170 seed 116, R8 seeds 115 to 117) against low (n = 8)

| Measure | High | Low | Explains? (>= 0.5 in high and >= 1.5 x low) |
|---|---|---|---|
| Top 3 places' share of the positive excess | 0.559 | 0.744 | no (lower in high) |
| Top 3 places with danger cells shared with a core there | 0.583 | 0.458 | no (1.27 x) |
| Spearman, place excess vs shared cells at that place | 0.08 | 0.05 | no |
| Shared cells' share of the per-cell excess (their share of the core: 0.315 / 0.326) | 0.685 | 0.704 | no (1.0 x) |
| Top third of set-3 input gain, share of the excess | 0.432 | 0.254 | no (below 0.5; 1.7 x) |
| Spearman, place excess vs place-input overlap with place 1 (W1170 only) | 0.297 (1 case) | 0.153 | no |

**Danger G2 against danger gain (memory gate, cap 12, seeds 115 to 118):**
- 3.4: 0.710 / 0.589 / 0.686 (seed 116 missing)
- 5.0: 0.873 / 0.899 / 0.844 / 0.865
- 6.6: 1.195 / 1.178 / 1.107 / 1.062
- 3.4 and 6.6 are noise-stream runs and 5.0 is exact; all are compared against the exact IL. So this is the same rule across arms, but not the same stream.

**Where the excess sits (per case, top place):**
- W1001: place 11 (bite and talk:mara cores) carries 0.24 to 0.90 of the danger excess on all 4 seeds.
- After the recall update (R8), place 11's share drops to 0.17 to 0.37, and the excess spreads over places 13, 0, 15 and 4.
- W1170: places 8 and 7 lead, and neither has any core.

### Limits

- Only 4 high cases. Three of them (R8) are the same networks as W1001 after one recall update, so they are not independent.
- The per-cell measure uses real-visit counts (as in `a0/g2_split.py`), and for R8 these are D50's visits from before the update. So R8's per-cell excess equals W1001's; only its set-3 grouping differs. Per-cell measures separate high from low on one true case only (W1170 seed 116).
- **Set-3 input sum is normalised per cell** (median gain exactly 1.000), so "high set-3 input sum" cannot exist as such. The top-third measure only ranks small departures from 1.
- EC place input was not rebuilt. The overlap proxy (CA3 cells >= 1 Hz at place 1 and at Q, from IL visits) exists only for W1170, because the world 1001 IL keep files are not in `il_cloud`.
- Gain is a dose-response across arms, not a within-seed test.

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| Top 3 places carry >= 0.6 of the excess in high cases | 0.60 | FALSE (0.559) | 0.36 |
| Those places mostly share cells with the danger core | 0.55 | TRUE (0.583) | 0.2025 |
| Shared cells explain (>= 0.5 and 1.5 x low) | 0.45 | FALSE (0.685 vs 0.704) | 0.2025 |
| Top third of set-3 gain carries >= 0.5 in high cases | 0.50 | FALSE (0.432) | 0.25 |
| Danger G2 rises with danger gain | 0.55 | TRUE | 0.2025 |
| No single factor meets the rule | 0.40 | TRUE | 0.36 |

Brier = 1.5775 / 6 = **0.263** (poor: the place-concentration guess was the wrong way round).

### What it means

- **G2 looks like a level problem, not a routing problem.** The danger core fires too much everywhere once its drive is up, either from a higher gain or from recall raises that are 77% within the core (line 8). The shared cells are where that firing shows, at every level.
- **A test that would decide it (a run, so not done here; the owner's or reviewer's call):** the line 8 update with the danger gain at 3.4 to 4.2, or a per-core normalisation of the recall raises. Either would be a new declaration.
