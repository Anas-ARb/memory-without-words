# Item 70E report (0 EUR, read only): no theta gives both lines on 8 of 9 seeds; the world-1001 misses come mostly from the gated recall itself, not from the filler

Written 2026-11-23 PC clock. Declaration audits/2026-11-23_item70e_declared.md (before any number). Scorer a0/score70e.py (light, same files as 70D). Scores audits/scores/2026-11-23/score70e.json. Nothing chosen or adopted.

## (1) Theta side by side (9 seeds; gain / strict)
| seed | theta 0.4 | theta 0.5 (declared) | theta 0.6 |
|---|---|---|---|
| w1170 s117 | +0.219 / 0.900 | +0.197 / 0.904 | **+0.112** / 0.916 |
| w1170 s119 | +0.233 / 0.912 | +0.228 / 0.916 | +0.197 / 0.926 |
| w1001 s128 | +0.218 / **0.853** | +0.218 / **0.858** | +0.190 / 0.868 |
| w1001 s127 | +0.281 / 0.876 | +0.268 / 0.880 | +0.216 / 0.907 |
| w1170 s120 | +0.235 / 0.923 | +0.222 / 0.926 | +0.138 / 0.932 |
| w1001 s119 | +0.241 / **0.842** | +0.231 / **0.857** | +0.217 / 0.861 |
| w1001 s125 | +0.264 / **0.823** | +0.256 / **0.838** | +0.216 / 0.863 |
| w1001 s126 | +0.265 / 0.877 | +0.264 / 0.882 | +0.220 / 0.898 |
| w1170 s116 | +0.260 / 0.911 | +0.231 / 0.913 | **+0.101** / 0.920 |
| **counts: strict >= 0.86 / gain >= +0.12 / both** | 6 / 9 / 6 | 6 / 9 / 6 | 9 / 7 / **7** |
- G2 18 of 18 at every theta (max 1.235, unchanged).
- Theta 0.6 clears strict on all 9 but drops gain under +0.12 on two world-1170 seeds (s117, s116). No theta gives both on >= 8 of 9. Not a tuning result: choosing a threshold would need untouched seeds (the owner's call).

## (2) Where the non-core cells come from (theta 0.5; per memory: strict gated / strict filled / non-core cells from the gated recall / added by the filler)
| seed | bite | danger |
|---|---|---|
| **w1001 s128 (miss)** | 0.882 / 0.850 / 35.1 / 8.8 | 0.884 / 0.867 / 43.3 / 7.3 |
| **w1001 s119 (miss)** | 0.887 / 0.842 / 31.3 / 12.9 | 0.888 / 0.872 / 36.8 / 6.0 |
| **w1001 s125 (miss)** | 0.869 / 0.832 / 28.0 / 11.0 | 0.883 / 0.843 / 42.3 / 16.2 |
| w1001 s127 | 0.903 / 0.848 / 19.5 / 15.0 | 0.926 / 0.911 / 19.0 / 5.8 |
| w1001 s126 | 0.943 / 0.922 / 13.2 / 6.2 | 0.871 / 0.841 / 37.3 / 11.8 |
| w1170 s117 | 0.935 / 0.935 / 13.0 / 0.7 | 0.916 / 0.873 / 28.7 / 15.2 |
| w1170 s119 | 0.949 / 0.946 / 11.7 / 1.5 | 0.903 / 0.886 / 25.5 / 8.0 |
| w1170 s120 | 0.950 / 0.949 / 11.0 / 0.9 | 0.918 / 0.902 / 21.8 / 6.0 |
| w1170 s116 | 0.953 / 0.956 / 8.5 / 0.1 | 0.892 / 0.870 / 27.4 / 10.2 |
- In the three misses, the gated recall already brings 28 to 43 non-core cells per trial and the filler adds 6 to 16: **most of the extra cells come from the circuit's own gated recall** (its strict is 0.87 to 0.89 before any fill, against 0.90 to 0.95 on world 1170). The filler then lowers strict by a further 0.02 to 0.05.
- In the misses **bite** loses more strict to the fill than danger (bite filled 0.83 to 0.85, danger 0.84 to 0.87). On world 1170 the fill barely touches bite (0.1 to 1.5 cells) and adds 6 to 15 to danger.
- Neutral memories (in the json): gated strict 0.40 to 0.79, the fill adds up to 60 non-core cells to sleep memories where it fills at all.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | theta 0.6: strict >= 0.86 on >= 8 of 9 | 0.45 | yes (9 of 9) | 0.3025 |
| 2 | theta 0.6: gain >= +0.12 on >= 8 of 9 | 0.60 | no (7 of 9) | 0.3600 |
| 3 | theta 0.4: strict >= 0.86 on <= 6 of 9 | 0.70 | yes (6) | 0.0900 |
| 4 | misses: more non-core cells from the filler than from the gated recall | 0.60 | no (recall 28 to 43, fill 6 to 16) | 0.3600 |
| 5 | misses: danger lower filled strict than bite | 0.55 | no (bite lower on all 3) | 0.3025 |
Mean: (0.3025 + 0.36 + 0.09 + 0.36 + 0.3025) / 5 = 1.415 / 5 = **0.283**.

## Reading
The precision limit on world 1001 is mostly upstream: the gated circuit recalls strong memories there with 28 to 43 wrong cells per cue before the filler acts. A higher threshold hides part of it at the cost of gain on world 1170. A precision fix would act on the recall (or on the filler's training on world-1001-like recalls), not only on the threshold; that design is the owner's.

## Cost
0 EUR. TODAY (23 Nov) 0.32, CUMULATIVE about 20.94 EUR. Item 71 Stage 2 running on the cloud.
