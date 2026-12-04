# Item 69 report (stopped at the PC smoke test, as declared): identity PASSES; the disinhibited rest gives NO bursts (max 1.6% of CA3 in any 100 ms bin; a burst needs > 10%). No cloud run, no constant changed. 0 EUR

Written 2026-11-20 10:54 PC clock. Declaration audits/2026-11-20_item69_declared.md (7d16a4e). Code: a0/rest69.py, flag --cortex-rest (d45 hook after each night's sleep, d47 flag). The cortex module was not built yet: the declared order stops before it when the smoke shows no bursts.
TODAY (20 Nov) 0.27 EUR (Item 68), CUMULATIVE about 20.04 EUR; Item 69 spend 0 of 0.60.

## Identity (PC, 1%, w1001 s119, wave 3 flags + --save-replay, with vs without --cortex-rest): PASS
- All 30 keep arrays equal; the run json and keep json equal; in the result json only the stored file name of the per-cell file differs (the tag gains _crs) plus wall time: the same kind of difference as the world_dir path, ruled harmless before. Learning and tests unchanged.

## Smoke (PC, 40%, one lived day as every scaled smoke, 480 s wall)
| run | rest spikes (20 s) | CA3 rate in rest | largest share of CA3 active in a 100 ms bin |
|---|---|---|---|
| 1% | 7,809 | 0.049 Hz | 0.016 |
| 40% | 7,887 | 0.049 Hz | 0.016 |
- The kicks alone (0.1 Hz x 8,000 cells x 20 s = 16,000 kick onsets, each a 2 ms push) give about this many spikes: the rest shows no recurrent spread, i.e. no replay. Line 4 (no runaway) holds trivially; the smoke condition "rest produces bursts" fails. For comparison, the circuit's own sleep on the full Item 68 A run (5 days) peaks at 5% (bite) and 31% once (danger).
- Limits of this smoke: scaled runs live only one day, so the rest follows night 1, before most learning; a full-size day-5 state does not exist on disk (no saved state; a0/ckpt is off unless asked), so the trained-state case is untested.

## Declared stop applied
- "If the smoke test shows runaway or no bursts: STOP and report to the reviewer; no cloud and no constant changed after seeing it, except as a new declared item." Applied. Nothing else run.

## Options for the reviewer and owner (not started; each would be a new declared item)
1. Test rest on a trained state: one cloud job with NEURA_SAVE_STATE=5 (saves the day-5 state; exact resume is already supported and checked), then rest variants on the PC from that state at 0 EUR. About one cpx62 hour = about 0.25 to 0.30 EUR (a single job pays for the whole server hour).
2. Run the declared wave anyway, to see whether 5 nights of learning produce bursts at full size (about 0.39 to 0.56 EUR); the smoke rule says not to.
3. A different burst source (stronger kicks, a lower inhibition scale than P3's 0.3, or P1's 0.1 Hz input as real synaptic input rather than a 2 ms push): a new declared change, ideally tested via option 1.
