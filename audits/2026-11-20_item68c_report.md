# Item 68c report (PC, 0 EUR): with few replays of the tested memory the cortex-like fill shrinks: k = 2 line NOT met (gain +0.098 to +0.148, line +0.15; 0 of 5). Item 68d NOT launched

Written 2026-11-20 10:17 PC clock. Declaration audits/2026-11-20_item68c_declared.md (dabdb46); scorer a0/score68c.py (committed before any number). Scores audits/scores/2026-11-20/score68c.json. 0 EUR. TODAY (20 Nov) 0.27, CUMULATIVE about 20.04 EUR (unchanged).

## Results (bite/danger cue trials; gain = filled - gated recall; strict on the filled set; G2 filled bite / danger)
| k (replays of the tested memory) | s117 | s119 | s128 | s127 | s120 |
|---|---|---|---|---|---|
| 1: gain / strict / added core | +0.095 / 0.886 / 0.61 | +0.105 / 0.898 / 0.68 | +0.150 / 0.859 / 0.75 | +0.156 / 0.878 / 0.70 | +0.127 / 0.910 / 0.75 |
| **2: gain / strict / added core** | **+0.098** / 0.899 / 0.69 | **+0.099** / 0.906 / 0.74 | **+0.146** / 0.866 / 0.80 | **+0.148** / 0.883 / 0.72 | **+0.123** / 0.918 / 0.82 |
| 4 | +0.126 / 0.918 / 0.89 | +0.123 / 0.909 / 0.80 | +0.161 / 0.868 / 0.83 | +0.178 / 0.891 / 0.79 | +0.157 / 0.926 / 0.91 |
| 8 | +0.166 / 0.923 / 0.93 | +0.153 / 0.916 / 0.87 | +0.177 / 0.871 / 0.86 | +0.194 / 0.894 / 0.82 | +0.180 / 0.928 / 0.92 |
| Item 68 (about 20) | +0.282 / 0.928 / 0.97 | +0.292 / 0.921 / 0.92 | +0.271 / 0.875 / 0.90 | +0.322 / 0.902 / 0.89 | +0.304 / 0.935 / 0.97 |
- G2 filled at k = 2: s117 1.016 / 1.168, s119 0.968 / 0.819, s128 0.670 / 1.041, s127 0.833 / 0.877, s120 0.862 / 1.088: 10 of 10 within 1.25 at every k.
- Neutral memories, filled strict at k = 2: 0.37 / 0.46 / 0.47 / 0.24 / 0.45 (k = 8: 0.42 to 0.57): the fill keeps adding many non-core cells to weak memories.

## Line at k = 2 (declared)
- gain >= +0.15 AND strict >= 0.88: **0 of 5: OUT** (closest s127 +0.148, s128 +0.146 with strict 0.866).
- added-core share >= 0.70: 4 of 5 (s117 0.694): IN. G2 filled 10 of 10: IN.
- **LINE: FAIL. Item 68d is not launched** (declared condition). No owner approval assumed; report to the reviewer.

## Reported only (declared): k = 2 without the place probes in training
- gain +0.057 / +0.104 / +0.102 / +0.031 / +0.060; strict 0.880 to 0.914; added-core share 0.60 to 0.95. **About half of the k = 2 fill comes from the 24 place probes**, which include probes at the memory's own place (another kind of replay of that memory). So with only 2 cued replays and no place replays, the cortex adds +0.03 to +0.10.

## Reading
- The fill grows with the number of replays of the memory: about +0.10 to +0.15 at 1 to 2, +0.15 to +0.19 at 8, +0.27 to +0.32 with about 20. Gains are always accurate on strong memories (strict 0.86 to 0.93) and never break the guard, but the size of the help depends on how often the memory is replayed, which a real brain sets by sleep and rest, not by a test design.
- Per the reviewer's rule: 68d not launched; a free redesign step may follow; Option 1 applies only if the reviewer rules the gap-filling idea failed entirely.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | k = 2 line met | 0.55 | 0 | 0.3025 |
| 2 | k = 1 gain >= +0.10 on >= 4 of 5 | 0.40 | 1 (4 of 5) | 0.36 |
| 3 | neutral strict < 0.80 on >= 3 of 5 at k = 2 | 0.70 | 1 (5 of 5) | 0.09 |
Mean: (0.3025 + 0.36 + 0.09) / 3 = 0.251.
