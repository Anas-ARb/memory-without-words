# Item 11: Willshaw / Knoblauch precision reference for our sizes (2026-11-08)

Writing only, 0 EUR. Every number below is **DERIVED** (our arithmetic) from Knoblauch, Palm and Sommer 2010, Neural Comput 22:289. Opus read the formulas in the PDF (redwood.berkeley.edu copy, pp. 301 to 302):
- **Eq 3.1:** p1 = 1 - (1 - kl/mn)^M, the matrix load after M stored patterns.
- **Eq 3.3:** for pattern-part retrieval at the Willshaw threshold, add-noise probability p01 ~ p1^(lambda k), with lambda k correct query ones and no false ones. The paper notes "equation 3.3 is generally a lower bound".
- **Sec 2.1.3 (via the agent):** expected output errors = l p10 + (n - l) p01, with p10 = 0 for part cues at this threshold.

## Summary

- **For an ideal binary Willshaw net, our sizes are nowhere near capacity.** The reference run stores M = 31 memories (31 distinct memory-place cores on every seed, 115 to 122). With n = 8,000, pattern size l = 200 to 360 and a 50% cue, the expected false cells per recall are about 10^-168 to 10^-215, so precision is 1.000.
- **Precision would fall to 0.9 only at M of about 1,750 (l = 360) to 4,600 (l = 200)**, 56 to 148 times more memories than we store.
- **So our strict line (0.9) is easy for the textbook model and is not set by capacity.** Our failures come from what Willshaw assumes away:
  - Patterns are stored one at a time, as independent random sets. Ours are co-written: same-visit memories plateau together and potentiate each other's inputs, and that is exactly what the oracle gate blocks.
  - Patterns share cells: cores are subsets of overlapping 560-cell ensembles.
  - Recall is one step with a perfect threshold. Ours is spiking, recurrent and noisy, with inhibition and caps.
- **What it tells us about 0.9:** the line is not demanding against interference from random storage. It is demanding against correlated storage, where co-active memories cross-wire. The precision lost in the no-gate arm (0.333 strict at cap 12, x 0.75) is about crosstalk from co-writing, not about load.

## Arithmetic (autoassociative: k = l, m = n = 8,000; c = 0.5 l correct cue cells; p01 = p1^c; false F = (n - l) p01; precision = l / (l + F))

| l (cells) | c | p1 at M = 31 | F at M = 31 | Precision at M = 31 | p1 where precision = 0.9 | M where precision = 0.9 |
|---|---|---|---|---|---|---|
| 200 | 100 | 0.0192 | about 10^-168 | 1.000 | 0.9431 | about 4,584 |
| 280 | 140 | 0.0373 | about 10^-196 | 1.000 | 0.9614 | about 2,655 |
| 360 | 180 | 0.0609 | about 10^-215 | 1.000 | 0.9712 | about 1,751 |

- **Example, l = 280:** kl/mn = (280/8000)^2 = 0.001225.
  - At M = 31: p1 = 1 - 0.998775^31 = 0.0373.
  - For precision 0.9, F = l / 9 = 31.1, so p01 = 31.1 / 7,720 = 0.00403 and p1 = 0.00403^(1/140) = 0.9614.
  - Then M = ln(1 - 0.9614) / ln(0.998775) = (-3.254) / (-0.0012258) = about 2,655.
- **Sweep at M = 20 to 5,000 (results in the session log):** precision stays 1.000 up to M = 3,000 at l = 200, up to 2,000 at l = 280, and up to 1,000 at l = 360.

## Assumptions (stated, as the item asks)

- Non-spiking, binary units and binary clipped synapses, one-step retrieval, Willshaw threshold equal to the cue size.
- Random independent patterns of fixed size l. Ours are not: they are cores inside overlapping ensembles, and same-visit memories are written together.
- Eq 3.3 is a lower bound on p01 (the paper says so). The exact formulas (B.6 to B.8) were not evaluated. Even a large correction to the error leaves the M = 31 case at precision 1, since F is about 10^-168 or less.
- Our "recruited" measure (share of the uncued core) has no Willshaw analogue to compare: p10 = 0 at this threshold, so Willshaw recruits the whole uncued pattern in one step.

## Effect on our design

- Keep the strict line at 0.9. It is well below what an ideal storage scheme gives at our load, so it is a fair line, not an over-strict one.
- The reference arm's 0.925 / 0.933 is close to the line because of co-written storage, not load. That matches the gate-leak test (Item 10), which asks how much cross-writing the gate may let through.
