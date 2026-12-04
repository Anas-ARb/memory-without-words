# Item 16: DG stage D1 (Python only), build and untrained checks. Declared before any check (2026-11-08 23:25)

Approved by the review assistant at 23:15. Design: `audits/2026-11-08_item15_dg_design.md`.
- PC, 0 EUR.
- The only code change is two optional size fields in `cpm/circuit_s10c.py` (`n_dg`, `n_dgi`). When absent, nothing changes, so the default run is bit-identical by construction. All other D1 settings are existing parameters, passed as overrides.
- D2 (kernel) is not approved and not touched.

## Settings (all with Item 7's event path to DG on, as the LEC-like event input)

| Setting | Granule cells / DG interneurons | In-degrees | Inhibition w_dgi_dg | EC to DG w | Mossy to CA3 |
|---|---|---|---|---|---|
| S0 (Item 7, for reference) | 1,600 / 80 | as built | 12 | 4.0 | p 0.0125, w 25 |
| S1 | 16,000 / 800 | kept per cell: p_dg_dgi 0.1 -> 0.01, p_dgi_dg 0.3 -> 0.03 (EC and event p unchanged, so per-cell inputs are the same) | 12 | 4.0 | p 0.0019 (15 CA3 cells per granule cell), w 59 (9.6 mV) |
| S2 | as S1 | as S1 | 24 | 4.0 | as S1 |
| S3 | as S1 | as S1 | 48 | 4.0 | as S1 |
| S4 | as S1 | as S1 | 48 | 5.0 | as S1 |

- **This is a declared 4-setting grid, not tuning.** The best setting is the one with the highest DG2 among those that keep DG3, with DG1 as the tie-break.
- That setting is then run on seeds 116 and 117 for the noise SD.
- The mossy changes do not affect the DG probes, since nothing feeds back from CA3 to DG. They matter only for DG6.

## Checks (`a0/evdg_check.py`, untrained circuit, plasticity off, 6 places x 9 events, two repeats per place and event, 300 ms reads)

| # | Line | Rule |
|---|---|---|
| L0 | Ledger | synapse count and arrays memory printed before any probe; 16,000 is run only if the build fits in PC memory with 2 GB spare; 38,400 only if the ledger says it fits |
| DG1 | Separation | same-event Jaccard minus different-event Jaccard >= 0.1 |
| DG2 | Repeat overlap | same place and event, two repeats: Jaccard >= 0.5 |
| DG3 | Active fraction | 1 to 5% of granule cells per probe |
| DG6 | No runaway | best setting, 2 lived days at full scale on the PC (seed 115): CA3 rate within 2 x S0's day-2 rate and no runaway guard fault |

- **Noise SD:** the SD over the 6 places (per seed), plus the SD over seeds 115 to 117 for the best setting.
- **If DG1 and DG2 pass:** the D3 variant (tag = >= 1 mossy spike from >= 2 different granule cells within the visit window; tau_t from the 14c sweep) gets scored log-only like 14c. That needs a lived run and is declared separately when it happens.
- **If no setting passes DG2:** report and stop; D2 gets its case paragraph.

## Predictions

| Prediction | P |
|---|---|
| L0: the 16,000 build fits on the PC | 0.80 |
| S1 (size alone, in-degrees kept) changes DG2 by less than 0.05 from S0 | 0.75 |
| Some setting keeps DG3 (1 to 5%) | 0.70 |
| Some setting reaches DG1 (separation >= 0.1) | 0.35 |
| Some setting reaches DG2 (repeat Jaccard >= 0.5) | 0.25 |
| Stronger inhibition (S3, S4) raises DG2 above S1 | 0.55 |
| DG6 passes for the best setting | 0.60 |

## Result (2026-11-08 22:24 to 22:45 PC clock, 0 EUR; `a0/evdg_check.py`, results/evdg/check_s10c_s115_n_dg16000*.json)

### Summary

- **D1 FAILS DG1 and DG2 at every setting. Stopped as declared.**
  - The best repeat overlap is Jaccard 0.201 (S1; SD over places 0.008), against the 0.5 line.
  - The best separation is 0.006, against 0.1.
  - Active fraction stays IN (1.2 to 2.3%).
- **Size alone (S1) changes nothing,** as predicted: 0.189 -> 0.201. Granule cells see the same inputs per cell, so they behave the same.
- **Stronger inhibition makes the code sparser and less repeatable:**
  - S2: Jaccard 0.161;
  - S3: 0.128;
  - S4, with stronger EC input on top: 0.162.
  - Fewer cells fire, and which ones fire is left more to chance.
- **The event input still does not choose granule cells.** With the event on, fewer cells fire than with no event (2.3% vs 3.3% in S1), and separation stays near 0. The event drive reaches the DG interneurons and suppresses DG, as in Item 7.
- **L0 ledger IN:** 22.7 million synapses (2.1 x the 10.7 million of S0), built and probed on the PC in about 200 s per arm. 38,400 granule cells were not tried, since 16,000 already gave no gain.
- **Not run, by the stop rule:** seeds 116 and 117, DG6 and the D3 variant. The SD above is over the 6 places of seed 115.

### Table (seed 115, event path on; SD over 6 places)

| Setting | Repeat Jaccard (DG2, line 0.5) | SD | Separation (DG1, line 0.1) | SD | Active with event (DG3) | Active, no event | DG read rate (Hz) |
|---|---|---|---|---|---|---|---|
| S0 (Item 7) | 0.189 OUT | | 0.011 OUT | | 2.17% IN | 3.30% | 0.089 |
| S1: 16,000 GC, in-degrees kept, mossy 15 x w 59 | 0.201 OUT | 0.008 | 0.005 OUT | 0.004 | 2.28% IN | 3.28% | 0.097 |
| S2: + inhibition x 2 | 0.161 OUT | 0.005 | 0.006 OUT | 0.007 | 1.55% IN | 2.81% | 0.063 |
| S3: + inhibition x 4 | 0.128 OUT | 0.004 | 0.002 OUT | 0.004 | 1.17% IN | 2.31% | 0.046 |
| S4: inhibition x 4, EC to DG w 5.0 | 0.162 OUT | 0.007 | -0.000 OUT | 0.005 | 2.33% IN | 4.49% | 0.102 |

- Without the event path, S1 gives Jaccard 0.242 and separation 0.001.

### A measurement point for the reviewer (not run; it would be a new declaration)

- **The probe read is 300 ms. At 0.05 to 0.1 Hz,** an active granule cell fires about once per read (0.1 Hz x 0.3 s x 1 / 0.023 active, about 1.3 spikes per active cell). So the repeat Jaccard of a 300 ms read is largely Poisson luck.
- **What D3 needs instead:** the D3 tag is set "within the visit window", which is 4 to 9 s, and in vivo DG stability is measured over minutes. The DG2 that matters for D3 is the overlap of the cells that fire at least once over a whole visit window.
- **Cost of that check:** the same tool with a longer read (a Python parameter), 0 EUR, about 10 to 20 min on the PC.

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| L0: 16,000 fits on the PC | 0.80 | TRUE | 0.04 |
| S1 changes DG2 by < 0.05 | 0.75 | TRUE (+0.012) | 0.0625 |
| Some setting keeps DG3 | 0.70 | TRUE (all four) | 0.09 |
| Some setting reaches DG1 | 0.35 | FALSE | 0.1225 |
| Some setting reaches DG2 | 0.25 | FALSE | 0.0625 |
| Stronger inhibition raises DG2 | 0.55 | FALSE (it lowers it) | 0.3025 |
| DG6 passes | 0.60 | not run | |

Brier = 0.68 / 6 = **0.113**.

## D2 (kernel work): NEEDS-OWNER. Change list, bit-identity plan, and the case

**Change list (none done):**
1. **Burst-capable granule cells:**
   - a per-cell slow depolarising variable u (T-type-like after-depolarisation) for the DG population only: after a spike, u += a_b and decays with tau_b (about 20 to 50 ms);
   - it adds to the membrane update.
   - New arrays u, a_b, tau_b of size N, with a_b = 0 outside DG. New kernel arguments in `cpm/circuit_d36._kernel_d36`, regenerated into `a0/kernel_lean.py` by `a0/lean_gen.py` and mirrored in `a0/kernel_live.py`.
2. **Mossy short-term facilitation:**
   - a per-synapse facilitation factor F on the DG to CA3 synapses only: on each pre spike the delivered weight is w x F, then F += f_inc x (F_max - F); F decays to 1 with tau_F (about 0.5 to 1 s);
   - targets: Vyleta 2016, 2.57x for the 2nd and 3.12x for the 3rd spike at 50 Hz.
   - New array F (size of the synapse list, 1 for other synapses), a mask of mossy synapses, and code in the spike-delivery loop.

**Bit-identity plan:**
- With a_b = 0 everywhere and f_inc = 0, the new terms must be exact no-ops: u stays 0 and F stays 1.0, and x * 1.0 and x + 0.0 are exact in floating point.
- Test: S12 seed 115 at 1% and at full scale, via `a0/bitid_cmp.py` against the current outputs. All 267+ arrays and json items identical.
- Then a timing check: the extra arrays must not slow the kernel more than 5% (the speed rule).

**Case: AGAINST doing D2 now.**
- D1 shows that the DG code itself is the problem: the event input does not choose granule cells, and the same visit gives a different 300 ms set each time.
- Bursts and facilitation change how strongly DG drives CA3, not which granule cells fire. Built now, they would carry a noisy, non-separated code to CA3 more strongly, which would likely hurt G2 and the CA3 code.
- **Better order:**
  1. the long-window DG2 check above (0 EUR);
  2. if separation stays near 0, a Python-only fix of the event input to DG: event drive to granule cells stronger than to DG interneurons, which is Item 7's failure;
  3. D2 only after DG gives a stable, separated code over a visit window.
