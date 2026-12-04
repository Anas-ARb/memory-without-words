# Item 67b (reviewer 19 Nov ~20:00, wave 2 of Item 67): gate-pct 0.60, one declared change. Declared before launch

Written 2026-11-19 19:41 PC clock.

## The one change
- `--gate-pct 0.60` (was 0.30). **Chosen AFTER seeing wave 1**, stated openly: wave 1 fired on 11 to 37% of cue recalls after warm-up and gained +0.007 to +0.046; pct 0.60 aims at engaging on about 60% of recalls, so the expected mean gain is about 0.6 x 0.13 = about 0.08 before warm-up (38 of 48 recalls can be gated: about 0.08 x 38/48 = about 0.06 over all 48). A second point on the same dial; both waves reported; no third value.
- Gate rule as declared for Item 67: fire if F4 >= the 40th percentile (numpy quantile, linear, 1 - 0.60) of the last 40 stage-1 readouts.

## Not changed
- Code (cue30 --rgate, d47 flags, commit 48d36eb code; only the job script's flag value and output folder differ), G 1.25, window 40, warm-up 10, the same 5 seeds (w1170 s117, s119, s120; w1001 s128, s127), the same saved L1 references, the scorer a0/score67.py, the guard, every pass line, the tripwire (stop only on recruited < 0.40).

## Acceptance (unchanged)
- (a) G2 with the monitor driving the state at wrong places: 10 of 10 memory-seeds within 1.25 = pass; more than 1 miss = fail; 9 of 10 reported separately as the fallback.
- (b) over 48 cue trials recall >= L1 + 0.05 AND strict >= 0.88 on >= 4 of 5 seeds.
- (c) firing rates at cue recalls and wrong places; false-alarm rate per seed (as Item 67).

## Predictions (reviewer's)
| # | Prediction | P |
|---|---|---|
| 1 | (a) all 10 of 10 | 0.50 |
| 2 | (b) on >= 4 of 5 seeds | 0.35 |
| 3 | strict >= 0.88 on all 5 seeds | 0.85 |
| 4 | false-alarm rate above 0.15 on some seed | 0.50 |
| 5 | wrong-place firing above 0.30 on some seed | 0.70 |

## Reading rule (reviewer)
- (a) and (b) pass -> working design, owner decides adoption.
- (a) passes, (b) fails -> engagement rate is not the only limit; reviewer + Opus helper decide.
- (a) fails -> the guard breaks when the gate fires more; pct 0.30 stays the safe setting; report where.

## Cost
- One cpx62 wave, 5 jobs, about 1.15 h x 0.2452 = about 0.28 EUR; wave cap 0.40 EUR; Item 67 total then about 0.56 EUR (cap 1.00). Server deleted after; Hetzner list checked.
