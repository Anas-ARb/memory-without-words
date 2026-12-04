# Item 69b (reviewer 20 Nov 16:05 + owner answer "Save trained state"): save the trained day-5 state on the cloud (2 dev seeds), then Rung 1 on the PC. Cloud part declared here before any full-size number; the PC Rung 1 gets its own declaration (2026-11-20_item69b_rung1_declared.md) before any run

Written 2026-11-20 16:29 PC clock. This file replaces my earlier 16:29 draft (5 seeds, cap 0.45, fixed variants), which was written before I had read the reviewer's 16:05 section (my file watch had been stopped by the PC memory reaper); the reviewer's text governs. No number had been seen.

## Cloud (one cpx62 server)
- TWO jobs, development seeds only: w1170 s117 and w1170 s119 (s120, s128, s127 stay held out for the final wave). The Item 68 A command exactly (wave 3 flags + --save-replay) plus NEURA_SAVE_STATE=5 (a0/ckpt: the full state right after lived day 5, which includes night 5's sleep, before the guard probes; exact resume already checked). No --cortex-rest on the cloud.
- Check: every keep array and the result json equal Item 68 A for these seeds (saving changes nothing).
- State files about 1.2 GB each (measured at 1%: 1,199,180,093 bytes), fetched with the results.
- **Hard cap 0.35 EUR** (estimate 1.1 to 1.4 h x 0.2452 = 0.27 to 0.34 EUR); projection check after the first units; if the projection passes 0.35, stop and report. Tripwire only recruited < 0.40. Server deleted; Hetzner list checked. Item 69 total after this about 0.30 of 0.60.

## Prediction
| # | Prediction | P |
|---|---|---|
| 1 | saving changes nothing (identity with Item 68 A, both seeds) | 0.95 |
