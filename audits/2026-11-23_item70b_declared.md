# Item 70B (reviewer 23 Nov 08:12, APPROVED; PC, 0 EUR, offline): the filler with re-exposures counted as reactivations. Declared before any number

Written 2026-11-23 PC clock. Scorer a0/score70b.py written before any output. A separate reading; Item 70A's declared lines stay as they were (stop met, pass not met).

## Brain-way lines
1. Region: CA3/CA1 recall feeding the cortex-like gap filler. 2. Separate module: the filler layer; the circuit is unchanged. 3. If missing: no replay supply (Items 68e, 69 to 69d, 70A). 4. Not 100%: only memories that life re-presents get reactivated; ordinary memories get little. 5. No script: the count comes from the character's lived visits.

## Count (fixed now)
- Reactivations of memory m = re-exposures (later visits, days 1 to 5, to m's place on which m's event happens again) + place-cued gated recalls (Item 70A's definition). The forming visit itself is encoding and is not counted. Re-exposures count without a probe check (the event itself re-presents the memory).
- Every cue-tested memory (strong and neutral) contributes its first k(m) cue-trial recall sets, k(m) = its count (capped by its available trials); no place probes; method otherwise exactly Item 70A (a0/score70a.py).
- By Item 70A's table the tested strong memories get 3 to 4 (seen before this declaration); neutral counts are not yet seen.

## Lines (reviewer's proposal)
- **Pass:** gain >= +0.12 on >= 4 of 5 seeds AND strict >= 0.86 on >= 4 of 5 AND G2 filled within 1.25 on 10 of 10 (read: the gain line uses the same 4-of-5 count as strict).
- **Stop:** gain < +0.06 on >= 3 of 5 seeds -> the lived count is the limit; report.
- Shown beside it (reports, not rerun): k = 4 with place probes +0.12 to +0.18 (Item 68c), without +0.20 to +0.24 (Item 68e; there other memories were trained on all their trials, here only on their own counts). Absolute: gated 0.44 to 0.61 (Item 70A), L1 reference 0.395 (w1170 s117, audits/2026-11-19_item64b_report.md). Ordinary memories reported separately.

## Predictions (mine)
| # | Prediction | P |
|---|---|---|
| 1 | pass line met | 0.40 |
| 2 | stop line met | 0.25 |
| 3 | strict >= 0.86 on >= 4 of 5 | 0.80 |
| 4 | G2 10 of 10 | 0.80 |
| 5 | neutral filled strict below 0.80 on every seed | 0.80 |

Cost 0 EUR (seconds). TODAY 0, CUMULATIVE about 20.62 EUR.
