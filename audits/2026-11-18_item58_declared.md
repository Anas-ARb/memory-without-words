# Item 58 (reviewer APPROVED 18 Nov 22:05 PC; S0 and S1 PC 0 EUR; S2 one cpx62, at most 8 jobs, hard cap 0.50 EUR): per-cell heterosynaptic budget on incoming CA3 recurrent weight, in the se arm. Declared before any build

Written 2026-11-18 (PC clock, see AGENT_LOG). Source of the piece: audits/2026-11-13_missing_pieces_research.md, "Recommended first piece". Sources: Field 2020 (F0375, VERIFIED: the largest unpaired inputs fall by 21.7 +- 4.1% when others are potentiated); Rolls 2013 (VERIFIED: heterosynaptic LTD is needed for efficient storage in CA3-type nets).

## (1) Does the existing sum normalisation already act on the CA3 recurrent set? YES (on paper and in data)
- Code: cpm/circuit.py `homeostasis()` calls `_scale` (numba helper, Python side, not the kernel) after EVERY plastic run (a0/lean.py line 181, `if plastic: self.homeostasis()`). For every plastic set, set 3 (CA3 -> CA3) included, each CA3 cell's incoming plastic sum moves half way (scale_rate 0.5) toward its fixed start sum (`target`, set once at build), by ONE multiplicative factor on all of that cell's incoming weights of the set: f = 1 + 0.5 (target / current - 1), then clipped to [0, wcap].
- Data, se day 5 on w1170 s117 (47c): 456 set-3 inputs per CA3 cell (median); incoming set-3 sum / start sum median 1.0000. 755 cells hold raised synapses (w >= 5 x w_start): median 3, max 19 per cell; raised weight is at most 36% of one cell's sum. L1: 709 cells, median 2, max 14, max share 31%.
- So the budget "a cell's total incoming recurrent weight cannot exceed its pre-se level plus a margin" is ALREADY in the model, with margin 0, enforced after every plastic run. Adding it as a second rule would change nothing.
- What the existing rule does NOT do is where the cut lands: it shrinks ALL inputs of the cell by the same factor, the raised (paired) ones included. Field 2020 measured the cut on the UNPAIRED inputs. Following the research report's own instruction ("change what it conserves instead of adding a second rule"), Item 58 changes only that: the same amount is removed, from the unpaired inputs first.

## The change (flag `--hb`, file tag `_hb`; Python only, no kernel change; flag off bit-identical)
- Applies to set 3 only, and only when a cell is ABOVE its target (current > target). Below target, and for every other set, the existing rule runs unchanged.
- Paired = a set-3 synapse whose weight rose since the previous homeostasis call (any raise: STDP or the se/binary rule). Unpaired = all others of that cell. [MODEL-ASSUMPTION: "paired" as "potentiated since the last call"; Field paired = stimulated during induction.]
- Amount removed: R = 0.5 x (current - target), exactly what the existing rule removes (the conserved sum and its time course are unchanged).
- Where: the unpaired inputs of the cell take R by one factor f_u = 1 - R / U (U = their sum), floored at f_u >= 1 - 0.217 per call (Field 2020's -21.7%). [MODEL-ASSUMPTION: the floor per call.] Any rest R - 0.217 U is removed the old way (one factor on all inputs of the cell). Clip to [0, wcap] as before.

## (3) Sizes on paper against the learning rule's weight range (the lesson of Items 53 and 55)
- The cell sum is the same as under the existing rule after every call, so the total recurrent drive per cell cannot grow; there is no single-synapse route to a runaway like Item 53's (no threshold is involved).
- One raise takes a synapse from about 1 to at most 12 x w_start: +11 units on a sum of 456 units = +2.4%. R = 0.5 x 2.4% = 1.2% of the sum, taken from U (about 455 units): f_u = 1 - 0.012 = 0.988. The floor (0.783) binds only when R > 0.217 U, i.e. an excess over 43% of the sum in one call: about 0.43 x 456 / 11 = 18 raises on one cell at once. The most raised on any cell over all 5 days is 19, so the floor almost never binds.
- What it changes: raised synapses stop being shrunk. In se day 5 the raised weights sit at a median 10.55 x w_start (cap 12; only 2 of 2858 at the cap), so they have been shrunk by the uniform factor. Under `--hb` they should sit nearer the cap (up to +14%), and the unpaired inputs of those cells lower by the same total.
- Paper expectation, stated before any run: stronger raised core-to-core links is the direction Item 49 tied to the danger leak (se gives the danger core about 41% more strong core-to-core synapses). So `--hb` may RAISE the danger G2 rather than lower it. The non-core inputs onto core cells fall, which works the other way. On paper the first effect is direct and the second is spread over about 450 inputs, so I expect G2 to rise slightly.

## Stages (each stops on failure; no retune)
- **S0 (0 EUR, PC):** self-test on a synthetic cell (sum after the call equals the old rule's to 1e-12; paired weights untouched when the floor does not bind; floor respected); 1% L1 and 1% se with the flag off bit-identical to the pre-change code (arrays); 1% se + hb clean.
- **S1 (0 EUR, PC; if PC memory is short, one job on a cpx62 inside the S2 cap):** se + hb on w1170 s117, scored against the old IL (results/w2_cloud/results/w2, the IL that se and L1 were scored against; IL has no raises, so `--hb` would not change it) and the old L1 / se. Stop lines (reviewer): recruited < 0.40, strict < 0.88, danger G2 > 1.4. Note: se alone on this seed had danger 1.476, already over 1.4.
- **S2 (only if S1 passes; one cpx62, at most 8 jobs, about 0.35 EUR, hard cap 0.50):** se + hb on the other 8 seeds of the 47c set (w1001 s119, s125, s126, s127, s128; w1170 s116, s119, s120). Early-look tripwires as before (day-3 CA3 ratio < 0.60 on w1001 s127; first finished job recruited < 0.40 or strict < 0.88; danger G2 > 1.4 on w1170 s119 or w1001 s128). The g1 control (w1001 s127, se args with --cf g1 --ref-arm g66d50, + hb) runs on the PC after S2, 0 EUR (it is the 9th job; the server cap allows 8).

## Lines on the 9 seeds (report's pass lines; reference = L1 of the same seed, the 45c/47a references)
- recall: recruited up over the reference by > 2 SE (paired) AND by >= +0.08 on the mean AND up on >= 7 of 9 seeds. [MODEL-ASSUMPTION for the +0.08] (se alone: +0.130 +- 0.015, 9 of 9.)
- G2 <= 1.25 on >= 15 of 18 memory-seeds (se alone: 12 of 18; L1: 18 of 18).
- strict >= 0.90 (mean over the 9).
- CA3 day-5 rate within +-5% of the reference (mean ratio).
- CA3i day-5 ratio to the reference in [0.5, 2].
- G1 in range on 18 of 18.
- g1 control (w1001 s127) recruited <= 0.10.
- PASS = all seven. If G2 passes only by losing most of se's recall gain, it is reported as the Item 48 trade-off, not a pass.

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | S0 passes | 0.85 |
| 2 | S1 passes the stop lines (recruited >= 0.40, strict >= 0.88, danger G2 <= 1.4) | 0.15 |
| 3 | se + hb s117 danger G2 above se's 1.476 | 0.60 |
| 4 | se + hb s117 median raised weight above se's 10.55 x w_start | 0.85 |
| 5 | Given S2 runs: all seven lines pass | 0.05 |
