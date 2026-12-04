# Event-ensemble CA3 rates in the nursery world: event frequency or set-2 drive? (2026-11-01)

Report only. No code, parameter or result file was changed; no simulation was run. All numbers below come from
results/pkg/checks/f_gain_s101.json, f_gain_s102.json (check f, version 2b041533) and from cpm.world.build(9003) and
cpm.world.build(1) with a0/pkg.py rewire_events, plus circuit construction only (PkgRunner built, no run call) to read
the per-group ensemble membership and the set-2 synapse counts. The ensemble union from construction equals the file's
"ens" list for both seeds (asserted). Scratch scripts: ens_rate.py and ens_split.py in the session scratchpad.

Tags: MEASURED = read from the check files or the world; INFERRED = derived with a stated assumption.

## 1. What the rates are

| quantity (Hz, waking plastic time) | seed 101 | seed 102 | vs in vivo CA3 RUN mean 0.50 +/- 0.78 Hz |
|---|---|---|---|
| all 800 CA3, day 2 base (plasticity off) | 0.70 | 0.69 | IN |
| all 800 CA3, S1 (rstar_S1) | 0.72 | 0.72 | IN |
| non-ensemble cells (697 / 699), day 2 mean | 0.20 | 0.22 | IN (low side) |
| ensemble cells (103 / 101), day 2 mean (median) | 4.09 (1.97) | 3.93 (1.99) | OUT (about 5x the SD above the mean) |
| ensemble cells, S1 mean (median) | 4.59 (4.14) | 4.50 (4.26) | OUT |
| ensemble cells, day 2 p90 / max | 10.1 / 20.9 | 10.6 / 28.4 | OUT |

MEASURED. The 4 to 17 Hz range quoted in the question is not in these two files; here the ensemble mean is 3.9 to 4.6
Hz, and the cells with an own event on day 2 average 5.4 to 7.1 Hz (p90 11.6 to 14.5 Hz). The longer settling days may
give the higher end; not checked here.

Share of all CA3 spikes carried by ensemble cells (MEASURED arithmetic): seed 101: 103 x 4.094 = 421.7 of 800 x 0.701
= 561.0 cell-Hz = 75%; seed 102: 101 x 3.931 = 397.0 of 800 x 0.686 = 548.7 = 72%. So 13% of CA3 carries about three
quarters of its waking spikes; the population mean is in range only because the other 87% are nearly silent.

## 2. Event frequency: the nursery has FEWER own-event seconds than world 1

Waking plastic time per day = visit windows (1 + log2(1 + dwell)) s + D3 (8 cycles x 125 ms = 1 s per visit) +
rehearsal cues (0 on nursery days 1 and 2).

- Nursery day 1 (S1): 72,808 ms visits (12 visits) + 12 x 1,000 ms D3 + 0 = 84,808 ms.
- Nursery day 2: 57,469 ms visits (9 visits) + 9 x 1,000 ms D3 + 0 = 66,469 ms; the check file's measured ms is
  66,468.86, equal to this sum (MEASURED, confirms the accounting).

Events per group (rewired uniformly over 9 groups):

| | groups with events | events in the day | per-group on-fraction (event window ms / waking ms), mean over 9 groups |
|---|---|---|---|
| nursery S1, seed 101 | 4 of 9 | 6 | 0.055 (4 groups at 0.067 to 0.173, 5 groups at 0) |
| nursery day 2, seed 101 | 4 of 9 | 5 | 0.048 |
| nursery S1, seed 102 | 5 of 9 | 6 | 0.055 |
| nursery day 2, seed 102 | 5 of 9 | 6 | 0.056 |
| world 1, natural, days 1 to 38 mean | 9 of 9 | 11.8 per day | 0.095 (meal 0.188, sale 0.168, bite 0.108, danger 0.062, sleep 0.033, talk 0.058 to 0.105) |

(World-1 rows: per-group events per day bite 1.71, sale 2.13, meal 2.37, sleep 0.45, danger 0.97, talk:nell 1.42,
gerd 0.84, osric 0.89, mara 1.05; the waking "sleep" group events in world 1 are designed-item events, the home sleep
moment is not a visit.)

So per day an ensemble cell sees its own events for about 5% of waking time in the nursery against about 10% in world
1. Event frequency is not high in the nursery; it is about half of world 1. It cannot be the cause of the excess, it
only scales it (section 4).

## 3. Set-2 drive: what one own event does to an ensemble cell

Set 2 (cpm/circuit.py _build, params from a0/d27r.py d16_params + params_pkg_800.json): each of the 20 event cells of
a group contacts each of its 12 ensemble cells with p_ev_ca3 0.75 at w_ec_ca3 4.5 mV (MEASURED at construction: median
15 set-2 synapses per single-group ensemble cell, 31 to 32 for the 5 / 7 cells in two groups, range 11 to 35).

Event cell output (INFERRED from the kernel): ev_on_hz 40 Hz Poisson drive x w_ev_in 80 mV jumps; one jump puts
80 x tau_e 5 / tau_m 20 = 20 mV on V against a 15 mV rest-to-threshold gap, so an event cell fires on nearly every
drive spike, about 40 Hz.

Mean set-2 depolarisation of an ensemble cell during its own event (current-based synapse, mean Ie = n x rate x w x
tau_e): 15 x 40 Hz x 4.5 mV x 0.005 s = 13.5 mV, against a 15 mV gap (v_rest -65, v_th -50). With place input and
noise on top, the cell sits at or above threshold for the whole window. Two-group cells get 27 mV. Off state: 15 x
0.5 Hz x 4.5 x 0.005 = 0.17 mV (plus the R1 background on event cells, order 0.5 mV): negligible.

Measured consequence (day 2 base, plasticity off):

| ensemble cells by own-event exposure | seed 101 n, mean (median) Hz | seed 102 n, mean (median) Hz |
|---|---|---|
| own event on day 2 | 48, 7.06 (6.28) | 57, 5.35 (3.91) |
| no own event on day 2, own event on S1 | 34, 2.05 (1.38) | 33, 2.74 (1.31) |
| no own event on either day | 21, 0.63 (0.30) | 11, 0.14 (0.15) |
| non-ensemble cells | 697, 0.20 (0.05) | 699, 0.22 (0.06) |

Per-cell correlation of day-2 on-fraction with day-2 rate: r = 0.72 (seed 101), 0.65 (seed 102).

In-event rate (INFERRED): r_on = (r_cell - (1 - f) x r_out) / f, with f the cell's own-event on-fraction (union over
its groups) and r_out = the mean of ensemble cells with no own event that day (1.50 Hz seed 101, 2.09 Hz seed 102).
Median r_on 44.6 Hz (p10 1.7, p90 112) seed 101; 22.5 Hz (p10 -16, p90 82.5) seed 102. Negative values show the
assumption (one shared r_out) is rough per cell; the medians are the usable figure: during its own event an ensemble
cell fires at roughly the event cells' 40 Hz, 2 to 4x the in vivo CA3 place-field peak (12 to 14 Hz).

## 4. Decomposition and verdict

Day-2 ensemble mean rate split (INFERRED with r_out as above):

| seed | ensemble mean | in-event part (sum over cells of f x r_on, per cell) | outside-event part | non-ensemble baseline |
|---|---|---|---|---|
| 101 | 4.09 Hz | 2.67 Hz | 1.43 Hz | 0.20 Hz |
| 102 | 3.93 Hz | 1.97 Hz | 1.97 Hz | 0.22 Hz |

Excess over the non-ensemble baseline: 4.09 - 0.20 = 3.89 Hz (seed 101): in-event 2.67 (69%), outside 1.23 (31%);
3.93 - 0.22 = 3.71 Hz (seed 102): in-event 1.97 (53%), outside 1.75 (47%).

- In-event part (53 to 69% of the excess): direct set-2 drive. Arithmetic: f 0.11 (cells with an event that day) x
  r_on about 25 to 45 Hz = 2.7 to 5 Hz for those cells; over all ensemble cells, mean f 0.055 x about 40 Hz = 2.2 Hz.
- Outside part (31 to 47%): ensemble cells still fire 1.5 to 2.1 Hz with no own event, 7 to 10x the non-ensemble
  0.2 Hz, graded by whether they had an own event on S1 (1.3 to 2.7 Hz) or not (0.14 to 0.63 Hz). INFERRED mechanism:
  the plasticity that set-2 drive starts on S1, mainly the D18 BTSP plateau (trigger = 0.5 x n_set2 x 40 Hz x 50 ms,
  i.e. half the expected set-2 arrivals, so every own-event window triggers) potentiating set 1 at the event's place
  toward 3 x w0, plus set-2 / set-3 STDP. Not separated here: check f has no per-set weight record; a lesion or a
  per-set weight read would split it.
- Event frequency: 0% of the cause in the sense asked. The nursery's own-event on-fraction (0.048 to 0.056) is about
  half of world 1 (0.095). Moving to world-1 frequencies would scale the in-event part by about 0.095 / 0.055 = 1.7,
  giving an INFERRED ensemble mean of about 4.0 + 0.7 x (2.0 to 2.7) = 5.4 to 5.9 Hz in world 1, not lower.

Verdict: set-2 drive, not event frequency. Shares of the excess: direct set-2 drive during own events 53 to 69%;
the after-effect outside events (most likely plasticity triggered by set-2 drive on S1) 31 to 47%; event frequency
acts only as the multiplier f, and the nursery's f is already below world 1.

What would bring the ensemble mean under 1 Hz (arithmetic, not a proposal): mean = f x r_on + (1 - f) x r_out. With
f 0.055, r_on 40 Hz gives 2.2 Hz from events alone, so r_on has to be about 7 Hz (in vivo CA3 in-field mean) for
0.055 x 7 = 0.39 Hz, and r_out has to stay near 0.2 to 0.5 Hz, for a total of about 0.6 to 0.9 Hz. At world-1 f 0.095:
0.095 x 7 = 0.67 + 0.2 to 0.3 = 0.9 to 1.0 Hz, at the edge.

## 5. Literature

| source | what it gives | status |
|---|---|---|
| Mizuseki K, Royer S, Diba K, Buzsaki G (2012) Hippocampus 22:1659-1680. DOI 10.1002/hipo.22002, PMID 22367959, PMC3718552 | CA3 pyramidal mean rate RUN 0.50 +/- 0.78 Hz (CA1 0.88 +/- 1.23); SWS 0.42 +/- 0.44; REM 0.24 +/- 0.38 (n > 2,200 CA3). Open field: CA3 peak 13.5 Hz, in-field 5.12 Hz; linear track CA3 peak 12.4 Hz, in-field 7.1 Hz. Fewer CA3 than CA1 cells with fields (track: 31.0% by peak rate, 16.8% with coherence) | VERIFIED (full text, PMC) |
| Mizuseki K, Buzsaki G (2013) Cell Reports 4:1010-1021. DOI 10.1016/j.celrep.2013.07.039, PMID 23994479, PMC3804159 | Lognormal-like rates in all states; mean rates of principal cells span 0.001 to 10 Hz; within-field rates strongly skewed; only 8.4% of CA3 cells sustain >= 10 Hz within-field rates, 71.4% of CA3 fire below about 8 Hz in field; a highly active minority dominates. CA3-specific lognormal parameters only in figures | VERIFIED (abstract + full text) |
| Leutgeb S, Leutgeb JK, Treves A, Moser MB, Moser EI (2004) Science 305:1295-1298. DOI 10.1126/science.1100265, PMID 15272123 | CA3 activates distinct, sparse subsets per room (orthogonal codes), CA1 overlapping | abstract VERIFIED; specific rate and fraction numbers NOT VERIFIED (full text not read) |
| Lee I, Rao G, Knierim JJ (2004) Neuron 42:803-815. DOI 10.1016/j.neuron.2004.05.010, PMID 15182719 | CA3 place fields shift backward on first cue-changed experience (fast plasticity in CA3) | abstract VERIFIED; no rate numbers in the abstract; any rate values NOT VERIFIED |
| Lee I, Yoganarasimha D, Rao G, Knierim JJ (2004) Nature 430:456-459. DOI 10.1038/nature02739, PMID 15229614 | CA3 population more coherent than CA1 under cue conflict | abstract VERIFIED; no rate numbers |
| Dupret D, O'Neill J, Pleydell-Bouverie B, Csicsvari J (2010) Nat Neurosci 13:995-1002. DOI 10.1038/nn.2599, PMID 20639874, PMC2923061 | Reward/goal: CA1 fields reorganise to goals (goal fraction 0.090 to 0.203), CA3 does not (0.099 to 0.112, P > 0.698); CA1 goal-cell in-field rate during ripples 5.81 vs 4.22 Hz | VERIFIED (full text) |
| Moita MA, Rosis S, Zhou Y, LeDoux JE, Blair HT (2003) Neuron 37:485-497. DOI 10.1016/s0896-6273(03)00033-3, PMID 12575955 | Salient event (fear-conditioned tone): place cells respond to the CS only inside their place field (gated by location) | abstract VERIFIED; response rates NOT VERIFIED |

Literature value for the question: in vivo CA3 pyramidal mean waking rate 0.50 +/- 0.78 Hz (Mizuseki 2012); peaks in
field 12 to 14 Hz and in-field means 5 to 7 Hz; under 10% of CA3 cells sustain >= 10 Hz even inside their field. No
verified source here shows CA3 cells driven to about 40 Hz for whole salient-event windows; the verified salient-event
and reward evidence shows either no CA3 change (Dupret 2010) or responses gated by the place field (Moita 2003, CA1
and place cells).

## 6. What it implies (options named, no fix chosen)

1. The model's whole-CA3 mean (0.7 Hz) is in range, but the ensemble minority is OUT: 4 Hz daily mean and about 40 Hz
   in-event rate, against in vivo daily means under 1 Hz with an SD of 0.78 and in-field peaks of 12 to 14 Hz. The
   skew itself is realistic (Mizuseki 2013); its size is not.
2. Changing event frequency would not help: the nursery already has half of world 1's own-event time; world 1 would
   raise the ensemble mean (INFERRED 5.4 to 5.9 Hz).
3. Levers that act on the cause, for the owner and the neuro-auditor to weigh (each needs a literature check per the
   research-before-fixing rule): (a) set-2 strength per ensemble cell (n_set2 x w x event-cell rate, now 13.5 mV
   mean against a 15 mV gap): fewer or weaker contacts, or a lower event-cell on rate; (b) feedforward inhibition
   recruited by event input, so event drive gates rather than clamps; (c) the BTSP plateau trigger (half the expected
   set-2 arrivals means every own event triggers), which seems to set the outside-event after-effect; (d) letting the
   homeostatic rules (H scaling, O1) see the ensemble cells' event windows, which is a design question, not checked
   here.
4. Open measurement (cheap, no new design): split the outside-event 1.2 to 1.8 Hz excess by set (set 1 vs 2 vs 3
   weights on ensemble cells after S1, or a set-1 / set-3 lesion during the plasticity-off day) to confirm the
   INFERRED BTSP share.
