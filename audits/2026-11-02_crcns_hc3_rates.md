# CRCNS hc-3 whole-session rates: validation row and redesign input (2026-11-02)

**Source:** Mizuseki K, Sirota A, Pastalkova E, Diba K, Buzsaki G (2013), CRCNS.org, doi 10.6080/K09G5JRZ. These are the metadata tables the owner downloaded (OWNER-READ). CRCNS terms: cite, do not redistribute.
- The local copy is `data/crcns_hc3/crcns-hc3-metadata-tables.zip`. `data/` is now in `.gitignore`, so the copy is never pushed.
- Field: `totalFireRate`, which per the table schema is "num of spikes divided by total recording length", sleep sessions included. Cells with a value of 0 or NaN are left out (15 NaN rows).
- Reproduce with `python -m a0.hc3_rates`, which reads the zip and writes `results/hc3/rates.json`.

## Rates (DERIVED; numpy linear percentiles, owner's numbers re-computed)

| Group | n | p5 / p25 / p50 / p75 / p95 (Hz) | Mean | Share < 1 Hz | log10 SD |
|---|---|---|---|---|---|
| CA3 pyramidal | 882 | 0.046 / 0.106 / 0.231 / 0.545 / 1.118 | 0.390 | 0.933 | 0.468 |
| CA3 interneuron | 198 | 0.360 / 2.167 / 6.267 / 14.547 / 25.168 | 9.323 | 0.126 | 0.585 |
| CA1 pyramidal | 3,107 | 0.083 / 0.227 / 0.459 / 0.941 / 2.218 | 0.731 | 0.774 | 0.440 |
| CA1 interneuron | 419 | 1.681 / 6.095 / 12.189 / 19.615 / 30.982 | 13.662 | 0.024 | 0.419 |
| DG granule (table: DG p) | 66 | 0.037 / 0.089 / 0.167 / 0.343 / 0.855 | 0.309 | 0.970 | 0.442 |
| DG interneuron | 52 | 0.806 / 2.747 / 5.737 / 12.780 / 18.727 | 7.579 | 0.077 | 0.490 |

**Check against the owner's numbers:**
- n and means match exactly: 882, 0.390; 198, 9.32; 3,107, 0.731; 419, 13.7.
- The owner's CA1 pyramidal median (0.459), CA1 interneuron median (12.2) and DG median (0.166 against 0.167) also match.
- The other percentiles differ only by percentile method: for CA3 pyramidal p95, 1.109 owner against 1.118 linear (1.119 nearest). For CA3 interneuron p5, 0.277 owner equals numpy's "weibull" method, and median 6.15 is near "nearest" (6.148). The owner probably used a different method or tool; no data difference.

## (1) Validation row (report-only, not a gate)

The model's daily rate is CA3 spikes over all simulated time that day, sleep included (`cpm/run.py`, `_rates(day, counts, sim_s)`), which is the same kind of quantity as `totalFireRate`. The wake/sleep share is not matched, so this compares means only (MINE).

| Quantity | Model (D46 step 3b, S10c, seeds 111, 112, 114, days 1 to 4; 113 days 1, 4) | Data | Where the model sits | |
|---|---|---|---|---|
| CA3 pyramidal mean rate | 0.429 to 0.483 Hz | mean 0.390, median 0.231, p75 0.545 | 68th to 71st percentile of cells; 1.10 to 1.24 x data mean | **IN** (p25 to p75) |
| CA3 interneuron mean rate | 7.15 to 14.56 Hz | mean 9.32, median 6.27, p75 14.5 | 52nd to 75th percentile | **IN** |
| Seed 113, day 3 (runaway day) | CA3 1.587 Hz | p95 1.118 | above the p95 of single cells, as a population mean | **OUT** |

**Caveats (owner 2026-11-02):**
- hc-3 counts only sorted units that fired; silent cells are missing. The real population mean is therefore at or below 0.390 Hz (an upper bound). The model's 1.10 to 1.24 x ratio is a lower bound on how far above the data the model sits.
- The model's CA3i mean varies about twofold across seeds and days: 7.15 to 14.56 Hz, which is 2.04 x (DERIVED). Days 1 and 2 sit at 12.5 to 14.6 Hz; days 3 and 4 at 7.2 to 11.2 Hz.

## Spread check (owner-approved 2026-11-02, report-only, no new run)

**What was asked:** per-cell log10 SD, share under 1 Hz and share silent, from D46 step 3b's per-cell CA3 and CA3i counts (S10c, seeds 111 to 114, each day).

**Not possible from existing files: no per-cell counts were saved.**
- The 3b job file (`a0/d45.py` `_run_job`) keeps only population rates per day (`rates`: ca3, ca3i, ...) and percentiles of rate / r0.
- The lived-run file (`*_run.json`) holds the same population rows. It was also left on the server: the fetch excludes `*_run.json`, and the server is deleted.
- I checked the local D45 run file (`results/d45/r6a_q10_s114_run.json`): it has no per-cell rate field either.
- D47's step 3b, running now, writes the same fields, so it will not have them either.

**The nearest existing per-cell data (a substitute, labeled):** D46 step 4's S1 wake rates. These are `rstar_S1` in `results/d46/step4/f2_s101_s.json`: seed 101, S10c, Q5 base, pkg_v2, day S1 (plastic), all 8,000 CA3 pyramidal cells, **wake time only** (the r* measure, D43). This is not the same quantity as `totalFireRate`, which includes sleep, and there is one seed and no CA3i. Percentile method: numpy linear. log10 SD is over cells with rate above 0.

| Quantity | Model S1 wake, seed 101 (n 8,000) | hc-3 CA3 pyramidal (n 882) | |
|---|---|---|---|
| log10 SD (cells > 0) | 0.383 | 0.468 (pooled over sessions and animals; see the within-session row below) | |
| Share under 1 Hz (all cells) | 0.872 | 0.933 | |
| Share silent (0 spikes) | 0.001 (about 8 cells) | not observable (unsorted silent cells absent) | |
| p5 / p25 / p50 / p75 / p95 (Hz, cells > 0) | 0.084 / 0.227 / 0.418 / 0.716 / 1.384 | 0.046 / 0.106 / 0.231 / 0.545 / 1.118 | |
| Mean | 0.532 | 0.390 | |

- **Within-session comparison (owner correction 2026-11-02; the main comparison for a one-brain, one-day model).** The pooled 0.468 mixes sessions and animals: the SD of the session means is 0.197. DERIVED by `a0/hc3_rates.py` (`results/hc3/rates.json`, key `within`): CA3 pyramidal, sessions = `topdir` with at least 15 cells, 28 sessions, 879 cells. SDs are ddof 0, the same as the model figure; numpy linear percentiles. The model is seed 101's S1 awake rates (cells that fired), as above.

| Quantity | Model | hc-3 within-session: pooled / median (range over 28 sessions) | Sessions at or below the model | hc-3 pooled over all cells | |
|---|---|---|---|---|---|
| log10 SD | 0.383 | 0.437 / 0.409 (0.255 to 0.710) | 11 of 28 | 0.468; within-animal (5 rats) 0.465 | **IN** the session range; gap 0.03 to 0.05 |
| Share under 0.1 Hz | 0.078 | 0.231 / 0.217 (0.056 to 0.579) | 1 of 28 | 0.232 | **IN** the range, at its low edge |
| p95 / p5 | 16.6 | median 16.8 (5.5 to 58.1) | 13 of 28 | 24.3 | **IN**, at the median |

  These match the owner's figures (0.437, 0.409, 0.255 to 0.710, 0.197, 0.465). With N - k in the denominator the pooled values are 0.444 and 0.466. CA3 interneurons: only 1 session has at least 15 cells, so there is no within-session row (within-animal SD 0.555).

- **Reading (restated, MINE):**
  - Measured within a session, the spread gap is small: 0.383 against 0.41 to 0.44, a gap of 0.03 to 0.05. The model's p95/p5 sits at the session median.
  - The clearer difference is the slow tail: 0.078 of cells under 0.1 Hz against a session median of 0.217. Only 1 of 28 sessions has as few.
  - The model's median is about 1.8 x higher (awake-only rates should sit above whole-session rates, so the direction is expected).
  - Including sleep time (HN1) would lower whole-session rates, so the model's share under 0.1 Hz would rise. How far is open until HN1's data exist.
  - Session percentiles from 15 to 67 cells are noisy at p5, so the p95/p5 range is wide.
- **CA3i:** not available per cell in any existing file.
- **Hypothesis (owner, recorded as MINE, untested; now mostly about the thin slow tail):** the narrow spread is already there on the S1 warm-up day, before pkg_v2 acts. So it most likely comes from homogeneous cell parameters and inputs (rest potential, threshold, in-degree, input drive), not from homeostasis. Linked to Q14: a lognormal set point only matters if the cells can also be spread by their parameters and inputs. Later checks, both report-only and not now (owner 2026-11-02): the spread of per-cell parameters and in-degrees in the built circuit, and the rate spread on a plasticity-off day before any homeostatic step.
- **To do the check as asked (declared as Harness note HN1 in DEVIATIONS):** save per-cell CA3 and CA3i daily counts in the R6a job output. That is a harness change, to be declared before the next 3b-type run; it cannot be added to the D47 3b running now.

## (2) Redesign input (recorded, not used yet)

Per-cell set points could be drawn from a lognormal with log10 SD about 0.47 (CA3 pyramidal 0.468 here). Mizuseki and Buzsaki 2013 report the lognormal rate distribution itself (VERIFIED-RECORD, by the owner's note). Queued as Q14 in RESEARCH_QUEUE.

## (3) Next: event and in-field rates

Pick 1 or 2 CA3-rich sessions from the session cell-counts list to download, after the owner has read the dataset's description PDF. Nothing has been downloaded yet. A download of a session tar.gz needs the owner's go, with its size stated (`hc3-files.csv` lists the sizes).
