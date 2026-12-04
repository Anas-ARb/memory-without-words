# Item 52 (agent, under the owner's standing rule (3) of 13 Nov): an NMDA-like coincidence term on CA3 recurrent input. Declared before any code or run

Written 2026-11-13 (PC clock, see AGENT_LOG).
- **Authority:** owner decision 13 Nov (3): "everything needed to prove the theory is to be built ... when (a) a source or study supports it and (b) it is declared first. Do not wait to ask."
- **Why this piece:**
  - Item 50 ranked it 2nd. Its rank 1 (a per-cell budget on incoming CA3 weight) already exists: the daily homeostasis holds each CA3 cell's incoming set-3 sum at 1.000 of its start value (measured, L1 and se).
  - Item 49 named spread excitability of the danger core. Under se that core gains +41% strong core -> core synapses.
  - The G2 probe drives the network with another place's input and NO memory cue. So the question is whether input that does not arrive together (scattered recurrent drive) can still ignite a dense core.
- **The guard is unchanged** (owner decision 13 Nov (1)).

## The piece and its numbers (all sourced; nothing tuned)
- CA3 recurrent synapses (set 3, the only CA3 -> CA3 set) are split into:
  - an AMPA part (linear, always on);
  - an NMDA part that passes only when the recurrent input arriving together is large.
- **NMDA share of recurrent current: 0.275.** F0772, Nakazawa 2002 Science, C/A -> CA3, 27.5 +- 3%, VERIFIED.
- **Threshold:** coincident recurrent input that would give 5 mV of linear depolarisation. F1331/F1332 (VERIFIED): CA3 thin-dendrite NMDA supralinearity appears at 5 to 8 mV expected (20 to 40 inputs in 6 to 12 ms).
  - Our PSP is 0.162 mV per weight unit (project fact, owner 2026-11-08). 5 / 0.162 = **30.9 weight units** in the recurrent current, which decays with tau_e = 5 ms. That is about 10 inputs at w_start 2.98, matching Guzman's about 10 (F0125, NOT VERIFIED; it is not used for the number).
- **Above threshold:** total recurrent drive = 1.75 x linear (midpoint of F1331's +50 to +100% over linear).
- **Below threshold:** total recurrent drive = 0.725 x linear (the NMDA part blocked).
- **Rule, per CA3 cell per 0.25 ms step:**
  - Ir accumulates set-3 input and decays like Ie;
  - drive = Ie + Ir x (1.75 if Ir >= 30.9 else 0.725) - Ii.
- **Implementation:**
  - a new generated kernel a0/kernel_nmda.py (from kernel_lean by text substitution, as lean_gen does), used only with `--nmda`;
  - Ir is kept in snapshot and restore. Exact noise stream only (zig refused).
- **Flag off: the old kernel_lean runs unchanged,** so the run is bit-identical by construction. It is checked anyway at 1%.
- **This is a model and kernel change:** a new arm, not a retune. No value is tuned on results.

## Checks (0 EUR, PC)
1. Generated kernel: the text substitutions each apply exactly once; the kernel compiles.
2. Flag off, 1%: bit-identical to 47b's 1% reference (a0.bitid_cmp).
3. Flag on, 1%: runs clean, differs, file tag `_nm`.

## Pilot (0 EUR, PC, 3 jobs at once, PC limit 3, needs >= 4 GB free and no DD2 or AION2)
- w1170 s117, full scale, 5 days:
  - IL + nm: `--kind r6a --trigger d36a --cf g66 --world 1170 --days 5 --rp --iltd --pc1 --nmda`;
  - L1 + nm (the L1 arguments + `--nmda`);
  - se + nm (L1 + `--dg-gate hard:p5:g6:se --nmda`).
- **Reported:**
  - G2 bite and danger, against IL + nm (main) and against the old IL;
  - recruited, strict, CA3 day-5 rate, set against L1 (0.504, G2 danger 1.04) and se (0.551 in 47c, danger 1.48) on the same seed.
- **Pilot lines (decide whether to ask for a paid wave):**
  - P1: L1 + nm G2 <= 1.25 on both memories (the reference stays inside its own guard);
  - P2: se + nm danger G2 <= 1.25 (the leak that every se variant had on this seed is closed);
  - P3: se + nm recruited >= L1 + nm recruited + 0.05, and strict >= 0.90 (se still buys recall);
  - P4: CA3 day-5 rate within 0.5 to 2 x the old L1 (no collapse or runaway).
- **If P1 to P4 pass:** a 7-seed wave is proposed with its cap in OWNER_QUEUE, for the reviewer. Jobs IL + nm, L1 + nm and se + nm per seed (21 jobs, 2 cpx62, about 1.2 h, about 0.6 EUR). Not launched without a queue cap.
- **If any fails:** report, with what the failing line says about the piece. No retune.

## Time
- Kernel build and checks about 30 min.
- Pilot: 3 full jobs on the PC, about 60 to 90 min each in parallel. The 47d PC job took about the server time.

## Predictions (Brier after the pilot)

| # | Prediction | P |
|---|---|---|
| 1 | Checks 1 to 3 pass first time | 0.60 |
| 2 | P4 no collapse or runaway | 0.70 |
| 3 | P1 L1 + nm guard holds | 0.70 |
| 4 | P2 se + nm s117 danger <= 1.25 | 0.35 |
| 5 | P3 se + nm still buys recall | 0.50 |
| 6 | P1 to P4 all pass | 0.20 |
