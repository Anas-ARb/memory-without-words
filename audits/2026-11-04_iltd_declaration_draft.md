# DRAFT (not declared, not built): coincidence iLTD at CA3i -> CA3 (PV-type) synapses, as the next completion diagnostic (2026-11-04)

Prepared while NR runs (owner order 2026-11-04). It is declared only if NR falls short, after the owner's review.

## Source rule (fact library)

- **Udakis 2020 (Nat Commun 11:4395, doi 10.1038/s41467-020-18074-8; CA1; full text VERIFIED):** coincident pre (PV interneuron) and post (pyramidal) activity depresses PV to pyramidal inhibition.
  - Test/control 0.68 at 0 ms, 0.77 at -60 ms, 0.53 after theta-burst pairing (F0985, F0986, F0988; ratios F1381, DERIVED); no change at +60 ms.
  - SST synapses show the opposite (iLTP: 1.25, 1.60).
- **Mechanism (F1377):** the depression needs postsynaptic Ca2+ (blocked by BAPTA), T-type Ca channels (blocked by mibefradil) and calcineurin (blocked by FK506); it is NMDA-independent and not blocked by nimodipine.
- **Their model rule (F1376):** dw_PV/dt = -eta r_PV r_soma, eta 2.0e-4 per ms, w in [0, 10].
- **Not measured in CA3** (agent report, NOT FOUND). Applying it to CA3i -> CA3 is a MODEL-ASSUMPTION.

## Proposed form for our model (MODEL-ASSUMPTION where marked)

1. **Synapses:** set 4 (CA3i -> CA3, static in the base since D45; current-based, 3 mV, p 0.30). All CA3i are treated as PV-like. Our CA3i is one class, so the SST iLTP branch has nowhere to go and is left out (MODEL-ASSUMPTION).
2. **Postsynaptic gating:** depression only onto CA3 cells in a D36a plateau window, the same gating as Q6b. Grounds: Udakis' iLTD needs strong postsynaptic Ca2+ through T-type channels, which a plateau supplies (MODEL-ASSUMPTION linking plateau to that Ca2+ signal). Without gating, every active place cell would lose inhibition, which is the ignition risk XD showed.
3. **Update (offline after the window, like Q6b):** for each set-4 synapse onto a plateau cell, w <- w x (1 - k x c), with c = the interneuron's co-firing with the plateau cell (its spikes within ±60 ms of the plateau cell's spikes during the plateau window, normalised to 1 at its in-window rate; the 0 to -60 ms window of F0985 and F0986), and k = 0.32 (one fully coincident window gives the 0.68 of F0986).
4. **Floor and restore:**
   - **Floor:** w >= 0.5 x w_start (MODEL-ASSUMPTION). Inhibition can at most halve, between Udakis' single-protocol 0.68 and the theta-burst 0.53.
   - **Restore:** the base's lived-time decay toward w_start (6 days, as for the plastic sets), so inhibition onto a cell recovers if its memory is not revisited.
5. **Guards:** the D45 set-4-static fault must be exempted for this switch only. Set-4 weights then move only on synapses onto plateau cells (checked every call).

## Interaction with RP (the short check the owner asked for)

- **Same trigger:** RP's binary Q6b potentiates own-core excitatory inputs, and the iLTD lowers the inhibition onto the same core cells. Both fire on the same plateau windows, so a core cell that plateaus 1.2 to 1.4 times over 4 exposures gets 1.2 to 1.4 iLTD updates: inhibition onto it falls to about 0.68 after one, and to the 0.5 floor after two.
- **Effect at recall:** recruited CA3i (8 to 11 Hz with the upper-bound cue, BS0 and XD) would inhibit core cells about 30 to 50% less than other cells. That is cell-specific sparing of the core: the 3 to 5% assembly kept out of the global suppression that held B down.
- **Risk:** XD showed that withdrawing inhibition entirely makes CA3 ignite. Halving it on 3 to 5% of cells is far smaller, but the core's own excitation (RP, and NR without normalisation) rises at the same time. Runaway gating (P7, peak 1-s) stays on. A pre-build will compute the core cells' net drive under recruited CA3i before any run.
- **Order:** declare after NR, on RP without normalisation (if NR shows no runaway), so that the excitatory side is at its learned maximum.

## Plan if declared

- Build behind a switch.
- 800-cell checks: default bit-identical; set-4 changes only onto plateau cells; floor held; decay restores.
- Pre-build: core-cell net drive with the upper-bound and partial cues, against CA3i at 8 to 11 Hz.
- One 8-job wave (g66 and g1, world 1001, day-5 probes: upper, steady, partial 50%; RR; P7 and peak 1-s), about 0.25 EUR after the clean-export preflight.
- Predictions are to be set at declaration.
