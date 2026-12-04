# Proposal (not declared, not built): three levers for a readable one-exposure memory (2026-11-03)

Evidence: `audits/2026-11-03_a36_limits.md` (sections 1 to 4), `audits/2026-11-03_ca1_btsp_readout_literature.md`, `audits/2026-11-03_replay_plateau_literature.md`, `audits/2026-11-03_cells_per_memory_literature.md`. Li 2024 (owner's reading, to verify from the PDF): CA3 BTSP gating is postsynaptic; plateau cells become reciprocally connected.

## Where it fails now

- The A36 core (about 2.5 CA3 cells per memory and place) recalls at its place (about 10 times control) but cannot drive the readers.
- The readout is a fixed labelled line, ensemble(G) to CA1r(G) at 0.925 mV per spike, then fixed relays (no route synapse is plastic, `cpm/circuit_route.py` line 12). A CA1r cell needs about 16 coincident ensemble spikes per 20 ms; the core gives about 0.33 (DERIVED): about 50 times short.

## The three levers

**(a) A bigger core from more plateau chances (revisits or replay).**
- Revisits: 15 of 19 (memory, place) pairs get one event window in 4 days, which is realistic for an NPC's day. More windows would change the world, not the model.
- Replay: **plateaus "are largely absent" during sharp-wave ripples** (Sadowski 2016, Discussion, VERIFIED); no study shows plateaus or BTSP during SWRs, rest or sleep. Replay boosts cells already tagged by an awake plateau (spikes per ripple about 10 times higher after a plateau, 0.01 to 0.10; Bittner 2015, Fig. 8, VERIFIED) and can drive plateau-free LTP with the right timing and SWR depolarization (Sadowski 2016, VERIFIED). So replay strengthens the core; it does not add plateau cells.
- Numbers: the core stays about 2.5 cells per pair. Even with the full eligible pool (q x 120 = 17 per pair) the fixed readout needs on the order of 100.
- **Verdict: not a fix on its own.** Replay as a strengthening step belongs with Q18 (sleep), where the model's 21 s of sleep a day gives 6 to 11 SWRs against about 10,000 to 16,000 for a rat (about 9.1 h of slow-wave sleep a day, Simasko 2009; 0.3 to 0.5 SWRs per s), and the model's CA3 interneurons are silent in sleep while real CA3 basket cells fire in SWRs (ABSTRACT-ONLY).

**(b) A learning readout: CA1 BTSP at CA3 to CA1r, triggered by the event.**
- Biology (VERIFIED, Milstein 2021; Grienberger and Magee 2022): an EC3-driven plateau in a CA1 cell potentiates the CA3 inputs active within about 6 s around it (more before than after, ratio 2.2), up to about 2.5 times baseline [owner ruling 2026-11-03: MODEL-ASSUMPTION, Milstein's calibration choice (Methods, Eq. 7 text), not a measured maximum; fact F0001], and "as few as one plateau" can form a field; a +6.73 mV ramp per induction. EC3 input drives CA1 plateaus (silencing EC3 blocked reward over-representation).
- **Why it fits:** the CA1 cell binds the whole active CA3 population at the place, not only the core. In the model, a CA1r cell has 8,000 x 0.10 = 800 CA3 inputs; at a place cue 12.4% of CA3 cells fire (9.8 to 15.6%, A36 guard probes, day 2), about 1.36 spikes each in 300 ms, so about 99 active inputs.
- **Numbers (DERIVED, rough, ignoring inhibition and EC input):**
  - Now, at any place: 99 x 1.36 spikes x 0.9 mV x 20 / 300 = about 8.1 mV per 20 ms (below the 15 mV to threshold, and the same at every place).
  - After one plateau at the memory's place with the active inputs at 2.5 times: about 99 x 1.36 x 2.25 x 20 / 300 = about 20 mV per 20 ms, above threshold: the CA1r cell fires from the place cue alone.
  - At another place, about 12% of those potentiated inputs are active again (random overlap): about 9.5 mV per 20 ms, below threshold. So the readout is place-selective without any change to CA3.
- **What it needs (a model change, new version hash):** CA3 to CA1r becomes a plastic set with the Milstein rule (the same `btsp_dw` kernel as set 1, weight-dependent, cap 2.5 times instead of set 1's 3); a CA1r(G) plateau in its own event's window, from an event signal (the EC3 role); the CA1r plateau rate from the CA1 figures (Dong 2021: 30% of CA1 fields form on lap 1 against 9% in CA3, VERIFIED), declared from the printed values before any build. The fixed relays CA1r to EC5 to event cells stay, but their pass-through must be checked once CA1r fires from a place cue.
- **Open risk:** the fixed ensemble(G) to CA1r(G) labelled line stays in the model; it should be reviewed separately (it is not a learned connection).

**(c) Ensemble size.**
- 200 cells (`ev_ens`) gives about 4.2 core cells per window at p* 0.021 and 20 own-ensemble recurrent inputs per member. Against the readout's need of about 100 core cells, it changes little; it needs retuning of the event drive (w_ca3_ev = 40 / ev_ens), T1 and the filters.
- **Verdict: not worth it now.** Revisit only if Q6b's pattern completion inside CA3 turns out to need it.

## Recommendation

**(b), CA1 BTSP at CA3 to CA1r triggered by the event, as the readout; then Q6b (Li's binary rule) inside CA3 as the next step, once the PDF is in the repo.** It is the most biological of the three: one EC3-driven plateau in CA1 is enough in real CA1 (VERIFIED), it binds the place's whole active CA3 population (about 99 inputs per CA1r cell), and it does not need a bigger CA3 core. Replay (a) stays with Q18 as a strengthening step, not a plateau source. The ensemble (c) stays at 120.

## Test design (declared diagnostic, after approval)

- **Build:** the CA3 to CA1r plastic set and the CA1r plateau trigger (model change, new version hash), with build checks at 800 cells on the PC (weights move only on CA1r plateau cells; cap respected; no plasticity outside own-event windows).
- **Run:** D47 R6a form with the D36a trigger, 4 days, HN1 and the plateau counter, seeds 115 to 118; arm A36+B1R (the new readout) against A36 (reused). One wave of 4 on neura-1.
- **Readout:** the guard-probe recall test (`a0/a36_recall.py`): readers at the memory's place against elsewhere, per memory; plus a false-recall count (reader response at places where the event never happened).
- **Cost (measured times):** A36 R6a jobs about 27 min each on cpx62 (more CA1 work may add some); 4 jobs in one wave plus about 13 min boot and teardown: about 0.7 h x 0.2452 = **about 0.17 EUR**. Build and 800-cell checks on the PC: a few hours of work, 0 EUR.

## Predictions (MINE, on record if approved)

| ID | Prediction | P |
|---|---|---|
| L1 | Readers at the memory's place above 3 times elsewhere in at least 50% of memory rows (A36 now 0 to 11%) | 0.5 |
| L2 | False recall (readers above 3 times baseline at a place where the event never occurred) in under 20% of non-memory rows | 0.6 |
| L3 | No drift: day-4 p95/p5 at or below 58.1 on all 4 (CA3 is unchanged) | 0.75 |
| L4 | CA1r plateau cells per memory and place window: 1 to 4 of 12 (from the CA1 rate) | 0.6 |
