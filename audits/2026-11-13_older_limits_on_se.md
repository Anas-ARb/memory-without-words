# Older CA3 limits rescored on the 47c se arm (reviewer 47d item (4), 0 EUR)

**Status of the arm: se, G2 FAIL (12 of 18), NOT adopted.** These numbers show whether weak within-memory wiring was behind the older limits. They are not a pass for the model.
Data:
- se: 47b se_L1_119/125/126 and 47c se_L1_127/128, se_L1w_116/117/119/120;
- reference: the 45c ref L1 and L1w on the same 9 seeds.

Scorers are the declared ones (line 7: a0/add_split2.py; line 9: a0/score47c.py). Written 2026-11-13 (PC clock).

| Line | Rule | Reference (9 seeds) | se arm (9 seeds) | Paired diff | se result |
|---|---|---|---|---|---|
| CA3 7 (add) | rec_later >= 0.5 AND abs(gap) <= 0.10 | later 0.460 +- 0.021, gap 0.139 +- 0.023 (reproduces the combined check to the digit) | later **0.599** +- 0.021, gap **0.118** +- 0.010 | later +0.138 +- 0.015; gap -0.021 +- 0.018 | later IN, gap OUT (0.118 > 0.10): **FAIL, close** |
| CA3 9 (world 1170) | recruited >= 0.5 AND strict >= 0.90 | recruited 0.483, strict 0.951 | recruited **0.602** +- 0.031, strict **0.937** | +0.119 +- 0.030 | **PASS** (IN) |
| CA3 8 (update on recall) | needs recall-time plasticity arms (Item 33b dose arms) | closed as a trade-off | not scorable from these files | | **not cheap: not scored** |

- **Line 7 by world:**
  - w1001 se: later 0.639, gap 0.126;
  - w1170 se: later 0.548, gap 0.108.
- **Reading:**
  - Weak wiring was behind most of line 7's "later" shortfall: memories added later are recalled at 0.60 instead of 0.46, now above 0.5.
  - It was also behind line 9: world 1170 moves from 0.483 to 0.602.
  - The first-vs-later gap shrinks only a little (-0.021 +- 0.018, inside noise). Later memories still lag the first ones by about 0.12, so the gap has another cause.
- **Scores:** commands and per-seed values in AGENT_LOG 13 Nov. Raw output: add_split2 stdout, copied in that log entry.
