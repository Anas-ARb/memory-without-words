# Where memory identity could come from without labels: short list (2026-11-07)

Owner request: a short written list before any run. Literature: audits/2026-11-07_identity_sources_literature.md (Sonnet agent; abstracts only for most papers, new numbers UNVERIFIED unless they carry a fact id).

**The case to solve:** two memories cued in the same visit, at the same place. The local-rule study kept same-visit other-memory cells as often as own-memory cells (71% vs 71%), so any source has to separate events that overlap in time. **No source found in the literature is shown to do that.** Every separation result found is for events with different input, hours to days apart, or different tasks.

## 1. DG event separation

- **Idea:** mossy-fibre input gives each event its own sparse CA3 subset, so cells driven together by DG share an identity.
- **Blocker in our model (checked in code, cpm/circuit.py:125 to 128):** DG gets only EC place input (plus its own interneurons); no event input reaches DG. Same-visit memories at one place get the same DG drive, so DG cannot separate them as built. Leutgeb 2007 (abstract): DG separation follows differences in its input.
- **What it would need:** an event (LEC-like) to DG path, a model change; then a readout that a CA3 to CA3 synapse can use locally (for example a few-ms co-firing window from a shared mossy source).
- **Tests before any run:**
  - (a) Log-only: are same-visit memories' CA3 event ensembles (set 2) already more different than two cues of the same memory? If not, nothing downstream has identity to copy.
  - (b) Log-only: do own-memory pre cells fire within a few ms of the post plateau more than same-visit other-memory pre cells? Our windows went down to 50 ms; this tests 5 to 10 ms.
- **Kill:** if (b) gives AUC under about 0.6, a timing readout of a shared source has nothing to use.

## 2. A slow cell-level tag (CREB, excitability, synaptic tagging and capture)

- **Idea:** cells of one event keep a slow mark (hours) that later plasticity reads.
- **Sign is wrong for our case:** events close in time share cells and are linked (Cai 2016, Rashid 2016, abstracts; windows of about 5 h and 6 h UNVERIFIED). A slow tag would merge same-visit memories, not split them.
- **Where it could still help:** across visits. Most false-cell strong inputs were made in other visits (82%).
- **Test before any run (log-only, 0 EUR):** a per-cell recent-plateau trace (tau 3 h) at each raise. Does it rank own-memory raises above other-memory raises, within a visit and across visits, reported separately?
- **Kill:** AUC under about 0.6 across visits. Within a visit, we expect about 0.5.

## 3. A different storage layout

**3a. Dendritic branches.**
- **Idea:** co-active inputs cluster on one branch, and branch competition (SOM-like inhibition) sends different events to different branches (Cichon and Gan 2015, different tasks in different sessions; Losonczy 2008 branch strength).
- **What it would need:** a branch state per CA3 cell. This is a kernel change and needs owner approval.
- **Test before any run (log-only):** assign synapses to 8 random branches (seeded). For false cells, count own-core against other-core pre cells on the busiest branch.
- **Kill:** if random assignment already mixes them in proportion, branches need a learned allocation, and that is the same problem one level down.

**3b. A separate index (Teyler and DiScenna).**
- **Idea:** CA3 stores an index, and content stays in cortex.
- **What it would need:** a new population. It moves the allocation problem into the index layer rather than solving it.
- **Test before any run (log-only):** is there any per-memory feature (not per visit) in the inputs an index could receive?
- **Kill:** if none, an index can only be per visit.

## Order if the owner wants to pursue this

1. Tests 1a, 1b, 2 and 3a, all on existing logs (S12 / w1a), PC, 0 EUR, about an hour of compute in total (estimate, not measured).
2. A family that fails its test needs no run.
3. If 1a fails (no identity in the event ensembles), identity has to come from the event input itself, so every family above depends on it. The first model change would then be how events reach the hippocampus, an owner decision.
