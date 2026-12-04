# Item 7, brake 1: event path to DG, phase 1, declared before any code (2026-11-08)

Builds only phase 1 of `audits/2026-11-08_event_path_design.md`. Phase 2 (plateau cells following DG) is not approved. Flag `--ev-dg`, OFF by default.

## What is built

- Two flagged connection blocks, appended in `D36Circuit` after set 2. They use their own generator `default_rng([seed, 37])`, so no existing draw moves. With the flag off, nothing is appended.
- Source: the existing set-2 event population (ELI): 9 groups x 1,000 cells, Poisson 2.5 Hz while the group's event is on, 0 otherwise.
- Targets: DG granule cells (1,600) and DG interneurons (80).
- The compiled kernel is not edited; the new synapses use the existing fixed, excitatory synapse path.
- Mossy weight for the main test: w_dg_ca3 25 (model) and 59 (sized from 9.6 mV / 0.162). This is a run-time parameter, used only in the flagged arm.

## Parameters

| Parameter | Value | Basis |
|---|---|---|
| p_ev_dg | 0.05 (50 inputs per DG cell per event group) | No LEC share found (NOT VERIFIED). Set so the mean shift is a few mV, below the 20 mV DG rest-to-threshold gap, so the event modulates which place-driven DG cells fire and does not drive DG by itself |
| w_ev_dg | 2.7 (peak PSP 0.43 mV) | LPP unitary 0.43 mV (F1765) / 0.162; same convention as set 2 (w 1.85 = 0.30 mV, F0126) |
| p_ev_dgi | 0.05 | copies the EC-to-DGI ratio p_ec_dgi / p_ec_dg = 1 (ASSUMPTION; no LPP-specific number, F1769 / F1770) |
| w_ev_dgi | 2.5 | copies w_ec_dgi (ASSUMPTION) |

**Mean depolarisation while an event is on (DERIVED):** K x r x w x tau_e = 50 x 0.0025 /ms x 2.7 x 5 ms = 1.7 mV on DG cells.

## DG calibration target and baseline (measured now, w1c seed 115 day-1 probes)

- **Mean DG rate:** 0.106 Hz now; target about 0.1 Hz (F1762). Band 0.05 to 0.15 Hz.
- **Active per 300 ms place probe:** 3.3% now (median, range 0 to 4.7%). It must stay at most 15% (F1761 / F1763 upper bound) and within 1.5x of baseline.
- **Finding, not fixed (outside this flag):**
  - 83% of DG cells are active at some place in one world (union over 25 places), against about 9% per environment in rats (F1761).
  - The model's DG is sparse per place but dense across places.
  - Reported for the owner; phase 1 does not change it.

## Build checks (brake 3), lines fixed now

- **(a) Flag off:** bit-identical to S12 seed 115 on every array (brake 2; first, before anything else).
- **(b) DG at 800 cells and S10c, 1 day:** rate within 0.05 to 0.15 Hz, and per-probe active fraction at most 1.5x baseline.
- **(c) Place x event Jaccard of DG active sets (S10c):** same place, different event must be below same place, same event (two repeats), by at least 0.1.
- **(d) CA3 rate within 10% of the reference, and no runaway in 2 lived days (S10c).**
- **One calibration round only:**
  - If (b) fails high, double w_ev_dgi.
  - If (c) fails, set p_ev_dg = 0.10.
  - If either still fails, stop and report.

## Main test (brake 4), declared now

- **Runs:** logger-only, coincidence logger on, no gate, as w1c (r6a, g66, cap 12, zig, world 1001, 5 days, rp, iltd, TC s3, pc1, cue30) plus `--ev-dg`.
  - Seeds 116 and 117, plus 115 (identity reference); each at w_dg_ca3 25 and 59, so 6 runs.
  - PC: about 1.7 GB each; 3 at a time if free memory minus 5.1 GB leaves at least 2 GB, else the rest goes to the server at launch.
  - About 31 min per round, so about 62 min in total.
- **Measures:** as 1b proper: c5, c10, share5, share10 and excess, AUC own vs same-visit and own vs own-other-place.
- **Kill:** killed if every measure is under 0.6 on 2 of 3 seeds, at each mossy weight separately.
- **Mossy check (Item 6, folded in):** P(CA3 target spike 2 to 6 ms after an isolated granule spike), and after 2 and 3 granule spikes within 20 ms, against 0.12 / 0.82.
  - DG spike times are needed. The kernel records only CA3, and editing it is not allowed. So this is done in a separate 10 s sample on seed 115: the kernel is called one step at a time and DG spike times are read from the count changes. The kernel is unchanged; this is slow, about 1 to 2 min (estimate).
- **Then STOP and report** (brake 5).

## Predictions

| Prediction | P |
|---|---|
| Flag off bit-identical to S12 s115 | 0.95 |
| Build checks pass within one calibration round | 0.60 |
| Place x event Jaccard separation of at least 0.1 | 0.65 |
| Same-visit timing AUC >= 0.6 on 2 of 3 seeds, w 25 | 0.25 |
| Same-visit timing AUC >= 0.6 on 2 of 3 seeds, w 59 | 0.40 |
| Own-other-place timing AUC >= 0.6 on 2 of 3 seeds (either weight) | 0.40 |
| P(CA3 spike within 2 to 6 ms of an isolated granule spike) at w 25 under 0.12 | 0.80 |
| No runaway at w 59 in 5 days | 0.55 |
