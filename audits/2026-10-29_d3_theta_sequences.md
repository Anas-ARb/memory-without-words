# D3 consult: compressed travel sequences (theta-sequence style)

Verdict: the mechanism is defensible, with two changes to the owner's sketch. It should run during the walk, not at the end of a visit, and each place should get about 25 ms, not 100 ms. Sources marked (m) are cited from memory; check them before quoting.

## Biology used
- Theta runs at about 6 to 10 Hz (about 125 ms per cycle) while the animal moves. Phase precession compresses travel into one cycle by about 6 to 10x (O'Keefe and Recce 1993 Hippocampus; Skaggs et al. 1996 Hippocampus).
- A cycle holds about 3 to 5 successive assemblies, at roughly 20 to 30 ms each, sweeping from just behind the animal to ahead of it (Dragoi and Buzsaki 2006 Neuron; Foster and Wilson 2007 Hippocampus).
- Look-ahead grows at choice points and with distance to the goal (Johnson and Redish 2007 J Neurosci; Wikenheiser and Redish 2015 Nat Neurosci; Gupta et al. 2012 Nat Neurosci). It comes from the brain's own map, never from the world.
- When the animal stops, theta gives way to sharp-wave ripples with awake replay, often reversed at the end of a run (Foster and Wilson 2006 Nature; Diba and Buzsaki 2007 Nat Neurosci). So a forward sequence at the end of a visit is biologically awake replay, not theta.
- STDP window: tens of ms (Bi and Poo 1998 J Neurosci).

## Proposed values (D3)
1. **Which places.** The path actually walked since the last visit: the last visited place, every pass-through place on the way (the dwell rule decides what counts as a visit, not what she perceived), and the arrival place, in walking order. Keep at most K = 4, ending at the arrival place, and drop the earliest ones if there are more. Add no look-ahead beyond the arrival place, because the next destination is known only to the world. Use the same rule in Stage A and Stage C. If the Stage C logs do not carry pass-through positions, use visits only (K = 2) in both stages.
2. **Timing.** One cycle is 125 ms. Each place gets 25 ms of input, with no gap, in path order. The rest of the cycle is silent: 25 ms when K = 4, 75 ms when K = 2. At 25 ms, neighbours fall inside the 20 ms traces. At 100 ms per place, only the edges of the windows would pair, so 100 ms is a replay-scale or lap-scale figure, not a theta-scale one.
3. **Repetitions.** N = 8 cycles (1 s) per transition, fixed. This is modelling choice D: real travel gives one sweep per cycle, which is hundreds per walk. N = 8 samples that stream cheaply and does not depend on walk length. Cost: about 25 transitions x 1 s = 25 s of simulated time per day, on top of about 75 s of visits. Re-check test 9 with this added.
4. **Input and plasticity.** Use the same encoder pattern at the same peak rate as a visit, because in-field bursts within a cycle are not weaker. Keep plasticity on with the same rules and gains. Event cells stay off during sequences, since events belong to visits. Before any test, report spikes per CA3 assembly per 25 ms slot. If CA3 does not fire within 25 ms, log that as a fact and do not quietly lengthen the slot.
5. **When.** At arrival, right before the next visit window starts. That place is the walk's end and is already perceived, so the order stays causal. Do not run it after the last visit before sleep.
6. **Not adopted, reported as a limit:** theta sequences may be absent on the first lap of a new track (Feng, Silva and Foster 2015 J Neurosci, m).

## Trivial-pass risks and guards (frozen tests untouched)
- **Carry-over into sleep.** The last arrival sequence leaves membrane, adaptation and trace state that could echo straight into decoding. Guard: add a 1 s input-off settle before the 20 s sleep, and report 6a a second time with the first 1 s of sleep excluded.
- **Recency.** Replay might only be the last few transitions. Report which route transitions were recovered and when in the day they happened.
- **Same route every day.** A match could come from weeks of routine rather than that day. Report the match separately for transitions that were new that day.
- **Pass-throughs vs route definition.** Declare now how decoded pass-through places are scored against the visit-only route: collapsed, not counted as errors.
- **Decoder templates** must come from visit windows only, never from sequence slots.
- **Freeze.** Fix all D3 values before 6a runs; any later change is a post-hoc deviation.
- **Same day in every arm.** D3 must run identically in all three arms of test 6.
- **Scope of the claim.** A pass shows that CA3 stores and replays order learned through theta-like compression. It does not show replay that emerges without it.
