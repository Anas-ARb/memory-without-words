# CA3 ensemble overlap between memories or contexts: experimental data (topic C), 2026-11-07

Read-only literature step. No code change, no run, no recommendation. New facts: F1657 to F1672 in facts/facts.csv.

## Plain count

- CA3-specific studies with numbers I could read: 4 (Vazdarjanova and Guzowski 2004; Alme 2014; GoodSmith 2017; Bahar 2011).
  Alme 2014 numbers come from a fetch-tool summary of the PMC page (tag UNCHECKED-SUMMARY), not read by me.
- CA3 studies with a result in text but numbers only in figures: 3 (Schmill 2023 zif268; Denny 2014 CA3 reactivation; Czerniawski/neuroinflammation 2014 Arc/Homer1a, text only says CA3 similarity is lower in saline rats; no values taken). Leutgeb 2004 is ABSTRACT-ONLY (F0623).
- NOT FOUND: any CA3 c-Fos, TRAP, Arc-CreER or tagging study giving the overlap of two different memories' engrams against chance; any CA3 two-photon or miniscope study giving cross-context overlap. CA3-specific data are scarce and come almost all from catFISH and tetrode work in rats. A search cannot prove absence.
- Not mixed: CA1 and DG are listed separately below.

## Table 1. CA3 (the measures asked for)

| Study | Method | Two experiences | Gap | Active per experience | Overlap observed | Chance | Ratio | Tag |
|---|---|---|---|---|---|---|---|---|
| Vazdarjanova and Guzowski 2004 (F1657, F1659, F1054) | Arc/Homer1a catFISH, rat, n = 4 per group, about 243 CA3 cells per rat | A then A (same environment) | 20 min rest | about 18% (F1054) | similarity 0.81 +- 0.03 | similarity 0 by construction | see derived rows | VERIFIED (Results, Fig 4 text, Methods) |
| same | same | A then B (two different environments) | 20 min | about 18% | similarity 0.02 +- 0.06 (p = 0.61 vs 0) | 0 | about 1.09 | VERIFIED |
| same (F1660) | same | A then A' (objects changed, objects rearranged, distal cues changed) | 20 min | about 18% | intermediate, equal across the 3 groups (p > 0.82); CA3 above CA1 (p = 0.001); mean not in text | 0 | not available | VERIFIED text; FIGURE not read |
| Alme 2014 (F1106, F1665, F1666) | tetrodes, rat, 11 rooms, 342 CA3 cells | different rooms (55 pairs per rat) | within a day | 46.1 +- 8.6 active per room (summed over rats) | not different from shuffled (Z = 0.51, P = 0.61); same room repeats higher (Z = 10.4); PV r different rooms 0.08, same room 0.65 | shuffled data | about 1 | UNCHECKED-SUMMARY |
| GoodSmith 2017 (F1279, F1282, F1662, F1663) | tetrodes, rat, 4 rooms | different rooms | same day | 29% of CA3 cells per room | rate overlap 0.13 +- 0.01 = shuffled (p = 0.43); ratemap correlation above shuffle 95th percentile in 7/227 = 3.08% | 5% expected | about 0.6 of the 5% line (DERIVED 3.08/5) | VERIFIED |
| Bahar 2011 (F1010, F1667, F1668) | tetrodes, rat | same room, two tasks (STD, SW) | session to session | not read | CA3 place fields stable on same arm 62% | 25% | 2.5 (DERIVED 62/25) | VERIFIED |
| same | same | different room and cues (STD1 vs ALT1) | session to session | not read | 80% of CA3 fields active in one session only; rate change equals independent remapping (0.85 vs 0.77) | independent remapping | about 1 | VERIFIED |
| Denny 2014 (F0555, F1297, F1671) | ArcCreER x EYFP tag at fear conditioning, c-fos at recall, mouse | tagged context A, recall in A or novel B | 5 d | not stated here | EYFP+ share of c-fos+: A 4.04% recent, 1.63% remote; A greater than B (p = 0.03); B value not in text | none given | not available | VERIFIED text; FIGURE not read |
| Leutgeb 2004 (F0623) | tetrodes, rat | rooms with common elements | days | not read | CA3: distinct subsets in each room, regardless of room similarity | not read | not available | ABSTRACT-ONLY |
| Schmill 2023 (F1670) | zif268 catFISH | AA vs AB | not read | CA3 about 3x DG | similarity AA above AB in every CA3 subregion; CA3a/b above DG for AA | not read | not available | VERIFIED text; FIGURE not read |

Same context visited twice (ceiling): CA3 similarity 0.81 +- 0.03 (F1657); Alme same-room population-vector r 0.65 successive, 0.49 non-successive (F1666, unconfirmed summary); Bahar CA3 stable 62% (F1667).

## Table 2. Derived measures for Vazdarjanova and Guzowski 2004 (F1661)

Formula (Methods, F1659): similarity S = (D - E1 x E2) / (min(E1,E2) - E1 x E2), D = share of all cells double-labelled.
Rearranged: D = E1 x E2 + S x (min - E1 x E2). Assumption (stated in F1661): E1 = E2 = p, p = 0.18 CA3 (F1054) and 0.35 CA1.

| Case | p | chance D = p x p | D = p^2 + S(p - p^2) | D / p (overlap as fraction of one ensemble) | D / chance |
|---|---|---|---|---|---|
| CA3 A/A, S = 0.81 | 0.18 | 0.0324 | 0.0324 + 0.81 x 0.1476 = 0.0324 + 0.1196 = 0.152 | 0.152 / 0.18 = 84% | 0.152 / 0.0324 = 4.7 |
| CA3 A/B, S = 0.02 | 0.18 | 0.0324 | 0.0324 + 0.02 x 0.1476 = 0.0354 | 0.0354 / 0.18 = 19.6% | 1.09 |
| CA1 A/A, S = 0.76 | 0.35 | 0.1225 | 0.1225 + 0.76 x 0.2275 = 0.1225 + 0.1729 = 0.2954 | 84% | 2.4 |
| CA1 A/B, S = 0.18 | 0.35 | 0.1225 | 0.1225 + 0.18 x 0.2275 = 0.1634 | 47% | 1.33 |

Reading: for two different environments the CA3 overlap as a fraction of one ensemble (19.6%) is the chance value (18%); CA1 is above it (47% vs 35%). Maximum possible ratio for CA3 at p = 0.18 is 1/0.18 = 5.6.
Union of two independent environments in CA3 at chance: 2 x 0.18 - 0.0324 = 32.8% of CA3 (DERIVED; observed A/B gives 0.36 - 0.0354 = 32.5%).

GoodSmith chance for being active in at least 2 of 4 rooms with 29% active per room (F1664): 1 - 0.71^4 - 4 x 0.29 x 0.71^3 = 1 - 0.2541 - 0.4152 = 0.331. The observed fraction of CA3 cells active in 2 or more rooms was not read.

## Table 3. CA1 (separate)

| Study | Method | Experiences | Gap | Result | Chance | Tag |
|---|---|---|---|---|---|---|
| Vazdarjanova and Guzowski 2004 (F1658, F1054) | catFISH, rat | A/A; A/B | 20 min | active about 35%; S A/A 0.76 +- 0.10; A/B 0.18 +- 0.08 (above 0, p = 0.02) | S = 0 | VERIFIED |
| Cai 2016 (F1669) | miniscope and TetTag, mouse | two novel contexts | 5 h vs 7 d | 5 h overlap above chance, higher than 7 d (t7 = 3.00, p = 0.02); 7 d at chance; values in figures | GFP/DAPI x ZIF/DAPI | VERIFIED text; numbers FIGURE not read |
| Bahar 2011 (F1667, F1668) | tetrodes | same room different task; different room | session | CA1 stable 32% (same room), 29% (different room); binary 60% | not given | VERIFIED |
| Ziv 2013 (F1109) | calcium imaging, mouse | same environment, any two days | days | about 15 to 25% overlap | not read | ABSTRACT-ONLY |
| Priestley 2022 (F0090, F0171) | calcium imaging, mouse | place-cell sets between contexts | not read | below 4% | not read | VERIFIED (earlier row) |

## Table 4. DG (separate)

| Study | Method | Result | Tag |
|---|---|---|---|
| GoodSmith 2017 (F1662) | tetrodes, rat, 4 rooms | 9% of granule cells active per room; only one granule cell active in more than one room; rate overlap 0.15 +- 0.02 equals shuffle (p = 0.45) | VERIFIED |
| Schmill 2023 (F1670) | zif268 catFISH | DG similarity AA above AB; AA lower than CA3a/b; numbers in figure | VERIFIED text; FIGURE not read |
| Denny 2014 (F1671) | ArcCreER tag, Arc at recall | DG EYFP+/Arc+ greater in context A than B (p < 0.0001); no values in text | VERIFIED text |

## Comparison with the model

Model figures from audits/2026-11-07_fc_false_cells.md (lines 45, 66) and audits/2026-11-07_g2_split_and_burst_design.md (line 38). Chance for the "in another core" measure assumes k other independent cores each 281/8000 = 3.5%: chance = 1 - (1 - 0.035)^k. The audits do not state k for each measure; ranges shown.

| Model measure | Model | Data measure | Data | Chance for same measure | Ratio to chance |
|---|---|---|---|---|---|
| Core size | 281 of 8,000 = 3.5% | Share of CA3 active in one context | about 18% (F1054); 29% (GoodSmith, F1279) | n/a | model is 18/3.5 = 5.1x sparser than catFISH; the Cupolillo RAM engram fraction 3.54% (F1301) matches the model core |
| Union of cores | 14% of CA3 (1,125 cells) | Union of two different environments | 32.8% of CA3 at chance, observed about 32.5% (DERIVED) | 4 independent cores of 3.5%: 1 - 0.965^4 = 13.3% | model 14 / 13.3 = 1.05 (union is what independence gives) |
| Cells of one memory's cued half also in another core | 40% | Two different environments, CA3, as a fraction of one ensemble | 19.6% against chance 18% (Vazdarjanova A/B, DERIVED) | k = 3: 1 - 0.965^3 = 10.1% | model 40 / 10.1 = 4.0 (data about 1.09) |
| Danger core shared with its own cores at other places | 32% | Same-context, changed cues (A/A') | CA3 similarity intermediate, mean not in text | k = 2: 6.9%; k = 3: 10.1% | 32 / 10.1 to 32 / 6.9 = 3.2 to 4.6 |
| Bite core shared with its own cores at other places | 21% | same | same | k = 2: 6.9%; k = 3: 10.1% | 21 / 10.1 to 21 / 6.9 = 2.1 to 3.0 |

Matching, stated plainly:
- The closest data match to the model's "another memory" is two different rooms in CA3. Measured overlap there is at chance (ratio about 1.0 to 1.1; Vazdarjanova, Alme, GoodSmith, Bahar binary 80%). The model's 40% is about 4 times its chance value, so the model overlaps more than the rat CA3 does between different rooms.
- The model's shared fractions are closer to the data for partial overlap between similar contexts (A/A'), but no numeric A/A' CA3 value was readable, so no ratio can be computed. Same-context ceiling: similarity 0.81 (84% of one ensemble).
- The model's union (14%) equals independence; the data union for two rooms (about 33%) is also independence. Only the pairwise sharing differs.
- No data match: the cued-half measure (a pattern-completion cue half) has no counterpart in any study found; engram overlap between two memories in CA3 by c-Fos or TRAP is NOT FOUND; time between experiences matters in CA1 (Cai 5 h vs 7 d) but no CA3 time-gap data were found.
- Caveats: catFISH reports cells above an IEG threshold within about 20 min and the paper says similarity may overestimate overlap if fields move; p = 0.18 is the all-group mean, not the A/A or A/B group value; k in the model chance column is an assumption.

## Search log (every search run)

Engine for 1 to 20: Europe PMC REST search (www.ebi.ac.uk/europepmc/webservices/rest/search), called with a generic client name, no contact details. Result = hit count.

| # | Query | Hits | Useful |
|---|---|---|---|
| 1 | ABSTRACT:"catFISH" AND ABSTRACT:"CA3" AND ABSTRACT:"overlap" | 1 | yes (Vazdarjanova 2004) |
| 2 | ABSTRACT:"Arc" AND "CA3" AND "CA1" AND "ensembles" AND "overlap" | 2 | yes (same; Czerniawski 2014) |
| 3 | TITLE:"engram" AND ABSTRACT:"CA3" AND ABSTRACT:"overlap" | 0 | no |
| 4 | ABSTRACT:"calcium imaging" AND "CA3" AND "remapping" AND "contexts" | 0 | no |
| 5 | Ensemble dynamics of hippocampal regions CA3 and CA1 Guzowski | 57 | no (reviews on engrams) |
| 6 | "Arc" AND "CA3" AND ("two contexts" OR "two environments") AND "overlap" AND (rat OR mouse) | 48 | yes (Schmill 2023) |
| 7 | TITLE:"CA3" AND TITLE:"remapping" AND (TITLE:"calcium" OR "two-photon" OR "imaging") | 0 | no |
| 8 | Hainmueller Bartos dentate gyrus CA3 CA2 imaging | 46 | no |
| 9 | engram overlap CA3 two contexts c-Fos reactivation chance | 43 | no (no CA3 overlap vs chance in titles) |
| 10 | Neunuebel Knierim CA3 DG pattern separation remapping | 42 | no |
| 11 | ABSTRACT:"CA3" AND "Fos" AND "overlap" AND "chance" | 0 | no |
| 12 | ABSTRACT:"Homer1a" AND "CA3" AND "overlap" | 2 | partly (Hippocampus 2022 abstract only; Czerniawski 2014) |
| 13 | Marrone Arc catFISH CA3 dentate gyrus transverse axis | 2 | no (Marrone paper itself not found) |
| 14 | Chawla Arc catFISH dentate gyrus sparse | 11 | no |
| 15 | AUTH:"Guzowski" AND "CA3" AND "Homer 1a" | 0 | no |
| 16 | TITLE:"CA3" AND "ensembles" AND ("context" OR "contextual") AND ABSTRACT:"overlap" | 2 | no (repeats) |
| 17 | ABSTRACT:"CA3" AND "cFos" AND "tdTomato" AND "overlap" AND "context" | 0 | no |
| 18 | EXT_ID:25489089 (Alme abstract) | 1 | yes |
| 19 | EXT_ID:15272123 (Leutgeb 2004 abstract) | 1 | yes |
| 20 | Cai 2016 title query | 5 | yes (Cai 2016) |

Full-text reads (not searches): PMC6729865 via pmc.ncbi.nlm.nih.gov HTML (Europe PMC XML gave HTTP 500); PMC10611715 via Europe PMC XML; PMC4160778 via PMC HTML; PMC4169172 via PMC HTML; PMC5300955 and PMC5063500 via NCBI BioC JSON; PMC4284589 via WebFetch only (BioC and Europe PMC XML failed; summary tool read it); PMC5491840 blocked by a bot check, not read; local text facts/papers/text/zns12270.txt (Bahar 2011); facts.csv grep for overlap, engram, catFISH, remap. A fetch of a guessed Cupolillo PMC address returned 404 and was dropped.

## Not obtained

- Numeric A/A' CA3 similarity and per-group CA3 active fractions (Vazdarjanova Fig 3c, Fig 4).
- Alme 2014 numbers confirmed in full text (only the fetch-tool summary).
- Numeric CA3 values in Schmill 2023, Denny 2014 context B, Czerniawski 2014, Cai 2016 (figures).
- Leutgeb 2004 full text; Hippocampus 2022 (Homer1a CA3 decorrelation) full text; Marrone et al. CA3 transverse catFISH.
- Any CA3 engram-overlap-versus-chance and CA3 calcium-imaging cross-context overlap.
