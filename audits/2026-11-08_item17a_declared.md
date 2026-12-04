# Item 17a: DG repeat overlap and separation over a visit window. Declared before running (2026-11-08 22:58)

Approved by the review assistant at 22:55. Read-only, PC, 0 EUR.
- **Tool:** `a0/evdg_check.py`, with one added option, `read_ms`. It sets cpm.run's READ_MS, with CUE_MS = read_ms + 200, during the probes only, then restores them.
- **Read:** 6,000 ms, the median D50 visit window (5.9 s; range 4.0 to 8.9 s).
- **Settings:** S0 (1,600 granule cells, as built) and S1 (16,000, Item 16), event path on, seed 115, 6 places x 9 events, two repeats.
- **Measures (as Item 16):** the Jaccard of the cells that fire at least once in the read, for a repeat of the same place and event against a different event, and the separation. SD over places.

## Lines (Item 15)

- DG2 repeat Jaccard >= 0.5.
- DG1 separation >= 0.1.
- DG3 active fraction 1 to 5%. Over 6 s, more cells fire at least once, so DG3 is read at the visit level too.

## Predictions

| Prediction | P |
|---|---|
| Repeat Jaccard rises above the 300 ms value by >= 0.2 | 0.70 |
| DG2 (>= 0.5) reached at 6 s for S0 or S1 | 0.40 |
| DG1 (separation >= 0.1) reached at 6 s | 0.15 |
| Active fraction at 6 s above 5% (DG3 OUT at the visit level) | 0.55 |

## Result (2026-11-08 22:50 to 23:21 PC clock, 0 EUR; results/evdg/check_s10c_s115*read_ms6000*.json)

### Summary

- **Over a 6 s visit window the DG code repeats, but it does not tell events apart.**
  - Repeat Jaccard: 0.504 (S1, SD 0.003) **IN** and 0.496 (S0, SD 0.020), OUT by 0.004.
  - Different-event Jaccard is about as high: 0.491 / 0.487.
  - So separation is 0.014 / 0.009. **DG1 OUT.**
- **Active fraction over the visit is 13.8%** (S0 and S1). **DG3 OUT** at the visit level (line 1 to 5%). With no event it is 16.9 to 17.5%; the event lowers activity, as before.
- **Reading:** the DG set is fixed by the place input. The event input only thins it (through the interneurons) and does not choose cells. That is the 17b case, so 17b starts.

| Setting | Repeat Jaccard (DG2) | Different event | Separation (DG1) | Active, event | Active, no event | Rate (Hz) |
|---|---|---|---|---|---|---|
| S0, 300 ms (Item 7) | 0.189 | 0.178 | 0.011 | 2.2% | 3.3% | 0.089 |
| S0, 6 s | 0.496 OUT (SD 0.020) | 0.487 | 0.009 OUT | 13.8% OUT | 17.5% | 0.088 |
| S1, 6 s | 0.504 IN (SD 0.003) | 0.491 | 0.014 OUT | 13.8% OUT | 16.9% | 0.096 |

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| Repeat Jaccard rises by >= 0.2 over the 300 ms value | 0.70 | TRUE (+0.30) | 0.09 |
| DG2 reached at 6 s for S0 or S1 | 0.40 | TRUE (S1 0.504) | 0.36 |
| DG1 reached at 6 s | 0.15 | FALSE | 0.0225 |
| Active above 5% at 6 s | 0.55 | TRUE (13.8%) | 0.2025 |

Brier = 0.675 / 4 = **0.169**.
