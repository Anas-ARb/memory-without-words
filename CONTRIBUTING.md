# Contributing

Thank you for helping. This is an open, experimental study: findings, reviews, fixes and new tests are all welcome. Please send them to **this repository** as pull requests, so the whole record stays in one place.

## What helps most
- **Data:** hippocampal recordings across days (CA3 or CA1 ensembles at known places), replay rates during rest and sleep, measured inhibitory plasticity onto CA3 cells.
- **Review:** places where the model, the method or a report is wrong. Critical reviews are the most useful.
- **Replication:** rebuilding one result independently, or rerunning a declared test.
- **Code:** fixes, speed-ups that keep results identical (or statistically equivalent, declared first), new mechanisms with their sources.

## How
1. Fork the repository and create a branch.
2. For a **new test or model change**, add a declaration first: `audits/<YYYY-MM-DD>_<name>_declared.md` with the question, the pass lines, your predictions with probabilities, and the run plan. Commit it before you run anything. Then add the report (`..._report.md`) with the results scored against the declaration. Lines are never moved after a result.
3. For a **model change**, add an entry to `DEVIATIONS.md` and keep the default path unchanged (a switch, off by default) unless the change is agreed.
4. For **values from papers**, add a row to `facts/facts.csv` with the DOI or PMID and where in the paper the value is.
5. Open a pull request describing what you did and what you found. Say if AI tools were used and for what.

The author reviews every pull request and merges what is approved. Discussion happens in the pull request or in an issue.

## Licence of contributions
By contributing you agree that your contribution is licensed under the repository's licence, [CC BY-NC-SA 4.0](LICENSE), and that you are credited in the commit history and, for substantial findings, in the next report. Do not submit material you do not have the right to share (for example third-party paper PDFs or data under other terms).
