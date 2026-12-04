# Getting started

Five steps, from nothing to recomputing the published numbers and running the model yourself.

## 1. Install (5 minutes)
You need **Python 3.11** and about 4 GB of free memory for a full run (less for the demo).

```
git clone https://github.com/Anas-ARb/memory-without-words.git
cd memory-without-words
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt        # numpy and numba, pinned versions
python mww.py info                     # shows Python, packages and that the world files are present
```

## 2. Check the published numbers (10 minutes, no simulation)
```
python mww.py pack      # downloads the proof pack (about 135 MB) from Zenodo, doi:10.5281/zenodo.24839824 (tested 5 Dec: 19 s)
python mww.py check     # recomputes the results table from the raw saved outputs; prints MATCH or DIFFERENT per number
python mww.py figures   # redraws the report's figures into results/figures/
```
Nothing here runs the model: it reads the saved outputs. If every line says MATCH, the published table is what the data says.

## 3. Run a demo (a few minutes)
```
python mww.py demo
```
A 1% scale run of the working design (about 1 to 2 minutes): it checks that the whole pipeline works on your machine. It is too small to form memories; use step 4 for real results. A "RuntimeWarning: invalid value encountered in divide" line during the demo is expected at this tiny scale and harmless.

## 4. Run the model (about 30 minutes to 2 hours per seed on one core)
```
python mww.py run --world 1170 --seed 117 --days 5
```
- `--world` picks the simulated schedule of places and events (1170 or 1001); `--seed` the random start.
- The default is the **fast noise** (about 2x faster, shown equivalent in audits/2026-12-04_speed2_report.md). The published PDF used the exact noise: add `--exact-noise` to reproduce those runs exactly. Never mix the two in one comparison.
- Output goes to `results/run_w<world>_s<seed>_d<days>/`: a summary `.json`, the recall arrays `*_keep.npz`, and logs.
- The recall measures are explained in the report (page 4) and in `publication/check/check_headline.py`, which also shows how to compute them from a run's `*_keep.npz`.

## 5. Read and contribute
- What each folder and the important files do: [CODE_MAP.md](CODE_MAP.md).
- How a test is declared, run and reported here: [HOW_TO_ADD_AN_EXPERIMENT.md](HOW_TO_ADD_AN_EXPERIMENT.md), with templates in `templates/`.
- Send findings as pull requests: [CONTRIBUTING.md](../CONTRIBUTING.md).

## Running many seeds
Each run uses one core. Run several seeds in parallel (one process each, `OMP_NUM_THREADS=1`), or use the cloud tools in `cloud/` (they rent a server per test with a cost cap; you need your own Hetzner account and token, kept outside the repo).

## Help
Open an issue on GitHub with what you ran, the full error text, and the output of `python mww.py info`.
