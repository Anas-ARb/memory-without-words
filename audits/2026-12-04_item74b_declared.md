# Item 74 Step 1 + (b) (owner 4 Dec: Step 1 approved, cap 0.70; (b) approved as a switch test, off by default, cap 0.85; envelope 2.0, hard stop 1.80; 2A on hold): one cloud wave, declared before any number

Written 2026-12-04 PC clock. Plan audits/2026-12-04_research_plan.md; reasons in audits/2026-12-04_item74a_report.md (bite: fringe growth with inhibition falling 9 to 14%) and audits/2026-12-04_item74c_report.md (bite re-experienced after day 5, danger not).

## Brain-way lines
1. Region: CA3 interneuron-to-CA3 (PV-like) inhibitory synapses and their coincidence iLTD (our IL rule, after Udakis 2020).
2. Separate module: none new; (b) is a switch on the existing IL rule (env `NEURA_IL_STOP_DAY`, unset by default, code path unchanged when unset).
3. If missing / switched: with the switch on, iLTD stops lowering inhibition after lived day 5; the 6-day restore keeps running.
4. Not 100%: the test measures recall precision, recall and the guard; nothing is forced.
5. Connections, not scripts: a day-based stop IS a scripted cut. It is a DIAGNOSTIC to test the cause, not a design; a brain-like version (for example iLTD that saturates or needs novelty) would be its own declared item.

## Jobs (one cpx62, 6 jobs at once, 10 lived days each)
- Step 1, IL reference at day 10 (the 5-day reference command with `--days 10`): `a0.d47 job --kind r6a --trigger d36a --cf g66 --world W --days 10 --rp --iltd --pc1 --seed S`, for (1170, 117), (1170, 119), (1001, 128). Output `results/i74b/ilref_<w>_<s>`.
- (b) switch on: the Item 71 control arm exactly (`NEURA_M2=control`, L1 + `--days 10` + two-feature gate + `--save-replay`) with `NEURA_IL_STOP_DAY=5`, same three seeds. Output `results/i74b/il5_<w>_<s>`.
- Switch off = the existing Item 71 control runs (`results/i71s2_cloud/.../c_*`), shipped to the server. Valid because the code with the switch unset is unchanged; checked by the pre-launch gate.

## Pre-launch gate (clean export, 1% scale, on the server)
- Flag-off L1 at 1% bit-identical to the 47b 1% reference (as in Item 71; only the world_dir path may differ).
- Switch-on smoke at 1% with `NEURA_IL_STOP_DAY=0` (1 lived day, so the skip path is active): no traceback and `stop_day` 0 recorded in the iltd summary; `skipped_windows` reported (it can be 0 if no plateau window falls in the 1% day, so it is not a gate).
- No tripwire (the old one cannot parse 10-day names). Stops only on stall or the money cap.

## Scoring (a0/score74b.py, written before any output; runs on the server after the wave)
- Step 1: median core_Q at f = 0 per memory (bite, danger) of the day-10 IL reference, beside the 5-day reference.
- Item 71 re-read: G2 at day 10 (control and test arms) against the day-10 reference.
- (b), per seed, switch on vs off (control): recruited and strict for bite and danger (Items 68 to 71 rules), G2 against the day-10 reference, wrong cells per trial, and inhibition (set 4) onto the core (as in Step 0a).

## Lines for (b) (declared now; Step 1 is a reference and has no pass line)
- L1 precision: bite strict with the switch on >= off + 0.03 on >= 2 of 3 seeds.
- L2 recall kept: bite recruited on >= off - 0.03 on 3 of 3.
- L3 guard (reviewer ruling 4 Dec): every G2 (bite, danger) <= 1.25 against the unchanged day-10 IL reference from Step 1; line not moved.
- **"Supported"** = L1 and L2 and L3. Danger is reported separately (it has no plateaus at its place after day 4, so little change is expected).
- Mechanism check M: inhibition onto the bite core at day 10 higher with the switch on, 3 of 3 (if this fails, the switch did not act and L1 to L3 are not read as a test of the cause).

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | M: inhibition onto the bite core higher with the switch on, 3 of 3 | 0.85 |
| 2 | bite wrong cells per trial lower with the switch on, 3 of 3 | 0.55 |
| 3 | L1 holds | 0.45 |
| 4 | L2 holds | 0.70 |
| 5 | L3 holds (all G2 <= 1.25 vs the day-10 reference) | 0.35 |
| 6 | "supported" | 0.25 |
| 7 | Step 1: bite IL median core_Q at day 10 > at day 5 on 3 of 3 | 0.60 |
| 8 | Item 71 control, read against the day-10 reference: bite G2 <= 1.25 on >= 2 of 3 | 0.45 |

## Time and cost
Item 71 Stage 2 (6 jobs, 10 days, same server type) took 2.60 h of server time = 0.64 EUR. Expected: 2.4 to 2.8 h + 15 min gate = 2.65 to 3.05 h x 0.2452 = 0.65 to 0.75 EUR. A slow host (1.38x seen in Item 67) gives about 3.9 h = 0.96 EUR. Wave cap **1.00 EUR** (JOB_CAP_EUR), under the two approved caps combined (0.70 + 0.85 = 1.55). Envelope: 0.03 spent (Step 0a) + at most 1.00 = 1.03 of 2.0 (hard stop 1.80). TODAY 0.03, CUMULATIVE about 21.63 EUR.
