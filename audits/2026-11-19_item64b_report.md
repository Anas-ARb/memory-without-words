# Item 64b report (with the Item 66b smaller-G amendment): a smaller recall-state gain keeps accuracy: LINE S PASSES at G = 1.25 (3 of 4) and G = 1.15 (4 of 4); the monitor-gated state at G = 1.25 passes GATE-48 3 of 4

Written 2026-11-19 11:33 PC clock. Declaration audits/2026-11-19_item64b_declared.md (689a069, plus the brain-way addendum); scorers a0/score64b.py, a0/gate66b_amend.py (committed before their numbers). Scores audits/scores/2026-11-19/score64b.json, gate66b_amend.json.
**The recall state is an oracle (switched by the harness in the cue window): an upper bound on what a real switch can do.**

## Cost
- neura-1 (cpx62), 8 jobs in one round, launcher 10:20 to 11:30; job time 1.17 h x 0.2452 EUR/h = **0.29 EUR**. Server deleted 11:30:30; Hetzner list checked empty.
- **Item 64 total 0.25 + 0.26 + 0.29 = 0.80 EUR (cap 1.00). TODAY (19 Nov): 0.80 EUR. CUMULATIVE: 18.03 + 0.80 = about 18.83 EUR.**

## Results (4 seeds; recall gain over the saved L1 run; strict as k44)
| G | seed | recall gain | strict | G2 (b) state ON at wrong places, bite / danger |
|---|---|---|---|---|
| 1.5 (Item 64) | w1170 s117 / s119 / w1001 s128 / s127 | +0.194 / +0.218 / +0.214 / +0.223 | 0.820 / 0.834 / 0.813 / 0.811 | 1.39 / 2.21; 1.76 / 1.62; 1.11 / 1.35; 1.57 / 1.65 |
| 1.25 | same order | +0.129 / +0.133 / +0.128 / +0.155 | 0.917 / 0.901 / **0.876** / 0.883 | 1.25 / 1.48; 1.18 / 1.22; 0.76 / 1.07; 1.35 / 1.39 |
| 1.15 | same order | +0.091 / +0.093 / +0.084 / +0.127 | 0.934 / 0.927 / 0.897 / 0.905 | 1.04 / 1.55; 0.99 / 0.87; 0.76 / 1.12; 1.06 / 1.14 |
- Identity at both G: all arrays equal the saved L1 run except the cue-trial counts; G2 (a) (low state) equals L1 on every memory-seed.
- The curve is smooth: lowering G trades recall gain for accuracy: G 1.5 -> 1.25 -> 1.15 gives mean gain +0.21 -> +0.14 -> +0.10 and mean strict 0.82 -> 0.89 -> 0.92. G2 (b) (the risk if the state were on at a wrong place) falls with G: danger 1.35 to 2.21 -> 1.07 to 1.48 -> 0.87 to 1.55; still above 1.25 on 2 of 4 (G 1.25) and 2 of 4 (G 1.15) seeds.

## Lines (declared)
- **LINE S (recall >= L1 + 0.05 and strict >= 0.88 on >= 3 of 4): G = 1.25: 3 of 4 (s128 strict 0.876): PASS. G = 1.15: 4 of 4: PASS.**
- G2 (b): reported only (no line).

## w1170 s120 replication: NOT run (cap)
- The declaration expected about 0.05 EUR for one extra job, but a cloud job costs the whole server's time: one job alone is about 1.2 h of a cpx62 = about 0.29 EUR, which would take Item 64 to about 1.09 EUR, over the owner's 1.00 cap. The PC is not for runs in this item (owner). Owner / reviewer decide whether to raise the cap by about 0.30 for s120 (both G values fit in the same server hour).

## Item 66b amendment: GATE-48 with the smaller-G recall state (Item 66's feature and thresholds unchanged; 4 seeds; line >= 3 of 4)
| G | seed | L1 recall (48 trials) | gated recall | gated strict | fired | false-alarm rate | passes |
|---|---|---|---|---|---|---|---|
| 1.25 | w1170 s117 | 0.395 | 0.450 | 0.928 | 21 of 48 | 0.000 | yes |
| 1.25 | w1170 s119 | 0.427 | 0.499 | 0.925 | 24 of 48 | 0.042 | yes |
| 1.25 | w1001 s128 | 0.551 | 0.571 | 0.919 | 7 of 48 | 0.000 | no (gain +0.020) |
| 1.25 | w1001 s127 | 0.419 | 0.496 | 0.907 | 24 of 48 | 0.095 | yes |
| 1.15 | w1170 s117 | 0.395 | 0.428 | 0.931 | 21 of 48 | 0.000 | no (gain +0.033) |
| 1.15 | w1170 s119 | 0.427 | 0.474 | 0.928 | 24 of 48 | 0.042 | no (+0.047) |
| 1.15 | w1001 s128 | 0.551 | 0.564 | 0.920 | 7 of 48 | 0.000 | no (+0.013) |
| 1.15 | w1001 s127 | 0.419 | 0.468 | 0.913 | 24 of 48 | 0.095 | no (+0.049) |
- **Gate + G = 1.25: 3 of 4: PASS. Gate + G = 1.15: 0 of 4: FAIL** (accurate, but a weak state on part of the trials gains under +0.05).
- All 48 trials paired at both G (0 dropped). s128 again limits: its low-state recall is high and the monitor rarely fires.

## Reading
- A smaller recall-state gain keeps accuracy above 0.88 while still giving +0.13 (G 1.25) or +0.10 (G 1.15) recall on these seeds, with the oracle state.
- With the monitor deciding when the state engages, G = 1.25 keeps strict 0.91 to 0.93 and gains +0.05 to +0.08 over all 48 trials on 3 of 4 seeds.
- The risk if the state engaged at a wrong place (G2 b) is lower at small G but still above 1.25 on half the seeds; the in-circuit build's guard check (state driven by the monitor, not forced ON) is the test that matters (owner decision 10:55).

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | some G passes LINE S | 0.30 | 1 | 0.49 |
| 2 | mean gain at G 1.25 >= half the G 1.5 gain | 0.55 | 1 (+0.136 vs +0.212) | 0.2025 |
| 3 | strict at G 1.25 >= 0.88 on >= 3 of 4 | 0.35 | 1 | 0.4225 |
Mean: (0.49 + 0.2025 + 0.4225) / 3 = 0.372.
