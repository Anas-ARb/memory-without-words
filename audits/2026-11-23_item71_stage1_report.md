# Item 71 Stage 1 report (PC, 0 EUR): the day-5 states cannot be resumed to day 10 (refused by design), so Stage 2 needs straight 10-day runs; cost estimate 0.62 to 0.75 EUR for gate + control on 3 seeds. Two build questions for the reviewer before Stage 2

Written 2026-11-23 PC clock. Script a0/i71s1_pc.sh. Logs results/i71s1/.

## What ran
- g2 after day 5 at the same place, from the world files (no circuit): w1170 bite@4 place: talk:nell day 6, meal day 10; w1170 danger@1 place: sale day 8; w1001 bite@4 place: danger day 8, sale day 10; w1001 danger@1 place: meal day 7, sleep / sale / talk:nell days 8 to 10. **Confirmed: a changed version exists at both test places in both worlds by day 10.**
- 1% resume check (A, B, C): **not possible**. A 1% job runs a 1-day smoke and saves no state (a0/d45.py line 376: days = 1 if scale != 1.0), so B saved nothing and C had nothing to load; I stopped C (own PIDs). My design error, no result lost (1% smokes, seconds).
- Full-scale resume D (w1170 s117 day-5 state to day 10): **refused at load** (7 s): "state holds a memory-gate window closure: resume only at the last lived day" (a0/ckpt.py, Item 13 line 8 rule). The saved states can only finish day 5; they cannot live days 6 to 10. Not worked around (it is a declared safety rule).

## Consequence and cost (from measured cloud timings)
- Stage 2 needs straight 10-day runs. Item 68 A jobs (same command, cpx62, 5 at once): day 5 reached at 3276 to 3563 s; the later days run 550 to 1150 s each and rise. Estimate per 10-day job: 3400 s + 5 days x 800 to 1000 s + tests about 600 s = 8000 to 9000 s = 2.2 to 2.5 h.
- Gate arm + control on 3 seeds = 6 jobs in one cpx62 round (the 8-job rule): about 2.3 to 2.8 h with boot and fetch, x 0.2452 = **0.56 to 0.69 EUR**, with margin **up to about 0.75 EUR**: under the reviewer's 0.80 for 3 seeds. With Item 70D (0.25 to 0.32 EUR) the total stays under the 1.30 hard stop (0.32 + 0.75 = 1.07).

## Two build points (decisions for the reviewer; nothing built)
1. **Recall of the changed version (M2):** cue30 tests only bite@4 and danger@1 (a0/cue30.py TEST); the neutral trials pick their own memories. Scoring U1 needs a cued recall of M2 = (g2, P) after day 10. Proposal: an off-by-default harness flag adding M2 cue trials at the same place (same cue rule, f 0.3/0.5/0.7, 2 reps), with flag off bit-identical to the Item 68 A command at 1%. Which g2 per test place: the first g2 after day 5 (w1170: talk:nell@4 day 6, sale@1 day 8; w1001: danger@4 day 8, meal@1 day 7)? Note w1001's g2 at place 4 is danger, a salient event.
2. **Control (same days, no g2):** needs a world variant without those g2 events after day 5 (an input change for the control arm only, off by default). Alternative with no input change: control = the same run's M1 at day 5 versus day 10 is not possible (no day-5 resume, and the tests run once at the end); so a second run is needed either way.
- Seeds: w1170 s117, s119 (the states exist but cannot be used), plus one w1001 seed (s127 or s128) so both worlds are in.

## Predictions
None scored here (Stage 1 is a smoke). Item 71 plan predictions 1 to 7 stay as declared for Stage 2.

## Cost
0 EUR. TODAY (23 Nov) 0 so far (Item 70D wave running, about 0.25 to 0.32 EUR), CUMULATIVE about 20.62 EUR before it.
