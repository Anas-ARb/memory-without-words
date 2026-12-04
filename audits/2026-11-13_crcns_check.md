# CRCNS hippocampus check (Item 51), 13 Nov 2026

Checked by: agent (Sonnet, Item 51). Web reading only. Nothing downloaded, no account, no email, no .env read. facts/facts.csv was NOT edited. All page facts below come from the web fetch tool, which returns a summary of each page (not raw text). Sizes are from the "About hc-N" pages, which are at https://crcns.org/data-sets/hc/hc-N/about-hc-N (this URL form worked for hc-17, 3, 7, 22, 16, 11, 19, 30, 31).

Result in one line: only hc-3 (already analysed here), hc-17 (mouse DG) and hc-6 (rat CA3 and CA1) bear on our open lines. hc-17 is small (0.42 GB) but its paper gives no rates in text. The hc-6 About page could not be read.

## Table, ranked by which open line it could answer

Our targets: DG GC active fraction 16.6%, DG rate 0.24 Hz, CA3 0.34 Hz, CA1 0.32 Hz, G2 wrong-place firing (<= 1.25 x no-learning baseline).

| rank | data set | size GB | animals / cells | format | regions | paper | the one number it could give | download needed |
|---|---|---|---|---|---|---|---|---|
| 1 | hc-17 | 0.42 | WT mice, number of mice and cells not on page | custom binary, PDF description | DG (some CA3/CA1), tetrodes | van Dijk and Fenton 2018 Neuron, doi:10.1016/j.neuron.2018.04.018 (bioRxiv 10.1101/235473); data DOI 10.6080/K0Q23XDV | mouse DG single-unit mean rate and the share of cells above a rate floor (our 0.24 Hz, 16.6% active); in-field vs out-of-field rate per cell (G2 analogue in DG) | yes (0.42 GB) |
| 2 | hc-6 | NOT READ (About page not reachable; 404) | rats; Karlsson, Carr, Frank; at least 5 animals named in a later Dryad record, number for hc-6 unconfirmed | NOT READ | CA1 and CA3 (or MEC and CA1), W-tracks identical geometry, visually distinct | data DOI 10.6080/K0NK3BZJ; paper not named on the page I could read (likely Karlsson and Frank 2009 Nat Neurosci, NOT CONFIRMED) | CA3 vs CA1 firing at the wrong track (identical geometry, other room): the G2 analogue across two places | yes (size unknown; ask owner) |
| 3 | hc-3 | 433 (442 sessions, 204.5 h) | 11 rats; 7,737 neurons | tar.gz per session; spikes, LFP, positions | CA1, CA3, DG, EC2 to EC5 | Mizuseki et al. 2014 F1000Research 3:98, doi:10.12688/f1000research.3895.2 | already analysed in this repo (data_stats.csv F1217 to F1222). DG could be added: 66 DG principal cells only in the 2013 paper's count | already done for CA3; DG/CA1 would need a re-read of local copy if we still hold it |
| 4 | hc-7 | 0.22 | mice P19 to 25, slices; cell count not on page | tab ASCII and 4-byte float binary | CA3 | Kohus et al. 2016 J Physiol, doi:10.1113/JP272231; data 10.6080/K0MK69T5 | PV and CCK IPSC amplitude, rise, decay, short-term plasticity for CA3i weights | yes (0.22 GB), slice data, not rates |
| 5 | hc-22 | 0.72 | 12 mice; 1,326 CA1 neurons | MATLAB | CA1 | Jercog et al. 2018 bioRxiv, doi:10.1101/433516 | CA1 drift and remap across 3 enclosures over 10 days (line C2, C3) | yes (0.72 GB) |
| 6 | hc-16 | 0.50 | WT and Fmr1-null mice; cell count not on page | custom binary | CA1 | Talbot et al. Neuron (page: in press); Dvorak et al. PLoS Biol; preprints 10.1101/152462, 10.1101/152488; data 10.6080/K01V5C44 | mouse CA1 baseline rate and place-field share (WT arm only) | yes (0.50 GB) |
| 7 | hc-30 | 0.136 | 12 mice; 27,898 cells in 110 sessions (151 to 497 each, median 235) | MATLAB | CA1 calcium imaging | Hazon et al. 2022 (journal not on page); data 10.6080/K0GH9G5X | CA1 place-field reliability and noise correlations; calcium, not spikes, so not a rate target | yes (0.136 GB) |
| 8 | hc-31 | 8.4 | 5 rats; cell count not on page | MATLAB, Neuralynx .ncs | dorsal CA1 | Rich, Liaw, Lee 2014 Science 345:814, doi:10.1126/science.1255635 | CA1 fields per cell on a 48 m track (multi-field statistics); abstract says 253 putative pyramidal cells | yes (8.4 GB) |
| 9 | hc-11 | not stated on page | 4 rats; 8 bilateral recordings; cell count not stated | Buzsaki lab format plus .mat | CA1 | Grosmark and Buzsaki 2016 Science 351:1440 (PMID on page, no DOI); data 10.6080/K0862DC5 | rate diversity and sleep replay of new sequences | yes (size unknown) |
| 10 | hc-19 | 53 | 1 rat; no spike sorting | Neuralynx, HDF5, NumPy, YAML | CA1 | Ciliberti, Michon, Kloosterman 2018 eLife; data 10.6080/K0PN93T4 | replay detection only; not a rate target | yes (53 GB), low value |

Answers to the owner's examples:
- GC active fraction and rate in mouse DG: hc-17 could give it. Its paper reports no GC rate in the text (see below).
- CA3 vs CA1 out-of-field: hc-6 (rat) is the only CRCNS set built for it. Could not confirm size or cell counts.
- Subfield mean rates: hc-3 (done). Mizuseki and Buzsaki 2013 give the rates only as figures (Fig 1B, Fig S1), not in text.

## Numbers we can take from papers now

Columns: id,quantity,value,units,region,species,prep,source,doi_pmid,location,tag,checked_by,date,used_in,note

```
NEW,Putative granule cells and mossy cells recorded,586 GCs and 500 MCs,cells,DG,mouse,in vivo,Senzai and Buzsaki 2017 Neuron,PMC5293146,Results (Identification),VERIFIED,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"fetch-tool summary of full text, not Opus-checked; 16 mice implanted; GC rates NOT in text (Fig 2A only)"
NEW,Granule cells with two or more place fields,6.6% of recorded GCs (vs 57.8% of MCs),percent,DG,mouse,in vivo,Senzai and Buzsaki 2017 Neuron,PMC5293146,Results (Spatial and memory properties),VERIFIED,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"most GCs have none or one field; fetch-tool summary of full text"
NEW,GC peak firing rate relative to CA3 and mossy cells,"less than half of CA3 and MC",ratio (qualitative),DG,mouse,in vivo,Senzai and Buzsaki 2017 Neuron,PMC5293146,Discussion (Differential context-sensitivity),VERIFIED,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"qualitative; GCs fire most in NREM, similar in wake and REM (Results)"
NEW,Granule cells with significant open-field place fields,30 of 247 GCs (about 12%, our arithmetic),cells,DG,mouse,in vivo,Senzai and Buzsaki 2017 Neuron,PMC5293146,Figure 6C legend,VERIFIED,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"paper does not give a fraction; criteria differ from other analyses; DERIVED share"
NEW,DG place cells among recorded DG cells,45 of 133 (5 mice) environment experiment; 42 of 113 (6 WT mice) place avoidance experiment,cells,DG,mouse,in vivo,van Dijk and Fenton 2018 Neuron,doi:10.1016/j.neuron.2018.04.018 ; PMC6066591,Results (DG place field remapping; DG-dependent memory discrimination),VERIFIED,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"fractions 34% and 37% are our arithmetic; GC vs MC not separated; this is the paper behind hc-17; rates only in Table S1 (supplement NIHMS962009-supplement-1.pdf, not read)"
NEW,Fields per DG place cell,circular enclosure 1.48 +- 0.19; modified enclosure 2.70 +- 0.20,fields per cell,DG,mouse,in vivo,van Dijk and Fenton 2018 Neuron,PMC6066591,Results (DG place field remapping),VERIFIED,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"mixed GC and MC population"
NEW,Granule cell vs mossy cell chance of spatial firing,GC about 2/3 as likely as MC,ratio,DG,mouse,in vivo,van Dijk and Fenton 2018 Neuron (cited expectation),PMC6066591,Results (DG place field remapping),VERIFIED,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"authors cite this; not their own measurement"
NEW,Principal neurons recorded per region (hc-3 source cells),CA1 3541; CA3 962; DG 66; EC2 491; EC3 576; EC5 559 (11 rats),cells,hippocampus and EC,rat,in vivo,Mizuseki and Buzsaki 2013 Cell Rep 4:1010,doi:10.1016/j.celrep.2013.07.039 ; PMC3804159,Experimental Procedures (Data collection and cell type classification),VERIFIED,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"DG n=66 is too few to give a DG rate target; interneurons 468 CA1, 216 CA3, 52 DG, 85 EC2, 217 EC3, 94 EC5"
NEW,Range of mean principal-cell rates,0.001 to 10,Hz,hippocampus and EC,rat,in vivo,Mizuseki and Buzsaki 2013 Cell Rep 4:1010,PMC3804159,Results (Long-tail section),VERIFIED,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"three orders of magnitude; per-region means only in Fig 1B and Fig S1, not in text"
NEW,CA1 cells above 2 Hz by state,RUN 12.3%; REM 6.0%; immobility 7.1%; SWS 5.7%,percent,CA1,rat,in vivo,Mizuseki and Buzsaki 2013 Cell Rep 4:1010,PMC3804159,Results (Long-tail section),VERIFIED,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"same paper as F0826 and F0482"
NEW,CA1 pyramidal cells recorded on 48 m track,253 putative pyramidal cells (dorsal CA1),cells,CA1,rat,in vivo,Rich Liaw Lee 2014 Science 345:814,doi:10.1126/science.1255635,abstract and search snippet only,ABSTRACT-ONLY,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"PDF text not readable by the tool; fraction forming fields and mean rate NOT FOUND"
NEW,Share of dorsal CA1 pyramidal cells that are place cells in small environments,20 to 50,percent,CA1,rat,in vivo,Rich Liaw Lee 2014 Science 345:814,doi:10.1126/science.1255635,paper intro (as returned by a search snippet),ABSTRACT-ONLY,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"snippet only; low confidence"
NEW,Mouse DG granule cell calcium event rate,about one event per 2 to 5 min per cell,events per cell,DG,mouse,in vivo (2-photon),Pilz et al. 2016 J Neurosci (as named in a search summary),,search snippet only,ABSTRACT-ONLY,"agent (Sonnet, Item 51) 2026-11-13",2026-11-13,Item 51,"authorship, year and DOI NOT confirmed; check before use; calcium events, not spikes"
```

Not extractable without a download or the supplement: GC mean rate in mouse (van Dijk Table S1; Senzai Fig 2A), CA3 vs CA1 wrong-place firing (hc-6 data, or Karlsson and Frank papers), DG per-region means (Mizuseki 2013 Fig 1B).

Already in facts.csv (not duplicated): rat GC active fraction 9% (F1761), 14% (F1277, F1764); GC rates (F1762); CA3 rates (F0619); CA3 active fraction 29 to 31% (F1095); Leutgeb 2004 CA3 vs CA1 remapping (F0381, F0623); hc-3 analyses (F1131, F1217 to F1222).

## Other open mouse hippocampus sources

DANDI archive. Dandiset 000165 (Aery Jones, Frank et al. 2021): 98 GB, 572 files, 64 mice, CA1, CA3 and DG during home cage rest and linear track, with interneuron silencing (CNO vs vehicle). Variables listed are position and LFP; unit tables not confirmed. It could answer CA3 and DG rates only if the control mice have sorted units (not confirmed). Other hits, not opened: 001775 (CA1 only), 001695 (DG, CA1, CA2, CA3 Neuropixels, may have no assets yet), 000054 and 001361 (CA1 two-photon). 000582 turned out to be rat MEC grid cells (1.9 GB), not hippocampus.

Allen Brain Observatory (Neuropixels Visual Coding). Mouse, includes CA1, CA3, DG and subiculum, passive viewing (no place task). From a reanalysis (Purandare and Mehta, eLife 2023, via search summary): 969 CA3, 6,914 CA1 neurons. It could give mouse CA3 and CA1 and DG baseline firing rates in a head-fixed passive state (rate, not place). Total size not found. Access is through AllenSDK, which downloads files (owner decides).

IBL brain-wide map. 621,733 neurons, 699 probes, 139 mice, 279 areas (Nature 645:177, 2025, doi:10.1038/s41586-025-09235-0). It is a decision task. Hippocampal share not found in my results. It could give mouse CA1 and DG rates during a task if hippocampal probes are included; check the area list before any download.

## Queries and pages used (about 30 calls)

Pages fetched: crcns.org/data-sets/hc (listing); About pages for hc-17, 3, 7, 22, 16, 11, 19, 30, 31 (all read); hc-6 (listing page only, partial); pmc.ncbi.nlm.nih.gov PMC6066591 (van Dijk, characters 0 to 150,391 read), PMC5293146 (Senzai, characters 0 to 100,000 of 142,198 read), PMC3804159 (Mizuseki 2013, 0 to 100,000 of 109,109 read); dandiarchive.org dandisets 000582 and 000165; Rich 2014 PDF (Caltech copy; not readable).

Searches: van Dijk and Fenton firing rates; CA3 CA1 W-track identical geometry remapping; CRCNS hc-6 Kay Frank; Karlsson Carr Frank hc-6 size; Mizuseki Buzsaki 2013 rates; Senzai Buzsaki GC rate; Danielson/mouse GC active fraction calcium; Rich Liaw Lee 48 m; DANDI hippocampus; Allen Neuropixels hippocampus; IBL brain-wide map hippocampus.

Not found with these queries:
- hc-6 About page (crcns.org/data-sets/hc/hc-6/about-hc-6 and /about gave 404 or the generic About page): size, animal count, cell count, format, paper not found with 4 tries. Download terms not stated on any page read.
- Mouse DG GC mean rate in Hz: not found with 4 queries in van Dijk text (Table S1 is in a supplement I did not open), Senzai text (figure only), Mizuseki 2013 (figure only), and a Danielson/Pilz search (no percent-active number).
- Out-of-field (wrong-place) rates for CA3 vs CA1 as numbers: not found with 2 queries; Leutgeb 2004 gives qualitative result only.
- Rich 2014 fraction of place cells and mean rate: not found (PDF unreadable).
- Last 42,198 characters of Senzai and 9,109 of Mizuseki 2013 were not read (reference lists and supplement links).
- Number of animals and cells for hc-17, hc-16, hc-7, hc-11, hc-31: not on the About pages read.

If a download would answer a question (owner decides): hc-17 (0.42 GB, https://crcns.org/data-sets/hc/hc-17, needs a CRCNS account) for mouse DG rate and active fraction; hc-6 (size unknown, https://crcns.org/data-sets/hc/hc-6) for CA3 vs CA1 wrong-place firing; supplement NIHMS962009-supplement-1.pdf (1.6 MB, listed on PMC6066591) for van Dijk Table S1 discharge properties.
