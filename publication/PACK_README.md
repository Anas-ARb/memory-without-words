# Memory Without Words: proof pack

**Status: experimental work in progress, not a finished result.** Targets are not all met, the model is still changing,
and results may be revised in later versions of this record.

A spiking model of the hippocampus (EC, dentate gyrus, CA3 with its interneurons, CA1) lives simulated days in a small
world (places; events such as a bite, danger, a meal, a sale, talk, sleep). It forms memory traces ("cores") in CA3
with no labels and no scripted answers, and is later asked to recall them from a place cue. This pack holds the real
records and data behind the progress report (the PDF). It lets anyone check three things:

1. **The numbers are computed, not typed.** `check/check_headline.py` recomputes the headline results table from
   the raw saved outputs in `data/headline_67e/`, with Python 3 and numpy only, and prints MATCH or DIFFERENT for
   every number. Run: `python check/check_headline.py .` from this folder.
2. **The tests were declared before the results.** Every test has a declaration (pass lines, predictions with
   probabilities) in `records/audits/<date>_item<N>_declared.md`, written and committed before the run, and a report
   (`..._report.md`) scored against it with Brier scores. `timeline/audit_files_first_commit.csv` lists the first
   commit time of every file; a declaration's time is before its report's time.
3. **Nothing was changed later.** `MANIFEST_SHA256.txt` fingerprints every file in this pack; the pack's DOI record
   fixes its date. Raw results beyond this pack (about 88 GB in total) will be released separately with their own
   fingerprints.

## What is in here
| Folder | Contents |
|---|---|
| `records/audits/` | about 420 files: declarations, reports, score files (`scores/<date>/score<N>.json`), the reviewer's rulings and work queue (`OWNER_QUEUE.md`), the agent's running log (`AGENT_LOG.md`) |
| `records/` | `DEVIATIONS.md` (every model change), `TUNING_LOG.md`, `TESTS_DECLARED.md`, `REPORT.md`, `RESEARCH_QUEUE.md`, `facts/facts.csv` (literature values with sources) |
| `timeline/` | evidence of order: first commit of each audit file; full audit history; GitHub's server-side push log since 29 Oct 2026 (`github_push_log.tsv`: time, branch, commit before and after); the commit this pack was built from |
| `data/headline_67e/` | for 5 runs (2 worlds x seeds): the gated run, its ungated baseline (L1) and the reference run (IL), as saved by the simulator |
| `check/` | the stand-alone checker |

## What is not in here (and why)
- **The model code.** Held back for now; the method is described in the PDF and in `records/DEVIATIONS.md`.
  Researchers who want to replicate can ask for it (see the PDF, "How you can help"; contact: https://www.linkedin.com/in/anas-albearoti).
- **The full raw outputs (about 88 GB).** Too large for one record; released separately, with fingerprints, or on
  request.
- **Third-party papers** cited in `facts.csv` (not ours to share; the table gives the references).

## Read with care
- These are results from a **computer model**, not from a brain. "Recall 0.49" means the model's own measure.
- Small samples: 2 simulated worlds, 3 to 9 seeds per test. Per-seed values are given everywhere.
- Some earlier reference numbers used a helper the brain does not have (a "memory-level gate", marked ORACLE in the
  records). The headline table does not use it.
- Weak spots in the record, stated openly: a few early tests (named MG12, S2L, MM) were committed in the same minute
  as their result, some early files hold the declaration and the result together, and two early tests (CELLREC, A36)
  have no declaration. Commit time shows the order of files in git, not the exact time of writing. From 8 Nov on,
  items are declared before their results; six of them (27b, 50, 51, 59, 59b, 60) have the declaration inside
  `OWNER_QUEUE.md` rather than in a separate file.
- Two different measures are both called "recall" in the records: "recruited" (whole-core recall, for example
  0.532) and the 48-trial cue recall used in the headline table (for example 0.395 for the same baseline). The PDF
  uses the 48-trial cue recall.

## Licence
Data and records: Creative Commons Attribution 4.0 (CC BY 4.0). The checker script: MIT.

## Citation
Albearoti, Anas M. (2026). "Memory Without Words: a spiking hippocampus model, progress report and proof pack". Zenodo.
DOI: 10.5281/zenodo.24839824 (https://doi.org/10.5281/zenodo.24839824).

## Use of AI
Claude (Anthropic; Opus and Sonnet models through Claude Code) wrote the model code, ran the simulations on rented
servers, scored them and drafted the reports and these records; a separate Claude session reviewed each report (its
rulings are in `records/audits/OWNER_QUEUE.md`). Gemini (Google) and Claude agents searched the literature; each value
taken from a paper is logged in `records/facts/facts.csv` with its source and how strictly it was checked. The author
chose the questions, targets, budget and scope, approved each test before it ran, and takes full responsibility.
The AI does not supply numbers: every number is computed from a saved run by a scoring script written before the data.

## Errata
Corrections are published as new versions of this record (Zenodo keeps every version under its own DOI) and listed
here. None yet.
