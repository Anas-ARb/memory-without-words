# Li et al. 2024 (Cell 187:6804 to 6819), the owner's reading verified (2026-11-03)

Source: the owner's PDF `D:/Papers/Brain/papers/Li2024_Cell_Mechanisms_of_Memory-Supporting_Neuronal_Dynamics_CA3.pdf` (Texas Medical Center Library repository copy; CC BY), DOI 10.1016/j.cell.2024.09.041; text in `facts/papers/text/` (git-ignored). Read by Claude, full text. Facts F1245, F1061, F1227, F1116 and F1254 to F1262.

| Owner's reading | In the paper | Location | Tag |
|---|---|---|---|
| Postsynaptic plateau gates | "the postsynaptic signal is non-zero only if the time bin contained a plateau" | Results, "Attractor network model and theoretical capabilities"; Fig. 6C (legend: "only plateaus generate plasticity signals in the postsynaptic neuron") | **VERIFIED** |
| Presynaptic signal = PF activity or plateau spikes | "both PF activity and spikes accompanying a plateau potential contribute to the signal" | same; Fig. 6C | **VERIFIED** |
| Same-bin pre and post potentiate a low weight; adjacent bins depotentiate a high one | rule (1) and (2) as stated, "operating solely on events taking place in the current and previous time bins" | same; Figs. 6C, S9A, S9B; STAR Methods; Methods S1 | **VERIFIED** |
| About 4 s bins | "broad time windows of about 4 s" | same; Fig. 6C | **VERIFIED** |
| Plateau neurons become reciprocally connected; AP-only neurons feed forward | "neurons with plateaus become reciprocally connected ... capable of stabilizing an attractor state"; "neurons with AP activity produce feedforward inputs onto the core group ... not in its final stabilization" | same; Figs. 6D, S9B | **VERIFIED** |
| Weights after ten simulated laps | "simulated for ten laps, starting from a uniform initial condition for the weights, w = 0.25" (Fig. 6A shows the weight profile) | STAR Methods; Fig. 6A | **VERIFIED** |
| 46/185 cells with PFs | "Approximately one-quarter of the pyramidal neurons (46/185) fired action potentials (APs) in ..." (place fields) | Results, "Characteristics of CA3 PFs", p. 6804 | **VERIFIED** |
| 14/185 natural plateaus | plateaus "associated with the rapid formation of new PFs in previously silent cells or the shifting of PF location in existing PCs (... 14/185 cells ...)" | Results, "Synaptic mechanisms of CA3 PF formation"; Figs. 2A, 2B, S3C | **VERIFIED** |
| Induction 5.8 +- 0.1 trials, n = 80 inductions, 70 cells | "n = 80 inductions in 70 neurons; average 5.8 +- 0.1 induction trials" (1 nA, 500 ms) | same section; Figs. 2F, 2G, S4B to S4E | **VERIFIED** |
| Vm change symmetric, about 10 s; potentiation within +-2 s | "changes symmetrically spanning ~10 s around the induced plateau"; "increased depolarization occurring near the plateau (+-2 s) and net hyperpolarization for several more seconds" | same section; Figs. 2H, 2I, 2K to 2M | **VERIFIED** |
| (added) peak delta-Vm above 2 mV in 60 of 70 | as stated | same; Figs. 2H, 2I | **VERIFIED** |
| (added) weight dependence | "the induced Vm changes were highly dependent on the initial Vm level present before the plateau" | Fig. 2J | **VERIFIED** |
| (added) APs without plateaus do not form PFs | 50 APs at 100 Hz, 5 trials, n = 7: no significant change | Figs. S5G to S5K | **VERIFIED** |

- **Not read yet:** Methods S1 (the full formal model, including any cap on CA3 weights), the EC and DG input sections in detail, and the familiarity question. The Q6b build needs Methods S1 read before declaring.
- **For Q6b:** gating is postsynaptic (as the owner read). A plateau binds the plateau cell's incoming synapses from cells active in the same ~4 s bin (and plateau cells to each other, reciprocally); cells without plateaus only send feedforward input. So a Q6b core still grows with the number of plateau cells, as the earlier proposal said for the postsynaptic case.
