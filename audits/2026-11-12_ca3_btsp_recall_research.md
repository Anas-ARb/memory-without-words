# Research note: BTSP CA3 models and what they say about weak cue wiring (reviewer, 12 Nov, web reading only, no downloads)

Target: our diagnosis (Item 46): missed B cells have too little summed cue weight (W_A); recall needs W_A ~ 13-20 x w0; 29% of B cells sit below it (oracle: 14%); the learning gate (DG tag top 5% AND engram tag AND group argmax K6) blocks raises.

## Read (full text of the part that loaded; the rest is stated)
1. Wu, Maass et al., Nature Communications 2025 (PMC11695864, text truncated at 100k of 207k characters, Methods partly read). BTSP with BINARY synapses, one-shot.
   - Rule: when an input pattern arrives within -6 s to +4 s of a plateau in a memory neuron, EVERY active input bit of that pattern is updated: w 0->1 with p 0.5, w 1->0 with p 0.5. Plateaus are independent of post firing (probability f_q 0.005 per neuron per pattern).
   - Recall: McCulloch-Pitts threshold neuron; threshold placed BETWEEN the two clusters of weighted sums (plateau items vs others), found by grid search for partial-cue recall. No lateral inhibition or winner-take-all in the feedforward version.
   - Numbers: input 25,000 cells, memory 39,000, connection p 0.6, input sparsity 0.005. Good recall up to 33% masking; separates items with up to 30% common 1s; theory (not simulated) up to 2/3 masking for 800,000 items. Repulsion needs LTD (similar memories are pushed apart).
2. Li and Roxin, PLoS Comput Biol 2023 (PCBI 1011139, first 100k of 133k characters): rate model on a ring, symmetric P = D potentiation/depression rule with normalised weights [0,1], global feedback inhibition. No partial-cue recall number reported. Little transfer to a spiking model.
3. Li et al., Cell 2024 / bioRxiv 2023.05.30.542781 (excerpt level only; the Cell page failed, PMC showed a verification page and was NOT bypassed; the preprint text lacked Methods): symmetric BTSP between neurons whose plateaus are close in time; depotentiation acts only to reduce interference with a highly correlated recent pattern; uniform inhibitory feedback; capacity grows about N^2/log(N)^2. No parameter table retrieved.

## What this means for us (reading, not a result)
- **The key difference from our gate:** in the BTSP models the instructive signal (plateau) decides WHICH cells learn, and then ALL active inputs of the pattern onto that cell are updated. Our gate also needs DG top-5% eligibility and a group argmax per synapse. That is more selective than any of the working models, and our data shows it leaves 29% of B cells under threshold.
- **Depression only where memories overlap** (Wu: repulsion needs LTD; Li: depotentiation targeted at correlated patterns). This is the model for keeping cross-place leakage (our G2 guard) while strengthening all of a memory's own inputs: strengthen everything for the cells with the plateau/tag, and let depression act on the shared part.
- **Threshold tuning:** Wu places the firing threshold between the two sum clusters. We have a steep P(recall | W_A) curve (0.16 at W_A 20, 0.44 at 40, 0.79 at 60). A recall-side lever (threshold or CA3 gain at recall, or cue drive) is a cheap second path that does not touch learning. NOT tested yet; our cue drive is x0.75 (declared earlier) and CA3 collapses easily (Kamijo), so it needs a collapse tripwire.
- **Not supported:** none of the papers shows a rule that beats a fixed-selection gate in a spiking network with a place guard; all are rate or McCulloch-Pitts models. Transfer is a hypothesis.

## Proposed levers (for the agent to weigh after 47a; lines and cost declared first)
- **L-A (learning, links to 47b):** for raises where pre and post cells are both tagged in the same visit's engram, drop the DG top-5% and argmax conditions (whichever 47a names), keep the engram tag, add depression only on synapses whose pre cell is tagged in another place (overlap depression). Same lines as 47b.
- **L-B (recall side, 0 EUR design, small paid test):** raise recall excitability for CA3 at the test only (cue drive x0.75 -> higher, or a threshold shift), with the existing collapse tripwire (recruited < 0.40 or CA3 rate ratio < 0.60 stops). Lines: recruited up by > 2 SE, strict >= 0.90, G2 unaffected (G2 is learned, so it should be), CA3 rate and CA3i rate within band.
- Read next, one page at a time: the Wu paper Methods past character 100,000 (initial weight state, threshold value); the Cell 2024 Methods via an open copy if one exists.

Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC11695864 ; https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1011139 ; https://www.biorxiv.org/content/10.1101/2023.05.30.542781.full.pdf ; https://www.cell.com/cell/fulltext/S0092-8674(24)01141-3 (not retrievable)

## Addendum (agent, 12 Nov, Sonnet reader, web only; summarised by a fast model, not verbatim)
- **Wu et al. Methods past 100k** were read via Europe PMC full-text XML. The PMC page itself returned almost nothing.
  - **Initial weights are zero** ("we initialized the feedforward weights with a zero matrix").
  - The stochastic rule: LTP in the inner window (-3 to +2 s) and LTD in the outer window (-6 to -3 s, +2 to +4 s), each applied with p 0.5, to EVERY active input of a plateau cell. There is no per-synapse eligibility beyond the plateau.
  - The recall threshold v_th comes from a grid search that minimises the predicted Hamming-distance ratio. No numeric v_th was retrieved.
  - Partial-cue test: 33% of the 1s are masked, with M 30,000 stored patterns.
  - The only recurrent net is a Hopfield comparison: 100 iterations, threshold grid [0, 0.02]. Repulsion uses top-K competition. No inhibitory cells are modelled.
- **Li et al. Cell 2024:** no open Methods found.
  - The bioRxiv v1 HTML has no Methods. The PDF was not readable as text; the fetch tool cached it, and the agent deleted it unread (no-download rule).
  - What was found:
    - symmetric BTSP between cells whose plateaus are close in time;
    - depotentiation for plateaus farther apart;
    - plateau-induced Vm changes are symmetric over about 10 s;
    - capacity ~ N^2/log(N)^2 and plateau probability ~ log(N)/N.
  - Rule equations, amplitudes, bounds and the inhibition model were NOT retrieved; they are likely in the STAR Methods, which were not reachable.
- **For us:** this supports L-A's premise. In the working BTSP models, the plateau (our engram tag) alone selects which cells learn, and all of their active inputs are updated. Our extra per-synapse conditions (top-5% DG tag, argmax K6) have no counterpart there. Selectivity in those models comes from LTD (outer window / far plateaus) and top-K competition, not from a stricter LTP gate.
