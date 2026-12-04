# Item 47d: the ONE fix for 47c's place guard. se plus overlap depression (`hard:p5:g6:sd50`, reviewer candidate (c)). Declared before any run

Written 2026-11-13 (PC clock, see AGENT_LOG). Authority: "ITEM 47d APPROVED: ONE fix, run once (cap EUR 0.40), declared first". The se setting itself is not retuned; this is a new token.

## Choice among the reviewer's candidates (1), with the evidence (audits/2026-11-13_c3_place_spread_research.md)
- **(c) chosen: keep se and depress the strengthened synapses whose pre cell is tagged at another place.**
  - It targets "danger fires off-place" directly. A pre cell that is engram-active at another place is the bridge through which a cue there can drive this core.
  - It is the one rule found that matches CA3 in vivo data: Li 2024 symmetric BTSP depotentiates pairs whose plateaus are far apart. Our model never pairs across places, so nothing weakened those bridges.
- **(a) co-tag margin: not chosen.** No support was found. It changes who is paired, not the bridges or the core gain, so at best it gives a partial cut.
- **(b) place-tag agreement at the pre cells' place: not chosen.** The waiver already requires the pre cell to have plateaued for the same (group, place). An extra place test on the same pairs adds little; it does not touch bridges from other places.
- **Not combined.** My earlier own candidate (`shNN`, half-strength waiver raises) is not in the reviewer's list. It stays in the code, unused and never run on a server. Its plumbing check is reused below.

## The change (Python only: a0/dgt.py, a0/q6b.py; no kernel change)
- **New token `sdNN`:** the same waiver as `se`.
  - **Marked pairs:** in each plastic window at place P, a waiver-only pair q -> p (passes C1 and the same-engram waiver, NOT C2 under any group of the window) whose pre cell q plateaued, for any group, at a place other than P within TAU_P (one day).
  - **What happens to them:** a marked pair is not raised, and its weight goes to at most Wv x (1 - NN/100). `sd50` sets it to Wv x 0.5.
- **The depression size, 0.5, is the research start value** (option 2: "0.25 to 0.5 of the raise", a [guess]; Li's kernel values not reached). It is not tuned on any 47 result.
- **New hook `dep_fn` in q6b.py,** used only when the token is set. With it unset, flag-off and plain `se` are unchanged by inspection. The run.json gains a "depressed" count only under `sd`.
- **PC code checks before any paid run (0 EUR):**
  - **done:** `sh100` was bit-identical to `se` over 1 day at full scale (w1001 s119: 274 arrays, 5 windows, 2565 passes). This checks the shared waiver-only plumbing.
  - **now:** `se` rerun with the edited q6b.py must be bit-identical to the earlier `se` 1-day run, AND `sd50` must run clean, differ from `se`, and report depressed > 0.

## Wave (cap 0.40)

| Job | Where | Seeds |
|---|---|---|
| sd50 arm | server, 8 jobs at once (owner sizing rule: up to 8 on a cpx62) | w1001 119, 125, 126, 127, 128; w1170 116, 117, 119 |
| sd50 arm | PC, 1 job (DD2 closed, >= 4 GB free, PC limit 3 jobs) | w1170 120 |

- **Paired against** the same 9 L1 references as 47c. The model code for the reference args is unchanged, and the 1% gate re-checks it.
- **Pre-launch gate (clean export, 1%):** the reference is bit-identical to 47b's 1% smoke. The sd50 1% run is identical to 47b's se 1% run except the gate name (a0.arm_cmp; no windows at 1%).
- **Tripwires:**
  - as 47c: day-3 CA3 ratio < 0.60 on w1001 s127; first finished job recruited < 0.40 or strict < 0.88;
  - **reviewer (3) early stop (a0.trip47d, tested on 47c and the reference):** when BOTH w1001 s119 and s128 have finished with danger G2 > 1.4, the wave stops.
  - The 8 jobs run in parallel and finish within minutes of each other, so this saves little. It is still in place.
- **The g1 control is not rerun.** It was quiet in 47b (0.053) and 47c (0.031), and the fix only removes or weakens raises.
- **Cost:**
  - setup 8 + gate 2 + jobs 60 + fetch 4 = 74 min = 1.23 h x 0.2452 = **0.30 EUR**;
  - JOB_CAP_EUR **0.40**. The PC job is 0 EUR.
- **Spend before:** TODAY (13 Nov) 0.54 EUR; CUMULATIVE about 16.65 EUR.

## Lines (unchanged from 47c, reviewer (2); 9 seeds, paired against the reference)

| # | Line | Pass |
|---|---|---|
| D1 | recruited diff (sd50 - ref) | > 2 SE AND up on >= 7 of 9 |
| D2 | mean strict | >= 0.90 |
| D3 | G2 core off-place / IL, 18 memory-seeds | <= 1.25 on >= 15 of 18. Every value above 1.25 is listed |
| D4 | world 1170 recruited (sd50), alone | >= 0.50 |
| K watch | CA3 d5 sd/ref - 1, and CA3i d5 ratio | within +-5%; CA3i in [0.5, 2] on every seed |

- **Reported beside:**
  - **recall kept:** (sd50 - ref) / (se - ref), per seed and mean;
  - G1, false_strict, gate counts, and the number of depressed synapses.
- **Decision:**
  - **D1 to D4 pass:** sd50 is written up as the candidate arm. Adopting it into the reference is the owner's or reviewer's decision.
  - **D3 fails:** stop gate work (reviewer (5)). Write ONE proposal for what the guard needs (likely inhibition or recall-side), 0 EUR.
  - **D1 fails while D3 passes:** report the trade-off; no further paid step without a queue entry.

## Predictions (Brier after scoring)

| # | Prediction | P |
|---|---|---|
| 1 | PC code checks pass (se identical after the q6b edit; sd50 differs, depressed > 0) | 0.85 |
| 2 | No tripwire or early stop | 0.75 |
| 3 | D1 | 0.70 |
| 4 | D2 | 0.75 |
| 5 | D3 (>= 15 of 18) | 0.40 |
| 6 | D4 | 0.50 |
| 7 | K watch | 0.90 |
| 8 | D1 to D4 all pass | 0.20 |
| 9 | Recall kept >= 0.5 of the se gain (mean) | 0.50 |
