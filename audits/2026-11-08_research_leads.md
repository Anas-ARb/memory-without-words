# Item 9: research leads, full texts (2026-11-08)

Research only, 0 EUR. Three Sonnet agents (a, b, c), under the owner's research rule.
- **Notes:** queries, verbatim quotes and locations are in `audits/2026-11-08_research_leads_notes/leads_a.md` to `leads_c.md`.
- **Checked by Opus on the raw PMC text:** Baronig 2024 (PMC10864492) and Cichon and Gan 2015 (PMC4476301), the two papers that could shape a design.

## Summary

- **No full text read here gives a local rule that separates two memories active at the same time.** In every paper that separates memories, they are learned at different times, or a label or context signal is supplied from outside. Our failure case (two memories in the same visit) is untested in all of them.
  - **Onasch 2026:** read as the bioRxiv v1 full text (10.1101/2025.07.22.666089); the Neuron version was blocked.
    - An external context signal switches off one branch-specific inhibitory population (400 Hz to 0), which opens plasticity on that branch only.
    - **This makes our oracle explicit, not local.** It still needs a context line per memory and a memory-to-branch assignment set by hand.
  - **Baronig 2024 (full text, checked):**
    - The CAL rule clusters co-active inputs on one branch, with no memory index; a branch tunes to at most one pattern.
    - Patterns were 40 of 400 inputs with up to 40% pairwise overlap, but "sequentially presented ... P1 was first presented 80 times, followed by 80 presentations" of the next. So separation is in time, not within one co-active event.
    - It also needs dendritic branches, which our point-neuron CA3 lacks.
  - **Cichon and Gan 2015 (full text, checked):**
    - Spines active at the branch Ca2+ spike gain +74.7 +- 7.3% (peak dF/F0, n = 80). Spines active less than 5 s before a spike on another task's branch lose 38.6 +- 4.1%.
    - Branch overlap between the two tasks is under 10% in controls and about 40% with SST cells deleted or silenced.
    - Separation is by branch, and the two tasks are done at different times.
  - **Mishra 2016 (full text):** symmetric CA3-CA3 STDP, half-width 142 ms. "Everything co-active potentiates", like our model.
  - **Milstein 2021 (full text):** weak inputs potentiate and strong inputs depress, within about 6 s. It protects an older memory's strong synapses, but not two new co-active memories.
  - **Not reachable:** Losonczy 2008 and Makara 2009 (abstract only, paywalled). Fonkeu 2019 is an mRNA and protein transport model, not a competition rule.
- **Claim 3 (false cells per recalled pattern): not found with 22 queries.**
  - The only usable error measure is the Willshaw-net formula in Knoblauch, Palm and Sommer 2010 (full text, Sec 2.1.3, Appendix B): expected errors = l p10 + (n - l) p01.
  - For a part-cue at the Willshaw threshold, misses are 0, so precision = l / (l + (n - l) p01). Their examples are small (n = 1,000, one step, not spiking), with no raw false counts in the text.
  - **Other papers:**
    - Fiebig and Lansner 2017 (5,760 cells, 50% cue) and Tome 2024 (4,096 cells) score recall per pattern only.
    - Graham and Willshaw 1994 (precursor) counts false positives but defines capacity as the point of the first wrong bit.
  - **Not read:** Knoblauch 2016 and 2020, Treves and Rolls 1991, Willshaw 1969 (paywalled or 404).

## What changes in our design

1. **The memory-level gate stays an oracle, and no paper gives a local replacement for the co-active case.** Onasch shows what the oracle would be in biology: top-down disinhibition of one branch per memory, through VIP to SST cells. That is a context signal, not a synaptic rule. If the owner wants a biological story for the gate, this is it, and it needs a per-memory context input and branches.
2. **The one label-free route in the literature is branches plus time:** memories learned at different times end up on different branches (Baronig, Cichon and Gan). In our world, same-visit memories are written at the same time, so this would not separate them without staggering.
   - A cheap log-only check: how far apart in time are the two memories' plateaus within a visit? If they are several seconds apart, a Bittner-like asymmetric kernel (eligibility tau 1,196 ms, plateau tau 455 ms; abstract-level, NOT VERIFIED here) could favour the most recent memory.
   - Not proposed as a run; for the owner or the review assistant.
3. **Precision baseline:** the Knoblauch formula gives a computable Willshaw precision for our sizes (n = 8,000; l = 200 to 360; 50% cue).
   - This would be our own arithmetic, labelled DERIVED, a small writing-only item if wanted.
   - It would give the strict line (0.9) an external reference.
4. **Wording:** "not found with these queries" stays for claims 1 and 3. Kopsick 2024 stays the nearest network comparator.

## Queries tried (counts; full lists in the notes)

| Part | Queries | Read in full | Blocked |
|---|---|---|---|
| (a) Onasch, Baronig, citers | about 20 | Baronig (Europe PMC XML), Onasch bioRxiv v1 | cell.com 403; citers abstract or skim only (Berger and Agnes 2026 uses branch-selective inhibition to gate recall) |
| (b) output-error counts | 22 | Knoblauch 2010, Fiebig 2017, Tome 2024, Rolls 2013, Graham and Willshaw 1994 | OpenAlex and Semantic Scholar rate limits; Treves and Rolls 404 |
| (c) claim 1 leads | title and DOI searches for 6 papers; 614 Bittner citers screened by title, about 15 abstracts, 10 full texts | Cichon 2015, Mishra 2016, Milstein 2021 | Losonczy 2008, Makara 2009 paywalled |
