# Allocation size and interference: literature (topic C), 2026-11-07

Read-only literature step. No code change, no run, no design or recommendation. New facts: F1721 to F1733 in facts/facts.csv (check pending, Opus). Generic client name, no email or contact detail sent anywhere, no .env opened.

## Plain count

- Sources opened and read: 5 (Gastaldi 2021 = the PLOS Comput Biol 1009691 paper, full text; Treves and Rolls 1991, author PDF, OCR text; Tallman 2025 Sci Rep, full text; van der Plas 2024 Current Biology Dispatch, author manuscript; Schultz et al. 1997 arXiv, opened but gave no usable capacity number). Abstract only: 1 (Tsodyks and Feigelman 1988, IOP page, fetch-tool paraphrase). Not opened: 1 (Amit, Gutfreund and Sompolinsky 1987; Crossref returned no abstract). Not cited as read: Losey 2024 (the study the Dispatch comments on).
- Examples that give a number on how interference depends on coding level or sharing: 3 (Gastaldi 2021; Treves and Rolls 1991; Tsodyks and Feigelman 1988, abstract only). Fewer than the 5 asked for: the two journal items named in the brief carry no such number (see rows 4 and 5).
- Correction to the brief: PLOS Comput Biol 1009691 is Gastaldi et al. 2021, "When shared concept cells support associations: Theory of overlapping memory engrams" (a rate network, not a spiking model). It is already on file as F1649; this audit adds its settings.
- NOT FOUND in any opened source: a threshold stated as an absolute core size; a threshold stated as memories times core fraction for a network with designed sharing.

## Comparison table (our model first)

| # | Source | Network | Memory share of network | Memories | Overlap rule | Interference measure and value | Tag |
|---|---|---|---|---|---|---|---|
| 0 | Our CA3 model | 8,000 cells | cores 219 to 358 cells = 2.7 to 4.5% (DERIVED 219/8000, 358/8000); event ensemble 560 = 7%; largest core 59% of its ensemble | at least 15 cores, 9 groups (overlap check audit) | cores drawn from an event ensemble; same-place and same-memory cores share by design | cued cells also in another core 39.4% vs about 11.8% by random placement = 3.3x (range 3.0 to 3.6, one seed); own other-place cores 12 to 13x chance; other-memory sharing at chance: open | from 2026-11-07_membership_overlap_check.md rows 37, 38 (CORRECTED there) |
| 1 | Gastaldi 2021 (F1721 to F1726, F1649) | rate network, N = 10,000 (sims), 20,000, 100,000 (engram builder); all-to-all, dilution 0.8 tested | gamma = 0.2% (20 neurons per memory at N = 10,000; 200 at N = 100,000) | P = 16 in chain runs; load alpha = P/N up to 0.2 (Fig 2C) | two engrams share a fraction c of one engram; n = gamma c N; chance c = gamma | c_max = 22% (no inhibition): above it the second memory is always recalled with the first; with global inhibition J0 = 0.5 c_max = 50% and c_min = 5%; data c about 4 to 5% vs gamma 0.23% | VERIFIED (Results; Fig 2, 3) |
| 2 | Treves and Rolls 1991 (F1727, F1728) | autoassociative net of threshold-linear units, C inputs per cell; rat CA3 example C = 12,000 | sparseness a of the rate code | alpha_c = patterns per synapse (p/C); example alpha_c about 3 | random uncorrelated patterns, no designed sharing | capacity: alpha_c grows as (a ln(1/a))^-1 for small a; example about 36,000 memories (3 x 12,000 = 36,000, DERIVED check) | VERIFIED (abstract; OCR text; example digits OCR-garbled but fit the product) |
| 3 | Tsodyks and Feigelman 1988 (F1729) | 0/1 Hopfield variant | activity level p | p-dependent | correlated patterns allowed | capacity roughly (p abs(ln p))^-1 at low p | ABSTRACT-ONLY |
| 4 | Tallman, Steinmetz, Wixted 2025 Sci Rep (F1730) | human hippocampus single units, 736 neurons, 72,538 recordings | not stated | not stated | none tested; authors say overlap between sparse codes "cannot be ruled out" | skewness target vs foil 4.17 vs 3.05 (p = 0.070); Low-High encoding targets 6.79 vs 3.05 (p = 0.004) | NOT FOUND for any coding fraction or overlap; skew values VERIFIED (Table 1, 2) |
| 5 | van der Plas, Failla, Robertson 2024 Dispatch (F1731) | commentary; no model | "a tiny fraction of an available network"; "as few as 20 neurons" (printed claim, cites Robinson 2020) | n/a | none | argues small allocation minimises overlap and so interference; no number measured | VERIFIED as printed; the 20 is not in the Robinson 2020 abstract (it says "a small number of place cells"), full text not opened |
| 6 | On file, not reread | Luboeinski and Tetzlaff 2021: 1,600 E, assembly 150 (9.4%); about 100 fails, 150 marginal, 200+ works, over 500 self-sustained (F1046 to F1049). Kim and Kim 2025: engram about 10 cells (0.42% of 2,400) (F1340) | | | | single-assembly floors and ceilings; no interference between assemblies (F1718) | VERIFIED earlier |

## Answers to the three questions

1. How small a share does one memory get? Real concept-cell sparseness cited by Gastaldi is gamma about 0.23% (human MTL) and her simulations use 0.2%; the brief's 3 to 5% for CA3 is not given as an allocation size in any source I opened (Gastaldi's 4 to 5% is the shared fraction c between associated engrams, a different quantity). Dispatch: "as few as 20 neurons", secondary. Tallman 2025: no fraction printed.
2. What happens above it? Two different thresholds appear. (a) Capacity, Treves and Rolls and Tsodyks and Feigelman: the number of retrievable random memories falls as the code gets denser, alpha_c about (a ln(1/a))^-1. (b) Merging, Gastaldi: with fixed random sparse patterns the damage comes from the fraction of one engram shared with another, not from the engram's share of the network; above c_max = 22% (50% with inhibition) retrieval of single memories is lost.
3. Number of memories times core fraction, or absolute core size? In the capacity law the load is p relative to C (inputs per cell), and sparseness enters as a, a fraction; with sparse coding alpha_c does not depend on connectivity (Treves and Rolls point 3). So the law is in fractions and counts per synapse, not in an absolute core size. Gastaldi's c_max is a fraction and moves only modestly with load alpha = P/N (Fig 2B, curve not read) and not with the number p of mutually overlapping engrams. No source states an absolute-size threshold (NOT FOUND).

What each says about memories sharing cells: Gastaldi, sharing is needed (c above chance for chains, c_min = 5% at J0 = 0.5) and capped (c_max); chains used J0 swinging 0.7 to 1.2 with adaptation (settings below). Treves and Rolls and Tsodyks and Feigelman treat random patterns, so sharing is at chance (fraction a). Tallman: overlap not ruled out. Dispatch: assumes sparse allocation minimises overlap.

## Gastaldi 2021 settings (oscillating inhibition plus adaptation), all as printed

- Rate units, tau = 25 ms, rmax = 40 Hz, sigmoid b_hat = 100, h0_hat = 0.25 (static case). Weights w_ij = A/(N gamma (1 - gamma)) sum_mu (xi_j - gamma)(xi_i - gamma) (Methods eq 5).
- Inhibition term -J0(t)/(gamma N) sum r_j; J0(t) sinusoidal between 0.7 and 1.2, period T_J0 = 625 ms (Fig 4, 5 captions).
- Adaptation theta_i with tau_theta dtheta/dt = -theta + D_theta r; tau_theta = 1.125 s. D_theta numeric value: NOT FOUND in the text. "T = 3.75 ms" is printed in the same caption without a label.
- Chains: N = 10,000, P = 16, subgroups p = 2, 4, 16 share c = 20%, gamma = 0.2%. Independent engrams (c = gamma) give no chains.
- Fig 5E table of c_min and c_max versus gamma and b: an image, not read.

## Coding-level law and what it predicts for our numbers

Printed (VERIFIED, Treves and Rolls 1991 abstract): as a -> 0, alpha_c grows proportionally to (a ln(1/a))^-1. The proportionality constant is not in the abstract (NOT FOUND here).

DERIVED (a = n/8000, shown): 219/8000 = 0.0274, a ln(1/a) = 0.0274 x 3.597 = 0.0985; 281: 0.0351 x 3.350 = 0.1176; 358: 0.0447 x 3.107 = 0.1390; 560: 0.07 x 2.659 = 0.1861. So 1/(a ln(1/a)) = 10.2, 8.5, 7.2, 5.4. Ratio of the form between the smallest core (219) and the 560-cell ensemble: 0.1861/0.0985 = 1.9. Meaning: if capacity follows this form, a 560-cell memory would hold about 1.9 times fewer memories than a 219-cell one, other things equal. Our cores' spread (219 to 358) changes the form by 0.1390/0.0985 = 1.4.

Chance sharing between two independent cores of n cells (DERIVED n^2/N): 219 -> 47,961/8000 = 6.0 cells (2.7%); 358 -> 16.0 (4.5%); 560 -> 39.2 (7%). The model's measured sharing is 3.3x this for cued cells and 12 to 13x for same-memory cores (overlap check audit).

Limits stated plainly: the law is for random patterns without designed sharing; it gives a ratio, not a threshold in cells; Gastaldi's c_max is for fixed (not learned) weights in a rate network; no source here covers a spiking network with learned weights at N = 8,000.

## Every search and lookup (no email, generic client "litsearch-client")

| # | Engine | Query or target | Result |
|---|---|---|---|
| 1 | Europe PMC | TITLE "Memory modification without catastrophe" | 1 hit, PMID 38593772, no PMC full text |
| 2 | Europe PMC | TITLE "Neuronal allocation and sparse coding of episodic memories in the human hippocampus" | 1 hit, PMC12627520; full text XML read |
| 3 | Europe PMC | DOI 10.1371/journal.pcbi.1009691 | 1 hit, PMC8754331 (Gastaldi); full text XML read |
| 4 | Europe PMC | TITLE overlapping AND engram AND ABSTRACT inhibition AND adaptation | 0 |
| 5 | Europe PMC | EXT_ID 38593772 core record | abstract only |
| 6 | Crossref | works/10.1016/j.cub.2024.02.068 | reference list (Losey 2024, Robinson 2020 among them) |
| 7 | OpenAlex | works/doi:10.1016/j.cub.2024.02.068 | locations found: Glasgow eprints author manuscript |
| 8 | Semantic Scholar | same DOI | HTTP 429 |
| 9 | Direct fetch | Cell Press PDF | bot challenge page, not read; used Glasgow eprints PDF (pdftotext) instead |
| 10 | OpenAlex | 5 searches (Treves Rolls 1991; Tsodyks Feigelman; Amit Gutfreund Sompolinsky; Buhmann Divko Schulten; Willshaw/Gardner low activity) | all failed: free daily budget exhausted; no results |
| 11 | Crossref | bibliographic: What determines the capacity of autoassociative memories in the brain | found Network 2:371 (doi 10.1088/0954-898x_2_4_004) |
| 12 | Web search | Treves Rolls 1991 pdf oxcns | oxcns.org author PDF found and read (OCR) |
| 13 | arXiv | cond-mat/9704227 (Schultz, Panzeri, Rolls, Treves) | read; no capacity formula for CA3 recurrent net |
| 14 | Web fetch | IOP page for Tsodyks and Feigelman | abstract paraphrase only, full text paywalled |
| 15 | Crossref (fetch) | Amit, Gutfreund, Sompolinsky 1987, doi 10.1103/PhysRevA.35.2293 | metadata, no abstract; not opened |
| 16 | Europe PMC | DOI 10.1016/j.cell.2020.09.061 (Robinson 2020) | abstract read; no "20" |
| 17 | local | facts.csv grep (Treves, Tsodyks, Luboeinski, 1009691, allocation) | F1046 to F1049, F1340, F1649, F1718 found |

## Not reached

- Tsodyks and Feigelman 1988 and Amit et al. 1987 full text (paywalled); Treves and Rolls 1991 equations and page numbers (OCR garbled; abstract and one worked example legible).
- Gastaldi Fig 2B (c_max vs load) and Fig 5E (c_min, c_max table) values; D_theta.
- Robinson 2020 full text (source of "as few as 20").
- OpenAlex searches 10 (budget exhausted); Buhmann et al. 1989, Willshaw/Gardner not looked up.
