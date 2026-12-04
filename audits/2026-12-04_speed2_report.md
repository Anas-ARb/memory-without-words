# Speed 2 report: over 5 seeds the fast noise passes every declared line (E5, Q5, G5) and the s117 repeat lands within 1.2% of the reference. Runs stay 2.15x faster. Adoption is now allowed by the declared rule; the decision is the owner's

Written 2026-12-04 PC clock. Declaration audits/2026-12-04_speed2_declared.md (commit 33257b8, before any number). Scripts a0/speed2_cloud.sh, cloud/launchers/run_speed2.sh; scorer a0/score_speed2.py (written before the data). Scores audits/scores/2026-12-04/score_speed2.json. Scored on the server. Earlier: audits/2026-12-04_speed1_report.md.

## Run
One cpx62, 8 jobs at once. Begin 20:56:44, "DONE: Speed 2 finished (8 jobs, scored)", server gone 22:04:39. Pre-launch gate passed (flag-off 1% bit-identical to 47b; zig, noise-seed 1 and zig + noise-seed 2 smokes clean). 0 tracebacks.

## E5 (5 seeds; D = mean |arm - R|; limit max(1.5 x D_N, floor))
| metric | D_Z | D_N | limit | pass |
|---|---|---|---|---|
| recall | 0.0104 | 0.0221 | 0.0331 | yes |
| strict | 0.0083 | 0.0074 | 0.0110 | yes |
| G2 bite | 0.103 | 0.114 | 0.171 | yes |
| G2 danger | 0.127 | 0.118 | 0.177 | yes |
**E5 MET.**

## Q5 (lived day 5 rates; mean |arm - R| / R)
| rate | Z | N | limit | pass |
|---|---|---|---|---|
| CA3 | 0.9% | 2.7% | 4.0% | yes |
| CA3i | 3.4% | 3.2% | 4.7% | yes |
**Q5 MET.**

## G5 (G2 values above 1.25, of 10 per arm)
Z 1 (the Speed 1 s117 danger value, 1.41), N 0, R 0. Line Z <= N + 1: **G5 MET.**

## R117, the repeat (diagnostic)
A second fast-noise stream on s117 (Z2) gives CA3i 7.491 against R's 7.579: -1.2%, **within 5%**. The +9.3% in Speed 1 was that one stream, not the fast noise as such. For scale: between the two fast-noise streams CA3i differs by -7.2%, -1.8%, +1.7%, +5.2% on s117, s119, s128, s120, so single-stream rate differences of several percent are normal for any noise.

## Speed (whole job, Z vs N on the same server)
Ratios 0.470, 0.472, 0.467 (Speed 1) and 0.459, 0.454 (this run): mean (0.4698 + 0.4721 + 0.4666 + 0.4586 + 0.4540) / 5 = 2.3211 / 5 = **0.464, i.e. 2.15x faster**.

## Verdict (declared rule, applied as written)
E5, Q5 and G5 hold: **the fast noise may be adopted for new waves; the owner decides.** If adopted: every later comparison is made against runs that use the same noise (a new reference), never mixed with exact-noise runs, and reports and the PDF say which noise was used. Existing results stay as they are (exact noise).
Limits: 5 seeds, 2 worlds; equivalence means "no larger than a change of noise stream" on these measures, not identity.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | E5 holds | 0.65 | 1 | 0.1225 |
| 2 | Q5 holds | 0.55 | 1 | 0.2025 |
| 3 | G5 holds | 0.70 | 1 | 0.0900 |
| 4 | R117 within 5% | 0.60 | 1 | 0.1600 |
| 5 | all of E5, Q5, G5 | 0.40 | 1 | 0.3600 |
Mean (0.1225 + 0.2025 + 0.09 + 0.16 + 0.36) / 5 = 0.935 / 5 = **0.187**.

## Cost
- Begin 20:56:44 to server gone 22:04:39 = 1 h 7 min 55 s = 1.132 h x 0.2452 EUR/h = **0.28 EUR** (launcher line 1.12 h, 0.27). Declared 0.31 to 0.34: slightly below (OUT, cheaper). Hetzner list checked empty.
- **TODAY (4 Dec): 0.92 + 0.28 = 1.20 EUR. CUMULATIVE (since 4 Dec): 1.20 EUR.** Envelope 2.0 / hard stop 1.80: 0.60 left before the hard stop.

## Addendum: reviewer conditions (reviewer 4 Dec 22:29, relayed by the owner: "adopt, with conditions and go ahead")
1. **Guard values of the second fast-noise stream on s117:** Z2 s117 G2 bite 0.870, danger 1.115, both within 1.25. All Z2 guard values (s117, s119, s128, s120) are within 1.25: 8 of 8 (largest 1.148, s120 danger). The 1.41 crossing was the single Speed 1 stream. **Condition met; adoption stands.**
2. **No mixing:** every later comparison (including any day-10 reference) uses the same noise as its test arm; reports and the PDF state the noise. Existing results stay exact-noise results.
3. **Final confirmation on exact noise:** any claim that a target bar is met must be confirmed once more on the exact noise before it is reported as met.
