# Item 64 wave 1 report: stopped by a tripwire after the first seed. On w1170 s117 the oracle recall state raises recall +0.19 but lowers strict to 0.82, and with the state on at wrong places danger G2 is 2.21. My tripwire code stopped on a condition I had not declared as a tripwire

Written 2026-11-19 09:1x PC clock. Declaration audits/2026-11-19_item64_declared.md (379b4b6); scorer a0/score64.py (16f1e95). Scores audits/scores/2026-11-19/score64_w1.json.

## Cost
- neura-1 (cpx62) launcher 07:58 to 09:01; job time 1.03 h x 0.2452 EUR/h = **0.25 EUR** (wave cap 0.60; item cap 1.00). Server deleted 09:01:04 (the base snapshot was refreshed by cloud.sh down, as for every neura-1 wave); Hetzner list checked empty.
- **TODAY (19 Nov): 0.25 EUR. CUMULATIVE: 18.03 + 0.25 = about 18.28 EUR.**

## What happened
- Pre-launch gate on the server passed; 5 jobs (G = 1.5) started together.
- The first finished job, w1170 s117 (day 5 done about 08:55), was checked by the tripwire (a0.trip47b rec): recruited 0.698, strict 0.82. trip47b stops on "recruited < 0.40 OR strict < 0.88"; it tripped on strict and killed the other four jobs at day 4. Their data is lost.
- **My error:** the declaration's tripwire was "recruited < 0.40 on the first finished job"; strict >= 0.88 was part of line R, not a stop rule. I reused the Item 47b/48 tripwire script without changing its strict condition. So the wave was stopped on a rule I had not declared as a stop rule. Nothing about the result was changed by this; only the four unfinished seeds are missing.

## Result on the one complete seed (w1170 s117, G = 1.5; ONE seed, no line closed)
| measure | L1 (saved) | recall state (oracle, G = 1.5) |
|---|---|---|
| recruited (cue f = 0.5, drive 0.75) | 0.504 | **0.698** (+0.194) |
| strict | 0.960 | **0.820** (below 0.88) |
| G2 (a) low state, bite / danger | 0.993 / 1.039 | 0.993 / 1.039 (identical, by construction; checked) |
| G2 (b) state ON at wrong places, no cue, bite / danger | n/a | **1.391 / 2.207** |
- Identity: all arrays equal the saved L1 run except the 48 cue-trial count arrays `c*_y` (keep.npz and percell.npz compared array by array). The recall state changed exactly what it should and nothing else.
- Reading (one seed): the oracle state buys a large recall gain (+0.19, far above the +0.05 line) but recruits false cells too (strict 0.96 -> 0.82), and if the state were on at a wrong place the danger core would leak about 2.1 x the guard's line. This is the upper bound of a real switch.
- A scorer bug (my filter of non-cue-trial arrays misread names such as `_keep.npz:c0_y`) was found on this run and fixed; the direct array-by-array comparison above is the check used.

## Lines
- R (gain >= 0.05 with strict >= 0.88 on >= 4 of 5 seeds): not scorable (1 of 5 seeds). On the one seed: gain yes, strict no, so that seed does not count toward R.
- G2 (a): 2 of 2 memory-seeds within 1.25 (equal to L1).
- G2 (b): reported only (no line): bite 1.391, danger 2.207.

## Predictions
Not scored (they are over 5 seeds). On the one seed, G2 (b) danger 2.207 is above 1.25 (prediction 2 was 0.15 that it stays within).

## Decision needed (owner / reviewer; I start nothing)
1. Rerun the four missing seeds (w1170 s119, w1170 s120, w1001 s127, w1001 s128) with the declared tripwire only (recruited < 0.40). One cpx62, 4 jobs, about 1.0 h x 0.2452 = about 0.25 to 0.30 EUR; the item total would be about 0.55 EUR, under the 1.00 cap. Or
2. Stop here: one seed already shows the shape (big recall gain, precision loss, large leak when the state is on at a wrong place).
Wave 2 (G = 2.0) is not started either way without a decision.
