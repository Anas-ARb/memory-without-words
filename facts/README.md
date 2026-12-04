# facts/: the verified fact library

Rule (owner, 2026-11-03):

1. **Grep facts/ first.** Before any literature search, search facts/facts.csv (and facts/data_stats.csv for numbers
   from our own data analyses). Only search the literature for what is not already here, or to upgrade a tag.
2. **Cite the fact id.** Records (audits, DEVIATIONS, HANDOFF, TUNING_LOG, scripts) cite a number by its id, e.g.
   "F0012", "S0004", next to the value.
3. **Same-day entry.** Every newly verified number is added to facts.csv the day it is verified, with its tag, who
   checked it and how, and where it is used. A correction gets a new row (or an edited tag) with a note saying what
   changed and when; disagreeing sources keep both rows.
4. **Not in the model version hash.** facts/ is reference data, not model code. It is in no VERSION_FILES list, so
   editing it never changes a version hash. Checked 2026-11-03 by grep: the chain is a0/d13.py (base tuple of cpm/
   files and a0/d13.py), then a0/route.py, d16.py, d18.py, d20.py, d21.py, d27r.py, pkg.py and d36.py, each adding
   only cpm/circuit_*.py and a0/*.py files (a0/d11.py has its own cpm/-only tuple); no "facts" path appears in any of
   them, nor in any other file under a0/ or cpm/.

## Files

| file | what |
|---|---|
| facts.csv | one row per distinct literature fact or declared model constant (quantity, value, source) |
| data_stats.csv | every number computed from CRCNS hc-3 in this repo (regenerate, never hand-edit) |
| make_data_stats.py | regenerates data_stats.csv from results/hc3/rates.json (read-only on results/) |
| papers/INDEX.md | local paper copies (PDFs and text extracts are git-ignored for licensing) |

Regenerate data_stats.csv after re-running a0/hc3_rates.py:

    D:\PP\cell-place-memory\build\venv\Scripts\python.exe facts\make_data_stats.py

## facts.csv columns

id, quantity, value, units, region, species, prep, source, doi_pmid, location, tag, checked_by, date, used_in, note

- prep: in vivo / slice / model / review / derived
- tag:
  - VERIFIED: read in the full text at the location given
  - ABSTRACT-ONLY: only the abstract was read
  - MODEL-ASSUMPTION: a modelling or calibration choice (ours or a paper's model), not a biological measurement
  - NOT VERIFIED: not checked against a source (e.g. memory, secondary citation, owner's reading still to check)
  - DERIVED: our arithmetic from tagged inputs (the note names the inputs)
- checked_by: e.g. "agent 2026-11-03 (full text)", "owner", "Claude source check 2026-11-03"
- used_in: D-numbers, audit files or scripts citing the fact
- note: starts with the original record's tag ("record tag: ...") and the record file:line it was seeded from

Seeded 2026-11-03 from the literature records in audits/*.md and the source tables in DEVIATIONS.md, with the owner's
corrections of 2026-11-03. No new literature search was made for the seed.
