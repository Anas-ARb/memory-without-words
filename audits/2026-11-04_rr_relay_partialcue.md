# RR result, relay-gain arithmetic, and a partial-cue completion proposal (2026-11-04)

No runs. RR rule declared and pushed before computing (commit 3e075fb, DEVIATIONS RR). Scoring `a0/rr_eval.py` -> `results/rr_eval.json`.

## 1. Recall scored at CA1r(G) (day 5, place cue, event off)

| Arm | Passed (of 8) | Danger | Bite | False recall (bite and danger at places they never happened) |
|---|---|---|---|---|
| **CP g66** | **5** | 4 of 4 (ratio 3.6 to 4.8; rise +3.0 to +3.6 Hz, except 116: 1.67) | 2 of 4 (ratios 3.32, 2.13 pass; 1.83, 1.50 fail) | 8 of 164 (4.9%) |
| **CP g1** | **0** | ratios 0.31 to 1.61 | ratios 0.47 to 0.85 | 14 of 164 (8.5%) |
| CP2 a (g66, rerun) | 5 | identical to CP g66 | identical | 4.9% |
| CP2 b (g66, set-3 normalisation off) | 6 | 4 of 4 (ratios 3.86 to 5.66) | 2 of 4 | 13 of 164 (7.9%) |
| CP2 c (g1, rerun) | 0 | identical to CP g1 | identical | 8.5% |

- **CP2 a and c reproduce CP g66 and g1 exactly**, across two separate server waves: a free determinism check.
- **Predictions (owner sheet, Claude):** g66 passes in at least 6 of 8, P 0.6: **MISSED** (5); g1 in at most 1 of 8, P 0.75: **MATCHED** (0); false recall under 10%, P 0.6: **MATCHED** (4.9%).
- **Reading:** at CA1r(G) the model recalls the danger memory on every seed and the bite memory on half, with false recall at the rule's chance level (5 to 9%, the g1 arms included). Danger cores are larger (320 to 358 cells against 219 to 233 for bite), which fits the stronger signal. Set-3 normalisation off adds one bite memory and raises false recall slightly.

## 2. Relay-gain arithmetic (DERIVED; no change made)

Route (`cpm/circuit_route.py` lines 92 to 109): CA1r(G), 120 cells, to EC5(G), 120 cells, all to all at w_relay 0.794 mV; EC5(G) to the 20 event cells of G, all to all at 0.794 mV. Synapses are current-based (tau_e 5 ms); the mean depolarisation is N x rate x w x tau_e.

| Stage | Mean drive per Hz of the source group | Source rate for a 15 mV mean (rest -65, threshold -50) | Measured source rate (g66, memory place) | Short by |
|---|---|---|---|---|
| CA1r(G) to each EC5(G) cell | 120 x 0.794 x 0.005 = **0.48 mV per Hz** | about 31 Hz of CA1r(G) | 1.6 to 4.6 Hz | about 7 to 20 x |
| EC5(G) to each event cell | 0.48 mV per Hz | about 31 Hz of EC5(G) | 0.06 to 1.22 Hz | about 25 x or more |

- **Measured transfer:** CA1r(G) at about 1 Hz gives EC5(G) about 0.1 Hz; at 4.6 Hz it gives about 1.2 Hz. Fluctuation-driven firing starts below the mean-drive line (shot-noise SD about 0.9 mV at 4.6 Hz), and EC5 also gets EC place input, but the gap is an order of magnitude at each relay.
- **The readers need about 30 Hz in EC5(G), and EC5(G) needs CA1r(G) near 30 Hz.** The measured memory signal (1.6 to 4.6 Hz in CA1r(G)) is 7 to 20 times short at the first relay and does not survive the second. The chain was calibrated for event-on drive (the whole ensemble driven at event rates), not for a recall signal of a few Hz.
- **Note (owner):** the fixed ensemble -> CA1r(G) -> EC5(G) -> event chain is a non-biological, labelled-line readout still to be replaced. The relays are not changed.

## 3. Proposal (not run): a partial-cue completion test

- **Which cue form:** Nakazawa 2002 removed 3 of 4 extra-maze cues (the 4-to-1 partial-cue test; F0776, F0782 VERIFIED). Each remaining cue keeps its full strength, so the model match is **removing a subset of EC place inputs** (silencing them to background), not halving every rate.
  - **Primary:** 50% removed (owner's level).
  - **Optional:** 75%, the Nakazawa 4-to-1 ratio.
- **Probe (harness, day 5, world 1001, seeds 115 to 118; g66 against g1 paired):** at the memory's place P, event off, a fixed random half of P's place-tuned EC inputs (EC cells above background at P; rng [seed, 41, P], the same set in both arms) set to the 0.5 Hz background, the rest at their P rates.
  - **Twin probe:** the full cue.
  - **Same partial cue at every non-memory place:** a random half of each place's tuned inputs removed.
  - **Measured:** the memory core's rate, P's active non-core cells' rate (cells over 3 Hz at P under the full cue that are not core), CA1r(G).
- **Pass rule (proposed numbers, to be fixed when declared).** A g66 memory passes if all three hold:
  1. Under the partial cue the core fires at least 2 x its median over non-memory places (partial cue there too).
  2. Core retention (partial / full) is at least 0.6.
  3. Core retention exceeds the retention of P's active non-core cells in the same probe by at least 0.15. This is the within-arm control for feedforward loss: completion should hold the core up beyond the share its inputs keep.

  g1 is scored on conditions 1 and 2, on the same core cells. CA1r(G) under the partial cue is scored with the RR rule.
- **Optional arm, theta-modulated EC drive (cheap, probe-level only):** the same probes with EC rates multiplied by 1 + 0.8 cos(2 pi 8 Hz t), stepped in 12.5 ms pieces, mean unchanged. It tests the synchrony explanation from CP2 within the same jobs, by reporting the CP2-type B response (half A driven, place off) with theta-modulated EC background. No extra jobs.
- **Cost:** 8 jobs (g66, g1 x 4 seeds; 5 lived days; probes only on day 5), one round of 8 on neura-1. About 45 min per job measured (CP2 arm a 42 to 44 min), about 55 min with boot, about 0.23 EUR (cap 2 EUR). Clean-export preflight smokes first (PC, about 6 min).
- **My predictions (for the record if declared):**

| Prediction | P |
|---|---|
| g66 passes in at least 4 of 8 (the core is mostly feedforward, so retention should track its inputs) | 0.3 |
| g1 passes in at most 1 of 8 | 0.8 |
| Theta lifts the CP2-type B response to at least 1 spike per cell per read in any memory | 0.15 |
