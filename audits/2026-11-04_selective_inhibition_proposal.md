# Selective inhibition for our CA3 (Kim and Kim 2025): reading and proposal (2026-11-04), proposal only, no runs, no model change

Source: Kim G, Kim P 2025, PLoS Comput Biol 21(7):e1013267, doi 10.1371/journal.pcbi.1013267 (CC BY). Read in full text: `facts/papers/text/Kim_Kim_2025_PLoSCB_selective_inhibition_CA3.txt`, with Methods also read from a plain extraction of the PDF. Facts F1338 to F1363 (agent extraction 2026-11-04, checked here for the items marked). The code (github.com/kgt1220/Hippocampus_SNN) was not opened. Any build reimplements the paper's equations with credit (project rule).

## 1. The mechanism, as the paper states it (VERIFIED in the text unless marked)

| Item | Value | Location |
|---|---|---|
| CA3 size | 2,400 E, 120 I | Table 1, p. 24 |
| Engram size | about 10 E cells (0.42% of 2,400, DERIVED) | Results (F1340) |
| Phases | encoding and retrieval alternate, 120 ms each; during encoding CA3's direct PP, recurrent (Rc), Schaffer and CA1 to deep EC connections are silenced | p. 3 to 4 |
| Plastic connections | direct PP, Sc, E to E and E to I in CA3: symmetric STDP | p. 4 |
| Rule | potentiation only on the peak conductance q: dq = A exp(-abs(dt) / tau), A = 0.2 nS, tau = 62.5 ms, q in [0, 3 nS] | Methods, Eq. 5, p. 26 to 27 |
| Start values | plastic q from 0 nS, except E to I in CA3 from 0.5 nS, "to establish global inhibition as the default state"; non-plastic q 3 nS | Methods, p. 26 |
| Heterosynaptic | the connections learn while silenced during encoding ("learning is performed via heterosynaptic plasticity"); pre activity no longer drives post directly | p. 4, p. 27 |
| How the engram and its selectivity form | "Inhibitory neurons activated by mossy fibers inhibit most of the excitatory neurons. The surviving excitatory neurons and the activated inhibitory neurons form a neural assembly through STDP." The rule "ensures that inhibitory neurons never suppress the excitatory neurons within their own engram." | p. 5, Fig 2A and 2C |
| At retrieval | "Strengthened E-to-I synapses make interneurons fire earlier during retrieval. These interneurons then silence substantial excitatory cells except those in their own assembly." Global inhibition still emerges once recurrent excitation reaches threshold. | p. 7 |
| Result | equal-strength cue to two engrams: about 90% (F1353) with selective inhibition against about 60% with global only; 80% vs about 60% across engram sizes; 80% to 60% as competitors rise from 2 to 6 (global alone lower) | Results, Figs 8 to 10 (pp. 9 to 13) |
| Selectivity weakens with engram overlap | inhibitory influence declines steadily as overlap rises; needs sparse codes | p. 6, Fig 2D |

**The core point:** the selectivity is a topology made at encoding. The engram is, by construction, the set of E cells that the encoding-active interneurons do not inhibit. The E to I potentiation then ties those interneurons to it, so at retrieval they fire first and suppress everyone else.

## 2. Pre-build check against our CA3

- **Our wiring:** S10c, 8,000 CA3, 1,000 CA3i; CA3 to CA3i p 0.20 at 16 mV; CA3i to CA3 p 0.30 at 3 mV (set 4, static); cores of 3 to 5% from 7% event ensembles (CF and CP).
- **Today, inhibition is global.** A 300-cell core gives every interneuron about 60 inputs (300 x 0.2), so a core activates all of CA3i alike.
- **Kim-style survivor selection, DERIVED.** An ensemble cell survives if none of the k encoding-active interneurons targets it: (1 - p)^k. At p 0.30:

| Active interneurons k | 1 | 2 | 3 | 5 | 10 |
|---|---|---|---|---|---|
| Surviving share of the ensemble | 0.70 | 0.49 | 0.34 | 0.17 | 0.03 |

- **The conflict:** our cores (240 to 400 of a 560-cell ensemble, a share of 0.43 to 0.71) allow at most k of about 1 to 2.4 selective interneurons per memory. That is effectively no selective inhibition. Kim and Kim's own engrams (about 10 cells, 0.42%) are what this rule gives with k around 10.
- **So the published mechanism is tied to sparse engrams.** The size our recall work needed (3 to 5% of CA3, Cupolillo 2025) and the size Kim and Kim's selectivity allows (under 1%) are incompatible at our I to E connectivity.
- **Without survivor selection** (E to I potentiation onto our existing cores), each linked interneuron would still inhibit about 30% of its own core (random I to E at p 0.3). Selectivity would be weak: the linked interneurons fire earlier, but they hit the core as much as its rivals.

## 3. Options (for the owner)

- **(a) Kim-faithful.**
  - **Change:** the core is formed as the survivors of encoding-time inhibition (the D36a eligibility would depend on not being targeted by the event-time active CA3i), plus the E to I symmetric STDP of Eq. 5 (scaled to our current-based synapses).
  - **Cost:** cores become sparse (under 1%), which undoes the CF core size and needs a new readout argument. It is a large change to D36a.
- **(b) Selective inhibition with our core size.**
  - **Change:** E to I potentiation onto co-active interneurons (Eq. 5), plus a learned weakening of I to E synapses from those interneurons onto the core cells they fired with, so the core is spared.
  - **Caveat:** that second rule is not in Kim and Kim. It needs a literature step on inhibitory plasticity at CA3 I to E synapses (direction and conditions) before any declaration. The Vogels-type iSTDP removed in D45 potentiates I to E onto co-active E cells, which is the opposite direction.
- **(c) Stronger own-core excitation without changing inhibition.**
  - **Basis:** XD's clean row: with own-core W at the cap (1.0) and CA3i intact, the upper-bound cue brought B to 0.9 to 1.5 spikes per cell per read, at the line, with no ignition.
  - **The gap:** in the model, W after 4 exposures has a median of about 0.55, because D36a allows one plateau per cell per memory and place, so each own-core synapse gets one Q6b update.
  - **Change:** let repeated exposures re-potentiate own-core synapses (Li 2024's binary rule, W to 1 on co-activity). That is a Q6b rule change, still within Li's form.
  - **What it would not fix:** selective competition (two memories sharing a cue), which is what Kim and Kim address.

## 4. Recommendation

- **First (c):** it is the smallest step that the measured data point to (XD), and it stays within Li 2024's published rule. Declared as a diagnostic, it would give an upper-bound-cue rise near 1 with intact inhibition.
- **Then a literature step on CA3 I to E plasticity** before (b).
- **Not (a):** its sparse engrams conflict with the 3 to 5% cores the recall work established.
- **Cost of (c) as a test:** a Q6b rule variant, 800-cell checks, one 8-job wave (about 0.25 EUR).
- **Prediction (mine):** with W reaching 0.9 or more for own-core synapses after 4 exposures, the CP2 steady cue passes in at least 4 of 8 g66 memories, P 0.25. The upper-bound cue at least 4 of 8, P 0.45.

## 5. Paper issues noted (for the record)

- The overlap Eq. 6 can only reach 0.5, though the text says 1 (a missing factor of 2, probably).
- The reset threshold is printed as 30 mV in the equation but 50 mV in Table 3.
- Table 3's header prints "d" where "b" belongs.
- The cue size k is not given in the text.

(Agent extraction; not re-checked here.)
