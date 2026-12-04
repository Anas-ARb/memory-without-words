# Item 68f design note for the owner: a rest/sleep replay source (no code, no run; the owner decides)

Written 2026-11-20 10:22 PC clock. Why: Item 68e showed the cortex-like gap filler needs about 4 replays per memory (+0.20 to +0.24 recall, strict 0.86 to 0.93) and the circuit gives 0 to 5 natural ones. Facts cited by fact-library id; claims marked TO VERIFY are not yet in the library and need a checked source before any declaration.

## The brain-way answers (owner rule)
1. **Region.** CA3 itself, in a rest state. Sharp-wave ripples originate in CA3 (F0959, Behrens 2005); during rest the recurrent CA3 network fires short synchronous bursts that reactivate recently used cell groups. Low acetylcholine in rest and slow-wave sleep lets recurrent CA3 excitation dominate (Hasselmo's encoding/retrieval account: TO VERIFY, not in the library). A burst must involve more than about 10% of CA3 within 100 ms to drive CA1 (F0593, Csicsvari 2000). Reactivated CA3 engram cells: about 4% of CA3 for a recent memory (F0555, Denny 2014).
2. **Separate module or a state.** A rest STATE of the existing CA3 (same cells and weights), plus one small new element: a decaying excitability trace on recently active cells (a transient rise in engram excitability after activity, F0335, Pignatelli 2019). No new region.
3. **If missing.** Today's circuit: no replay, so the cortex layer gets 0 to 5 replays per memory and adds +0.00 to +0.08 (Item 68e).
4. **Not 100%.** Replay is a competition: groups with stronger learned recurrent support and a higher recent-activity trace ignite more often, so salient (bite 6.6, danger 5.0 gain) and recently used memories replay more, weak and neutral ones less or never. Salient memories replayed more after learning: TO VERIFY (not in the library).
5. **Connections and learning only.** No replay list and no chosen memory: bursts start from background noise biased by the trace, and which group ignites is decided by the learned set-3 weights.

## The exact change (proposed flags; all off = bit-identical to wave 3)
- `--rest-replay R` (seconds of simulated rest after each learning day, proposed R = 20 s; one value, fixed before any run). In rest: external input (EC and DG drive) off; set-3 recurrent gain x G_rest (proposed 1.25, the already-tested recall-state value, so no new number); background noise at the current resting rate; each CA3 cell's input bias raised by k x its own trace (trace = that day's spike count, decaying overnight; k proposed so the most active 4% of cells (F0555) are biased by one noise SD).
- **Step 1 (the proposed item): replay on a copy.** Rest runs on a saved copy of the circuit state with plasticity OFF, and the state is restored afterwards. Learning, every test and every existing array then stay bit-identical to wave 3; the only new output is the replay events (bursts: windows of 100 ms with more than 10% of CA3 active, F0593), saved like the Item 68 replay files. The cortex layer of Item 68 then learns from these events offline (place probes and test trials removed from its training).
- Step 2 (later, separate item): plasticity ON in rest (consolidation inside CA3) and the closed loop (cortex fill fed back). Not proposed now.

## Cost (one cpx62 wave, 5 seeds)
- Last waves: 1.10 h (Item 68 A), 1.13 h (Items 67, 67b), 1.57 h on the slow host (67e). Learning runs at about 7 s of wall time per simulated second (day 1: 117 s simulated in 821 s). Rest: 5 nights x 20 s = 100 s simulated = about 700 s = about 12 min more per job.
- Estimate: 1.10 to 1.57 h + 0.2 h = 1.3 to 1.8 h x 0.2452 EUR/h = **about 0.32 to 0.44 EUR**. Item 68 has 0.33 EUR left of its 0.60 cap, so a slow host could exceed it: a cap of 0.50 EUR is the safe ask (the owner's decision).

## Declared test lines I would use (set before any run)
- **Replay supply:** at least 4 replay events re-firing >= 50% of the core (the 68e rule) for bite and for danger on >= 4 of 5 seeds.
- **Gap fill:** cortex trained on rest replay only: gain over the gated recall >= +0.10 AND strict >= 0.88 on >= 4 of 5 seeds.
- **Guard:** G2 with the fill, 10 of 10 memory-seeds <= 1.25 (the guard unchanged).
- **No new wrong-place firing during replay:** no replay event re-fires >= 50% of a test memory's core while the rest bias came from a day with no visit to that memory's place (replay of the wrong place), and the tests themselves stay bit-identical (state restored).
- **No runaway:** no burst with more than 30% of CA3 active, and the rest-time CA3 rate below 2x the waking rate.

## Predictions (mine, before any number)
| # | Prediction | P |
|---|---|---|
| 1 | identity (learning and tests bit-identical to wave 3) | 0.90 |
| 2 | replay supply line met | 0.40 |
| 3 | gap-fill line met | 0.30 |
| 4 | guard 10 of 10 | 0.70 |
| 5 | a runaway burst (> 30% of CA3) on some seed | 0.30 |

## Main risks
- **Runaway replay:** with external input off and recurrent gain up, the strongest group may ignite again and again or spread (the 30% and 2x-rate lines catch it; the copy-and-restore design keeps it from damaging learning).
- **Replay of the wrong place / one memory dominating:** the large bite and danger cores (228 and 309 cells) may win every burst, so neutral memories get none, and overlapping groups (danger and sleep share place 1) may co-ignite.
- **The trace constant k** is a new number; it is pinned to F0555 (4% of CA3) before any run, but the right size is not measured anywhere in the library.
- **Two claims are TO VERIFY** (low acetylcholine in rest; salient memories replayed more); they would go through the fact library before a declaration.
