# A0b: why both recall readouts were silent (diagnosis)

Builder, 2026-10-31. Read only. No circuit run on the cloud. No change to code, declarations or results. The two
world-1 sealed recall files were not opened. Inputs:
- the A0b run files in results/a0b_cloud/results/a0b/ (25 main and 25 plasticity-off runs; seed 101 of every world in
  detail);
- attempt 1's world-1 runs in results/a0_cloud/results/a0/ (main and control, not the sealed folder);
- cpm/ as at ab6f156, a0/runner.py, DEVIATIONS D2, D4 and D4b, audits/2026-10-29_d4_ca3_events_design.md, the D4 and
  D4b build notes;
- audits/2026-10-31_a0b_results_review.md.

Scripts and their outputs are in the session scratchpad (diag/), never in results/:
- read_runs.py: read only;
- ensemble_truth.py: read only;
- replay_probe.py: a PC-only probe replay, no learning, 0.25 ms steps, Below Normal, one process, 3 s.

Every number below labelled "replay" comes from that diagnostic replay. All other numbers come from the run files.

## Verdict in short

**DESIGN LIMIT, not a bug.** Both readouts go through fixed synapses that are too weak, by a large factor, to make
their target cells fire. No wrong index, window, unit or missing connection was found. Learning left a measurable but
tiny trace in CA3 that the fixed readout cannot carry. One scorer defect (test 2's tie-break) and one guard gap (no
liveness item in G2) hid the silence; neither caused it.

| Chain | Where it breaks | Measured | Needed |
|---|---|---|---|
| Event cue to place (test 2) | the 12-cell ensemble to the rest of CA3 (set 3) and to CA1 (fixed) | ensemble 10 of 12 cells at about 13 Hz; 0 other CA3 cells and 0 CA1 spikes in every run and state | about 15 mV of depolarisation; the drive is about 0.1 mV into CA3 and about 2 mV into CA1 |
| Place cue to event (test 1) | the ensemble to the event cells (fixed return path, 3.33 mV) | about 1.2 to 1.6 ensemble spikes per group in 300 ms, giving about 0.09 mV of mean drive per event cell | about 15 mV, meaning all 12 ensemble cells at about 75 Hz together |

## 1. Event cue (test 2 direction)

**How the cue is delivered** (cpm/run.py:163-165; a0/runner.py:152):
- The cued group's 20 event cells get external Poisson input at 40 Hz (cpm/circuit.py:191), each input spike adding an
  80 mV current jump (circuit.py:313). The other groups get 0.5 Hz.
- Place input is off: EC at its 0.5 Hz rest (circuit.py:185).
- The cue runs 200 ms, then the 300 ms read.

**Measured in the run files** (intact state, mean over the 9 event cues):

| Run (seed 101) | Cued group Hz | Ensemble cells firing (of 12) | Ensemble Hz | Other CA3 cells active | CA1 spikes (sum of 9 cues) | CA3i Hz |
|---|---|---|---|---|---|---|
| w12 main / control | 34.7 / 35.2 | 9.4 / 11.6 | 11.9 / 13.3 | 0 / 0 | 0 / 0 | 1.1 / 1.2 |
| w14 main / control | 34.7 / 34.7 | 9.2 / 11.1 | 12.4 / 12.2 | 0 / 0 | 0 / 0 | 1.3 / 1.0 |
| w18 main / control | 35.9 / 35.3 | 10.3 / 11.9 | 14.1 / 13.3 | 0 / 0 | 0 / 0 | 1.3 / 1.0 |
| w19 main / control | 36.2 / 36.5 | 9.2 / 11.8 | 12.7 / 14.3 | 0 / 0 | 0 / 0 | 1.1 / 1.4 |
| w22 main / control | 37.3 / 36.7 | 10.6 / 11.6 | 14.9 / 15.1 | 0 / 0 | 0 / 0 | 1.3 / 1.3 |
| w1 A0b main / control | 34.4 / 36.0 | 10.2 / 11.7 | 13.0 / 13.6 | 0 / 0 | 0 / 0 | 1.0 / 1.3 |
| w1 attempt 1 main (L 4) | 37.6 | 10.7 | 16.2 | 0 | 0 | 1.7 |

The cue is applied, the right group fires, and its ensemble fires. CA3 is 1.2 to 1.5% active, which is the ensemble
alone. Inhibition is near zero (CA3i about 1 Hz), so nothing is being suppressed; the drive is simply too small.

**Drive arithmetic.** Synapses are current based (circuit.py:318): a jump of w mV decays with tau_e 5 ms into a
membrane with tau 20 ms. One spike gives a peak of 0.1575 x w mV. A presynaptic rate r gives a mean depolarisation of
r x w x tau_e. The gap from rest (-65 mV) to threshold (-50 mV) is 15 mV.

| Step | Synapses per target cell | Weight | Mean drive at the measured rates | Gap |
|---|---|---|---|---|
| event cells to their ensemble (set 2, p 0.75; circuit.py:149) | about 15 | 4.5 mV at start, 9 at cap | 15 x 35 Hz x 4.5 x 5 ms = 11.8 mV, plus 2.2 mV from EC rest (193 inputs x 0.5 Hz x 4.5 x 5 ms) = 14 mV | 15 mV, so the ensemble fires at about 13 Hz (matches) |
| ensemble to the other CA3 cells (set 3, p 0.10; circuit.py:131) | 12 x 0.10 = 1.2 | 1.0 at start, 2.0 at cap | 1.2 x 13 Hz x 1.0 x 5 ms = 0.08 mV (0.16 at cap); peak per spike 0.16 mV (0.31 at cap) | **breaks** (with theta up to +5 mV and EC rest up to 4.3 mV, still under 15) |
| ensemble to CA1 (fixed, p 0.10; circuit.py:134) | 1.2 | 9 mV | 0.70 mV; peak per spike 1.42 mV | **breaks** |
| EC rest to CA1 (fixed, p 0.08; circuit.py:135) | 103 | 4.5 mV | 103 x 0.5 Hz x 4.5 x 5 ms = 1.16 mV | |

**Replay** (world 12, seed 101, start weights and theta 0, which are exactly the control's frozen weights):
- ensemble at 14.5 Hz with all 12 cells firing;
- 0 spikes in the other CA3 cells (their peak depolarisation: median 4.0 mV, maximum 8.0 mV);
- 0 CA1 spikes (CA1 peak depolarisation: median 4.3 mV, maximum 10.7 mV).

**Upper bound** (replay): every plastic weight at its cap and theta +5 mV on every CA3 cell, which is more than any
learning can reach:
- the ensemble fires at 61 Hz;
- the other CA3 cells fire 8 spikes in total;
- CA1 fires 60 spikes over its 400 cells in 500 ms (0.3 Hz).

So even the impossible maximum barely wakes CA1. Test 2's decoder needs a CA1 place pattern, and that exists only
when CA1 receives place input (on place cues CA1 fires about 126 spikes per cue). An event cue can reach it only by
recalling the place assembly through set 3, which is about 100 times too weak.

## 2. Place cue (test 1 direction)

**The learned sets.** The association can sit in two places:
- set 1, EC to CA3, which includes the EC inputs onto ensemble cells: p 0.15, 4.5 mV at start, cap 9;
- set 3, CA3 to CA3 recurrent: p 0.10, 1.0 at start, cap 2.0.

The weights at the freeze were not saved (the runner keeps its frozen state in memory only), so the cap is used as
the upper bound.

**Measured** (intact place cues, seed 101 of every world; control in brackets):
- CA3: 58 to 63 cells active (84 to 86 in the control).
- Ensemble cells active: about 4.5 of the 103 distinct ensemble cells (11.5).
- Per event group: 0.41 to 0.59 of 12 ensemble cells active (1.31 to 1.39), firing 1.1 to 1.5 spikes per 300 ms
  read (1.9 to 2.2).
- Event cells: 0.0054 to 0.0131 Hz (0.0077 to 0.0177). That is the same as their own baseline, 0.0091 to 0.0128 Hz.

**Return path** (fixed; circuit.py:152). Every ensemble cell reaches all 20 cells of its group at 40/12 = 3.33 mV,
2,160 synapses in all (audits/2026-10-29_d4_build_notes.md:83). Each event cell gets 12 inputs:
- peak per spike: 0.525 mV;
- one fully synchronous volley of all 12 cells: 6.3 mV peak, under the 15 mV gap;
- at the measured 1.5 spikes per 300 ms: mean drive 5 /s x 3.33 x 5 ms = 0.09 mV;
- mean-driven firing would need about 900 ensemble spikes per second into each event cell, which is all 12 ensemble
  cells at about 75 Hz. The measured input is about 5 spikes per second, about 180 times short.

Even the event cue's own ensemble activity (13 Hz) gives only 2.6 mV through this path.

**Where the 0.011 Hz comes from.** It is the event cells' own background, not recall:
- At rest they get 0.5 Hz external input at 80 mV per jump (circuit.py:313). One jump peaks at 12.6 mV, just under
  the 15 mV gap, so the cells fire only when noise adds the rest.
- Replay: the event cells' peak depolarisation is 12.4 to 15.0 mV in every group, on place cues and at the upper bound
  alike; that peak is one background jump, not ensemble input.
- Upper bound (replay): with every weight at its cap and theta +5 mV, a place cue drove one ensemble to 28 spikes in
  500 ms and still gave 0 to 1 event-cell spikes per group, the same as at start weights.
- So no amount of learning in sets 1 to 3 can open this readout.

**What learning did store** (diagnostic measure of an intermediate stage, not a test; the 25 main against the 25
control runs, every intact place cue at the freeze, (home, sleep) left out):

| Pairs | Main: ensemble cells active (of 12) | Main: any ensemble spike | Control: cells active | Control: any spike | Event cells: any spike, main / control |
|---|---|---|---|---|---|
| true, age 0 to 2 d (n 515) | 0.75 | 0.511 | 1.25 | 0.750 | 0.058 / 0.080 |
| true, older (n 265) | 0.63 | 0.411 | 1.34 | 0.770 | 0.053 / 0.064 |
| never true (n 4,595) | 0.44 | 0.336 | 1.28 | 0.745 | 0.067 / 0.067 |

- In the main runs, a place cue drives the ensemble of an event that happened there more than other ensembles: 0.75
  against 0.44 active cells, an extra 0.4 spikes per 300 ms. The control shows no such difference.
- So a weak place-to-ensemble association was stored in CA3. The fixed return path passes none of it; event-cell
  spiking is the same at true and never-true pairs.
- These figures are pooled. Pairs within a run share a circuit, so they are not independent, and no significance test
  was made.
- Side effect of learning: the main runs recruit fewer ensemble cells than the control, both on place cues (0.44 to
  0.75 against 1.25 to 1.34) and on event cues (9.2 to 10.6 against 11.1 to 11.9 of 12). Learning, with the per-cell
  excitability rule, made the CA3 code sparser, as the D4b design warned.

## 3. Bug or design limit

**Protocol and wiring: checked, no bug.**
- Event groups are the same 20-cell slices everywhere:
  - drive: circuit.py:191;
  - return wiring: circuit.py:147-153;
  - readout: run.py:172 and a0/runner.py:166, 195.
- The ensembles the runs stored (ev_ensembles) are the ones the circuit drew.
- The event cue is applied: the cued group fires at 24 to 45 Hz.
- The read window is the last 300 ms of the 500 ms cue (run.py:164-165).
- The CA1 slice is correct: CA1 fires about 126 spikes per place cue.
- Units: every weight is a mV current jump in one kernel (circuit.py:318).
- All 2,160 return synapses exist, at exactly 3.333 mV.

**Design, D2 as amended by D4:**
- D4 sized the forward event drive to threshold: 15 x 4.5 mV x 40 Hz x 5 ms = 13.5 mV, plus 2 mV
  (audits/2026-10-29_d4_ca3_events_design.md:46). The run reproduces that: the ensemble fires.
- The return path was only rescaled to keep D2's "summed fixed drive per event cell for one full ensemble volley"
  of 40 mV (design line 48). That figure was never set against the threshold. A full 40 mV volley peaks at 6.3 mV;
  D2's own path (20 synapses at 2 mV) has the same limit.
- CA3 recurrence was deliberately weak (1 mV, p 0.10) for stability, so 12 cells cannot recall a 60-cell place
  assembly.
- Neither readout was ever exercised before A0. The no-recall rule meant no ev_hz was read in any D4 or D4b check
  (audits/2026-10-29_d4_build_notes.md:118; audits/2026-10-30_d4b_build_notes.md:60), and no check asked whether an
  ensemble volley can fire its group.

**Not "too little learning".** At the cap upper bound the place-to-event readout is still at background and the
event-to-CA1 readout reaches only 0.3 Hz.

**Two defects that hid the silence** (not causes):
1. Test 2 scoring: an all-zero CA1 vector correlates 0 with every template (cpm/tests.py:64), and max() then returns
   the first template key, place 1 (cpm/tests.py:150). A silent cue thus becomes a fixed guess, which produced the
   shuffle "fails".
2. G2 has no liveness item: a readout that never fires passes every guard.

## 4. Comparisons

- **Plasticity-off control:** the same pattern in every world. Event cues give 0 CA1 spikes and 0 non-ensemble CA3
  spikes. Place cues leave the event cells at background (0.008 to 0.018 Hz).
- **World 1, attempt 1** (L 4) and **the A0b rerun** (L 5): the same. Event cues give 0 CA1 spikes and the ensemble at
  13 to 16 Hz; place cues give event cells at 0.009 and 0.012 Hz.
- **Earlier D4 and D4b checks:** none looked at event-cell output under a cue. The only event-cell figures in
  TUNING_LOG are daily rates driven by real events (0.8 to 5.8 Hz), which come from the external 40 Hz drive, not from
  the return path.

## What a fix would have to change (for the owner and the neuro-auditor; nothing proposed as tuned)

Any of these changes the circuit and needs a new deviation before any run:
- a return path able to fire a group from a realistic ensemble volley (the readout needs about 2.5 times D2's summed
  drive just for one synchronous volley to reach threshold);
- a readout read from the CA3 ensemble itself instead of the event cells, which section 4 of the frozen tests does not
  allow;
- a CA3-to-CA1 route for event cues that does not depend on recalling the whole place assembly through weak
  recurrence.

Separately, before any Stage A run, the frozen scorer needs a declared rule for a silent cue, and the guards need a
liveness item: for example, a cued group must make its own readout fire.
