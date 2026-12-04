# Item 27b follow-up (i27f): the recall jobs cut by the i27 money cap

Declared 2026-11-10 01:35, before launch. Part of Item 27b (audits/2026-11-09_item27_declared.md); same commands, same predictions.

## Why
The i27 wave ran 480 min and hit the jobkit money cap (2.0 EUR) at 01:21. Phase 1 (42 full runs) finished at 01:05 with
0 tracebacks; phase 2a (flag-off resume identity on seed 115) PASSED at 01:16 (K6 and K5, 277 of 277 items identical). Phase 2
(64 resumed recall jobs, line 8) started 01:16 and was cut.

The 16 day-5 states (8 seeds x K6/K5, 1.2 GB each) survived. The i27 script's EXIT trap deletes states, so at 01:23 they were
hard-linked to /srv/PP/i27_states (no running script edited). They travel in the neura-1 snapshot.

## What runs
- 64 jobs: recall P and C, for bite and danger, on K6 and K5, seeds 115 to 122.
- Each job resumes from its kept day-5 state. Commands are those of a0/i27_cloud.sh phase 2.
- Script: a0/i27f_cloud.sh. Launcher: neura-cloud/run_i27f.sh. Chain: run_i27f_chain.sh, which starts after Item 29 (one server at a time).
- The script runs a 1% save-and-resume smoke on the server first. A 1% smoke from a clean export runs on the PC before boot.
- States are deleted only after a clean finish: 64 keep files and no traceback. No EXIT trap deletes them.

## Time and cost
- One resumed job runs in about 10 min alone. Measured on i27 phase 2a: o6 595 s, o5 614 s.
- Running 12 at once is slower. In i27, 11 jobs at once gave 21.6 min per day against 17.4 at 7 to 9 at once (x 1.24). So a job in the wave takes about 10 x 1.24 = 12.4 min, rounded up to 13.
- Rounds: 64 / 12 = 5.3, so 6 rounds. 6 x 13 = 78 min.
- Overhead: boot, venv, guard and smoke about 15 min; pull home about 5 min (no states come home).
- Total about 98 min, say 100 min. Cost: 100 / 60 x 0.2452 EUR/h = 0.41 EUR. Cap 2 EUR, limit 130 min.

## Scoring
Line 8 as declared in Item 27b, per arm (K6, K5): P against C, for bite and danger, seeds 115 to 122.

## Amendment 2026-11-10 02:15: attempt 1 failed, attempt 2 (i27g) uses the i27 code
- **What failed:** every resumed job in i27f refused to start with "state has 14 slots with no place in the rebuilt run" (the attr 'schedule' closures).
- **Why:** the day-5 states were saved by the i27 code (commit 48f87ad9). i27f shipped HEAD (2bc58a9), where a0/dgt.py carries Item 29's mixed-rule variables. This changes the closure layout the checkpoint restores.
- **What was not lost:** i27's own phase-2 recalls, on 48f87ad9, resumed fine before the cap. The states are kept (the script deletes them only after a clean finish).
- **Attempt 2:** neura-cloud/run_i27g.sh ships commit 48f87ad9, the exact code that saved the states and ran i27's phase 1 and 2a, plus a0/i27f_cloud.sh from HEAD. It has the same 64 jobs, same time and cost estimate (about 100 min, about 0.41 EUR) and its own 2 EUR cap. Its 1% smoke runs from a clean export of 48f87ad9.
- **Cost of attempt 1:** about 25 min of server time, about 0.1 EUR. The exact figure goes in the WAVE END line.
- **Order:** the run_i27g_chain.sh chain waits for i27f's exit and then runs i27g, followed by Item 29. run_i29_chain2.sh was stopped before anything launched.
- **Lesson:** a resume needs the same code that saved the state. A later commit that changes any closure in the run breaks the restore, even when the flag-off behaviour is identical.
