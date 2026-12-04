# Design on paper: which cells a plateau may strengthen (2026-11-07)

**Paper only. No model change, and no run of it, until the owner approves.**

## Summary

- **Recommendation:** first a real-run proof that better wiring gives completion, using a "member" gate; then, only if it works, a local burst gate that could exist in a real synapse.
- **Paper estimate of the member gate at x 0.75:** recruited 0.40 to 0.41, precision 0.88, false 30 to 31 against 23 allowed. **Close, still OUT on both lines.** So a gate looks necessary but probably not enough alone, which is why a cap 16 arm is included.
- **No precedent.** 0 of 6 published examples varied which active cells a plateau may strengthen. This rule is ours, tagged MODEL-ASSUMPTION. In Li 2024 active inputs are potentiated, so any gate departs from the rule we borrowed.

## The rule today (`a0/q6b.py`, binary branch)

Any presynaptic cell with a trace peak of at least 0.25 near a plateau, which means 3 spikes in about 0.57 s or about 3 Hz steady, goes to W = 1. "Near" is about 3.6 s, 60% of a median visit (DERIVED, Opus check). Nothing else is asked of the cell.

## Options, estimated from the logs of seeds 115 and 116

`a0/fo_whatif.py` drops the strong synapses a rule would not have made, then reads the new dose through the same cue's measured dose-to-firing curve. With no change it gives 0.48 and 160 (seed 115, observed 0.48, 159) and 0.48 and 144 (seed 116, observed 0.51, 140). It ignores recurrent spread and any change in inhibition, so read it as rough.

| Rule at x 0.75, seeds 115 / 116 | Strong kept | Recruited (>= 0.5) | False | Precision (>= 0.9) | Real synapse could do it? |
|---|---|---|---|---|---|
| Today, measured | 100% | 0.477 / 0.506 | 159 / 140 | 0.585 / 0.623 | |
| Oracle: raised in the cued memory's own visit | not a rule | 0.448 / 0.452 OUT | 24 / 26 | 0.905 / 0.899 | No, upper bound only |
| **Member:** pre had a plateau for a memory of this visit, now or earlier | 30% / 29% | 0.403 / 0.414 OUT | 30 / 31 | 0.880 / 0.879 OUT | No known label |
| Co-plateau: pre has a plateau in the same window | 16% / 15% | 0.19 / 0.19 OUT | 13 / 13 | 0.94 / 0.94 IN | Partly |
| Burst threshold: pre must fire harder | unknown | unknown | unknown | unknown | **Yes, local** |

Co-plateau cuts too deep: the true dose falls from 4.5 to 1.9, because a memory's cells rarely plateau in the same visit. It is rejected.

By memory at x 0.75 (member, seed 115 / 116): bite recruited 0.32 / 0.35, false 15 / 13, allowed 16 / 17, IN on false; danger recruited 0.48 / 0.48, false 45 / 49, allowed 29 / 28, OUT.

## Biology (neuro-auditor, from memory, no sources checked)

Member has no known synaptic label. A burst threshold is the most defensible and is local: glutamate summation, NMDA receptors and presynaptic calcium are burst-sensitive. A plateau raises excitability for minutes to hours, so members may burst more when cued: membership carried by firing, not by a label. Unknown: whether CA3 recurrent synapses show CA1-style plateau plasticity at all, and whether pre must burst.

The critical unknown for this design: **whether members actually fire harder than other cells near a plateau.** If they do not, a burst gate cannot select them. Nothing has measured it.

## Plan, each step needing approval

| Step | What | Cost | Decides |
|---|---|---|---|
| 1 | Read-only: log each raised synapse's near-plateau trace peak, 2 seeds at once on the PC, then the same estimate at several thresholds | 33 min, 0 EUR | Can a local burst threshold stand in for Member? |
| 2 | Member gate in a real run, cap 8 and cap 16: 4 g66 + 2 g1 each, drives as R34, TC s3, live noise | 12 jobs. About 46 min = 0.77 h x 0.2452 EUR/h = 0.19 EUR | Does right wiring give completion at all? |
| 3 | Only if step 2 passes or comes near: burst gate as a real rule | sized after steps 1 and 2 | Is there a local rule? |

**Change for step 2:** about 10 lines in `q6b._update`: `pot` also requires pre to be a member. Switch off by default, bit-identical when off. A per-cell tag per memory and place, set when the schedule fires. Tagged in the result as a diagnostic, not as biology.

**Lines:** unchanged. Strict gate at the 50% cue, recruited >= 0.5, precision >= 0.9, g1 quiet; G1, G2, G3 vs IL. Association-adjusted reported beside it. Near-line rule as usual.

**Stop rule:** if step 2 misses strict by far at every setting, wiring alone is not the answer, and no local version gets built.

**My predictions for step 2:** G1 and G2 pass at cap 8, P 0.7. Cap 16 no longer runs away, P 0.6. Any arm passes strict, P 0.2. Estimate-to-run recruited differs by more than 0.1, P 0.5.

**Risks:** 70% fewer strong synapses lowers activity and inhibition, and the estimate covers neither. Bridge cells stay legal, and the 18 to 20% of false inputs made in the cued memory's own visits are untouched.
