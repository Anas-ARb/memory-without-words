# Item 15: a realistic DG for a memory-specific signal. Design only (2026-11-08 22:40, PC, 0 EUR)

Approved by the review assistant at 22:10, design only: no kernel work, nothing run.
- Literature: `audits/2026-11-08_item15_dg_literature.md`, by a Sonnet agent; queries listed there.
- Numbers that feed this design were checked on Opus against the verbatim sources (below).
- The CA3 stage stays as recorded: **it passes with the gate assumed [ORACLE], and is blocked on DG.**

## Summary

- **Why DG:**
  - Items 14a to 14c showed that no local CA3 rule using timing, the cell's own plateau history, firing or branch ownership separates right raises from wrong ones.
  - The missing piece is a memory-specific signal at the pre cell. The biological candidate is the sparse DG code.
  - The model's DG gives none:
    - event separation 0.001 to 0.011, against a 0.1 line;
    - granule cells almost never burst;
    - mossy transfer is 0.11 x biology (Item 7).
- **The design has three steps:**
  - D1 (Python only): size, sparsity, input and contacts.
  - D2 (kernel work, for owner approval): bursting granule cells and mossy facilitation.
  - D3: a DG-made tag in place of the oracle tag, first scored log-only with the 14c tools.
- **The deciding unknown (gap, not found in the literature):** how much the same memory's DG code overlaps across its visits. A tag must persist across visits of the same memory, because 42% of right raises use pre cells tagged on earlier visits (14c). If DG recodes each visit, a DG tag fails for the same reason the recency tag failed.

## Model now vs biology (numbers checked)

| Quantity | Model now | Biology | Source (checked) |
|---|---|---|---|
| Granule cells : CA3 cells | 1,600 : 8,000 = 0.2 | about 4.8 (rat: 1,000,000 GC, 210,000 CA3) | Arellano and Rakic, bioRxiv 2025.04.16.649153 v2 abstract, CONFIRMED there (journal abstract hipo.70070 unreachable: PubMed cookie page, Wiley 403) |
| CA3 cells contacted per granule cell | 100 (p 0.0125 x 8,000) | 11 to 15 | F1269 (abstract only, existing fact) |
| Granule cells per CA3 cell | about 20 (1,600 x 0.0125) | about 46 to 50 | F0272, F1767 |
| Unitary mossy EPSP | about 4 mV (w 25 x 0.162) | 9.6 +- 2.4 mV | Vyleta 2016 eLife 17977, Results Fig 1E to I, CONFIRMED verbatim |
| Spike transfer, single EPSP / 3rd of 50 Hz train | 0.0136 (w 25), 0.058 (w 59), no facilitation | 0.12 +- 0.08 / 0.82 +- 0.09 | Vyleta 2016, Results Figs 1 and 2A,B, CONFIRMED |
| Facilitation at 50 Hz, EPSC2/EPSC1 and EPSC3/EPSC1 | none (static synapse) | 2.57 +- 0.42 and 3.12 +- 0.62 | Vyleta 2016, Fig 2C to E, CONFIRMED |
| Firing events that are bursts | about 0 (11 doublets in 1,616 spikes) | 65 +- 22%, 3.3 +- 0.9 spikes per burst (awake rat) | Pernia-Andrade and Jonas 2014 Neuron, Fig 2F (VERIFIED by the Sonnet agent; full text) |
| Active fraction per context | 2.2 to 3.3% per probe | most cells silent; existing estimates of 9 to 15% are likely high | F1761, F1763, F1764; Alme 2010 (abstract) |
| Same-memory repeat overlap of DG active sets | Jaccard 0.19 to 0.23 | **not found** (queries in the literature file) | gap |

## D1: Python-only changes (circuit construction and parameters, behind one flag, off by default)

1. **Granule count up to 16,000** (2 x CA3), from 1,600, with DG interneurons in proportion. 4.8 x CA3 would be 38,400. That is listed as an option, but its memory and time must be measured with the ledger first.
2. **Mossy contacts to biology:** 15 CA3 cells per granule cell (p = 15 / 8,000 = 0.0019). At 16,000 granule cells that gives 16,000 x 15 / 8,000 = 30 granule cells per CA3 cell, against 46 to 50 in biology.
3. **Mossy weight for a 9.6 mV unitary EPSP:** w = 9.6 / 0.162 = 59. Item 7 measured w 59 as giving single-spike transfer 0.058, 0.49 x biology. Without facilitation, train transfer stays low.
4. **Mossy to CA3 interneurons:** more contacts onto CA3i than onto CA3 pyramidal cells (F1270, qualitative), for feedforward inhibition that keeps CA3 sparse when DG drive rises.
5. **Sparser and more stable DG:** stronger, threshold-like feedback inhibition (DG interneuron weights), so that a few cells with the strongest conjunctive EC input win.
   - Item 7's event path to DG (`--ev-dg`) stays as the LEC-like event input; MEC-like place input stays as is.
   - **Aim:** high same-memory repeat overlap, with separation between memories.
- **Cost of D1:** construction only, no kernel edit. The synapse count must be checked with the ledger (`preflight`) before any run; DG at 16,000 adds EC to DG synapses in proportion.

## D2: kernel work (listed for owner approval, not done)

| Change | Why | Kernel need |
|---|---|---|
| Burst-capable granule cells (T-type Cav3.2 at the axon initial segment; Dumenieu 2018 abstract) | Biology fires 65% of events as 3-spike bursts; mossy detonation needs trains | A slow depolarising current or an after-depolarisation per DG cell: a new state variable and its update in the numba kernel. Alternative: an AdEx- or Izhikevich-style burst rule for the DG population only. |
| Mossy short-term facilitation (2.57x and 3.12x at 50 Hz) | Turns a 3-spike burst into p 0.82 transfer | A per-synapse facilitation variable on the DG to CA3 set, updated per pre spike, with decay: a new array and kernel code |
| (optional) Mossy-driven CA3 priming (Kv1.2-like excitability rise after 20 spikes at 10 Hz; Hyun 2013 abstract) | The biological form of the tag in D3 | Per-cell excitability shift: a Python-side v_rest or threshold change between windows is possible without the kernel (as `bs0` does), so this one may stay Python |

Each kernel change needs bit identity with the flag off and the owner's approval (standing rule: speed keeps results identical).

## D3: how a DG code feeds the CA3 gate (no oracle)

- **Tag:** a CA3 cell q is "tagged for memory m" when it received mossy bursts (>= 2 spikes within 20 ms from >= 1 granule cell) during a visit window of m. The tag lasts tau_t.
- **Gate:** a plateau of p for m may raise q -> p only if q is tagged for m. This is the oracle rule with the oracle's tag replaced by the DG-made one.
- **Instructive variant (second option):** the same DG burst set also chooses which CA3 cells plateau, replacing D36a's random schedule. The memory code then comes from DG on both sides of the synapse.
- **Test, log-only first:** the DG tag gets the same scoring as 14c (block of wrong raises, kept share of right raises), using the existing raised-input files, before any learning run with the gate on.

## Lines for a later build (declared now; nothing run)

| # | Line | Rule | Basis |
|---|---|---|---|
| DG1 | Event separation | >= 0.1 (Item 7 metric: same-event Jaccard minus different-event Jaccard) | Item 7 line |
| DG2 | Same-memory repeat overlap | Jaccard >= 0.5 across visits of the same place and event | design need from 14c (42% of right raises use earlier visits); no biological value found |
| DG3 | Active fraction | 1 to 5% of granule cells per visit | F1761 to F1764 (upper estimates); Alme 2010 |
| DG4 | Bursts | >= 50% of firing events are bursts of >= 2 spikes in active cells (D2 only) | Pernia-Andrade and Jonas 2014 |
| DG5 | Mossy transfer | unitary EPSP 9.6 +- 2.4 mV; single-spike p 0.06 to 0.2; 3rd spike of a 50 Hz train p >= 0.6 (D2) | Vyleta 2016 |
| DG6 | CA3 safety | no runaway; G1 to G3 as D50 | D50 gates |
| DG7 | DG tag as gate (log-only) | block >= 0.90 and kept >= 0.9 at the adjusted line | 14c rule |

## Predictions (for D1, if approved)

| Prediction | P |
|---|---|
| D1 reaches DG1 (separation >= 0.1) | 0.35 |
| D1 reaches DG2 (repeat Jaccard >= 0.5) | 0.25 |
| D1 keeps DG3 (active 1 to 5%) | 0.70 |
| Without D2, DG5's train transfer stays below 0.6 | 0.90 |
| If DG1 and DG2 hold, DG7 passes log-only | 0.40 |

## Order proposed (owner's call)

1. **D1 build and check, PC, 0 EUR:** the DG1 to DG3 checks on an untrained circuit, as Item 7 did.
2. **If DG1 and DG2 pass:** D3 log-only with a 5-day run. That is 1 PC job, or about 0.1 EUR on the server.
3. **D2 kernel work only after the owner approves it,** and only if D1 passes DG1 and DG2. Without a stable, separated code, bursts would only make a noisy code louder.
