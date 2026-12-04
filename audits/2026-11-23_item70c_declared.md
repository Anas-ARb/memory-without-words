# Item 70C (reviewer 23 Nov 08:15, APPROVED; PC, 0 EUR, offline, reading only): robustness, ordinary memories under a count rule, threshold sensitivity. Declared before any number

Written 2026-11-23 PC clock. Scorer a0/score70c.py written before any output. Nothing adopted.

## Brain-way lines
1. Region: CA3/CA1 recall feeding the cortex-like gap filler. 2. Separate module: the filler layer; the circuit unchanged. 3. If missing: strong memories stay at gated recall (0.44 to 0.61). 4. Not 100%: under the count rule ordinary memories stay gappy, strong ones are filled (the owner's design rule). 5. No script: the rule uses the memory's lived reactivation count, not its label.

## (1) Robustness: stated before any number
- Saved full-scale runs with the recall files the filler needs (keep_replay: neutral trials and place probes) exist for the 5 Item 68 A seeds only (results/i68a_cloud). results/i69b_cloud and i69r_cloud hold bit-identical reruns of s117 and s119 (identity checked in Item 69b); the smoke folders are 1% scale. Other saved runs (other arms or designs) lack the replay files and are a different circuit.
- So "every other saved seed" = none. The robustness line is evaluated on the same 5 seeds (it repeats Item 70B and is NOT new evidence); new seeds need new runs (a PC run per seed is free but about 1.5 to 2 h and about 3 GB; or a cloud wave with a cap): the reviewer's or owner's call, not started.

## (2) Ordinary memories: count rule vs no rule (report both, adopt neither)
- Count = Item 70B's (re-exposures + place-cued gated recalls, days 1 to 5). Rule: an ordinary (neutral) memory is filled only if its count >= 3; otherwise it stays as the gated recall. Strong memories and G2 unchanged.
- Reported per seed: neutral gated recall, neutral filled recall, neutral filled strict, with and without the rule.

## (3) Threshold sensitivity (read only, once): theta 0.4 / 0.5 / 0.6, the Item 70B setup, gain, strict, neutral strict, G2. Not a tuning result.

## Lines (reviewer's proposal)
- Robustness pass: gain >= +0.12 on >= 80% of seeds AND strict >= 0.86 on >= 80% (here 5 seeds, same as 70B).
- Stop: strict < 0.86 on > 40% of seeds -> the filler needs a precision fix before any in-circuit use.

## Predictions (mine)
| # | Prediction | P |
|---|---|---|
| 1 | robustness pass on the 5 seeds (it repeats 70B: gain 5 of 5, strict 4 of 5) | 0.95 |
| 2 | with the rule, neutral strict (mean over the seed's neutral memories) >= 0.80 on >= 4 of 5 seeds | 0.55 |
| 3 | the rule lowers mean neutral recall by more than 0.05 on >= 4 of 5 seeds | 0.65 |
| 4 | theta 0.6: strict >= 0.86 on 5 of 5 | 0.60 |
| 5 | theta 0.6: gain >= +0.12 on >= 4 of 5 | 0.55 |
| 6 | theta 0.4: strict >= 0.86 on <= 3 of 5 | 0.55 |

Cost 0 EUR (seconds). TODAY 0, CUMULATIVE about 20.62 EUR.
