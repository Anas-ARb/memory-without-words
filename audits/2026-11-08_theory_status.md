# Item 12 (b): CA3 theory status, one brain that forms, adds to, recalls and updates a memory (2026-11-08)

Writing only, nothing run. **[ORACLE]** marks every result that depends on the memory-level gate, which is our model of a top-down context signal (Onasch 2026, MODEL-ASSUMPTION).

## Summary

- **Recall from a partial cue, the true limit, works, but only with the oracle gate.** Arm g66d50 passes strict and adjusted on both seed groups. Without the gate, strict precision is 0.333 at cap 12, x 0.75. **[ORACLE]**
- **Forming a memory works.** The cores are in the declared band and are the same with or without the gate. They come from scheduled plateaus, which is a harness assumption.
- **Adding to a memory and updating it on recall have never been tested as declared lines.** Repeat visits happen in every run, but no line asks whether the added part is recalled. Every recall probe so far restores the circuit afterwards, so recall never changes the memory.
- **How accurate the top-down signal must be (Item 10):** it must block at least 90% of wrong-memory raises for adjusted, and about 97% or more for strict. The best local rule so far reached 15% of the oracle's gain.
- **Proposed "CA3 stage 100%": 10 declared lines. Done now: 6 of 10 = 60%,** all measured on the oracle arm. Counting only lines that pass without the oracle: 3 of 10 = 30%.

## The four parts

### (1) Forms a memory

- **Shown:**
  - In every run (5 lived days, world 1001), plateaus at an event in a place tag cells into a memory-place core.
  - The reference arm stores 31 cores per seed.
  - danger@1 is 259 cells (3.2%), inside the declared 3 to 5% band (D50, `audits/2026-11-07_d50_result.md`).
  - The cores are identical across gate-leak eps (Item 10). So formation does not depend on the gate.
- **Assumption:** which cells plateau is set by the D36a schedule (the harness draws plateau cells and times). Formation is therefore scheduled, not emergent.
- **Not tested:** cores formed by an unscheduled trigger.

### (2) Adds to a memory

- **Shown (indirectly):**
  - In world 1001, bite and danger repeat every day on days 1 to 4. Repeat visits tag more cells and raise their inputs.
  - Item 2 Part A measured this: at N = 48 h, 63 to 66% of own repeat raises on day 2 would be blocked by a label-free anti-tag. So repeat raises are a large share.
  - The day-5 recall is scored on the whole accumulated core.
- **Not tested:** whether cells added on a later visit are recalled as well as those of the first visit. Also untested: whether an addition leaves the old part intact.
- **Shortest test (log-only, 0 EUR, minutes):**
  - Use the existing D50 keep and percell files.
  - Split each test memory's core by the visit that first tagged each cell.
  - Score recruited per split from the per-cell cue30 counts.
  - Declared line: later-visit cells recruited >= 0.5, and within 0.1 of first-visit cells. **[ORACLE]** for the arm.

### (3) Recalls from a partial cue (the true limit)

- **Shown:** g66d50, 50% cue, x 0.75, exact stream, mean of seeds 115 to 118 and of 119 to 122:
  - Recruited 0.511 / 0.519, strict precision 0.923 / 0.931, adjusted 0.976 / 0.980.
  - G1 and G2 8 of 8, G3 provisional pass, g1 quiet.
  - D50 and Item 10: eps 0 is bit-identical to D50. **[ORACLE]**
- **Without the gate:** strict precision 0.333 (cap 12, x 0.75), with false cells from other memories' cores (FC, FO). Ideal Willshaw storage would give precision 1.000 at our load (Item 11). So the loss is co-written storage, not capacity.
- **Margins are thin:**
  - Recruited 0.511 is 0.011 over its line, inside 1 noise SD (0.021).
  - Per memory, bite recruited is 0.453, under 0.5. The line is on the mean.
- **Not tested:** a second world (all reference-arm runs use world 1001); cues other than a random 50% of the core.

### (4) Updates a memory on recall

- **Shown:** nothing. The cue30 probe is harness-only and restores the circuit fully after each read (`a0/cue30.py`). Probes run with plasticity off.
- **Shortest test (one flag, PC, about 0 EUR):**
  - On the saved day-5 state of the D50 seeds (resume from day 5 takes 305 s, against 1,936 s for a full run), give one 50% cue with plasticity on for one window, then re-probe.
  - Declared lines:
    - The recalled memory's recruited is not lower, and its strict precision stays >= 0.9.
    - The other memories' cores are unchanged (G2 8 of 8).
    - The gate rule applies during recall exactly as during encoding. **[ORACLE]**
  - Needs a new probe flag (Python only, off by default, bit-identical when off).

## Proposed "CA3 stage 100%" checklist

| # | Declared line | Status | Oracle? |
|---|---|---|---|
| 1 | Form: memory-place cores in the 3 to 5% band (danger@1 240 to 400 cells) | PASS (259) | no (scheduled plateaus) |
| 2 | Stability: G3 provisional pass, no runaway, 5 days | PASS | no |
| 3 | Control: g1 quiet (recruited <= 0.10, false <= 20) | PASS | no |
| 4 | Specificity: G1 and G2 8 of 8 | PASS | **[ORACLE]** (as measured; TC arms without the gate also gave 8 of 8 but no completion) |
| 5 | Recall strict: recruited >= 0.5, precision >= 0.9, both seed groups | PASS | **[ORACLE]** |
| 6 | Recall adjusted, plus G1 to G3 | PASS | **[ORACLE]** |
| 7 | Add: later-visit cells recalled (line in part 2) | NOT TESTED | |
| 8 | Update on recall (lines in part 4) | NOT TESTED | |
| 9 | Lines 5 and 6 on a second world | NOT TESTED | |
| 10 | The gate's signal comes from a modelled source, not the oracle, at >= 97% accuracy (strict) or >= 90% (adjusted) | NOT MET (best local rule 15% of the oracle's gain) | this is the oracle |

**How the percentage is computed:**
- Each line counts once, with equal weight. PASS = 1, anything else = 0.
- Done now: lines 1 to 6 = 6 of 10 = **60%**.
- Without the oracle: lines 1 to 3 only = 3 of 10 = **30%**.
- Equal weights flatter the state. Line 10 is the hardest, and lines 5 and 6 are the owner's true limit.

## Cheapest order to close the gaps

1. **Line 7:** log-only on existing files, 0 EUR.
2. **Line 8:** one Python probe flag; 8 resumed jobs on the PC (3 at a time, about 5 min each, about 15 min), 0 EUR.
3. **Line 9:** g66d50 on a second world, 8 seeds, one cpx62 wave, about 0.25 EUR.
4. **Line 10:** a design item (the source of the top-down signal, for example the DG / EC stage). It is not one test.
