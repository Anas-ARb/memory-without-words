# Item 45d: CA3 LATERAL learned inhibition, design note and declaration (written before any 45d run)

Written 2026-11-12 06:51 (PC clock). Approved in OWNER_QUEUE ("ITEM 45d APPROVED": design first; run if the note is sound and costs <= 2 EUR).
Built on the 45c result (audits/2026-11-12_item45c_report.md). Code:
- a0/ca3lat.py (rule, recorder, self-test); a0/trip45d.py (tripwires);
- a0/ca3lat_score.py (L0); a0/ca3sel_score.py and a0/k44.py (other lines; arm prefix through K44_ON, default unchanged);
- a0/i45d_cloud.sh (server); /d/PP/neura-cloud/run_i45d.sh (launcher).

## 1. The hypothesis under test
- In 45c, learned E to I (CA3 to CA3i) with uniform I to E (CA3i to CA3) acted as **self plus global inhibition**.
  - Each CA3i cell came to be driven by its own core, then inhibited every CA3 cell, its own core included.
  - CA3 fell 63%; recruited went from 0.53 to 0.09.
- **Test:** make I to E learn too, so that a CA3i cell driven by core A inhibits cells outside A and spares A (lateral), with a floor on total inhibition per CA3 cell.

## 2. The options weighed (reviewer list)

| Option | What | Taken? |
|---|---|---|
| (a) lateral I to E rule | After each lived plastic window: dw = -eta x (n_pre x n_post x 2 TAU / T) x w on CA3i to CA3 (co-activity depression, multiplicative). A CA3i cell co-active with a core cell loses weight onto it | **yes, in both arms** |
| (b) floor | After (a), each CA3 cell's summed CA3i input weight is scaled back to its L1 sum, so total inhibition weight onto any CA3 cell stays at the L1 level and cannot fall below it. The lost weight moves to CA3i cells not co-active with that cell. This is what makes (a) lateral instead of plain disinhibition | **yes, in both arms** (it is part of the rule) |
| (c) smaller E to I bound | ca3sel bound x 2 instead of x 6 | **arm B** |

- **Arms:**
  - **ref:** a0.d47 L1, rerun. The commit differs from 87be80a (new files), so the reviewer's reuse condition is not met.
  - **A:** E to I as 45c (eta 0.005, guard ON, bound x 6) plus the lateral I to E rule. This isolates the I to E change against 45c.
  - **B:** A with the E to I bound x 2 (option c).
  - **Not run:** lateral I to E alone, without E to I learning. With uniform E to I, every CA3i cell fires broadly at about 11 Hz, so the depression is about equal for all inputs of a cell and the floor cancels it: an expected null, not worth 9 jobs.
- **Constants:** eta_I = 0.005, the same value and window form as E to I (45c eta, set from the 44b reference). Bound [0, 6 x w0].
  - MODEL-ASSUMPTION: the window co-activity form of anti-Hebbian I to E plasticity with input normalisation. The spike-timed analogue is inhibitory plasticity in the Vogels et al. 2011 family, not reimplemented, and the eta_I value is not from a source.
- **Self-test (0 EUR, PC):** 2 cores, CA3i split by driver. After 100 windows:
  - A-driven CA3i onto core A goes to 0.0 x w0, and onto core B to 2.0 x w0 (lateral both ways);
  - per-CA3-cell sums are kept exactly; bounds hold.
  - Stated: at eta 0.005 the rule can fully silence a core's own CA3i input.
- **Flag off** is bit-identical by construction (a0.ca3lat, then a0.ca3sel, then a0.d47 with no wrapper). Checked in the gate.
- No kernel change.

## 3. Lines (per arm, paired arm minus ref, mean +- SE over 9 seeds, 2 SE rule)

| # | Line | Rule |
|---|---|---|
| G4 | **recruited does not fall (hard guard, S4 non-inferiority)** | arm minus ref >= -2 SE |
| S2 | false cells fall | false_strict arm minus ref < 0 by > 2 SE |
| S3 | precision | strict on mean >= 0.90 and arm minus ref >= -2 SE |
| S5 | CA3i rate | day 5 CA3i on / ref ratio, mean -+ 2 SE inside [0.5, 2] (the 2 SE edge counts: 45c failed at 0.499), and no CA3i cell above 100 Hz |
| K | DG and CA1 unchanged | day 5 rates of DG, CA1, CA1r, each abs mean <= 2 SE |
| L0 | mechanism (reported, not in the pass) | for each core: own CA3i = top 10% by E to I weight from the core. Mean I to E w/w0 from own CA3i onto non-core cells minus onto core cells, > 0 by > 2 SE |
| S4 | recruited rises (target, reported alone) | > 0 by > 2 SE |

- **Arm pass:** G4, S2, S3, S5 and K.
- **Tripwires (a CA3-collapse stop, on the server, a0/trip45d.py, tested on the 45c files):**
  - T1: on the first job of each arm (L1 seed 119), the CA3 day-3 rate arm / ref < 0.60. 45c's on job would have tripped: 0.40, about 25 min into the round.
  - T2 (the reviewer's rule): on the first finished job of each arm (L1 seed 119), recruited < 0.40. 45c's would have given 0.054.
  - Either one stops the whole wave and is reported.
  - A tripwire error is logged and does not stop the wave.
  - Why seed 119: the world 1170 reference sits at about 0.40 (ref_L1w_116 0.404), which would trip on noise.
- **The reviewer's 1% band check, honestly:** a 1% run (11 visits, day 1) cannot show recall (no cores) and could not have caught 45c (CA3 ratio 0.99 at 1%; day 1 0.93). The gate still requires the 1% CA3 ratio in [0.5, 2], but T1 and T2 are the real guards.

## 4. Gate (server, clean export, 1%)
1. Identity: a0.d47 vs a0.ca3lat with the flag off, bit-identical.
2. For A and B at 1%:
   - exit 0, no traceback;
   - E to I and I to E updates > 0;
   - floor kept (min per-CA3 sum ratio >= 0.999);
   - I to E w/w0 in [0, 6];
   - CA3 day-1 rate on/ref in [0.5, 2].

## 5. Cost and time (the reviewer's timing note: about 51 min per plain L1 job, measured in 45c at 9 wide)
- **Jobs:** 27 jobs, 9 at once = 3 rounds x 51 min = 153 min. Plus gate about 10 and boot, setup and fetch about 15: **178 min = 2.97 h**.
- **Cost:** 2.97 h x 0.2452 EUR/h = **about 0.73 EUR** (cap 2: IN).
- **Cap:** JOB_CAP_EUR 1.90. job_begin 180 gives limit 360 min. Server hard stop 380 min = 6.33 h x 0.2452 = **1.55 EUR worst case**.
- One server, detached. Memory: 9 x about 1.8 GB (45c lowest free 15.5 GB at 9 wide).
- Session spend before: 14.40 EUR.

## 6. Predictions (Brier after the wave)

| # | Prediction | P |
|---|---|---|
| 1 | Gate passes the first time | 0.75 |
| 2 | No tripwire fires (the wave completes) | 0.50 |
| 3 | A: L0 | 0.70 |
| 4 | B: L0 | 0.60 |
| 5 | A: G4 (recruited not down) | 0.35 |
| 6 | B: G4 | 0.45 |
| 7 | A: S2 | 0.45 |
| 8 | B: S2 | 0.35 |
| 9 | A: S5 | 0.55 |
| 10 | B: S5 | 0.65 |
| 11 | K holds in at least one arm | 0.35 |
| 12 | At least one arm passes | 0.10 |

- If the wave stops on a tripwire, every line not measured is scored as 0 (counted as not passed).
- **Why 2 is a coin flip:** the floor keeps each CA3 cell's total inhibitory weight, but CA3i rates were the half of the 45c collapse that the floor does not control. If E to I concentration still makes CA3i fire in strong bursts at core onset, the lateral weights inhibit the other cores hard. Recall needs a core to win, not every core to be silenced.
- **Why 11 is low:** CA1 follows any CA3 change (45c K failed through CA1).
- **If both arms fail:** learned CA3 inhibition (window rules) is closed as a documented limit. Then the combined check of the open lines (approved next).
