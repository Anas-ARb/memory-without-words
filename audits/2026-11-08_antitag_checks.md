# Anti-tag checks, owner queue item 1 (2026-11-08)

Task: `audits/2026-11-08_owner_prompt_next.md`, steps 1 to 3 (step 4 waits). Limits: PC, 0 EUR, log-only unless stated, no model change, the candidate rule is not built.

## Step 1: log-only precision estimate (declared before running)

**Method:** step 1a estimator (`a0/local_est.py`, as for MG and the local rules). Keep a strong set-3 synapse only if at least one of its raises passes the rule, then read the new dose through the cue's dose-to-firing curve. Known bias: recruited high, precision low. On the oracle at cap 12 it gives 0.612 / 0.832 against 0.524 / 0.930 measured. So each rule is compared with the oracle inside the method (share of the oracle's precision gain), with calibrated values beside.

**Rules:** label-free anti-tag. Block a raise if the pre cell's earlier plateaus, weighted exp(-dt / N), sum to at least 0.5, for N = 12, 24 and 48 h. The no-rule and oracle rows are scored the same way.

**Data:** w1c seeds 115, 116 and 117 (ungated g66, cap 12, world 1001). Mean and SD over the 3 seeds, x 0.75 (declared drive) and x 1.0.

**Note for the table (owner):** the anti-tag AUCs are partly true by definition. False inputs are defined as cores of other memories, which are plateau cells. And the schedule forbids a cell to plateau twice for the same memory at the same place (`a0/d36.py` schedule: hit = elig & ~formed), so own-memory inputs are new cells by construction. The blocking fractions and this precision estimate are the real measure.

| Prediction | P |
|---|---|
| Share of the oracle's gain at x 0.75 at most 0.5 at every N (mean of seeds) | 0.75 |
| Strict precision estimate at x 0.75 reaches the oracle's estimate (0.832 level) at any N | 0.05 |
| At N = 48 h, recruited estimate at x 0.75 at least 0.10 below the no-rule estimate | 0.60 |
| Adjusted precision estimate at least 0.9 at x 0.75 at any N | 0.10 |

## Step 2: second world and reuse schedule (declared before running)

**Runs (logger only, as w1c: g66, cap 12, no gate, live noise zig, 5 days, rp, iltd, TC s3, pc1, cue30, coincidence logger on), seed 116 each:**
- **(i) Different life:** world 9003, a different life: 37 event visits, 10 with two or more memories, against 43 and 8 in world 1001. It has no bite@4 or danger@1, so the cue30 readout may cue memories with no cores. The anti-tag needs only the raise log and the cores from the reference. A 1% smoke checks that the run completes first.
- **(ii) Reuse schedule:** world 1001 with a schedule variant behind a new flag, `--reuse-bias B`, off by default. With the flag off, runs are bit-identical; this is checked on a 1% smoke against the unflagged path. It is a logging-only schedule variant, as the queue note allows. A model change or kernel change would make it NEEDS-OWNER.
  - The probability that an eligible ensemble cell plateaus at an encoding is multiplied by (1 + B x r).
  - r is the cell's recent-plateau trace: the sum over its earlier plateaus, for any memory, of exp(-dt / 6 h). The 6 h is the linking window of Cai 2016 (about 5 h) and Rashid 2016 (about 6 h), both UNVERIFIED in our fact library.
  - The existing rule that a cell plateaus at most once per memory and place is unchanged.
  - **Bias strength, declared: B = 4.** A cell that plateaued 1 h ago is about 4.4 times as likely to be picked. Cells can only be picked inside the memory's own ensemble (7% overlap with each other ensemble), so this mostly reuses cells shared with other memories and the memory's own cells from other places.

**Kill line (owner):** if the label-free anti-tag AUC (across-visit, N = 3 h, as declared in the w1c test) falls under 0.6 in the reuse world, the rule is reading the schedule and is killed. The different-life run uses the same line, reported beside.

**PC memory:** about 1.7 GB per job and about 12.7 GB free at the last check, so both jobs run together on the PC. Free memory is checked again just before launch. If headroom is under 2 GB, the job that does not fit goes to the server.

| Prediction | P |
|---|---|
| Different life: label-free AUC at least 0.6 | 0.75 |
| Reuse schedule: label-free AUC under 0.6 (rule killed) | 0.55 |
| Reuse schedule: share of own-memory inputs with an earlier plateau rises at least 2 x | 0.70 |
| Flag-off smoke bit-identical | 0.95 |

## Step 3: Sonnet literature check

Running in parallel: `audits/2026-11-08_presyn_history_literature.md` (presynaptic plateau-history gating against postsynaptic metaplasticity and allocation).

## Step 1 result (w1c seeds 115 to 117, mean +/- SD over 3 seeds; 0 EUR, seconds)

**Summary:**
- **The label-free anti-tag does not reach the precision line at any window.** At the declared drive x 0.75, strict precision (estimate) is 0.404 / 0.463 / 0.625 at N = 12 / 24 / 48 h, against 0.849 for the oracle in the same method. Calibrated, that is 0.495 / 0.554 / 0.709 against the oracle's 0.890 and the line 0.9.
- **At 48 h it is mostly thinning, not selection:** it keeps 47.4% of oracle (own-memory, this place) raises and 48.7% of all others, nearly the same rate. Precision rises because fewer strong synapses form overall. Recruited falls to 0.468 (calibrated 0.407), below the 0.5 line. This is the same cap-and-drive trade-off as R34, not identity.
- **Share of the oracle's precision gain:** 0.12 / 0.23 / 0.56 at 12 / 24 / 48 h. The 48 h share comes with a recruited loss the oracle does not have.

**Note for the table (owner):** the anti-tag AUCs (w1c test) are partly by definition. False inputs are cores of other memories, so they are plateau cells. And the schedule never lets a cell plateau twice for the same memory at the same place (`a0/d36.py`: hit = elig & ~formed), so own-memory inputs are new cells by construction. The blocking fractions below are the real measure.

| Rule (x 0.75) | Recruited (>= 0.5) | Strict | Adjusted | Recruited cal | Strict cal (>= 0.9) | False: same visit / own other place / other | Own raises kept | Other raises kept | Share of oracle gain |
|---|---|---|---|---|---|---|---|---|---|
| none | 0.682 +/- 0.021 | 0.346 +/- 0.010 | 0.412 +/- 0.011 | 0.593 | 0.434 OUT | 51.3 / 52.4 / 345 | 100% | 100% | 0 |
| oracle (memory-level gate) | 0.600 +/- 0.011 | 0.849 +/- 0.015 | 0.888 +/- 0.016 | 0.521 | 0.890 (measured 0.93) | 0.7 / 11.0 / 25.7 | 100% | 0% | 1 |
| anti-tag N 12 h | 0.668 +/- 0.016 | 0.404 +/- 0.016 | 0.498 +/- 0.019 | 0.581 | 0.495 OUT | 49.8 / 50.9 / 249 | 96.6% | 80.8% | 0.12 +/- 0.01 |
| anti-tag N 24 h | 0.637 +/- 0.015 | 0.463 +/- 0.020 | 0.582 +/- 0.023 | 0.554 | 0.554 OUT | 46.0 / 46.6 / 178 | 85.2% | 69.1% | 0.23 +/- 0.02 |
| anti-tag N 48 h | 0.468 +/- 0.005 | 0.625 +/- 0.019 | 0.753 +/- 0.021 | 0.407 OUT | 0.709 OUT | 24.0 / 31.1 / 66.8 | 47.4% | 48.7% | 0.56 +/- 0.02 |

At x 1.0, N 48 h: recruited 0.281 OUT, strict 0.786, adjusted 0.897 (calibrated strict 0.845).

**Prediction scores (step 1):**

| Prediction | P | Outcome |
|---|---|---|
| Share of oracle gain at most 0.5 at every N | 0.75 | MISS (0.56 at 48 h, from thinning) |
| Strict estimate reaches the oracle's 0.832 level at any N | 0.05 | did not happen (best 0.625), as favoured |
| N 48 h recruited at least 0.10 below no rule | 0.60 | HIT (0.468 vs 0.682) |
| Adjusted at least 0.9 at any N | 0.10 | did not happen (best 0.753), as favoured |

## Step 3 result (Sonnet literature check, `audits/2026-11-08_presyn_history_literature.md`; abstracts only)

- **No precedent:** no experiment or model was found in which a presynaptic cell's own plateau or burst history over hours to days reduces LTP at its output synapses.
- **The nearest presynaptic effects are different:**
  - Pelkey 2008: an mGluR7 switch at mossy fibre to interneuron synapses, input-specific.
  - Hopf 2002: bursts lower presynaptic function for about 1.5 h, in culture.
  - An endocannabinoid priming result: snippet only, UNVERIFIED.
- **The standard form is postsynaptic.**
  - Abraham 2001 (awake rat DG): priming raises the LTP threshold at neighbouring inputs, with recovery over 7 to 35 days.
  - Huang 1992 (CA1): synapse-specific.
  - These make a recently active cell a worse target. They do not block its outputs.
- **Allocation points the other way:** Cai 2016, Rashid 2016, Yiu 2014 and Lisman 2018 favour recently active cells for the next event within about 6 h. That may be why wrong cores get reused.
- **Verdict:** a presynaptic-output anti-tag is a pure MODEL-ASSUMPTION with no precedent found. Any version would be better stated as a post-cell rule (Abraham 2001 time scale, Huang 1992 direction) or as feedback inhibition.

## Step 2 result (seed 116, PC, 0 EUR; world 9003 25 min, reuse run 31 min, 0 tracebacks)

**Summary:**
- **Kill line not fired:** in the reuse-schedule world the label-free anti-tag AUC is 0.722 (line 0.6). In the different life (world 9003) it is 0.761. By the owner's declared line, the anti-tag is not killed, so the queue's Item 2 branch (AUC >= 0.6) applies.
- **The reuse test was weak, so treat this pass with caution:** B = 4 raised plateau-cell reuse only from 29.9% to 36.9% of plateau cells. Own-memory inputs from previously plateaued cells rose only from 62.8% to 66.6% (1.06 x, not the 2 x predicted). Two rules in the schedule limit what a bias can do: a cell plateaus at most once per memory and place (`~formed`), and only inside the memory's own ensemble. A real test of "the rule reads the schedule" would need a much stronger reuse, or lifting `~formed`. That is a bigger schedule change and needs the owner.
- **The different life changes the picture more than the reuse run:** in world 9003 only 36% of own-memory inputs come from previously plateaued cells (63% in world 1001, where bite and danger repeat every day). So the blocking trade-off is milder there: at 24 h, 6.7% of own inputs are blocked against 30% of across-visit false and 4.4% of same-visit false.
- **The same-visit case is still barely helped:** in world 9003, same-visit AUC is 0.643, and at 48 h only 13% of same-visit false inputs are blocked.
- **Few-ms timing (1b) is still under the line in both runs:** best 0.599 (world 9003) and 0.594 (reuse).

**Amendment (made before scoring step 2):** for both step 2 runs, cores come from the run's own schedule log, not the reference replay. The replay ignores `--reuse-bias`, and world 9003 has no cue30 cue, so no reference. On w1c, log-built cores equal the reference cores within 1 to 2 of about 1,440 cells (seeds 115 and 116; identical on 117). World 9003 has no cue30 reads, so it has no precision estimate.

| Run (seed 116) | Label-free AUC (kill < 0.6) | Primary across | Same-visit | (a) window-matched | Own blocked at 3 h | Lowest day | Own inputs from earlier-plateau cells | Across false / same-visit from earlier-plateau cells |
|---|---|---|---|---|---|---|---|---|
| world 1001 (w1c, reference) | 0.734 | 0.833 | 0.890 | 0.826 | 0.2% | 0.748 | 62.8% | 90.6% / 83.5% |
| **world 1001, reuse B = 4** | **0.722 IN (not killed)** | 0.840 | 0.869 | 0.840 | 1.1% | 0.785 | 66.6% | 93.4% / 85.9% |
| **world 9003 (different life)** | **0.761 IN** | 0.805 | 0.643 | 0.786 | 2.7% | 0.708 | 36.0% | 80.7% / 34.0% |

Raises per run: world 1001 reuse 11,397 own, 30,781 across, 1,991 same-visit; world 9003 2,774, 10,615 and 844.

**Blocking curve (label-free, threshold 0.5): own / across false / same-visit false blocked:**

| N | world 1001 (w1c s116) | reuse B = 4 | world 9003 |
|---|---|---|---|
| 3 h | 0.2% / 7.2% / 0.5% | 1.1% / 8.2% / 2.8% | 2.7% / 13.3% / 2.8% |
| 12 h | 4.0% / 30% / 2.7% | 9.3% / 33% / 8.5% | 4.9% / 26% / 3.7% |
| 24 h | 13% / 46% / 16% | 20% / 53% / 26% | 6.7% / 30% / 4.4% |
| 48 h | 44% / 75% / 59% | 51% / 80% / 65% | 18% / 56% / 13% |
| 120 h | 62% / 90% / 83% | 66% / 93% / 85% | 33% / 77% / 34% |

**Prediction scores (step 2):**

| Prediction | P | Outcome |
|---|---|---|
| Different life: label-free AUC >= 0.6 | 0.75 | HIT (0.761) |
| Reuse schedule: label-free AUC < 0.6 (killed) | 0.55 | did not happen (0.722) |
| Reuse: own inputs with an earlier plateau rise >= 2 x | 0.70 | MISS (1.06 x) |
| Flag-off smoke bit-identical | 0.95 | HIT |

## Item 1 summary (for the queue)

1. **Precision estimate:** the label-free anti-tag does not reach the line at any window (calibrated strict 0.50 / 0.55 / 0.71 at 12 / 24 / 48 h, against the oracle's 0.89 in the same method). At 48 h it thins potentiation rather than selecting the right memory.
2. **Second world:** the anti-tag AUC stays above 0.6 in a different life (0.761) and in the reuse schedule (0.722), so the owner's kill line did not fire. But B = 4 barely changed reuse (1.06 x), so the reuse test was weak.
3. **Literature:** no precedent for a presynaptic version. The standard form is postsynaptic metaplasticity, and allocation points the other way.

Step 4 (cost to own repeats) waits, as instructed. No model change was made. The `--reuse-bias` flag is a schedule variant, off by default and bit-identical when off. 0 EUR.
