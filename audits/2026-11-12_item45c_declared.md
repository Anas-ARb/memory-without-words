# Item 45c: CA3 selective inhibition (Option B, guard ON), L1 5-day wave (neura-1, cap 2 EUR). Declared before running

Written 2026-11-12 04:49 (PC clock), before any 45c run. Approved in OWNER_QUEUE ("ITEM 45c APPROVED"). Design: audits/ca3_selective_inhibition_design_note.md.
Code:
- a0/ca3sel.py (the rule; it now also saves the final weights as ca3sel_w.npz);
- a0/ca3sel_eta.py (eta);
- a0/ca3sel_score.py (S1, S5, K); a0/k44.py (S2, S3, S4);
- a0/i45c_cloud.sh (server); /d/PP/neura-cloud/run_i45c.sh (launcher).

## The rule (Option B, Python only, no kernel change)
- **What is plastic:** after each lived plastic window, the CA3 to CA3i synapses are updated:

  dw = eta x w0 x (n_pre x n_post x 2 TAU / T) x (1 - w / (6 w0))

  This is potentiation only, with a soft bound at 6 x w0. It is the window form of Kim and Kim's symmetric STDP, with TAU 62.5 ms (MODEL-ASSUMPTION).
- **Guard: ON (reviewer condition).** After each update, each CA3i cell's summed CA3 input is scaled back to its initial sum, then clipped to [0, 6 w0].
  - Why: the self-test showed the engram synapses saturate at x 6 without it, which would give back uniform inhibition.
- CA3i to CA3 stays fixed and uniform (w 6.0 in L1).

## eta = 0.005 (chosen from the 44b reference before this declaration; audits/scores/2026-11-12/ca3sel_eta.json)
- **Rule (design note section 3):** a core cell and a CA3i cell that are co-active in every window of one memory reach w/w0 = 3 (half of w_max) by day 5, without the guard.
  - From the soft bound: eta x X x n = 6 ln(5/3) = 3.065, where X = r_pre x r_post x 2 TAU x T per window and n = that memory's windows.
- **Inputs:** 9 reference runs (results/ca2_44b_cloud, commit 878c0ef), 270 memories in all.
  - Window length T = 6.94 to 7.09 s.
  - CA3i mean wake rate 10.8 Hz.
  - Windows per memory: median 1 (203 of 270 memories have 1 window; 23 have 4; 4 have 6).
- **eta per memory:** p25 0.0020, **p50 0.0048**, p75 0.0075. Chosen: **0.005** (the median, rounded).
- **Stated caveat:** r_pre (the median is 52.6 Hz) counts a core cell's spikes in ALL windows against its own memory's windows only, so it is an upper bound.
  - The true in-window X is smaller, so 0.005 is a lower bound for reaching the target. Weights grow less than the rule's target, not more: the conservative side.
  - With the guard ON, the absolute level is set by redistribution in any case.

## Arms and jobs
- **Reference:** CA2 off, a0.d47, the same L1 arguments as Item 38 and 44b. **Rerun, not reused.**
  - The reviewer allowed reuse only if the commit and arguments match bit for bit. The 45c commit differs from 878c0ef (new a0 files), so the condition is not met.
  - Conservative choice: rerun (about +0.6 EUR).
- **On:** `python -m a0.ca3sel --sel --sel-eta 0.005 --sel-norm job <same arguments>`.
- **Common arguments:** `--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50`.
- **Seeds:** world 1001 seeds 119, 125, 126, 127, 128; world 1170 seeds 116, 117, 119, 120. 18 jobs, at most 9 at once (2 rounds), pairs together.

## Pre-launch gate (server, the same clean export, 1%)
1. a0.d47 vs a0.ca3sel with the flag off must be bit-identical (a0.bitid_cmp).
2. The flag-on 1% run must:
   - exit 0 with no traceback;
   - write ca3sel.json with n_updates > 0, and ca3sel_w.npz;
   - keep w/w0 in [0, 6];
   - conserve the per-CA3i sums (max relative deviation <= 1e-3).
3. The scorers were tested on the PC (0 EUR).
   - a0.ca3sel_score ran on a synthetic wave: the 44b reference files used as both arms, plus random weights. No error, and S1a correctly not passed.
   - a0.k44 was tested in 44b.
- Any failure: no wave, server down, reported.

## Lines (mean +- SE over 9 seeds, paired on minus reference, 2 SE rule)

| # | Line | Measure | Pass |
|---|---|---|---|
| S1a | core weights rise | mean over cores (keep "ref" sets with >= 5 cells) of mean w/w0 from core cells minus from all other CA3 cells | > 2 SE |
| S1b | cores bind different CA3i cells | mean pairwise Pearson r between cores' CA3i weight profiles | mean + 2 SE < 0.5 |
| S1 | weights become selective | S1a and S1b | |
| S2 | false cells fall | false_strict (a0.mg12_eval at drive 0.75) on minus reference | < 0 by > 2 SE |
| S3 | precision kept | strict precision on minus reference >= -2 SE, AND on mean >= 0.90 | |
| S4 | recruited rises (target, reported alone) | recruited on minus reference | > 0 by > 2 SE |
| S5 | CA3i physiological | day 5 CA3i rate on / reference with mean -+ 2 SE inside [0.5, 2], AND no CA3i cell above 100 Hz over day 5 wake | |
| K | DG and CA1 unchanged | day 5 rate on minus reference: DG, CA1, CA1r, each abs mean <= 2 SE | |

- **Stage pass:** S1, S2, S3, S5 and K. S4 is reported on its own.
- **K note:** "Item 38 CA1 key numbers" need the CA1 recorder environment, which this wave does not set (as in 44b). K uses the three day-5 rates.
  - With 3 measures at 2 SE, a no-effect arm fails K by chance about 1 - 0.95^3 = 14% of the time.
- **Also reported, not lines:** the K44 CA3 measures (CA3 day 5 rate, theta-bin fraction), and ca3sel.json per day (mean, p95 and the per-CA3i spread of w/w0).

## Cost and time
- **44b measured:** 309 min for the same 18-job, 9-wide, 2-round layout. The flag-on update is one numpy pass over the CA3 to CA3i synapses per window, so it adds negligible time.
- **Expected:** about 310 min = 5.2 h x 0.2452 EUR/h = **about 1.27 EUR** (cap 2: IN).
- **Cap:** JOB_CAP_EUR = 1.90, job_begin 225, so the limit is 450 min. Server hard stop at 470 min = 7.83 h x 0.2452 = **1.92 EUR worst case** (IN).
- Detached on the server. One server. Session spend before: 13.95 EUR.

## Predictions (Brier after the wave)

| # | Prediction | P |
|---|---|---|
| 1 | Pre-launch gate passes the first time | 0.85 |
| 2 | S1a | 0.85 |
| 3 | S1b | 0.25 |
| 4 | S2 | 0.20 |
| 5 | S3 | 0.75 |
| 6 | S4 | 0.10 |
| 7 | S5 | 0.80 |
| 8 | K | 0.70 |
| 9 | Stage pass | 0.05 |

- **Why 3 is low:** CA3i cells fire broadly (mean 10.8 Hz, p95 about 16 Hz).
  - The window rule weights every active CA3i cell by its own spike count, which is the same for every core. With the guard, a busy CA3i cell redistributes toward all the active cores at once.
  - So the cores' CA3i profiles share a common factor and are likely positively correlated. The window form drops the 62.5 ms timing that gives Kim and Kim their selectivity.
  - This is the main known weakness of Option B.
- **Why 4 and 6 are low:** this is a competition lever (design note), and recruitment at 0.54 is the gap.
- **Why 9 is low:** S1b and S2 are both likely to fail.
- **If it fails:** selective inhibition with the window rule is closed as a documented limit. Option A (kernel spike timing) needs a kernel change and the owner's approval. Next is the combined check of the open lines.
