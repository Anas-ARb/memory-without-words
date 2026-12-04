# Q6b declaration DRAFT (not declared, not built): plateau-gated symmetric BTSP on set 3 (CA3 to CA3), D36a trigger (2026-11-03)

Source: the owner's full open-access Li et al. 2024 (Cell 187:6804 to 6819.e1 to e5, with STAR Methods and Figures S1 to S10), `D:/Papers/Brain/papers/Li2024_Cell_full_with_STAR_Methods_and_SI_figures.pdf`, text in `facts/papers/text/Li2024_Cell_full.txt` (git-ignored). Read by Claude. Facts F1290 to F1296.

## The owner's model summary, verified

| Item | In the paper | Location | Tag |
|---|---|---|---|
| ET and PT exponential filters, tau 0.67 s; the same tau gives symmetry | ET are convolutions of each Gaussian input with an exponential (t = 0.67 s); PT the same for the 300 ms plateau step; "Symmetric BTSP is produced by using activity filters (ET and PT) with the same time constant" | STAR Methods, "Schematic BTSP model", p. e3 (Figs. 3, 4) | VERIFIED |
| dW = (1 - w0) q+(ET x PT), q+ sigmoid slope 0.1, midpoint 0.25; potentiation only | "a BTSP learning rule that only contained a potentiation component DW = (1 - w0) q+(ET x PT) ... q+ was a sigmoid function (slope = 0.1; midpoint = 0.25)" | same, p. e3 to e4 | VERIFIED |
| Weights 0 to 1, initialised at 0.1 | "Each input can have a weight from 0 to 1 and are initialized to 0.1" | same, p. e3 | VERIFIED |
| Schematic inputs | 1,000 Gaussian inputs (amplitude 1, SD 0.5 s), midpoints 10 ms apart over 0 to 10 s | same | VERIFIED |
| Binary model, Equation 1 | W(t+1) = W(t) + (1 - W(t)) qpre(t) qpost(t) - W(t) [qpre(t) qpost(t-1) OR qpre(t-1) qpost(t)]; bins about 4 s; potentiation with pre and post within about 2 s, depotentiation with offsets of about 2 to 4 s; qpost = plateau only, qpre = activity or plateau; W binary | STAR Methods, "Binary model", Equation 1, p. e4 (Figs. 6C, S9A, S9B) | VERIFIED |
| Network model, ten laps, w starting at 0.25 | "The synaptic dynamics was simulated for ten laps, starting from a uniform initial condition for the weights, w = 0.25"; the resulting matrix feeds the rate model, Equation 8 | STAR Methods, "Network dynamics for continuous attractors", text before Equation 8 (Eq. 7 plateaus; Fig. 6A) | VERIFIED (the ten laps and w = 0.25 belong to the synaptic simulation feeding Eq. 8, not to Eq. 8 itself) |
| (added) continuous version of the binary rule | Equation 6 (continuous time and weight; Fig. S9C: weight change against pre-post timing and initial weight) | same section | VERIFIED |
| (added) Methods S1 | derivation and capacity analysis (memory span, Eq. 3 and 4) | supplemental information | not needed to build |

## (a) Form

- **Proposed:** Li's schematic continuous rule for potentiation (printed form and constants), plus the binary rule's depotentiation term for pre-post offsets of 2 to 4 s, on set-3 synapses onto D36a plateau cells only (postsynaptic gating), W in [0, 1] mapped to the model weight.
- **Why not Milstein's terms:** they were fitted to asymmetric CA1 BTSP (and the B1R lesson: constants carried to another pathway must be re-checked); Li gives CA3's own symmetric form and constants.
- **Why not the pure binary rule:** its presynaptic "activity" is a binary in-field signal over a 4 s bin; mapping model spikes to it needs an activity threshold the paper does not print (with "any spike in 4 s", about 80% of 0.4 Hz background cells would count as active).
- **Why not Equation 6 directly:** it is the authors' continuous form, but its inputs are per-bin probabilities and its text came out garbled in extraction (the a, b, g terms); kept as the reference for a later check rather than the first build.
- **Model choices (MODEL-ASSUMPTION, to be declared):** ET scaled to the CA3 in-field peak (a steady 12.4 Hz gives ET = 1; Mizuseki 2012, F0036), not set 1's 40 Hz; PT scaled to peak 1; q+ applied to the peak over the window of ET x PT and shifted so q+(0) = 0 (the unshifted sigmoid gives 0.076 at zero input, so silent inputs would potentiate); w0 = 0.25 (Li's network start); model weight = 1.7 mV x W / 0.25 (W 1 is 6.8 mV, 4 times the current set-3 weight).

## (b) Pre-build check (standing rule; `a0/q6b_prebuild.py`, `results/q6b_prebuild.json`)

One plateau in the middle of a 5.8 s visit window; Poisson input at rate r; 200 draws.

| Presynaptic CA3 rate | 0.4 Hz (background) | 1 Hz | 2 Hz | 3 Hz | 4.5 Hz (place-active) | 7 Hz | 12.4 Hz |
|---|---|---|---|---|---|---|---|
| W after one plateau (from 0.25) | 0.30 | 0.36 | 0.52 | 0.63 | 0.82 | 0.94 | 1.00 |

- **At the model's rates at a place (A36 templates):** a plateau cell's recurrent drive (800 inputs, per 20 ms) goes from 12.8 mV to 31.7 mV at its own place, and about 58 of its inputs reach W 0.5 or more; **at other places it also rises, to 18.0 mV (p90 22.6)**, because background inputs at 0.4 Hz still potentiate (W 0.25 to 0.30) through the shallow sigmoid and spike noise in ET.
- **Reading:** with the ET scale matched to CA3, place-active inputs potentiate strongly (4.5 Hz: W 0.82) and background little; but background inputs are most of the 800, so the plateau cell's place specificity after one plateau is only about 1.8 to 1 (31.7 against 18.0 mV).

## (c) Core size and recurrent drive

- **Plateau cells per (memory, place):** about 2.5 after one exposure (A36 measured); after n own-event windows 17.3 x (1 - 0.858^n): n = 3: 6.0; n = 5: 9.1; n = 10: 13.1 (the eligible pool q x 120 = 17.3 caps it).
- **Reciprocal core (Li's attractor):** core cells potentiate each other only where connected (p 0.10): k core cells give about 0.1 k (k - 1) reciprocal synapses: k = 2.5: 0.4; k = 13: 15.6, about 1.2 own-core inputs per core cell, against Luboeinski's threshold of about 15 own-assembly inputs per cell. **No reciprocal attractor forms at the model's plateau rate**, even after ten exposures. Q6b does give Li's other effect: each plateau cell gets strong feedforward input from the CA3 cells active at its place (about 58 inputs at W 0.5 or more after one plateau).
- **Expected effect:** plateau cells become loud at their place (drive about 2.5 times), so the 7 Hz-or-more tail gains about 2.5 cells per (memory, place); the per-memory readout (the fixed ensemble-to-CA1r line) stays far short (about 100 core cells needed).

## (d) Runaway risk and safeguards

- **History:** D47 removed set-3 pair STDP because it ran away (2 of 8 seed-runs, D45 and D46).
- **Safeguards in this form:** (1) postsynaptic gating: only synapses onto D36a plateau cells change (about 50 cells over 4 days, about 0.6% of CA3), so at most about 50 x 800 = 40,000 of 6.4 million set-3 synapses; (2) the [0, 1] bound (at most 4 times the current weight per synapse); (3) one plateau per cell per (memory, place) (D36a "formed"); (4) depotentiation of pre-post pairs offset by 2 to 4 s.
- **The open risk:** the background potentiation in (b) raises each plateau cell's drive about 1.4 times at every place; if plateau cells then fire strongly everywhere they drive their partners, and the loop could grow. **Optional fifth safeguard (to decide in the declaration):** a presynaptic activity threshold (ET at or above 0.25, about 3 Hz, since Li's "activity" is in-field activity), which removes the background term; measured both ways at 800 cells first.
- **Check (gated):** the D47 P7 rule (CA3 day 3 or 4 within 15% of day 2) and the peak 1-s CA3 rate below 2 times its day-2 value on all seeds; plateau cells' rate at other places below 2 times their pre-plateau rate; set-3 W never above 1.

## Cost (measured times)

- Build and 800-cell checks on the PC, memory checked first (B1R's 800-cell checks: 468 s for three 2-day runs).
- S10c test: 4 seeds, D47 R6a form, D36a trigger, 4 days, one neura-1 wave (A36-type jobs about 27 min each; plateaus are few, so about the same): about 0.6 h x 0.2452 = about 0.15 EUR; with two arms (with and without the presynaptic threshold): about 0.28 EUR.

## Predictions (MINE, for the record if declared)

| ID | Prediction | P |
|---|---|---|
| Q1 | No runaway on all 4 seeds (D47 P7 rule and the peak 1-s rule) | 0.7 (0.85 with the presynaptic threshold) |
| Q2 | Plateau cells' rate at their own place rises from about 11 to 12 Hz to at least 18 Hz | 0.6 |
| Q3 | Plateau cells' rate at other places stays below 2 times their pre-plateau rate | 0.55 without the threshold, 0.8 with it |
| Q4 | The 7 Hz-or-more share at a place rises from about 0.9% to at least 1.2% | 0.3 |
| Q5 | Reader recall stays absent (fixed readout line, core about 2.5 cells) | 0.85 |
