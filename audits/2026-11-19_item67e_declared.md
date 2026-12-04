# Item 67e (owner standing instruction 22:06 + reviewer; wave 3, cloud, item cap 1.00 EUR): the two-feature gate in the circuit, F1 ceiling from the circuit's own history. Declared before any code, check or run

Written 2026-11-19 22:08 PC clock.

## Brain-way lines (as Items 66, 67, 67d)
1. Region: parietal-like evenness (F4) plus CA1-like size mismatch (F1) read the CA3 recall; an acetylcholine-like state raises the recurrent gain.
2. Separate module: yes; CA3, learning and the guard unchanged.
3. When missing: recall with nothing signalling incompleteness.
4. Not 100%: expected.
5. No labels: both criteria come from the circuit's own recent readouts. An already large recall is not boosted, because inhibition scales with activity.

## Flag (fixed now)
- `--gate-f1 1.25` (the ceiling multiplier; only this value is used), on top of `--rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10` (wave 2, unchanged). Off by default; with it off the code path is exactly wave 2's, so off = bit-identical to wave 2 and, with `--rgate` also off, to L1. File tag `_f1c1.25`.

## Rule (cue recalls; exact)
- F1 (stage 1) = |R| / |A|, R = the cued cells plus every CA3 cell whose stage-1 count exceeds its low-state no-cue baseline at that drive (the same R the F4 readout uses), A = the cue.
- History: each cue recall appends its stage-1 F4 and F1 (every recall, fired or not; never boosted readouts).
- Warm-up: no gate while fewer than 10 recalls are in the history.
- Engage iff F4 >= numpy quantile (linear) at 0.40 of the last 40 F4 history values AND F1 < c, with c = 1.25 x the median of the last 40 F1 history values (the same 40 recalls).

## Wrong places (the guard case): an ambiguity, settled here before any number
- With no cue, A is empty and F1 = |R| / |A| is not defined. Declared: at wrong places the F1 term does not block (the monitor has no cue to compare the recalled set with), so the decision there is the F4 criterion alone, against the frozen history, exactly as wave 2. This is the stricter test for the guard (the ceiling cannot make firing rarer at wrong places). Consequence stated now: the wrong-place probes and G2 (a) are expected to equal wave 2's exactly. The reviewer may rule otherwise; reported, not redefined.

## Pre-launch offline check (free, PC, before the server starts)
- Replay the own-history ceiling on the saved stage-1 readouts of s117, s119, s128, s127 (Item 64b G = 1.25 pairs as the boosted outcome; method and checks as Item 67d), side by side with the 67d cross-seed ceiling: per seed fire decisions that differ, firing rate, false-alarm rate (post-warm-up; median stage-1 recall of the 4 seeds' post-warm-up trials, as 67d), post-warm-up gain and strict.
- **STOP (no launch, no rule change, report to the reviewer) if s128's false-alarm rate is above 0.45 OR s117's post-warm-up gain is below +0.03.**

## Identity gate
- PC 1% job (w1001 s119) with `--gate-f1 1.25` added: runs clean. Full size: on every seed all arrays except the cue-trial counts equal L1; the ordinary G2 equals L1's; the wrong-place block equals wave 2's (as declared above).

## Runs and cost
- One cpx62, 5 jobs: w1170 s117, s119, s120; w1001 s128, s127; same L1 references. About 1.13 h x 0.2452 = about 0.28 EUR; wave cap 0.40 EUR; Item 67 total then about 0.84 EUR (cap 1.00). Tripwire: stop only on recruited < 0.40. Server deleted straight after; Hetzner list checked.

## Acceptance (unchanged from Item 67)
- (a) G2 with the monitor driving the state at wrong places, no cue: 10 of 10 memory-seeds within 1.25.
- (b) over the 48 cue trials recall >= L1 + 0.05 AND strict >= 0.88 on >= 4 of 5 seeds.
- (c) firing rates at cue recalls and wrong places; false-alarm rate per seed (Item 67 definition: stage-1 recall above the median of all 240 trials); the SUPPLEMENTARY post-warm-up line (gain >= +0.05 and strict >= 0.88 on >= 4 of 5), labelled supplementary.

## Predictions (reviewer's)
| # | Prediction | P | Scored as |
|---|---|---|---|
| 1 | (a) 10 of 10 | 0.75 | as (a) |
| 2 | (b) on >= 4 of 5 seeds | 0.50 | as (b) |
| 3 | s128 strict >= 0.88 | 0.65 | 48-trial strict, as (b) |
| 4 | s117 gain >= +0.05 over 48 trials | 0.30 | as (b) |
| 5 | false-alarm rate <= 0.30 on every seed | 0.50 | Item 67 definition, 48 trials |

## Reading rule (reviewer)
- (a) and (b) pass -> the two-feature gate is the working design; the reviewer writes the adoption note (adoption is the owner's).
- (a) passes, (b) fails -> the single-signal pct 0.60 gate stays version 1; per-seed report; no wave 4 without the owner.
- (a) fails -> pct 0.60 single-signal stays the reference; report where the guard breaks.
