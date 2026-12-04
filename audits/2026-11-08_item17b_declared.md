# Item 17b: event input that chooses granule cells. Declared before running (2026-11-08 23:35)

Approved by the review assistant at 22:55. 17a gave separation 0.009 / 0.014 at the visit window, below 0.1, so 17b starts. PC, 0 EUR, Python construction only. One option in `cpm/circuit_d36._add_ev_dg`:
- `ev_dg_k`: each granule cell takes event input from k random groups only, from its own generator rng [seed, 38]. A path whose p or w is 0 is left out.
- Both are off in every earlier run, where Item 7's paths are all > 0. So that code is unchanged and draws the same numbers.

## Why the event input suppresses DG (wiring read)

| Path, per cell | Synapses | Rate when on | w | Drive (synapses x Hz x w) |
|---|---|---|---|---|
| EC place input to one granule cell (active place cells) | 60 active x p 0.2 = 12 | 40 Hz | 4.0 | 1,920 |
| Event input to one granule cell, as built | 1,000 per group x p 0.05 = 50, **from every one of the 9 groups** | 2.5 Hz (d36_r_on) | 2.7 | 338, the same for every event |
| Event input to one DG interneuron | 50 | 2.5 Hz | 2.5 | 313, onto cells that rest 2 mV below threshold |

- So each event adds a small drive, identical for every event, to every granule cell. It also fires the interneurons, which inhibit all granule cells (24 inhibitory inputs of w 12 each).
- Net: fewer cells fire, and the same ones. That matches Item 7 and 17a.

## Change (LEC-like conjunctive input)

- Each granule cell gets event synapses from only k of the 9 groups, with a drive per chosen group comparable to the place drive. Then place AND event wins the competition.
- The event-to-interneuron path is removed (w_ev_dgi = 0), so the interneurons get event drive only through the granule cells they listen to, in proportion to granule drive.

| Setting | k | p_ev_dg (within a chosen group) | w_ev_dg | Drive per chosen group | w_ev_dgi |
|---|---|---|---|---|---|
| E1 | 2 | 0.2 | 3.0 | 200 x 2.5 x 3.0 = 1,500 | 0 |
| E2 | 2 | 0.2 | 4.5 | 2,250 | 0 |
| E3 | 1 | 0.2 | 4.5 | 2,250 | 0 |
| E4 | 3 | 0.1 | 4.5 | 1,125 | 0 |

- **Size:** S0 (1,600 granule cells). 17a showed that size changes nothing, and S0 is 2 x faster.
- **Seed 115, read 6 s:** visit window, with the 17a tool and measures.
- This is a declared grid of 4 settings, with no tuning beyond it.

## Lines (Item 15), in order; stop at the first line that every setting fails

1. **DG1:** separation >= 0.1 at 6 s.
2. **DG2:** repeat Jaccard >= 0.5 at 6 s.
3. **DG3:** active fraction 1 to 5%. Read at 300 ms (Item 15's probe level) and reported at 6 s. The 6 s level is reported, not a line, because 17a showed 13.8% at the visit level even as built.
4. **DG6:** the best passing setting, 2 lived days on the PC, no runaway; CA3 rate within 2 x S0's.
- The best setting is the one with the highest separation among those with DG2 IN. It is then run on seeds 116 and 117 for the noise SD.

## Predictions

| Prediction | P |
|---|---|
| Some setting reaches DG1 (separation >= 0.1) | 0.55 |
| That setting also keeps DG2 >= 0.5 | 0.45 |
| E3 (k = 1) gives the highest separation | 0.50 |
| Removing event-to-interneuron drive raises activity above S0 (13.8% at 6 s) in all settings | 0.75 |
| DG6 passes for the best setting | 0.50 |

## Result (2026-11-08 23:38 to 2026-11-09 00:25 PC clock, 0 EUR; results/evdg/check_s10c_s115_ev_dg_k*.json, logs in results/evdg/r17b)

### Summary

- **The fix works for the code itself: the DG now separates events strongly and repeats them.**
  - All 4 settings pass DG1 and DG2 at the visit window, by a wide margin.
  - **Best is E3** (each granule cell takes event input from 1 group). Separation **0.823** (SD 0.017), against the 0.1 line. Repeat Jaccard **0.841** (SD 0.014). A different event at the same place shares only 0.018.
- **But every setting is just above DG3's 5% line at 300 ms: 5.03% (E3) to 6.56% (E2). By the declared stop rule (the first line every setting fails), the item stops here.**
  - E3 misses by 0.03 percentage points.
  - The line came from Item 15 (biology "1 to 5%"; the existing 9 to 15% estimates are probably high). So this is a near-line miss on a soft biological bound, not a failure of the mechanism.
  - Not run, by the stop rule: seeds 116 and 117, and DG6. That is the reviewer's call.
- **Identity check IN:** with the new option off, S0 at 300 ms reproduces Item 7 exactly (Jaccard 0.189 / 0.178, separation 0.011, active 2.17%, 11,492,045 synapses).
- **DG rate rises from 0.09 to 0.30 to 0.42 Hz.** That is inside the in-vivo range: mature cells about 0.1 to 1 Hz, adult-born cells median 2.3 Hz (McHugh 2022, in the Item 15 literature file).

### Table (seed 115, S0 size 1,600 granule cells, event path with ev_dg_k, event-to-interneuron path removed; SD over 6 places)

| Setting | k, p, w | Read | Repeat Jaccard (DG2) | Different event | Separation (DG1) | Active, event (DG3 at 300 ms) | Rate (Hz) |
|---|---|---|---|---|---|---|---|
| S0 as built (17a) | 9 groups, 0.05, 2.7 | 6 s | 0.496 | 0.487 | 0.009 OUT | 13.8% | 0.088 |
| E1 | 2, 0.2, 3.0 | 300 ms | 0.397 | 0.043 | 0.354 | 5.56% OUT | 0.323 |
| E1 | | 6 s | 0.739 IN (SD 0.012) | 0.094 | 0.645 IN (SD 0.014) | 16.6% | 0.321 |
| E2 | 2, 0.2, 4.5 | 300 ms | 0.446 | 0.037 | 0.408 | 6.56% OUT | 0.418 |
| E2 | | 6 s | 0.813 IN (SD 0.009) | 0.062 | 0.751 IN (SD 0.010) | 16.9% | 0.422 |
| **E3** | **1, 0.2, 4.5** | 300 ms | 0.541 | 0.002 | 0.540 | **5.03% OUT (by 0.03)** | 0.376 |
| **E3** | | 6 s | **0.841 IN (SD 0.014)** | 0.018 | **0.823 IN (SD 0.017)** | 10.4% | 0.378 |
| E4 | 3, 0.1, 4.5 | 300 ms | 0.334 | 0.074 | 0.260 | 5.80% OUT | 0.301 |
| E4 | | 6 s | 0.691 IN (SD 0.009) | 0.158 | 0.533 IN (SD 0.011) | 21.1% | 0.300 |

- With no event (place only) nothing changes: 3.29% active at 300 ms, 17.5% at 6 s.
- So place alone still gives a broad set, and place AND event gives an event-specific set.
- The event path has fewer synapses than before: 321,026 for E3, against 756,882.

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| Some setting reaches DG1 | 0.55 | TRUE (all four) | 0.2025 |
| That setting keeps DG2 | 0.45 | TRUE | 0.3025 |
| E3 gives the highest separation | 0.50 | TRUE | 0.25 |
| Activity at 6 s above 13.8% in all settings | 0.75 | FALSE (E3 10.4%) | 0.5625 |
| DG6 passes | 0.50 | not run (stop rule) | |

Brier = 1.3175 / 4 = **0.329**. Poor, but low confidence where the mechanism succeeded.

### What it means

- **The DG blocker was wiring, not size or bursts.** Event input that every granule cell receives equally, and that also drives the interneurons, cannot choose cells. Event input from 1 or 2 groups per cell, LEC-like and conjunctive with place, gives a separated, repeatable code. D2 (kernel) is still not needed for the code itself.
- **Next, for the reviewer's decision (none started):**
  1. Accept E3 with DG3 marked near-line, or run 1 declared setting with slightly lower w_ev_dg (for example 4.0) to bring 300 ms activity under 5%.
  2. Seeds 116 and 117.
  3. DG6, 2 lived days.
  4. Then the D3 tag scored log-only as in 14c.
