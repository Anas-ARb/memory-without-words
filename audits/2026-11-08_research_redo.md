# Item 8: research redo of three negative claims (2026-11-08)

Research only, 0 EUR. Three Sonnet agents, one per claim, under the owner's research rule: many formulations, neighbouring fields, reviews, and citing papers. The full query lists and finding tables are in `audits/2026-11-08_research_redo_notes/redo_claim1.md` to `redo_claim3.md`.

**Read levels:** most hits were read as abstracts. The agents' fetch tool summarises page text, so the quotes are "as extracted". No number below feeds a design yet, so none was Opus-checked. If one is used, it gets checked first.

## Summary

- **Claim 1, a local rule that keeps same-memory inputs among co-active ones:** not found with these 53 queries.
  - **Closest leads:**
    - Onasch 2026 (Neuron, abstract only): branch-level disinhibition gates plasticity so overlapping assemblies are not overwritten. It is a gate, not purely local, and gives no precision number.
    - Baronig 2024 (Front Neurosci, full-text scan): branch clustering segregates contexts with up to 40% pattern overlap. It is cortex, not CA3.
  - **Against:** Kastellakis 2016 and Sehgal 2025 show memories close in time share branches (merging, our failure). Magó 2020 shows a dendritic spike also strengthens nearby non-synchronous inputs (over-selection).
- **Claim 2, presynaptic history gating:** the exact rule was not found with these 45 queries, but the old claim "none" was too strong. Weaker indirect forms exist:
  - Soares 2017: homeostatically strengthened synapses lose LTP through a presynaptic deficit.
  - Goussakov 2000: mossy LTP is lost after seizures.
  - Crawford 2011 and Chang 2010: silenced terminals cannot be woken by PDBu. These forms are slow and cell-wide.
  - Pelkey 2008: history switches presynaptic LTD to LTP, so the sign can flip.
  - **Against a fast block:** Doussau 2010 and Engert and Bonhoeffer 1997.
- **Claim 3, false cells or precision under a partial cue at 1,000+ cells:** not found with these 12 formulations.
  - **Nearest comparator:** Kopsick, Kilgore, Adam and Ascoli 2024 (J Comput Neurosci, main text). It has about 75k cells, assemblies of 50 to 600, a 50% cue and 1 to 50% overlap.
  - It reports reconstruction accuracy and a "pattern specificity" that falls with overlap (Fig 7), not cell counts.
  - Knoblauch's sparse-memory theory may print output errors per pattern, so it is a possible counter-example and is unread.

## Queries tried (counts; lists in the notes)

| Claim | Queries | Angles covered | Not reached |
|---|---|---|---|
| 1 local co-active selection | 53 | clustering, heterosynaptic competition and capture, branch plasticity, BTSP models, CA3 completion models, three-factor rules, engram allocation; citation graphs of Wu and Maass, Milstein | Bittner citations (rate limit); Cichon 2015, Losonczy 2008, Makara 2009, Fonkeu 2019, Mishra 2016 full texts |
| 2 presynaptic history | about 45 | presynaptic LTP, release-probability metaplasticity, bouton and axon resource limits, silent terminals, retrograde messengers, Aplysia, presynaptic budgets | Semantic Scholar, bioRxiv, Fiete 2010 itself |
| 3 false cells at scale | 12 (about 15 fetches) | completion accuracy, spurious activation, intrusions, crosstalk, sparse associative capacity, spiking assemblies, engram overlap | Guzman 2016 (403), Rolls and Treves, Willshaw, Knoblauch 2010 and 2020 full texts, Fiebig and Lansner 2017, Tome 2024 |

## What changes in our design

1. **Wording:**
   - The project's earlier "no published rule" and "no presynaptic precedent" become "not found with these N queries".
   - Claim 3 becomes "no cell-level false-cell count found; nearest comparator Kopsick 2024".
2. **Anti-tag:** cite it as a model hypothesis. If it is ever built, the better-supported forms are:
   - a mild gate that decays over hours to days;
   - or a presynaptic output budget or release ceiling (Bouchard 2015).
   Item 2 Part A already showed the hard 48 h block costs 63 to 66% of own repeats.
3. **Item 7 (event path) is unchanged.** The literature supports the view that a timing window alone writes both memories' inputs. That is exactly what the logger test measures, and the low prior (P 0.25 to 0.40) stands.
4. **Comparability:** also report Kopsick-style specificity and a Hamming error (Wu and Maass) next to precision, so a later write-up can be compared.
5. **To read before any claim goes into a write-up:**
   - Onasch 2026 and Baronig 2024 (claim 1);
   - Kopsick 2024 Fig 7 and its formula, and Knoblauch 2010 and 2020 (claim 3);
   - Fiete 2010 (claim 2).
   A next research item if the owner wants it.
