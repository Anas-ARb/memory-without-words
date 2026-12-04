# Item 13, line 8 (updates a memory on recall): NEEDS-OWNER (2026-11-08)

Code reading only, 0 EUR, nothing built or run.

## Summary

- **In the current model a recall cannot change the memory, by construction.** So the test as proposed (one 50% cue with plasticity on, then re-probe) would show "no change" without telling us anything.
- **Why:**
  - The only plasticity on CA3 to CA3 inputs (set 3) is Q6b. Q6b raises an input only onto a cell with a D36a plateau (`a0/q6b.py`, header).
  - D36a schedules plateaus only while an event group is on in a plastic window (`a0/d36.py:270`: `if self.sched and trig and c.eli_groups and self.frozen is None`).
  - Set 3's own pair-STDP step is held at 0 and checked every call (D47 C2, `a0/d36.py`).
  - A recall cue is place off and event off (BS0 probe, `a0/cue30.py`), so it gets no plateau and no Q6b raise.
- **With plasticity on, the only possible change in a recall window is the base's slow terms:** the per-cell sum normalisation, forgetting decay, and set 4 homeostasis from day 3. None of these is memory-specific.
- **So a meaningful update-on-recall needs one new model rule: what makes a plateau during recall.** That is a model change (a new MODEL-ASSUMPTION), not a probe flag. Per the queue rules, I stopped here and did not invent it.

## Options for the owner (each needs a declaration before any run)

| Option | Plateau rule at recall | What it tests | Cost |
|---|---|---|---|
| A | Cells the cue recruits (uncued core cells that fire) get D36a plateaus with the same per-cell probability law, inside one recall window. The memory gate tags them for the cued memory. **[ORACLE]** | Recall strengthens what was recalled (reconsolidation-like) | Python flag, resumed day-5 states, 8 jobs on the PC, about 15 min, 0 EUR |
| B | A re-exposure: the cued memory's event is on for one window at a non-memory place, with the normal D36a schedule | Update when the event recurs in a new context (adds a place to the memory) | Same, 0 EUR |
| C | No plateau at recall (status quo). Run the literal test only to measure the slow-term drift | Confirms no update; a control for A or B | Same, 0 EUR |

**Lines as proposed in Item 13** (apply to A or B):
- The recalled memory's recruited is not lower, and strict precision stays >= 0.9.
- G2 8 of 8.
- Added raises are reported by source: cued memory only, or other memories.

**Link to line 7:** recall now favours the newest cells (0.40 for first-visit cells, 0.76 for visit 4). Under option A, recall would raise mainly the inputs of cells that fire, so it would likely deepen that recency bias. That is a prediction to declare if A is chosen.

**Status:** NEEDS-OWNER (choice of A, B or C, or another rule).
