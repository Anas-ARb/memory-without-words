# Item 33b report: an intermediate recall dose (B, 30 cells) on L1; line 8 closed as a documented trade-off

2026-11-10 18:00. Wave i33b on neura-1, commit 9edbfa9. STATUS DONE, 0 tracebacks. Declared in audits/2026-11-10_item33_declared.md (33b section). Scores: audits/scores/2026-11-10/score33b.json (scratchpad score33b.py).

## Checks
- **Code identity (mode B added):** 1% save plus resume under P and under C, old commit b0b51ee against new 9edbfa9: bit-identical on both. **PASS.**
- **Saves reproduce Item 32's:** all 9 day-5 save runs have keep.json and keep.npz equal to Item 32's, 9 of 9. **PASS**, so Item 32's control C is reused, as the review asked.
- **Resume rule:** save and resume ran on one commit (STATE_COMMIT 9edbfa9). States were deleted after the clean finish.

## Line 8 dose-response on L1 (18 cued memory-seed pairs, 9 seeds, both worlds; control C from Item 32)

| Dose | Plateau cells | Raises per job | Gain over C (mean, SE) | Measurable (>= 0.03 and > 2 SE) | Strict after | Other memory | G2 cued IN |
|---|---|---|---|---|---|---|---|
| P (Item 32) | 10.4 | 32 | +0.002 (0.002) | no | 0.933 | -0.004 | 17 of 18 |
| **B (this wave)** | **30.0** | **79** | **+0.005 (0.003)** | **no** | 0.934 | -0.004 | **16 of 18** (w1001 s125 danger 1.55, w1170 s120 danger 1.35) |
| A (Item 32) | 69.2 | 214 | +0.018 (0.006) | no (3 SE, under 0.03) | 0.934 | -0.006 | 16 of 18 |
| C (Item 32) | 0 | 0 | | | 0.933 | -0.004 | 17 of 18 |

**B FAILS line 8:** no measurable update, and G2 is 16 of 18.

## Reading
- **The update grows with the dose, but slowly:** +0.002 (10 cells), +0.005 (30 cells), +0.018 (69 cells, every recruited cell). Even the full dose stays under the 0.03 line.
- **G2 is not dose-ordered:**
  - w1001 s125 danger is OUT under every dose and under C.
  - B adds w1170 s120 danger (1.35); A adds w1170 s117 danger (1.50).
  - The recall window's own activity drives much of it, as the control shows.
- **Strict and the other memory are untouched at every dose** (0.933 to 0.934; -0.004 to -0.006). So the label-free gate keeps the update inside the cued memory; the update is simply small.

## Decision (per the review)
- **Line 8 is CLOSED as a documented trade-off; no more doses.**
- On L1, update on recall stays under 0.03 even at the full dose: +0.018 with every recruited cell plateaued. Every dose leaves G2 OUT on 1 to 2 of 18 memory-seeds, and one of those is OUT under the no-plateau control too.
- audits/ca3_stage_status.md line 8 is updated.

## Brier (33b)

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| Code identity holds | 0.95 | 1 | 0.003 |
| The saves reproduce Item 32's | 0.90 | 1 | 0.010 |
| B shows a measurable update | 0.15 | 0 | 0.023 |
| B keeps G2 IN on all 18 | 0.45 | 0 | 0.203 |
| B keeps strict >= 0.90 | 0.85 | 1 | 0.023 |
| Line 8 passes with B | 0.10 | 0 | 0.010 |

Mean 0.045.

## Cost
In the WAVE END line in AGENT_LOG. The slow estimate was 0.69 EUR.
