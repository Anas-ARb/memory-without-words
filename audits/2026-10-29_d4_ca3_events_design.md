# D4 design: event ensembles in CA3 and one CA3 homeostasis rule

Neuro-auditor, 2026-10-29. Read: TESTS_DECLARED.md (ff5082e), DEVIATIONS.md D1 to D3, TUNING_LOG.md, cpm/circuit.py,
cpm/run.py, cpm/tests.py (t7), audits/. No code, run or brain file was changed. Sources were checked by DOI and PMID
through Europe PMC (paper-lookup skill), and numbers come from the abstract or the full text as stated. A number marked
**D** is a modelling choice and comes with its reason.

## 0. What the code does now (confirmed)

- 9 event groups (bite, sale, meal, sleep, danger, talk x 4 persons) of 20 event cells. For each group,
  `rng.choice(800, 40)` picks 40 CA3 cells. Each event cell reaches them with p 0.5 at w_ev_ca3 20 mV (plastic set 2),
  and the CA3 cells return to the group with p 0.5 at 2 mV (fixed).
- The draws are independent, so the "360 dedicated cells" are really about 296 distinct cells (expected union of
  9 x 40 draws from 800, scratch calculation). TUNING_LOG says 360, which counts slots.
- Drive on a tagged cell during an event: 10 synapses x 20 mV x 40 Hz x 5 ms = 40 mV of mean depolarisation, against a
  15 mV gap from rest to threshold. That makes about 100 Hz LIF firing (reset -62, V_inf -25: 7.8 ms to threshold plus
  2 ms refractory). A place-coding CA3 cell gets about 8 to 15 mV. One population therefore carried two input regimes
  that differ by about 3x in drive and about 10x in rate.
- A fit across the three seed 1 runs gives CA3 interneurons (ca3i) at about 7.5 + 33 x the CA3 day-mean rate (Hz):
  v2 0.20 Hz gives 14 Hz and 0.53 Hz gives 25 Hz; v1 0.37 gives 20 and 0.67 gives 30; v3 1.72 gives 61.6. **D**: this is
  my pairing of the logged min and max values. So ca3i stays under 60 Hz roughly while the CA3 day mean is under about
  1.6 Hz.

## 1. Event input (LEC style)

Biology. LEC carries non-spatial, object and item information with weak spatial tuning, and MEC carries spatial
information (Hargreaves et al. 2005, Science, doi 10.1126/science.1110449, PMID 15961670). LEC cells fire at objects,
and some fire at places where an object used to be (Deshmukh and Knierim 2011, Front Behav Neurosci,
doi 10.3389/fnbeh.2011.00069, PMID 22065409; Tsao, Moser and Moser 2013, Curr Biol, doi 10.1016/j.cub.2013.01.036,
PMID 23434282). In hippocampus, item-place conjunctions form "within a subset of the preexisting spatial
representation" (Komorowski, Manns and Eichenbaum 2009, J Neurosci, doi 10.1523/JNEUROSCI.1378-09.2009, PMID 19657042).
Experience traces in CA3 are small: the reactivated fraction of CA3 cells in a context memory was 4.04% (recent) and
1.63% (remote) (Denny et al. 2014, Neuron, doi 10.1016/j.neuron.2014.05.018, PMID 24991962, full text). The text did not
let me confirm the denominator, so treat these as approximate. A whole context activates about 18% of CA3
(Vazdarjanova and Guzowski 2004, J Neurosci, doi 10.1523/JNEUROSCI.0350-04.2004, PMID 15269259). An event type is one
component of an episode, so its ensemble should sit well below a context's 18% and at or below the trace fractions.

Specification:

| Item | Value |
|---|---|
| Ensemble size per event type | **k = 12 CA3 cells** (1.5% of 800). **D** inside the owner's 10 to 15: the 9 ensembles together cover about 102 cells (12.7% of CA3), a minority like item-coding cells, and they stay near-orthogonal. With 15 the union would be about 16% and 25% of pairs would share a cell. |
| Choice | Per group, in W.GROUPS order, `rng.choice(800, 12, replace=False)` from the circuit RNG at the same point in `_build` as now. The circuit seed (101 to 105) sets the layout, and Stages A and C use identical code. |
| Overlap between types | Allowed, independent draws, no exclusion (CA3 maps are random and near-orthogonal: Leutgeb et al. 2004, Science, doi 10.1126/science.1100265, PMID 15272123; Alme et al. 2014, PNAS, doi 10.1073/pnas.1421056111, PMID 25489089). Expected: 0.18 shared cells per pair, 16.7% of pairs share at least one cell, and about 6.5 shared cells across all 36 pairs. No structure is added between the four talk groups, because the world gives them none. |
| Event cell to ensemble cell | Each of the 20 event cells connects to each of the 12 ensemble cells with **p 0.75** (mean 15 synapses per ensemble cell). |
| Weight | **Start weight = w_ec_ca3 (4.5 mV), read from the same parameter**, so the two cannot diverge. The w_ev_ca3 parameter is deleted. Ceiling = w_max_factor x start (9 mV), as for every plastic set. Check: 15 x 4.5 mV x 40 Hz x 5 ms = 13.5 mV, plus about 2 mV of EC background (184 inputs x 0.5 Hz), about equals the 15 mV gap. An event alone therefore brings its ensemble to threshold about as hard as the best-driven 3% of place cells are driven (Bin(60, 0.15) needs 15 or more active EC inputs, P = 2.9%). Event plus place drives the conjunctive cells hardest. **D**: p 0.75 was chosen by this drive match, not by any score. |
| Plastic | Yes, the same pair STDP and amplitudes as EC to CA3. It keeps its own set id 2 so that test 8c (event-to-CA3 plasticity off) and the per-set sum conservation stay well defined. |
| Return path (D2) | Fixed. Each ensemble cell reaches every cell of its group (p 1.0) at **w_ca3_ev = 40/12 = 3.33 mV**. That keeps the summed fixed drive per event cell for one full ensemble volley at today's value (20 synapses x 2 mV = 40 mV), so the size change neither strengthens nor weakens the D2 readout. **D**. |
| Route | Direct perforant path to CA3 only. The LEC to DG input is real (Witter 2007, Prog Brain Res, doi 10.1016/S0079-6123(07)63003-9, PMID 17765711) but is left out: it would move DG's tuned active fraction and the test 3/8a separation baseline. This simplification is declared. |
| One population, one gain | Place and event inputs land on the same CA3 cells with the same synapse rule, start weight and ceiling. The only gain is the per-cell excitability of section 2, which acts on the sum of all a cell's inputs. There is no separate event gain and no weight-scaling factor. |
| The former event cells | Nothing is reserved. All 800 cells already had the full EC, DG, recurrent and interneuron wiring, and they keep it. About 102 cells also receive one event input. The 40-cell block code path is removed. |

Synapse counts: event to CA3 goes from about 3,600 to 1,620 (9 x 12 x 20 x 0.75), and CA3 to event from about 3,600
to 2,160. Cells stay at 4,446.

## 2. The single CA3 homeostasis rule

**Rule: cell-autonomous intrinsic homeostasis of participation.** Each CA3 pyramidal cell i has an excitability offset
theta_i (mV) that is added to its v_rest. The per-cell v_rest array already exists, so the kernel does not change.

1. Measure: over the day's awake visit windows (every visit, with or without events), cell i is "active" in a window if
   its rate is at least 3.33 Hz, which is the same criterion as test 7's "at least 1 spike in a 300 ms read". p_i is the
   fraction of the day's visit windows in which it was active. The measure excludes D3 slots (25 ms is too short for a
   rate), rehearsal re-cues (test-specific, so the rule stays identical across the arms of tests 5 and 5c), sleep and the
   dose arm (homeostasis is expressed in wake and suppressed in sleep: Hengen et al. 2016, Cell,
   doi 10.1016/j.cell.2016.01.046, PMID 26997481), and probes.
2. Time scale: once per lived day, after the last visit and before the day's probes (where rate_homeostasis runs now).
   Running mean pbar_i = pbar_i + 0.5 x (p_i - pbar_i), which gives tau of about 2 lived days, with pbar set to p on
   day 1. In vivo firing-rate homeostasis restores rates over 2 to 3 days (Hengen et al. 2013, Neuron,
   doi 10.1016/j.neuron.2013.08.038, PMID 24139038).
3. Update: theta_i += clip(10 mV x (p* - pbar_i), -1.5, +1.5) mV, with theta_i bounded in [-5, +5] mV. Intrinsic
   excitability is regulated by activity (Desai, Rutherford and Turrigiano 1999, Nat Neurosci, doi 10.1038/9165,
   PMID 10448215). **D**: the gain, step and bound are modelling choices. The bound is a third of the 15 mV gap, which
   leaves much of the preconfigured skew of rates in place (Mizuseki and Buzsaki 2013, Cell Rep,
   doi 10.1016/j.celrep.2013.07.039, PMID 23994479).
4. Set point **p* = 0.10**. CA3 mean rate during running is 0.50 +/- 0.78 Hz, and the within-field rate is 5.12 Hz
   (Mizuseki et al. 2012, Hippocampus, doi 10.1002/hipo.22002, PMID 22367959, full text). Since 0.50 / 5.12 is about
   0.10, those rates imply about 10% of cells active at a time. That fits 16.8% to 31% of CA3 cells having a field on a
   whole track (same paper) and about 18% per context (Arc). A model "place" is one of 24 locations, smaller than a
   room, so it sits below the context figure. 0.10 is also near the geometric middle of test 7's 5 to 30% (0.12).
5. What it does not touch: weights, interneurons, DG, CA1. rate_homeostasis is deleted, together with rate_target_hz,
   rate_scale_exp, rate_scale_lo and rate_scale_hi. The per-window sum conservation stays, with its targets fixed at the
   initial sums (they are never multiplied again). That is heterosynaptic weight conservation (Royer and Pare 2003,
   Nature, doi 10.1038/nature01530, PMID 12673250). It is a weight bound, not a rate set point, so the circuit has one
   homeostasis rule. If the owner counts sum conservation as a second rule, that is the owner's call. I recommend
   keeping it, because without it STDP alone has no bound on the sum.
6. Off in the plasticity-off control (as now). Lesions 8a and 8b are acute, so theta is frozen during them. theta is not
   part of the probe snapshot, and it does not need to be, because it changes only at day end.

Why this should meet test 7 where v1 to v3 traded limits:

- The trade was structural. One global weight factor moves the silent majority and the hot minority the same way, so
  any set point satisfied at most one of "CA3 at least 5% active" and "ca3i under 60 Hz". D4 removes the hot minority
  (event drive now at the threshold level, 102 cells instead of about 296), and a per-cell rule raises silent cells
  while it lowers over-active ones in the same step.
- It controls the very quantity test 7 checks. The mean over cells of p_i equals the mean over windows of the fraction
  active, exactly. A rate set point mixes fraction with in-field rate, so 0.5 Hz could be met by 1 to 3% of cells firing
  hard, which is what happened.
- It cannot fill the ceiling. Homeostasis no longer scales weights, and the sum targets no longer ratchet (the v0 cause).
- Interneurons stay bounded indirectly. The CA3 mean is about p* x the in-field rate, so 0.10 x 5 to 10 Hz gives 0.5 to
  1.0 Hz, which puts ca3i at about 24 to 41 Hz on the fitted line.
- The choice is cell-autonomous because in vivo set points are per neuron (Hengen 2016). Cultured hippocampal networks
  instead showed population-level control without single-cell restoration (Slomowitz et al. 2015, eLife,
  doi 10.7554/eLife.04378, PMID 25556699). That is the open alternative, but the global form is what failed here three
  times.

## 3. Expected test 7 values (seed 1, rough, all D) and the stop

| Metric | Limit | Expected under D4 |
|---|---|---|
| CA3 active per place cue | 5 to 30% | 6 to 15% (probe criterion is looser than the visit criterion) |
| CA3 day mean | 0.05 to 20 Hz | 0.4 to 1.0 Hz, flat after about day 5 |
| CA3 interneurons | 1 to 60 Hz | 20 to 42 Hz |
| Plastic weights at w_max | at most 20% | under 1% |
| Event cells | 0.05 to 20 Hz | 1 to 5 Hz |
| DG | 0.02 to 2 Hz, 2 to 10% | unchanged (feedforward from EC only): 0.09 Hz, about 3% |
| CA1 | 0.05 to 20 Hz | 0.5 to 1.5 Hz |
| theta at a bound (diagnostic) | none | under 10% of CA3 cells on day 38 |

Procedure: one seed 1 run of 48 days with D4 exactly as written, computing test 7 only and no recall score. Section 3
allows tuning only on seed 1 days 1 to 38, and test 7's active fraction comes from place probes, which run only on day
38 and the held-out days. So **the decision uses days 1 to 38 rates and the day-38 probes**, and days 39 to 48 are
reported only. (The earlier v1 to v3 checks already looked at seed 1 days 39 to 48 for test 7; that should be noted in
TUNING_LOG.)

**D4 fails, and work stops with no freeze, no test worlds and no D5 without the owner, if:** any test 7 violation occurs
on days 1 to 38 or on the day-38 probes. That covers CA3 active below 5% or above 30%, ca3i above 60 Hz on any day, any
layer rate outside its limits, a fully silent layer, a 1 s window above 50 Hz, or more than 20% of weights at w_max.
Separately, if more than 25% of CA3 cells sit at a theta bound on day 38, the rule is saturated. That is reported to the
owner as "D4 not holding" even when test 7 passes. No constant may be changed after the run is seen.

## 4. Frozen tests and the D4 text

Thresholds, readouts and tests are untouched. Event recall still reads the 20-cell event groups. Test 8c still means
set-2 plasticity off. Section 7 ("one small group per event type", "learning on place-to-CA3, event-to-CA3 and CA3
recurrent ... with weight bounds and homeostasis") still holds.

One place brushes the section 0 claim (memory only in synapse strengths): theta is non-synaptic per-cell state. It is
slow, bounded, and driven by a cell's participation across all places, not by any place-event pair. As a guard,
reported with no threshold: test 1 day-48 hit rate rerun with every theta set to the CA3 mean theta during the probe.

Text to log in DEVIATIONS.md before any run:

> ## D4 (2026-10-29, before any test run; no recall score computed on any run): event ensembles in CA3 and one CA3
> homeostasis rule
> Seed 1 stability checks (TUNING_LOG) failed test 7 under three population homeostasis variants. The cause was
> structural: 9 event groups each drove 40 CA3 cells (about 296 distinct) at w 20 mV, about 3x the drive of place input,
> so one CA3 gain could not keep both the place-cue active fraction and the CA3 interneuron rate within limits. Owner
> decision 2026-10-29, values from the neuro-auditor (audits/2026-10-29_d4_ca3_events_design.md). (1) Each event group
> reaches a random ensemble of 12 CA3 cells (circuit RNG, in W.GROUPS order, overlap allowed), with p 0.75 from each
> event cell, start weight equal to w_ec_ca3 (same parameter), the same STDP and per-set ceiling; the set stays
> plastic (set 2). The fixed return path from the ensemble to its group uses p 1.0 at 3.33 mV, keeping the summed
> return drive of D2. No CA3 cells are reserved; this amends D2's "40 CA3 cells". No LEC to DG input. (2) The
> population rate homeostasis is removed. One rule replaces it: per-cell intrinsic excitability theta_i added to rest,
> updated once per lived day from the fraction of the day's visit windows in which the cell fired at 3.33 Hz or more
> (2-day running mean), set point 0.10, step 10 mV x error clipped to +/-1.5 mV a day, bounds +/-5 mV; sleep, D3 slots,
> rehearsal cues, the dose arm and probes are not measured; off with plasticity off; frozen in acute lesions. Weight
> sum conservation keeps fixed initial targets. Sources: Hargreaves 2005 (PMID 15961670), Komorowski 2009 (19657042),
> Denny 2014 (24991962), Vazdarjanova and Guzowski 2004 (15269259), Mizuseki 2012 (22367959), Hengen 2013 (24139038),
> Hengen 2016 (26997481), Desai 1999 (10448215), Royer and Pare 2003 (12673250). The ensemble size, the 0.75 drive
> match, the return weight and the theta gain, step and bound are declared modelling choices. Thresholds unchanged.
> Decision on seed 1 days 1 to 38 test 7 only; if test 7 fails, stop. Guard reported without a threshold: test 1 with
> theta set to its mean during probes.

Summary: D4 replaces the 40-cell, 20 mV event blocks with 12-cell random LEC-style ensembles at place-input strength,
and the global CA3 rate gain with one per-cell excitability rule that holds each CA3 cell's waking participation at 10%.
