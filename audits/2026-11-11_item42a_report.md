# Item 42a report: E3 event-drive grid (untrained circuit, log-only): no point passes; lowering the event drive makes the DG denser, not sparser. DG line closed

Written 2026-11-11 14:20 (PC clock). Declared in audits/2026-11-11_item42a_declared.md (commit 788330d, amendment f47ee51 before any result was read).
- Tool: a0/dg_grid.py on neura-1 (a0/i42a_cloud.sh): 36 runs = 9 jobs x 4 points, 12 at once, 0 tracebacks, visit lists match the Item 38 keep files in all 36 runs.
- Output: audits/scores/2026-11-11/dg42a.json; raw counts results/dg42_cloud/results/dg42/*.npz.
- **42b gate: no point passes.** Per the review rule: table reported, DG line closed, next stage CA2 (design note first, 0 EUR).

## Lines per point (mean +- SE over 9 jobs; 2 SE rules as Item 41)

| Line | R 4.5 (2,250) | P1 3.84 (1,920) | P2 3.0 (1,500) | P3 2.0 (1,000) | Target |
|---|---|---|---|---|---|
| D1 GC active (median per window) | 12.4 +- 0.4% **FAIL** | 12.8 +- 0.4% **FAIL** | 13.8 +- 0.2% **FAIL** | 15.8 +- 0.2% **FAIL** | 2 to 10% |
| D2 similar pairs: input r - GC r | 0.623 +- 0.005 PASS | 0.609 +- 0.005 PASS | 0.576 +- 0.006 PASS | 0.472 +- 0.007 PASS | > 0 |
| D2b Spearman GC vs input | 0.585 PASS | 0.596 PASS | 0.617 PASS | 0.637 PASS | rises |
| D3 CA3 r - GC r | 0.174 +- 0.004 PASS | 0.164 +- 0.004 PASS | 0.137 +- 0.005 PASS | 0.039 +- 0.007 PASS | > 0 |
| D4 repeat / unrelated Jaccard | 9.6 x PASS | 9.1 x PASS | 8.1 x PASS | 6.5 x PASS | >= 2.5 x |
| D5 unrelated - chance Jaccard | 0.0098 +- 0.0011 **FAIL** | 0.0088 +- 0.0009 **FAIL** | 0.0076 +- 0.0005 **FAIL** | 0.0081 +- 0.0003 **FAIL** | not above chance |
| D6 active day 5 / day 1 | 0.89 PASS | 0.89 PASS | 0.92 PASS | 0.97 PASS | 0.8 to 1.25 |
| D7 world 1170 | **FAIL** (repeats D1, D5) | **FAIL** | **FAIL** | **FAIL** | D1, D5 pass there |
| D8 control (rows permuted) | behaves | behaves | behaves | behaves | D2b, D4 fail |
| EA ratio / share | 0.85 / 0.91 PASS | 0.78 / 0.85 PASS | 0.67 / 0.73 PASS | 0.55 +- 0.01 / 0.52 +- 0.01 PASS (narrow) | - 2 SE >= 0.5 |
| SEDP GC r (input 0.081) | 0.542 FAIL | 0.489 FAIL | 0.404 FAIL | 0.259 PASS | GC - input + 2 SE <= 0.2 |
| **42b gate** | no | no | no | no | |

- D1 to D7 score: 4 of 7 at every point (D2, D3, D4, D6), the same as Item 41. All IN on D2 to D4, D6, D8, EA; OUT on D1, D5, D7.
- D1 per world: w1001 11.4 / 11.8 / 13.5 / 15.6%; w1170 13.7 / 13.9 / 14.2 / 15.9%. All OUT.
- D5 per world (unrelated - chance): w1001 0.012 to 0.008, w1170 0.006 to 0.008, every one more than 10 SE above 0. All OUT.

## What the grid shows (reported, not lines)

| Pair type GC r | R | P1 | P2 | P3 |
|---|---|---|---|---|
| Same event, different place (input 0.08) | 0.542 | 0.489 | 0.404 | 0.259 |
| Same place, different event (input 0.96) | 0.274 | 0.291 | 0.335 | 0.470 |
| Different event, different place (baseline) | -0.015 | -0.016 | -0.015 | -0.006 |
| CA3 r, same event, different place | 0.421 | 0.419 | 0.417 | 0.419 |

- **Lowering the event drive moves the code from event-keyed to place-keyed, not to conjunctive.**
  - Same-event pairs fall (0.54 to 0.26). Same-place pairs rise (0.27 to 0.47).
  - Density rises (12.4 to 15.8%), as stated before the run: the event groups recruit the granule-to-interneuron loop, so a weaker event drive weakens the inhibition. The place-driven density then dominates.
  - D5 does not move (about 0.008 above chance at every point).
- **CA3 does not follow the DG change.** CA3 same-event-different-place r stays 0.42 at every point. On the untrained circuit, CA3's event keying does not come from the DG event drive. The reviewer's research note (point 4: CA3 place separation may come from EC to CA3, not the DG) fits this; that path was not measured (see below).
- **Event addressability holds but thins:** the half cue's ratio falls from 0.85 to 0.55. At P3 it passes by only 0.035 above the line after 2 SE.
- **CA3 active fraction (reviewer note point 1, reported only):** 31.9 / 31.0 / 30.2 / 29.4% of CA3 cells spike at least once per 6 s window. Recurrent in-degree with g66d50 is 0.057 x 8,000 = 456, so the product is about 0.30 x 456 = 137.
  - This is NOT the same measure as Kamijo 2026 (active fraction per stored pattern, not "any spike in 6 s"). Not comparable without a per-pattern count, so no claim is made.

## Sanity: R against Item 41 (OUT, cause partly found)
- R gives D1 12.4%; Item 41 gave 16.6% on the same jobs. The gap is 4.2 points, outside the declared 1.5 (OUT).
- The DG paths are the same. The difference is the state:
  - Item 41 counted spikes in the lived run: a plastic circuit after days of learning, state carried from visit to visit.
  - 42a probes an untrained circuit, restored to the same state before every probe.
- So the untrained-probe density is about 4 points below the lived density. Every 42a point would likely be denser on trained runs. That makes D1 pass on trained runs even less likely. Cause by mechanism not isolated (not declared, not run).

## Reproducibility PC against server: IN
- 6 PC runs (point R; w1001 seeds 119, 125, 126; w1170 seeds 117, 119, 120) against the server's same runs: all 9 arrays per run bit-identical (only the wall time in the meta differs).

## Not done from the reviewer's research note (said plainly)
- The note (added after the 42 approval) asked 42a for 3 extras:
  - CA3 active fraction x in-degree: reported above, with its caveat.
  - A second grid axis, GC to basket to GC lateral inhibition strength: **not run.** It was not in the declaration, and it is a second construction parameter. Running it undeclared would break the declare-first rule.
  - EC to CA3 direct drive in same-event-different-place pairs: **not measured.** It needs a probe with the DG path silenced, which was not declared.
- Conservative choice: the approval's own rule ("If no grid point passes, report the table and close the DG line: next stage CA2") is followed. The lateral-inhibition axis is listed below as an option for the reviewer, not started.

## Conservative choices made
1. No point is called best. P3 passes SEDP and EA, but fails D1, D5 and D7 like the others.
2. The R-against-Item 41 gap is reported as OUT, not explained away. The cause (state) is named, but not isolated by a test.
3. The cost is counted from the server start (12:51) to its deletion (14:05:35), not from the wave start.
4. **A PC rule breach is reported:** the PC stop at 12:52 did not end the 3 runs in flight (w1170 seeds 117, 119, 120). They finished at 13:08, so 3 jobs ran on the PC under 4 GB free for about 16 min.
   - DD2 kept running; the outputs are bit-identical to the server. No harm seen.
   - Fix for next time: stop PC runs by ending the python workers by process id, then check the process list shows none.
5. The 3 extras from the reviewer note that were not declared were not run (see above).

## Predictions (Brier)

| # | Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|---|
| 1 | R reproduces D1 16.6% within 1.5 points | 0.65 | 0 (12.4) | 0.4225 |
| 2 | P3 D1 >= R D1 - 1 point | 0.65 | 1 (15.8 vs 12.4) | 0.1225 |
| 3 | Some lowered point passes D1 | 0.15 | 0 | 0.0225 |
| 4 | Some lowered point passes D5 | 0.55 | 0 | 0.3025 |
| 5 | SEDP GC r < 0.30 at P3 | 0.60 | 1 (0.259) | 0.1600 |
| 6 | EA passes at R | 0.80 | 1 | 0.0400 |
| 7 | EA passes at P3 | 0.45 | 1 | 0.3025 |
| 8 | D2, D2b, D4 pass at every point | 0.70 | 1 | 0.0900 |
| 9 | Some lowered point passes the 42b gate | 0.12 | 0 | 0.0144 |

Sum 0.4225 + 0.1225 + 0.0225 + 0.3025 + 0.1600 + 0.0400 + 0.3025 + 0.0900 + 0.0144 = 1.4769; / 9 = **Brier 0.164**.

## Time and cost
- Per run: 1,214 to 1,262 s wall on the server (mean of the 4 points), about 20.6 min. Declared about 13 min: OUT, 58% slower (a 12-wide server against the PC-measured 12.6 min).
- Wave: 12:55 to 14:03 = 68 min (3 rounds x about 21 min = 63 min, plus the smoke and checks). Declared on the server: about 1 h. IN (within 15%).
- Server: up 12:51, deleted 14:05:35 = 74.6 min = 1.243 h x 0.2452 EUR/h = **0.30 EUR**. Cap 2 EUR: IN. Declared about 0.25 EUR: 0.05 over (IN against the 0.49 deadline bound).
- If Hetzner rounds up to whole hours: 2 h x 0.2452 = 0.49 EUR, still IN.
- Day total: 11.87 + 0.30 = **12.17 EUR**.

## Status and next
- Item 42a: DONE. 42b: not run (gate not passed). **DG line: CLOSED** (review rule), with the finding on record: the E3 event drive sets which input keys the DG code, but not its density. D1 and D5 are set by the place-driven density and inhibition, not the event drive.
- **Next: CA2 design note, 0 EUR** (research on Sonnet agents: web reading only, no downloads, no emails, the owner's identifier never sent).
- **Option for the reviewer (not started):** a lateral-inhibition grid (reviewer note point 2) as one more 0 to 0.3 EUR log-only item. It is the lever that the research note and the D1 and D5 failures both point at. Starting it would reopen the DG line, which is the reviewer's call.
