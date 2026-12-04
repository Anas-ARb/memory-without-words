# Is the loud CA3 tail learning history? (2026-11-03, report only, no runs)

Hypothesis (Claude, untested): the 7 Hz-or-more tail in real CA3 comes from learning history (familiar track; recurrent BTSP), not wiring.

## 1. Model (A36, seeds 115 to 118; `a0/tail_vs_plateau.py`, `results/tail_vs_plateau.json`)

| Seed | Cells at or above 7 Hz at a place (all places) | Share that are that place's plateau cells | Plateau cells' share of all cells |
|---|---|---|---|
| 115 | 1,176 | 2.4% | 0.03% |
| 116 | 1,085 | 3.4% | 0.04% |
| 117 | 1,076 | 3.4% | 0.04% |
| 118 | 1,111 | 2.4% | 0.03% |

- Plateau cells are about 80 times over-represented in the tail, but they are 2 to 3% of it: **the model's tail is almost all non-plateau cells (EC coincidence)**.
- **By day:** the guard probes give 0.7 to 1.0% of CA3 cells with at least 3 spikes per 300 ms (about 10 Hz or more) on every day 1 to 4, and the active share 11.4 to 12.4%, flat. The visit-template 7 Hz-or-more share by the template's day is 0.5 to 0.95%, with no trend (places differ by day, so this view is confounded).
- **Prediction (Claude): at least half of the 7 Hz-or-more cells at a place are that place's plateau cells, P 0.55: MISSED** (2.4 to 3.4%). In A36 the tail is wiring; A36 learns too little for history to show.

## 2. Real data: CA3-rich sessions on novel tracks (hc-3 metadata; familiarity 1 to 9 against 10)

Familiarity counts in the session table: 1 (18 sessions), 2 (5), 3 (8), 4 (5), 6 (2), 7 (7), 8 (3), 9 (3), 10 (391). Sessions with at least 15 CA3 pyramidal cells and familiarity below 10:

| Session | Top directory | Task | Familiarity | CA3 pyr | Duration | Size |
|---|---|---|---|---|---|---|
| ec013.982 | ec013.56 (same cells as ec013.978) | midSquare | 2 | 50 | 1,384 s | 482 MB |
| ec016.939 | ec016.54 | midSquare | 1 | 29 | 2,839 s | 1.17 GB |
| ec016.946 | ec016.54 | midSquare | 1 | 29 | 2,784 s | 1.25 GB |
| ec013.953 / .954 / .955 | ec013.54 | plus maze | 3 | 28 | about 970 s each | 369 to 388 MB |

- **No novel linear-track session with CA3 cells exists in hc-3**; all novel CA3 sessions are open arenas (midSquare) or a plus maze. So the comparison cannot hold the task fixed.
- **Proposal (owner's go needed):** ec013.982 (482 MB): the same 50 CA3 cells as ec013.978, recorded the same day in a novel-ish square (familiarity 2), so cell identity is matched and only the environment and familiarity change; and ec016.939 (1.17 GB): familiarity 1, another animal. The analysis needs 2D rate maps for the square (the linear-track script bins along one axis); the 7 Hz-or-more and 3 Hz-or-more shares and the active share per 300 ms are computed the same way. Large downloads and the analysis go on the server if the PC is short of memory.
- **Prediction (Claude): novel-track CA3 shows a lower 7 Hz-or-more share than ec013.978, P 0.6** (open).

## 3. Li 2024 Methods S1

- **Not inside the owner's PDF.** The PDF cites "Methods S1" for the formal rule (five-state synapse, Equations 13 and 20, the confusion-matrix and SNR derivations) and says "Supplemental information can be found online at https://doi.org/10.1016/j.cell.2024.09.041".
- **Where:** the Supplemental information of the Cell article (doi 10.1016/j.cell.2024.09.041; PMID 39454575; not in PubMed Central, Europe PMC lists no supplementary files). The Cell page refused automated access (HTTP 403), so the exact file name could not be checked; Cell supplements are usually PDFs listed under "Supplemental information" on the article page.
- **Alternative:** the bioRxiv preprint (doi 10.1101/2023.05.30.542781, the owner's copy) also points to "Supplementary Materials", which are not in the owner's copy; bioRxiv lists them under the preprint's "Supplementary Material" tab.
