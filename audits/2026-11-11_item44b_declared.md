# Item 44b: CA2 stage, L1 5-day wave (neura-1, cap 2 EUR). Declared before running

Written 2026-11-11 23:10 (PC clock; first typed as 23:45, an estimate, corrected), before any 5-day CA2 run. Approved in OWNER_QUEUE ("ITEM 44 APPROVED", 44b). Design: audits/ca2_design_note.md sections 3 and 4. Build and checks: audits/2026-11-11_item44a_build.md.
Scripts: a0/i44b_cloud.sh (server), /d/PP/neura-cloud/run_i44b.sh (launcher). Scorers: a0/ca2_score.py (C1 to C6), a0/k44.py (K).

## Arms and jobs
- **Reference:** CA2 off, through the shipped path `python -m a0.d47 job` (the 44a identity showed a0.ca2 with the flag off is bit-identical to it).
- **CA2 on:** `python -m a0.ca2 --ca2 --ca2-g 0.5 job`. g = 0.5 was chosen by the 44a calibration rule before this declaration (CA2 3.22 Hz, target 3.7).
- **Common arguments (the L1 arm of Item 38):** `--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50`.
  - The Item 38 CA1-learn environment sub-flags are NOT set: they were candidates, not the reference.
- **Seeds:** world 1001 seeds 119, 125, 126, 127, 128; world 1170 seeds 116, 117, 119, 120. 9 seeds x 2 arms = 18 jobs.
- **At most 9 at once (conservative choice):**
  - Item 38 peaked at 2.27 GB per job. CA2 adds about 11% synapses, so about 2.5 GB per job, and 12 x 2.5 = 30 GB of 32 GB is too close.
  - 9 x 2.5 = 22.5 GB. 18 / 9 is still 2 rounds, so the wall time is the same as 12 + 6.
  - Each seed's two arms are started next to each other, so a pair runs in the same round.

## Pre-launch gate (server, same clean export, 1% scale for 5 days so the day 4 and 5 probes run)
1. **Identity:** a0.d47 against a0.ca2 with the flag off, 5 days at 1%, must be bit-identical (a0.bitid_cmp).
2. **CA2 on, 1%:** exit 0, no traceback, and ca2_rec.npz with non-empty intact, no_ec and no_ca2_ca1 probe arrays. This closes the 44a gap.
3. **Scorers:** a0.ca2_score and a0.k44 run on the smoke pair without an error. The k44 recall path cannot be tested on a 1-day run, because no memory cores exist after 1 day.
- Any failure: the wave does not start, the server comes down, and it is reported.

## Lines (mean +- SE over 9 seeds, 2 SE rules; measures as in a0/ca2_score.py, fixed here)
- **C1 (lived wake rate):** CA2 above CA1 AND above CA3, each paired difference > 2 SE.
- **C2 (drift):** same-place pairs on consecutive days, with the same event set: (CA1 r) minus (CA2 r) > 2 SE.
- **C3 (time over context), within CA2:** (same place, next day) r minus (other place, same day) r, mean + 2 SE < 0.10.
- **C4 (EC drive):** day 4 and 5 probes, CA2 spikes with EC and ELI to CA2 off over intact, mean + 2 SE <= 0.30.
- **C5 (CA1 place spared):**
  - CA1 place specificity = (same-place r) minus (other-place r) over the day 4 and 5 probes.
  - Pass: with CA2 to CA1 off minus intact, |mean| <= 2 SE, AND the specificity with CA2 off > 0 by 2 SE.
  - This is the revised measure. The note's "Item 38 CA1 place lines" need the CA1 recorder environment, which this wave does not set.
- **C6 (event identity):** lived pairs at the same place, same day, with different event sets: (1 - r) in CA2 minus (1 - r) in CA1 > 2 SE.
- **C7 (replay lead):** NOT measured in this build. Sleep replay is not recorded per cell for CA2. It counts as not passed.
- **K (no harm), defined here because "CA3 lines 1 to 5" has no earlier fixed definition:**
  - Paired CA2-on minus reference, per seed. Every measure must have |mean| <= 2 SE:
    - recruited, strict precision and false_strict (a0.mg12_eval at drive 0.75, as Item 38);
    - day 5 CA3 rate, day 5 DG rate, and day 5 CA3 theta-bin active fraction.
  - **Note:** with 6 measures at 2 SE, a no-effect arm fails K by chance about 1 - 0.95^6 = 26% of the time. Stated now; not corrected afterwards.
  - **Possible path for a real effect:** CA1 to CA1i to CA1r to EC5 to the event cells to CA3 (cpm/circuit_route.py). Different noise draws also change every run.
- **Stage pass:** at least 5 of C1 to C7 AND K. With C7 not measured, that means 5 of C1 to C6.
- **If it fails:** CA2 is closed as a documented limit (review rule). Next is the combined check.
- **Side line (CA1 wrong-place r_B_Q):** NOT measured. It needs the CA1 recorder environment (NEURA_CA1REC), which would make the reference different from the shipped L1 job. Not added (no undeclared flag).

## Cost and time
- **Per job:** Item 38 L1 jobs took 100 to 122 min at 12 wide. With CA2 about +10%: about 125 min per round.
- **Wall time:** 2 rounds x 125 = 250 min, plus 15 min smoke, plus 15 min boot and setup = 280 min = 4.67 h.
  - 4.67 h x 0.2452 EUR/h = **about 1.14 EUR** (cap 2: IN).
- **Cap enforcement:**
  - JOB_CAP_EUR = 1.90, so the progress-aware limit cannot pass 1.90 / 0.2452 = 7.75 h, minus 10 min.
  - job_begin 225 gives limit 450 min = 7.5 h. The server's own hard stop is at limit + 20 min = 7.83 h x 0.2452 = **1.92 EUR worst case** (IN).
  - The work runs detached on the server, and the server's own deadline enforces the cap even if the PC launcher is stopped.
- **One server.** Day total before: 12.65 EUR.

## Predictions (Brier after the wave)

| # | Prediction | P |
|---|---|---|
| 1 | Pre-launch gate passes (5-day identity, probes non-empty, scorers run) | 0.85 |
| 2 | C1 passes (CA2 rate above CA1 and CA3) | 0.85 |
| 3 | C2 passes (CA2 drifts more than CA1) | 0.10 |
| 4 | C3 passes | 0.10 |
| 5 | C4 passes (CA2 mostly EC driven) | 0.75 |
| 6 | C5 passes (CA1 place specificity spared with CA2 to CA1 off) | 0.40 |
| 7 | C6 passes (CA2 more event-sensitive than CA1) | 0.50 |
| 8 | K holds | 0.60 |
| 9 | The stage passes (at least 5 of 7 plus K) | 0.05 |
| 10 | CA2 on raises the day 5 CA1 rate above the reference by > 2 SE | 0.80 |

- **Why 3 and 4 are low:** CA2 synapses are not plastic here and the EC input does not drift, so CA2 is a fixed function of place and event input. Next-day same-place r will be high.
- **Why 6 is moderate:** the calibration showed CA2 to CA1 drives CA1 (CA1 0.55 to 2.17 Hz across g), so removing it may change CA1 specificity.
- **Why 9 is low:** C2, C3 and C7 are expected to fail, which leaves at most 4 of 7.
- **Why the wave still runs:** the review approved it as the test, and the measurement documents the limit.

## Reviewer conditions (OWNER_QUEUE "ITEM 44b APPROVED"), written before the run
**(1) Each line: how it is measured, and whether this model can produce it at all**

| Line | Measured from | Can the model produce it? |
|---|---|---|
| C1 | lived wake counts of CA2, CA1, CA3 (ca2_rec.npz) | yes |
| C2 | lived same-place next-day pairs, CA1 r vs CA2 r | in principle yes. CA2 has no plastic synapse and no drifting input, so CA2 can drift only through noise. Expected OUT |
| C3 | within-CA2 r, next day same place vs same day other place | as C2. Expected OUT |
| C4 | day 4 and 5 probes, EC and ELI to CA2 off | yes |
| C5 | day 4 and 5 probes, CA2 to CA1 off, CA1 place specificity | yes |
| C6 | lived same-place, different-event pairs, CA2 vs CA1 (1 - r) | yes |
| C7 | sleep replay events with CA2 and CA1 both active | **NOT COMPUTABLE in this build.** Per-cell sleep spikes of CA2 are not recorded, and the model has no ripple generator. **Counted OUT.** |

- **Consequence, stated plainly:**
  - With C7 OUT and C2 and C3 expected OUT, the stage can pass only if C2 or C3 passes against the prediction AND C1, C4, C5, C6 and K all pass.
  - The expected result is FAIL, so CA2 would close as a documented limit. The wave runs as approved, to measure that.

**(2)** The 5-day 1% smoke must show non-empty day 4 and 5 probes before the wave. This is gate check 2 in a0/i44b_cloud.sh, and a failure stops the wave.

**(3)** The report gives:
- CA1 rate (day 2 and day 5) with CA2 on against off, as a paired mean +- SE;
- whether CA2 on at g = 0.5 changes the CA1 rate (prediction 10);
- K per measure.

**(4)** The report lists the WEAKLY SOURCED constants (CA2 to CA1 p 0.05 and w 2 x w_ca3_ca1). If CA2 fails, it says whether they could be the reason.

**Slots:** 9 at once is inside the 12-job rule. One server.

## Addendum 23:21, before any wave job: the first launch was stopped by its own gate
- **First launch (23:13 to 23:20, 0.08 h x 0.2452 = 0.02 EUR):** the gate stopped it with "CA2 probes empty in the 5-day smoke". The 5-day 1% identity passed (33 files, 0 different).
- **Cause (my gate design error):** at --scale 0.01, the d47 job runs only the first 11 lived visits, all on day 1. "5 days at 1%" never reaches days 4 and 5, so the probe selection was empty.
  - The same holds for the K scorer: a 1% run forms no memory cores, so its recall path cannot run there.
- **Fix (no model change; a0/ca2.py and a0/i44b_cloud.sh only):**
  - `NEURA_CA2_PROBE_DAYS` (comma list) sets the probe days. It is set to 1 for the smoke only. The wave does not set it, so the probes stay on days 4 and 5 as declared.
  - The smoke now exercises the probe code (intact, no_ec, no_ca2_ca1) on the day 1 visits, and the gate requires those arrays to be non-empty.
  - **K scorer tested on the PC instead (0 EUR):** run on Item 38 L1 5-day outputs (L1_119 and L1w_116, the same files as both arms). No error; recruited 0.529, matching Item 38; all diffs 0. The smoke K check is removed from the server gate.
  - **Remaining gap, stated:** a0.ca2_score's C2, C3 and C6 pair code meets 5-day data only in the wave. Post-wave scoring is non-fatal on the server and is rerun on the PC from the saved files, so a scorer fault cannot lose the wave.
- Nothing else changes: lines, K, arms, seeds, cap and predictions are as declared above.
- **23:30, second gate stop (23:22 to 23:30, 0.08 h = 0.02 EUR):** the probes now ran (11 day-1 visits).
  - The gate counted the all-zero no_ec_ca2 array (CA2 fires 0 spikes with EC and ELI to CA2 off) as "empty". A silenced arm can legitimately be zero; this was my gate design error.
  - **Fix:** every probe array must have the right size, and only intact CA2 and intact CA1 must hold spikes. Smoke values: intact CA2 1,505, no_ec CA2 0, intact CA1 666, no_ca2_ca1 CA1 675.
  - a0.ca2_score was run on the PC on this smoke output: no error.
  - Lines, arms and predictions are unchanged. Gate stops so far: 2 x 0.02 = 0.04 EUR.
- **23:31, reviewer condition (23:25 review):** a watcher in a0/i44b_cloud.sh, running on the server, waits for the first finished 5-day CA2-on job.
  - It checks that ca2_rec.npz has probe days exactly [4, 5], every probe array has the right size, and intact CA2 and CA1 hold spikes.
  - **Pass:** it writes "probes filled" to probe_round1.txt.
  - **Fail:** it writes PROBE_STOP, stops every wave job, and the status names the cause. The check was tested on the PC on the day-1 smoke file and correctly failed it (days [1]).
