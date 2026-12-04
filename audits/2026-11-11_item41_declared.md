# Item 41 declared: first DG test, log-only (0 EUR, PC)

Declared 2026-11-11, before any lived-window DG or CA3 overlap was computed. Approved in OWNER_QUEUE (Item 40: "After 40b: declare Item 41 = the first DG test ... and run it").
- Design, lines D1 to D8, D2b and predictions: audits/dg_design_note.md, sections 3, 4 and 6 (commit 4d27b4c, then the D2b fix before any data).
- Tool: a0/dg_sep.py (read-only).
  - Unit check PASS: the chance Jaccard is 0.0319 by simulation against 0.0317 by the formula.
  - On a synthetic code, the GC rank correlation with input is 0.333, and 0.015 after the rows are permuted.
- **Data:** results/i38_cloud/results/i38. The 9 L1 jobs are scored for pass; the 9 g1 jobs are scored beside them, not for pass.
- **Output:** audits/scores/2026-11-11/dg41.json.
- **Cost and time:**
  - 0 EUR, no server, although Item 40 allows up to 2 EUR: the data already exist.
  - The PC free-memory check is done at launch (rule: at least 4 GB).
  - Expected wall time: 18 jobs x about 3 s load and score, plus the encoder build, so about 1 to 2 min.
- **Brakes:**
  - If D8 does not fail on the permuted rows (D2b or D4 still passing), the measure is broken: report and stop.
  - No model change follows from this item without a new item.
- **Predictions:** as in the note, section 6. There are 9:
  - D1 0.45; D2 0.55; D2b 0.85; D3 0.50; D4 0.85; D5 0.60; D6 0.85;
  - D8 0.85;
  - at least 5 of D1 to D7: 0.35.
- **D7 (second world):** D1 to D5 on the 4 world-1170 L1 jobs.
