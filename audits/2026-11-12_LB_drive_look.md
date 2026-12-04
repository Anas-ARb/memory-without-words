# L-B (recall-side lever) pre-look: already measured, 0 EUR, POST-HOC (labelled; no line was declared for it)

Written 2026-11-12 (PC clock, see AGENT_LOG). Script a0/drive_look.py, output audits/scores/2026-11-12/drive_look.json.

- **Correction to the research note:** in the recall test, "drive 0.75" is NOT cue strength. It scales the CA3 -> CA3i weight during the probe only (a0/cue30.py, DRIVES 1.5, 1.0, 0.75, 0.5), on the same trained state. Every reference job already ran every cue at all four drives. So the recall-side excitability lever is measured, not untested.
- **9 L1 reference seeds (45c reference), f 0.5, mean +- SE over seeds:**

| Probe drive | Recruited | Strict precision | False cells (strict) | Line: recruited up and strict >= 0.90 |
|---|---|---|---|---|
| 1.5 | 0.153 +- 0.015 | 0.989 +- 0.002 | 1.8 | OUT (recall) |
| 1.0 | 0.350 +- 0.023 | 0.967 +- 0.004 | 6.4 | OUT (recall) |
| **0.75 (declared)** | **0.532 +- 0.024** | **0.932 +- 0.008** | 15.0 | reference |
| 0.5 | 0.725 +- 0.022 (IN: +0.193 +- 0.006) | 0.838 +- 0.012 (OUT: -0.094 +- 0.007) | 43.9 | OUT (precision) |

- **Reading:** lowering recall-time inhibition buys recruitment only by firing non-core cells. It moves along one trade-off line. Linear reading between 0.5 and 0.75: strict 0.90 is reached near drive 0.66, with recruited about 0.60. That is the most this lever can give, an interpolation, not a measurement.
- **Consequence:** L-B as "raise excitability at recall" is not worth a paid test. Recall-side gain is capped by precision; the precision limit comes from false cells, so the learning side (W_A, Item 46) stays the lever. A paid L-B test would only pin the 0.66 point (about +0.07 recruited). It is not proposed unless the reviewer wants that point.
- Cost 0 EUR. Spend TODAY (12 Nov, since 00:00): 2.56 EUR before the 47a relaunch. CUMULATIVE since 11 Nov: about 15.21 EUR.
