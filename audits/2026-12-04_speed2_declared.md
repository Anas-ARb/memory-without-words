# Speed 2 (owner 4 Dec: "ok go with Option 2"): larger equivalence test of the fast noise (ziggurat). Declared before any number

Written 2026-12-04 PC clock. Follows audits/2026-12-04_speed1_report.md (S and E met, Q failed on s117: CA3i +9.3%, G2 danger 1.41). Question: is the s117 difference chance (one noise stream) or a real property of the fast noise?

## Brain-way lines
1. Region: none (simulator noise generator only).
2. Separate module: the existing switch `--noise zig`; default path unchanged.
3. If missing: the exact numpy normal stream, as in every result so far.
4. Not 100%: noise stays Gaussian per cell per step; recall measured, not forced.
5. Connections, not scripts: no connection, rule or parameter changes.

## Design (one cpx62, 8 jobs at once; same command as Item 67e, 5 lived days)
- New Z (fast noise) and N (`--noise-seed 1`, exact method, other stream) for seeds (1170, 120) and (1001, 127). With Speed 1's Z and N for (1170, 117), (1170, 119), (1001, 128), every arm then has the 5 Item 67e seeds; R = the saved Item 67e runs.
- Z2 (fast noise with `--noise-seed 2`, a second fast-noise stream) for (1170, 117), (1170, 119), (1001, 128), (1170, 120): the fast noise's own stream-to-stream spread, and a direct repeat of s117.

## Pre-launch gate (clean export, 1%)
Flag-off L1 bit-identical to 47b (world_dir only); 1% smokes for `--noise zig`, `--noise-seed 1`, `--noise zig --noise-seed 2`: no traceback.

## Lines (declared now; scorer a0/score_speed2.py, written before the data, on the server)
- **E5:** for recall, strict, G2 bite, G2 danger: D_Z = mean over the 5 seeds of |Z - R|, D_N likewise; pass if D_Z <= max(1.5 x D_N, floor) (floors 0.01, 0.01, 0.05, 0.05). E5 holds if all 4 pass.
- **Q5 (rates, lived day 5):** for CA3 and CA3i: mean over 5 seeds of |Z - R| / R <= max(1.5 x mean of |N - R| / R, 0.03). Q5 holds if both pass.
- **G5 (guard):** number of G2 values above 1.25 among Z (10 values) <= the number among N + 1.
- **R117 (the repeat, diagnostic):** Z2 s117 CA3i within 5% of R's 7.579. Reported, not a pass line.
- **Adoption rule:** if E5, Q5 and G5 all hold, the fast noise may be adopted by the owner for new waves as a new reference (never mixed with exact-noise comparisons; reports and the PDF say so). If any fails, the exact noise stays for reported results (option c, screening only, remains the owner's call).
- Limits: 5 seeds, 2 worlds; equivalence means "no larger than a change of noise stream" on these measures.

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | E5 holds | 0.65 |
| 2 | Q5 holds | 0.55 |
| 3 | G5 holds | 0.70 |
| 4 | R117: Z2 s117 CA3i within 5% of R | 0.60 |
| 5 | all of E5, Q5, G5 | 0.40 |

## Time and cost
Speed 1 on the same server type: N jobs 61 to 66 min, Z jobs 29 to 31 min, whole session 1.22 h. Speed 2: 8 jobs at once (2 N, 6 Z), so about 65 to 75 min of jobs + 10 min boot, venv and gate = 1.25 to 1.4 h x 0.2452 = 0.31 to 0.34 EUR. Cap **0.60 EUR**. Envelope (2.0, hard stop 1.80): 0.92 used + at most 0.60 = 1.52.
