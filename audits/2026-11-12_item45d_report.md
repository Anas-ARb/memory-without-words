# Item 45d report: CA3 lateral learned inhibition

Written 2026-11-12 12:58 (PC clock). Declared in audits/ca3_lateral_inhibition_design_note.md (06:51, before any run). Commit d4e6e27.

## Verdict: STAGE FAIL (tripwire). Learned CA3 inhibition (window rules) is CLOSED as a documented limit. Flag OFF.
- **Gate:** passed the first time (identity and the 1% checks for A and B).
- **Tripwire T1 fired at 08:00:** arm A, job L1 s119, CA3 day-3 rate 0.186 Hz vs the reference 0.344 Hz, so 0.186 / 0.344 = **0.54 < 0.60** (OUT).
  - The lateral rule with the floor did not stop the CA3 collapse seen in 45c. 45c was 0.40 on the same check, so this is less severe but still under the declared line.
- **Arm B was never measured.** Its first job (B L1 s119) was killed at day 2 by the stop, before its day-3 check. Under the declaration, every line not measured counts as not passed.
- **No line (G4, S2, S3, S5, K, L0, S4) is scored for either arm.** No arm reached day 5.
- **Not done (conservative):**
  - The partial day 1 to 3 logs are not used for any line.
  - B is not re-run alone, because that would be a new paid item.

## Incident: the wave did not stop (0.50 EUR wasted)
- **What happened:**
  - The watcher killed round 1 at 08:00, but the wave queue (a0/wave_lib.sh run_wave) never checked TRIP_STOP and started rounds 2 and 3.
  - The launcher logged "stalled job" every minute from 08:27 but took no action.
  - Found at 10:01. The agent killed all jobs and the server was deleted at 10:05.
- **Cost:**
  - Total: 3.18 h x 0.2452 = **0.78 EUR** (declared 0.73; cap 2: IN).
  - Wasted after the tripwire: about 2.05 h x 0.2452 = **0.50 EUR**.
  - Session total: 14.40 + 0.78 = **15.18 EUR**.
- **Fixed (tested; commit 9bd86c7 plus neura-cloud):**
  - The queue stops on a stop file.
  - The launcher kills, fetches and takes the server down on a server stop file.
  - wave_alarm.sh wakes the agent on a stop, a 2-poll stall, or the projected finish + 30 min.
  - Memory rule saved.

## Brier (12 predictions; unmeasured = 0)

| # | Prediction | P | o | (P - o)^2 |
|---|---|---|---|---|
| 1 | Gate passes first time | 0.75 | 1 | 0.0625 |
| 2 | No tripwire fires | 0.50 | 0 | 0.2500 |
| 3 | A L0 | 0.70 | 0 | 0.4900 |
| 4 | B L0 | 0.60 | 0 | 0.3600 |
| 5 | A G4 | 0.35 | 0 | 0.1225 |
| 6 | B G4 | 0.45 | 0 | 0.2025 |
| 7 | A S2 | 0.45 | 0 | 0.2025 |
| 8 | B S2 | 0.35 | 0 | 0.1225 |
| 9 | A S5 | 0.55 | 0 | 0.3025 |
| 10 | B S5 | 0.65 | 0 | 0.4225 |
| 11 | K holds in one arm | 0.35 | 0 | 0.1225 |
| 12 | At least one arm passes | 0.10 | 0 | 0.0100 |

- Sum 2.67 / 12 = **Brier 0.223**. Most of this comes from lines that were never measured.

## What this closes
- **Tried and failed: three CA3 inhibition designs.**
  - 45c: learned E to I.
  - 45d A: learned E to I plus a lateral I to E rule with a floor. In both, CA3 activity collapses by day 3.
- **The documented state stays as in the combined check Part 1** (audits/2026-11-12_combined_check_part1_report.md). Part 1 is the whole combined check; there is no Part 2.
- **Nothing approved remains in the queue.** Waiting for the owner.
