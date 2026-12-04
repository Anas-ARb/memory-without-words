# Item 66b (reviewer APPROVED 19 Nov ~11:50; offline, saved logs, 0 EUR, PC light; SUPPLEMENTARY: the official Item 66 GATE result, 3 of 5, is not altered). Declared before any number

Written 2026-11-19 10:50 PC clock.

## Brain-way lines (owner rule)
As Item 66: a separate monitor module reads the recall (CA1-like size mismatch; parietal-like evidence / evenness); when missing there is no sense of incompleteness (confabulation); graded and sometimes wrong; no scripted rule. New line: the gate is a read-out of recall quality that decides whether the recall state engages; it never reads the true memory.

## GATE-48 (nothing re-chosen)
- Same 5 seeds, same pairing (all 48 trials paired in Item 66), same features, same folds.
- Per held-out seed, the feature, its sign and the threshold theta are taken unchanged from Item 66 (audits/scores/2026-11-19/monitor66.json, GATE per_seed): F4 support_cv (sign -1) on every fold, theta as fitted there on the other four seeds.
- Per trial: gated result = the paired recall-state result if the signed feature < theta ("incomplete"), else the low-state result.
- Per seed: combined recall and strict over all 48 trials (mean over each memory's 24 trials, then over the two memories, as k44's group()); L1 = the low-state values over the same 48 trials. Also the same numbers restricted to the f = 0.5, drive 0.75 trials (4 per seed), next to the Item 66 values.
- Firing rate = fired / 48. False-alarm rate = fires on trials whose low-state recall is above the median low-state recall of all 240 trials, divided by the number of such trials in that seed.
- **Line GATE-48: combined recall >= L1 + 0.05 AND combined strict >= 0.88 on >= 4 of 5 seeds.** A seed with a high L1 recall (s128) is reported, not excluded.

## Second row (smaller G, Item 64b)
- Not available now (Item 64b still running on the cloud). It is added later as a one-line amendment: the same GATE-48 using the paired trials of the G = 1.25 and G = 1.15 runs, 4 seeds, line >= 3 of 4.

## Reading rule (reviewer, declared)
- GATE-48 passes -> a monitor-gated recall state is the working design; next is building it inside the circuit, with a guard check where the state is driven by the monitor (reviewer + owner; model change).
- GATE-48 fails -> report per seed what blocks it; the reviewer uses the Opus helper.

## Predictions (reviewer's)
| # | Prediction | P |
|---|---|---|
| 1 | GATE-48 passes | 0.50 |
| 2 | no seed has a false-alarm rate above 0.15 | 0.65 |
