# How to add an experiment

Every test in this project follows the same four steps. Following them is what makes a result believable.

## 1. Declare before you run
Copy `templates/declared_template.md` to `audits/<YYYY-MM-DD>_<short-name>_declared.md` and fill it in:
- the question, in one sentence;
- the five brain-way lines (region; separate module or not; what happens if it is missing; recall stays imperfect; behaviour comes from connections, not scripts);
- the runs (command, worlds, seeds, noise type);
- the **pass lines**, as numbers, decided now;
- your **predictions** with probabilities (for example "line L1 holds: P = 0.6");
- time and cost.
Commit it before running anything. The commit date is the proof that the lines came first.

## 2. Change the model only behind a switch
A new mechanism goes behind a switch that is off by default (an option of `a0.d47 job` or an environment variable), so every earlier result stays reproducible. Add an entry to `DEVIATIONS.md`. Re-implement published mechanisms from their equations and cite them; add the paper's values to `facts/facts.csv` with DOI and location.

## 3. Score with a script written first
Write `a0/score_<name>.py` before the data exists. It reads the run outputs and computes exactly the declared lines. Do not change it after seeing results; if it has a bug, say so in the report.

## 4. Report, including misses
Copy `templates/report_template.md` to `audits/<YYYY-MM-DD>_<short-name>_report.md`: the numbers, which lines passed or failed, the Brier score of each prediction ((P - outcome) squared; 0 is perfect, 0.25 is a coin flip), and what you learned. Lines are never moved after a result. Open a pull request with the declaration, the scorer, the report and the score file.

## Comparing runs
Only compare runs made with the same noise type and the same code switches. A different processor can change the last digits of results; compare like with like.
