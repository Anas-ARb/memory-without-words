# Item 64b (reviewer APPROVED 19 Nov ~10:40; same flag --rmode, no new model change; cloud; within the Item 64 cap 1.00 EUR): smaller G. Declared before the first run

Written 2026-11-19 10:2x PC clock. Item 64 so far 0.51 EUR. Same piece, measures and identity checks as audits/2026-11-19_item64_declared.md; only G changes. **The recall state is an oracle: an upper bound.**

## Runs
- G = 1.25 and G = 1.15, each on w1170 s117, w1170 s119, w1001 s128, w1001 s127: 8 jobs, one cpx62 (neura-1), one round (8 jobs fit a cpx62). Results results/i64b/g{G}/rm_{world}_{seed}.
- Expected about 1.1 h x 0.2452 = about 0.27 EUR (item total about 0.78). Wave job cap 0.45 EUR (item cap 1.00 - 0.51 spent - a 0.04 margin), so the item cannot pass 1.00.
- Tripwire: ONLY recruited < 0.40 on the first finished job (strict is scored, not a stop).
- If LINE S passes at some G: add w1170 s120 at that G (1 job, about 0.05 EUR, only if the item total stays under 1.00).
- Server deleted after the wave; Hetzner list checked empty.

## Lines (fixed now)
- **LINE S (per G): recruited >= L1 + 0.05 AND strict >= 0.88 on >= 3 of 4 seeds.** Reported per seed.
- Reported for each G and seed: recall gain, strict, G2 (a) (must equal L1), G2 (b) (state ON at wrong places, no cue; number only). The gain-strict-G curve is drawn with the G = 1.5 points of Item 64.

## Predictions (reviewer's)
| # | Prediction | P |
|---|---|---|
| 1 | some G in {1.25, 1.15} passes LINE S | 0.30 |
| 2 | mean recall gain at G = 1.25 >= half the mean gain at G = 1.5 (same 4 seeds) | 0.55 |
| 3 | strict at G = 1.25 >= 0.88 on >= 3 of 4 seeds | 0.35 |

## Addendum: brain-way lines (owner standing rule 19 Nov 10:33; written after the 64b launch at 10:22, before any 64b result; changes no line or prediction)
1. Region or system: the retrieval-state signal is attributed to cholinergic input to the hippocampus from the medial septum / diagonal band (basal forebrain). Carbachol (cholinergic agonist) suppresses CA3 recurrent EPSPs by 89% vs 40% for entorhinal input (Hasselmo and Schnell 1994 line, via the reviewer's 19 Nov literature note); low acetylcholine is linked to retrieval / consolidation states (Hasselmo theory). In the model the state is an oracle set by the test harness, not a modelled septum.
2. Separate module: yes in biology (septal / basal-forebrain neurons with their own firing and their own inputs). In this test it is NOT a module yet: only its effect on CA3 recurrent gain is imposed. A real trigger would need its own module.
3. When it is missing: NOT answered from the sources read so far (I have the slice effect and a theory, not a lesion result on retrieval). Question for the reviewer: what do septal lesions or cholinergic blockade do to retrieval itself, as opposed to encoding?
4. Not 100%: recall here is partial (0.70 to 0.87 at G = 1.5) and the extra recruits include non-memory cells (strict 0.81 to 0.86). The switch is uniform over all set-3 synapses, so it has no notion of salience; stronger, emotional or salient parts being kept better would need a separate salience input (amygdala-like), which this test does not have.
5. Connections, not scripts: the recall state is a gain on existing learned connections (nothing is added or decided per memory); but WHEN it is on is scripted by the harness (oracle). That timing is the part that would have to come from connections and learning in a real design.
