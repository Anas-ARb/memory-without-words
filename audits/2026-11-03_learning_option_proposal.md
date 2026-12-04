# Proposal (not declared, not built): one learning option after A36 (2026-11-03)

Evidence: `audits/2026-11-03_a36_result.md`, `audits/2026-11-03_a36_limits.md`, `audits/2026-11-03_cells_per_memory_literature.md` (agent, sources checked), DEVIATIONS D36a (printed ranges).

## The constraint in numbers

- A36 potentiates about 2.5 cells per (memory, place) per event window: q x ensemble x pw = 0.144 x 120 x 0.142. The plateau cells do learn (about 3 times their non-plateau ensemble neighbours at their place), but 2.5 of 120 is invisible in the memory's mean.
- **15 of 19 (memory, place) pairs get one event window in 4 days.** Any fix has to work from one or a few exposures.
- **Reference points (VERIFIED):** Luboeinski and Tetzlaff 2021 (1,600 excitatory cells, connection probability 0.1, cue 50% of the assembly): recall fails at 50 and 100 cells per assembly, is at threshold at 150, works at 200 and more (Fig. 5a, read from the figure). That is about 15 recurrent inputs from its own assembly per member at threshold. Real CA3: a cell is active in a given room with probability 0.14 (Alme 2014, Fig. 3B, 4A); about 18% of CA3 cells active in one exploration session (Vazdarjanova and Guzowski 2004, Fig. 3c). CA3 fields form slowly: 9% on lap 1 in a new environment against 30% in CA1 (Dong 2021, Nat Commun, Fig. 2d, e). No source gives a CA3 per-lap plateau probability (Li 2024 and Madar 2025 abstracts: plateaus exist in CA3 and are rarer than in CA1).
- **The model:** 120 cells per memory (`ev_ens`, a parameter: 12 at 800 cells, 1.5% of CA3 since D4, scaled to 120 at S10c through `cpm/circuit_s10c.py`), CA3 to CA3 connection probability 0.1, so a member has about 120 x 0.1 = 12 recurrent inputs from its own ensemble, just under Luboeinski's about 15.

## 1. Is one window per (memory, place) realistic?

- **For an NPC's day: yes.** World 1 gives about 11 visits a day with 3 to 10 events; an event at a given place usually happens once. That is the episodic case: one exposure, and the memory must be kept from it.
- **For a rat in the BTSP studies: no.** Those are sessions of repeated laps on one track; Priestley 2022 fits field formation over trials (tau 3.9 trials familiar, 6.4 novel; VERIFIED), and Dong 2021 counts CA3 field onset by lap. The lap count per session is not taken from a checked source here (NOT VERIFIED).
- **So:** the CA1/CA3 rates the model uses (p*, h) were measured over many laps; the model applies them to a single exposure, where they give a few cells. A per-lap rate cannot produce a one-shot memory by itself.

## 2. Q6b as the main path (Li 2024: plateau-gated symmetric BTSP on CA3 to CA3)

- **What is VERIFIED from the abstract now:** CA3 has a plateau-driven, behavioural-timescale plasticity rule; it is symmetric in time; plateaus are rarer in CA3 than in CA1; EC input drives updating (Li 2024 Cell 187:6804, ABSTRACT-ONLY; Madar 2025, ABSTRACT-ONLY).
- **Why it could help:** a plateau in one cell, with set 3 plastic around it, strengthens that cell's recurrent inputs from the co-active ensemble cells within the symmetric window. One plateau then binds the cell to about 12 ensemble partners (its in-degree from the ensemble), not only to its EC input.
- **The open point that decides it:** whether the gate is postsynaptic (the plateau cell's incoming synapses change, as in CA1 BTSP) or also presynaptic (the plateau cell's outgoing synapses to co-active cells change). If postsynaptic only, binding still grows only with the number of plateau cells (2.5 per pair), and Q6b does not remove the dilution; it makes each plateau cell recallable from its partners. If the outgoing synapses also change, one plateau reaches about 12 partners' inputs, and binding scales with the ensemble.
- **Must come from the owner's PDF (STAR Methods):** the gating side (pre, post or both); the window shape and width; the amplitude per plateau and its weight dependence (soft cap, depression of strong synapses); CA3 plateau rates per lap or per session; whether CA3 plateaus need EC input (and so fit D36a's own-event windows); the network model's parameters, if any.

## 3. Ensemble size

- **What sets 120:** `ev_ens` = 1.5% of CA3 (D4's choice at 800 cells, carried to S10c). Each of 20 event cells per group reaches each ensemble cell with p_ev_ca3 0.75 (about 15 event inputs per ensemble cell), with the event drive scaled as w_ca3_ev = 40 / ev_ens, so the summed event drive per group stays fixed.
- **Raising it to 200 (2.5% of CA3, inside the real 14 to 18% active share):** a parameter change, but every event cell's weight drops (40 / 200), the ensemble overlap between the 9 groups rises (random draws), and the T1 band, the H1 to H6 filters and the D4 event-rate tuning would need re-checking. Recurrent inputs per member from its ensemble rise to 200 x 0.1 = 20 (above Luboeinski's about 15).

## 4. Changes to h or p*: the printed range

- **CA1 (D36a, printed inputs):** p* 0.017 to 0.025 per ensemble cell in the first own-event window (0.021 central). **CA3 declared band: 0.006 to 0.013** (Dong 2021's slower CA3 onset). 0.021 already sits above the CA3 band.
- **Expected plateau cells per window per (memory, place) = p* x ensemble:** at 120 cells, 0.025 gives 3.0 and 0.013 gives 1.6; at 200 cells, 0.025 gives 5.0 and 0.021 gives 4.2.
- **No value inside the printed range gets near 150 to 200 potentiated cells from one exposure.** Raising h or p* is not a fix within the biology the model claims.

## The one option proposed

**Q6b on the D36a trigger, with the ensemble raised to 200, declared only after the owner's Li 2024 PDF fixes the gating side, window and amplitude.**

- **Numbers:**
  - Plateau cells per (memory, place) window at p* 0.021 x 200: about 4.2 (unchanged rate, within the printed CA1 range).
  - Recurrent inputs per member from its ensemble: 200 x 0.1 = 20 (above Luboeinski's about 15).
  - With presynaptic or both-side gating, each plateau reaches about 20 partners, so one window touches about 4.2 x 20 = 84 member synapse sets out of 200 members (up to 42% of the ensemble, with overlap). With postsynaptic gating only, the bound set stays about 4.2 cells.
- **What it needs before any run:** (1) the PDF; (2) a learning readout that shows per-memory recall, not the cue mean: the plateau-cell readout (`a0/a36_cells.py`) and a cued recall test (cue half the ensemble, count the other half, as Luboeinski's Q); (3) the ensemble change re-checked on T1, H1 to H6 and the event-rate tuning at 800 cells first, then S10c.
- **If the PDF says postsynaptic only:** Q6b does not solve the one-exposure problem, and the remaining levers are more exposures (offline replay windows as plateau opportunities, which the model's sleep replay could provide, a literature step first) or a higher per-exposure rate outside the printed CA1/CA3 range (an owner decision, since it departs from the biology).
- **Cost:** none until the PDF; then a build plus checks at 800 cells (PC, short), then one S10c wave of 8 (about 27 to 60 min per job, measured, depending on plateau count; about 0.3 EUR).
- **Predictions (MINE, for the record if approved):** with the ensemble at 200 and D36a unchanged, plateau cells per pair window 3.5 to 5, P 0.8; the per-plateau-cell response stays about 3 times non-plateau neighbours, P 0.6; without Q6b, per-memory ensemble/other on day 4 stays under 1.15, P 0.7.
