# Item 53 (agent, owner standing rule (3)): branch-level coincidence in CA3 (dendritic branch spikes), from the 2026-11-05 design. Declared before any code

Written 2026-11-13 (PC clock, see AGENT_LOG).
- **Why:** Item 52 showed that an NMDA nonlinearity on a point cell runs away (CA3 x37 on day 1). In the sources the nonlinearity is per thin branch (F1331/F1332: 20 to 40 inputs in 6 to 12 ms on one branch).
- The design for exactly that piece exists: audits/2026-11-05_dendritic_design_proposal.md, sections 1 to 5. It was shelved on 5 Nov because a 50% cue gives at best a near-threshold branch (a completion argument).
- Its section 4 (specificity) is the property the guard needs. Off place, own-core contacts almost never coincide on a branch: about 0.004 contacts in 5 ms against a threshold of 10. Non-core place inputs give about 0.1 coincident per branch.
- **The guard is unchanged.**

## The piece (numbers from the 2026-11-05 design, not re-chosen)
- **Branches:** B branches per CA3 pyramidal cell, B = 20 (design section 1). Each set-3 synapse is placed on one branch, at random, fixed at build (the design's random placement; section 3 shows capture does not create clusters).
- **Branch spike:**
  - when the summed set-3 drive on one branch, in units of w_start, exceeds theta_b = 10 within a 5 ms window (design section 2);
  - effect: a somatic boost after 2.7 ms (Jahnke), then a 5 ms branch refractory period.
- **Boost size:** the design's open choice, fixed now before any run. One branch spike gives about one extra somatic spike (F1443, as the design proposes). It is set once from the cell's threshold gap (v_th - v_rest) with a pulse of that size. No fitting on results.
- **Linear recurrent input stays as it is.** The branch spike is added on top. This is the difference from Item 52, which replaced the linear drive.

## Staging (each stage stops on failure; no retune)
- **S0 build (0 EUR, PC):**
  - a generated kernel (from kernel_lean, as a0/nmda_gen.py does) with per-branch accumulators (8000 x 20) and a branch refractory period, flag `--dend`;
  - flag off bit-identical (1%);
  - flag on: 1% clean, plus a day-1 rate check against flag off within 0.5 to 2 x (the Item 52 failure line, now first).
- **S1 pilot (0 EUR, PC, 3 jobs):**
  - w1170 s117: IL + dend, L1 + dend, se + dend;
  - lines as Item 52 P1 to P4 (L1 + dend guard holds; se + dend danger <= 1.25; se still buys recall >= +0.05 with strict >= 0.90; CA3 day-5 within 0.5 to 2 x).
- **S2 (paid; needs a cap in OWNER_QUEUE):** only if S1 passes. 7 seeds x (IL, L1, se) + dend = 21 jobs, two cpx62, about 1.2 h, about 0.6 EUR.

## Predictions

| # | Prediction | P |
|---|---|---|
| 1 | S0 passes (identity and no runaway) | 0.50 |
| 2 | S1 P1 to P4 all pass, given S0 | 0.20 |
| 3 | Branch spikes are rare off place (< 1 per core cell per probe) in S1 | 0.60 |
