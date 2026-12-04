# Memory Without Words

**Experimental work in progress, not a finished result.**

A spiking model of the hippocampus (entorhinal input, dentate gyrus, CA3 with its interneurons, CA1) that lives simulated days in a small world of places and events, forms memory traces with no labels and no scripted answers, and is asked to recall them when it returns to a place.

- **Progress report (PDF) and proof pack:** Zenodo, [doi.org/10.5281/zenodo.24839824](https://doi.org/10.5281/zenodo.24839824). The proof pack holds the raw outputs behind the headline table and a script that recomputes it.
- **Author:** Anas M Albearoti ([LinkedIn](https://www.linkedin.com/in/anas-albearoti)).
- **Licence:** [CC BY-NC-SA 4.0](LICENSE) (credit the author, non-commercial use only, share changes under the same licence). The ported Ecker et al. code in `vendor/ca3net/` keeps its MIT licence (see [NOTICE](NOTICE)).

## Quick start
```
git clone https://github.com/Anas-ARb/memory-without-words.git && cd memory-without-words
pip install -r requirements.txt          # Python 3.11; numpy and numba
python mww.py info                       # check the install
python mww.py pack && python mww.py check   # download the proof pack and recompute the published table (MATCH / DIFFERENT)
python mww.py demo                       # a small run of the model (minutes)
python mww.py run --world 1170 --seed 117   # a full 5-day run (30 min to 2 h on one core)
```
Step by step: **[docs/GETTING_STARTED.md](docs/GETTING_STARTED.md)** · Which files matter: **[docs/CODE_MAP.md](docs/CODE_MAP.md)** · Adding a test: **[docs/HOW_TO_ADD_AN_EXPERIMENT.md](docs/HOW_TO_ADD_AN_EXPERIMENT.md)** · Contributing: **[CONTRIBUTING.md](CONTRIBUTING.md)**

## Where it stands (details in the PDF)
| Target | Result | Status |
|---|---|---|
| Memories form on their own | 95% of ordinary events form a trace | met |
| Recall precision >= 0.88 | 0.883 to 0.934 (5 runs) | met |
| Quiet at wrong places (guard <= 1.25) | 10 of 10 | met |
| Recall of strong memories >= 0.75 | 0.44 to 0.61 | not yet |
| Recall of ordinary memories >= 0.60 | 0.22 | not yet |
| Adding to and updating a memory | old kept 6 of 6, new recalled 1 of 6 | partly |

## How the work is done
Every test is declared before it runs (`audits/<date>_item<N>_declared.md`: question, pass lines, predictions with probabilities, cost cap), run on a rented cloud server from a clean export of one commit, scored by a script written before the data, and reported with Brier scores (`audits/<date>_item<N>_report.md`). Lines are never moved after a result. Every model change is logged in `DEVIATIONS.md`; literature values with sources are in `facts/facts.csv`.

**Use of AI.** The model code, runs, scoring and reports are built with AI assistants (Claude, by Anthropic; a second Claude session reviews each report) under the author's direction; the author sets the questions, targets, budget and scope and approves every test. No number is written by an AI from memory: each is computed from a saved run.

## Layout
| Path | What |
|---|---|
| `cpm/` | the circuit (neurons, synapses, plasticity) and the world |
| `a0/` | test drivers (`a0/d47.py job ...`), recall stage (`a0/cue30.py`), scorers (`a0/score*.py`), cloud job scripts (`a0/*_cloud.sh`) |
| `cloud/` | cloud tools: server start/stop, job kit with cost caps, launchers |
| `audits/` | every declaration, report, score file and decision log |
| `publication/` | the PDF source, proof-pack builder and the stand-alone checkers |
| `facts/` | literature values with DOI and location in the paper |
| `vendor/ca3net/` | ported code of Ecker et al. 2022 (MIT) |
| `DEVIATIONS.md`, `TUNING_LOG.md`, `TESTS_DECLARED.md`, `HANDOFF.md` | records |

## Running it
Python 3.11, `pip install -r requirements.txt` (numpy, numba). The working-design run (5 lived days, one seed, about 30 minutes on one core with the fast noise):

```
python -m a0.d47 job --kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 \
  --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50 --dg-gate hard:p5:g6 \
  --rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25 \
  --noise zig --world 1170 --seed 117 --out results/my_run
```
The world files are in `results/worlds` (set `NEURA_WORLD_DIR` to that folder; `manifest.json` holds their SHA-256). A full run needs several GB of memory; we run on rented 16-core servers (`cloud/`).

## Contributing
Findings, fixes, new tests and reviews are welcome as pull requests to this repository: see [CONTRIBUTING.md](CONTRIBUTING.md). The author reviews and merges what is approved.

## Citation
See [CITATION.cff](CITATION.cff). Albearoti, Anas M. (2026). Memory Without Words: a spiking hippocampus model. Zenodo. doi:10.5281/zenodo.24839824.

## Credits
The CA3 network (cells, synapses, connectivity and the symmetric STDP rule) builds on Ecker A, Bagi B, Vértes E, Steinbach-Németh O, Karlócai MR, Papp OI, Miklós I, Hájos N, Freund TF, Gulyás AI, Káli S (2022), eLife 11:e71850, doi 10.7554/eLife.71850, and its code at https://github.com/KaliLab/ca3net (MIT licence; text in `vendor/ca3net/LICENSE`). Changes are listed in `DEVIATIONS.md` D5. Other published mechanisms are re-implemented from their equations with credit in the code and in `DEVIATIONS.md`.
